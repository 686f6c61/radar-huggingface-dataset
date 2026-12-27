# MarcoBraga/Replicability_RankLLaMA

## Resumen

MarcoBraga/Replicability_RankLLaMA es un repositorio de modelos publicados en Hugging Face que contiene los artefactos entrenados para el trabajo "A Replicability Study of RankLLaMA: Insights into Relevance Estimation for LLM Reranking". Se trata de un estudio de replicabilidad sobre RankLLaMA/RepLLaMA aplicado a la estimacion de relevancia para el reranking de documentos con modelos de lenguaje.

El repositorio incluye el dataset de entrenamiento MSMARCO reconstruido con 15 muestras aleatorias de negativos RepLLaMA por consulta y siete modelos entrenados sobre MSMARCO: LLaMA2-7B, Qwen3-8B y Mistral-7B, cada uno en dos variantes (con una capa lineal de scoring o con cabeza generativa). Ademas, aporta los resultados de la replicacion de RepLLaMA en Climate-FEVER, FEVER, HotpotQA y NQ, y los resultados de todos los modelos sobre MSMARCO-Dev.small.

Su relevancia actual reside en su caracter de estudio academico de replicabilidad: permite a investigadores reproducir y comparar el comportamiento de distintos backbones LLM (7B-8B) como rerankers, evaluando si las conclusiones de RankLLaMA/RepLLaMA se mantienen al variar la arquitectura del modelo base y la cabeza de salida. El tamano del repositorio es de 14,0 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (backbones LLaMA2-7B, Qwen3-8B, Mistral-7B) con cabeza de scoring lineal o cabeza generativa |
| Parametros totales | 7B (LLaMA2-7B, Mistral-7B) y 8B (Qwen3-8B) por modelo |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos en safetensors) |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

Los modelos se basan en backbones transformer decoder-only de tres familias distintas: LLaMA2-7B, Qwen3-8B y Mistral-7B. Cada backbone se entrena en dos configuraciones de relevancia: una variante con una capa lineal de scoring (estilo RepLLaMA, que produce una puntuacion escalar por par consulta-documento) y otra con cabeza generativa (donde el modelo genera una respuesta relativa a la relevancia). En total son siete modelos entrenados sobre MSMARCO.

El entrenamiento emplea un dataset MSMARCO reconstruido con 15 negativos RepLLaMA muestreados aleatoriamente por consulta. No se han proporcionado en la informacion disponible detalles sobre el numero total de tokens de entrenamiento, la composicion exacta del dataset, ni si se aplicaron tecnicas de RLHF o DPO. La innovacion destacable es metodologica: el estudio permite comparar de forma controlada la estimacion de relevancia entre tres backbones y dos cabezas de salida, ademas de replicar resultados de RepLLaMA en cuatro conjuntos de evaluacion (Climate-FEVER, FEVER, HotpotQA y NQ).

## Capacidades

- Estimacion de relevancia documento-consulta para reranking (scoring lineal o generativo).
- Reranking de resultados de recuperacion en pipelines de busqueda.
- Evaluacion comparativa entre backbones LLM (LLaMA2-7B, Qwen3-8B, Mistral-7B).
- Reproducion de experimentos de replicabilidad sobre MSMARCO-Dev.small y conjuntos de QA.
- Capacidades generativas basicas inherentes a los backbones (LLaMA2, Qwen3, Mistral).
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Estudio de replicabilidad cientifica: investigadores pueden reproducir los experimentos del trabajo y comparar las puntuaciones de relevancia entre las dos cabezas de salida y los tres backbones sobre MSMARCO-Dev.small.
- Reranking en pipelines de busqueda academica: el modelo con capa de scoring se usaria como segunda etapa de recuperacion para reordenar los top-k documentos devueltos por un retriever BM25 o denso.
- Comparacion de arquitecturas para reranking: permite evaluar si Qwen3-8B, LLaMA2-7B o Mistral-7B ofrecen mejor rendimiento en estimacion de relevancia antes de elegir un backbone en produccion.
- Analisis de metricas de QA: los resultados sobre Climate-FEVER, FEVER, HotpotQA y NQ sirven para estudiar el impacto del reranking en tareas de verificacion de hechos y respuesta a preguntas.
- Generacion de conjuntos de negativos para entrenamiento: el dataset MSMARCO reconstruido con 15 negativos RepLLaMA por consulta puede reutilizarse para entrenar otros rerankers.
- Evaluacion de la cabeza generativa frente a la lineal: permite analizar el coste y beneficio de usar generacion frente a scoring puntual para tareas de relevancia.

