# alphaedge-ai/gemma-3-1b-it-ast-16384

## Resumen

`alphaedge-ai/gemma-3-1b-it-ast-16384` es una version recortada (trimmed) del modelo `google/gemma-3-1b-it` de Google, optimizada especificamente para el idioma asturiano mediante reduccion de vocabulario. El proceso de trimming reduce el vocabulario original de 262.144 tokens a 16.384 tokens, lo que elimina el 93,75 % de las entradas del embedding y del head de salida, y disminuye el numero total de parametros un 28,31 % (de 999.885.952 a 716.770.432).

El modelo conserva la arquitectura y los pesos del Gemma 3 1B instruct original, pero con un vocabulario adaptado al asturiano, lo que reduce el consumo de memoria y el tamano del repositorio (1,4 GB) a costa de perder cobertura en otros idiomas. Es relevante para desarrolladores que necesiten desplegar un modelo conversacional pequeno en entornos con recursos limitados y con foco en asturiano, ya que el recorte de vocabulario reduce el coste de inferencia sin reentrenar el modelo desde cero.

La ficha se basa en la informacion publicada en el Hub de Hugging Face y en la model card del autor; los datos no disponibles se indican explicitamente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (gemma3_text), derivado de google/gemma-3-1b-it |
| Parametros totales | 716.770.432 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | No disponible en la informacion proporcionada (pesos en safetensors; el modelo base admite cuantizacion estandar, pero no se documenta en esta ficha) |
| Idiomas soportados | Asturiano (ast) como idioma objetivo; el resto de idiomas puede degradarse por el recorte de vocabulario |
| Licencia | Gemma Terms of Use (licencia `gemma`) |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo parte de `google/gemma-3-1b-it`, un transformer decoder-only de la familia Gemma 3 con 999.885.952 parametros y un vocabulario de 262.144 tokens. Sobre esa base se aplica la tecnica de trimming descrita en el blog de Hugging Face "Introduction to Trimming": se mina un corpus especifico del idioma objetivo para identificar los tokens realmente utilizados y se recorta el vocabulario a 16.384 entradas, eliminando las filas correspondientes de la matriz de embeddings y del head de salida. El resultado es un modelo de 716.770.432 parametros, un 28,31 % mas pequeno.

El corpus de minado procede del dataset `lbourdois/fineweb-2-trimming` y consta de 63.347 textos en asturiano. No se ha realizado un reentrenamiento completo ni un ajuste fino adicional documentado: el modelo conserva los pesos del Gemma 3 1B instruct original, por lo que hereda su entrenamiento (incluido el ajuste instructivo del modelo base), aunque la model card no detalla la composicion del dataset original ni si hubo RLHF o DPO. La innovacion principal es, por tanto, la reduccion de vocabulario, que disminuye el uso de memoria y el tamano del repositorio manteniendo un comportamiento esperado similar al original en el idioma objetivo.

## Capacidades

- Generacion de texto conversacional en asturiano, con plantilla de chat (`apply_chat_template`) heredada del modelo instruct base.
- Razonamiento y generacion de codigo y matematicas en la medida en que lo soporte el Gemma 3 1B instruct original; la model card no detalla capacidades especificas adicionales.
- Soporte de tool calling / function calling: no documentado en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no documentado en la informacion proporcionada.
- Capacidades multilingues: limitadas al asturiano; el recorte de vocabulario elimina tokens poco usados en ese idioma, por lo que el rendimiento en otras lenguas puede degradarse.
- Capacidades especiales (modo thinking, vision, audio): no disponibles en la informacion proporcionada; el modelo es de texto (`gemma3_text`).

## Casos de uso

