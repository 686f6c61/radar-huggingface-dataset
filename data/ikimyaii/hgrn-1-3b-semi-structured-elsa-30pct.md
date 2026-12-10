# ikimyaii/HGRN-1.3B-semi-structured-ELSA-30pct

## Resumen

HGRN-1.3B-semi-structured-ELSA-30pct es un modelo de lenguaje derivado de fla-hub/hgrn-1.3B-100B al que se le ha aplicado una poda semi-estructurada del 30% mediante el metodo ELSA (paper arXiv:2510.01650). Lo publica el usuario ikimyaii como baseline para su propio metodo EHWS, dentro de un trabajo comparativo sobre poda de modelos HGRN. El resultado es un checkpoint de 1.364 millones de parametros en el que las matrices lineales podadas conservan exactamente el 70% de sus pesos por fila, mientras que los embeddings y la cabeza de lenguaje permanecen intactos.

La relevancia de esta ficha es doble: por un lado documenta un ejemplo reproducible de poda semi-estructurada (row-wise) sobre una arquitectura lineal recurrente (HGRN), un terreno mucho menos explorado que la poda de transformers clasicos; por otro, ofrece puntos de referencia de perplejidad y de tareas zero-shot que permiten cuantificar el coste de comprimir un modelo de este tipo sin reentrenamiento denso posterior.

El modelo no es un asistente conversacional afinado ni un modelo instruct: es un modelo base (base model) podado, pensado para investigacion en eficiencia de modelos. Su ventana de contexto, idiomas y licencia no estan declarados en la model card, por lo que deben tratarse como no disponibles a efectos practicos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | HGRN (Hierarchically Gated Recurrent Network), modelo base fla-hub/hgrn-1.3B-100B |
| Parametros totales | 1.364.396.032 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible en la model card (pesos en safetensors, entrenamiento en bf16) |
| Idiomas soportados | no disponibles |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Esparsidad medida | 29,98% (168 capas lineales podadas, mismo numero de no-ceros por fila) |
| Tamano del repo | 5,5 GB |
| Requisito de carga | paquete `flash-linear-attention` y `trust_remote_code=True` |

## Arquitectura y entrenamiento

El modelo parte de HGRN-1.3B-100B, un modelo de la familia HGRN (redes recurrentes con compuertas jerarquicas) entrenado sobre 100.000 millones de tokens. Sobre ese checkpoint se aplico el codigo oficial de ELSA con proyeccion row-wise (`--admm_comparison_group=row`), de modo que cada fila de cada capa lineal podada conserva el mismo numero de pesos (el top 70%). Los embeddings y `lm_head` no se podan y los ceros se almacenan fisicamente en los tensores, por lo que el checkpoint no reduce su huella en disco respecto al denso pese a la esparsidad.

El proceso de poda uso los hiperparametros de ELSA para HGRN-1.3B al 80%: learning rate 2e-4, lambda 1e-2, Adam con beta2 0.95, 4.096 pasos ADMM con actualizacion del paso z cada 32 pasos, batch efectivo de 8 (1 x 8 de acumulacion), bf16, 32.768 secuencias de C4 de 2.048 tokens y semilla 0. La ejecucion completa llevo 5,5 horas en una unica A100 de 40 GB. No se menciona RLHF, DPO ni ningun afinado posterior a la poda; el resultado es un modelo base podado sin recuperacion densa adicional.

## Capacidades

- Generacion de texto autoregresiva como modelo base de lenguaje; no se declara afinado para instrucciones ni para chat.
- Razonamiento y conocimiento general evaluados de forma zero-shot en siete tareas (arc_challenge, arc_easy, boolq, hellaswag, openbookqa, rte, winogrande).
- Modelado de lenguaje medido en perplejidad sobre WikiText-2 y C4.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no declaradas.
- Capacidades especiales (vision, audio, thinking mode): no disponibles; el modelo es exclusivamente de texto.
- Uso como baseline reproducible para investigacion en poda semi-estructurada de arquitecturas lineales recurrentes.

## Casos de uso

- Investigacion en compresion de modelos: sirve como punto de referencia (baseline) para comparar tecnicas de poda semi-estructurada sobre arquitecturas HGRN frente a metodos como EHWS o ELSA no estructurado, usando las mismas particiones de WikiText-2 y C4.
- Estudio del coste de la esparsidad row-wise: permite medir la degradacion de perplejidad (de 11,81 a 17,25 en WikiText-2) y de tareas zero-shot al forzar un patron de poda por fila, informacion util para decidir si merece la pena un formato compatible con kernels dispersos.
- Prototipado de inferencia eficiente en recurrencia lineal: al ser un HGRN, se puede usar para experimentar con decodificacion de coste constante por token en entornos de investigacion con `flash-linear-attention`.
- Validacion de pipelines de evaluacion: el propio autor lo re-evalua con `eval_external.py` del repositorio EHWS, por lo que es util como caso de prueba para verificar que un pipeline de evaluacion reproduce perplejidades y exactitudes publicadas.
- Docencia y divulgacion sobre poda: un checkpoint pequeno (1,3B) con resultados detallados y receta completa es adecuado para reproducir experimentos de poda en un solo acelerador.
- Analisis de robustez de tareas: comparar el rendimiento en boolq o hellaswag (donde el modelo podado mejora ligeramente) frente a arc_easy o winogrande (donde cae) para estudiar que tipos de tarea toleran mejor la compresion.

