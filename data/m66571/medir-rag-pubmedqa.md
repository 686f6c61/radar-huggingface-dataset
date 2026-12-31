# m66571/MedIR-RAG-PubMedQA

## Resumen
MedIR-RAG-PubMedQA es un sistema experimental de recuperación aumentada (RAG) sobre literatura biomédica, publicado por el usuario m66571 en el marco de un proyecto de recuperación de información en bases de texto de la Universidad de Évora. La colección utilizada comprende 273.518 documentos, con conjuntos de 350 preguntas de entrenamiento, 150 de validación y 500 de prueba procedentes de PubMedQA. La investigación recupera cinco extractos por pregunta y los alimenta a un generador en inglés.

El componente generador es un adaptador LoRA (poste 16, alfa 32) entrenado con QLoRA sobre Qwen/Qwen2.5-3B-Instruct, con cuantización NF4 durante el ajuste y la inferencia. El repositorio incluye además adaptadores para el recuperador bi-encoder (BAAI/bge-small-en-v1.5) y el reranker cross-encoder (cross-encoder/ms-marco-MiniLM-L-6-v2), además de métricas de recuperación y puntuaciones RAGAS. Es relevante como ejemplo reproducible de un pipeline RAG biomédico completo y auditado, no como un modelo listo para producción.

El autor advierte explícitamente de que los resultados son experimentales, que las respuestas pueden contener afirmaciones sin respaldo en los extractos y que el sistema no está validado para uso clínico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA sobre Qwen2.5-3B-Instruct (transformer decoder-only) |
| Parametros totales | Base de 3.000 millones aprox. (según el modelo base); adaptador LoRA no cuantificado en la ficha |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la información proporcionada |
| Tipos de cuantizacion | NF4 (QLoRA) documentada para entrenamiento e inferencia |
| Idiomas soportados | Inglés (en) |
| Licencia | no disponible |
| Formato de pesos | safetensors (adaptador PEFT/LoRA, repositorio de 0,1 GB) |

## Arquitectura y entrenamiento
El sistema se compone de tres piezas: bi-encoder BAAI/bge-small-en-v1.5 con adaptador LoRA, cross-encoder cross-encoder/ms-marco-MiniLM-L-6-v2 con adaptador LoRA y generador Qwen2.5-3B-Instruct con adaptador QLoRA en la raíz del repositorio. Sobre un corpus de 273.518 documentos se combina recuperación BM25 y densa con fusión RRF, reordenación con el cross-encoder y generación condicionada por los cinco documentos mejor puntuados.

El entrenamiento del generador usó cuantización NF4 y LoRA de rango 16 con alfa 32, durante dos épocas sobre 350 ejemplos (44 actualizaciones: 18 en CPU y 26 en NVIDIA H200 NVL). Solo se supervisaron los tokens de respuesta. En generación se usaron cinco extractos de hasta 600 caracteres y un máximo de 128 tokens nuevos. La evaluación se realizó con RAGAS y un juez local Qwen2.5-1.5B-Instruct en Q4_K_M (misma familia que el generador). La cuantización NF4 redujo la VRAM inicial de 5,75 a 1,95 GiB pero aumentó la latencia mediana de 11,78 a 28,46 ms/token.

## Capacidades
- Respuesta a preguntas biomédicas en inglés condicionada por extractos recuperados de PubMed.
- Recuperación densa con bi-encoder BGE ajustado con LoRA (NDCG@10 0,9022 en recuperación).
- Reordenación de candidatos con cross-encoder MiniLM ajustado con LoRA (NDCG@10 0,8907).
- Fusión híbrida BM25 + densa mediante RRF.
- Generación de texto con el adaptador LoRA sobre Qwen2.5-3B-Instruct (máximo 128 tokens nuevos configurado en experimentos).
- Pipeline reproducible con scripts de verificación de hashes y métricas sin GPU.
- Soporte de tool calling, agentes, visión y audio: no disponible en la información proporcionada (heredables del modelo base solo si no quedaron degradados por el ajuste, no verificado).

## Casos de uso
- Asistencia en búsqueda bibliográfica biomédica: el cross-encoder y el bi-encoder ajustados permiten ordenar candidatos de un corpus de 273.518 documentos con NDCG@10 de ~0,90, útil para herramientas internas de revisión sistemática.
- Generación de respuestas breves con citas de contexto: el pipeline RAG alimenta al generador con cinco extractos y ofrece respuestas ancladas en evidencia recuperada, adecuado para prototipos de consulta rápida a literature.
- Evaluación reproducible de sistemas RAG: el repositorio incluye métricas por pregunta, configuración del juez y scripts de verificación, lo que permite comparar variantes de recuperación y generación con criterios consistentes.
- Banco de pruebas de cuantización QLoRA: los datos de VRAM y latencia (1,95 GiB y 28,46 ms/token en NF4) sirven para planificar despliegues en GPUs modestas.
- Investigación académica en recuperación de información sanitaria: el protocolo detalla evaluación por pregunta y reconstrucción de índices FAISS, útil para reproducir experimentos en entornos H200 u otros.
- Como componente didáctico de pipelines RAG completos: muestra cómo encadenar BM25, bi-encoder, cross-encoder y generador, y cómo auditar las respuestas de forma sin GPU.

