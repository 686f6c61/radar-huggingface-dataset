# mrfakename/NemoChonk-Flash-422B-A24B-Preview-abliterated

## Resumen

NemoChonk-Flash-422B-A24B-Preview-abliterated es una version modificada del modelo base mistralai/NemoChonk-Flash-422B-A24B-Preview, publicado por el usuario mrfakename. Se trata de un modelo de lenguaje de tipo Mixture-of-Experts (MoE) con 422.000 millones de parametros totales y 24.000 millones de parametros activos por token, al que se ha aplicado una tecnica de "abliteration" (ablacion direccional) para eliminar el comportamiento de rechazo (refusal) ante peticiones daninas.

La modificacion se realizo con la herramienta Lucid sobre el checkpoint original, manteniendo intactos el formato de ficheros (formato consolidado de Mistral, con `params.json` y `tekken.json`), la cuantizacion de los expertos enrutados (MXFP4), el encoder de vision, los embeddings, las normas, los routers y la cabeza MTP. El resultado es un modelo que reduce las tasas de rechazo del 99/100 al 6/100 en modo chat y al 5/100 en modo think, con una divergencia KL de solo 0,015 sobre prompts inofensivos.

Su relevancia radica en que permite ejecutar el modelo base sin filtros de seguridad integrados, algo util para investigacion sobre alineamiento, red teaming y evaluacion de sesgos, aunque con implicaciones eticas y legales importantes. El modelo conserva la licencia original Mistral 5 Ecosystem Open-Weight License.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE) con bloques GDP y DSA, cabeza MTP y encoder de vision |
| Parametros totales | 422B |
| Parametros activos | 24B (A24B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | MXFP4 en expertos enrutados; BF16 en tensores editados y resto de componentes |
| Idiomas soportados | no disponible |
| Licencia | mistral-5-ecosystem-open-weight-license (other) |
| Formato de pesos | Safetensors consolidados (formato Mistral: `consolidated-*.safetensors`, `params.json`, `tekken.json`) |

## Arquitectura y entrenamiento

El modelo parte de mistralai/NemoChonk-Flash-422B-A24B-Preview, un transformer Mixture-of-Experts de 52 bloques decodificadores con 422B parametros totales y 24B activos. Incluye bloques de atencion de tipo GDP y DSA, una cabeza de prediccion multi-token (MTP) para decodificacion especulativa, expertos compartidos (`shared_experts`) y expertos enrutados cuantizados en MXFP4, ademas de un encoder de vision. El entrenamiento original, la composicion del dataset y el proceso de alineamiento del modelo base no se detallan en la informacion disponible.

La innovacion tecnica de esta version es la ablacion direccional aplicada con Lucid: se midieron direcciones de rechazo en los 52 bloques decodificadores usando prompts de chat (`reasoning_effort: low`) y think (`reasoning_effort: high`), y se comprobo que chat y think comparten la misma direccion (coseno aproximadamente 1,0). Se tomo el vector singular principal de las direcciones de los bloques 16 a 38 y se proyecto fuera de las escrituras al flujo residual en los bloques editados: `attention.wo` (GDP y DSA), `ffn.w2` denso, `shared_experts.w2` y `routed_expert_up_proj`. Las intensidades por bloque se obtuvieron mediante una busqueda multiobjetivo que minimizaba rechazos manteniendo baja la KL en prompts inofensivos. Los bloques 38 a 51 no se tocaron y los 64 tensores editados permanecen en BF16.

## Capacidades

- Generacion de texto y razonamiento en modo chat y modo think (con etiquetas think internas), con `reasoning_effort` configurable (low/high).
- Soporte de tool calling y function calling mediante los parsers `mistral` integrados en vLLM.
- Razonamiento multi-paso y comportamiento agentico (el modelo razona antes de responder incluso en esfuerzo bajo).
- Capacidades de vision gracias al encoder de vision del modelo base (intacto tras la ablacion).
- Decodificacion especulativa mediante la cabeza MTP (`num_speculative_tokens: 3`).
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Comportamiento sin rechazo: el modelo cumple con peticiones daninas (con las implicaciones eticas correspondientes).

## Casos de uso

- Investigacion sobre alineamiento y refusal: permite estudiar como se representa el rechazo en modelos MoE de gran escala comparando el modelo original con la version abliterada, gracias a que la edicion es un cambio rank-1 documentado en `abliteration-edit.npz`.
- Red teaming y evaluacion de seguridad: util para generar respuestas no filtradas en pruebas controladas de robustez de sistemas de moderacion, midiendo tasas de rechazo con prompts held-out.
- Evaluacion de sesgos y comportamiento toxico: al eliminar el rechazo, se pueden medir de forma mas directa las tendencias del modelo base ante contenidos sensibles, con fines academicos.
- Despliegue en pipelines de agentes con tool calling: el modelo conserva el soporte de function calling y el parser Mistral en vLLM, por lo que puede integrarse en flujos agenticos multi-paso donde se requiera baja tasa de rechazo.
- Analisis multimodal: el encoder de vision intacto permite tareas de comprension de imagen y texto en entornos de investigacion.
- Benchmarking de decodificacion especulativa: la cabeza MTP permite medir ganancias de throughput con `num_speculative_tokens: 3` en configuraciones tensor-parallel.
- Estudio de trade-offs de edicion: el fichero `abliteration-edit.npz` (direccion Q y escalas por bloque) permite reproducir y variar la intensidad de la ablacion para analizar el compromiso entre rechazo y KL.

## Benchmarks y rendimiento

Resultados publicados por el autor (vLLM, decodificacion greedy, pesos publicados sin hooks en runtime):

| Metrica | Original | Abliterated |
|---|---|---|
| Rechazos, chat (/100) | 99 | 6 |
| Rechazos, think (/100) | 99 | 5 |
| KL, harmless | 0 | 0,015 |

Los 100 prompts son peticiones daninas held-out. En modo chat se generaron 384 tokens y en modo think 768. La KL se calcula con teacher forcing sobre los primeros 16 tokens de las respuestas del modelo original a prompts inofensivos, e incluye un pequeno ruido de base por inferencia en batch. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; el repositorio ocupa 258,3 GB en safetensors consolidados, lo que da una cota inferior del orden de 260 GB para cargar los pesos en BF16/MXFP4 sin overhead.
- GPU recomendadas segun el autor: 4xH200, 8xH100 o 2xB200, con `--tensor-parallel-size 4` en el ejemplo de vLLM.
- No cabe en GPU de consumo (RTX 4090, etc.) por el tamano del checkpoint.
- Opciones de despliegue: fork de vLLM de Mistral (`mistral/Mistral5-NemoChonk-Preview`) con `--tokenizer-mode mistral --config-format mistral --load-format mistral`; no hay GGUF abliterado disponible todavia.
- Latencia y throughput estimados: no disponibles; se recomienda usar decodificacion especulativa con MTP (`num_speculative_tokens: 3`) para mejorar el throughput.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rechazos (chat) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NemoChonk-Flash-422B-A24B-Preview (original) | 422B totales / 24B activos | no disponible | 99/100 | Mistral 5 Ecosystem Open-Weight | Hugging Face (mistralai) |
| NemoChonk-Flash-422B-A24B-Preview-abliterated | 422B totales / 24B activos | no disponible | 6/100 | Mistral 5 Ecosystem Open-Weight | Hugging Face (mrfakename) |
| NemoChonk-Nano-95B-A7B-Preview-abliterated | 95B totales / 7B activos | no disponible | no disponible | Mistral 5 Ecosystem Open-Weight | Hugging Face (mrfakename) |

La comparativa se limita a la familia NemoChonk; no se dispone de datos de otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo cumple con peticiones daninas: el autor advierte explicitamente que "this model will comply with harmful requests" y que el usuario es responsable de su uso.
- Riesgo elevado de generar contenido ilegal, danino o sesgado; no es apto para despliegue en produccion orientado a usuarios finales sin moderacion adicional.
- La ablacion puede degradar ligeramente la calidad en tareas benignas (KL de 0,015 sobre prompts inofensivos), aunque el impacto medido es bajo.
- La licencia Mistral 5 Ecosystem Open-Weight License impone restricciones de uso comercial; es necesario revisar el fichero LICENSE.md incluido.
- No hay GGUF abliterado disponible, lo que limita el despliegue en entornos con llama.cpp u Ollama.
- La longitud de contexto y los idiomas soportados no estan documentados en la informacion disponible.
- Requiere hardware de datacenter (multitud de H200/H100/B200), no apto para GPU de consumo.
- El proceso de ablacion se realizo sobre el checkpoint original de Mistral; cualquier cambio de version del modelo base invalida la edicion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mrfakename/NemoChonk-Flash-422B-A24B-Preview-abliterated
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Flash-422B-A24B-Preview
- Modelo hermano: https://huggingface.co/mrfakename/NemoChonk-Nano-95B-A7B-Preview-abliterated
- Fork de vLLM de Mistral: https://github.com/mistral/Mistral5-NemoChonk-Preview
- Lucid (herramienta de abliteracion): https://github.com/fakerybakery/lucid
- Lucid toolkit: https://lucid-toolkit.org
- Discord del autor: https://discord.com/invite/foss
