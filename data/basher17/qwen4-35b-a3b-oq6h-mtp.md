# Basher17/Qwen4-35B-A3B-oQ6h-mtp

## Resumen

Qwen4-35B-A3B-oQ6h-mtp es una cuantizacion mixta del modelo base Qwen/Qwen4-35B-A3B, publicada por el usuario Basher17 en Hugging Face. Se trata de un checkpoint en formato MLX (Apple Silicon) generado con la herramienta oQ (oMLX v0.8.6rc1), que aplica cuantizacion de precision mixta con el objetivo de reducir el peso en disco y en memoria manteniendo la calidad de los pesos mas sensibles. El modelo hereda la arquitectura MoE del Qwen4-35B-A3B original, con 31.389 millones de parametros totales segun el recuento real de safetensors.

La relevancia de esta ficha es doble: por un lado, documenta una variante cuantizada de un modelo Qwen4 de tipo MoE con cabeza MTP (multi-token prediction) y modulo de vision, pensada para inferencia local en hardware Apple; por otro, sirve de ejemplo de hasta donde llega la cuantizacion mixta actual, con un promedio efectivo de 12,399 bits por peso en el checkpoint completo. El repo ocupa 48,7 GB y esta etiquetado como 6-bit, aunque la distribucion real de bits es heterogenea.

No hay informacion publicada sobre la licencia, los idiomas soportados ni el pipeline en la metadata de Hugging Face. Los datos tecnicos disponibles proceden de la model card del autor y del recuento de safetensors.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE transformer (qwen4_moe) con cabeza MTP y modulo de vision, segun tags y desglose de la model card |
| Parametros totales | 31.389.186.707 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Mixta: affine 6-bit grupo 64, affine 8-bit grupo 128, affine 8-bit grupo 64, BF16, U32, N-gram affine 6-bit grupo 32 |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (libreria mlx) |
| Bits efectivos por peso | 22,536 excluyendo la tabla de embeddings N-gram; 12,399 en el checkpoint completo |
| Tamano del repo | 48,7 GB (45,309 GiB de pesos) |

## Arquitectura y entrenamiento

El modelo base es Qwen/Qwen4-35B-A3B, un transformer de tipo mixture-of-experts con el tag qwen4_moe. Segun el desglose de almacenamiento de la model card, el checkpoint cuantizado incluye cuatro componentes: el modelo de lenguaje (9,604B de pesos logicos, 27,125 GiB), una tabla de embeddings N-gram de 20,480B de pesos logicos (16,690 GiB), un modulo de vision de 0,447B (0,832 GiB) y una cabeza MTP de 0,859B (0,663 GiB). La presencia de MTP sugiere soporte de prediccion multi-token, una tecnica de decodificacion especulativa que puede acelerar la generacion. El modulo de vision indica capacidades multimodales de entrada de imagen.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO, ya que la model card del cuantizador no los detalla y no se ha proporcionado la del modelo base. La innovacion tecnica documentada es la propia cuantizacion mixta: el autor asigna BF16 a 0,973B de pesos (3,101%), U32 a 6,275B (19,990%, probablemente tablas de embeddings o parametros que no toleran cuantizacion), y el grueso del almacenamiento va a la tabla N-gram en 6-bit grupo 32 (65,247% de los pesos logicos). El resto se reparte entre affine 6-bit y 8-bit con distintos tamanos de grupo.

## Capacidades

- Generacion de texto y razonamiento: heredadas del modelo base Qwen4-35B-A3B, aunque no se detallan en la informacion disponible.
- Procesamiento de vision: el checkpoint incluye un modulo de vision de 0,447B de parametros, lo que indica capacidad de entrada de imagenes.
- Prediccion multi-token: la cabeza MTP de 0,859B permite decodificacion especulativa y potencialmente mayor throughput.
- Tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Modo thinking: no disponible en la informacion proporcionada.

## Casos de uso

