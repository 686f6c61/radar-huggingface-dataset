# axiomorph-research/Axiomorph-Qwen3-Reranker-4B-v1-MLX-4bit

## Resumen

Axiomorph-Qwen3-Reranker-4B-v1-MLX-4bit es una cuantizacion en 4 bits (afín, `group_size=64`) para Apple Silicon mediante la libreria MLX del reranker cross-encoder Axiomorph-Qwen3-Reranker-4B-v1, a su vez derivado de Qwen/Qwen3-Reranker-4B (4.02B parametros, ventana de contexto de 32.768 tokens, licencia Apache-2.0). El modelo resuelve la segunda etapa de un pipeline de recuperacion de informacion (RAG): recibe una terna instruccion-consulta-documento y emite una puntuacion de relevancia a partir de los logits de los tokens "yes" y "no" en un unico forward pass.

Su relevancia practica es el tamano: ocupa aproximadamente 2,2 GB en disco y en memoria unificada, frente a 7,50 GB en bfloat16, lo que permite co-residir en equipos Apple Silicon de 16 GB (M4 Mac Mini, MacBook Pro) junto a un generador local cuantizado y un indice vectorial sin recurrir a swap. El autor reporta mejoras de robustez frente al Qwen3-Reranker-4B original en deriva de logits bajo cuantizacion, resistencia a keyword stuffing y estabilidad ante ruido de formato.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Cross-encoder basado en transformer Qwen3 (modelo base Qwen/Qwen3-Reranker-4B) |
| Parametros totales | 4.02B (segun model card del modelo base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 32.768 tokens |
| Tipos de cuantizacion | 4-bit afín con `group_size=64` (formato MLX); el modelo base ofrece bfloat16 |
| Idiomas soportados | no disponible (no se especifica en la informacion proporcionada) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors en formato MLX (libreria `mlx`) |

## Arquitectura y entrenamiento

Se trata de un reranker cross-encoder derivado de Qwen/Qwen3-Reranker-4B, un transformer de 4.02B parametros con ventana de 32.768 tokens. El modelo puntua pares consulta-documento mediante un unico forward pass sobre una plantilla de chat con secciones `Instruct`, `Query` y `Document`, y calcula la probabilidad de "yes" frente a "no" a partir de los logits del ultimo token (con etiquetas think vacias en la plantilla). La variante Axiomorph-v1 se presenta como un ajuste del modelo base orientado a robustez; la model card no detalla la composicion del dataset de entrenamiento, el numero de tokens ni si se emplearon tecnicas de RLHF o DPO. Si se documenta que la cuantizacion 4-bit afín g64 se aplica sobre el modelo ajustado, y que el autor reporta una deriva media de logits bfloat16↔4-bit un 57,0% inferior a la del modelo original (0,4255 frente a 0,9893 en pares retenidos multidominio, con maximo de 1,791 frente a 2,488) y paridad Top-1 del 100% bajo cuantizacion.

## Capacidades

- Reranking de documentos para recuperacion de informacion: puntua pares consulta-documento y devuelve una probabilidad derivada de los logits "yes"/"no".
- Instrucciones por consulta: la plantilla permite especificar el criterio de relevancia mediante el campo `Instruct`, lo que admite adaptar el reranking a dominios o tareas distintas sin reentrenar.
- Segunda etapa en pipelines RAG: reordena candidatos recuperados por un retriever de primera fase (BM25, TF-IDF, embeddings).
- Evaluacion multilingue: no disponible; la informacion proporcionada no detalla cobertura de idiomas.
- Tool calling y function calling: no disponible; el modelo esta disenado como reranker, no como generador conversacional.
- Modo thinking: la plantilla incluye etiquetas think vacias, pero el modelo no emplea razonamiento extendido en la inferencia de reranking.
- Robustez a ruido de superficie: el autor reporta un 0% de cambios de ranking ante ligaduras de PDF, guiones blandos, comillas tipograficas, rayas y erratas menores.
- Resistencia a keyword stuffing: el autor reporta logits profundamente negativos (-4,69 a -8,53) para senuelos SEO fuera de tema, frente a 6 de 8 falsos positivos en el modelo original.

## Casos de uso

- RAG local en Apple Silicon de 16 GB: el modelo ocupa unos 2,2 GB y puede ejecutarse junto a un generador 4-bit (por ejemplo, Axiomorph-Qwen3.5-9B-Text-v1-MLX-4bit, ~5,7-6,7 GB con KV cache de 32K-64K) y un indice vectorial de 1-2 GB, reordenando los candidatos antes de la generacion.
- Busqueda documental interna: reordenar los top-30 o top-50 resultados de un retriever lexico o denso con un cross-encoder de 32.768 tokens de contexto, lo que permite puntuar pasajes largos sin truncar.
- Soporte tecnico y bases de conocimiento: usar el campo `Instruct` para definir criterios de relevancia especificos (por ejemplo, preguntas de foros como AskUbuntu) y filtrar respuestas candidatas antes de mostrarlas.
- Verificacion de evidencia en literatura cientifica: reordenar resumenes y pasajes de articulos (como en SciFact o TREC-COVID) para seleccionar las fuentes mas relevantes antes de resumir o responder.
- Defensa frente a contenido manipulado: emplear el reranker como capa de filtrado contra documentos con keyword stuffing o intentos de prompt override, dado que el autor reporta logits negativos consistentes en senuelos SEO.
- Pipelines de evaluacion offline en macOS: prototipar y medir configuraciones de recuperacion (nDCG@10, MAP, GAP) en un portatil Apple Silicon sin GPU dedicada ni servidores externos.
- Clasificacion binaria de relevancia: aprovechar la salida "yes"/"no" para tareas de filtrado documental con umbral calibrado sobre la probabilidad.

## Benchmarks y rendimiento

Evaluacion publica del autor en 4-bit afín g64 sobre el 100% de los splits de test oficiales (28.410 pares consulta-documento):

| Modelo (4-bit afín g64) | AskUbuntu (nDCG@10 / MAP) | SciFact (nDCG@10 / GAP) | NFCorpus (nDCG@10 / GAP) | TREC-COVID (nDCG@10 / GAP) | Media nDCG@10 / Global AP |
|---|---:|---:|---:|---:|---:|
| Qwen/Qwen3-Reranker-4B | 74,74 / 69,27 | 74,05 / 67,21 | 34,49 / 54,68 | 61,47 / 84,62 | 61,19 / 65,83 |
| Axiomorph-Qwen3-Reranker-4B-v1 | 75,00 / 69,37 | 73,86 / 68,03 | 34,68 / 54,25 | 61,29 / 84,53 | 61,21 (+0,02) / 66,23 (+0,40) |

Detalles de la evaluacion: AskUbuntuDupQuestions con 361/361 consultas y 7.220 pares; BEIR SciFact con 300/300 consultas y 9.000 pares (TF-IDF top-30); BEIR NFCorpus con 323/323 consultas y 9.690 pares (TF-IDF top-30); BEIR TREC-COVID con 50/50 consultas y 2.500 pares (TF-IDF top-50). Los resultados en bfloat16 de referencia se remiten a la ficha del modelo base.

## Requisitos de hardware

- VRAM/memoria unificada: aproximadamente 2,2 GB para los pesos en MLX 4-bit g64 (frente a 7,50 GB en bfloat16), segun estimaciones del autor.
- GPU recomendadas: Apple Silicon M1-M4 (requisito de MLX); no se documenta soporte para CUDA en esta variante.
- Co-residencia en 16 GB: el autor indica que cabe junto a un generador 4-bit de ~5,7-6,7 GB con KV cache de 32K-64K y un indice vectorial de 1-2 GB, con margen en macOS.
- Opciones de despliegue: `mlx-lm` en Apple Silicon; no se mencionan vLLM, llama.cpp, Ollama ni TGI para esta variante.
- Latencia y throughput: no disponibles; la model card solo indica una lectura de memoria por lote de rerank aproximadamente 3,4 veces menor que en bfloat16.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Axiomorph-Qwen3-Reranker-4B-v1-MLX-4bit | 4.02B | 32.768 | 4-bit afín g64 (MLX) | Apache-2.0 | Hugging Face, libreria mlx |
| Axiomorph-Qwen3-Reranker-4B-v1 | 4.02B | 32.768 | bfloat16 | Apache-2.0 | Hugging Face |
| Qwen/Qwen3-Reranker-4B | 4.02B | 32.768 | bfloat16 | Apache-2.0 | Hugging Face |

En la evaluacion del autor en 4-bit, la variante Axiomorph obtiene una media de nDCG@10 de 61,21 frente a 61,19 del Qwen3-Reranker-4B y un Global AP de 66,23 frente a 65,83. No se dispone en la informacion proporcionada de comparaciones con otros rerankers de la misma categoria.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles; la model card no documenta sesgos especificos.
- Riesgo de alucinacion: no aplica como generador, pero el reranker puede puntuar erroneamente documentos ambiguos; el autor lo describe como una capa de defensa en profundidad que no sustituye la sanitizacion de entradas ni los controles de acceso posteriores.
- Cobertura de idiomas: no disponible; los benchmarks publicados son en ingles (AskUbuntu, SciFact, NFCorpus, TREC-COVID).
- Restricciones de licencia: Apache-2.0 permite uso comercial; se recomienda conservar los avisos de licencia y atribucion.
- Dependencia de plataforma: requiere Apple Silicon (M1-M4) y `mlx-lm`; no hay pesos GGUF ni safetensors estandar para CUDA en esta variante.
- Evaluacion: los benchmarks son autoinformados por el autor y en condiciones de candidatos generados de forma determinista (TF-IDF top-30/top-50), no sobre recuperacion densa.
- Repo con 0 descargas y 0 likes en el momento de la consulta; el alcance del recuento de parametros no esta verificado y no debe inferirse el tamano de pesos ni la VRAM a partir de el.
- Las cifras de co-residencia son estimaciones arquitectonicas de planificacion, no garantias probadas en todas las configuraciones de macOS.

## Enlaces

- Hugging Face: https://huggingface.co/axiomorph-research/Axiomorph-Qwen3-Reranker-4B-v1-MLX-4bit
- Modelo base (bfloat16): https://huggingface.co/axiomorph-research/Axiomorph-Qwen3-Reranker-4B-v1
- Modelo original Qwen: https://huggingface.co/Qwen/Qwen3-Reranker-4B
- Generador local citado: https://huggingface.co/axiomorph-research/Axiomorph-Qwen3.5-9B-Text-v1-MLX-4bit
