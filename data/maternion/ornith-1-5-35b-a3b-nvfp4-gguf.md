# maternion/Ornith-1.5-35B-A3B-NVFP4-GGUF

## Resumen

Ornith-1.5-35B-A3B es un modelo multimodal de tipo image-text-to-text desarrollado por ornith-ai, presentado como una evolución de Ornith-1.0 (construido a su vez sobre Qwen3.5 y Gemma4 con preentrenamiento continuado, mid-training y post-training adicionales). La versión aquí descrita es una conversión no oficial a GGUF realizada por el usuario maternion, que preserva los pesos en precisión mixta NVFP4 y FP8 del checkpoint original sin dequantizar, manteniendo las escalas por tensor y las escalas de activación estáticas.

El modelo tiene 35.505.282.557 parámetros totales y una denominación A3B que indica arquitectura de mezcla de expertos con aproximadamente 3 mil millones de parámetros activos por token. Incorpora capacidades de visión mediante un proyector multimodal separado y se distribuye bajo licencia MIT, lo que facilita su uso comercial. Su relevancia actual radica en que permite ejecutar un modelo multimodal de 35B con cuantización de 4,5 bits por peso en los expertos y FP8 en la atención, reduciendo el peso del fichero principal a 21,02 GiB.

La conversión está pensada para llama.cpp y requiere compilaciones recientes (b12818 o superior) que soporten escalas de cuantización para FP8 y NVFP4. Incluye además un borrador de decodificación especulativa oficial (DFlash) convertido a GGUF, que se carga como modelo separado para acelerar la inferencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (MoE), multimodal con proyector de visión; pesos en precisión mixta NVFP4/FP8/BF16 |
| Parametros totales | 35.505.282.557 |
| Parametros activos | Aproximadamente 3B (denominación A3B) |
| Longitud de contexto | No disponible (los ejemplos de ejecución usan `-c 4096` y `-c 8192`) |
| Tipos de cuantizacion | NVFP4 (4,5 bpw en super-bloques de 64 pesos), FP8 E4M3, BF16, F32; sin re-cuantización posible con `llama-quantize` |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (1254 tensores en el fichero de texto; proyector de visión en GGUF BF16/F32 separado) |

## Arquitectura y entrenamiento

La arquitectura es un transformer con mezcla de expertos: las capas FFN y de expertos (incluidos los expertos compartidos) usan proyecciones gate/up/down cuantizadas en NVFP4, mientras que todas las proyecciones de atención se mantienen en FP8 E4M3 con una escala F32 por tensor y una escala de entrada F32. Los embeddings de tokens y la cabeza de salida permanecen en BF16, y hay 811 tensores en F32 correspondientes a escalas, normas y sesgos. El modelo es multimodal: el procesamiento de imagen se realiza mediante un proyector de visión independiente en BF16/F32 que se une en tiempo de ejecución con `--mmproj`.

El checkpoint original es una mezcla de precisión generada con ModelOpt, con 291 capas cuantizadas: 130 en FP8 (todas las proyecciones de atención) y 161 en W4A16_NVFP4 (expertos MoE y expertos compartidos, con tamaño de grupo 16). Según la model card reproducida, Ornith-1.5 amplía el bucle de auto-mejora de Ornith-1.0 desde la optimización de scaffolds y rollouts hasta la optimización conjunta de generación de tareas, construcción de scaffolds y ejecución de soluciones. No se detallan en la información disponible el número de tokens de entrenamiento ni la composición exacta del dataset, ni si se emplearon RLHF o DPO. La conversión a GGUF no aplica re-cuantización ni imatrix, por lo que no introduce pérdida adicional respecto al checkpoint de origen.

## Capacidades

- Generación de texto conversacional multi-turno.
- Comprensión de imágenes y respuesta en formato image-text-to-text mediante el proyector de visión.
- Razonamiento y resolución de tareas complejas, heredado del linaje Qwen3.5/Gemma4 y del post-training de ornith-ai.
- Decodificación especulativa mediante el borrador oficial DFlash, cargable con `-md` para acelerar la generación.
- Ejecución en CPU, CUDA/HIP (ROCm) y Metal con aplicación de las escalas NVFP4 y FP8.
- Capacidades multilingües: no disponible en la información proporcionada.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no confirmado en la información disponible.

## Casos de uso

