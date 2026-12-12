# flintglass/Gemma-4-26B-A4B-PrismCite

## Resumen

Flintglass Gemma-4-26B-A4B-PrismCite es un ajuste fino del modelo base `google/gemma-4-26b-a4b-it` desarrollado por Flintglass Labs. Se trata de un modelo de arquitectura MoE (Mixture of Experts) con 25.805.933.872 parametros totales y aproximadamente 4.000 millones de parametros activos por token (de ahi la denominacion A4B). El modelo esta especializado en generacion aumentada por recuperacion (RAG) con citacion verificable, deteccion de conflictos entre documentos y abtencion controlada cuando la evidencia disponible no permite responder.

El problema que aborda es concreto: los modelos de proposito general tienden a generar citas fantasma (referencias a fragmentos que no existen o no respaldan la afirmacion), a ignorar contradicciones entre fuentes y a responder cuando deberian abstenerse. PrismCite se entrena exclusivamente sobre un corpus sintetico propio (`flintglass/PrismCite-Hard-Corpus`) para corregir estos comportamientos, manteniendo la licencia Apache-2.0 en todo el pipeline, incluidos los datos de entrenamiento.

La relevancia actual radica en que ofrece una mejora medida y documentada frente al modelo base en tareas de RAG empresarial, con incrementos de mas de 40 puntos en la metrica compuesta y reduccion del 51,4% en tokens generados, lo que abarata la inferencia en produccion. El ajuste se realizo mediante LoRA con rango 32 sobre el modelo de lenguaje, fusionado posteriormente a BF16 limpio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (Mixture of Experts), base Gemma 4 |
| Parametros totales | 25.805.933.872 |
| Parametros activos | ~4B (denominacion A4B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 (pesos fusionados); GGUF Q4_K_M y Q5_K_M en repo separado |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (BF16); GGUF disponible en repo aparte |
| Modelo base | google/gemma-4-26b-a4b-it |
| Metodo de ajuste | LoRA r=32 fusionado a BF16 |
| Dataset de entrenamiento | flintglass/PrismCite-Hard-Corpus (3.600 escenarios, 12 dominios) |
| Tamano del repo | 51,6 GB |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura MoE del Gemma 4 26B-A4B, con aproximadamente 26.000 millones de parametros totales y unos 4.000 millones activos por token, lo que reduce el coste computacional de inferencia frente a un modelo denso del mismo tamano. Sobre esta base se aplico un ajuste fino supervisado mediante LoRA de rango 32 restringido al modelo de lenguaje, que posteriormente se fusiono a pesos BF16 limpios, sin adaptadores separados.

El entrenamiento utilizo exclusivamente el corpus sintetico `flintglass/PrismCite-Hard-Corpus`, compuesto por 3.600 escenarios RAG multi-documento distribuidos en 12 dominios empresariales. Todo el material es de origen sintetico y licencia Apache-2.0, sin datos de terceros restringidos. La evaluacion se realizo sobre 600 escenarios held-out (`hard_test`) de 5 dominios no vistos durante el entrenamiento, con decodificacion greedy identica (`temperature=0.0`, `enable_thinking=False`) tanto para el modelo base como para el ajustado. El autor advierte que, aunque los dominios de test son disjuntos, comparten la misma pipeline de generacion sintetica, lo que constituye una limitacion de distribucion a tener en cuenta.

## Capacidades

- Generacion de respuestas RAG con citacion explicita y verificable de los fragmentos fuente.
- Deteccion de conflictos entre documentos recuperados, senalando contradicciones en lugar de promediarlas.
- Abtencion controlada: el modelo declina responder cuando la evidencia no respalda una afirmacion.
- Salida estructurada en JSON valido (100% de validez en la evaluacion reportada).
- Reduccion de citas fantasma (phantom citations) a un 1,67% en el conjunto de test.
- Generacion de texto conversacional y multi-turno en ingles.
- Soporte de etiquetas think (modo de razonamiento) heredado del modelo base, desactivado por defecto en la evaluacion.
- Capacidad multilingue limitada al ingles segun la model card.

## Casos de uso

- Asistentes de documentacion empresarial con trazabilidad: el modelo cita el fragmento exacto que respalda cada afirmacion, lo que permite auditar respuestas en entornos legales, financieros o de cumplimiento normativo.
- Sistemas de preguntas y respuestas sobre bases documentales contradictorias: detecta y senala discrepancias entre versiones de politicas, contratos o manuales en lugar de fusionar informacion incompatible.
- Atencion al cliente automatizada con abtencion segura: cuando la base de conocimiento no cubre la consulta, el modelo se abstiene en lugar de inventar, reduciendo el riesgo reputacional.
- Pipelines de verificacion de hechos internos: la salida JSON estructurada con citas permite integrar el modelo en flujos automaticos de validacion documental.
- Generacion de informes con fuentes: util para resumenes ejecutivos donde cada dato debe ir acompanado de su referencia documental.
- Moderacion de contenido basada en evidencia: el modelo puede determinar si una afirmacion esta respaldada por las fuentes proporcionadas y senalar lo contrario.
- Integracion en arquitecturas RAG existentes: al ser un ajuste del Gemma 4 26B-A4B, puede sustituir al modelo base en pipelines ya desplegados sin cambios de infraestructura, con menor consumo de tokens de salida (131,8 frente a 271,4 de media).

## Benchmarks y rendimiento

Resultados sobre 600 escenarios held-out `PrismCite-Hard` (5 dominios no vistos), decodificacion greedy identica (`temperature=0.0`, `enable_thinking=False`):

| Metrica | Base (gemma-4-26b-a4b-it) | PrismCite | Delta |
|---|---:|---:|---:|
| Composite | 54,75% | 98,32% | +43,57 pts |
| Citation F1 | 62,11% | 99,37% | +37,26 pts |
| Abstain Accuracy | 95,24% | 100,00% | +4,76 pts |
| Conflict F1 | 0,00% | 95,56% | +95,56 pts |
| Phantom Cite | 38,33% | 1,67% | -36,66 pts |
| Answerable Accuracy | 63,50% | 100,00% | +36,50 pts |
| Valid JSON | 65,00% | 100,00% | +35,00 pts |
| Avg Tokens | 271,4 | 131,8 | -139,6 (-51,4%) |

No se han publicado resultados en benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada en BF16: aproximadamente 52 GB de pesos, por lo que requiere al menos 64 GB de VRAM para inferencia comoda (A100 80GB, H100 80GB, 2x RTX 4090 en paralelo).
- Cuantizacion Q4_K_M (GGUF): reduce el peso a aproximadamente 15-16 GB, cabe en una RTX 4090 (24 GB) o RTX 3090 con margen para contexto.
- Cuantizacion Q5_K_M (GGUF): aproximadamente 18-19 GB, tambien viable en GPU consumer de 24 GB.
- Despliegue recomendado: vLLM o TGI para BF16 en hardware de datacenter; llama.cpp u Ollama para las versiones GGUF en consumer.
- Al ser MoE con ~4B activos, el throughput por token es notablemente superior al de un denso de 26B, aunque el autor no publica cifras de latencia o tokens por segundo.
- No se dispone de datos de latencia medidos en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Especialidad | Licencia |
|---|---|---:|---|---|---|
| Gemma-4-26B-A4B-PrismCite | 25,8B | ~4B | no disponible | RAG con citacion y abtencion | Apache-2.0 |
| google/gemma-4-26b-a4b-it (base) | 25,8B | ~4B | no disponible | Proposito general | Apache-2.0 |
| Modelos densos de ~27B para RAG | ~27B | 27B | no disponible | RAG generico | variable |

La comparativa directa mas relevante es con el modelo base, del que se diferencia exclusivamente por el ajuste fino: misma arquitectura, mismos parametros y misma licencia, pero con +43,57 puntos en la metrica compuesta y una reduccion del 51,4% en tokens de salida. Frente a alternativas densas de tamano similar, la ventaja del MoE es el menor coste de inferencia (solo ~4B activos), aunque no se dispone de comparaciones publicadas con otros modelos especializados en citacion RAG.

## Limitaciones y advertencias

- Entrenado y evaluado exclusivamente en ingles; el rendimiento en castellano u otros idiomas no esta caracterizado.
- El conjunto de evaluacion, aunque usa dominios disjuntos, comparte la pipeline de generacion sintetica con el entrenamiento, lo que puede sobreestimar el rendimiento en dominios reales.
- El ajuste se limita al modelo de lenguaje; las capacidades multimodales del Gemma 4 base no se mencionan como preservadas ni evaluadas.
- Riesgo de sobreajuste al formato de salida JSON y al estilo de citacion del corpus sintetico; puede degradarse con esquemas de citacion distintos.
- No se han publicado evaluaciones en benchmarks estandar de razonamiento, codigo o matematicas.
- La licencia Apache-2.0 permite uso comercial, pero el autor no ofrece garantias sobre el comportamiento en produccion ni sobre la exactitud de las citas en dominios fuera de los 12 entrenados.
- El modelo tiene 0 descargas y 0 likes en el momento de la ficha, por lo que no existe validacion independiente de terceros.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/flintglass/Gemma-4-26B-A4B-PrismCite
- Cuantizaciones GGUF: https://huggingface.co/flintglass/Gemma-4-26B-A4B-PrismCite-GGUF
- Modelo base: https://huggingface.co/google/gemma-4-26b-a4b-it
- Dataset de entrenamiento: https://huggingface.co/datasets/flintglass/PrismCite-Hard-Corpus
