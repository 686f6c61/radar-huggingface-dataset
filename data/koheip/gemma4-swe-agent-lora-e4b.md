# koheip/gemma4-swe-agent-lora-e4b

## Resumen

Gemma 4 E4B SWE-agent LoRA es un adaptador LoRA desarrollado por el usuario koheip para el modelo base `google/gemma-4-e4b-it-qat-w4a16-ct`, una variante cuantizada del modelo Gemma 4 de Google en su tamano E4B. El adaptador se entrena mediante destilacion a partir de trayectorias generadas por el modelo mayor Gemma 4 31B, con el objetivo de transferir capacidades de agente de codigo (resolucion de tareas de software) a un modelo mas pequeno y eficiente. Se publica en el contexto de la competicion Gemma 4 Developer Agent de Kaggle, en la categoria de modelos pequenos.

El adaptador se entrena sobre 111 trayectorias exitosas de Gemma 4 31B, correspondientes a 63 tareas de practica, con 56 pasos de optimizador y secuencias truncadas a 16.384 tokens. El resultado, segun la propia model card, es un cambio de comportamiento sin mejora en la resolucion: el agente realiza mas llamadas a herramientas por tarea (15,8 frente a 10,6) pero tambien mas timeouts (de 1 a 7) y mas parches vacios (de 1 a 7), resolviendo 2 de 39 tareas reservadas para evaluacion.

El interes de esta ficha es doble: por un lado, documenta un experimento de destilacion de agentes de codigo hacia modelos pequenos; por otro, es un ejemplo honesto de resultado negativo publicado con transparencia. No obstante, la informacion disponible es muy limitada (0 descargas, 0 likes, repositorio de 0,0 GB) y muchos datos tecnicos no estan disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer Gemma 4 (modelo base cuantizado QAT w4a16) |
| Parametros totales | no disponible (adaptador LoRA; el modelo base es E4B) |
| Parametros activos | no aplica (no es MoE segun la informacion disponible) |
| Longitud de contexto | no disponible (secuencias de entrenamiento truncadas a 16.384 tokens) |
| Tipos de cuantizacion | adaptador en safetensors; modelo base en w4a16 (QAT) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador es un LoRA (Low-Rank Adaptation) sobre el modelo base `google/gemma-4-e4b-it-qat-w4a16-ct`, que es una version de Gemma 4 E4B instruction-tuned con cuantizacion consciente del entrenamiento (QAT) en formato w4a16. El adaptador se entrena mediante destilacion de trayectorias: se recogen 111 trayectorias exitosas generadas por el modelo mayor Gemma 4 31B sobre 63 tareas de practica, y se ajusta el adaptador para imitar ese comportamiento de agente de codigo. El entrenamiento consta de 56 pasos de optimizador con secuencias truncadas a 16.384 tokens.

No se dispone de informacion sobre la composicion exacta del dataset de destilacion, hiperparametros del LoRA (rango, alpha, dropout), funcion de perdida ni detalles del pipeline de recoleccion de trayectorias. La model card indica explicitamente que la destilacion cambio el comportamiento del agente (mas llamadas a herramientas) pero no mejoro la tasa de resolucion, y que los timeouts y los parches vacios aumentaron.

## Capacidades

- Generacion de texto y razonamiento general heredados del modelo base Gemma 4 E4B instruction-tuned.
- Comportamiento de agente de codigo: el adaptador esta disenado para tareas de resolucion de issues en repositorios (estilo SWE-bench), con llamadas a herramientas y edicion de ficheros.
- Tool calling / function calling: el entrenamiento se basa en trayectorias de agente con llamadas a herramientas, por lo que el adaptador refuerza ese patron.
- Razonamiento multi-paso: el adaptador incrementa el numero de llamadas a herramientas por tarea (15,8 frente a 10,6 en el modelo base), lo que sugiere un comportamiento mas persistente pero no necesariamente mas eficaz.
- Capacidades multilingues: no disponible.
- Capacidades especiales (vision, audio, thinking mode): no disponible en la informacion proporcionada.

## Casos de uso