- Inferencia local en Apple Silicon: el formato MLX y la cuantizacion mixta estan pensados para ejecutarse en Macs con memoria unificada; un equipo con 64 GB o mas podria cargar el checkpoint de 45,3 GiB, aunque con poco margen para el contexto y el KV cache.
- Prototipado de aplicaciones multimodales: el modulo de vision permite experimentar con tareas de imagen y texto en local sin depender de APIs externas, util para validar ideas antes de pasar a produccion.
- Investigacion sobre cuantizacion: el desglose detallado de bits por componente convierte este checkpoint en un caso de estudio para medir el impacto de la cuantizacion mixta en calidad y velocidad frente al modelo base en BF16.
- Generacion de texto asistida en escritorio: para tareas de redaccion, resumen o chat en una maquina local, siempre que el hardware Apple tenga memoria suficiente para el checkpoint y el contexto.
- Evaluacion de decodificacion especulativa: la cabeza MTP permite comparar latencia y throughput frente a la decodificacion autoregresiva estandar en el mismo hardware.
- Pruebas de regresion de pipelines MLX: util para equipos que desarrollan con la libreria MLX y necesitan un modelo grande cuantizado como referencia de integracion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: el checkpoint ocupa 45,309 GiB en pesos; se necesita memoria adicional para el KV cache y las activaciones, por lo que un equipo con 64 GB de memoria unificada es el minimo practico y 96 GB o 128 GB dan mas margen.
- GPU recomendadas: el formato es MLX, orientado a Apple Silicon (series M1, M2, M3, M4 en configuraciones Pro, Max o Ultra). No es un checkpoint pensado para CUDA.
- Compatibilidad con GPU consumer: en el ecosistema Apple, cabe en Mac Studio y MacBook Pro con memoria unificada alta; en GPUs NVIDIA consumer no es directamente utilizable sin conversion de formato.
- Opciones de despliegue: libreria MLX y herramientas compatibles con MLX; no se documenta soporte de vLLM, llama.cpp, Ollama o TGI para este checkpoint concreto.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Basher17/Qwen4-35B-A3B-oQ6h-mtp | 31,389B | no disponible | safetensors MLX | no disponible | Cuantizacion mixta, 12,399 bits/peso efectivos |
| Qwen/Qwen4-35B-A3B (base) | no disponible | no disponible | no disponible | no disponible | Modelo original en precision completa; referencia de calidad |
| Otras cuantizaciones del mismo base | no disponible | no disponible | no disponible | no disponible | No se han identificado en la informacion proporcionada |

La comparativa con alternativas de la misma categoria no puede completarse con los datos disponibles; solo se conoce el modelo base del que deriva.

## Limitaciones y advertencias

- La cuantizacion mixta introduce perdida de precision respecto al modelo base; el impacto exacto en calidad no esta documentado en la model card.
- El checkpoint esta en formato MLX y no es portable directamente a ecosistemas CUDA sin conversion, lo que limita su uso en servidores con GPU NVIDIA.
- La licencia no aparece en la metadata de Hugging Face; antes de un uso comercial es imprescindible verificar la licencia del modelo base Qwen/Qwen4-35B-A3B.
- No se han publicado datos de sesgos, riesgo de alucinacion ni evaluaciones de seguridad para esta cuantizacion concreta.
- El repo tiene 0 descargas y 1 like en el momento de la consulta, por lo que no hay validacion comunitaria de su calidad o estabilidad.
- El uso de U32 en el 19,99% de los pesos logicos sugiere que parte del checkpoint no se beneficia de la compresion, lo que explica el tamano relativamente alto del repo.
- No hay informacion sobre idiomas soportados; no debe asumirse un rendimiento multilingue sin evaluacion previa.

## Enlaces

- Hugging Face: https://huggingface.co/Basher17/Qwen4-35B-A3B-oQ6h-mtp
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Herramienta de cuantizacion oQ (oMLX): https://github.com/jundot/omlx
