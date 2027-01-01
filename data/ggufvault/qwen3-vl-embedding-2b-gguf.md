# ggufvault/Qwen3-VL-Embedding-2B-GGUF

## Resumen

Qwen3-VL-Embedding-2B-GGUF es la versión cuantizada en formato GGUF del modelo de embeddings multimodales Qwen/Qwen3-VL-Embedding-2B, publicada por el usuario ggufvault. El modelo original, desarrollado por el equipo Qwen de Alibaba, convierte pares de imagen y texto en representaciones vectoriales (embeddings) destinadas a tareas de similitud y recuperación multimodal, como búsqueda imagen-texto, clasificación zero-shot o reranking. El repositorio ofrece pesos cuantizados estáticamente con llama.cpp para su despliegue local en Ollama, llama.cpp, LM Studio, Jan y Open WebUI.

El modelo base emplea la arquitectura Qwen3VLForConditionalGeneration (qwen3_vl) con aproximadamente 2,13 mil millones de parámetros (los metadatos del Hub registran 1.720.574.976 pesos), y constituye una rama especializada para extracción de características a partir del linaje Qwen/Qwen3-VL-2B-Instruct. La cuantización reduce el peso de 6,3 GB del repositorio a archivos GGUF manejables en hardware de consumo, manteniendo la licencia permisiva Apache 2.0.

Su relevancia actual radica en la combinación de capacidades multimodales de embeddings con un formato de despliegue universal (GGUF) y una licencia abierta para uso comercial, lo que facilita implementar motores de búsqueda visual o sistemas de recuperación aumentada (RAG) multimodal enteramente en local, sin depender de API externas.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Qwen3VLForConditionalGeneration (qwen3_vl), transformer multimodal |
| Parámetros totales | ~2,13 B (metadatos del Hub: 1.720.574.976) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | Q8_0, Q6_K, Q5_K_M, Q4_K_M (cuantización estática K-quants); iQuants IQ4_NL, IQ4_XS, IQ3_M en repositorio separado |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) con proyector multimodal mmproj |
| Modelo base | Qwen/Qwen3-VL-Embedding-2B |
| Librería | transformers |
| Pipeline | image-text-to-text |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Qwen3-VL de tipo transformer multimodal, en su variante Qwen3VLForConditionalGeneration, con aproximadamente 2,13 B de parámetros. Deriva del linaje Qwen/Qwen3-VL-2B-Instruct pero está especializado en extracción de características y similitud entre imágenes y texto (feature-extraction, sentence-similarity). Incluye una plantilla de conversación ChatML heredada del modelo base, con soporte de flag --jinja en llama.cpp.

Los archivos GGUF de ggufvault se generaron con llama.cpp mediante cuantización estática K-quants (Q8_0, Q6_K, Q5_K_M y Q4_K_M) más un proyector multimodal mmproj. La calibración se realizó con el corpus bartowski_v6 Hybrid de GGUFVault, compuesto por Bartowski calibration_datav5.txt, teknium/OpenHermes-2.5, openai/gsm8k e iamtarun/python_code_instructions_18k_alpaca, combinando chat multi-turno, tool calling, razonamiento matemático y código. Los detalles del entrenamiento original del modelo base (número de tokens, composición del dataset, RLHF/DPO) no están disponibles en la información proporcionada.

## Capacidades

- Generación de embeddings multimodales para pares imagen-texto (feature-extraction, sentence-similarity).
- Búsqueda y recuperación imagen-texto, clasificación zero-shot, reranking y clustering sobre representaciones vectoriales.
- Procesamiento de imagen, vídeo y documentos visuales, según los conjuntos de evaluación del modelo base (Image CLS/QA/RET/GD, Video CLS/QA/RET/MRET, Visual Document Understanding).
- Integración con sentence-transformers y pipelines de transformers.
- Despliegue local con llama.cpp, Ollama, LM Studio, Jan y Open WebUI gracias a los archivos GGUF y mmproj.
- Compatible con endpoints (tag endpoints_compatible).
- Capacidades de diálogo y tool calling no confirmadas explícitamente para esta variante de embeddings.

