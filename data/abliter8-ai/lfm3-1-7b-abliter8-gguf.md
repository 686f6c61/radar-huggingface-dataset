# abliter8-ai/lfm3-1.7B-abliter8-gguf

## Resumen

LFM3-1.7B-Abliter8 (GGUF) es una edicion con reduccion de rechazos (*abliterated*) del modelo LFM3-1.7B de Liquid AI, publicada por abliter8-ai en formato GGUF para su uso con llama.cpp. El modelo base cuenta con 1,73 mil millones de parametros y una ventana de contexto de 262.144 tokens, y esta disenado para inferencia local eficiente en agentes, uso de herramientas (*tool use*) y generacion de texto estructurado.

La relevancia de esta publicacion radica en que ofrece una alternativa sin censura del modelo original manteniendo el mismo tamano y contexto, con siete cuantizaciones alternativas que van desde 0,98 GiB (Q4_0) hasta 3,23 GiB (BF16), lo que permite desplegarlo en GPU de consumo, Apple Silicon y equipos con Snapdragon X. Ademas, el modelo base destaca en evaluaciones de agentes y uso de herramientas para su clase de tamano, segun los datos reportados por Liquid AI.

La edicion *abliterated* modifica el comportamiento de rechazo del modelo original; el resto de caracteristicas tecnicas del modelo base (arquitectura hibrida, contexto de 256K tokens) se conserva segun la documentacion del repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrida: 24 capas que combinan 13 convoluciones cortas con compuerta (*gated short convolutions*), 5 capas de atencion de ventana deslizante y 6 capas de atencion global |
| Parametros totales | 1.728.801.600 (1,73 mil millones) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 262.144 tokens (256K) |
| Tipos de cuantizacion | Q4_0, Q4_K_M, Q6_K, Q6_K ROCmFPX (experimental), NVFP4 + Q8_0 (experimental), Q8_0, BF16 |
| Idiomas soportados | No disponible |
| Licencia | lfm1.0 (licencia "other", enlazada a LiquidAI/LFM3-1.7B) |
| Formato de pesos | GGUF (tambien disponible en MLX en repositorio separado) |

## Arquitectura y entrenamiento

El modelo base LFM3-1.7B de Liquid AI emplea una arquitectura hibrida de 24 capas: 13 capas de convolucion corta con compuerta, 5 capas de atencion con ventana deslizante y 6 capas de atencion global. Esta combinacion reduce el coste computacional frente a un transformer de atencion completa, manteniendo una ventana de contexto de 262.144 tokens y un rendimiento adecuado para inferencia local en hardware modesto.

Sobre el proceso de entrenamiento del modelo base (numero de tokens, composicion del dataset, uso de RLHF/DPO) no se proporciona informacion en la documentacion disponible. La edicion publicada en este repositorio aplica una modificacion de reduccion de rechazos (*abliter8 refusal reduction*) sobre los pesos del modelo base antes de generar las cuantizaciones GGUF. El repositorio incluye ademas una construccion experimental con 12 tensores de compuerta en NVFP4 y el resto en 8 bits, orientada a probar NVFP4 en GPU NVIDIA, asi como una variante experimental ROCmFPX para el runtime de AMD.

## Capacidades

- Generacion de texto conversacional y completado de texto.
- Uso de herramientas (*tool calling* / *function calling*), segun los datos del modelo base en evaluaciones de agentes.
- Razonamiento en varios pasos y soporte para agentes, orientado a aplicaciones con recuperacion aumentada (*retrieval-assisted*).
- Generacion de salida estructurada.
- Reduccion de rechazos (*refusal-reduced*) respecto al modelo original.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Capacidades de vision, audio o modo *thinking*: no disponibles en la informacion proporcionada.

## Casos de uso

- Agentes locales con uso de herramientas: el modelo puede gestionar bucles de llamadas a funciones y razonamiento en varios pasos gracias a su soporte de *tool use* y su contexto de 262.144 tokens, lo que permite mantener el historial completo de interacciones sin truncar.
- Generacion de salida estructurada en pipelines de automatizacion: adecuado para producir JSON u otros formatos estructurados en flujos de extraccion de datos o validacion, con la ventaja de ejecutarse en local.
- Aplicaciones con recuperacion aumentada (RAG): la ventana de contexto de 256K tokens permite incluir varios documentos extensos en el prompt sin tecnicas avanzadas de compresion o fragmentacion.
- Asistentes conversacionales en dispositivos de consumo: con cuantizaciones de 1 a 2 GiB cabe en GPU de consumo (RTX 5060 Ti), Apple Silicon y Snapdragon X, lo que facilita despliegues de escritorio o integrados.
- Investigacion sobre seguridad y comportamiento de modelos: la edicion *abliterated* permite estudiar el efecto de la reduccion de rechazos en un modelo de 1,7B con contexto largo, comparando con el modelo base original.
- Prototipado rapido de agentes con llama.cpp: las siete cuantizaciones permiten ajustar el equilibrio entre fidelidad y velocidad segun el hardware disponible (Q8_0 para fidelidad, Q6_K como compromiso recomendado).
- Evaluacion comparativa de cuantizaciones y runtimes: el repositorio incluye ejecuciones registradas en RTX 5060 Ti (CUDA), Radeon 8060S (ROCm), Apple Silicon Mac y Snapdragon X, lo que sirve de referencia para medir rendimiento de cuantizaciones GGUF en distintos backends.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible para esta edicion concreta. El autor menciona, sin detallar la fuente completa, un resultado del modelo base de Liquid AI en BFCL V4: 71,39 puntos, frente a 55,12 de Qwen3.5-4B y 62,83 de un tercer modelo no identificado en el texto disponible.

