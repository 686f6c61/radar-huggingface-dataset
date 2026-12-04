# EPFLiGHT/Qwen3-Reranker-0.6B-IHL

## Resumen
Qwen3-Reranker-0.6B-IHL es un modelo de reranking especializado en derecho internacional humanitario (DIH), desarrollado por el laboratorio LiGHT de la EPFL. Parte de Qwen3-Reranker-0.6B y se ha ajustado finamente sobre pares pregunta-pasaje extraidos de tratados, comentarios del CICR, reglas consuetudinarias, posiciones del CICR y trabajos preparatorios. Su funcion es reordenar los candidatos devueltos por un recuperador de primera etapa en pipelines de generacion aumentada por recuperacion (RAG) sobre corpus juridicos.

El modelo resuelve el problema de la baja precision en la recuperacion sobre vocabulario juridico muy especifico, donde los embeddings genericos no discriminan bien entre pasajes formalmente similares. Con 751 millones de parametros, ofrece una mejora sustancial sobre su modelo base (Hit@5 de 0,360 frente a 0,227 en un benchmark de 11.059 preguntas) y se aproxima al rendimiento del Qwen3-Reranker-4B sin ajustar (0,337), con un coste de inferencia mucho menor.

Es relevante ahora porque demuestra que el ajuste fino de dominio sobre modelos pequenos puede igualar a modelos cuatro veces mayores en tareas especializadas, abaratando el despliegue en produccion. Esta pensado como sustituto directo (drop-in) de Qwen3-Reranker, manteniendo el mismo formato de entrada y la misma instruccion de entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3) para ranking |
| Parametros totales | 751.085.568 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (max_length de inferencia recomendado: 1024) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento
El modelo es un ajuste fino de Qwen3-Reranker-0.6B, un transformer decoder-only que puntua pares (pregunta, pasaje) calculando la probabilidad del token "yes" tras un prompt de sistema que pide juzgar si el documento satisface la consulta. La inferencia se realiza con `AutoModelForCausalLM` en bfloat16 y emplea una plantilla con etiquetas think vacias antes de la respuesta, siguiendo el formato nativo de Qwen3.

El entrenamiento utilizo 116.240 pares pregunta-pasaje construidos a partir de siete colecciones de DIH. Los datos de evaluacion se separaron por documento, de modo que el conjunto de test (1.601 preguntas) contiene respuestas que solo aparecen en documentos excluidos del ajuste fino. No se detalla en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se aplico RLHF o DPO.

## Capacidades
- Reranking de pasajes para recuperacion de informacion juridica sobre DIH.
- Puntuacion de relevancia pregunta-pasaje mediante probabilidad del token "yes".
- Integracion en pipelines RAG de dos etapas (recuperador + reranker).
- Compatibilidad con el formato de entrada y la instruccion de Qwen3-Reranker.
- Soporte en la libreria mmore con configuracion YAML especifica.
- Uso con transformers mediante `AutoModelForCausalLM` y tokenizer con `padding_side="left"`.
- Capacidad de reordenar 50 candidatos por pregunta en aproximadamente 0,35 s en una H100.
- No soporta tool calling, agentes, vision ni audio: es un modelo especializado en ranking.
- Capacidades multilingues limitadas al ingles segun la model card.

## Casos de uso
- Asistencia juridica en DIH: reordenar pasajes recuperados de tratados y comentarios del CICR para que un LLM genere respuestas fundamentadas en fuentes correctas, mejorando la precision del contexto inyectado.
- Sistemas RAG para organizaciones humanitarias: integrar el reranker tras un recuperador denso (por ejemplo Qwen3-Embedding-4B) y SPLADE para elevar el Hit@5 de 0,227 a 0,360 en consultas sobre derecho de los conflictos armados.
- Busqueda documental interna en ONG y organismos internacionales: indexar corpus de DIH y usar el modelo para priorizar los pasajes mas relevantes en la interfaz de busqueda.
- Formacion y divulgacion juridica: construir asistentes que respondan preguntas de estudiantes de derecho internacional citando reglas consuetudinarias y trabajos preparatorios con pasajes verificables.
- Analisis de casos y jurisprudencia: dado un supuesto de hecho, recuperar y ordenar las normas y comentarios aplicables para apoyar el trabajo de analistas legales.
- Despliegue de bajo coste en produccion: sustituir un reranker de 4B por este modelo de 0,6B cuando la latencia o el presupuesto de GPU son restrictivos, manteniendo una calidad cercana (nDCG@5 de 0,729 frente a 0,743 en preguntas reales del CICR).
- Evaluacion comparativa de recuperadores: usar el modelo como componente fijo de reranking para medir el impacto de cambios en la primera etapa de recuperacion sobre un benchmark juridico controlado.

## Benchmarks y rendimiento

