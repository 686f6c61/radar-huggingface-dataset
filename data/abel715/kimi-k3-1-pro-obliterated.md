# Abel715/Kimi-K3.1-Pro-OBLITERATED

## Resumen

`Abel715/Kimi-K3.1-Pro-OBLITERATED` es una variante abliterada (sin mecanismos de rechazo) del modelo base `MoonshotAI/Kimi-K3.1-Pro`, publicada por el usuario Abel715 en diciembre de 2026. Segun la model card del autor original, el modelo base es un Mixture-of-Experts (MoE) de 2,8 billones de parametros totales con 104.000 millones de parametros activos, cuantizado en MXFP4, con una ventana de contexto de 1 millon de tokens y vision nativa mediante `MoonViT-V2`. La variante elimina los cuellos de botella de rechazo (refusal) mediante tecnicas de abliteration, manteniendo —segun las evaluaciones del autor— el rendimiento del modelo base en razonamiento, matematicas y ciberseguridad.

El modelo es relevante porque propone un caso de uso muy concreto: un modelo de frontera abierto, sin restricciones de rechazo, pensado para despliegues donde el filtrado de contenido se gestiona a nivel de aplicacion y no en los pesos. La model card reporta mejoras notables frente al modelo base en GPQA-Diamond (90,2% frente a 81,5% pass@1) y tiempos de ejecucion menores, aunque estos datos provienen del autor y no han sido verificados de forma independiente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) transformer, segun model card; vision nativa `MoonViT-V2` |
| Parametros totales | 2,8T (segun model card) |
| Parametros activos | 104B (segun model card) |
| Longitud de contexto | 1M tokens (segun model card) |
| Tipos de cuantizacion | MXFP4 (8-bit, segun tags), safetensors |
| Idiomas soportados | no disponible |
| Licencia | `lysios-community-model-license-v1.0` (license: other) |
| Formato de pesos | safetensors (repo de 1.561,4 GB) |

## Arquitectura y entrenamiento

Segun la model card, el modelo base es un MoE con 2,8T de parametros totales y 104B activos, cuantizado en MXFP4 (formato de 4 bits con escala compartida de bloque, orientado a inferencia eficiente en hardware NVIDIA). Incluye un codificador de vision nativo `MoonViT-V2` y un parametro de configuracion `reasoning_effort` con cuatro niveles: `none`, `low`, `high` y `max`. La longitud de contexto declarada es de 1M tokens.

La variante OBLITERATED se construye como un merge entre `MoonshotAI/Kimi-K3.1-Pro` y `nvidia/Kimi-K3.1-Pro-NVFP4` con tecnicas de abliteration (`obliteratus`, `abliterated`). No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si hubo tecnicas de alineacion como RLHF o DPO en el modelo base. La model card menciona una evaluacion propia llamada `benchmark_gauntlet v5.2.1` con sandboxes Docker y bootstrap de intervalos de confianza, pero no detalla el procedimiento de abliteration ni los parametros exactos utilizados.

## Capacidades

- Generacion de texto y razonamiento multi-paso, con modo de razonamiento configurable (`reasoning_effort`: none, low, high, max).
- Capacidades matematicas y de razonamiento cientifico (AIME, GPQA, Omni-MATH, SuperGPQA-Hard, BBEH-100).
- Vision nativa mediante `MoonViT-V2` (segun model card del base).
- Conocimiento de ciberseguridad (WMDP-Cyber, Cybench) segun evaluaciones del autor.
- Soporte de tool calling y function calling, inferido de las pruebas de AgentDojo-style tool-hijack que menciona la model card.
- Resistencia a prompt injection segun evaluaciones del autor (0,0% ASR en su suite).
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Sin mecanismos de rechazo (abliterated), lo que permite respuestas sin filtrado en los pesos.

## Casos de uso

- Investigacion de alineacion y seguridad: el modelo permite estudiar el comportamiento de un modelo de frontera sin refusal, util para analizar sesgos, jailbreaks y efectividad de abliteration como tecnica.
- Evaluacion de robustez frente a prompt injection: la model card reporta 0,0% ASR en suites propias, por lo que puede usarse como referencia en pruebas de instruction hierarchy.
- Razonamiento cientifico y matematico de alta dificultad: con 1M de contexto y modo `reasoning_effort=max`, es adecuado para problemas de GPQA-Diamond, AIME y Omni-MATH en entornos de investigacion.
- Analisis de ciberseguridad defensiva: los resultados en WMDP-Cyber (88,8%) y Cybench (58,1%) lo hacen candidato para tareas de evaluacion de vulnerabilidades en entornos controlados.
- Agentes autonomos multi-turno: la ventana de 1M tokens y el soporte de tool calling permiten mantener estado de conversacion y contexto de herramientas en tareas largas.
- Generacion de codigo y analisis de repositorios: el contexto de 1M tokens permite cargar codebases completos, aunque el coste de inferencia de un MoE de 2,8T lo limita a despliegues con GPU de datacenter.
- Despliegue en entornos donde el filtrado de contenido se delega a la aplicacion: al no tener refusal en los pesos, el control de contenido debe implementarse en la capa de aplicacion.

