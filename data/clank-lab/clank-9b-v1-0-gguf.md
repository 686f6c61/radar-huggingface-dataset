# Clank-Lab/Clank-9B-v1.0-GGUF

## Resumen
Clank-9B v1.0 es un ajuste fino de Qwen/Qwen3.5-9B distribuido en formato GGUF por Clank-Lab, orientado a ejecucion local en equipos de 12-16 GB y enfocado en preguntas de matematicas y conocimiento de mayor dificultad. Mantiene la torre de vision del modelo base practicamente intacta (diferencia KL de 0,00041) y anade capacidades de tool calling y vision, con cuantizacion generada mediante llama-imatrix.

Con 9.197.093.888 parametros y licencia Apache-2.0, el modelo se publica como alternativa ligera a modelos de mayor tamano para despliegue en consumer hardware. El autor es explicito sobre la magnitud real de las mejoras: los deltas medidos frente a Qwen3.5-9B stock son pequenos y no estadisticamente significativos (p > 0,05), por lo que debe tratarse como un modelo equivalente al base mas que como una mejora sustancial. Es relevante ahora porque ofrece soporte multimodal, tool calling y pesos GGUF listos para Ollama y llama.cpp con un unico artefacto de 5,8 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer, finetune de Qwen/Qwen3.5-9B; vision tower congelada (bit-exact) |
| Parametros totales | 9.197.093.888 (~9,2B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (los benchmarks se evaluaron a 4096 tokens de contexto) |
| Tipos de cuantizacion | Q4_K_M (imatrix); proyector de vision en F16 |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (clank-9b-v1-Q4_K_M.gguf 5,8 GB; clank-9b-v1-mmproj-f16.gguf 0,92 GB) |

## Arquitectura y entrenamiento
El modelo parte de Qwen/Qwen3.5-9B y se ajusta con ToolACE (dataset Team-ACE/ToolACE) en un esquema de RL on-policy con Dr.GRPO, con una divergencia KL media de 0,00598 frente al modelo base. La torre de vision se conserva sin cambios, lo que explica la KL de 0,00041 en tareas visuales frente al stock. La cuantizacion se realizo con llama-imatrix para Q4_K_M.

El ajuste se orienta a mejorar el soporte de llamadas a herramientas (tool calling) y el razonamiento en matematicas y conocimiento. Los datos proporcionados no detallan el numero total de tokens de entrenamiento ni la composicion completa del dataset mas alla de ToolACE. La inferencia con vision en llama.cpp requiere cargar el proyector mmproj por separado (0,92 GB), de modo que el peso completo con vision ocupa aproximadamente 6,7 GB en disco.

## Capacidades
- Generacion de texto conversacional en formato multi-turno.
- Razonamiento y matematicas de mayor dificultad (evaluado en MATH-500 Hard).
- Conocimiento general de dominio amplio (evaluado en MMLU-Pro).
- Generacion de codigo (evaluado en HumanEval+).
- Tool calling y function calling (BFCL v4, con 94% en live_multiple).
- Capacidades de vision mediante entrada image-text-to-text con proyector mmproj separado.
- Soporte de agentes y razonamiento multi-paso, coherente con el entrenamiento en ToolACE.
- Compatible con endpoints y despliegue local (tags endpoints_compatible, local-ai).

## Casos de uso
- Inferencia local en equipos de 12-16 GB: la cuantizacion Q4_K_M (5,8 GB) cabe en GPU consumer como una RTX 4070 Ti/4080 o una RTX 3090/4090 con margen para el proyector de vision, permitiendo ejecutar razonamiento y tool calling sin servicios en la nube.
- Asistente de atencion al cliente con tool calling: el modelo ejecuta llamadas a funciones (consultas de pedidos, actualizaciones) con resultados de 88% en BFCL v4, adecuado para agentes conversacionales multi-turno desplegados con vLLM o llama.cpp.
- Analisis de imagenes en flujo local: tareas de image-text-to-text (descripcion, extraccion) con resultados de 54% en MMMU a 768 px, comparable al base Qwen y 10 puntos por encima de Gemma 4 E4B segun el autor.
- Apoyo a resolucion de problemas matematicos: MATH-500 Hard a 4096 con 93,3% (28/30), util como asistente de estudio en offline o entornos con restricciones de privacidad.
- Generacion y revision de codigo en pipelines de desarrollo: HumanEval+ 75,0% (79/80 identicos al base), apto para auto-completado y generacion de tests insertado en herramientas locales.
- Prototipado de agentes con tool calling: combinado con Ollama (ollama run hf.co/Clank-Lab/Clank-9B-v1.0-GGUF:Q4_K_M), permite validar rapidamente agentes que combinan razonamiento multi-paso y acceso a herramientas.
- Preguntas de conocimiento general con contexto de 4096 tokens: MMLU-Pro 76,0% (38/50), util para consultas documentales y QA interno sin dependencia de API externa.

## Benchmarks y rendimiento

| Benchmark | Qwen3.5-9B stock | Clank-9B v1.0 | Paired W/L (p) |
|---|---:|---:|---:|
| BFCL v4 (300 tareas) | 87,0% | 88,0% (live_multiple 94%) | 5W/2L (0,45) |
| MATH-500 Hard no visto (30 @ 4096) | 90,0% | 93,3% (28/30) | 2W/1L (1,00) |
| MMLU-Pro no visto (50 @ 4096) | 74,0% | 76,0% (38/50) | 1W/0L (1,00) |
| Razonamiento combinado no visto (80 @ 4096) | 80,0% | 82,5% | 3W/1L (0,63) |
| HumanEval+ (80 tareas @ 4096) | 76,3% | 75,0% (79/80 identicos) | 0W/1L (1,00) |
| MMMU vision (100 tareas @ 768) | 54,0% | 54,0% (KL = 0,0004) | 1W/1L (1,00) |

Los resultados se tomaron en BF16 con el modo de pensamiento desactivado. Comparacion con Gemma 4 E4B segun el autor: empatan en text80 no visto (82,5%), Gemma 4 E4B lidera HumanEval+ en una sola pasada (82,5% frente a 75,0%) y Clank-9B gana 10 puntos en MMMU-100 vision (54,0% frente a 44,0%) y en live_multiple (94%).

## Requisitos de hardware
- VRAM estimada para inferencia: cuantizacion Q4_K_M de 5,8 GB; con proyector de vision F16 (0,92 GB) y KV cache para 4096 tokens, aproximadamente 7-9 GB de VRAM.
- GPU recomendadas: RTX 4080, RTX 4090, RTX 3090 y superiores para uso con vision; A100 y H100 para despliegue de mayor throughput.
- Cabe en GPU consumer: si, en tarjetas de 12 GB o mas (RTX 3060 12GB, RTX 4070, RTX 4080, RTX 4090); en 8 GB solo sin vision y con contexto reducido.
- Opciones de despliegue: Ollama (`ollama run hf.co/Clank-Lab/Clank-9B-v1.0-GGUF:Q4_K_M`) y llama.cpp (`llama-mtmd-cli` para vision). El repositorio incluye Modelfile, LICENSE-APACHE-2.0.txt y SHA256SUMS.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Clank-9B v1.0 | ~9,2B | no disponible (evaluado a 4096) | Apache-2.0 | GGUF en HF, Ollama y llama.cpp |
| Qwen3.5-9B (base) | ~9,2B | no disponible | segun el base (no disponible) | no disponible |
| Gemma 4 E4B | no disponible | no disponible | no disponible | citado por el autor como 5,0 GB |
| Clanker 4B v1.0 | no disponible | no disponible | no disponible | GGUF en HF (Clank-Lab) |

Clank-9B supera a Clanker 4B en razonamiento combinado en 7,5 puntos, al precio de mayor tamano y requisitos de memoria, mientras que Clanker 4B rinde mejor en tareas cotidianas de imagen y tool calling segun el propio autor. Frente a Gemma 4 E4B, los dos empatan en razonamiento de texto, con ventaja de Clank-9B en vision (54,0% frente a 44,0%).

## Limitaciones y advertencias
- Sesgos conocidos: no disponible en la informacion proporcionada; al heredar Qwen3.5-9B, conviene evaluar sesgos antes de uso en produccion.
- Riesgo de alucinacion: no hay mediciones especificas de fidelidad; el modelo retiene el riesgo del base en tareas de conocimiento (MMLU-Pro 76,0%).
- Las mejoras frente a Qwen3.5-9B no son estadisticamente significativas (p > 0,05, n = 80-300); debe usarse como modelo equivalente al base, no como una mejora fiable.
- Limitacion de contexto: no se publica la ventana real; los benchmarks se ejecutaron a 4096 tokens, por lo que no hay garantias por encima de ese valor.
- Idiomas soportados: no disponible; el rendimiento fuera del ingles o del chino no ha sido evaluado.
- Vision: la torre de vision no fue entrenada durante el ajuste; el rendimiento en imagenes fue identico al del base (KL = 0,00041).
- Licencia Apache-2.0 permite uso comercial, pero el autor no documenta restricciones adicionales derivadas del modelo base Qwen3.5-9B; verificar sus terminos antes de comercializar.
- Requiere cargar un fichero mmproj adicional para usar imagenes; en despliegues sin ese fichero la entrada multimodal no funciona.

## Enlaces
- Hugging Face: https://huggingface.co/Clank-Lab/Clank-9B-v1.0-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Modelo hermano (Clanker 4B): https://huggingface.co/Clank-Lab/Clanker-4B-v1.0-GGUF
- Benchmarks y metodologia del autor: https://clank.online/benchmarks
- Dataset ToolACE: https://huggingface.co/datasets/Team-ACE/ToolACE
- Resultados de la busqueda web: los enlaces encontrados (clank.world, espritjeu.com, direwolfdigital.com, boardgamegeek.com, philibertnet.com) corresponden a un juego de mesa y a un sitio de rol, no estan relacionados con el modelo y no se incluyen como referencias tecnicas.
