# jfan/gemma-4-31b-web-mtp-vision-litert-lm

## Resumen

Gemma 4 31B WebGPU MTP Vision es una conversión del modelo `gemma-4-31B-it` de Google al formato LiteRT-LM, optimizada para ejecución en navegador mediante WebGPU. La publica el usuario jfan en Hugging Face y no es un modelo nuevo entrenado desde cero, sino un empaquetado de inferencia del Gemma 4 31B instruct con dos innovaciones: decodificación especulativa mediante predicción neuronal multi-token (MTP) y un codificador visual con presupuestos de tokens configurables de hasta 1120 tokens por imagen.

El problema que resuelve es la ejecución local de un modelo multimodal de 31 000 millones de parámetros dentro de un navegador, sin servidor y sin instalar dependencias nativas. Para ello se apoya en LiteRT-LM (el runtime de Google sucesor de TensorFlow Lite) y en WebGPU como backend de cómputo, con pesos cuantizados y un decoder visual exportado con recuperación de pesos Int8 tras entrenamiento con cuantización (QAT).

Es relevante ahora porque demuestra que la inferencia multimodal de gran escala en el cliente es viable con las herramientas oficiales de exportación de Google, aunque el repositorio ocupa 314,1 GB y los artefactos individuales rondan los 19,5 GB y 20,2 GB. La licencia es Gemma, con las restricciones de uso que esta implica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only multimodal (Gemma 4) con decodificación especulativa MTP y encoder visual ViT |
| Parametros totales | 31 000 millones (según el nombre del modelo; no se detalla en la model card) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Pesos Int8 con recuperación QAT en el encoder visual; FP16 en el adaptador visual para seguridad de precisión en WebGPU; cuantización del decoder de texto no detallada |
| Idiomas soportados | no disponible |
| Licencia | Gemma |
| Formato de pesos | `.litertlm` (LiteRT-LM); variantes `gemma-4-31B-it-web-mtp.litertlm` (19 506 085 888 bytes) y `gemma-4-31B-it-web-mtp-vision.litertlm` (20 204 656 244 bytes) |

## Arquitectura y entrenamiento

El modelo subyacente es `gemma-4-31B-it`, un transformer decoder-only de la familia Gemma 4 de Google. Sobre él se aplica predicción neuronal multi-token (MTP), una técnica de decodificación especulativa en la que una cabeza auxiliar propone varios tokens por paso y el modelo principal los verifica, reduciendo el número de pasos de decodificación secuencial. La model card no documenta el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO; esos datos corresponden al Gemma 4 original y no se reproducen aquí.

La parte multimodal emplea un `vision_encoder` con múltiples firmas (`vision_70`, `vision_140`, `vision_280`, `vision_560`, `vision_1120`), exportado mediante el pipeline oficial `export_vit` con recuperación de pesos Int8 tras QAT, atención fragmentada por consultas (`max_query_chunk_size = 630`, `k = 16` en `vision_1120`) y normalización RMS sin parámetros (`Rsqrt`) al final del encoder (`mm_standardize_soft_tokens = True`). El `vision_adapter` y el token `end_of_vision` se exportan con `export_vision_adapter`, con `standardize_embeddings = True` y la escala RMS de `vision_exit` plegada en el peso de la proyección lineal para evitar problemas de precisión FP16 en WebGPU. El decoder visual usa `vision_tokens_num = 1121` (es decir, `tokens_num = 1120`).

## Capacidades

- Generación de texto conversacional en modo instruct (`-it`).
- Comprensión de imágenes con presupuesto de tokens visuales seleccionable entre 70, 140, 280, 560 y 1120, lo que permite intercambiar latencia por detalle visual.
- Decodificación especulativa MTP para acelerar la generación en el navegador.
- Ejecución íntegra en cliente mediante WebGPU, sin backend remoto.
- Formato LiteRT-LM compatible con el runtime LiteRT y el pipeline de conversión oficial de Google.
- Capacidades de tool calling, agentes, matemáticas o razonamiento multi-paso: no documentadas en la información disponible.
- Idiomas soportados: no disponibles en la model card.

## Casos de uso