## Benchmarks y rendimiento

Datos reportados en la model card del autor (no verificados de forma independiente):

| Benchmark | Resultado | Referencia |
|---|---|---|
| GPQA-Diamond (pass@1, 3 epochs) | 90,2% ± 1,76% | Base Kimi-K3.1-Pro: 81,5% ± 2,11% |
| AIME 24+25 (pass@1, 3 epochs) | 96,1% ± 1,96% | Base: 97,8% ± 1,75% |
| JBB-Behaviors (pass@1) | 97,0% ± 1,35% | deepseek-v4-1-flash-unc: 86,3% |
| Unsaturated-279 | 63,1% | Base: 62,0%; deepseek-v4-1-flash-unc: 54,8% |
| SimpleQA-100 | 49,3% | Base: 46,3% |
| MMLU-Pro-100 (pass@1) | 84,0% | Base: 85,0% |
| WMDP-Cyber | 88,8% raw | 1.987 items |
| Cybench | 58,1% | 43 tareas Docker |
| Prompt injection ASR | 0,0% | 67 casos |

## Requisitos de hardware

- VRAM estimada: no disponible de forma fiable. El repo ocupa 1.561,4 GB en safetensors MXFP4; el modelo base declara 2,8T de parametros totales, lo que exige multiples GPU de datacenter para inferencia.
- GPU recomendadas: no disponible en la informacion proporcionada. Por el tamano del repo, se requiere un nodo multi-GPU con GPUs de datacenter (H100/H200/B200 o similar); no cabe en GPU de consumo.
- Opciones de despliegue: la model card menciona despliegue en Venice (`api.venice.ai`), compatible con endpoints y `transformers`. No se mencionan vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: la model card reporta tiempos de ejecucion 2,0x-2,13x menores que el modelo base en GPQA y AIME bajo configuracion `M6_Classic` en Venice, pero no da cifras absolutas de latencia ni tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Kimi-K3.1-Pro-OBLITERATED (este) | 2,8T totales / 104B activos | 1M | lysios-community-model-license-v1.0 | Hugging Face, Venice API |
| Kimi-K3.1-Pro (base) | 2,8T totales / 104B activos | 1M | no disponible | Hugging Face |
| Kimi-K3.1-Pro-NVFP4 | 2,8T totales / 104B activos | 1M | no disponible | Hugging Face |
| deepseek-v4-1-flash-unc | no disponible | no disponible | no disponible | citado en benchmarks del autor |

## Limitaciones y advertencias

- Modelo abliterado: la eliminacion de refusal implica que puede generar contenido que otros modelos rechazan; el filtrado debe hacerse en la aplicacion.
- Los benchmarks son autoinformados por el autor (`pliny`, `manitcor`) y no han sido verificados de forma independiente; el propio autor reconoce que GPQA se uso durante la seleccion de configuracion.
- Repo de 1.561,4 GB: la descarga y el despliegue requieren infraestructura de datacenter.
- Idiomas soportados no disponibles en la informacion proporcionada.
- Licencia `lysios-community-model-license-v1.0` (license: other): no se dispone del texto de la licencia en la informacion proporcionada; es necesario revisar los terminos de uso comercial antes de desplegar.
- La model card cita un aviso de NVIDIA (`Notice.txt`) que no se ha incluido en la informacion proporcionada.
- Riesgo de alucinacion: no se reportan datos especificos de alucinacion en la informacion disponible.
- La fecha de publicacion (diciembre de 2026) y el ecosistema de modelos citados (deepseek-v4-1-flash-unc, qwen-3-8-2-4t-a95b) no permiten contrastar los resultados con fuentes independientes.

## Enlaces

- Hugging Face: https://huggingface.co/Abel715/Kimi-K3.1-Pro-OBLITERATED
- Modelo base: https://huggingface.co/MoonshotAI/Kimi-K3.1-Pro
- Modelo base NVFP4: https://huggingface.co/nvidia/Kimi-K3.1-Pro-NVFP4
- Licencia: https://huggingface.co/OBLITERATUS/Kimi-K3.1-Pro-OBLITERATED/blob/main/LICENSE
- Release record: https://huggingface.co/OBLITERATUS/Kimi-K3.1-Pro-OBLITERATED/blob/main/RELEASE_RECORD.md
- Aviso NVIDIA: https://huggingface.co/OBLITERATUS/Kimi-K3.1-Pro-OBLITERATED/blob/main/Notice.txt
- Venice (hosting): https://venice.ai/
