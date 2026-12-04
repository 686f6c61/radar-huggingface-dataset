# bluecolor777/mt_slm_ctx_compress-3b-120k

## Resumen

El modelo `mt_slm_ctx_compress-3b-120k` es un ajuste fino especializado derivado de `ibm-granite/granite-4.0-h-micro` de IBM, publicado por el usuario bluecolor777 en Hugging Face. Su proposito concreto es la compactacion de sesiones de agentes de programacion: recibe la transcripcion completa de una sesion de un agente de codigo (hasta 120.000 tokens, renderizada de forma canonica dentro de etiquetas session) y produce un resumen de compactacion estructurado en nueve secciones dentro de un presupuesto de tokens acotado. Esta pensado para el entorno de evaluacion `ctx_compress-3b-120k` de la plataforma Microtensor.

Tecnicamente, el modelo parte de la arquitectura hibrida MoE de Granite 4.0 H Micro y ha sido podado estructuralmente hasta 1.996.019.456 parametros (por debajo de los 2B), reduciendo la MLP compartida de 8192 a 3328, y posteriormente sometido a un ajuste fino completo. La atencion de la capa 5 se mantiene sin cambios como mecanismo de trazabilidad de procedencia. El resultado es un modelo de aproximadamente 4 GB en safetensors, con licencia propia de Microtensor y sin datos publicos sobre benchmarks.

Su relevancia es acotada pero clara: cubre una tarea de infraestructura para agentes (compresion de contexto largo en sesiones de codigo) que normalmente se resuelve con modelos generalistas de mayor tamano. Al reducir el modelo por debajo de 2B y especializarlo en una unica tarea, se abarata el coste de inferencia en pipelines de agentes con ventanas de contexto muy largas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido MoE (granitemoehybrid), podado estructuralmente |
| Parametros totales | 1.996.019.456 |
| Parametros activos | no disponible |
| Longitud de contexto | hasta 120.000 tokens de entrada (segun model card) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | microtensor-submission (other) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura `granitemoehybrid` de Granite 4.0 H Micro, que combina capas de mezcla de expertos con atencion hibrida. Sobre esa base se aplico una poda estructural que reduce la MLP compartida de 8192 a 3328 dimensiones, dejando el total en 1.996.019.456 parametros. La atencion de la capa 5 se preserva intacta como referencia de procedencia respecto al modelo original. Tras la poda, el modelo fue sometido a un ajuste fino completo (full fine-tuning), no a un simple LoRA.

El entrenamiento se organiza en al menos cinco etapas; la revision publicada corresponde al estado final de la etapa 5, segun el fichero `training/recipe.json`. La model card referencia registros de entrenamiento en `training/data/sources.json` y `training/runs/*/metrics.jsonl`, aunque no se detalla en la informacion disponible el volumen de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO. La inferencia prevista usa decodificacion greedy, con un maximo de 3072 tokens nuevos y parada en el token `<|end_of_text|>`, aplicando la plantilla de prompt del entorno de evaluacion.

## Capacidades

- Compactacion de sesiones de agentes de codigo: lee transcripciones de hasta 120.000 tokens y genera un resumen estructurado en nueve secciones.
- Generacion de resumenes con presupuesto de tokens controlado (maximo 3072 tokens nuevos).
- Procesamiento de contexto muy largo (hasta 120.000 tokens), adecuado para sesiones de agente prolongadas.
- Manejo de la plantilla canonica del entorno Microtensor con etiquetas session.
- Decodificacion greedy determinista, orientada a reproducibilidad en evaluacion.
- No se documentan capacidades de tool calling, vision, audio ni modo thinking en la informacion disponible.
- Capacidades multilingues: no disponibles.

## Casos de uso

