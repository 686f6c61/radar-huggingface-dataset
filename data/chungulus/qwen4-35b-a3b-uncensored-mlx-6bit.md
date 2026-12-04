# Chungulus/Qwen4-35B-A3B-Uncensored-MLX-6bit

## Resumen

Qwen4-35B-A3B-Uncensored-MLX-6bit es una conversión cuantizada a 6 bits en formato MLX del modelo OpenUncensored/Qwen4-35B-A3B-Uncensored, una variante sin censura de la familia Qwen4 con arquitectura Mixture of Experts (MoE). El paquete lo publica el usuario Chungulus y está pensado específicamente para ejecutarse en hardware Apple Silicon mediante el framework MLX y la librería MLX-VLM. Conserva el codificador visual del modelo original, por lo que mantiene la capacidad de procesar imágenes además de texto (pipeline image-text-to-text).

El modelo parte de una arquitectura qwen4_moe con 55.964.637.075 parámetros totales según los tensores safetensors, aunque la nomenclatura "35B-A3B" sugiere aproximadamente 35.000 millones de parámetros y unos 3.000 millones activos por token, un esquema MoE típico de la familia Qwen. Incorpora además un "MTP drafter" nativo (multi-token prediction) en el directorio `mtp-drafter/`, lo que habilita decodificación especulativa para acelerar la generación.

Su relevancia radica en ofrecer una versión ejecutable en equipos Apple con cuantización de 6 bits (repo de 47,7 GB) de un modelo multimodal de gran tamaño, con licencia Apache 2.0 y capacidad de tool calling heredada del modelo base. No obstante, la información pública disponible es muy limitada: la model card es mínima y no aporta detalles sobre entrenamiento, idiomas ni benchmarks.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (qwen4_moe) con codificador visual y MTP drafter |
| Parametros totales | 55.964.637.075 (según safetensors) |
| Parametros activos | no disponible (la nomenclatura "A3B" sugiere ~3B activos) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 6 bits (MLX); ajustes de cuantización en config.json |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), con subdirectorio mtp-drafter/ |

## Arquitectura y entrenamiento

El modelo es una conversión cuantizada del checkpoint OpenUncensored/Qwen4-35B-A3B-Uncensored, que a su vez deriva de la arquitectura Qwen4 MoE. Se trata de un transformer con mezcla de expertos (MoE), codificador visual para entrada de imágenes y un módulo de predicción multi-token (MTP drafter) incluido en el paquete, que permite decodificación especulativa para reducir la latencia de generación. La cuantización a 6 bits se aplica sobre los tensores originales y sus parámetros quedan registrados en `config.json`.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni si el modelo base empleó RLHF, DPO u otras técnicas de alineación. La model card únicamente indica que la conversión conserva el codificador visual y el drafter nativo, y que el tokenizer original usa Python del checkpoint fuente fijado. La etiqueta "Uncensored" del modelo base implica que se ha reducido o eliminado el filtrado de contenido respecto al modelo Qwen4 original, pero no se documenta el proceso.

## Capacidades

- Generación de texto y conversación multi-turno (pipeline conversational).
- Procesamiento de imágenes junto con texto (image-text-to-text) gracias al codificador visual conservado.
- Razonamiento y generación de código heredados del modelo base Qwen4.
- Decodificación especulativa mediante el MTP drafter incluido en `mtp-drafter/`.
- Ejecución en Apple Silicon a través de MLX y MLX-VLM.
- Respuestas sin censura (contenido no filtrado) por la variante Uncensored del modelo base.
- Soporte de tool calling / function calling: no confirmado en la información disponible, aunque probable por herencia del modelo base.
- Capacidades multilingües: no disponible.

## Casos de uso

