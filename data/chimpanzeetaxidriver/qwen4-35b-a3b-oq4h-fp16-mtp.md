# chimpanzeetaxidriver/Qwen4-35B-A3B-oQ4h-fp16-mtp

## Resumen

Qwen4-35B-A3B-oQ4h-fp16-mtp es una cuantizacion mixta del modelo multimodal Qwen4-35B-A3B, desarrollada por el usuario chimpanzeetaxidriver mediante la herramienta oQ (oMLX v0.8.5). El modelo base pertenece a la familia Qwen4 de Alibaba, con arquitectura MoE (Mixture of Experts) de 35B parametros totales y aproximadamente 3B activos por token, y capacidades de entrada imagen-texto. Esta version empaqueta los pesos en formato MLX de Apple para inferencia en silicio de la compania.

La relevancia de esta ficha radica en que se trata de una cuantizacion de precision mixta que combina capas en 4, 6 y 8 bits con secciones en FP16 y FP32, ademas de conservar la cabeza MTP (Multi-Token Prediction) del modelo original, lo que permite decodificacion especulativa. El checkpoint completo ocupa 36,1 GB, con un promedio efectivo de 9,822 bits por peso incluyendo la tabla de embeddings N-gram, o 20,912 bits por peso excluyendola.

El modelo esta pensado para desarrolladores que quieran ejecutar un MoE multimodal de gran tamano en hardware Apple con memoria unificada, manteniendo la fidelidad numerica en las capas criticas (vision, cabeza MTP y embeddings) mientras se comprime agresivamente el resto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE transformer multimodal (image-text-to-text), base qwen4_moe con cabeza MTP |
| Parametros totales | 29.384.309.395 (29,384B) |
| Parametros activos | no disponible (el nombre indica A3B, ~3B activos, no confirmado en la model card) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Mixta: affine 4-bit grupo 64, affine 6-bit grupo 64, affine 8-bit grupo 64 y 128, FP16, FP32, U32, N-gram affine 4-bit grupo 32 |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (libreria mlx) |

Desglose de almacenamiento por componente:

| Componente | Pesos logicos | Almacenamiento |
|---|---|---|
| Modelo de lenguaje | 7,599B | 20,978 GB / 19,538 GiB |
| Embedding N-gram | 20,480B | 12,800 GB / 11,921 GiB |
| Vision | 0,447B | 1,786 GB / 1,664 GiB |
| Cabeza MTP | 0,859B | 0,510 GB / 0,475 GiB |
| Total | 29,384B | 36,075 GB / 33,597 GiB |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer con mezcla de expertos (MoE) que procesa entradas de imagen y texto. La cuantizacion conserva una cabeza MTP (Multi-Token Prediction) de 0,859B parametros, lo que habilita decodificacion especulativa en inferencia: el modelo predice varios tokens por paso y un verificador los valida, reduciendo la latencia efectiva. El repositorio incluye ademas un modulo de vision de 0,447B parametros en FP32 (1,664 GiB), lo que preserva la fidelidad de las representaciones visuales.

La distribucion de precision es deliberadamente asimetrica. El embedding N-gram (20,480B parametros, el 69,7% del total) se almacena en affine 4-bit con grupo 32, ocupando 11,921 GiB. El modelo de lenguaje (7,599B) se reparte entre affine 4-bit, 6-bit y 8-bit con grupos 64 y 128, mas secciones en FP16 y FP32. Los tensores U32 (4,270B parametros, 15,906 GiB) corresponden a los metadatos de cuantizacion y escalas. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Generacion de texto y razonamiento multimodal: acepta pares imagen-texto y produce respuestas textuales.
- Procesamiento de imagenes: incluye modulo de vision dedicado en FP32.
- Decodificacion especulativa: la cabeza MTP permite generar varios tokens por paso de inferencia.
- Cuantizacion MLX optimizada para Apple Silicon: ejecutable en el framework MLX.
- Tool calling y function calling: no confirmado en la model card, probable por herencia del modelo base Qwen4.
- Razonamiento multi-paso y agentes: no confirmado en la model card.
- Capacidades multilingues: no disponibles.
- Modo thinking: no confirmado en la model card.