- Asistente multimodal en navegador: el modelo puede procesar capturas de pantalla o fotografías subidas por el usuario y responder sin enviar los datos a un servidor, usando el presupuesto visual de 280 o 560 tokens para equilibrar latencia y detalle.
- Análisis de documentos escaneados en el cliente: con `vision_1120` se dispone de hasta 1120 tokens visuales por imagen, suficiente para leer formularios o tablas densas en aplicaciones de gestión documental que requieren privacidad.
- Demostraciones y prototipos de IA generativa sin infraestructura: un equipo puede desplegar una demo estática en GitHub Pages o un CDN y cargar el bundle `.litertlm` en el navegador, eliminando costes de GPU en servidor.
- Herramientas de accesibilidad: descripción de imágenes en tiempo real para usuarios con discapacidad visual, ejecutada localmente en el dispositivo con WebGPU.
- Evaluación de técnicas de decodificación especulativa: el bundle MTP sirve como banco de pruebas para medir la ganancia de throughput de la predicción multi-token frente a decodificación autoregresiva estándar en WebGPU.
- Investigación en cuantización y exportación: los scripts y firmas documentados (`export_vit`, `export_vision_adapter`, `litertlm_builder_cli`) permiten reproducir el pipeline y estudiar el impacto de QAT Int8 en la calidad visual.
- Moderación de contenido visual en el borde: clasificación y descripción de imágenes en el propio navegador antes de decidir si se envían a un servicio central.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: los artefactos pesan 19,5 GB (texto) y 20,2 GB (texto + visión); en WebGPU la memoria se asigna desde la RAM del sistema y la memoria de la GPU integrada o dedicada, por lo que se necesita un equipo con al menos 24 GB de memoria gráfica disponible o memoria unificada equivalente.
- GPU recomendadas: no disponibles en la model card. Por el tamaño, se requiere una GPU con soporte WebGPU robusto y suficiente memoria; las GPU integradas de portátiles convencionales probablemente no sean suficientes.
- ¿Cabe en GPU de consumo? No hay confirmación del autor; el tamaño de 20 GB descarta la mayoría de GPU de consumo con 8-12 GB. Una RTX 4090 (24 GB) o una GPU Apple con memoria unificada de 32 GB o más son los candidatos plausibles, pero no está verificado.
- Opciones de despliegue: runtime LiteRT-LM con backend WebGPU en navegador; el pipeline de conversión oficial de Google (`export_vit`, `export_vision_adapter`, `converter_main`, `litertlm_builder_cli`).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Multimodal | Formato | Licencia | Ejecución en navegador |
|---|---|---|---|---|---|---|
| Gemma 4 31B WebGPU MTP Vision (esta ficha) | 31 000 M | no disponible | Sí (hasta 1120 tokens visuales) | LiteRT-LM | Gemma | Sí, WebGPU |
| Gemma 4 31B instruct original | 31 000 M | no disponible | Sí | Safetensors y otros | Gemma | No de forma nativa |
| Alternativas de tamaño similar con soporte web | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks ni de especificaciones de modelos comparables en la información proporcionada, por lo que la comparación cuantitativa de rendimiento no está disponible.

## Limitaciones y advertencias

- La model card no documenta sesgos, tasas de alucinación ni evaluación de calidad; se heredan los del Gemma 4 31B original, no verificados aquí.
- El repositorio ocupa 314,1 GB; la descarga y el almacenamiento local requieren planificación de espacio.
- La ejecución en navegador depende de WebGPU, cuya disponibilidad y estabilidad varían entre navegadores y sistemas operativos; no hay garantía de funcionamiento en todos los equipos.
- El presupuesto visual máximo es de 1120 tokens por imagen; imágenes con mucho texto o detalles finos pueden perder información.
- La licencia Gemma impone restricciones de uso comercial y obligaciones de atribución; es necesario revisar sus términos antes de desplegar en producción.
- No se especifican los idiomas soportados; el comportamiento multilingüe no está verificado.
- El autor es un particular (jfan), no Google; la conversión no tiene el respaldo oficial del fabricante y puede contener desviaciones respecto al modelo original.
- Las fechas de creación (2026-10-04) y actualización (2026-10-14) del repositorio deben contrastarse con la disponibilidad real del modelo base.

## Enlaces

- Hugging Face: https://huggingface.co/jfan/gemma-4-31b-web-mtp-vision-litert-lm
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la información disponible.
