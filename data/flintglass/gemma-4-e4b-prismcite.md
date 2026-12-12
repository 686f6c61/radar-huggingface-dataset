# flintglass/Gemma-4-E4B-PrismCite

## Resumen

Gemma-4-E4B-PrismCite es un ajuste fino del modelo google/gemma-4-e4b-it desarrollado por Flintglass Labs, orientado especificamente a tareas de generacion aumentada por recuperacion (RAG) multi-documento con atribucion de citas, deteccion de conflictos entre fuentes y abtencion controlada (es decir, declinar responder cuando la evidencia no lo permite). El modelo parte de la familia Gemma 4 en su variante E4B, con aproximadamente 7.940 millones de parametros, y se ha entrenado exclusivamente sobre el corpus sintetico propio flintglass/PrismCite-Hard-Corpus.

La propuesta del modelo es resolver un problema recurrente en sistemas RAG en produccion: no solo generar respuestas correctas, sino citar la fuente exacta, detectar cuando dos documentos se contradicen y abstenerse de responder cuando la informacion recuperada no es suficiente. Segun la model card, el ajuste produce mejoras sustanciales frente al modelo base en esas dimensiones, con un incremento de 30,14 puntos en la metrica compuesta sobre un conjunto de evaluacion de 600 escenarios.

El modelo se distribuye bajo licencia Apache-2.0, con pesos en safetensors (BF16) y cuantizaciones GGUF disponibles en un repositorio separado, lo que lo hace desplegable en entornos de borde y en hardware de consumo. Esta etiquetado como especialista en edge-AI y su tamano lo situa en la franja de modelos que caben en GPU de consumo con cuantizacion agresiva.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Gemma 4, variante E4B); detalles internos no disponibles |
| Parametros totales | 7.941.100.832 (~7,94 mil millones) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 (pesos originales); GGUF Q4_K_M, Q5_K_M, Q8_0 en repositorio separado |
| Idiomas soportados | ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors; GGUF (repo flintglass/Gemma-4-E4B-PrismCite-GGUF) |

## Arquitectura y entrenamiento

El modelo es un ajuste fino del checkpoint google/gemma-4-e4b-it mediante LoRA con rango r=32 aplicado al modelo de lenguaje, cuyos pesos se han fusionado (merged) en un checkpoint limpio en BF16. No se documentan cambios en la arquitectura base: se trata de un transformer de la familia Gemma 4 en su variante E4B, sin modificaciones estructurales indicadas en la model card.

El entrenamiento se realizo exclusivamente sobre el split de entrenamiento de flintglass/PrismCite-Hard-Corpus, compuesto por 3.600 escenarios distribuidos en 13 dominios. Segun la model card, el corpus es 100% sintetico, con licencia Apache-2.0 y sin datos de terceros, generado y verificado a ciegas por modelos abiertos (google/gemma-4-31b-it y openai/gpt-oss-120b). El conjunto de evaluacion hard_test (n=600) cubre 5 dominios no vistos y sin solapamiento con el entrenamiento, aunque comparte el mismo pipeline de generacion sintetica. No se especifica el numero de tokens de entrenamiento, la composicion detallada del dataset ni si se aplicaron tecnicas de RLHF o DPO.

## Capacidades

- Generacion de texto conversacional y de respuesta a preguntas con base documental.
- Atribucion de citas: el modelo asocia afirmaciones a fragmentos de los documentos recuperados, con una metrica Citation F1 reportada del 98,68% en el conjunto de evaluacion.
- Deteccion de conflictos entre fuentes: identifica contradicciones entre documentos recuperados (Conflict F1 del 89,13%).
- Abtencion controlada: declina responder cuando la evidencia es insuficiente (Abstain Acc del 100% en la evaluacion reportada).
- Reduccion de citas fantasma (phantom citations): 3,33% frente al 16,00% del modelo base.
- Salida estructurada en JSON valido: 100% de salidas validas en el conjunto evaluado.
- Capacidad multilingue limitada al ingles segun la model card.
- No se documentan capacidades de tool calling, function calling, agentes multi-paso, vision ni audio.

## Casos de uso

- Asistencia legal o normativa con trazabilidad: el modelo puede responder consultas sobre un conjunto de documentos (contratos, normativa, jurisprudencia) citando el fragmento exacto que respalda cada afirmacion, lo que facilita la revision humana y la auditoria de la respuesta.
- Verificacion de hechos en bases documentales: dado un conjunto de articulos o informes, el modelo detecta cuando dos fuentes se contradicen (Conflict F1 del 89,13%) y senala la discrepancia, util en redacciones, departamentos de compliance o equipos de investigacion.
- Atencion al cliente con base de conocimiento: integrado en un pipeline RAG, responde solo cuando la documentacion recuperada contiene la respuesta y se abstiene en caso contrario (Abstain Acc del 100%), reduciendo respuestas inventadas en produccion.
- Generacion de informes con referencias: en tareas de sintesis documental, produce texto con citas verificables y en formato JSON valido, lo que simplifica el post-procesado y la integracion en sistemas downstream.
- Despliegue en borde o en hardware de consumo: con cuantizacion GGUF Q4_K_M o Q5_K_M, el modelo cabe en GPU de consumo y puede ejecutarse en local mediante llama.cpp u Ollama, adecuado para asistentes documentales en portatiles o entornos con requisitos de privacidad.
- Auditoria de calidad de sistemas RAG: el modelo puede usarse como evaluador o generador de referencia en pipelines que miden atribucion, conflicto y abtencion, dado que su entrenamiento esta orientado especificamente a esas dimensiones.
- Extraccion estructurada de evidencia: gracias a la tasa de JSON valido del 100%, puede emplearse para producir registros estructurados con afirmacion, cita y nivel de conflicto, integrables en bases de datos o sistemas de gestion documental.