## Casos de uso

- Inferencia local en Mac con memoria unificada: el checkpoint de 36,1 GB cabe en equipos Apple con 64 GB o mas de RAM unificada, permitiendo ejecutar un MoE multimodal sin GPU dedicada.
- Prototipado de asistentes visuales: el modulo de vision en FP32 permite describir imagenes, responder preguntas sobre capturas o extraer informacion de documentos escaneados en local.
- Investigacion sobre cuantizacion mixta: sirve como referencia para estudiar el impacto de distintas precisiones (4, 6, 8 bits, FP16, FP32) en la calidad de un MoE.
- Evaluacion de decodificacion especulativa: la cabeza MTP conservada permite medir el speedup de la generacion multi-token frente a decodificacion autoregresiva clasica.
- Desarrollo de pipelines image-text-to-text offline: util para entornos sin conectividad o con requisitos de privacidad, al no requerir envio de datos a la nube.
- Benchmarking de MLX frente a otras librerias: permite comparar throughput y latencia de MLX con llama.cpp o vLLM sobre el mismo modelo base.
- Experimentacion con embeddings N-gram cuantizados: el 69,7% del checkpoint es una tabla N-gram en 4 bits, util para estudiar el equilibrio entre compresion y calidad de recuperacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada: el checkpoint completo ocupa 36,1 GB; se recomienda al menos 48 GB de memoria unificada, y 64 GB para margen de contexto y cache KV.
- GPU recomendadas: Apple Silicon con memoria unificada (M2 Ultra, M3 Max, M4 Max o superiores). No es compatible con CUDA de forma nativa al estar en formato MLX.
- Cabe en GPU consumer: si, en equipos Apple con 64 GB o mas de memoria unificada. No cabe en RTX 4090 (24 GB) ni en GPUs consumer de 16-24 GB.
- Opciones de despliegue: MLX (libreria nativa), con posibilidad de conversion a GGUF para llama.cpp u Ollama, aunque no se documenta en la model card.
- Latencia y throughput: no disponibles. La cabeza MTP deberia reducir la latencia frente a decodificacion autoregresiva pura, pero no se aportan cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-oQ4h-fp16-mtp | 29,384B (cuantizado) | no disponible | apache-2.0 | safetensors MLX | Cuantizacion mixta con MTP y vision en FP32 |
| Qwen/Qwen4-35B-A3B (base) | ~35B totales, ~3B activos | no disponible | apache-2.0 | safetensors | Modelo original sin cuantizar |
| Otros MoE multimodales de ~30B | no disponible | no disponible | no disponible | no disponible | No se dispone de datos verificables |

No se dispone de informacion suficiente para comparar con alternativas concretas de la misma categoria.

## Limitaciones y advertencias

- Requiere Trust Remote Code activado: el tokenizer y el renderizado de chat ejecutan codigo Python incluido en el repositorio, lo que supone un riesgo de seguridad si no se audita.
- Formato MLX: no es directamente compatible con ecosistemas CUDA (vLLM, TGI) sin conversion previa.
- Cuantizacion agresiva: el embedding N-gram en 4 bits y el modelo de lenguaje en 4-8 bits pueden degradar la calidad frente al modelo base en tareas de recuperacion o razonamiento fino.
- Riesgo de alucinacion: inherente a los modelos de lenguaje; no se documentan mitigaciones especificas.
- Idiomas soportados no declarados: no se puede garantizar un rendimiento multilingue sin evaluacion previa.
- Contexto maximo no documentado: impide planificar casos de uso con ventanas largas.
- Sesgos: no se documentan sesgos conocidos del modelo base ni de la cuantizacion.
- Uso comercial: la licencia apache-2.0 lo permite, pero conviene verificar las condiciones del modelo base Qwen4-35B-A3B.
- Popularidad baja: 299 descargas y 2 likes en el momento de la ficha, lo que limita la validacion comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/chimpanzeetaxidriver/Qwen4-35B-A3B-oQ4h-fp16-mtp
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Herramienta oQ (oMLX): https://github.com/jundot/omlx
