# Mech450/tp-rag-qasper-equipe13

## Resumen

`Mech450/tp-rag-qasper-equipe13` es un repositorio de adaptadores LoRA y un reranker afinado, publicados por el equipo 13 (DOUZI, MECHICHI, SY, BENDJABER) del máster M2 NLP & Gen-AI de ESIEA para la competición de Kaggle `tp-rag-m-2-esiea`. No es un modelo base, sino un conjunto de artefactos de ajuste fino sobre generadores Qwen y Phi-4-mini, más un reranker BGE afinado, orientados a respuesta a preguntas sobre artículos científicos del corpus QASPER en inglés.

El artefacto principal es `qwen3_4b_k8_lora/`, un adaptador LoRA sobre `Qwen/Qwen3-4B-Instruct-2507` entrenado con QLoRA (base en 4 bits NF4, r=16, alpha=32) que actúa como generador del voto final de la variante v11 del sistema RAG del equipo. Se complementa con `qwen25_3b_k8_lora/`, `llm_lora/` y `llm_lora_phi/` sobre Qwen2.5-3B-Instruct y Phi-4-mini-instruct, y con `reranker_ft_ep1/`, un afinado completo de `BAAI/bge-reranker-v2-m3` durante una época con pérdida listwise.

Su relevancia es acotada pero útil: documenta una receta reproducible de ajuste de generadores para RAG con presupuesto de una sola GPU de 16 GB (T4), sin contaminación del conjunto de test, e incluye el notebook de entrenamiento ejecutado con todas sus salidas. El repositorio ocupa 2,8 GB y se distribuye bajo licencia Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (modelos base Qwen3-4B-Instruct-2507, Qwen2.5-3B-Instruct y Phi-4-mini-instruct) con adaptadores LoRA; reranker basado en encoder BGE |
| Parametros totales | 4 022 468 096 en Qwen3-4B-Instruct-2507 segun los logs de entrenamiento (la ficha oficial declara 4,0 mil millones, 3,6 mil millones sin embeddings); no disponible para el resto de adaptadores |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible explicitamente; los prompts de entrenamiento usan titulo del articulo mas 8 parrafos mas la pregunta |
| Tipos de cuantizacion | QLoRA con base en 4 bits NF4 durante entrenamiento; inferencia con base en fp16 y adaptador fusionado; no se publican pesos GGUF ni cuantizaciones listas para usar |
| Idiomas soportados | ingles (etiqueta `language: en`) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (adaptadores PEFT/LoRA y pesos del reranker afinado) |

## Arquitectura y entrenamiento

Cada subcarpeta contiene un adaptador LoRA independiente sobre un modelo base distinto. El adaptador `qwen3_4b_k8_lora` se entrena con QLoRA (base cuantizada en 4 bits NF4) con r=16, alpha=32, dropout 0,05, aplicado a todas las proyecciones lineales (q, k, v, o, gate, up, down), durante 2 épocas, con tasa de aprendizaje 2e-4, warm-up lineal del 5 %, lote de 1 con acumulación de 16 y semilla 0. El entrenamiento de Qwen3-4B requirió 7 horas y 33 minutos en una T4, con pérdida media de 0,86 en la primera época y 0,53 en la segunda.

La entrada de entrenamiento es el título del artículo más 8 párrafos (las evidencias de referencia de `train.csv` completadas con los mejores párrafos BM25 del artículo, en orden mezclado) seguidos de la pregunta. La salida objetivo es la respuesta de referencia: "Yes"/"No" para preguntas cerradas, "Unanswerable" cuando no hay respuesta, y como máximo 60 palabras. La pérdida se calcula únicamente sobre la respuesta. El ajuste se realiza solo con `train.csv` (2 370 preguntas, 2 323 ejemplos tras el límite de longitud); `dev.csv` se emplea para medir y elegir hiperparámetros y `test.csv` nunca se usa en entrenamiento.

El reranker `reranker_ft_ep1` es un afinado completo de `BAAI/bge-reranker-v2-m3` durante 1 época con pérdida listwise, 1 positivo frente a 7 negativos recuperados por BM25 y tasa de aprendizaje 1e-5. No se documentan innovaciones como decodificación especulativa ni atención lineal.

## Capacidades

- Generación de respuestas extractivas y de sí/no sobre artículos científicos en inglés (tarea QASPER).
- Manejo explícito de preguntas sin respuesta mediante la etiqueta "Unanswerable".
- Respuestas acotadas a 60 palabras, adecuadas para evaluación automática tipo F1/EM.
- Integración en pipelines RAG: recuperación BM25 más reranking con BGE afinado y generación con LoRA sobre Qwen o Phi-4-mini.
- Fusión de adaptadores con `merge_and_unload()` para inferencia en fp16 sin sobrecoste de LoRA.
- No se documenta soporte de tool calling, function calling, agentes, razonamiento multi-paso, visión, audio ni modo de pensamiento.
- Capacidad multilingüe limitada al inglés según la etiqueta del repositorio.

## Casos de uso

