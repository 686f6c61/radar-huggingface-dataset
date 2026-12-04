# joeyAIDev/mt_slm_ctx_compress-3b-120k

## Resumen

mt_slm_ctx_compress-3b-120k es un modelo de lenguaje especializado desarrollado por joeyAIDev para la arena `ctx_compress-3b-120k` de la plataforma Microtensor. Su tarea no es la generacion de texto general, sino la compresion de sesiones de agentes de codificacion: toma sesiones de hasta aproximadamente 120.000 tokens y las condensa en un resumen Markdown de nueve apartados que ocupa unos pocos cientos de tokens, preservando los nombres de ficheros, errores y simbolos que el siguiente contexto necesita.

El modelo parte del checkpoint `ibm-granite/granite-4.0-h-micro` de IBM (licencia Apache 2.0) y se ha afinado mediante LoRA de rango 32 fusionadas, con destilacion de profesor, autoconocimiento best-of-n y objetivos construidos por reglas sobre sesiones reales de agentes. Los pesos publicados son la media de las dos ultimas rondas de entrenamiento.

Con 3.191.396.096 parametros (unos 3,19 mil millones) y un repositorio de 12,8 GB, se distribuye en safetensors bf16 fusionados de aproximadamente 6,4 GB. Es relevante ahora porque aborda un problema concreto y creciente en los pipelines de agentes: la gestion del contexto y su compactacion entre turnos sin perder informacion operativa critica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | granitemoehybrid (hereda la del modelo base granite-4.0-h-micro) |
| Parametros totales | 3.191.396.096 |
| Parametros activos | no disponible |
| Longitud de contexto | aproximadamente 120.000 tokens (definida por la arena `ctx_compress-3b-120k`) |
| Tipos de cuantizacion | no disponible (pesos publicados en bf16) |
| Idiomas soportados | no disponible |
| Licencia | microtensor-submission (other), con enlace a los terminos de Microtensor |
| Formato de pesos | safetensors (bf16 fusionado, aproximadamente 6,4 GB) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura `granitemoehybrid` del checkpoint base `ibm-granite/granite-4.0-h-micro` (commit `d5f01a3ea75f088947be3aae039f4ad52837dfde`), un diseno hibrido de IBM que combina mecanismos de atencion con componentes tipo estado recurrente y mezcla de expertos. El autor no detalla en la model card los parametros activos ni la composicion exacta de la capa MoE.

El entrenamiento se realizo en varias rondas. Las primeras emplearon destilacion de profesor y autoconocimiento best-of-n sobre sesiones sinteticas de la arena. La ronda correspondiente a esta arena uso objetivos construidos por reglas a partir del conjunto de estudio publico de sesiones reales de agentes, seguida de una ronda de formato corto y otra sobre sesiones adicionales. Cada etapa consistio en una LoRA de rango 32 fusionada, y los pesos finales son la media de las dos ultimas rondas, documentada en `training/recipe.json`. Los datos de entrenamiento provienen del dataset `microtensor-io/ctx-compress-3b-120k`, que incorpora material de SWE-chat (SALT-NLP, ODC-BY 1.0), Open-SWE-Traces (NVIDIA, CC BY 4.0) y CoderForge-Preview (Together AI, bajo la licencia de cada repositorio registrado).

## Capacidades

- Compresion de sesiones de agentes de codificacion de hasta aproximadamente 120.000 tokens a resumenes Markdown de nueve apartados.
- Preservacion de entidades operativas: nombres de ficheros, mensajes de error y simbolos relevantes para el siguiente contexto.
- Generacion de resumenes compactos de pocos cientos de tokens a partir de entradas de contexto muy largas.
- Formato de salida estructurado segun la instruccion de la arena (nueve encabezados Markdown).
- Carga directa con `AutoModelForCausalLM` para inferencia causal estandar.
- No se documentan capacidades de tool calling, agentes multi-paso, vision, audio ni modo de razonamiento explicito.

## Casos de uso

- Compactacion de contexto en agentes de codificacion: entre turnos de un agente que trabaja sobre un repositorio, el modelo resume la sesion acumulada y entrega al siguiente turno solo los ficheros, errores y simbolos relevantes, reduciendo el consumo de ventana.
- Reduccion de costes de inferencia en pipelines largos: al sustituir historiales de decenas de miles de tokens por resumenes de cientos, se disminuye el numero de tokens de entrada facturados por el modelo principal.
- Traspaso de estado entre sesiones: al reanudar una tarea de depuracion interrumpida, el resumen generado permite reconstruir el estado sin reenviar la traza completa.
- Documentacion automatica de incidencias: a partir de trazas de agente se genera un informe estructurado con errores y ficheros afectados, util para tickets o post-mortems.
- Memoria a largo plazo en asistentes de IDE: integrado como paso de compactacion antes de persistir el estado de una conversacion tecnica.
- Evaluacion y depuracion de agentes: el resumen de nueve apartados sirve como artefacto intermedio para inspeccionar que informacion retiene el agente entre pasos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica que las puntuaciones se rellenan desde el libro de registro de la arena tras la primera epoca, pero no incluye cifras.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: en torno a 6,4 GB solo para pesos, mas memoria de activaciones y cache KV; con contexto de 120.000 tokens la cache KV puede dominar el consumo y requerira tecnicas de atencion eficiente o cuantizacion de cache.
- GPU recomendadas: el perfil declarado por el autor es P1 (RTX 4090); tambien cabe en A100 y H100 con margen amplio para contexto largo.
- Cabe en GPU de consumo: si, en tarjetas con al menos 12-16 GB para contextos moderados; para contextos cercanos a 120.000 tokens se recomienda 24 GB o mas.
- Opciones de despliegue: `AutoModelForCausalLM` de Transformers; no se documentan recetas para vLLM, llama.cpp, Ollama ni TGI, y al no haber pesos GGUF publicados habria que convertirlos.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| mt_slm_ctx_compress-3b-120k | 3,19 mil millones | aprox. 120.000 tokens | Compresion de sesiones de agente | microtensor-submission | Hugging Face |
| ibm-granite/granite-4.0-h-micro (base) | no disponible en la informacion | no disponible | Proposito general | Apache 2.0 | Hugging Face |
| Alternativas especificas de compresion de contexto | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Modelo altamente especializado: su rendimiento fuera de la tarea de compactacion de sesiones de agente no esta documentado y probablemente sea limitado.
- Riesgo de alucinacion en la reconstruccion de nombres de ficheros, errores o simbolos, especialmente con sesiones cercanas al limite de 120.000 tokens.
- Licencia `microtensor-submission` sujeta a los terminos de Microtensor; es necesario revisar las condiciones antes de cualquier uso comercial, ya que no es una licencia abierta estandar.
- El modelo base es Apache 2.0, pero los datos de entrenamiento incluyen material con licencias variadas (ODC-BY 1.0, CC BY 4.0 y licencias de repositorios de CoderForge-Preview) que pueden imponer obligaciones de atribucion.
- Idiomas soportados no documentados; el material de entrenamiento es predominantemente tecnico en ingles.
- Con solo 15 descargas y sin likes, no hay evidencia de validacion independiente ni de robustez en produccion.
- No se documentan pesos cuantizados ni soporte de tooling de despliegue, lo que anade trabajo de integracion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/joeyAIDev/mt_slm_ctx_compress-3b-120k
- Modelo base: https://huggingface.co/ibm-granite/granite-4.0-h-micro
- Dataset de entrenamiento: https://huggingface.co/datasets/microtensor-io/ctx-compress-3b-120k
- Terminos de licencia de Microtensor: https://www.microtensor.cloud/terms
