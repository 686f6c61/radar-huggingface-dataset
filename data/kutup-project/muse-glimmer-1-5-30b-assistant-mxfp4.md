# kutup-project/Muse-Glimmer-1.5-30B-assistant-MXFP4

## Resumen

Muse-Glimmer-1.5-30B-assistant-MXFP4 es una cuantizacion en OCP MXFP4 del drafter especulativo DFlash-2 de Meta (`meta-models/Muse-Glimmer-1.5-30B-assistant`), publicada por el proyecto kutup-project. No es un modelo generativo autonomo, sino un modelo auxiliar de decodificacion especulativa que propone tokens candidatos que luego valida el modelo principal, reduciendo la latencia de inferencia en despliegues vLLM sobre hardware AMD (ROCm).

La cuantizacion, realizada con Quark, convierte las 36 capas lineales del drafter a MXFP4 con `group_size=32` y escalas E8M0, reduciendo el peso de 5,5 GB en BF16 a 1,7 GB con una perdida relativa media (Mean relL2) de 0,1187. Las capas convolucionales de atencion y MLP, el selector de candidatos, los codebooks, las normalizaciones y la cache KV se mantienen en BF16 exacto.

Su relevancia actual radica en que permite desplegar decodificacion especulativa con un coste de memoria muy reducido en GPUs AMD, un nicho con menos herramientas optimizadas que el ecosistema NVIDIA. Esta pensado para emparejarse con los modelos principales de la misma familia (`Muse-Glimmer-1.5-30B-Quark-AWQ-MXFP4` o `Muse-Glimmer-1.5-30B-Quark-MXFP4-FP8Attn`) mediante el stack `kutup-inference`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DFlash-2 speculative drafter (derivada de la familia Qwen3), con capas lineales cuantizadas y capas convolucionales en BF16 |
| Parametros totales | 1.494.207.744 (segun metadatos del Hub) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | OCP MXFP4 (group_size=32, escalas E8M0) en 36 capas lineales; BF16 en el resto |
| Idiomas soportados | no disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (1,8 GB en el repositorio) |

## Arquitectura y entrenamiento

El modelo es un drafter especulativo DFlash-2, un componente auxiliar disenado para proponer secuencias de tokens candidatos que el modelo principal verifica en paralelo, acelerando la generacion sin alterar la distribucion de salida. La arquitectura combina capas lineales (proyecciones `q/k/v/o` y `gate/up/down`) con modulos convolucionales (`attention_conv`, `mlp_conv`) y un `candidate_selector` con codebooks, que se conservan en BF16 para no degradar la calidad de las propuestas.

El proceso de cuantizacion aplica Quark con formato OCP MXFP4 a las 36 capas lineales, manteniendo precision completa en los componentes sensibles. Segun la model card, la perdida relativa media (Mean relL2) es de 0,1187, frente a 0,0264 de la variante FP8 de 3,0 GB. No se dispone de informacion sobre los datos de entrenamiento del modelo base ni sobre si hubo fases de RLHF o DPO.

## Capacidades

- Generacion especulativa de tokens candidatos para decodificacion especulativa en vLLM.
- Integracion como drafter DFlash-2 emparejado con modelos principales de la familia Muse-Glimmer-1.5-30B.
- Soporte nativo en el stack `kutup-inference` mediante la variable de entorno `DRAFTER`.
- Ejecucion sobre hardware AMD con ROCm.
- No es un modelo de proposito general: no realiza generacion autonoma, tool calling, razonamiento multi-paso ni tareas multilingues por si mismo.
- No dispone de modo de razonamiento (thinking) ni capacidades de vision o audio.

## Casos de uso

