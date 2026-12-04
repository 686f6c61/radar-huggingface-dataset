# Kta-jpn/llm2026-bge-c153-clean-cross5

## Resumen

llm2026-bge-c153-clean-cross5 es un modelo de reranking (cross-encoder) desarrollado por el usuario Kta-jpn, obtenido mediante fine-tuning del conocido BAAI/bge-reranker-v2-m3. No se trata de un modelo generativo: su funcion es puntuar pares consulta-documento para reordenar resultados de recuperacion, una pieza clave en pipelines RAG y motores de busqueda semantica. El modelo se distribuye como pesos fusionados independientes, con la misma arquitectura que su base y sin adaptadores LoRA (no hay adapter_config.json).

Con 567.755.777 parametros y un repositorio de 1,2 GB en formato safetensors, hereda la arquitectura XLM-RoBERTa multilingue del reranker v2 de BGE, lo que le permite operar sobre consultas y documentos en decenas de idiomas, si bien el entrenamiento declarado se apoya en datasets mayoritariamente japoneses (NIILC QA, JaQuAD, JSQuAD, JEMHopQA, auto-wiki-qa) junto con TyDi QA y datos sinteticos generados con Qwen/Qwen3.5-0.8B.

Su relevancia practica es acotada: es un artefacto de competicion (el nombre sugiere un pipeline de curso o reto de 2026) con muy poca traccion en el ecosistema (27 descargas, 0 likes) y sin resultados de benchmarks publicados. Resulta util como reranker especializado en japones para experimentacion, pero no como sustituto de un reranker generalista en produccion sin una evaluacion previa propia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | XLM-RoBERTa (cross-encoder de reranking), heredada de BAAI/bge-reranker-v2-m3 |
| Parametros totales | 567.755.777 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (la base bge-reranker-v2-m3 admite hasta 8192 tokens, no confirmado para este fine-tune) |
| Tipos de cuantizacion | no disponible (pesos safetensors en el repo; cuantizacion a int8/GGUF no publicada por el autor) |
| Idiomas soportados | no disponibles oficialmente; la base es multilingue y los datos de entrenamiento son mayoritariamente japoneses con TyDi QA |
| Licencia | cc-by-sa-4.0 |
| Formato de pesos | safetensors (pesos fusionados, sin adaptadores) |

## Arquitectura y entrenamiento

El modelo es un cross-encoder basado en XLM-RoBERTa: recibe el par (consulta, documento) concatenado y produce una puntuacion escalar de relevancia, en lugar de generar texto. Al ser pesos fusionados sobre BAAI/bge-reranker-v2-m3 (revision 953dc6f6f85a1b2dbfca4c34a2796e7dde08d41e), conserva la arquitectura y el tokenizador del modelo original, lo que permite cargarlo con AutoModelForSequenceClassification sin configuracion adicional.

El autor declara un entrenamiento de tipo "clean Cross-5" sobre datos derivados de NIILC QA, cl-nagoya/auto-wiki-qa, JaQuAD, JSQuAD/JGLUE, JEMHopQA, TyDi QA, fragmentos de Wikipedia japonesa (bumbuboon/llm-course-final-2026) y datos sinteticos autogenerados con Qwen/Qwen3.5-0.8B, todos filtrados y reformateados. No se especifican el numero de tokens de entrenamiento, la composicion exacta del dataset, la funcion de perdida ni si se aplicaron tecnicas de RLHF/DPO; al ser un reranker, lo habitual seria entrenamiento supervisado con pares positivos y negativos, pero este dato no esta confirmado.

## Capacidades

- Puntuacion de relevancia consulta-documento para reordenar resultados de recuperacion (reranking de segundo nivel).
- Recuperacion multilingue, especialmente orientada a japones por la composicion de los datos de entrenamiento.
- Integracion directa en pipelines de busqueda hibrida (BM25 + embeddings + reranker).
- Compatible con la API de sentence-transformers y transformers (AutoModelForSequenceClassification).
- No genera texto, no soporta tool calling ni function calling.
- No dispone de modo de razonamiento (thinking mode), vision ni audio.
- No esta disenado para razonamiento multi-paso ni uso como agente.

## Casos de uso