## Benchmarks y rendimiento

Perplejidad (codigo de evaluacion de ELSA, fp16, una ejecucion con semilla 0):

| Modelo | WikiText-2 | C4 |
|---|---|---|
| Denso (HGRN-1.3B-100B) | 11,81 | 16,09 |
| EHWS row-wise 30% | 15,35 | 15,67 |
| Este modelo (ELSA row-wise 30%) | 17,25 | 17,64 |
| ELSA unstructured 30% | 17,18 | 17,64 |

Re-evaluacion del autor con el pipeline de EHWS sobre estos mismos pesos: WikiText-2 17,26 y C4 17,67.

Exactitud zero-shot (lm-evaluation-harness, 0-shot):

| Tarea | Denso | Este modelo |
|---|---|---|
| arc_challenge | 0,2432 | 0,2295 |
| arc_easy | 0,5644 | 0,5206 |
| boolq | 0,5758 | 0,5936 |
| hellaswag | 0,3828 | 0,3857 |
| openbookqa | 0,2300 | 0,2320 |
| rte | 0,5379 | 0,5126 |
| winogrande | 0,5288 | 0,4980 |
| Media | 0,4376 | 0,4246 |

## Requisitos de hardware

- VRAM estimada para inferencia: al almacenar los ceros, el checkpoint ocupa aproximadamente el mismo espacio que el denso. En bf16/fp16 son unos 2,7 GB de pesos mas el overhead de activaciones y cache; en fp32, unos 5,5 GB.
- GPU recomendadas: el autor entreno la poda en una A100 de 40 GB, pero para inferencia basta con una GPU consumer con 8-16 GB de VRAM (RTX 3060 12 GB, RTX 4070, RTX 4090) en precision reducida.
- Cabe en GPU consumer: si, en tarjetas con al menos 8 GB de VRAM para bf16/fp16; con cuantizacion adicional (no documentada por el autor) el margen seria mayor.
- Opciones de despliegue: carga con `transformers` y `trust_remote_code=True` tras instalar `flash-linear-attention`. No se documenta soporte en vLLM, llama.cpp, Ollama ni TGI; la dependencia de kernels FLA hace poco probable un despliegue directo en llama.cpp sin conversion.
- Latencia y throughput: no disponibles. La arquitectura HGRN tiene coste de decodificacion constante por token, pero no se aportan medidas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | WikiText-2 (ppl) | Media zero-shot | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Este modelo (ELSA row-wise 30%) | 1,364B | no disponible | 17,25 | 0,4246 | no disponible | Hugging Face |
| EHWS row-wise 30% | ~1,3B (derivado del mismo base) | no disponible | 15,35 | no disponible | no disponible | Hugging Face |
| ELSA unstructured 30% | ~1,3B (derivado del mismo base) | no disponible | 17,18 | no disponible | no disponible | Hugging Face |
| HGRN-1.3B-100B denso | ~1,3B | no disponible | 11,81 | 0,4376 | no disponible | Hugging Face (fla-hub) |

La comparativa con modelos de otras familias (por ejemplo, transformers densos de tamano similar) no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- No es un modelo instruct ni afinado para dialogos: usarlo como asistente producira respuestas de continuacion de texto, no respuestas utiles a instrucciones.
- Degradacion notable de perplejidad respecto al denso: +5,44 puntos en WikiText-2 y +1,55 en C4.
- Caida media de 1,3 puntos en exactitud zero-shot, con perdidas concentradas en arc_easy (-4,4 puntos) y winogrande (-3,1 puntos).
- Los ceros de la poda se almacenan en los tensores: el checkpoint no ahorra memoria ni disco frente al denso, y solo se beneficiaria de aceleracion con kernels que exploten el patron row-wise.
- Licencia no declarada: no hay autorizacion explicita de uso comercial; debe contactarse con el autor o con el propietario del modelo base antes de cualquier despliegue productivo.
- Idiomas y contexto no documentados: no se puede garantizar comportamiento multilingue ni una ventana concreta.
- Riesgo de alucinacion propio de un modelo base de 1,3B sin alineamiento; no apto para producir informacion factua sin verificacion.
- Dependencia de `flash-linear-attention` y `trust_remote_code`: ejecutar codigo remoto implica riesgos de seguridad y de compatibilidad de versiones.
- Resultados de una sola ejecucion con semilla 0: no hay intervalos de confianza ni replicas que permitan valorar la varianza.
- Sesgos: no se documenta ninguna evaluacion de sesgo, toxicidad o seguridad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ikimyaii/HGRN-1.3B-semi-structured-ELSA-30pct
- Modelo base: https://huggingface.co/fla-hub/hgrn-1.3B-100B
- Baseline EHWS row-wise: https://huggingface.co/ikimyaii/HGRN-1.3B-semi-structured-EHWS-30pct
- Baseline ELSA unstructured: https://huggingface.co/ikimyaii/HGRN-1.3B-unstructured-ELSA-30pct
- Paper de ELSA: https://arxiv.org/abs/2510.01650
- Codigo de EHWS (rama semi-structured): https://github.com/KimiaGholami/EHWS/tree/main/semi-structured
- Repositorio flash-linear-attention: no disponible en la informacion proporcionada.
