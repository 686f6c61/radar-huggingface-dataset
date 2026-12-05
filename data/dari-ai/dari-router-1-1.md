# dari-ai/dari-router-1.1

## Resumen

Dari Router 1.1 es un adaptador LoRA publicado por dari-ai sobre el modelo base Qwen/Qwen3.8-27B (variante Thinking). No es un modelo de chat de proposito general: es un enrutador de modelos ("model router") post-entrenado que, en cada decision de enrutamiento, recibe una lista anonimizada de modelos candidatos con sus puntuaciones de evaluacion y costes, junto con la conversacion del agente de codificacion, y devuelve que modelo elegir y un "lease" (cuantos turnos mantenerlo antes de volver a decidir), por ejemplo `{"action":"B","turns":12}`.

El modelo resuelve el problema de seleccionar dinamicamente, dentro de un pipeline de agentes, que modelo de un catalogo conviene usar en cada momento en funcion de calidad medida y coste, en lugar de fijar un unico modelo para toda la sesion. Su salida esta pensada para decodificacion restringida sobre el conjunto exacto de acciones y longitudes de lease validas; la generacion libre con `generate()` no es una interfaz soportada.

Es relevante porque aborda el enrutamiento con criterios economicos explicitos (coste por turno, coste de arranque en frio, coste por tarea de cada benchmark) y porque se distribuye como adaptador pequeno (repo de 1,1 GB) sobre un base de 27B, con licencia Apache-2.0 y codigo de servicio publico (policy-server con vLLM). El modelo se publico en octubre de 2026 y se actualizo en diciembre de 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre transformer denso Qwen/Qwen3.8-27B; el merge conserva la torre de vision del base |
| Parametros totales | No disponible para el adaptador; el base es de 27B (segun denominacion del modelo) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (el servicio de referencia usa vLLM con los pesos fusionados) |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 (adaptador); sujeto a los terminos del base Qwen fijado |
| Formato de pesos | safetensors (adaptador LoRA); pesos fusionados generados por policy-server |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen/Qwen3.8-27B en su variante Thinking, un transformer denso de 27B parametros. El entrenamiento es post-entrenamiento sobre el base mediante LoRA, orientado a una tarea de decision estructurada: dado un prompt de selector propio de Dari, una lista de candidatos anonimizados (con coste de arranque en frio, coste por turno y puntuaciones por evaluacion) y la conversacion del agente, producir una accion y una longitud de lease. El autor no detalla el volumen de datos de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO; esa informacion no esta disponible.

La innovacion principal no esta en la arquitectura sino en la formulacion de la tarea: el router decide exclusivamente a partir de puntuaciones, costes y coste de arranque en frio, nunca del nombre del modelo, y los candidatos que comparten cache de prompt entre niveles de thinking se agrupan bajo la misma letra (`A:low`, `A:high`) para no invalidar la cache al cambiar de nivel. La salida se consume con decodificacion restringida sobre el conjunto exacto de completaciones de accion y longitud de lease. El despliegue de referencia fusiona el adaptador con el base (merge multimodal que conserva la torre de vision) y verifica el resultado contra un SHA-256 publicado antes de servirlo con vLLM sobre todas las GPU de la maquina.

## Capacidades

- Decision de enrutamiento entre modelos candidatos a partir de puntuaciones de evaluacion, coste por tarea, coste por turno y coste de arranque en frio.
- Seleccion de lease: numero de turnos que se mantiene el modelo elegido antes de volver a decidir.
- Salida estructurada y restringida con el formato `{"action":"<letra>","turns":<n>}`.
- Manejo de candidatos sin puntuacion para un benchmark (se interpretan como no medidos, no como cero).
- Razonamiento sobre la conversacion del agente de codificacion como contexto de la decision (hereda la variante Thinking del base).
- Capacidad de vision heredada del base en los pesos fusionados (la torre de vision se conserva en el merge).
- Soporte multilingue: no disponible en la informacion proporcionada.
- No soporta generacion libre ni uso como chat de proposito general.

## Casos de uso