- Respuesta a preguntas sobre literatura científica: dado un artículo y una pregunta, el adaptador `qwen3_4b_k8_lora` genera una respuesta corta (hasta 60 palabras) a partir de 8 párrafos de contexto; es adecuado porque se entrenó exactamente con ese formato de entrada y con la pérdida restringida a la respuesta.
- Evaluación de sistemas RAG en competiciones o benchmarks: el repositorio documenta la receta completa (LoRA r=16, alpha=32, 2 épocas, lr 2e-4) y el notebook ejecutado, lo que permite reproducir el pipeline y comparar variantes de generador.
- Reranking de pasajes recuperados por BM25: `reranker_ft_ep1` se puede usar para reordenar los 8 mejores párrafos antes de pasarlos al generador, con una configuración listwise de 1 positivo y 7 negativos.
- Clasificación de preguntas sin respuesta: el modelo emite "Unanswerable" cuando el contexto no contiene la evidencia, lo que sirve para filtrar consultas antes de escalar a un humano.
- Preguntas cerradas de tipo sí/no sobre documentos: la salida "Yes"/"No" permite construir un clasificador binario sin post-procesado complejo.
- Despliegue en entornos con una sola GPU de 16 GB: con la base en fp16 y el adaptador fusionado (unos 8 GB para Qwen3-4B) y lotes de 2 a 4 preguntas, cabe en una T4 para prototipado o evaluación por lotes.
- Experimentación académica con PEFT: el repositorio sirve como plantilla para ajustar Qwen2.5-3B, Qwen3-4B o Phi-4-mini con LoRA sobre datasets de QA científico.

## Benchmarks y rendimiento

El único dato numérico publicado en la model card es que `qwen25_3b_k8_lora` obtiene 0,493 sobre todo el conjunto de desarrollo cuando se evalúa solo. No se publican resultados de MMLU, HumanEval, GSM8K ni de la métrica oficial de QASPER para el resto de adaptadores.

| Modelo / adaptador | Metrica | Valor |
|---|---|---|
| qwen25_3b_k8_lora (Qwen2.5-3B-Instruct + LoRA) | Puntuacion en dev completo | 0,493 |
| qwen3_4b_k8_lora | no disponible | no disponible |
| llm_lora | no disponible | no disponible |
| llm_lora_phi | no disponible | no disponible |
| reranker_ft_ep1 | no disponible | no disponible |

## Requisitos de hardware

- Entrenamiento de Qwen3-4B con QLoRA: cabe en una T4 de 16 GB con la base en 4 bits NF4; 7 h 33 min para 2 épocas.
- Inferencia de Qwen3-4B con base en fp16 y adaptador fusionado: aproximadamente 8 GB de VRAM.
- Tamaño de lote recomendado en generación: 2 a 4 preguntas; con lotes de 8 y contextos de 8 párrafos se superan los 16 GB.
- GPU recomendadas: T4 (16 GB) como mínimo documentado; no se especifican A100, H100 ni RTX 4090, aunque por tamaño cabría en consumer GPU de 12-16 GB en fp16.
- Opciones de despliegue: `transformers` + `peft` con `merge_and_unload()`; no se documentan vLLM, llama.cpp, Ollama ni TGI, ni pesos GGUF.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Mech450/tp-rag-qasper-equipe13 (qwen3_4b_k8_lora) | 4,02 mil millones (base) | no disponible | no disponible | Apache-2.0 | Hugging Face, 2,8 GB |
| Qwen/Qwen3-4B-Instruct-2507 (base) | 4,0 mil millones (3,6 mil millones sin embeddings) | no disponible en esta ficha | no disponible | Apache-2.0 | Hugging Face |
| Qwen/Qwen2.5-3B-Instruct (base de otros adaptadores) | 3 mil millones | no disponible en esta ficha | 0,493 en dev con el adaptador k8 | Apache-2.0 | Hugging Face |
| microsoft/Phi-4-mini-instruct (base de llm_lora_phi) | no disponible en esta ficha | no disponible | no disponible | no disponible en esta ficha | Hugging Face |
| BAAI/bge-reranker-v2-m3 (base del reranker) | no disponible en esta ficha | no disponible | no disponible | no disponible en esta ficha | Hugging Face |

## Limitaciones y advertencias

- El repositorio no contiene un modelo completo: requiere descargar el modelo base correspondiente y cargar el adaptador con PEFT; no hay pesos GGUF ni cuantizaciones listas para usar.
- Entrenado exclusivamente en inglés y sobre el dominio de QASPER (artículos científicos); el rendimiento fuera de ese dominio no está medido.
- Riesgo de alucinación en preguntas abiertas: aunque se entrena con la etiqueta "Unanswerable", no se documenta una tasa de falsos positivos.
- El prompt de sistema, la construcción de contexto y el post-procesado de respuestas son los del notebook `notebooks/tp_rag_qwen3_4b_lora_MECHICHI_execute.ipynb`; sin replicarlos, los resultados pueden degradarse.
- La longitud de contexto efectiva no está documentada más allá de los 8 párrafos de entrenamiento.
- Qwen3-4B-Instruct-2507 tiene 4 022 468 096 parámetros según los logs, ligeramente por encima del límite de 4 mil millones del enunciado de la competición; la ficha oficial declara 4,0 mil millones.
- Licencia Apache-2.0 permite uso comercial, pero los modelos base y el reranker tienen sus propias licencias que deben verificarse.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; sin pipeline declarado.

## Enlaces

- Hugging Face: https://huggingface.co/Mech450/tp-rag-qasper-equipe13
- Modelo base principal: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Modelo base secundario: https://huggingface.co/Qwen/Qwen2.5-3B-Instruct
- Modelo base Phi: https://huggingface.co/microsoft/Phi-4-mini-instruct
- Reranker base: https://huggingface.co/BAAI/bge-reranker-v2-m3
- No se han encontrado papers, blogs, repositorios adicionales ni demos en la informacion disponible.
