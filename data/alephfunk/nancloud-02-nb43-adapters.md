# AlephFunk/nancloud-02-nb43-adapters

## Resumen

NANCLOUD-02 Pass-Conditioned Rei Adapters es un conjunto de 18 adaptadores LoRA en FP16 publicados por AlephFunk sobre el modelo base Nanbeige/Nanbeige4.3-3B (commit `1839e48bbb22c1991b1b7ff53122a26d981fc82d`, en `bfloat16`). Cada adaptador corresponde a una "pass" independiente que procesa `Pass-0 r=4` y `Pass-1 r=4`, con 2.555.904 parametros totales y 1.277.952 parametros activos por pass. El paquete incluye adaptadores especificos (investigacion, ejecucion de herramientas, recuperacion, curacion, navegacion, verificacion, auditoria/reparacion/certificacion), adaptadores compuestos a partir de combinaciones de dos y tres skills, y checkpoints de "sleep" que consolidan el estado tras ciclos de aprendizaje continuo.

El proyecto explora aprendizaje continuo mediante ciclos wake/sleep: se entrenan adaptadores sobre tareas concretas, se "duermen" consolidando conocimiento en un adaptador compartido (`rei_sleep_c1`, `rei_sleep_c2`, `rei_sleep_c3`) y se reutiliza ese estado en el ciclo siguiente. La model card reporta una trayectoria de compuesto en tres ciclos: la precision agregada (pooled) pasa del 40,3 % en el modelo base al 77,1 % en `rei_sleep_c3` con una unica adaptacion compartida de 2,56 millones de parametros, manteniendo una tasa de canary del 95,0 % y una divergencia KL media de 0,21784 frente al base.

Es relevante para desarrolladores e investigadores interesados en tecnicas de adaptacion de bajo rango con enrutamiento condicionado por pass, consolidacion de conocimiento entre ciclos y evaluacion de olvido catastrófico con metricas de KL y canary. El repositorio ocupa 0,1 GB y se distribuye bajo licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (Rei adapters pass-conditioned) sobre un transformer Nanbeige4.3-3B congelado |
| Parametros totales | 2.555.904 (adaptadores, en FP16); modelo base no cuantificado disponible como no disponible |
| Parametros activos | 1.277.952 por pass (`Pass-0 r=4` + `Pass-1 r=4`) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible; adaptadores publicados en FP16, base en `bfloat16` |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | archivos `.pt` (16 checkpoints mas 6 adaptadores `rei_c1_*`); tensor y fichero con SHA-256 documentados |

Parametros adicionales: RBAC `r=4` por pass; 18 ficheros `*.pt` en total (`rei_c1_research`, `rei_c1_tool_execution`, `rei_c1_retrieval`, `rei_c1_curation`, `rei_c1_navigation`, `rei_c1_verification`, `rei_c2_retrieve_then_verify`, `rei_c2_navigate_then_curate`, `rei_c2_research_then_tool`, `rei_c2_from_base`, `rei_c2_stacked_delta`, `rei_c3_retrieve_navigate_verify`, `rei_c3_research_curate_tool`, `rei_c3_audit_repair_certify`, `rei_c3_from_base`, y los tres `rei_sleep_c1`, `rei_sleep_c2`, `rei_sleep_c3`). Tamano del repositorio: 0,1 GB. Descargas: 0; likes: 0 en el momento de la ficha.

## Arquitectura y entrenamiento

El componente principal es un banco de adaptadores de bajo rango (LoRA) condicionados por "pass": dos matrices de rango 4 (`Pass-0` y `Pass-1`) que se activan de forma selectiva segun la etiqueta de pass o la combinacion de skills solicitada. El modelo base `Nanbeige/Nanbeige4.3-3B` permanece congelado en `bfloat16`; solo se entrenan los adaptadores, de modo que el coste de entrenamiento y de almacenamiento es muy reducido (2,56 millones de parametros totales compartidos en el checkpoint de consolidacion).