## Benchmarks y rendimiento

| Sistema | NDCG@5 | NDCG@10 | MRR@10 | Recall@100 |
|---|---:|---:|---:|---:|
| BM25 ajustado | 0,8141 | 0,8281 | 0,8016 | 0,968 |
| BGE sin ajuste | 0,8819 | 0,8904 | 0,8673 | 0,982 |
| BGE LoRA | 0,8957 | 0,9022 | 0,8812 | 0,986 |
| RRF | 0,8889 | 0,8944 | 0,8707 | 0,988 |
| MiniLM LoRA | 0,8843 | 0,8907 | 0,8700 | 0,988 |

| Amostra | Fidelidad | Relevancia de la respuesta | Precisión del contexto |
|---|---:|---:|---:|
| Validación base, 150 | 0,6214 | 0,4720 | 0,6991 |
| Validación QLoRA, 150 | 0,5450 | 0,5936 | 0,6991 |
| Test QLoRA, 500 | 0,4245 | 0,5181 | 0,6883 |

No se han publicado resultados de benchmarks en la información disponible para tareas estándar como MMLU, HumanEval o GSM8K.

## Requisitos de hardware
- VRAM del generador en NF4: 1,95 GiB iniciales (5,75 GiB sin cuantizar), según las mediciones del autor.
- GPU usadas en el proyecto: NVIDIA H200 NVL para entrenamiento y evaluación; CPU para 18 de las 44 actualizaciones del entrenamiento.
- Cabe en GPUs de consumo: el generador en NF4 (~2 GiB) es viable en GPUs de gama media, aunque no se han publicado pruebas específicas en tarjetas concretas.
- Latencia medida: 28,46 ms/token con NF4 frente a 11,78 ms/token sin cuantizar.
- Despliegue: el repo proporciona scripts propios (Python 3.11/3.12) y verificación local sin GPU; no consta soporte oficial de vLLM, Ollama, llama.cpp ni TGI en la información proporcionada.
- Índices FAISS reconstruidos y validados en H200 para la recuperación completa.

## Comparativa con modelos similares
No disponible. No se han incluido en la información proporcionada modelos comparables de la misma categoría (RAG biomédico con adaptadores LoRA).

## Limitaciones y advertencias
- Uso experimental: el autor indica explícitamente que el sistema no está validado para uso clínico.
- Riesgo de alucinación: las respuestas pueden contener afirmaciones sin respaldo en los extractos recuperados; la fidelidad en prueba QLoRA es de 0,4245.
- El ajuste redujo la fidelidad media en validación (de 0,6214 a 0,5450) aunque aumentó la relevancia (de 0,4720 a 0,5936).
- Sesgo del juez: la evaluación RAGAS usó Qwen2.5-1.5B-Instruct, de la misma familia que el generador, lo que puede favorecer al ajustado.
- Cobertura limitada: un único artículo anotado por pregunta restringe la interpretación de la recuperación.
- Idiomas: solo inglés; no se declara soporte multilingüe.
- Licencia no disponible: no se puede garantizar uso comercial sin consultar con el autor y con las licencias de los modelos base y del dataset.
- La distribución pública omite el corpus, los textos de las preguntas, las respuestas completas y los índices binarios, por lo que la auditoría requiere la copia experimental de origen.
- Seis respuestas alcanzaron el límite de 128 tokens en la generación de evaluación.
- El proceso se apoyó en asistencia de IA (ChatGPT y Codex) para implementación, análisis y redacción, según declara el autor.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/m66571/MedIR-RAG-PubMedQA
- Dataset PubMedQA: https://huggingface.co/datasets/qiaojin/PubMedQA
- Space Milestone 1: https://huggingface.co/spaces/m66571/medir-rag-milestone1
- Modelo base Qwen2.5-3B-Instruct: https://huggingface.co/Qwen/Qwen2.5-3B-Instruct
- Modelo base bi-encoder: https://huggingface.co/BAAI/bge-small-en-v1.5
- Modelo base cross-encoder: https://huggingface.co/cross-encoder/ms-marco-MiniLM-L-6-v2