- Asistente conversacional local en Mac: el modelo puede ejecutarse íntegramente en un equipo Apple Silicon con MLX, permitiendo conversaciones multi-turno sin conexión a servicios externos y con la privacidad que ello conlleva.
- Análisis de imágenes con descripción textual: gracias al codificador visual, se puede usar para tareas de image-text-to-text como describir capturas, diagramas o fotografías y responder preguntas sobre ellas.
- Generación de código en local: por herencia de Qwen4, es adecuado para autocompletar y generar fragmentos de código en entornos de desarrollo sin depender de la nube.
- Prototipado de investigación en IA sin censura: útil para estudiar el comportamiento de modelos sin filtrado de contenido en entornos controlados de investigación.
- Aceleración de inferencia con decodificación especulativa: el MTP drafter permite experimentar con técnicas de generación especulativa para reducir latencia en hardware Apple.
- Experimentación con cuantización MLX: sirve como caso de estudio para evaluar la pérdida de calidad de una cuantización de 6 bits frente al modelo original en tareas de razonamiento y visión.
- Despliegue de demos interactivas: con MLX-VLM se pueden montar interfaces locales de demostración para probar capacidades multimodales sin infraestructura de GPU dedicada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM/unified memory estimada: el repo ocupa 47,7 GB en cuantización de 6 bits, por lo que se recomienda al menos 48-64 GB de memoria unificada para cargar el modelo completo con margen para el contexto.
- Hardware objetivo: Apple Silicon (familias M1/M2/M3/M4 Pro, Max y Ultra). Un Mac con 64 GB o más de memoria unificada es el escenario realista; con 32 GB no cabría el modelo completo a 6 bits.
- GPU dedicadas (A100, H100, RTX 4090): el formato MLX está orientado a Apple Silicon; no es el formato natural para CUDA, aunque podría requerir conversión.
- Cabe en GPU de consumo: no en el sentido habitual; requiere hardware Apple de gama alta con memoria unificada amplia.
- Opciones de despliegue: MLX y MLX-VLM (con soporte Qwen4); no se documenta compatibilidad con vLLM, llama.cpp, Ollama o TGI en la información disponible.
- Latencia y throughput: no disponibles; la presencia del MTP drafter sugiere optimización mediante decodificación especulativa, pero no se aportan cifras.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Uncensored-MLX-6bit | 55,96B totales (MoE) | no disponible | Apache 2.0 | MLX safetensors 6-bit | Variante sin censura, multimodal, para Apple Silicon |
| OpenUncensored/Qwen4-35B-A3B-Uncensored | no disponible | no disponible | no disponible | safetensors | Modelo base sin cuantizar del que deriva esta ficha |
| Qwen4-35B-A3B (original) | ~35B (MoE) | no disponible | no disponible | safetensors | Versión alineada/censurada de referencia de la familia |

No se dispone de datos de rendimiento para establecer una comparación cuantitativa con alternativas. La comparación se limita a parámetros, licencia y formato.

## Limitaciones y advertencias

- La variante "Uncensored" elimina o reduce los filtros de seguridad del modelo original, lo que implica riesgo de generar contenido dañino, ofensivo o ilegal; no es recomendable para aplicaciones de cara al público sin capas de moderación adicionales.
- La cuantización a 6 bits puede degradar la calidad respecto al modelo sin cuantizar, especialmente en tareas de razonamiento complejo y matemáticas.
- Riesgo de alucinación inherente a los modelos de lenguaje de gran tamaño; no se documenta mitigación específica.
- No hay información sobre sesgos conocidos ni sobre la composición del dataset de entrenamiento.
- Idiomas soportados no documentados; el rendimiento en castellano no está verificado.
- Longitud de contexto no disponible, lo que dificulta planificar casos de uso con documentos largos.
- La licencia Apache 2.0 permite uso comercial, pero el carácter "Uncensored" traslada al desplegador la responsabilidad legal y ética del contenido generado.
- Formato MLX limita el despliegue a hardware Apple Silicon; no es directamente portable a infraestructura CUDA sin conversión.
- Información pública muy escasa: sin benchmarks, sin detalles de entrenamiento y con cero descargas/likes en el momento de la consulta, lo que reduce la validación comunitaria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Chungulus/Qwen4-35B-A3B-Uncensored-MLX-6bit
- Modelo base: https://huggingface.co/OpenUncensored/Qwen4-35B-A3B-Uncensored
- Repositorio MLX-VLM con soporte Qwen4: https://github.com/Blaizzy/mlx-vlm/tree/bb224121e7f5a88ba727635a2f1ae7a4a9b0ccb1
