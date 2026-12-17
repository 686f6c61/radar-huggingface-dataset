# jnjn/Qwen4-35B-A3B-UC-Spark-NVFP4-GDN-NVFP4

## Resumen

Qwen4-35B-A3B-UC-Spark-NVFP4-GDN-NVFP4 es una cuantización derivada del modelo Qwen/Qwen4-35B-A3B, publicada por el usuario jnjn sobre el trabajo de desalineación de DealignAI (dealignai/Qwen4-35B-A3B-UNCENSORED-NVFP4). Se trata de un modelo MoE de 35.000 millones de parámetros totales con 3.000 millones activos, orientado a servir en DGX Spark (GB10, SM121a) con vLLM y contexto nativo de 1 millón de tokens, incluyendo visión, vídeo, razonamiento y tool calling.

El modelo combina una arquitectura híbrida con atención lineal GDN (Gated Delta Network) y capas de self-attention QSA dispersa, e incorpora decodificación especulativa mediante MTP y un drafter DFlash2 externo. La cuantización mezcla NVFP4 (W4A4 y W4A16) con MXFP8 en proyecciones seleccionadas, con el objetivo de reducir la huella de memoria UMA en GB10 manteniendo la capacidad lógica del modelo base.

Es relevante porque demuestra un flujo de cuantización reproducible para hardware Blackwell (SM121a) con soporte nativo de KV cache NVFP4, y porque el autor documenta métricas medidas de rendimiento (hasta 102,4 tok/s en decodificación single-stream y 82,8 % en GPQA Diamond) que permiten evaluar la viabilidad del despliegue en un único nodo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE híbrido con atención lineal GDN y self-attention dispersa QSA |
| Parametros totales | 35B (según nombre del modelo base; no verificado) |
| Parametros activos | 3B (según nombre del modelo base; no verificado) |
| Longitud de contexto | 1.000.000 tokens (1M) |
| Tipos de cuantizacion | NVFP4 (W4A4 y W4A16, group_size 16), MXFP8 (E4M3, group_size 32), BF16 para módulos seleccionados |
| Idiomas soportados | en, zh, ja, ko, de, fr, es |
| Licencia | layered-dealignai-v0.3-apache-2.0-jnjn-additions (otra, con términos en capas) |
| Formato de pesos | safetensors (librería sglang; también compatible con vLLM) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un MoE híbrido que combina capas de atención lineal GDN (30 capas) con capas de self-attention QSA dispersa (10 capas, índices 3, 7, 11... 39). Esta combinación permite manejar contextos de 1M de tokens con menor coste cuadrático que una atención densa tradicional. El modelo incorpora además un tower de visión y soporte de vídeo, lo que lo convierte en un modelo image-text-to-text multimodal.

La cuantización se aplica de forma selectiva por módulo: los expertos enrutados de MTP y los proyectores out_proj se cuantizan a NVFP4 W4A4/W4A16; las proyecciones de entrada de GDN (in_proj_qkv, in_proj_z), la self-attention QSA y el lm_head se cuantizan a MXFP8 con group_size 32; y los módulos sensibles como in_proj_a/b, conv1d y norm permanecen en BF16. El lm_head se empaqueta en uint8 con forma [248320, 1024] (vocabulario completo de 248.320 tokens). No se dispone de datos sobre el número de tokens de entrenamiento, composición del dataset ni si hubo RLHF o DPO en el modelo base.

La derivación incluye soporte de decodificación especulativa con MTP (Multi-Token Prediction) y con un drafter externo DFlash2, con aceptación media documentada del 94,9 % y longitud media de aceptación de 2,90 tras la corrección v0.41.

## Capacidades