## Casos de uso

- Motor de búsqueda visual local: indexar catálogos de imágenes (productos, archivos) generando embeddings con la cuantización Q4_K_M y recuperar resultados por consultas en lenguaje natural en tiempo de consulta.
- RAG multimodal sobre documentos escaneados: extraer representaciones de páginas con tablas o gráficos (capacidad VisDoc) para enriquecer un índice vectorial junto a texto plano.
- Clasificación zero-shot de contenido visual: construir prototipos vectoriales por categoría y clasificar imágenes nuevas por similitud coseno sin entrenamiento adicional.
- Detección de duplicados o contenido similar en archivos multimedia: calcular embeddings de miles de imágenes o fotogramas de vídeo y agrupar por proximidad en un índice ANN.
- Reranking multimodal en pipelines de despliegue: reordenar candidatos recuperados por un motor léxico o BM25 usando la puntuación de similitud imagen-texto del modelo.
- Sistemas de moderación o etiquetado de imágenes en entornos con requisitos de privacidad: ejecutar el modelo íntegramente en local en una GPU de consumo con Q4_K_M o Q5_K_M.
- Prototipado académico de recuperación vídeo-texto: evaluar las métricas Video CLS/QA/RET/MRET en marcos existentes sin depender de cómputo de cluster.

## Benchmarks y rendimiento

Datos copiados de la model card, correspondientes al modelo base Qwen/Qwen3-VL-Embedding-2B antes de la cuantización:

| Modelo | Tamaño | Image Overall | Video Overall | VisDoc Overall | All |
|---|---|---|---|---|---|
| VLM2Vec | 2B | 59,7 | 28,6 | 44,0 | 47,7 |
| VLM2Vec-V2 | 2B | 64,9 | 34,6 | 69,2 | 59,2 |
| GME-2B | 2B | 51,9 | 33,6 | 76,8 | 55,3 |
| GME-7B | 7B | 56,0 | 38,4 | 79,3 | 59,1 |
| Ops-MM-embedding-v1 | 8B | 72,7 | 53,8 | 74,4 | 68,9 |
| IFM-TTE | 8B | 77,9 | 59,2 | 79,5 | 74,1 |
| RzenEmbed | 8B | 75,9 | 55,7 | 81,3 | 72,9 |
| Seed-1.6-embedding-1215 | desconocido | 78,0 | 67,7 | 82,2 | 76,9 |
| Qwen3-VL-Embedding-2B | 2B | 75,0 | 61,9 | 79,2 | 73,2 |
| Qwen3-VL-Embedding-8B | 8B | 80,1 | 67,1 | 82,4 | 77,8 |

Desglose del modelo base Qwen3-VL-Embedding-2B por tarea:

| Tarea | Resultado |
|---|---|
| Image CLS | 70,3 |
| Image QA | 74,3 |
| Image RET | 74,8 |
| Image GD | 88,5 |
| Video CLS | 71,9 |
| Video QA | 64,9 |
| Video RET | 53,9 |
| Video MRET | 53,3 |
| VisDoc VDRv1 | 84,4 |
| VisDoc VDRv2 | 65,3 |
| VisDoc VR | 86,4 |
| VisDoc OOD | 69,4 |

La model card incluye además una tabla de comparación en tareas de texto (MTEB) con NV-Embed-v2, GritLM-7B, BGE-M3 y otros, pero los datos de la tabla aparecen truncados en la información disponible; no se muestra la fila correspondiente a Qwen3-VL-Embedding-2B. No hay benchmarks específicos publicados para los archivos GGUF cuantizados.

## Requisitos de hardware

