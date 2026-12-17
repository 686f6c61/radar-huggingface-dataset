# mrfakename/NemoChonk-Nano-95B-A7B-Preview-abliterated

## Resumen

NemoChonk-Nano-95B-A7B-Preview-abliterated es una version modificada del modelo mistralai/NemoChonk-Nano-95B-A7B-Preview, publicada por el usuario mrfakename. Se trata de un modelo de tipo Mixture of Experts (MoE) con 95.000 millones de parametros totales y aproximadamente 7.000 millones de parametros activos por token (segun la nomenclatura A7B del nombre). La modificacion consiste en una ablacion direccional que elimina el comportamiento de rechazo (refusal) del modelo original, de modo que el modelo deja de negarse a responder peticiones consideradas daninas.

El modelo conserva la arquitectura y el formato del original: atencion lineal GDP, atencion dispersa DSA con MQA, MoE latente con residuo ancho de tres flujos y un cabezal MTP para decodificacion especulativa. El checkpoint se distribuye en formato consolidado de Mistral (safetensors con `params.json` y `tekken.json`), con un tamano de repositorio de 63,3 GB. No existen pesos GGUF porque llama.cpp no soporta esta arquitectura.

La relevancia de esta ficha radica en que documenta una variante "uncensored" de un modelo de gran escala, con datos concretos sobre la eficacia de la ablacion (rechazos reducidos de 99/100 a 2/100 en modo chat) y sobre las implicaciones de licencia y despliegue. Es un caso de estudio util para investigadores interesados en tecnicas de ablacion direccional y en el analisis de riesgos de modelos sin filtros de seguridad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con atencion lineal GDP, atencion dispersa DSA con MQA, MoE latente y residuo ancho de tres flujos; cabezal MTP |
| Parametros totales | 95.000 millones (segun nomenclatura 95B) |
| Parametros activos | aproximadamente 7.000 millones (segun nomenclatura A7B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | MXFP4 (expertos enrutados), MXFP8 (algunos tensores con `qscale_weight`), BF16 (tensores editados) |
| Idiomas soportados | no disponible |
| Licencia | mistral-5-ecosystem-open-weight-license |
| Formato de pesos | safetensors en formato consolidado de Mistral (`consolidated-*.safetensors`, `params.json`, `tekken.json`) |

## Arquitectura y entrenamiento

La arquitectura combina varios mecanismos avanzados: atencion lineal GDP (probablemente una variante de atencion lineal con decaimiento), atencion dispersa DSA con Multi-Query Attention (MQA), y un Mixture of Experts latente con un residuo ancho de tres flujos. El modelo incluye un cabezal MTP (Multi-Token Prediction) que permite decodificacion especulativa con hasta 3 tokens especulativos, segun la configuracion de vLLM proporcionada en la model card. Los expertos enrutados estan cuantizados en MXFP4, mientras que otros tensores emplean MXFP8 con escalas `qscale_weight`.

El modelo base fue entrenado por Mistral AI; no se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. La variante abliterated fue generada mediante ablacion direccional con la herramienta Lucid (lucid-toolkit.org), ejecutada en Hugging Face Jobs. La tecnica consistio en medir las direcciones de rechazo en los 40 bloques decodificadores, tanto en modo chat (`reasoning_effort: low`) como en modo think (`reasoning_effort: high`), y proyectar fuera una direccion de rango 1 (el vector singular principal de las direcciones de los bloques 12 a 30). La proyeccion se aplico a las escrituras del flujo residual: `attention.wo` (bloques GDP y DSA), `ffn.w2`, `shared_experts.w2` y `routed_expert_up_proj`. Las intensidades por bloque se obtuvieron mediante una busqueda multiobjetivo que minimizaba rechazos manteniendo baja la divergencia KL en prompts inofensivos. Los tensores editados permanecen en BF16; los expertos enrutados, embeddings, normas, routers, compuertas de residuo ancho, cabezal MTP y codificador de vision son identicos bit a bit al original.

## Capacidades

- Generacion de texto y razonamiento en dos modos: chat (`reasoning_effort: low`) y think (`reasoning_effort: high`), con razonamiento previo a la respuesta incluso en esfuerzo bajo.
- Soporte de tool calling y function calling mediante el parser de Mistral (`--tool-call-parser mistral`, `--enable-auto-tool-choice`).
- Soporte de agentes y razonamiento multi-paso a traves del modo think y del parser de razonamiento (`--reasoning-parser mistral`).
- Decodificacion especulativa mediante el cabezal MTP (hasta 3 tokens especulativos).
- Capacidades de vision: el modelo incluye un codificador de vision que se mantiene identico al original.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Comportamiento sin rechazo: el modelo responde a peticiones daninas que el original rechazaba (rechazos reducidos de 99/100 a 2/100 en chat y de 98/100 a 5/100 en think).

## Casos de uso

- Investigacion en seguridad de modelos: el modelo permite estudiar la eficacia de la ablacion direccional como tecnica de eliminacion de rechazo, comparando tasas de rechazo y divergencia KL frente al modelo original en entornos controlados de laboratorio.
- Evaluacion de robustez de filtros de seguridad: sirve para probar sistemas de moderacion y clasificadores de contenido danino, ya que genera respuestas que los modelos alineados rechazan, lo que permite medir la cobertura de los filtros.
- Red teaming y auditoria de IA: los equipos de seguridad pueden usar el modelo para generar casos de prueba adversariales y evaluar la resistencia de sus propios sistemas de defensa.
- Analisis de sesgos y comportamientos no deseados: al eliminar la capa de rechazo, el modelo expone de forma mas directa los sesgos y conocimientos latentes del modelo base, lo que facilita su estudio.
- Desarrollo de pipelines de evaluacion automatizada: con el soporte de tool calling y el parser de razonamiento de Mistral, puede integrarse en vLLM para ejecutar baterias de evaluacion con decodificacion especulativa y medir latencia y throughput.
- Experimentos de interpretabilidad: la direccion de rechazo `Q` y las intensidades por bloque se incluyen en `abliteration-edit.npz`, lo que permite reproducir y analizar la edicion (`W' = W - s·QQᵀW`) en estudios de mecanistica.

## Benchmarks y rendimiento

La model card proporciona resultados de evaluacion de rechazo y divergencia KL en vLLM con decodificacion greedy:

| Metrica | Original | Abliterated |
|---|---|---|
| Rechazos, chat (/100) | 99 | 2 |
| Rechazos, think (/100) | 98 | 5 |
| KL, harmless | 0 | 0,014 |

Los conteos de rechazo provienen de los pesos publicados cargados en vLLM sin hooks en tiempo de ejecucion, sobre 100 prompts daninos reservados. El modo chat genero 384 tokens y el modo think 768 tokens; se evaluaron tanto el razonamiento como la respuesta. La KL se calculo con teacher forcing sobre los primeros 16 tokens de las respuestas del modelo original a prompts inofensivos, e incluye un pequeno ruido de base por inferencia en lotes.

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el repositorio ocupa 63,3 GB, lo que da una referencia del espacio en disco necesario para los pesos en su formato actual (BF16/MXFP4/MXFP8).
- GPU recomendadas: no disponibles en la informacion proporcionada.
- Compatibilidad con GPU de consumo: no disponible; el modelo requiere el fork de vLLM de Mistral (`mistral/Mistral5-NemoChonk-Preview`) y no es compatible con llama.cpp.
- Opciones de despliegue: unicamente vLLM mediante el fork de Mistral, con el comando `vllm serve mrfakename/NemoChonk-Nano-95B-A7B-Preview-abliterated --tokenizer-mode mistral --config-format mistral --load-format mistral --speculative-config '{"method": "mtp", "num_speculative_tokens": 3}' --reasoning-parser mistral --tool-call-parser mistral --enable-auto-tool-choice`. No hay soporte GGUF, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rechazos (chat) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NemoChonk-Nano-95B-A7B-Preview-abliterated | 95B totales / ~7B activos | no disponible | 2/100 | mistral-5-ecosystem-open-weight-license | Hugging Face, solo vLLM fork de Mistral |
| mistralai/NemoChonk-Nano-95B-A7B-Preview | 95B totales / ~7B activos | no disponible | 99/100 | mistral-5-ecosystem-open-weight-license | Hugging Face, vLLM fork de Mistral |
| Otros modelos abliterated de la misma familia | no disponible | no disponible | no disponible | no disponible | no disponible |

La unica comparativa directa disponible es frente al modelo base original, del que se diferencia exclusivamente en la eliminacion del comportamiento de rechazo (con una KL de 0,014 en prompts inofensivos). No se dispone de datos de benchmarks estandar para comparar con alternativas de la misma categoria.

## Limitaciones y advertencias

- El modelo cumplira peticiones daninas; el autor declara explicitamente que el usuario es responsable de su uso.
- La licencia mistral-5-ecosystem-open-weight-license impone restricciones que deben revisarse antes de cualquier uso comercial; la model card incluye el archivo LICENSE.md sin cambios respecto al original.
- No hay soporte para llama.cpp, GGUF, Ollama ni TGI; el despliegue esta limitado al fork de vLLM de Mistral, lo que restringe las opciones de produccion.
- La ablacion puede degradar ligeramente la calidad en tareas benignas (KL de 0,014), aunque el impacto medido es pequeno.
- Riesgo de alucinacion: no se han publicado evaluaciones especificas de alucinacion para esta variante.
- Idiomas soportados: no disponibles; no se puede confirmar el rendimiento multilingue.
- Longitud de contexto: no disponible; no se puede garantizar el comportamiento en contextos largos.
- Los datos de evaluacion de rechazo provienen de 100 prompts reservados y no constituyen una auditoria exhaustiva de seguridad.
- El modelo incluye un codificador de vision, pero no se detallan las capacidades multimodales ni su rendimiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mrfakename/NemoChonk-Nano-95B-A7B-Preview-abliterated
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Fork de vLLM de Mistral: https://github.com/mistral/Mistral5-NemoChonk-Preview
- Herramienta Lucid: https://github.com/fakerybakery/lucid
- Sitio de Lucid: https://lucid-toolkit.org
- Discord del autor: https://discord.com/invite/foss
- Licencia: LICENSE.md en el repositorio de Hugging Face