- Generación de texto multimodal (image-text-to-text) con entrada de imagen y vídeo.
- Razonamiento multi-paso con modo de razonamiento (etiquetas think en la model card).
- Generación de código y matemáticas (capacidad heredada del modelo base, sin benchmarks específicos publicados en la información disponible).
- Tool calling y function calling.
- Soporte de agentes y razonamiento multi-paso.
- Capacidades multilingües en 7 idiomas: inglés, chino, japonés, coreano, alemán, francés y español.
- Contexto nativo de 1M de tokens, adecuado para tareas de documentos largos y vídeo.
- Modo "uncensored": el modelo derivado de DealignAI elimina los rechazos y restricciones de persona/estilo del modelo base.
- Decodificación especulativa mediante MTP y DFlash2 para acelerar la inferencia.

## Casos de uso

- **Atención al cliente automatizada**: el modelo puede gestionar conversaciones multi-turno con contexto de hasta 1M de tokens, lo que permite mantener el historial completo de interacciones y documentación de producto sin truncamiento. El soporte multilingüe en 7 idiomas cubre los mercados principales.
- **Análisis de documentos largos y vídeo**: con 1M de tokens de contexto y soporte de vídeo, es adecuado para resumir informes extensos, analizar transcripciones o procesar grabaciones de reuniones en una sola pasada.
- **Generación de código en producción**: soporta tool calling y puede integrarse en pipelines de CI/CD para generar, revisar y corregir código, con la ventaja de un modelo de 3B parámetros activos que reduce el coste de inferencia frente a modelos densos de tamaño similar.
- **Agentes autónomos**: el soporte de razonamiento multi-paso y tool calling permite construir agentes que planifiquen, ejecuten herramientas y verifiquen resultados en tareas de automatización de flujos de trabajo.
- **Despliegue en DGX Spark (GB10)**: el modelo está optimizado para servirse en un único nodo GB10 con vLLM y KV cache NVFP4, lo que reduce la huella de memoria UMA y permite servir un modelo de 35B en hardware de sobremesa con hasta 102,4 tok/s en decodificación single-stream.
- **Investigación en alineación y seguridad**: la versión "uncensored" permite estudiar el comportamiento de modelos sin rechazos, útil para investigación en evaluación de sesgos, red-teaming y análisis de robustez.
- **Asistente multimodal en local**: por su tamaño activo reducido y su cuantización NVFP4, puede desplegarse en entornos con recursos limitados para tareas de descripción de imágenes, respuesta a preguntas visuales y generación de texto asistida.

## Benchmarks y rendimiento

| Benchmark | Resultado | Condiciones |
|---|---|---|
| GPQA Diamond | 82,8 % | repetition_penalty=1.1, DGX Spark |
| GPQA Diamond (sin penalización) | 74,75 % | nopen |
| GPQA Diamond (referencia BF16 UC) | 82,83 % | baseline BF16 @254 |
| GPQA Diamond (NVIDIA NVFP4) | 82,32 % | repetition_penalty=1.0 |

Rendimiento de decodificación medido en DGX Spark (vLLM 0.35.0rc1, pp=2048/tg=128, runs=3):

| Configuración | c1 (tok/s) | c2 (tok/s) | c4 (tok/s) |
|---|---|---|---|
| DFlash2 spec=3 | 102,4 | 141,0 | 205,0 |
| MTP=2 | 90,6 | 127,4 | 149,3 |
| Sin decodificación especulativa | 62,6 | 95,0 | 122,0 |

A profundidad 8192 (c1): DFlash2 91,6 tok/s, MTP=2 87,8 tok/s, sin spec 61,9 tok/s. La aceptación del drafter DFlash2 es del 94,9 % (longitud media de aceptación 2,90).

## Requisitos de hardware