- Aceleracion de inferencia en produccion con vLLM: el drafter propone varios tokens por paso y el modelo principal los valida, reduciendo la latencia por token en cargas interactivas.
- Despliegue en GPUs AMD con memoria limitada: al ocupar 1,7 GB en MXFP4, deja mas VRAM disponible para el modelo principal y la cache KV en entornos ROCm.
- Servicio de chat de baja latencia: combinado con `Muse-Glimmer-1.5-30B-Quark-AWQ-MXFP4`, permite servir conversaciones multi-turno con tiempos de respuesta reducidos.
- Inferencia en nodos con multiples GPUs AMD: el bajo consumo de memoria del drafter facilita repartir el modelo principal entre varias tarjetas sin penalizar el presupuesto de VRAM.
- Evaluacion de pipelines de decodificacion especulativa: util para medir el impacto de la cuantizacion MXFP4 frente a FP8 (relL2 0,1187 frente a 0,0264) en la tasa de aceptacion de tokens.
- Integracion en entornos de investigacion sobre cuantizacion: sirve como referencia reproducible de cuantizacion Quark MXFP4 con capas convolucionales preservadas en BF16.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,7 GB para los pesos en MXFP4, mas overhead de cache KV y activaciones (no cuantificada en la model card).
- GPU recomendadas: hardware AMD con soporte ROCm (la model card menciona explicitamente AMD y ROCm); no se especifican modelos concretos.
- Compatibilidad con GPU de consumo: no disponible; el peso de 1,7 GB cabe teoricamente en tarjetas consumer, pero no hay confirmacion de soporte ROCm para modelos concretos.
- Opciones de despliegue: vLLM (libreria declarada) y `kutup-inference` mediante `DRAFTER=Muse-Glimmer-1.5-30B-assistant-MXFP4 ./muse-glimmer/serve.sh`.
- Latencia y throughput: no disponibles; dependen del modelo principal emparejado y de la tasa de aceptacion del drafter.

## Comparativa con modelos similares

| Modelo | Parametros | Cuantizacion | Tamano | Licencia | Notas |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-assistant-MXFP4 | 1.494.207.744 | MXFP4 (relL2 0,1187) | 1,7 GB | Apache 2.0 | Esta ficha; drafter DFlash-2 |
| Muse-Glimmer-1.5-30B-assistant-FP8 | no disponible | FP8 (relL2 0,0264) | 3,0 GB | Apache 2.0 | Misma familia, mayor precision |
| Muse-Glimmer-1.5-30B-assistant (BF16) | no disponible | BF16 | 5,5 GB | no disponible | Modelo base sin cuantizar |

No se dispone de informacion sobre drafters especulativos comparables de otros autores en la documentacion proporcionada.

## Limitaciones y advertencias

- No es un modelo autonomo: requiere un modelo principal compatible y el stack `kutup-inference` o vLLM con soporte DFlash-2.
- La cuantizacion MXFP4 introduce una perdida relativa media de 0,1187, muy superior a la de la variante FP8 (0,0264), lo que puede reducir la tasa de aceptacion de tokens y, con ello, el beneficio de la decodificacion especulativa.
- La model card no documenta sesgos, riesgos de alucinacion ni evaluaciones de calidad; al ser un drafter, estos riesgos recaen principalmente en el modelo principal.
- No se especifican idiomas soportados ni longitud de contexto.
- El soporte esta orientado a AMD/ROCm; no hay informacion sobre funcionamiento en CUDA.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base declara una licencia distinta ("no disponible" en los metadatos), por lo que conviene verificar las condiciones del modelo base antes de un despliegue comercial.
- El repositorio tiene pocas descargas (23) y ningun like, lo que indica un proyecto reciente y poco validado por la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/kutup-project/Muse-Glimmer-1.5-30B-assistant-MXFP4
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-assistant
- Variante FP8: https://huggingface.co/kutup-project/Muse-Glimmer-1.5-30B-assistant-FP8
- Modelo principal AWQ MXFP4: https://huggingface.co/kutup-project/Muse-Glimmer-1.5-30B-Quark-AWQ-MXFP4
- Modelo principal MXFP4 FP8Attn: https://huggingface.co/kutup-project/Muse-Glimmer-1.5-30B-Quark-MXFP4-FP8Attn
- Repositorio kutup-inference: https://github.com/kutup-project/kutup-inference