- Compactacion de contexto en agentes de programacion: el modelo recibe la sesion completa de un agente (hasta 120.000 tokens) y devuelve un resumen en nueve secciones que permite continuar la conversacion sin agotar la ventana del modelo principal; es adecuado por su entrenamiento especifico en esta tarea y su bajo coste de inferencia.
- Evaluacion en el arena `ctx_compress-3b-120k`: sirve como referencia o participante en el entorno de evaluacion de Microtensor, con decodificacion greedy y presupuesto fijo de 3072 tokens para comparaciones reproducibles.
- Reduccion de costes en pipelines de agentes: al ser un modelo por debajo de 2B, puede desplegarse en GPUs de consumo para tareas de resumen de sesiones, liberando modelos mayores para la generacion principal.
- Investigacion sobre poda estructural: el modelo documenta una poda concreta (MLP compartida 8192 a 3328) y preservacion de la atencion de la capa 5, lo que lo hace util como caso de estudio de poda seguida de ajuste fino completo.
- Generacion de resumenes tecnicos de sesiones de codigo: puede producir actas estructuradas de una sesion de depuracion o desarrollo para documentacion interna, siempre que se respete el formato de nueve secciones.
- Prototipado de sistemas de memoria para agentes: integrado en un bucle de agente que trunca o resume historial, permite mantener continuidad entre turnos con un coste de contexto reducido.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en precision completa (fp16/bf16): aproximadamente 4 GB de pesos, mas overhead de activaciones y cache KV; el contexto de 120.000 tokens eleva considerablemente el consumo de memoria por la cache KV.
- En cuantizacion de 8 bits: alrededor de 2 GB de pesos; en 4 bits, alrededor de 1 GB, aunque no se documentan cuantizaciones oficiales.
- GPU recomendadas: para contexto completo de 120.000 tokens se recomienda A100 80 GB o H100; para contextos reducidos, una RTX 4090 (24 GB) o RTX 3090 puede ser suficiente.
- Cabe en GPU de consumo (RTX 4090, 3090, 4080) si se limita la longitud de contexto o se cuantiza.
- Opciones de despliegue: vLLM, TGI o llama.cpp si se generan pesos GGUF; no se documentan integraciones oficiales con Ollama.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| mt_slm_ctx_compress-3b-120k | 1.996.019.456 | 120.000 tokens | Compactacion de sesiones de agente | microtensor-submission | Hugging Face |
| ibm-granite/granite-4.0-h-micro (base) | no disponible | no disponible | Proposito general | licencia de IBM | Hugging Face |
| Modelos generalistas de ~2B para resumen | variable | variable | Resumen generico | variable | Hugging Face |

La comparacion con alternativas especializadas en compactacion de contexto no esta disponible en la informacion proporcionada. El modelo base de IBM es el referente directo, pero no se dispone de sus especificaciones completas en esta ficha.

## Limitaciones y advertencias

- Modelo altamente especializado: su entrenamiento esta orientado a la tarea de compactacion en el entorno Microtensor; su rendimiento fuera de ese formato (plantilla, etiquetas session, nueve secciones) es incierto.
- Licencia `microtensor-submission` con terminos en https://www.microtensor.cloud/terms: es necesario revisar las condiciones antes de cualquier uso comercial, ya que no es una licencia open source estandar.
- No se documentan idiomas soportados; el entrenamiento parece orientado a sesiones de codigo, probablemente en ingles, sin confirmacion.
- Riesgo de alucinacion en resumenes de sesiones largas: al comprimir hasta 120.000 tokens en 3072 tokens de salida, puede omitir o distorsionar detalles.
- Sin datos publicos de benchmarks, evaluaciones de sesgo ni pruebas de robustez.
- El contexto de 120.000 tokens exige recursos de memoria considerables en inferencia; no es adecuado para entornos con VRAM limitada si se usa el contexto completo.
- La poda estructural puede degradar capacidades generales del modelo base; no se documenta el impacto.
- No se dispone de informacion sobre cuantizaciones oficiales ni sobre el pipeline de inferencia recomendado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/bluecolor777/mt_slm_ctx_compress-3b-120k
- Modelo base: https://huggingface.co/ibm-granite/granite-4.0-h-micro
- Terminos de licencia de Microtensor: https://www.microtensor.cloud/terms