- Investigacion en destilacion de agentes: el adaptador sirve como caso de estudio reproducible para analizar por que la destilacion de trayectorias de un modelo mayor no mejora la resolucion en un modelo pequeno. Es adecuado por la transparencia de la model card y la disponibilidad del modelo base.
- Reproduccion de experimentos de la competicion Kaggle Gemma 4 Developer Agent: util para participantes que quieran comparar estrategias de destilacion en la categoria de modelos pequenos.
- Analisis de comportamiento de agentes: permite estudiar el aumento de llamadas a herramientas (de 10,6 a 15,8) y su correlacion con timeouts y parches vacios en pipelines de evaluacion tipo SWE-bench.
- Prototipado de agentes de codigo en entornos con recursos limitados: al partir de un modelo E4B cuantizado w4a16, puede desplegarse en hardware modesto para pruebas de concepto, aunque con baja tasa de exito (2 de 39 tareas).
- Base para fine-tuning adicional: el adaptador puede servir como punto de partida para experimentos de RL o correccion de comportamiento (por ejemplo, penalizar timeouts) sobre el mismo modelo base.
- Docencia y divulgacion: ejemplo real de resultado negativo en destilacion de agentes, util para formar a desarrolladores en la evaluacion critica de model cards.

## Benchmarks y rendimiento

Los unicos datos publicados en la model card son los de la evaluacion del agente sobre 39 tareas reservadas (excluyendo las 63 de entrenamiento):

| Metrica | Modelo base (sin adaptador) | Con adaptador LoRA |
|---|---|---|
| Tareas resueltas (de 39) | no disponible | 2 |
| Llamadas a herramientas por tarea | 10,6 | 15,8 |
| Timeouts | 1 | 7 |
| Parches vacios | 1 | 7 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; al tratarse de un modelo E4B con cuantizacion w4a16, la huella es reducida, pero no se proporcionan cifras concretas.
- GPU recomendadas: no disponible.
- Cabe en consumer GPU: probablemente si, dado el tamano E4B y la cuantizacion w4a16, pero no se confirma en la informacion disponible.
- Opciones de despliegue: al ser un adaptador PEFT sobre un modelo de la familia Gemma, es compatible con el ecosistema Hugging Face Transformers y PEFT; no se detallan opciones como vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento agente | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Gemma 4 E4B SWE-agent LoRA (este) | adaptador sobre E4B | no disponible | 2/39 tareas resueltas | Apache 2.0 | Hugging Face |
| Gemma 4 E4B base (sin adaptador) | E4B | no disponible | resuelve menos tareas pero con menos timeouts | Apache 2.0 | Hugging Face |
| Gemma 4 31B (profesor) | 31B | no disponible | genera las trayectorias exitosas usadas en destilacion | Apache 2.0 | Hugging Face |

No se dispone de datos comparativos con otros adaptadores de agente de codigo de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Resultado negativo documentado: el adaptador no mejora la tasa de resolucion y aumenta timeouts y parches vacios, por lo que no se recomienda para produccion.
- Sesgos conocidos: no disponible.
- Riesgo de alucinacion: no evaluado en la informacion disponible; el modelo base es un modelo de lenguaje y conserva ese riesgo.
- Limitaciones de contexto o idioma: no se especifican idiomas soportados; las secuencias de entrenamiento se truncaron a 16.384 tokens, lo que puede limitar tareas con contexto mayor.
- Restricciones de licencia: Apache 2.0, igual que Gemma 4; conviene revisar los terminos de uso de Gemma 4 de Google para uso comercial.
- Caveat para produccion: el adaptador solo se ha evaluado en 39 tareas de un benchmark tipo SWE-bench, sin datos de robustez, latencia ni coste.
- Repositorio con 0 descargas y 0 likes, de 0,0 GB, lo que sugiere que el adaptador podria no estar subido o ser de tamano despreciable; verificar antes de usarlo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/koheip/gemma4-swe-agent-lora-e4b
- Modelo base: https://huggingface.co/google/gemma-4-e4b-it-qat-w4a16-ct
- Competicion Kaggle Gemma 4 Developer Agent: https://www.kaggle.com/competitions/gemma-4-developer-agent
- Writeup "Fast Beats Deep" (seccion 6): https://www.kaggle.com/competitions/gemma-4-developer-agent-paper/writeups/new-writeup-1793001375833
