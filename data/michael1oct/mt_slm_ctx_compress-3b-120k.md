# michael1oct/mt_slm_ctx_compress-3b-120k

## Resumen

El modelo `michael1oct/mt_slm_ctx_compress-3b-120k` es un ajuste fino especializado derivado de `ibm-granite/granite-4.0-h-micro`, publicado por el usuario michael1oct para el entorno competitivo `ctx_compress-3b-120k` de la plataforma Microtensor. Su funcion concreta es leer la sesion completa de un agente de programacion (hasta 120.000 tokens, renderizada dentro de etiquetas session) y producir un resumen de compactacion estructurado en nueve secciones, respetando un presupuesto de tokens determinado. No es un modelo conversacional general, sino una herramienta de compresion de contexto para pipelines de agentes.

El modelo parte de `0pentensor/sn129-ctx-compress-granite-2b-s7-final` (checkpoint paso 240 de 240), que a su vez deriva del Granite 4.0 H Micro de IBM. Con 1.996.019.456 parametros en safetensors bf16 (por debajo del umbral de 2B que da nombre al reto), conserva la arquitectura hibrida MoE del modelo base, aunque la model card no detalla la configuracion exacta de expertos. La atencion de la capa 5 se mantiene sin modificar respecto al modelo de partida.

Su relevancia actual radica en el problema practico que aborda: los agentes de codigo acumulan sesiones largas que exceden la ventana de contexto de los LLM, y la compactacion automatica con recall alto es un cuello de botella real en produccion. El modelo reporta un recall limpio de 0,980 sobre 299 items de desarrollo de mas de 40K tokens, frente al 0,963 del modelo de partida, con cero casos de bucle o encabezados omitidos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | granitemoehybrid (transformer hibrido con MoE, segun tag); detalle de capas y expertos no disponible |
| Parametros totales | 1.996.019.456 |
| Parametros activos | no disponible |
| Longitud de contexto | 120.000 tokens (sesiones de entrada, segun nombre y model card) |
| Tipos de cuantizacion | no disponible (pesos publicados en bf16) |
| Idiomas soportados | no disponible |
| Licencia | other (microtensor-submission), enlace a terminos de Microtensor |
| Formato de pesos | safetensors (bf16) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura `granitemoehybrid` del Granite 4.0 H Micro de IBM, un diseno hibrido que combina capas de atencion con mecanismos de estado (Mamba u otros) y componentes de mezcla de expertos. La model card no especifica el numero de capas, la dimension oculta ni el numero de expertos activos, por lo que esos datos quedan como no disponibles. Lo que si se documenta es que la atencion de la capa 5 permanece identica al modelo de partida y que el conjunto de tensores y ficheros es el mismo que el del checkpoint origen.

El entrenamiento consistio en un ajuste fino adicional sobre `0pentensor/sn129-ctx-compress-granite-2b-s7-final` (paso 240 de 240), orientado a sesiones largas. La decodificacion es greedy, con un maximo de 3.072 tokens nuevos y parada en el token de fin de texto. El prompt sigue la plantilla del arena. El linaje y la configuracion se documentan en `training/recipe.json`, `training/data/sources.json`, `training/runs/*/metrics.jsonl` y `training/finetune.json`. No se detalla el volumen de tokens de entrenamiento ni si hubo RLHF o DPO.

## Capacidades

- Compactacion de sesiones de agentes de codigo: lee una sesion completa de hasta 120.000 tokens y genera un resumen estructurado en nueve encabezados.
- Respeto de presupuesto de tokens: el resumen se produce dentro del limite configurado en el arena.
- Recall alto de informacion relevante: 0,980 de recall limpio en el conjunto de 299 items de mas de 40K tokens.
- Estabilidad en sesiones largas: cero casos de bucle y cero encabezados omitidos en la evaluacion local.
- Salida determinista mediante decodificacion greedy, adecuada para pipelines reproducibles.
- No se documentan capacidades de tool calling, agentes multi-paso, vision, audio ni modo de razonamiento explicito.

## Casos de uso