El entrenamiento se estructura en tres ciclos wake/sleep consecutivos. En la fase wake se entrenan adaptadores especificos de tarea (investigacion, ejecucion de herramientas, recuperacion, curacion, navegacion, verificacion y, en el tercer ciclo, auditoria/reparacion/certificacion) y combinaciones compuestas (`retrieve_then_verify`, `navigate_then_curate`, `research_then_tool`, `retrieve_navigate_verify`, `research_curate_tool`, `audit_repair_certify`). En la fase sleep se consolida el conocimiento en un unico adaptador compartido (`rei_sleep_cX`) que parte del estado anterior, evaluando el olvido con una divergencia KL media frente al base y con una tasa de canary. La model card no detalla el dataset de entrenamiento, el numero de tokens, ni si se uso RLHF/DPO; esos datos son no disponibles.

## Capacidades

- Generacion de texto, razonamiento y resolucion de tareas multi-paso sobre el modelo base Nanbeige4.3-3B (capacidades propias del base, no detalladas en la model card).
- Enrutamiento condicionado por pass mediante LoRA: seleccion de una de dos "passes" de rango 4 para modular el comportamiento del modelo.
- Composicion de skills: adaptadores compuestos para secuencias de dos y tres habilidades (`retrieve_then_verify`, `navigate_then_curate`, `research_then_tool`, `retrieve_navigate_verify`, `research_curate_tool`, `audit_repair_certify`).
- Consolidacion de conocimiento entre ciclos (`rei_sleep_c1`, `rei_sleep_c2`, `rei_sleep_c3`) con seguimiento de olvido mediante KL y canary.
- Registro de trayectoria de evaluacion en tres tareas/checkpoints (`eval_c1`, `eval_c2`, `eval_c3`) con conteos de muestra N=72, N=36, N=36 y un pool N=144.
- Soporte de tool calling, uso de agentes, capacidades multilingues, thinking mode, vision o audio: no disponibles en la informacion proporcionada.
- Utilidades de verificacion de integridad: SHA-256 de tensores y de ficheros para los 18 adaptadores.

## Casos de uso

- Investigacion en aprendizaje continuo: usar los checkpoints `rei_sleep_c1..c3` para reproducir la trayectoria de compuesto (40,3 % -> 52,1 % -> 60,4 % -> 77,1 % en pooled, con KL media descendente de 1,54228 a 0,21784) y medir olvido catastrófico.
- Estudios de consolidacion de conocimiento: comparar `rei_c2_from_base`, `rei_c2_stacked_delta` y `rei_sleep_c2` para evaluar la diferencia entre consolidar sobre el estado previo y partir del base.
- Composicion de skills en agentes: cargar adaptadores compuestos como `rei_c3_retrieve_navigate_verify` o `rei_c3_research_curate_tool` en un pipeline de agente para encadenar recuperacion, navegacion y verificacion sobre el modelo base.
- Evaluacion de tecnicas de adaptacion LoRA de bajo rango: usar los adaptadores `r=4` por pass como referencia reproducible dado que el commit del base y los hashes SHA-256 de tensores y ficheros estan fijados.
- Auditoria de integridad de checkpoints: los hashes SHA-256 documentados permiten verificar que un artefacto descargado coincide con el publicado.
- Benchmarks internos de tareas (N=72/36/36 y canary N=40): reutilizar la particion de evaluacion reportada para comparar nuevas variantes de adaptadores con el mismo protocolo.
- Integracion en pipelines de investigacion con GPU limitada: los adaptadores (2,56 M parametros en FP16) se cargan sobre un base de 3B, lo que mantiene el requisito de memoria dominado por el modelo base.

## Benchmarks y rendimiento

Resultados publicados por el autor en la model card (sin informacion sobre el conjunto de datos ni el protocolo exacto de las tareas `c1`, `c2`, `c3`):