- Enrutamiento de coste en pipelines de agentes de codificacion: el router recibe en cada turno los candidatos con sus scores en benchmarks de codigo y su coste por tarea, y decide cambiar a un modelo mas barato cuando la calidad diferencial no compensa, manteniendolo durante el lease indicado.
- Control presupuestario por sesion: al exponer coste por turno y coste de arranque en frio, permite evitar cambios de modelo que invalidan cache y encarecen la sesion; util para equipos que facturan por uso de API.
- Seleccion de nivel de thinking: al agrupar candidatos que comparten cache (`A:low`, `A:high`), permite subir o bajar el esfuerzo de razonamiento sin penalizacion de cache en tareas que pasan de exploracion a ejecucion.
- Orquestacion de agentes multi-modelo: un servidor de politicas centraliza la decision y la rechaza si la salida no es valida, de modo que el orquestador solo aplica acciones y lleva la contabilidad de leases.
- Evaluacion comparativa de catalogos de modelos: alimentando el router con evaluaciones propias predictivas del trabajo real, se obtiene una politica que prioriza los modelos con mejor relacion calidad-coste en ese dominio concreto.
- Enrutamiento por fase de tarea: usar modelos de mayor calidad en fases de diagnostico o diseno y modelos economicos en fases de ejecucion repetitiva, ajustando el lease a la duracion esperada de cada fase.
- Despliegue interno self-hosted: el servicio de referencia (Docker con NVIDIA container toolkit, vLLM en todas las GPU) permite operar el router dentro de la infraestructura propia sin depender de un proveedor externo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks del adaptador en la informacion disponible. La model card solo incluye datos de ejemplo (ficticios) de puntuaciones de candidatos en Terminal-Bench 2.1, que no son resultados del modelo.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma directa; el servicio de referencia descarga unos 55 GB (base mas adaptador) y fusiona en CPU, por lo que se necesita espacio en disco equivalente y memoria suficiente para el merge.
- GPU: el despliegue de referencia usa vLLM sobre todas las GPU disponibles; con un base de 27B en precision de servicio se requiere al menos una GPU de datacenter con memoria suficiente (A100 80 GB, H100, etc.). No se especifican minimos exactos.
- GPU de consumo: no confirmado; un base de 27B en cuantizacion de 4 bits podria caber en GPUs de 24 GB, pero el adaptador esta pensado para el servicio con vLLM y pesos fusionados, no para ese escenario.
- Opciones de despliegue: policy-server del repositorio publico de Dari (Docker Compose, vLLM). No se documentan llama.cpp, Ollama ni TGI para este adaptador.
- Latencia y throughput: no disponibles. El primer arranque del servicio tarda entre 20 y 30 minutos por las descargas y el merge en CPU.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Enfoque | Licencia |
|---|---|---|---|---|---|
| Dari Router 1.1 | LoRA sobre Qwen3.8-27B | 27B (base) | No disponible | Enrutamiento con lease y costes | Apache-2.0 |
| Modelo base Qwen/Qwen3.8-27B | Transformer denso | 27B | No disponible | Chat y razonamiento general | Segun terminos de Qwen |
| Routers genericos de proposito general | No disponible | No disponible | No disponible | Enrutamiento sin contrato de lease | No disponible |

No se dispone de datos de rendimiento comparativo entre estas alternativas en la informacion proporcionada.

## Limitaciones y advertencias

- No es un modelo de chat: requiere el prompt de selector de Dari, candidatos anonimizados y decodificacion restringida; `generate()` sin restricciones no es una interfaz soportada.
- El router no valida por si mismo la elegibilidad de candidatos, la contabilidad de leases ni el rechazo de salidas invalidas; esa responsabilidad recae en el sistema que lo rodea.
- Las puntuaciones de evaluacion solo son comparables dentro del mismo benchmark; mezclar escalas produce decisiones incorrectas.
- Una puntuacion ausente significa "no medida", no cero; un catalogo mal poblado sesga la politica.
- Riesgo de alucinacion y sesgos del base Qwen3.8-27B: no documentados en la informacion disponible.
- Idiomas soportados y limitaciones de contexto: no disponibles.
- La licencia Apache-2.0 del adaptador no exime de cumplir los terminos del modelo base Qwen fijado en la revision indicada.
- Se recomienda fijar la revision concreta (checkpoint v85) y no la rama `main`, y verificar el SHA-256 de los pesos fusionados antes de servir.
- El despliegue de referencia exige Docker con NVIDIA container toolkit y al menos una GPU; el arranque inicial es lento por el merge en CPU.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dari-ai/dari-router-1.1
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Blog del autor sobre enrutamiento: https://dari.dev/blog/auto-routing-models
- Repositorio del servicio de politicas: https://github.com/mupt-ai/dari/tree/main/policy-server
- README del policy-server: https://github.com/mupt-ai/dari/blob/main/policy-server/README.md
- Ejemplo de construccion del prompt: https://github.com/mupt-ai/dari/blob/main/packages/router/examples/policy_model.ts
