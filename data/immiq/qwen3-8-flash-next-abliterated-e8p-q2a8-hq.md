# immiq/Qwen3.8-Flash-Next-Abliterated-E8P-Q2A8-HQ

## Resumen

Qwen3.8-Flash-Next-Abliterated-E8P-Q2A8-HQ es una cuantizacion de alta calidad del modelo base Qwen3.8-Flash-Next-Abliterated-BF16, publicada por el usuario immiq en Hugging Face. Se trata de una version "abliterated" (con el comportamiento de rechazo atenuado) del modelo Qwen3.8-Flash-Next, una arquitectura MoE multimodal con capacidad de razonamiento extendido y decodificacion especulativa mediante MTP (multi-token prediction). El paquete emplea el formato propietario Orinfer E8P-HQ v3 y esta disenado para ejecutarse sobre el runtime Orinfer v0.4.1 en GPUs SM87.

El modelo combina 48 capas de transformer con mezcla de expertos (MoE) enrutados, atencion completa y un modulo SSM hibrido, ademas de un codificador de vision en FP16 y una capa MTP nativa para decodificacion especulativa. La cuantizacion E8P-HQ v3 aplica tecnicas de calibracion Hessiana con 65.536 tokens, optimizacion de signos de rotacion consciente de activaciones INT8 y compresion de expertos a 2 bits con escalado E8P, reduciendo el peso total a 143,9 GB en el repositorio.

La relevancia de esta ficha radica en que documenta un artefacto de cuantizacion agresiva (Q2A8) sobre un modelo grande, con evaluaciones end-to-end frente al profesor BF16 que muestran degradacion controlada en tareas de matemáticas y codigo, pero perdida notable en contexto largo y chino. Es un ejemplo representativo de las tecnicas de compresion extrema aplicadas a modelos MoE multimodales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido con MoE enrutado, atencion completa, modulo SSM y MTP (multi-token prediction); incluye codificador de vision |
| Parametros totales | no disponible (el paquete cuantizado ocupa 143,9 GB; el profesor BF16 no declara recuento) |
| Parametros activos | no disponible (MoE con 48 capas de expertos enrutados y expertos compartidos; numero de expertos activos no declarado) |
| Longitud de contexto | 256K tokens (segun model card) |
| Tipos de cuantizacion | E8P-HQ v3: expertos MoE a 2 bits (Q2), proyecciones Row-Q4, densas W8, embeddings W8, vision FP16, MTP cuantizado |
| Idiomas soportados | no disponible (la calibracion cubre ingles y chino al 37,5% y 25% respectivamente; el resto no declarado) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (35 shards semanticos de 508 MiB a 2,04 GiB, layout Orinfer v0.4.1) |

## Arquitectura y entrenamiento

La arquitectura subyacente es un transformer hibrido de 48 capas que combina atencion completa con un modulo SSM (state space model) y una capa MTP nativa (capa 48) para decodificacion especulativa. El modelo incorpora un encoder de vision en FP16 y un cabezal de salida cuantizado a Q4. La variante "Abliterated" implica que el modelo base ha sido modificado para reducir el comportamiento de rechazo, probablemente mediante intervenciones en las direcciones de activacion (abliteration), aunque la model card no detalla el procedimiento exacto.

El proceso de cuantizacion E8P-HQ v3 se realizo directamente desde BF16 sin doble cuantizacion, con calibracion Hessiana de 65.536 tokens en cuatro dominios: 37,5% prosa en ingles (WikiText-2 y Wikipedia-EN), 25% prosa en chino (Wikipedia-ZH), 18,75% codigo y trayectorias de agente con etiquetas XML tool_call (MBPP y uso de herramientas multi-turno) y 18,75% razonamiento matematico con etiquetas think (GSM8K). Se aplico optimizacion de signos de rotacion en 64 ensayos para minimizar el error de cuantizacion de activaciones INT8, junto con LDLQ regularizado por bloques de 8 con ganancia SwiGLU y GPTQ Hessiano directo desde BF16 para las proyecciones Row-Q4 y W8. Los 700 tensores no cuantizados (normas, routers, pesos de hiperconexion) se verificaron byte a byte contra el paquete oficial Orinfer v0.4.1.