## Benchmarks y rendimiento

Resultados reportados en la model card sobre flintglass/PrismCite-Hard-Corpus/hard_test (n=600, 5 dominios sinteticos disjuntos), con decodificacion greedy identica (do_sample=False, max_new_tokens=768):

| Modelo | Modo de evaluacion | Compuesta ↑ | Citation F1 ↑ | Abstain Acc ↑ | Conflict F1 ↑ | Phantom Cite ↓ | Answerable Acc ↑ | JSON valido ↑ | Tokens medios |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|
| google/gemma-4-e4b-it (base) | Greedy identico (max=768) | 65,98% | 82,93% | 90,52% | 6,45% | 16,00% | 88,00% | 90,33% | 180,2 |
| flintglass/Gemma-4-E4B-PrismCite | Greedy identico (max=768) | 96,12% | 98,68% | 100,00% | 89,13% | 3,33% | 99,83% | 100,00% | 132,6 |
| Delta frente al base | — | +30,14 pts | +15,75 pts | +9,48 pts | +82,68 pts | -12,67 pts | +11,83 pts | +9,67 pts | -47,6 (-26,4%) |

No se han publicado resultados en benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: en BF16, los ~7,94 mil millones de parametros requieren aproximadamente 16 GB solo para pesos, mas memoria para KV cache y overhead; en la practica, se recomienda al menos 20-24 GB en BF16.
- Cuantizacion GGUF: Q8_0 ronda los 8-9 GB, Q5_K_M alrededor de 5,5-6 GB y Q4_K_M en torno a 4,5-5 GB de pesos, con overhead adicional para contexto.
- GPU recomendadas: A100, H100 o L40S para BF16 en produccion; RTX 4090 (24 GB) para BF16 o Q8_0; RTX 3090, RTX 4080 y GPUs con 8-12 GB para cuantizaciones Q4_K_M o Q5_K_M.
- Cabe en GPU de consumo: si, con cuantizacion GGUF en GPUs de 8 GB o superiores; en BF16 requiere una GPU de 24 GB o mas.
- Opciones de despliegue: llama.cpp y Ollama para GGUF; vLLM o TGI para safetensors en BF16; transformers para integracion directa.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| flintglass/Gemma-4-E4B-PrismCite | ~7,94 mil millones | no disponible | RAG con citas, conflicto y abtencion | Apache-2.0 | Hugging Face (safetensors y GGUF) |
| google/gemma-4-e4b-it (base) | ~7,94 mil millones | no disponible | Modelo generalista de instrucciones | Apache-2.0 (segun model card) | Hugging Face |
| Alternativas especializadas en RAG con citas de tamano similar | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa directa con el modelo base es la unica documentada: el ajuste mejora la metrica compuesta de 65,98% a 96,12% y reduce las citas fantasma del 16,00% al 3,33%. No se dispone de datos de otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Entrenamiento exclusivamente sintetico: el corpus es 100% generado por modelos abiertos, lo que puede introducir sesgos o artefactos propios de esos generadores y no reflejar la distribucion real de documentos en produccion.
- Evaluacion limitada al dominio sintetico: los resultados de hard_test (n=600) provienen de dominios sinteticos disjuntos pero generados con el mismo pipeline; el rendimiento en documentos reales, ruidosos o de dominios muy distintos no esta verificado.
- Solo ingles: la model card declara unicamente el idioma ingles, por lo que el uso en castellano u otros idiomas no esta soportado ni evaluado.
- Riesgo de alucinacion: aunque el modelo reduce las citas fantasma al 3,33%, no las elimina; en produccion sigue siendo necesario validar las citas contra los documentos fuente.
- Contexto no documentado: no se especifica la longitud maxima de contexto, lo que impide planificar con precision el tamano de los documentos recuperados y el coste de KV cache.
- Sin datos de benchmarks estandar: no hay resultados en MMLU, HumanEval, GSM8K u otros, por lo que no se puede comparar con la literatura general.
- Capacidades limitadas al ambito RAG: no se documentan tool calling, agentes, vision ni audio; no debe asumirse que el modelo conserva todas las capacidades del base sin verificar.
- Licencia Apache-2.0: permite uso comercial, pero conviene revisar los terminos del modelo base google/gemma-4-e4b-it, ya que la model card del ajuste no detalla posibles restricciones heredadas.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay evidencia de uso comunitario ni validacion independiente de los resultados reportados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/flintglass/Gemma-4-E4B-PrismCite
- Cuantizaciones GGUF: https://huggingface.co/flintglass/Gemma-4-E4B-PrismCite-GGUF
- Dataset de entrenamiento y evaluacion: https://huggingface.co/datasets/flintglass/PrismCite-Hard-Corpus
- Modelo base: https://huggingface.co/google/gemma-4-e4b-it
