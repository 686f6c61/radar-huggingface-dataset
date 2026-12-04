# ammazon/mt_slm_ctx_compress-3b-120k

## Resumen

mt_slm_ctx_compress-3b-120k es un modelo de lenguaje especializado desarrollado por el usuario ammazon para la arena `ctx_compress-3b-120k` de Microtensor. Su tarea concreta es la compactacion de sesiones de agente: recibe una sesion de hasta aproximadamente 120.000 tokens y la transforma en un resumen Markdown con nueve encabezados fijos, que es el formato que la arena evalua. No es un modelo de proposito general, sino un ajuste fino orientado a una unica tarea de compresion de contexto.

El modelo parte de `ibm-granite/granite-4.0-h-micro` (Apache 2.0), un modelo hibrido de IBM con arquitectura GraniteMoeHybrid de 3.191.396.096 parametros. Sobre esa base se aplico un ajuste fino LoRA que se fusiono en los pesos finales, distribuidos en safetensors en bf16. El perfil de referencia declarado es P1: una RTX 4090 con vLLM 0.32.0 en bf16.

Es relevante ahora porque aborda un problema practico de los sistemas de agentes: la ventana de contexto se llena y hay que condensar el historial sin perder informacion operativa. El modelo esta disenado para ese paso de compactacion dentro de un pipeline de agentes, con un formato de salida estrictamente definido y una plantilla de prompt fija.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GraniteMoeHybrid (hibrida, segun tag `granitemoehybrid`; detalles de capas no disponibles) |
| Parametros totales | 3.191.396.096 (3,19B) |
| Parametros activos | no disponible |
| Longitud de contexto | hasta ~120.000 tokens de sesion de entrada (segun la model card) |
| Tipos de cuantizacion | no disponible (pesos publicados en bf16 safetensors) |
| Idiomas soportados | no disponible |
| Licencia | microtensor-submission (terminos en https://www.microtensor.cloud/terms) |
| Formato de pesos | safetensors (bf16) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del modelo base `ibm-granite/granite-4.0-h-micro` de IBM, etiquetada como GraniteMoeHybrid. La informacion disponible no detalla la composicion de capas, el numero de expertos ni la distribucion entre atencion y componentes de estado. El ajuste consiste en un LoRA aplicado sobre esa base y fusionado en los pesos, de modo que el artefacto final es un unico conjunto de pesos bf16 de 3,19B parametros.

El entrenamiento se documento en el repositorio con `training/recipe.json`, `training/data/sources.json` y `training/runs/run1/` (configuracion y metricas por paso de la etapa final). No se especifican en la model card el volumen de tokens de entrenamiento, la composicion del dataset ni si hubo etapas de RLHF o DPO. La innovacion tecnica destacable no esta en la arquitectura, sino en la especializacion: el modelo se optimiza para producir un resumen con nueve encabezados Markdown a partir de sesiones de agente de hasta ~120.000 tokens, con decodificacion greedy y parada en el token `<|end_of_text|>`.

## Capacidades

- Compactacion de sesiones de agente: convierte un historial de hasta ~120.000 tokens en un resumen Markdown con nueve encabezados, el formato que evalua la arena.
- Generacion de texto estructurado en Markdown siguiendo una plantilla fija de sistema, usuario y asistente.
- Seguimiento de instrucciones dentro de la plantilla de prompt de la arena.
- Uso previsto como paso de resumen y condensacion en pipelines de agentes, no como modelo conversacional general.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Razonamiento multi-paso o modo thinking: no disponible en la informacion proporcionada.
- Vision o audio: no disponible en la informacion proporcionada.

## Casos de uso

- Compactacion de contexto en agentes de larga duracion: cuando una sesion de agente se acerca al limite de la ventana, el modelo resume el historial en los nueve encabezados y permite continuar la tarea con un contexto reducido y estructurado.
- Memoria persistente entre turnos: el resumen generado se puede almacenar como memoria de sesion y reinjectar en el prompt del agente en interacciones posteriores, manteniendo decisiones, estado y tareas pendientes.
- Evaluacion y benchmarking de compresion de contexto: sirve como referencia en la arena `ctx_compress-3b-120k` de Microtensor para medir la calidad de resumenes de sesiones largas.
- Reduccion de coste en produccion: al condensar historiales largos en un resumen corto, disminuye el numero de tokens enviados al modelo principal en cada turno.
- Trazabilidad de sesiones de agente: el resumen con encabezados fijos facilita auditar que hizo el agente, que decisiones tomo y que quedo pendiente.
- Investigacion sobre ajuste fino especializado: el repositorio incluye receta y metricas de entrenamiento, util para reproducir el ajuste LoRA sobre `granite-4.0-h-micro` en tareas de compresion de contexto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 6,4 GB solo para pesos (3,19B parametros a 2 bytes), mas cache KV y overhead del runtime; en la practica conviene reservar bastante mas para sesiones de hasta ~120.000 tokens.
- GPU de referencia declarada: RTX 4090 con vLLM 0.32.0 en bf16 (perfil P1 de la arena).
- Cabe en GPU de consumo: si, en tarjetas con memoria suficiente para pesos bf16 y cache KV; la model card cita explicitamente la RTX 4090.
- Opciones de despliegue: vLLM 0.32.0 (perfil validado); otras opciones no estan documentadas en la informacion disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especializacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| mt_slm_ctx_compress-3b-120k | 3,19B | ~120.000 tokens de sesion | Compactacion de sesiones de agente (arena ctx_compress) | microtensor-submission | Hugging Face |
| ibm-granite/granite-4.0-h-micro | 3,19B (base) | no disponible | Proposito general | Apache 2.0 | Hugging Face |
| Otros modelos de la arena ctx_compress-3b-120k | no disponible | no disponible | Compactacion de contexto | no disponible | no disponible |

El modelo base es la comparacion natural: mismo tamano y misma arquitectura, pero sin el ajuste LoRA para la tarea de compactacion. No se dispone de datos de benchmarks para comparar rendimiento entre ambos en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo altamente especializado: su uso previsto es la compactacion de sesiones de agente con la plantilla fija de la arena; no esta pensado como modelo conversacional general.
- Requiere la plantilla exacta de prompt (roles de sistema, usuario y asistente con los tokens de control indicados) y decodificacion greedy con parada en `<|end_of_text|>`; desviarse de ese formato puede degradar la salida.
- La ventana de ~120.000 tokens es una cifra de la model card referida a la sesion de entrada; no se detalla el limite efectivo de contexto del modelo base.
- Riesgo de alucinacion en el resumen: al condensar sesiones largas puede omitir detalles o introducir informacion no presente en el historial; conviene validar los resumenes en produccion.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Idiomas soportados: no disponibles; no se garantiza un comportamiento equivalente en castellano.
- Licencia `microtensor-submission` (terminos en microtensor.cloud/terms): no es Apache 2.0 aunque el modelo base si lo sea; revisar las condiciones antes de cualquier uso comercial.
- El modelo tiene muy poca adopcion publica (19 descargas, 0 likes) y fue creado en diciembre de 2026; no hay evidencia externa de robustez en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ammazon/mt_slm_ctx_compress-3b-120k
- Modelo base: https://huggingface.co/ibm-granite/granite-4.0-h-micro
- Terminos de licencia Microtensor: https://www.microtensor.cloud/terms
