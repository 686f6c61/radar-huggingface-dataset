# alphaedge-ai/gemma-3-1b-it-che-16384

## Resumen

`alphaedge-ai/gemma-3-1b-it-che-16384` es una version podada (*trimmed*) de `google/gemma-3-1b-it`, el modelo instructivo de 1.000 millones de parametros de la familia Gemma 3 de Google. El autor, `alphaedge-ai`, ha reducido el vocabulario del tokenizador de 262.144 a 16.384 tokens mediante la tecnica de *trimming* descrita por Loick Bourdois y colaboradores, con el objetivo de especializar el modelo en checheno (`ce`) y disminuir su huella de memoria.

La poda del vocabulario elimina el 93,75% de las entradas del tokenizador y reduce el numero total de parametros de 999.885.952 a 716.770.432, lo que supone un 28,31% menos de peso. El resultado es un modelo de generacion de texto conversacional, compatible con `transformers` y con la API de text-generation-inference, que conserva la arquitectura `gemma3_text` del original pero pierde cobertura linguistica fuera del checheno.

Su relevancia radica en el uso de una tecnica de compresion muy agresiva para adaptar un modelo multimodal/instructivo de Google a un idioma de bajos recursos, con un repositorio de solo 1,4 GB. Es un caso practico de optimizacion de vocabulario para despliegue en entornos con memoria limitada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (`gemma3_text`) |
| Parametros totales | 716.770.432 (frente a 999.885.952 del original) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la informacion proporcionada (el sufijo `-16384` del ID sugiere 16.384 tokens, pero no se confirma en la model card) |
| Tipos de cuantizacion | No disponible (pesos en safetensors; cuantizacion no documentada) |
| Idiomas soportados | Checheno (`ce`) |
| Licencia | Gemma Terms of Use |
| Formato de pesos | safetensors |

Datos adicionales del repositorio: tamano del repo 1,4 GB, libreria `transformers`, pipeline `text-generation`, 67 descargas y 0 likes en el momento de la consulta.

## Arquitectura y entrenamiento

El modelo hereda la arquitectura `gemma3_text` de Gemma 3, un transformer decoder-only con atencion por ventanas deslizantes y atencion global combinadas, tal como se describe en el informe tecnico de Gemma 3 (arXiv:2503.19786). No se ha reentrenado el modelo: la unica modificacion respecto al original es la reduccion del vocabulario del tokenizador y, en consecuencia, de las matrices de embedding y de la cabeza de salida (`lm_head`), lo que explica la reduccion de parametros.

El proceso de *trimming* se apoyo en el conjunto de datos `lbourdois/fineweb-2-trimming`, con 25.249 textos utilizados para el minado de frecuencias y la seleccion de los 16.384 tokens finales. No se documenta en la informacion disponible ningun ajuste fino posterior, ni datos sobre RLHF, DPO o composicion del corpus de entrenamiento original de Gemma 3.

## Capacidades

- Generacion de texto conversacional en checheno, con plantilla de chat (`apply_chat_template`) heredada de Gemma 3 IT.
- Razonamiento basico y respuesta a instrucciones, al derivar de un modelo instructivo.
- Capacidad multilingue muy limitada: la model card advierte explicitamente de que el rendimiento en otros idiomas puede degradarse porque se eliminaron tokens poco frecuentes en el idioma objetivo.
- No se documenta soporte de tool calling, function calling, agentes, modo *thinking*, vision ni audio en la informacion proporcionada.
- Compatible con `text-generation-inference` y con `endpoints_compatible` segun las etiquetas del Hub.

## Casos de uso

- Generacion de texto y respuestas conversacionales en checheno: el modelo puede utilizarse como asistente de chat en checheno gracias a la plantilla de chat heredada de Gemma 3 IT y a un vocabulario especializado en ese idioma.
- Despliegue en dispositivos con memoria limitada: con 716 millones de parametros y un repositorio de 1,4 GB, es viable ejecutarlo en GPUs de consumo o incluso en CPU para tareas de baja latencia.
- Prototipado rapido de aplicaciones en checheno: sirve para validar pipelines de generacion de texto en un idioma de bajos recursos sin necesidad de infraestructura de gran escala.
- Traduccion o resumen asistido checheno-castellano en entornos de investigacion: aunque el rendimiento multilingue es limitado, puede emplearse como base para experimentos de ajuste fino.
- Educacion y divulgacion linguistica: generacion de material textual en checheno para proyectos de preservacion de lenguas minoritarias.
- Investigacion sobre tecnicas de *trimming* de vocabulario: el modelo es un caso reproducible de como reducir el tamano de un LLM sin reentrenar, util para estudiar el impacto de la poda en el rendimiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 716 millones de parametros en fp16 se situaria en torno a 1,5 GB de pesos, y menos con cuantizacion (estimacion orientativa, no documentada en la model card).
- GPU recomendadas: no disponible en la informacion proporcionada.
- Cabe en GPU de consumo: si, por tamano (716 M de parametros), aunque no se especifican modelos concretos.
- Opciones de despliegue: `transformers` (documentado en la model card) y `text-generation-inference` (etiqueta del Hub). Otras opciones como llama.cpp, Ollama o vLLM no estan documentadas.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Vocabulario | Contexto | Licencia | Notas |
|---|---|---|---|---|---|
| `alphaedge-ai/gemma-3-1b-it-che-16384` | 716.770.432 | 16.384 | No disponible | Gemma Terms of Use | Podado para checheno |
| `google/gemma-3-1b-it` | 999.885.952 | 262.144 | No disponible | Gemma Terms of Use | Modelo base original |
| Otros modelos podados por *trimming* | No disponible | No disponible | No disponible | No disponible | No se dispone de datos comparativos en la informacion proporcionada |

No se dispone de datos de rendimiento comparativo entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- El rendimiento en idiomas distintos del checheno puede degradarse notablemente, ya que se eliminaron tokens del vocabulario original.
- No se han publicado benchmarks que validen la calidad del modelo tras la poda.
- Riesgo de alucinacion inherente a modelos de 1.000 millones de parametros, no cuantificado en la informacion disponible.
- La licencia Gemma Terms of Use impone restricciones de uso comercial y obligaciones de atribucion; el modelo no esta afiliado ni respaldado por Google.
- La longitud de contexto no se documenta de forma explicita en la model card, solo se sugiere por el sufijo del ID.
- El modelo no ha sido reentrenado tras la poda; la adaptacion al checheno se limita al vocabulario.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alphaedge-ai/gemma-3-1b-it-che-16384
- Modelo base: https://huggingface.co/google/gemma-3-1b-it
- Blog sobre *trimming*: https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Dataset de minado: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
- Informe tecnico de Gemma 3: https://arxiv.org/abs/2503.19786
- Terminos de uso de Gemma: https://ai.google.dev/gemma/terms