- Atencion al cliente en asturiano: el modelo puede gestionar conversaciones multi-turno en asturiano con un coste de memoria reducido, adecuado para despliegues en servidores modestos o en el borde.
- Generacion de contenido editorial en asturiano: redaccion de textos, resumenes y respuestas en asturiano con un modelo de 716 millones de parametros que cabe en GPU de consumo.
- Prototipado rapido de asistentes conversacionales: su tamano (1,4 GB en el repositorio) permite cargarlo en portatiles con GPU de 8 GB o incluso en CPU para pruebas.
- Educacion y divulgacion en asturiano: generacion de explicaciones y material didactico en asturiano, aprovechando el vocabulario especializado del recorte.
- Integracion en pipelines de transformers: al usar la libreria `transformers` y safetensors, se integra directamente con `AutoModelForCausalLM` y `AutoTokenizer` en flujos existentes.
- Despliegue en entornos con restricciones de memoria: la reduccion del 28,31 % en parametros y del 93,75 % en vocabulario disminuye el footprint de inferencia frente al Gemma 3 1B original, util en contenedores o dispositivos con poca RAM/VRAM.
- Experimentacion en investigacion sobre trimming: sirve como caso de estudio reproducible para evaluar el impacto del recorte de vocabulario en un idioma de bajos recursos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas de evaluacion (MMLU, HumanEval, GSM8K u otras) ni comparaciones cuantitativas con el modelo original.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita en la informacion proporcionada. Como referencia, un modelo de 716 millones de parametros en fp16 ocupa aproximadamente 1,4 GB de pesos, mas la memoria de activaciones y KV cache; en cuantizacion de 8 bits o 4 bits el requisito seria menor, aunque no se documentan cuantizaciones publicadas para esta variante.
- GPU recomendadas: no especificadas en la informacion proporcionada; por tamano, cabria en GPU de consumo como RTX 3060/4060/4090 con holgura en fp16.
- Cabe en consumer GPU: si, por el tamano de pesos (aproximadamente 1,4 GB en fp16), aunque no se confirma en la documentacion.
- Opciones de despliegue: `transformers` (documentado en la model card), `text-generation-inference` (tag `text-generation-inference` y `endpoints_compatible` en el Hub), y potencialmente llama.cpp/Ollama si se generan pesos GGUF, aunque no se documenta en la informacion disponible.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| alphaedge-ai/gemma-3-1b-it-ast-16384 | 716.770.432 | No disponible | Asturiano (ast) | Gemma Terms of Use | Hugging Face (13 descargas) |
| google/gemma-3-1b-it | 999.885.952 | No disponible en la informacion proporcionada | Multilingue (vocabulario de 262.144 tokens) | Gemma Terms of Use | Hugging Face (modelo base oficial) |
| Otras variantes trimmed de Gemma 3 1B | No disponible | No disponible | Segun idioma objetivo | Gemma Terms of Use | No disponible en la informacion proporcionada |

La comparativa se limita al modelo base, ya que no se dispone de datos de benchmarks ni de otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- El recorte de vocabulario a 16.384 tokens elimina tokens poco frecuentes en asturiano; el rendimiento en otros idiomas puede degradarse notablemente.
- No se han publicado benchmarks que respalden el comportamiento del modelo; la afirmacion de que "deberia rendir de forma similar al original" es una expectativa del autor, no un dato verificado.
- Riesgo de alucinacion inherente a un modelo de 1B de parametros, no cuantificado en la informacion disponible.
- Sesgos conocidos: no documentados en la informacion proporcionada; se heredan los del modelo base Gemma 3.
- Restricciones de licencia: el uso se rige por los Gemma Terms of Use; el modelo no esta afiliado ni respaldado por Google. Es necesario revisar los terminos para uso comercial.
- El modelo no ha sido reentrenado ni ajustado especificamente para asturiano mas alla del recorte de vocabulario, por lo que su calidad en ese idioma depende del conocimiento previo del modelo base.
- La longitud de contexto no esta documentada en la informacion proporcionada, lo que impide planificar despliegues con ventanas largas.
- El numero de descargas (13) y likes (0) indica un uso muy limitado y poca validacion comunitaria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alphaedge-ai/gemma-3-1b-it-ast-16384
- Modelo base: https://huggingface.co/google/gemma-3-1b-it
- Dataset de minado: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
- Blog "Introduction to Trimming": https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Paper Gemma 3 Technical Report: https://arxiv.org/abs/2503.19786
- Terminos de uso de Gemma: https://ai.google.dev/gemma/terms
