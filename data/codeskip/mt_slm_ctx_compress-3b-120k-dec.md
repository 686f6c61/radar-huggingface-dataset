# codeskip/mt_slm_ctx_compress-3b-120k-dec

## Resumen

`mt_slm_ctx_compress-3b-120k-dec` es un modelo de lenguaje especializado publicado por el usuario `codeskip` para la arena `ctx_compress-3b-120k-dec` de la plataforma Microtensor. Su tarea concreta es la compresion de contexto: toma la sesion completa de un agente de programacion de hasta 120.000 tokens y la condensa en un resumen estructurado de nueve epigrafes. No es un modelo de proposito general, sino una herramienta de infraestructura para pipelines de agentes que necesitan gestionar ventanas de contexto largas sin perder informacion operativa.

El modelo parte de `ibm-granite/granite-4.0-h-micro` (commit `d5f01a3ea75f088947be3aae039f4ad52837dfde`), un modelo hibrido de tipo MoE de IBM con licencia Apache 2.0, y se ha ajustado mediante LoRA fusionado en los pesos base. El resultado son 3.191.396.096 parametros en precision bf16, con un repositorio de 6,4 GB.

La relevancia es acotada pero clara: la compresion de sesiones de agente es un cuello de botella real en sistemas multi-turno con herramientas, y un modelo pequeno y dedicado a esa tarea puede integrarse en un bucle de agente con coste de inferencia bajo. La licencia `microtensor-submission` condiciona fuertemente su uso fuera del entorno de la arena.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GraniteMoEHybrid (hibrida MoE, heredada de `ibm-granite/granite-4.0-h-micro`) |
| Parametros totales | 3.191.396.096 |
| Parametros activos | no disponible |
| Longitud de contexto | 120.000 tokens (ventana de entrada de la tarea de compresion) |
| Tipos de cuantizacion | no disponible (pesos publicados en bf16) |
| Idiomas soportados | no disponible |
| Licencia | `microtensor-submission` (license: other; enlace a terminos en la model card) |
| Formato de pesos | safetensors (carga con `AutoModelForCausalLM`) |

## Arquitectura y entrenamiento

La arquitectura subyacente es `granitemoehybrid`, la familia hibrida de mezcla de expertos de IBM Granite 4.0. El modelo conserva la estructura del base `granite-4.0-h-micro` y anade un ajuste fino con LoRA que se ha fusionado en los pesos, de modo que el repositorio se carga como un modelo denso estandar mediante `AutoModelForCausalLM`. La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si hubo etapas de RLHF o DPO.

El ajuste esta orientado a una unica tarea: recibir una sesion de agente de programacion de hasta 120.000 tokens y emitir un resumen con nueve epigrafes fijos. El directorio `training/` del repositorio contiene el registro exigido por la arena (incluido `training/recipe.json` con la receta de entrenamiento), aunque la model card indica que ese contenido nunca se puntua. No se documentan innovaciones tecnicas adicionales como decodificacion especulativa o atencion lineal especifica del ajuste.

## Capacidades

- Compresion de contexto de sesiones de agente de programacion en un resumen de nueve epigrafes, con entradas de hasta 120.000 tokens.
- Generacion de texto y resumen estructurado heredados del modelo base Granite 4.0.
- Razonamiento sobre trazas de herramientas y turnos multiples de un agente, orientado a preservar la informacion operativa en el resumen.
- Capacidad de codigo y matematicas heredada del base, no verificada de forma especifica para este ajuste.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Modo thinking, vision o audio: no disponible.

## Casos de uso