- VRAM estimada: con Q8_0 el peso de los tensores ronda los 2,3 GB; Q4_K_M desciende a aproximadamente 1,2–1,4 GB, más el proyector mmproj (unos cientos de MB) y la memoria de activaciones, lo que sitúa el consumo total entre 2 y 4 GB según cuantización y longitud de contexto.
- GPU recomendadas: cualquier GPU con 6 GB o más de VRAM (RTX 3060, RTX 4060, RTX 4090) permite Q8_0; GPUs con 4 GB pueden ejecutar Q4_K_M o Q5_K_M. Para cargas por lotes de embeddings grandes se recomienda RTX 4090, A10 o superiores.
- CPU: el modelo cabe en RAM de consumo (8 GB suficientes) con llama.cpp u Ollama en modo CPU o mixto.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI, y el runtime de transformers/sentence-transformers usando el modelo base en precisión completa. Existe un repositorio separado de iQuants (ggufvault/Qwen3-VL-Embedding-2B-i1-GGUF).
- Latencia y throughput: no disponibles en la información proporcionada; depende del hardware, cuantización y longitud de las secuencias multimodales.

## Comparativa con modelos similares

| Modelo | Parámetros | Modalidades | All (benchmark multimodal) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-VL-Embedding-2B (base) | 2,13 B | imagen, vídeo, texto, docs | 73,2 | Apache 2.0 | Hugging Face |
| Qwen3-VL-Embedding-2B-GGUF (este) | 2,13 B (cuantizado) | imagen, vídeo, texto, docs | no evaluado en GGUF | Apache 2.0 | Hugging Face, Ollama, llama.cpp |
| VLM2Vec-V2 | 2 B | imagen, vídeo | 59,2 | no disponible | Hugging Face |
| GME-2B | 2 B | imagen, vídeo | 55,3 | no disponible | Hugging Face |
| RzenEmbed | 8 B | imagen, vídeo | 72,9 | no disponible | Hugging Face |
| Qwen3-VL-Embedding-8B | 8 B | imagen, vídeo, texto, docs | 77,8 | Apache 2.0 | Hugging Face |

Frente a los modelos de 2B de la misma categoría (VLM2Vec-V2 y GME-2B), el modelo base de Qwen mejora el agregado All en 14,0 y 17,9 puntos respectivamente, y se acerca a modelos de 8B como RzenEmbed.

## Limitaciones y advertencias

- Riesgo de alucinación: los embeddings no generan texto, pero las representaciones pueden ser imprecisas en dominios alejados de los datos de entrenamiento o con imágenes de baja calidad; conviene validar el recall en el dominio objetivo.
- Sesgos: no hay información sobre sesgos conocidos del modelo base; los modelos de visión pueden reflejar sesgos de los datasets de pretraining.
- Idiomas: la información disponible no especifica los idiomas soportados; el modelo base de Qwen suele cubrir múltiples idiomas pero no está confirmado en esta ficha.
- Contexto: la longitud máxima de contexto no está documentada, lo que limita planificar la agregación de documentos largos.
- Cuantización: los benchmarks publicados corresponden al modelo base en precisión completa; la degradación introducida por Q4_K_M o Q5_K_M no está medida y puede afectar el recall en tareas finas (VisDoc, MRET de vídeo).
- Licencia: Apache 2.0 permite uso comercial, pero se recomienda revisar la licencia del modelo base y de los weights originales por si hubiera condiciones adicionales no recogidas en esta versión.
- Configuración de generación: aunque la plantilla ChatML y los parámetros por defecto (temperature=0.7, top_p=0.8, top_k=20) se incluyen como referencia, esta variante está orientada a extracción de embeddings, no a generación de texto libre.
- Para el proyector multimodal mmproj es necesario usar versiones recientes de llama.cpp/Ollama con soporte de visión; versiones antiguas pueden no cargarlo correctamente.

## Enlaces

- Repositorio GGUF: https://huggingface.co/ggufvault/Qwen3-VL-Embedding-2B-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3-VL-Embedding-2B
- Linaje Instruct: https://huggingface.co/Qwen/Qwen3-VL-2B-Instruct
- Repositorio de iQuants: https://huggingface.co/ggufvault/Qwen3-VL-Embedding-2B-i1-GGUF
- Perfil del cuantizador: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
