# BlivionIaG/DeepSeek-V4.1-Flash-1214-HI2-2.8bpw

## Resumen

DeepSeek-V4.1-Flash-1214-HI2-2.8bpw es una cuantización de 2,8 bits por peso del modelo multimodal deepseek-ai/DeepSeek-V4.1-Flash-1214, publicada por el usuario BlivionIaG. El checkpoint conserva la arquitectura original del modelo base (40 capas, hidden_size 5120, 384 expertos enrutados con 6 activos por token más un experto compartido, 3 capas MTP de decodificación especulativa y 2 capas Engram en las capas 1 y 14) y aplica un esquema de cuantización propietario denominado HI2 v6.2 con cuantización consciente de la cuantización (QAD) guiada por profesor en una segunda etapa.

El objetivo del checkpoint es reducir el peso del modelo hasta unos 2,8 bits por peso para facilitar su despliegue en GPUs AMD RDNA2/RDNA3 mediante el motor de inferencia hix2, manteniendo sin pérdida las capas MTP y las tablas Engram en sus formatos originales MXFP4/MXFP8. El repositorio ocupa 408,6 GB repartidos en 45 shards de safetensors.

Es relevante porque demuestra una estrategia de compresión agresiva (2,8 bpw) sobre un modelo MoE multimodal de contexto 1M, con verificación estructural completa (142.531 tensores auditados) y un informe de QAD por capa que documenta mejoras de MSE en las 40 capas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (deepseek_v41), 40 capas, hidden_size 5120 |
| Parametros totales | no disponible (el recuento de parametros del repo no esta verificado y no debe inferirse) |
| Parametros activos | 6 expertos enrutados de 384 + 1 experto compartido por token (numero de parametros activos no disponible) |
| Longitud de contexto | 1M tokens (segun la model card) |
| Tipos de cuantizacion | HI2 v6.2 a 2,8 bpw (u24_trellis en expertos enrutados, plain8 en proyecciones no expertas), activaciones INT8 simetricas por token; MTP y Engram sin perdida en MXFP4/MXFP8 |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (45 shards, 408,6 GB) |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE multimodal con 40 capas, hidden_size 5120, 384 expertos enrutados con 6 activos por token y un experto compartido, tres capas MTP (multi-token prediction) para decodificación especulativa y dos capas Engram (en las capas 1 y 14). El checkpoint cuantizado mantiene 46.427 lineales cuantizados (46.080 matrices de expertos enrutados en distintos niveles u24_trellis y 347 proyecciones plain8 de atención, compresor, indexador y experto compartido) más 837 tensores densos en BF16/F32. El bitrate codificado real es de 2,806476604 bpw (2,815410 bpw incluyendo escalas e identificadores de tile).

La cuantización se realizó con la herramienta BlivionIaG/hi2 (hi2-zig) e incluye una transformada FWHT-128 en la entrada (rot_in = 128), transformada exterior con rot_out = 1, tiles de 16×16 y codebooks u24_trellis. La etapa 2 de QAD se ejecutó con qad-dsv41 --teacher sobre Metal 4 NAX en Apple M5 Ultra, con 423.936 tokens de corpus real (207 × 2.048), 200 pasos por capa, lr_scale = 5e-4, lr_cb = 1e-2 y objetivo de 2,75 bpw; las 40 capas mejoraron y fueron aceptadas, con una mejora relativa de val_mse de mínimo 6,71 %, mediana 14,10 %, media 15,73 % y máximo 52,63 %. Las capas MTP (mtp.0/1/2) y las tablas Engram se conservan byte a byte idénticas a los shards originales.

## Capacidades

- Generación de texto conversacional y multimodal (pipeline image-text-to-text).
- Razonamiento y matemáticas (heredados del modelo base DeepSeek-V4.1-Flash-1214).
- Generación y comprensión de código.
- Procesamiento de imágenes junto con texto (entrada image-text-to-text).
- Contexto largo de hasta 1M tokens.
- Decodificación especulativa mediante las capas MTP originales sin pérdida.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Soporte de tool calling y agentes: no disponible en la información proporcionada.

## Casos de uso