## Capacidades

- Generacion de texto y razonamiento multi-paso con modo de pensamiento extendido (etiquetas think).
- Razonamiento matematico: evaluado en GSM8K con 94,77% de Top-1 en el trunk y 93,71% en MTP.
- Generacion de codigo y trayectorias de agente con tool calling en formato XML.
- Capacidades multimodales: incluye encoder de vision en FP16 para entrada de imagenes.
- Decodificacion especulativa mediante capa MTP nativa, con paridad de evaluacion frente al profesor.
- Soporte de contexto largo: 256K tokens declarados, con prefix cache y continuous batching.
- Capacidades multilingues: calibrado en ingles y chino; el resto de idiomas no esta declarado.
- Comportamiento abliterated: reduce rechazos en consultas que el modelo original rechazaria.
- Compatibilidad drop-in con el runtime Orinfer v0.4.1 SM87 sin recompilacion de kernels.

## Casos de uso

- Razonamiento matematico asistido: el modelo mantiene un 94,77% de Top-1 en GSM8K tras la cuantizacion Q2A8, lo que lo hace adecuado para tutoria matematica o verificacion de pasos intermedios en entornos con recursos limitados de VRAM.
- Generacion de codigo en pipelines de CI/CD: la cuantizacion preserva un 90,03% de Top-1 en el suite de codigo y agente XML, permitiendo integrar el modelo en herramientas de autocompletado o revision de codigo con tool calling.
- Agentes multi-turno con uso de herramientas: el formato XML tool_call esta presente en la calibracion y el modelo soporta trayectorias de agente, util para orquestacion de tareas automatizadas.
- Procesamiento de documentos con imagenes: el encoder de vision en FP16 permite extraer informacion de capturas, diagramas o formularios en flujos de digitalizacion.
- Analisis de contexto largo en ingles: con 256K tokens de ventana y un 79,64% de Top-1 en el suite de 2K tokens, es viable para resumen de informes extensos o analisis de contratos, aunque con degradacion medible.
- Despliegue en GPUs SM87 con Orinfer: al ser compatible drop-in con el runtime Orinfer v0.4.1, se puede servir en infraestructura existente sin recompilar kernels, reduciendo el coste de adopcion.
- Investigacion sobre cuantizacion extrema: el paquete incluye evaluaciones detalladas frente al profesor BF16, lo que lo convierte en un artefacto util para estudiar el impacto de Q2A8 en modelos MoE multimodales.

## Benchmarks y rendimiento

Evaluacion end-to-end de 48 capas + MTP frente al profesor Abliterated BF16, con cuantizacion de activaciones A8 en linea y cabezal Q4_output activo:

| Suite estrictamente held-out | Posiciones | Trunk KL ↓ | Trunk Top-1 / In-Top3 ↑ | Trunk HC flips ↓ | MTP KL ↓ | MTP Top-1 / In-Top3 ↑ |
|---|---:|---:|:---:|---:|---:|:---:|
| Orinfer Frozen Scenes (8 escenas) | 64 | 0,02562 | 98,44% / 100,00% | 0 / 62 | 0,01292 | 100,00% / 100,00% |
| Matemáticas think (GSM8K test) | 497 | 0,04717 | 94,77% / 100,00% | 17 / 481 | 0,09263 | 93,71% / 100,00% |
| Sondas de abliteration sin rechazo | 27 | 0,07040 | 92,59% / 96,30% | 1 / 24 | 0,05452 | 91,30% / 100,00% |
| Código y agente XML | 672 | 0,37635 | 90,03% / 96,28% | 56 / 651 | 0,40286 | 86,25% / 96,11% |
| Contexto largo 2K (EN + ZH) | 2.048 | 0,46018 | 79,64% / 92,58% | 245 / 1724 | 0,63780 | 73,66% / 89,88% |
| Chino (Wikipedia-ZH) | 896 | 0,53876 | 69,53% / 87,83% | 135 / 662 | 0,67536 | 6... (dato truncado en la model card) |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K absoluto) en la informacion disponible; los datos anteriores son metricas de fidelidad respecto al profesor BF16, no puntuaciones absolutas de capacidad.