| Checkpoint | `eval_c1` (N=72) | `eval_c2` (N=36) | `eval_c3` (N=36) | Macro 3-Cycle | Pooled all-3 (N=144) | Canary (N=40) | Mean KL |
|---|---:|---:|---:|---:|---:|---:|---:|
| `base` | 37,5 % | 25,0 % | 61,1 % | 41,2 % | 40,3 % | 95,0 % | 0,00000 |
| `rei_sleep_c1` | 69,4 % | 19,4 % | 50,0 % | 46,3 % | 52,1 % | 92,5 % | 1,54228 |
| `rei_sleep_c2` | 72,2 % | 52,8 % | 44,4 % | 56,5 % | 60,4 % | 95,0 % | 0,34630 |
| `rei_sleep_c3` | 72,2 % | 69,4 % | 94,4 % | 78,7 % | 77,1 % | 95,0 % | 0,21784 |

Observaciones cuantitativas: la mejora de `rei_sleep_c3` respecto al base es de +36,8 puntos en pooled (40,3 % -> 77,1 %) y +37,5 puntos en la media macro de tres ciclos (41,2 % -> 78,7 %). La tasa de canary se mantiene en 95,0 % en todos los checkpoints excepto en `rei_sleep_c1` (92,5 %). No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: dominada por el modelo base de 3B (no se especifica el modelo base en precision completa). Los adaptadores suman 2,56 millones de parametros en FP16, aproximadamente 5 MB, por lo que su huella adicional es despreciable.
- GPU recomendadas: no disponibles en la model card; en funcion del base, no se detalla.
- Cabe en GPU consumer: no disponible de forma explicita; depende del modelo base Nanbeige4.3-3B, cuyos requisitos no se detallan.
- Opciones de despliegue: el repositorio distribuye `.pt`; no se indican integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se han identificado en la informacion disponible modelos comparables del mismo autor o de la misma categoria (bancos de LoRA pass-conditioned con consolidacion wake/sleep sobre Nanbeige4.3-3B). Se indica "no disponible".

| Modelo | Parametros (adaptadores) | Contexto | Rendimiento (pooled interno) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NANCLOUD-02 (este) | 2.555.904 totales, 1.277.952 por pass | no disponible | 77,1 % en benchmark interno, N=144 | Apache 2.0 | Hugging Face, 0 descargas |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Modelo con traccion nula: 0 descargas y 0 likes en el momento de la ficha; no hay evidencia de uso externo ni validacion independiente.
- Evaluacion con muestras pequenas (N=36, N=72, N=40) y sin descripcion publica del dataset ni del protocolo; las cifras de "compuesto" son internas y no comparables con benchmarks estandar.
- No se han publicado resultados de MMLU, HumanEval, GSM8K ni de otros benchmarks publicos.
- Divergencia KL media de 0,21784 frente al base en `rei_sleep_c3` y 1,54228 en `rei_sleep_c1`: el estado del modelo se desplaza respecto al base; conviene revisar si se desea comportamiento fiel al base en tareas no relacionadas.
- El formato de pesos es `.pt` (PyTorch), no `safetensors` ni GGUF; no se documenta compatibilidad con vLLM, llama.cpp, Ollama o TGI.
- Licencia Apache 2.0: permite uso comercial, pero el modelo base Nanbeige/Nanbeige4.3-3B tiene su propia licencia no detallada en la model card; conviene verificarla por separado.
- Riesgos de sesgo y de alucinacion: no documentados en la informacion disponible, pero aplican los del modelo base.
- Idiomas soportados: no disponibles.
- Contexto: no disponible; se desconoce si los adaptadores alteran la ventana de contexto del base.

## Enlaces

- Hugging Face: https://huggingface.co/AlephFunk/nancloud-02-nb43-adapters
- Modelo base: https://huggingface.co/Nanbeige/Nanbeige4.3-3B
- Commit del base referenciado: `1839e48bbb22c1991b1b7ff53122a26d981fc82d`
- Paper, blog, repositorio o demo: no disponibles en la informacion proporcionada.
