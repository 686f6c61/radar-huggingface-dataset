# Hygaard/Ling-3.2-flash-oQ3h-mtp

## Resumen

Ling-3.2-flash-oQ3h-mtp es una cuantización calibrada del checkpoint FP8 de Ling-3.2-flash, el modelo multimodal de mezcla de expertos desarrollado por inclusionAI (Ant Group). La publica el usuario Hygaard bajo una licencia MIT heredada del modelo original, y su propósito es reducir el peso del checkpoint para hacer viable su carga en hardware de Apple Silicon mediante la librería MLX. No es un modelo nuevo: es una redistribución con precisión reducida y un diseño de tensor específico.

El checkpoint conserva la torre de visión, el proyector multimodal y la capa borrador MTP (multi-token prediction) del modelo base, por lo que mantiene la capacidad de procesar imagen, vídeo y texto. La cuantización emplea el esquema oQh v1 con 3 bits efectivos por peso en las proyecciones de los expertos enrutados, mientras que atención, expertos densos y compartidos, embeddings y cabeza de salida permanecen en coma flotante (FP8 expandido a BF16).

Es relevante ahora porque demuestra que un MoE multimodal de gran escala puede comprimirse hasta unos 3,39 bits efectivos por peso y ejecutarse en una única máquina con 256 GiB de memoria unificada, algo impensable con el checkpoint original. La advertencia principal es que no funciona con oMLX estándar: requiere el adaptador Ling Flash y soporte para oQh v1.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (bailing_moe_v3_vl) con capa MTP |
| Parametros totales | 572,57 B lógicos en este checkpoint (incluye capa borrador MTP); 69.239.892.784 elementos empaquetados según safetensors |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | oQ3h (3 bits efectivos por peso, esquema oQh v1) en proyecciones de expertos enrutados; FP8 expandido a BF16 en atención, expertos densos y compartidos, embeddings y cabeza de salida; BF16 en torre de visión y proyector |
| Idiomas soportados | no disponible (la calibración cubrió texto multilingüe, diálogo, código, imágenes y vídeo) |
| Licencia | MIT |
| Formato de pesos | safetensors (74 archivos), librería MLX |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos con arquitectura identificada como `bailing_moe_v3_vl`, orientada a entrada imagen-texto. Incorpora una torre de visión, un proyector multimodal y una capa borrador MTP que permite decodificación multi-token especulativa. El checkpoint cuantizado mantiene 69 capas enrutadas, cada una con 512 expertos, y conserva el enrutador en precisión FP32 para el cálculo de routing.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO en el modelo original. Respecto a esta conversión, la calibración se realizó con 2.004 secuencias (336.014 tokens) que cubren texto multilingüe, diálogo, código, imágenes y vídeo, y abarcó los 512 expertos de cada una de las 69 capas enrutadas, incluida la MTP. El detalle del inventario de pesos y la calibración está en el archivo `CONVERSION.json` del repositorio.

## Capacidades

- Generación de texto conversacional multi-turno.
- Procesamiento de imagen y texto combinados (pipeline image-text-to-text).
- Procesamiento de vídeo, según las pruebas realizadas por el autor.
- Decodificación multi-token especulativa mediante la capa MTP conservada.
- Routing MoE con 512 expertos por capa en 69 capas enrutadas.
- Soporte multilingüe en la calibración (texto multilingüe y código), aunque los idiomas concretos no están documentados.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponible en la información proporcionada.

## Casos de uso

- Inferencia local en Apple Silicon de gran memoria: el checkpoint está diseñado para cargarse en una máquina con 256 GiB de memoria unificada (M5 Ultra en las pruebas del autor), lo que permite ejecutar un MoE multimodal de gran escala sin GPU dedicada.
- Prototipado de aplicaciones imagen-texto: al conservar la torre de visión y el proyector, se puede usar para descripción de imágenes, respuesta a preguntas visuales y tareas de captioning en entornos de desarrollo con MLX.
- Análisis de vídeo experimental: el autor verificó el procesamiento de vídeo, por lo que sirve para extracción de información y resumen de clips en flujos de investigación.
- Investigación sobre cuantización extrema: el checkpoint es un caso de estudio de compresión a 3 bits efectivos con preservación de capas críticas en coma flotante, útil para estudiar el impacto en calidad.
- Evaluación de decodificación especulativa: la capa MTP permite medir el rendimiento de decodificación multi-token en hardware Apple frente a decodificación autoregresiva estándar.
- Despliegue en pipelines de MLX: integrable en aplicaciones macOS/iOS que usen MLX como runtime, con la salvedad del adaptador Ling Flash requerido.
- Reproducción de conversiones: el archivo `CONVERSION.json` y la receta de calibración permiten replicar o ajustar la cuantización para otros fines.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM/memoria: el checkpoint ocupa 242,67 GB (226,00 GiB) en disco; se probó la carga completa en una máquina con 256 GiB de memoria unificada sin paginación de pesos.
- GPU recomendadas: el autor solo documenta una prueba en un Apple M5 Ultra con 256 GiB. No hay datos para A100, H100 ni RTX 4090.
- GPU de consumo: no cabe en ninguna GPU de consumo actual; el tamaño del checkpoint supera la VRAM de todas ellas.
- Opciones de despliegue: MLX con oMLX 0.8.6rc1 (build de desarrollo) más el adaptador Ling Flash y soporte oQh v1. oMLX estándar no carga el checkpoint. No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Ling-3.2-flash-oQ3h-mtp (este) | 572,57 B lógicos; 69,2 B empaquetados | no disponible | MIT | MLX, requiere adaptador | Cuantización oQ3h, 3,39 bits efectivos |
| inclusionAI/Ling-3.2-flash (base) | no disponible en la información | no disponible | MIT | FP8 en Hugging Face | Checkpoint original sin cuantizar |
| Otros MoE multimodales de escala similar | no disponible | no disponible | no disponible | no disponible | Sin datos en la información proporcionada |

## Limitaciones y advertencias

- No se carga con oMLX estándar: requiere el adaptador Ling Flash y soporte oQh v1, lo que restringe su uso a builds de desarrollo concretos.
- El tamaño de 242,67 GB impide su ejecución en GPUs de consumo y en la mayoría de servidores sin memoria unificada de gran capacidad.
- La cuantización a 3 bits efectivos puede degradar la calidad frente al checkpoint FP8 original; no hay benchmarks publicados que cuantifiquen esa pérdida.
- El recuento de parámetros mostrado por Hugging Face (69 B) corresponde a elementos empaquetados y no al tamaño lógico real (572,57 B), lo que puede inducir a error al planificar recursos.
- Los idiomas soportados no están documentados; la calibración fue multilingüe pero no se especifica la cobertura.
- Riesgo de alucinación: inherente a los modelos generativos; no hay evaluación específica para este checkpoint.
- Sesgos conocidos: no disponibles en la información proporcionada.
- La licencia MIT cubre el modelo, pero los archivos de procesador redistribuidos conservan sus avisos originales y licencias de código fuente aplicables por separado.
- Es un checkpoint experimental: el autor lo etiqueta como tal y no garantiza estabilidad en producción.

## Enlaces

- Repositorio del checkpoint: https://huggingface.co/Hygaard/Ling-3.2-flash-oQ3h-mtp
- Modelo base: https://huggingface.co/inclusionAI/Ling-3.2-flash
- Checkpoint FP8 de referencia: https://huggingface.co/inclusionAI/Ling-3.2-flash/tree/2c2bc8b2842ac6668912601b190fd2e3416519e8