- RAG sobre documentacion en japones: reordenar los top-50 candidatos devueltos por un retriever denso o BM25 antes de pasarlos al LLM generador, mejorando la precision del contexto inyectado gracias a la naturaleza cross-encoder del modelo.
- Busqueda interna empresarial en corpus japoneses: puntuar pares pregunta-fragmento de manuales, tickets o wikis internas para priorizar los pasajes mas relevantes.
- Filtrado de candidatos en sistemas de QA extractivo: seleccionar los parrafos que contienen la respuesta antes de aplicar un modelo de lectura o un LLM.
- Evaluacion de calidad de retrievers: usar el reranker como juez de relevancia para medir el recall y la precision de un indice vectorial en idioma japones.
- Reordenacion en buscadores de e-commerce o catalogos: puntuar la coincidencia entre la consulta del usuario y las descripciones de producto cuando el corpus este en japones.
- Experimentacion academica en competiciones de recuperacion de informacion: el modelo esta pensado como artefacto de un pipeline de competicion (llm2026), por lo que sirve como baseline reproducible para comparar estrategias de fine-tuning de rerankers.
- Preprocesado de datasets de instrucciones: filtrar pares pregunta-respuesta de baja calidad en la construccion de corpus de entrenamiento para LLMs.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor no incluye metricas de nDCG, MRR ni MAP sobre conjuntos como MIRACL, JQaRA o JSQuAD, por lo que no es posible comparar su rendimiento con el modelo base ni con alternativas.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 2,3 GB solo para pesos, mas activaciones; en la practica 3-4 GB con batch pequeno.
- VRAM estimada en fp16/bf16: aproximadamente 1,2 GB de pesos, 2-3 GB con overhead de runtime.
- Cabe holgadamente en GPUs consumer: RTX 3060 12 GB, RTX 4060 Ti, RTX 4090, e incluso en GPUs de 4-6 GB con cuantizacion int8.
- Ejecucion en CPU viable para volumenes moderados, dado el tamano reducido del modelo.
- Opciones de despliegue: transformers (AutoModelForSequenceClassification), sentence-transformers con CrossEncoder, Text Embeddings Inference (TEI), o exportacion a ONNX para servidores de inferencia.
- Latencia y throughput: no disponibles; como referencia cualitativa, un cross-encoder de ~570M parametros procesa decenas de pares por segundo en una GPU moderna con batch adecuado, pero no hay mediciones publicadas para este modelo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| llm2026-bge-c153-clean-cross5 | 567,8 M | no disponible | multilingue (entrenamiento centrado en japones) | cc-by-sa-4.0 | Hugging Face, 27 descargas |
| BAAI/bge-reranker-v2-m3 | 567,8 M | 8192 tokens | multilingue | Apache-2.0 | Hugging Face, ampliamente adoptado |
| BAAI/bge-reranker-v2-gemma | ~2,5 B (aprox.) | 8192 tokens (segun model card) | multilingue | Apache-2.0 | Hugging Face |
| jinaai/jina-reranker-v2-base-multilingual | ~278 M | 1024 tokens | multilingue | cc-by-nc-4.0 (no comercial) | Hugging Face |

El modelo aqui descrito comparte arquitectura y tamano con bge-reranker-v2-m3, pero cambia la licencia a CC BY-SA 4.0 (mas restrictiva para uso comercial que Apache-2.0) y no publica metricas que justifiquen su uso frente al original. Frente a jina-reranker-v2-base-multilingual, ofrece el doble de parametros y una licencia que, aunque share-alike, permite uso comercial con obligaciones de atribucion y redistribucion bajo la misma licencia.

## Limitaciones y advertencias

- No hay benchmarks publicados: se desconoce si supera, iguala o empeora al modelo base BAAI/bge-reranker-v2-m3.
- El entrenamiento esta sesgado hacia japones; el rendimiento en castellano u otros idiomas no esta documentado y podria degradarse respecto al base.
- Riesgo de sobreajuste a los datasets de competicion (NIILC QA, JSQuAD, JEMHopQA), lo que puede reducir la generalizacion a dominios distintos.
- Licencia CC BY-SA 4.0: permite uso comercial pero obliga a atribuir y a redistribuir obras derivadas bajo la misma licencia, lo que puede ser incompatible con productos propietarios.
- Al ser un cross-encoder, la latencia escala linealmente con el numero de pares a puntuar; no es adecuado como retriever de primera etapa sobre corpus grandes.
- No es un modelo generativo: no debe usarse para responder preguntas directamente, solo para puntuar relevancia.
- Procedencia y mantenimiento inciertos: 0 likes, 27 descargas y un unico autor sin historial verificable; conviene auditar los pesos antes de usarlos en produccion.
- La model card no documenta la longitud de contexto efectiva del fine-tune ni el tokenizador configurado, por lo que secuencias largas pueden truncarse de forma distinta al modelo base.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Kta-jpn/llm2026-bge-c153-clean-cross5
- Modelo base: https://huggingface.co/BAAI/bge-reranker-v2-m3
- Dataset NIILC QA: https://github.com/mynlp/niilc-qa
- Dataset auto-wiki-qa: https://huggingface.co/datasets/cl-nagoya/auto-wiki-qa
- Dataset JaQuAD: https://github.com/SkelterLabsInc/JaQuAD
- Dataset JSQuAD / JGLUE: https://github.com/yahoojapan/JGLUE
- Dataset JEMHopQA: https://github.com/aiishii/JEMHopQA
- Dataset TyDi QA: https://huggingface.co/datasets/google-research-datasets/tydiqa
- Dataset de chunks de Wikipedia japonesa: https://huggingface.co/datasets/bumbuboon/llm-course-final-2026
- Modelo generador de datos sinteticos: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Licencia CC BY-SA 4.0: https://creativecommons.org/licenses/by-sa/4.0/