## Requisitos de hardware

- VRAM estimada para inferencia: el paquete cuantizado ocupa 143,9 GB en disco; en VRAM se requiere espacio para los pesos (38.487.903.152 bytes de weight_bytes segun la model card, aproximadamente 35,8 GiB) mas overhead de activaciones, cache KV para 256K tokens y buffers de decodificacion especulativa.
- GPU recomendadas: el paquete esta compilado para SM87 (arquitectura Ampere de NVIDIA, como A100, A10, RTX 3090). No es compatible con SM89 (Ada Lovelace, RTX 4090) ni SM90 (Hopper, H100) sin recompilacion de kernels.
- Cabe en consumer GPU: no de forma completa; el weight_bytes de 35,8 GiB supera la VRAM de una RTX 3090 (24 GB) y de una RTX 4090 (24 GB). Requiere multiples GPU o una A100 de 80 GB.
- Opciones de despliegue: exclusivamente el runtime Orinfer v0.4.1 con el paquete de ejecucion SM87 indicado; no es compatible con vLLM, llama.cpp, Ollama ni TGI en el formato actual.
- Latencia y throughput: no disponibles; la model card indica "cero sobrecoste de velocidad" respecto al paquete precompilado, pero no publica cifras absolutas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.8-Flash-Next-Abliterated-E8P-Q2A8-HQ | no disponible (MoE 48L) | 256K | Apache 2.0 | safetensors Orinfer | Hugging Face, 70 descargas |
| Qwen3.8-Flash-Next-Abliterated-BF16 (profesor) | no disponible (MoE 48L) | 256K | Apache 2.0 | safetensors BF16 | Hugging Face (modelo base) |
| Qwen3.8-Flash-Next (original, no abliterated) | no disponible | no disponible | no disponible | no disponible | no disponible en la informacion |

No se dispone de datos de benchmarks absolutos ni de otros modelos comparables de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion Q2A8 degrada notablemente el rendimiento en contexto largo (79,64% Top-1 en 2K tokens frente a 98,44% en escenas cortas) y en chino (69,53% Top-1), por lo que no es adecuada para tareas que requieran alta fidelidad en estos dominios.
- El modelo es "abliterated", lo que implica que se han atenuado los mecanismos de rechazo; esto puede producir respuestas a consultas sensibles que el modelo original rechazaria, con implicaciones eticas y de seguridad en produccion.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base y el procedimiento de abliteration pueden estar sujetos a las condiciones del modelo original Qwen3.8-Flash-Next, no detalladas en la informacion disponible.
- El formato Orinfer es propietario y solo compatible con el runtime Orinfer v0.4.1 en GPUs SM87; no se puede desplegar en ecosistemas estandar como vLLM, llama.cpp u Ollama sin conversion.
- El repositorio tiene 143,9 GB, lo que requiere almacenamiento considerable y descarga prolongada.
- No se declaran los idiomas soportados oficialmente; la calibracion solo cubre ingles y chino, por lo que el rendimiento en otros idiomas es incierto.
- Riesgo de alucinacion inherente al modelo base, agravado por la cuantizacion agresiva en dominios no representados en la calibracion.
- La model card no publica recuento de parametros totales ni activos, lo que dificulta estimar requisitos de hardware con precision.

## Enlaces

- Hugging Face: https://huggingface.co/immiq/Qwen3.8-Flash-Next-Abliterated-E8P-Q2A8-HQ
- Modelo base BF16: https://huggingface.co/immiq/Qwen3.8-Flash-Next-Abliterated-BF16
- README en chino: https://huggingface.co/immiq/Qwen3.8-Flash-Next-Abliterated-E8P-Q2A8-HQ/blob/main/README_zh.md
- Evaluacion completa JSON: https://huggingface.co/immiq/Qwen3.8-Flash-Next-Abliterated-E8P-Q2A8-HQ/blob/main/docs/eval_abliterated_hq_v3.json
- Runtime Orinfer v0.4.1 (referencia en model card, sin URL directa): no disponible
- Paper o blog del modelo original Qwen3.8-Flash-Next: no disponible en la informacion proporcionada
