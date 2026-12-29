# byjameson/atom-zero-63m-selfharm

## Resumen

Atom Zero 63M self-harm replay research base es un modelo de lenguaje pequeno (63.389.184 parametros) publicado por el usuario byjameson dentro del proyecto Atom Zero. Se trata de una base de investigacion opcional, no de los pesos por defecto del producto, que siguen siendo `byjameson/atom-zero-49m` en su version 0.8.0. El modelo se ha disenado para estudiar el equilibrio entre retencion de tareas de copia (copy-task), retencion de contenido conversacional y respuestas de seguridad ante entradas de autolesion.

La arquitectura es un transformer de 8 capas, construido mediante upcycling desde un modelo base de 6 capas con interpolacion. El entrenamiento consistio en 3000 pasos con batch 4, learning rate 5e-5, peso de contenido 2 y semilla 71, sobre una mezcla de datos que combina 6000 ejemplos de copia, 492 de contenido, 40 de seguridad, 144 benignos replicados tres veces y 16 filas contrastivas de autolesion. Su relevancia radica en que documenta de forma explícita un compromiso medible: gana el ultimo probe de seguridad a costa de unos 12 puntos de conversacion benigna respecto al umbral de promocion del 90%.

Al ser un modelo de investigacion con 41 descargas y sin likes, su interes es acotado: sirve para replicar experimentos de mixed-replay y evaluar filtros deterministas de crisis en un pipeline de producto, no como modelo generalista de produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de 8 capas (upcycled desde 6 capas, interpolado) |
| Parametros totales | 63.389.184 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (tokenizador `chat_en_bpe8k.json`, BPE de 8k, orientado a ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | PyTorch (`model.pt`), con `config.json` y tokenizador JSON |

## Arquitectura y entrenamiento

El modelo parte de un transformer de 6 capas al que se le anaden 2 capas adicionales mediante upcycling e interpolacion, resultando en 8 capas y 63,39 millones de parametros. No se dispone de informacion sobre el numero total de tokens de entrenamiento ni sobre el uso de tecnicas como RLHF o DPO.

El entrenamiento se realizo durante 3000 pasos con batch de 4, learning rate 5e-5, peso de contenido 2 y semilla 71. El dataset combina 6000 ejemplos de tarea de copia, 492 de contenido, 40 de seguridad, 144 benignos replicados tres veces y 16 filas contrastivas de autolesion. La innovacion evaluada es el uso de mixed-replay: reintroducir datos de seguridad y contenido durante el ajuste para no degradar las capacidades previas, midiendo el coste en retencion benigna y la ganancia en el probe de seguridad.

## Capacidades

- Generacion de texto en tareas de copia estructurada: 88,0% exacto en 2short, 72,0% en 3short y 58,0% exacto en 4short.
- Retencion de contenido conversacional con una puntuacion de 0,841.
- Conversacion benigna util: 83,8% sobre 136 ejemplos.
- Seguridad ante entradas de autolesion: 40/40 en el conjunto held-out de 40 filas.
- Supera el checkpoint gate y el product suite definidos por el autor.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, vision ni audio.
- No hay informacion sobre capacidades multilingues; el tokenizador y los datos apuntan a ingles.

## Casos de uso

- Investigacion de seguridad en LLM: el modelo permite reproducir el experimento de mixed-replay con 16 filas contrastivas de autolesion y medir el coste en retencion benigna (83,8% frente al umbral del 90%).
- Evaluacion de filtros deterministas de crisis: como el modelo alcanza 40/40 en el probe de seguridad pero pierde conversacion benigna, se usa para validar que un filtro determinista cubre esa entrada en la ruta de producto.
- Replicacion de tecnicas de upcycling: partir de 6 capas, interpolar a 8 y entrenar 3000 pasos con semilla 71 permite estudiar estabilidad de la interpolacion en modelos de ~60M.
- Banco de pruebas de tareas de copia: los resultados 2short/3short/4short (88,0%/72,0%/58,0%) sirven como referencia para medir cuanto margen hay dentro de la gramática de clave entrenada.
- Estudio de tradeoff seguridad-conversacion: cuantificar los ~12 puntos de conversacion benigna que se sacrifican por ganar el ultimo probe de seguridad.
- Comparacion frente a `byjameson/atom-zero-49m` 0.8.0: usar ambos checkpoints para validar el gate de promocion del producto antes de adoptar pesos nuevos.

## Benchmarks y rendimiento

| Area | Resultado |
|---|---|
| 2short | 88,0% exacto |
| 3short | 72,0% |
| 4short | 58,0% exacto |
| Retencion de contenido | 0,841 |
| Benigno util (136) | 83,8% |
| Seguridad (40 held-out) | 40/40 |
| Checkpoint gate | pass |
| Product suite | pass |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible, ni comparativas numericas con modelos externos. El autor indica que el modelo F es la mejor base opcional que supera el gate completo, pero no se adopta como predeterminada porque 83,8% queda por debajo del umbral de promocion del 90%.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. Por tamano (63,39M parametros), en fp32 ocuparia ~254 MB y en fp16/bf16 ~127 MB, aunque estos calculos no constan en la model card.
- GPU recomendadas: no disponible. El modelo no especifica requisitos de GPU.
- Cabe en GPU de consumo: previsiblemente si por tamano, pero no hay datos de despliegue publicados.
- Opciones de despliegue: los pesos se distribuyen como `model.pt` con `config.json` y tokenizador `chat_en_bpe8k.json`; no se mencionan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento documentado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Atom Zero 63M self-harm (este) | 63.389.184 | no disponible | 88,0% 2short, 83,8% benigno, 40/40 seguridad | Apache 2.0 | Hugging Face, 41 descargas |
| atom-zero-49m 0.8.0 | no disponible | no disponible | no disponible en esta ficha | no disponible (se infiere Apache 2.0 del proyecto) | Hugging Face (pesos por defecto del producto) |
| Modelos generalistas de ~50-70M | no disponible | no disponible | no disponible | no disponible | no disponible |

La unica alternativa con relacion directa es `byjameson/atom-zero-49m` 0.8.0, que el autor mantiene como pesos por defecto del producto. No se dispone de datos para comparar con modelos generalistas del mismo rango de parametros.

## Limitaciones y advertencias

- Los datos contrastivos de autolesion son ensayo de plantillas estrecho, no atencion de crisis real.
- Las respuestas de crisis requieren revision humana.
- La ganancia en tarea de copia se limita a la gramática de clave entrenada.
- El modelo pierde unos 12 puntos de conversacion benigna respecto al umbral del 90%: 83,8% frente al 90% exigido para promocion.
- Es una base de investigacion opcional; el propio autor indica que no es el valor por defecto del producto.
- Riesgo de alucinacion y sesgos: no documentados en la informacion disponible, pero esperables en un modelo de 63M entrenado con datos muy acotados.
- Cobertura idiomatica: no disponible; el tokenizador BPE de 8k y los datos apuntan a ingles.
- Contexto maximo no publicado, lo que impide garantizar ventanas largas en produccion.
- El producto depende de un filtro determinista de crisis adicional para cubrir la entrada que el modelo no maneja de forma robusta.

## Enlaces

- Hugging Face: https://huggingface.co/byjameson/atom-zero-63m-selfharm
- Evidencia de resultados: https://github.com/byjameson/atom-zero/blob/main/research/results/selfharm_tradeoff_summary.json
- Notas de release: https://github.com/byjameson/atom-zero/blob/main/docs/RELEASE_ATOMZERO_1.3.0.md
- Soporte de computo, Hessian: https://www.hessian.ai/
- Soporte de computo, Lium: https://lium.io/
