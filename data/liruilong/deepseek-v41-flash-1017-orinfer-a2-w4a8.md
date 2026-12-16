# liruilong/deepseek-v41-flash-1017-orinfer-a2-w4a8

## Resumen

DeepSeek-V4.1-Flash-1017 Uncensored — Orinfer A2 W4A8 es una publicacion cuantizada y adaptada al hardware Ascend de Huawei del modelo DeepSeek-V4.1-Flash-1017 en su variante sin censura (abliterated). El repositorio lo mantiene el usuario liruilong y deriva del modelo base immiq/DeepSeek-V4.1-Flash-1017-Uncensored, que a su vez parte del DeepSeek-V4.1-Flash-1017 original de DeepSeek (licencia MIT). No se trata de un lanzamiento oficial de DeepSeek ni de su pipeline de cuantizacion oficial, sino de un trabajo comunitario de cuantizacion y conversion de layout fisico.

El modelo tiene aproximadamente 763B parametros segun la model card del upstream (552B de backbone, 196,9B de Engram, 14,2B de DSpark y 0,5B de vision) y soporta una ventana de contexto de 524.288 tokens (512K) en esta release. Incorpora modo thinking, tool calling mediante DSML, entrada de imagen unica y multiple, y decodificacion especulativa paralela DSpark. La cuantizacion es W4A8 dinamica para Ascend 910B con TP8, pensada para entornos Linux aarch64 con CANN 9.2.

Su relevancia radica en que permite ejecutar un modelo de escala frontier en hardware Ascend 910B2/910B3 con pesos de 4 bits, algo poco habitual en el ecosistema open source, y en que documenta de forma transparente el proceso de validacion y los limites de la release.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | deepseek_v41 (transformer con modulos Engram y DSpark; detalles internos no disponibles) |
| Parametros totales | ~763B (552B backbone + 196,9B Engram + 14,2B DSpark + 0,5B vision, segun model card upstream, no verificado localmente) |
| Parametros activos | no disponible |
| Longitud de contexto | 524.288 tokens (512K) verificados; config.json declara 1.048.576 pero 1M no validado |
| Tipos de cuantizacion | W4A8_DYNAMIC (Ascend), esquema `norot-sq-gptq-w4-l15l39-w8-fractal-nz-ep8-kvsrc-bf16-draft-w8-tr-nz`; capas 15 y 39 en W8; KV cache en bf16 |
| Idiomas soportados | zh, en |
| Licencia | MIT (pesos heredados del upstream); runtime Orinfer bajo LGPL-3.0-or-later |
| Formato de pesos | safetensors (205 contenedores, 508,41 GiB, 6.231 tensores) |

## Arquitectura y entrenamiento

La arquitectura es `deepseek_v41`, una variante de transformer con componentes adicionales: un modulo Engram de gran tamano (196,9B parametros) cuyas tablas residen en memoria host (~206 GiB), un modulo DSpark de 14,2B para decodificacion especulativa paralela y un codificador de vision de 0,5B. El backbone principal suma 552B parametros. La model card no detalla la composicion del dataset de entrenamiento, el numero de tokens vistos ni si se aplicaron tecnicas de RLHF o DPO; esos datos corresponden al upstream DeepSeek-V4.1-Flash-1017 y no se reproducen en la informacion disponible.

La innovacion tecnica mas destacable de esta release es la cuantizacion W4A8 orientada a Ascend 910B: pesos en 4 bits con activaciones en 8 bits, combinando SmoothQuant y GPTQ, con layout fractal NZ, expert parallelism de 8 y capas 15 y 39 mantenidas en W8 para preservar precision. El reparto de pesos se organiza en 8 ranks (TP8) con 10 shards W4 y 2 shards W8 por rank, mas 96 shards de tablas Engram en host y 10 shards de DSpark. La validacion local verifico 205/205 shards, 6.231 tensores y 545.899.090.136 bytes de pesos.

## Capacidades

- Generacion de texto en chino e ingles.
- Modo thinking (etiquetas think) para razonamiento extendido.
- Tool calling y function calling mediante DSML.
- Razonamiento multi-paso y soporte para flujos de agentes.
- Entrada de vision: imagen unica y multiples imagenes.
- Decodificacion especulativa paralela DSpark para reducir latencia.
- Contexto largo de hasta 512K tokens verificados.
- Capacidades multilingues limitadas a zh y en segun la metadata.

## Casos de uso