## Benchmarks y rendimiento

No se han publicado resultados numericos de benchmarks en la informacion disponible. El repositorio menciona la inclusion de los resultados de la replicacion de RepLLaMA en Climate-FEVER, FEVER, HotpotQA y NQ, y de todos los modelos sobre MSMARCO-Dev.small, pero los valores concretos no aparecen en la informacion proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: los modelos de 7B-8B en precision FP16 requieren aproximadamente 14-16 GB de VRAM; en cuantizacion de 8 bits, en torno a 8-9 GB; en 4 bits, en torno a 4-5 GB (estimaciones generales por tamano, no confirmadas en la documentacion).
- GPU recomendadas: NVIDIA A100 40 GB, H100 80 GB o V100 32 GB para inferencia en precision completa y entrenamiento de evaluacion; RTX 4090 (24 GB) o RTX 3090 (24 GB) para inferencia en FP16/8-bit.
- Cabe en GPU consumer: si, en GPUs con 16 GB o mas (RTX 4080, RTX 4090, RTX 3090) en FP16, o en GPUs con 8 GB usando cuantizacion.
- Opciones de despliegue: vLLM, llama.cpp, Ollama, TGI o Hugging Face Transformers. La model card no especifica una opcion recomendada.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| MarcoBraga/Replicability_RankLLaMA | 7B-8B por modelo | No disponible | No disponible | Repositorio Hugging Face (0 descargas) |
| RankLLaMA / RepLLaMA (referencia del estudio) | 7B | No disponible | Licencia de LLaMA2 (no confirmada) | Investigacion publica |
| Alternativas de reranking basadas en LLM | 7B-8B | No disponible | No disponible | No disponible |

No se dispone en la informacion proporcionada de resultados numericos ni de fichas completas de los modelos comparables para establecer una comparativa cuantitativa de rendimiento.

## Limitaciones y advertencias

- Sesgos conocidos: no se han documentado en la informacion proporcionada; al derivarse de LLaMA2, Qwen3 y Mistral heredan los sesgos de esos backbones.
- Riesgo de alucinacion: relevante en la variante con cabeza generativa, que produce texto en lugar de una puntuacion escalar.
- Limitaciones de contexto o idioma: no disponibles en la informacion proporcionada.
- Restricciones de licencia: la licencia no esta declarada en la ficha de Hugging Face; antes de cualquier uso comercial es necesario consultar las licencias de los backbones originales.
- Caveats para produccion: el repositorio tiene 0 descargas y 1 like, sin pipeline declarado ni model card detallada de cada checkpoint; conviene verificar la integridad de los pesos y las configuraciones antes de usarlos.
- Es un artefacto de investigacion de replicabilidad, no un modelo optimizado ni documentado para despliegue en produccion.
- El repositorio ocupa 14,0 GB, por lo que la descarga y el almacenamiento requieren planificacion.

## Enlaces

- Hugging Face: https://huggingface.co/MarcoBraga/Replicability_RankLLaMA
- Trabajo citado: "A Replicability Study of RankLLaMA: Insights into Relevance Estimation for LLM Reranking" (sin enlace disponible en la informacion proporcionada).
- Otros enlaces (paper, blog, repositorio de codigo, demos): no disponibles en la informacion proporcionada.