- Despliegue en GPUs AMD RDNA2/RDNA3: el checkpoint está diseñado específicamente para servirse con el motor hix2 en hardware AMD, lo que permite ejecutar un MoE multimodal de contexto 1M en GPUs de consumo o de gama profesional AMD con menos memoria que el modelo original.
- Análisis de documentos extensos con imágenes: gracias al contexto de 1M tokens y la entrada multimodal, puede procesar informes, manuales o expedientes con figuras y texto en una sola pasada.
- Asistentes conversacionales de contexto largo: la ventana de 1M tokens permite mantener conversaciones multi-turno con historial extenso sin truncamiento agresivo.
- Generación de código asistida: el modelo base está orientado a tareas de código y razonamiento; la versión cuantizada reduce el coste de memoria para integrarlo en entornos de desarrollo locales.
- Investigación en cuantización extrema: el checkpoint incluye qad.json con el informe por capa y un índice completo de shards, lo que lo convierte en un caso de estudio reproducible para evaluar QAD a 2,8 bpw.
- Evaluación de decodificación especulativa: al conservar las capas MTP sin pérdida, sirve para medir el impacto de la cuantización del cuerpo en el throughput con speculative decoding.
- Servido en endpoints compatibles: el tag endpoints_compatible indica que puede exponerse en infraestructura compatible con endpoints de inferencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card solo reporta métricas internas de la cuantización: mejora relativa de val_mse en las 40 capas (mínimo 6,71 %, mediana 14,10 %, media 15,73 %, máximo 52,63 %) y auditoría estructural de 142.531 tensores sin valores no finitos ni tensores a cero.

## Requisitos de hardware

- VRAM estimada: el checkpoint completo ocupa 408,6 GB en disco (380,50 GiB de pesos); la VRAM necesaria para inferencia será del orden de esa cifra más las activaciones y el KV cache, aunque no se proporciona una estimación oficial.
- GPU recomendadas: el checkpoint está orientado a AMD RDNA2/RDNA3 mediante hix2; no se especifican modelos concretos de GPU.
- GPU de consumo: no disponible; el tamaño del checkpoint (408,6 GB) excede la memoria de cualquier GPU de consumo individual, por lo que requeriría reparto entre varias GPU o memoria del sistema.
- Opciones de despliegue: motor hix2 (BlivionIaG/hix2) para AMD; el repositorio usa la librería transformers y safetensors, pero no se documenta compatibilidad con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1214-HI2-2.8bpw | no disponible (MoE, 384 expertos, 6 activos) | 1M | MIT | safetensors (2,8 bpw) | Cuantización HI2 v6.2 con QAD, orientada a AMD |
| deepseek-ai/DeepSeek-V4.1-Flash-1214 | no disponible | 1M | MIT | safetensors (original) | Modelo base sin cuantizar |
| Otras cuantizaciones del mismo base | no disponible | 1M | MIT | safetensors | No se dispone de datos comparativos en la información proporcionada |

No se dispone de información sobre modelos comparables de otros autores en la información proporcionada.

## Limitaciones y advertencias

- La cuantización a 2,8 bpw introduce pérdida de precisión frente al modelo base; aunque el QAD mejora el MSE en las 40 capas, no se han publicado evaluaciones de calidad downstream (MMLU, HumanEval, GSM8K, etc.).
- El recuento de parámetros del repositorio no está verificado y no debe usarse para inferir tamaño de pesos ni VRAM.
- El checkpoint está orientado a AMD RDNA2/RDNA3 con el motor hix2; la compatibilidad con otras plataformas (NVIDIA, Apple) no está documentada.
- Los idiomas soportados no están disponibles en la información proporcionada.
- El soporte de tool calling, agentes y modo thinking no está documentado en la model card.
- El tamaño del checkpoint (408,6 GB) implica requisitos de memoria muy elevados para servirlo en producción.
- La licencia MIT del modelo base se mantiene, pero conviene revisar el LICENSE del repositorio original para confirmar las condiciones de uso comercial.
- Riesgo de alucinación: no se han publicado evaluaciones específicas para esta versión cuantizada.

## Enlaces

- Hugging Face: https://huggingface.co/BlivionIaG/DeepSeek-V4.1-Flash-1214-HI2-2.8bpw
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Cuantizador hi2: https://github.com/BlivionIaG/hi2
- Motor de inferencia hix2: https://github.com/BlivionIaG/hix2