- Investigacion de seguridad y red teaming: el modelo es abliterated/uncensored, por lo que se presta a pruebas de alineacion, evaluacion de sesgos y analisis de respuestas sin filtros en entornos autorizados.
- Analisis de documentos extensos en chino o ingles: con 512K tokens de contexto puede procesar contratos, informes o bases de codigo completas en una sola pasada.
- Asistentes conversacionales multi-turno: la ventana de contexto amplia permite mantener historiales largos sin truncamiento agresivo.
- Pipelines de agentes con herramientas: el soporte de DSML tool calling permite integrar el modelo en orquestadores que invocan APIs externas.
- Procesamiento de imagenes con preguntas en lenguaje natural: la entrada de vision unica y multiple habilita tareas de descripcion, extraccion de informacion o VQA.
- Evaluacion de infraestructura Ascend: sirve como banco de pruebas para validar despliegues W4A8 en clusters 910B con TP8.
- Generacion de codigo y razonamiento tecnico: el modo thinking y el contexto largo son utiles para tareas de depuracion o analisis de repositorios.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que las cifras de tasa de rechazo, puntuaciones de capacidad, KL y datos de DSpark provienen del fabricante y no han sido replicadas de forma independiente en el entorno local. Solo se documenta la validacion de integridad (205 shards, 6.231 tensores, 545.899.090.136 bytes) y una prueba de humo de contexto largo.

## Requisitos de hardware

- NPU: 8x Ascend 910B2 o 8x Ascend 910B3 en TP8 (64 GB HBM por tarjeta aproximadamente).
- CANN 9.2 y Linux aarch64 con glibc >= 2.34.
- Memoria host: las tablas Engram residentes ocupan ~206 GiB; el entorno de referencia tenia 2.014 GiB totales y ~311-313 GiB en uso tras el despliegue. No hay minimo oficial publicado.
- Disco: ~508,41 GiB para el modelo; ~530 GB tras runtime, cache y logs. Se recomienda reservar mas de 508,41 GiB para descarga y verificacion.
- Runtime: Orinfer v0.5.1 (Linux aarch64) con execution package especifico.
- No cabe en GPU consumer ni en GPUs NVIDIA estandar: el formato W4A8 y el layout NZ estan orientados a Ascend.
- Opciones de despliegue: Orinfer v0.5.1 con `package install`, `validate-model` y `serve`; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Hardware objetivo | Disponibilidad |
|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1017 Uncensored — Orinfer A2 W4A8 (este) | ~763B | 512K (1M en config) | MIT (pesos) | 8x Ascend 910B, TP8 | Hugging Face y ModelScope |
| deepseek-ai/DeepSeek-V4.1-Flash-1017 (upstream oficial) | ~763B | no disponible | MIT | no disponible | Hugging Face |
| immiq/DeepSeek-V4.1-Flash-1017-Uncensored (base sin cuantizar) | ~763B | no disponible | MIT | no disponible | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo es abliterated/uncensored: puede producir contenido que los modelos alineados rechazan; su uso debe restringirse a investigacion de seguridad, alineacion y red teaming autorizados.
- No es una release oficial de DeepSeek ni sigue su pipeline de cuantizacion; no puede afirmarse equivalencia con el W4A8 oficial.
- Las cifras de capacidad y rechazo provienen del fabricante y no han sido replicadas localmente.
- El contexto de 1M declarado en config.json no esta validado; solo 512K ha pasado pruebas.
- Idiomas limitados a chino e ingles; no hay soporte declarado para castellano.
- Requiere hardware Ascend 910B y runtime Orinfer; no es portable a GPUs NVIDIA sin reconversion.
- El runtime Orinfer esta bajo LGPL-3.0-or-later, con implicaciones para distribucion de binarios modificados.
- La validacion inicial tarda ~10,5 minutos y el despliegue exige ~530 GB de disco y >206 GiB de RAM host.
- Riesgo de alucinacion propio de modelos de este tamano; no hay evaluaciones independientes publicadas.

## Enlaces

- Hugging Face: https://huggingface.co/liruilong/deepseek-v41-flash-1017-orinfer-a2-w4a8
- ModelScope: https://modelscope.cn/models/liruilongs/deepseek-v41-flash-1017-orinfer-a2-w4a8
- Modelo base sin cuantizar: https://huggingface.co/immiq/DeepSeek-V4.1-Flash-1017-Uncensored
- Upstream oficial: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1017
- Runtime Orinfer (releases): https://github.com/iMMIQ/orinfer/releases/tag/v0.5.1
- Repositorio Orinfer: https://github.com/iMMIQ/orinfer