- Compresion de sesiones de agente de programacion: el modelo recibe la traza completa de hasta 120.000 tokens y devuelve un resumen de nueve epigrafes que se reinyecta como contexto en la siguiente iteracion del agente, reduciendo el coste de tokens sin perder el hilo de la tarea.
- Integracion en bucles de agente con memoria limitada: al ser un modelo de 3,2 mil millones de parametros, puede ejecutarse en la misma infraestructura que el agente principal o en una GPU separada de gama media, actuando como etapa de compactacion entre turnos.
- Evaluacion comparativa en la arena `ctx_compress-3b-120k-dec`: sirve como referencia para medir la calidad de resumenes de contexto frente a otros participantes de la misma tarea en Microtensor.
- Post-procesado de logs de sesiones de CI/CD: condensar trazas largas de ejecuciones de agentes de codigo en resumenes legibles para revision humana o para alimentar dashboards de observabilidad.
- Generacion de notas de traspaso entre agentes: cuando un agente debe ceder la tarea a otro, el modelo produce un resumen estructurado con el estado, las decisiones tomadas y los pendientes, a partir del historial completo.
- Investigacion sobre compresion de contexto: permite estudiar como se degrada la informacion al comprimir sesiones largas en un numero fijo de epigrafes, con un modelo pequeno y reproducible a partir de un base abierto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 6,4 GB solo para pesos, mas overhead de activaciones y cache KV; en la practica, entre 8 y 12 GB para entradas cortas, y bastante mas para entradas cercanas a los 120.000 tokens por el coste de la cache KV.
- Cuantizacion: no se publican versiones GGUF ni cuantizadas; habria que generarlas a partir de los safetensors.
- GPU recomendadas: A100 o H100 para procesar entradas de 120.000 tokens con latencia razonable; RTX 4090 (24 GB) para entradas moderadas; GPUs de 16 GB pueden servir para entradas cortas en bf16 o tras cuantizacion a 8 bits.
- Cabe en GPU de consumo: si, en RTX 4090 y potencialmente en RTX 4080 o 4070 Ti Super con cuantizacion, siempre que la longitud de entrada se mantenga muy por debajo del maximo.
- Opciones de despliegue: `transformers` con `AutoModelForCausalLM` es la via documentada; vLLM, llama.cpp, Ollama o TGI no estan confirmados en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `codeskip/mt_slm_ctx_compress-3b-120k-dec` | 3,19 B | 120.000 tokens (entrada de la tarea) | Compresion de contexto de agente | `microtensor-submission` | Hugging Face |
| `ibm-granite/granite-4.0-h-micro` | no disponible | no disponible | Proposito general | Apache 2.0 | Hugging Face |
| Otros participantes de la arena `ctx_compress-3b-120k-dec` | no disponible | no disponible | Compresion de contexto | no disponible | Microtensor |

La comparativa con alternativas de la misma categoria no esta disponible: la informacion proporcionada no incluye otros modelos de compresion de contexto ni sus resultados en la arena.

## Limitaciones y advertencias

- La licencia `microtensor-submission` remite a los terminos de Microtensor; no se garantiza el uso comercial libre y conviene revisar el enlace de licencia antes de cualquier despliegue en produccion.
- El modelo esta disenado para una unica tarea (resumen de nueve epigrafes); su uso como modelo conversacional general no esta validado y probablemente degrade la calidad respecto al base.
- No se documentan idiomas soportados; el comportamiento multilingue es incierto y no verificado.
- Riesgo de alucinacion y de perdida de informacion al comprimir 120.000 tokens en un resumen corto: los detalles omitidos no son recuperables a partir de la salida.
- No hay datos de benchmarks, sesgos conocidos ni evaluaciones de seguridad en la informacion disponible.
- El repositorio tiene cero descargas y cero likes en el momento de la consulta; no existe validacion de la comunidad.
- La model card advierte que el contenido de `training/` es solo registro de la arena y no se puntua; no debe tratarse como parte del modelo desplegable.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/codeskip/mt_slm_ctx_compress-3b-120k-dec
- Modelo base: https://huggingface.co/ibm-granite/granite-4.0-h-micro
- Commit del base: `d5f01a3ea75f088947be3aae039f4ad52837dfde`
- Terminos de licencia: https://www.microtensor.cloud/terms
- Receta de entrenamiento: `training/recipe.json` dentro del repositorio
