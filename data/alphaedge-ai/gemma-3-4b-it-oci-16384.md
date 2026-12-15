# alphaedge-ai/gemma-3-4b-it-oci-16384

## Resumen

`alphaedge-ai/gemma-3-4b-it-oci-16384` es una version recortada (trimmed) del modelo multimodal `google/gemma-3-4b-it`, adaptada especificamente para el idioma occitano (codigo `oci`/`oc`). El autor, alphaedge-ai, ha aplicado la tecnica de trimming sobre el vocabulario original de 262.144 tokens de Gemma 3, reduciendolo a 16.384 tokens mediante mineria de los tokens mas relevantes en un corpus de 70.426 textos en occitano del dataset `lbourdois/fineweb-2-trimming`. El resultado es un modelo un 14,63% mas pequeno en parametros (de 4.300.079.472 a 3.670.770.032) y con una huella de memoria significativamente menor.

La relevancia de este modelo radica en su especializacion: al eliminar el 93,75% del vocabulario, se obtiene una variante de Gemma 3 orientada a un idioma de bajos recursos como el occitano, con un coste de inferencia reducido. No obstante, esta especializacion implica que el modelo pierde cobertura para otros idiomas, por lo que no es adecuado como sustituto generalista de Gemma 3. Hereda la arquitectura multimodal de Gemma 3 (image-text-to-text) y la licencia Gemma.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (Gemma 3), derivada de google/gemma-3-4b-it |
| Parametros totales | 3.670.770.032 (frente a 4.300.079.472 del original) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos en safetensors; el repo ocupa 7,3 GB) |
| Idiomas soportados | Occitano (`oc`) |
| Licencia | Gemma Terms of Use |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo parte de `google/gemma-3-4b-it`, un transformer multimodal de la familia Gemma 3 desarrollada por Google, capaz de procesar texto e imagenes (pipeline `image-text-to-text`). Sobre esa base, alphaedge-ai aplica trimming de vocabulario: se seleccionan los 16.384 tokens mas frecuentes en un corpus de 70.426 textos en occitano (dataset `lbourdois/fineweb-2-trimming`) y se recorta la matriz de embeddings y la capa de salida del modelo al nuevo vocabulario. El proceso reduce el numero total de parametros en un 14,63% y el tamano del vocabulario en un 93,75%.

No se documenta en la informacion disponible si hubo reentrenamiento adicional, fine-tuning posterior al recorte, ni detalles sobre datos de alineacion (RLHF/DPO) especificos para esta variante. El modelo conserva las innovaciones del Gemma 3 original (segun el informe tecnico arXiv:2503.19786), pero no se detallan en la model card.

## Capacidades

- Generacion de texto conversacional en occitano (pipeline `text-generation`, formato chat con `apply_chat_template`).
- Capacidad multimodal heredada de Gemma 3 (image-text-to-text), aunque no se documenta su rendimiento tras el trimming.
- Razonamiento y generacion de codigo: no disponible de forma verificada tras el recorte de vocabulario.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: limitadas al occitano; la model card advierte explicitamente que puede no funcionar bien en otros idiomas porque se eliminaron tokens no frecuentes en occitano.
- Capacidades especiales (vision, audio, thinking mode): vision heredada de la arquitectura base, sin datos de rendimiento; audio y thinking mode no disponibles.

## Casos de uso

- Generacion de texto en occitano para aplicaciones culturales y educativas: el modelo puede producir respuestas conversacionales en occitano gracias a su vocabulario especializado de 16.384 tokens, adecuado para entornos de preservacion linguistica.
- Chatbots de atencion al publico en occitano: integrable mediante `transformers` y `apply_chat_template` para conversaciones multi-turno en este idioma, con menor huella de memoria que el Gemma 3 original.
- Investigacion en procesamiento de lenguas de bajos recursos: sirve como caso de estudio reproducible de la tecnica de trimming aplicada a un modelo multimodal, con dataset y metodo documentados.
- Despliegue en entornos con recursos limitados: al reducir parametros un 14,63% y el vocabulario un 93,75%, el modelo ocupa menos memoria y puede ejecutarse en GPUs de gama media para tareas en occitano.
- Prototipado de asistentes regionales: util para proyectos en zonas occitanoparlantes (Occitania, Valle de Aran) que necesiten un modelo ligero y localizado.
- Evaluacion comparativa de trimming: permite medir el impacto del recorte de vocabulario frente al Gemma 3 original en tareas de generacion en occitano, usando el mismo pipeline de inferencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo indica que el modelo recortado "deberia comportarse de forma similar al original" con 16.384 tokens, sin aportar metricas numericas (MMLU, HumanEval, GSM8K u otras).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el repo pesa 7,3 GB en safetensors, lo que orienta a un requisito de memoria en torno a esa cifra en precision completa, menor con cuantizacion.
- GPU recomendadas: no disponible en la informacion proporcionada.
- Cabe en GPU consumer: no confirmado; el tamano de 3.670.770.032 parametros sugiere que puede caber en GPUs consumer de gama alta con cuantizacion, pero no hay datos verificados.
- Opciones de despliegue: transformers (documentado en la model card); el tag `text-generation-inference` y `endpoints_compatible` sugiere compatibilidad con TGI y endpoints gestionados. No se documenta soporte de llama.cpp, Ollama ni vLLM.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| alphaedge-ai/gemma-3-4b-it-oci-16384 | 3.670.770.032 | No disponible | Occitano | Gemma Terms of Use | Hugging Face (37 descargas) |
| google/gemma-3-4b-it | 4.300.079.472 | No disponible | Multilingue | Gemma Terms of Use | Hugging Face |
| Otras variantes trimmed de Gemma 3 | No disponible | No disponible | Segun idioma | Gemma Terms of Use | No disponible |

La comparativa principal es frente al modelo base: el recorte reduce parametros un 14,63% y vocabulario un 93,75%, a cambio de perder cobertura multilingue. No se dispone de datos de rendimiento comparado ni de otras alternativas especificas para occitano en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible; al derivar de Gemma 3 hereda los sesgos del modelo base, no documentados en esta ficha.
- Riesgo de alucinacion: no cuantificado; la model card no aporta evaluaciones.
- Limitaciones de contexto o idioma: la model card advierte que el modelo puede no funcionar bien en otros idiomas distintos del occitano, ya que se eliminaron tokens no frecuentes en el corpus de mineria. La longitud de contexto no esta documentada.
- Restricciones de licencia: uso gobernado por los Gemma Terms of Use; el modelo no esta afiliado ni respaldado por Google. Es necesario revisar las condiciones para uso comercial.
- Caveats para produccion: el modelo tiene solo 37 descargas y 0 likes, con creacion en 2026-05-05 y actualizacion en 2026-12-15; no hay benchmarks publicados que validen su calidad tras el trimming. El rendimiento multimodal (vision) tras el recorte no esta verificado. No se documentan opciones de cuantizacion ni soporte de motores de inferencia alternativos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alphaedge-ai/gemma-3-4b-it-oci-16384
- Modelo base: https://huggingface.co/google/gemma-3-4b-it
- Dataset de mineria: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
- Blog sobre trimming: https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Informe tecnico de Gemma 3: https://arxiv.org/abs/2503.19786
- Terminos de uso de Gemma: https://ai.google.dev/gemma/terms