- Asistencia conversacional multimodal: el modelo puede recibir una imagen junto con una pregunta y responder en lenguaje natural, adecuado para interfaces de soporte que requieran interpretar capturas, diagramas o documentos escaneados.
- Análisis de documentación técnica con imágenes: al combinar el fichero de texto con el proyector de visión, se pueden procesar manuales con figuras y extraer explicaciones textuales, útil en herramientas de documentación para desarrolladores.
- Despliegue en estaciones de trabajo con GPU de consumo: con 21,02 GiB el fichero principal no cabe en tarjetas de 16 GB, pero en GPUs de 24 GB o superiores (RTX 3090, RTX 4090) puede ejecutarse con llama.cpp y `-ngl 99`, lo que permite prototipado local sin infraestructura de servidor.
- Inferencia acelerada con decodificación especulativa: cargando el borrador DFlash con `-md` se reduce la latencia en tareas de generación larga, adecuado para asistentes interactivos donde el tiempo de respuesta es crítico.
- Evaluación de modelos multimodales en investigación: al preservar los pesos NVFP4/FP8 sin dequantizar, sirve como referencia de precisión mixta para estudiar el impacto de la cuantización en tareas de visión y lenguaje.
- Integración en pipelines con llama.cpp: al ser un GGUF compatible con backends CPU, CUDA, ROCm y Metal, puede incorporarse en herramientas de línea de comandos o servicios ligeros que ya utilicen el ecosistema llama.cpp.
- Generación de descripciones de imágenes en lote: el pipeline image-text-to-text permite procesar colecciones de imágenes para etiquetado o accesibilidad, con la ventaja de una licencia MIT que no restringe el uso comercial.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: el fichero de texto ocupa 21,02 GiB y el proyector de visión 0,84 GiB; se necesita al menos 22 GiB de memoria (VRAM o combinación de VRAM y RAM) para cargar ambos.
- No cabe en tarjetas de 16 GB; en esas GPUs debe usarse `--fit on` sin fijar `-ngl`, dejando que llama.cpp ajuste el offload.
- GPU recomendadas: RTX 3090, RTX 4090 (24 GB) para carga completa; A100, H100 para despliegues de mayor throughput.
- Cabe en GPU de consumo de 24 GB o más; en 16 GB requiere offload parcial a RAM.
- Opciones de despliegue: llama.cpp (compilación b12818 o superior, commit a38695013), con backends CPU, CUDA/HIP (ROCm) y Metal. No se mencionan vLLM, TGI ni Ollama en la información disponible.
- Decodificación especulativa opcional con el borrador DFlash (0,73 GiB) cargado mediante `-md`.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Ornith-1.5-35B-A3B-NVFP4-GGUF (este) | 35,5B totales, ~3B activos | No disponible | MIT | GGUF NVFP4/FP8 | Conversion no oficial que preserva pesos de precision mixta |
| Ornith-1.5-35B-A3B-NVFP4 (original) | 35,5B totales, ~3B activos | No disponible | MIT | Safetensors (ModelOpt) | Checkpoint oficial de ornith-ai |
| Ornith-1.5-35B-A3B-GGUF (oficial) | 35,5B totales, ~3B activos | No disponible | MIT | GGUF | Conversion oficial con proyector BF16 |

No se dispone de datos de benchmarks ni de otros modelos comparables de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Es una conversión no oficial e independiente, no afiliada ni respaldada por ornith-ai; la calidad de la conversión no está avalada por el autor original.
- Requiere llama.cpp b12818 o superior (commit a38695013); compilaciones anteriores rechazan los tipos o cargan sin las escalas, produciendo resultados incorrectos.
- `llama-quantize` no puede re-cuantizar el fichero: los tensores NVFP4 y FP8 son tipos de almacenamiento con escalas externas.
- El fichero de 21,02 GiB no cabe en GPU de 16 GB; en esos casos hay que usar `--fit on` y aceptar offload parcial.
- El proyector de visión nunca se cuantizó y permanece en BF16/F32, por lo que la multimodalidad requiere cargar un segundo fichero con `--mmproj`.
- Riesgo de alucinación inherente a los modelos generativos; no se documentan evaluaciones específicas de fidelidad en la información disponible.
- Sesgos conocidos: no disponibles.
- Idiomas soportados: no disponibles; no se puede garantizar el rendimiento en castellano sin evaluación.
- Licencia MIT: permite uso comercial, pero al ser una conversión de un modelo base conviene verificar las condiciones del checkpoint original de ornith-ai.
- El borrador DFlash es un modelo separado y no está fusionado en el fichero objetivo; debe cargarse explícitamente con `-md`.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/maternion/Ornith-1.5-35B-A3B-NVFP4-GGUF
- Modelo base: https://huggingface.co/ornith-ai/Ornith-1.5-35B-A3B-NVFP4
- GGUF oficial: https://huggingface.co/ornith-ai/Ornith-1.5-35B-A3B-GGUF
- Borrador DFlash: https://huggingface.co/ornith-ai/Ornith-1.5-35B-A3B-DFlash
- Blog de Ornith: https://ornith.ai/ornith_1_5.html
- Repositorio llama.cpp: https://github.com/ggml-org/llama.cpp
- Commit requerido: https://github.com/ggml-org/llama.cpp/commit/a38695013
- Pull request de soporte FP8/NVFP4: https://github.com/ggml-org/llama.cpp/pull/28898