- **VRAM estimada**: el repositorio ocupa 61,1 GB en safetensors. La huella en inferencia depende de la cuantización y del KV cache; con KV cache NVFP4 y `--gpu-memory-utilization 0.35` está pensado para DGX Spark (GB10, memoria UMA compartida). No se dispone de cifras exactas de VRAM por cuantización.
- **GPU recomendadas**: DGX Spark (GB10, SM121a) es el objetivo principal. El soporte de NVFP4 requiere hardware Blackwell; en GPUs anteriores habría que recurrir a las versiones BF16 o FP8 del modelo base.
- **Consumer GPU**: no se confirma compatibilidad con GPUs consumer; el requisito de NVFP4 y el tamaño del repositorio (61,1 GB) lo hacen inviable en GPUs de 24 GB o menos sin cuantizaciones adicionales no publicadas.
- **Opciones de despliegue**: vLLM nightly (recomendado por el autor), con `--kv-cache-dtype nvfp4`, `--max-num-batched-tokens 8192`, `--gpu-memory-utilization 0.35` y `repetition_penalty=1.1`. La librería declarada en Hugging Face es sglang. No se mencionan llama.cpp, Ollama ni TGI.
- **Latencia y throughput**: 102,4 tok/s en decodificación single-stream con DFlash2 en DGX Spark; 62,6 tok/s sin decodificación especulativa.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | GPQA Diamond | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| jnjn/Qwen4-35B-A3B-UC-Spark-NVFP4-GDN-NVFP4 | 35B totales / 3B activos | 1M | 82,8 % | layered-dealignai-v0.3-apache-2.0-jnjn-additions | Hugging Face, 559 descargas |
| dealignai/Qwen4-35B-A3B-UNCENSORED-NVFP4 | 35B totales / 3B activos | no disponible | no disponible | no disponible | Hugging Face (modelo base de la derivación) |
| Qwen/Qwen4-35B-A3B | 35B totales / 3B activos | 1M (según modelo base) | no disponible | no disponible | Hugging Face (modelo base original) |
| NVIDIA NVFP4 release (referencia citada) | no disponible | no disponible | 82,32 % | no disponible | no disponible |

La comparativa se limita a las referencias citadas en la model card; no se dispone de datos de benchmarks de los modelos base ni de alternativas de otros fabricantes en la información proporcionada.

## Limitaciones y advertencias

- **Sesgos conocidos**: no se documentan sesgos específicos en la información disponible; al ser una versión "uncensored", el modelo puede producir contenido que los modelos alineados rechazarían, lo que requiere filtros adicionales en producción.
- **Riesgo de alucinación**: no se han publicado métricas de alucinación; el modo de razonamiento puede entrar en bucles si no se aplica `repetition_penalty=1.1`, según el autor.
- **Limitaciones de contexto e idioma**: el contexto de 1M de tokens es nominal; el rendimiento real a profundidades extremas no está documentado. Los idiomas soportados son 7; no hay datos de calidad por idioma.
- **Restricciones de licencia**: la licencia es "other" con términos en capas (layered-dealignai-v0.3-apache-2.0-jnjn-additions), lo que exige revisar el archivo LICENSE.derivative.md antes de uso comercial. La licencia del modelo base Qwen4-35B-A3B no se detalla en la información disponible.
- **Caveats de producción**: requiere hardware Blackwell (SM121a) para NVFP4; el autor recomienda vLLM nightly, no una versión estable. El repositorio es una derivación de terceros (jnjn) y no cuenta con el respaldo oficial de Qwen ni de DealignAI.
- **Verificación de parámetros**: el recuento de parámetros no está verificado; no se deben inferir tamaños de pesos ni VRAM a partir del nombre del modelo.

## Enlaces

- Hugging Face: https://huggingface.co/jnjn/Qwen4-35B-A3B-UC-Spark-NVFP4-GDN-NVFP4
- Modelo base original: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Modelo base desalineado: https://huggingface.co/dealignai/Qwen4-35B-A3B-UNCENSORED-NVFP4
- Licencia: https://huggingface.co/dealignai/Qwen4-35B-A3B-UNCENSORED-NVFP4/blob/main/LICENSE
- Repositorio GitHub (scripts, docs, recetas): https://github.com/sunshinejnjn/qwen4-sm121a-native
- Drafter DFlash2: https://huggingface.co/jnjn/Qwen4-35B-A3B-Dflash2-NVFP4-vLLM-VocaTrim