- Compactacion de contexto en agentes de codigo: cuando una sesion de un agente supera la ventana del LLM principal, este modelo resume la sesion en nueve secciones y permite continuar el trabajo sin perder informacion critica.
- Pipeline de memoria a largo plazo: integrado como paso de compresion periodica en un framework de agentes, transforma transcripciones largas en resumenes persistentes que se inyectan en el prompt del modelo principal.
- Reduccion de costes de inferencia: al comprimir sesiones de 120K tokens en resumenes acotados, se reduce el numero de tokens enviados al modelo grande en cada turno.
- Auditoria y trazabilidad: el formato de nueve encabezados facilita la revision humana de que informacion se conserva y cual se descarta en cada compactacion.
- Generacion de notas de sesion para documentacion: el resumen estructurado puede volcarse directamente a un registro de cambios o a un sistema de tickets.
- Evaluacion de frameworks de agentes: sirve como componente de referencia para medir la calidad de la compactacion en entornos de investigacion sobre memoria de agentes.

## Benchmarks y rendimiento

Resultados de evaluacion local reportados en la model card (RTX 4090, ajustes del motor del arena, grader oficial):

| Test | Modelo de partida | Este modelo |
|---|---|---|
| 299 items dev con mas de 40K tokens: recall limpio | 0,963 | 0,980 |
| Mismos 299: bucles / encabezados omitidos | 1 / 0 | 0 / 0 |
| Set H (100 originales + gemelos): recall limpio | 0,963 | 0,978 |
| Runner oficial, 200 items dev (validator): rank / cinco condiciones / puntuacion de sistema | 0,987 / pass / 0,535 | 0,990 / pass / 0,541 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 4 GB solo para pesos, mas overhead de activaciones y cache KV para contextos de 120K tokens, que puede elevar el consumo muy por encima de los 8 GB.
- GPU recomendadas: RTX 4090 (usada en la evaluacion local del autor), A100 y H100 para contextos largos con throughput alto.
- Cabe en GPU de consumo: si en bf16 para contextos cortos; para los 120K tokens completos se requiere una GPU con suficiente memoria o cuantizacion, que no se documenta.
- Opciones de despliegue: vLLM y TGI para servir el modelo en bf16; llama.cpp u Ollama requeririan conversion a GGUF, no publicada.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo | 1,996B | 120K | Compactacion de sesiones de agentes | other (microtensor-submission) | Hugging Face |
| ibm-granite/granite-4.0-h-micro | no disponible | no disponible | LLM general hibrido MoE | no disponible | Hugging Face |
| 0pentensor/sn129-ctx-compress-granite-2b-s7-final | ~2B | 120K (segun nombre) | Compactacion de sesiones (modelo de partida) | no disponible | Hugging Face |

No se dispone de datos de benchmarks comparativos con alternativas de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo especializado: no esta disenado para conversacion general, generacion de codigo ni tareas fuera de la compactacion de sesiones.
- Idiomas soportados no documentados: no se puede garantizar un rendimiento adecuado fuera del idioma de entrenamiento.
- Riesgo de alucinacion en el resumen: aunque el recall reportado es alto, el modelo puede omitir o distorsionar detalles de la sesion original.
- Licencia restrictiva: la licencia `microtensor-submission` remite a los terminos de Microtensor, que deben revisarse antes de cualquier uso comercial.
- Dependencia del prompt del arena: el rendimiento optimo requiere la plantilla exacta y la decodificacion greedy documentadas.
- Sin datos de cuantizacion: no se han publicado versiones GGUF ni cuantizadas, lo que limita el despliegue en hardware modesto.
- Evaluacion limitada: los benchmarks proceden de la evaluacion local del autor, no de una validacion independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/michael1oct/mt_slm_ctx_compress-3b-120k
- Modelo base: https://huggingface.co/ibm-granite/granite-4.0-h-micro
- Modelo de partida: https://huggingface.co/0pentensor/sn129-ctx-compress-granite-2b-s7-final
- Terminos de licencia: https://www.microtensor.cloud/terms