| Modelo | BFCL V4 (reportado por Liquid AI) |
|---|---|
| LFM3-1.7B (base) | 71,39 |
| Qwen3.5-4B | 55,12 |
| Tercer modelo (no identificado) | 62,83 |

No se dispone de datos de MMLU, HumanEval, GSM8K ni de metricas de rendimiento medido (tokens/s, latencia) desglosadas en la informacion proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1 GiB para Q4_0 (0,98 GiB), 1,02 GiB para Q4_K_M, 1,33 GiB para Q6_K, 1,63 GiB para NVFP4+Q8_0, 1,72 GiB para Q8_0 y 3,23 GiB para BF16, mas el espacio para la cache KV segun longitud de contexto.
- GPU recomendadas segun ejecuciones registradas: NVIDIA GeForce RTX 5060 Ti (16 GB), AMD Radeon 8060S (Strix Halo, gfx1151) con runtime ROCmFPX, Apple Silicon Mac y Snapdragon X.
- Cabe en GPU de consumo: si, en tarjetas con >= 4 GB de VRAM para cuantizaciones 4-bit y 6-bit; aproximadamente 8 GB o mas para Q8_0 y BF16.
- Opciones de despliegue: llama.cpp (formato nativo GGUF), runtime ROCmFPX para AMD, backend CUDA/NVFP4 experimental para NVIDIA; pesos MLX disponibles en repositorio separado para Apple Silicon.
- Latencia y throughput: no se aportan cifras concretas en la informacion disponible; el repositorio registra 7 ejecuciones en 5 combinaciones de dispositivo y motor, sin valores publicados aqui.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| LFM3-1.7B Abliter8 (GGUF) | 1,73B | 262.144 tokens | lfm1.0 | GGUF y MLX en Hugging Face; 7 cuantizaciones |
| LFM3-1.7B (base) | 1,73B | 262.144 tokens | lfm1.0 | Hugging Face (LiquidAI) |
| Qwen3.5-4B | 4B (segun referencia de Liquid AI) | No disponible | No disponible | No disponible en la informacion |
| Tercer modelo de comparacion (BFCL V4) | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos suficientes para una comparativa completa de parametros, contexto y rendimiento con alternativas de la misma categoria.

## Limitaciones y advertencias

- La edicion *abliterated* reduce los rechazos del modelo, lo que puede aumentar la probabilidad de generar contenido inapropiado o no seguro; no es apta para uso en produccion sin filtros adicionales.
- Riesgo de alucinacion presente, como en cualquier modelo de 1,7B de parametros; no hay datos especificos de evaluacion de alucinacion.
- Idiomas soportados no disponibles; no se garantiza el rendimiento en castellano ni en otros idiomas distintos del ingles.
- Restricciones de licencia: la licencia lfm1.0 ("other") puede imponer condiciones especificas de uso comercial; es necesario revisar el enlace de licencia del modelo base antes de desplegarlo en produccion.
- Los archivos NVFP4+Q8_0 y Q6_K ROCmFPX son experimentales: la documentacion indica que NVFP4 no es un modelo 4-bit general y que ROCmFPX no supero al Q6_K estandar.
- Q4_0 esta marcado como la cuantizacion menos fiel del repositorio, solo recomendada para comparacion.
- La edicion extrajudicial que se ha comentado en la model card respecto a la cuantizacion (reducion de rechazos) puede alterar el comportamiento del modelo base en tareas sensibles.
- Contexto largo de 262.144 tokens: el consumo de memoria de la cache KV no esta cuantificado en la informacion disponible, por lo que se recomienda comprobar el uso real en el hardware objetivo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/abliter8-ai/lfm3-1.7B-abliter8-gguf
- Revision de archivos: https://huggingface.co/abliter8-ai/lfm3-1.7B-abliter8-gguf/tree/73f9a872e4cb602b68487bd448fbe71c8422a293
- Modelo base: https://huggingface.co/LiquidAI/LFM3-1.7B
- Licencia del modelo base: https://huggingface.co/LiquidAI/LFM3-1.7B/blob/main/LICENSE
- Repositorio MLX: https://huggingface.co/abliter8-ai/lfm3-1.7b-abliter8-mlx
- Coleccion: https://huggingface.co/collections/abliter8-ai/lfm3-abliter8
- Instrucciones CUDA (NVFP4): https://github.com/abliter8-ai/lfm3-abliter8-serving/blob/main/docs/nvidia.md
- AGENTS.md del repositorio: https://huggingface.co/abliter8-ai/lfm3-1.7B-abliter8-gguf/blob/main/AGENTS.md