| Evaluacion | Qwen3-Reranker-0.6B | Qwen3-Reranker-0.6B-IHL | Delta | Qwen3-Reranker-4B |
|---|---:|---:|---:|---:|
| Benchmark, all, top 50 (Hit@5) | 0,227 | 0,360 | +0,133 | 0,337 |
| Benchmark, test, top 50 (Hit@5) | 0,271 | 0,413 | +0,142 | 0,400 |
| Benchmark, all, union (Hit@5) | 0,226 | 0,375 | +0,149 | 0,360 |
| Benchmark, test, union (Hit@5) | 0,253 | 0,433 | +0,180 | 0,416 |
| Preguntas reales (nDCG@5) | 0,654 | 0,729 | +0,075 | 0,743 |

El benchmark consta de 11.059 preguntas generadas por un LLM a partir de pasajes de siete colecciones de DIH, con recuperacion sobre 250.731 pasajes. El conjunto de test son 1.601 preguntas cuyas respuestas solo aparecen en documentos excluidos del ajuste fino. Las preguntas reales son 64 consultas redactadas por personal juridico del CICR, evaluadas con nDCG@5 y juicio de un LLM. En mmore, con Qwen3-Embedding-4B + SPLADE y fusion de rangos, el nDCG@5 en preguntas reales es 0,733 frente a 0,744 del 4B sin ajustar.

## Requisitos de hardware
- VRAM estimada para inferencia en bfloat16: aproximadamente 1,5 GB de pesos, mas overhead de activaciones y cache; en la practica cabe en GPUs con 4-8 GB.
- GPU recomendadas: H100 para maxima velocidad (0,35 s para 50 pasajes por pregunta); tambien viable en A100, L40S y RTX 4090.
- Cabe en GPU de consumo: si, en RTX 3090, RTX 4090, RTX 4070 Ti y superiores; incluso en GPUs con 8 GB usando cuantizacion (no se documentan formatos GGUF oficiales).
- Opciones de despliegue: transformers (referencia), mmore (soporte nativo de Qwen3-Reranker), vLLM y TGI para servir el modelo como causal LM; llama.cpp/Ollama requeririan conversion a GGUF no publicada.
- Latencia: 0,35 s para puntuar 50 pasajes por pregunta en una H100, frente a 0,86 s del Qwen3-Reranker-4B.
- Throughput: no disponible de forma explicita; se puede estimar a partir de la latencia por lote de 50 candidatos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Hit@5 (test, top 50) | Licencia | Disponibilidad |
|---|---|---:|---:|---|---|
| Qwen3-Reranker-0.6B-IHL | 751 M | no disponible | 0,413 | Apache 2.0 | Hugging Face (EPFLiGHT) |
| Qwen3-Reranker-0.6B | 751 M (aprox.) | no disponible | 0,271 | Apache 2.0 | Hugging Face (Qwen) |
| Qwen3-Reranker-4B | ~4 B | no disponible | 0,400 | Apache 2.0 | Hugging Face (Qwen) |
| Qwen3-Reranker-4B-IHL | ~4 B | no disponible | no disponible en la informacion | Apache 2.0 | Hugging Face (EPFLiGHT) |

El modelo ajustado de 0,6B supera al 4B sin ajustar en el conjunto de test (0,413 frente a 0,400) y se queda cerca en el conjunto completo (0,360 frente a 0,337), con un coste de inferencia 2,5 veces menor. La version 4B-IHL del mismo autor obtiene los mejores resultados segun la model card, aunque no se proporcionan cifras concretas en la informacion disponible.

## Limitaciones y advertencias
- Especializado exclusivamente en DIH: su rendimiento fuera de ese dominio no esta caracterizado y probablemente sea inferior al de un reranker generico.
- Solo soporta ingles segun la model card; las consultas en otros idiomas no estan cubiertas.
- Riesgo de sesgo derivado de las fuentes: el corpus se compone de documentos del CICR y tratados, lo que puede favorecer ciertas interpretaciones juridicas.
- El benchmark principal usa preguntas generadas por un LLM, no consultas humanas reales; el conjunto de preguntas reales es pequeno (64) con intervalos de confianza de aproximadamente +-0,07 y juicio automatico por LLM.
- Requiere usar la instruccion exacta de entrenamiento (`Given a question on international humanitarian law, judge whether the passage helps answer it`); otras instrucciones pueden degradar el rendimiento.
- La longitud maxima de entrada practica es 1024 tokens; pasajes mas largos se truncan.
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias sobre exactitud juridica; no debe usarse como sustituto del asesoramiento legal profesional.
- No es un modelo generativo: no produce respuestas, solo puntuaciones de relevancia.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/EPFLiGHT/Qwen3-Reranker-0.6B-IHL
- Version 4B: https://huggingface.co/EPFLiGHT/Qwen3-Reranker-4B-IHL
- Modelo base: https://huggingface.co/Qwen/Qwen3-Reranker-0.6B
- Repositorio mmore: https://github.com/EPFLiGHT/mmore
- Laboratorio LiGHT: https://www.light-laboratory.org/
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0.txt
