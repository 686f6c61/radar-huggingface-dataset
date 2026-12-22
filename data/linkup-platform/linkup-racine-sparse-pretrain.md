# Linkup-Platform/linkup-racine-sparse-pretrain

## Resumen
Linkup-racine-sparse-pretrain es un codificador de tipo ModernBERT desarrollado por Linkup Research (Linkup-Platform) para recuperación de información léxica dispersa (sparse retrieval). Se trata de un checkpoint de preentrenamiento contrastivo no supervisado (CPT) construido sobre la columna vertebral Racine, un encoder de 150 millones de parámetros entrenado desde cero con normalización de texto BM25, y pensado como punto de partida para realizar ajuste fino posterior.

El modelo resuelve el problema de la recuperación léxica eficiente: genera representaciones dispersas compatibles con esquemas tipo SPLADE, con vocabulario expandido y pesos normalizados según estadísticas BM25. Su relevancia radica en que ofrece una alternativa entrenada desde cero a los codificadores BPE estándar, con una codificación aproximadamente dos veces más rápida según el autor, y licencia Apache 2.0, lo que facilita su uso comercial y su adaptación a dominios concretos.

El checkpoint corresponde a la fase de preentrenamiento contrastivo, no a un modelo final de recuperación afinado para una tarea específica: el autor lo describe explícitamente como "ready to be fine-tuned as you wish".

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | ModernBERT (encoder transformer), con cabeza de representación dispersa tipo SPLADE |
| Parámetros totales | 149.707.140 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible |
| Idiomas soportados | inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo de 0,6 GB) |
| Librería | sentence-transformers |
| Pipeline | feature-extraction |
| Modelo base | Linkup-Platform/linkup-racine-base |
| Dataset de entrenamiento | lightonai/embeddings-pre-training-curated |
| Código personalizado | sí (custom_code, bm25-normalization) |
| Compatibilidad | text-embeddings-inference, endpoints_compatible |

## Arquitectura y entrenamiento
El modelo se basa en ModernBERT, un encoder transformer con atención optimizada para secuencias largas y eficiencia de cómputo. Sobre esa columna vertebral, el autor añade una cabeza de representación dispersa que produce vectores léxicos compatibles con SPLADE, con normalización BM25 aplicada al texto de entrada. El backbone Racine se entrenó desde cero con esta normalización BM25, lo que según el autor reduce el coste de codificación frente a encoders BPE convencionales (aproximadamente 2× más rápido).

El entrenamiento de este checkpoint es de preentrenamiento contrastivo no supervisado (CPT) sobre el dataset lightonai/embeddings-pre-training-curated. No se detalla en la información disponible el número de tokens, la composición del dataset ni si se aplicaron fases de RLHF o DPO (en un modelo de recuperación no sería el mecanismo habitual). Tampoco se especifican innovaciones adicionales como decodificación especulativa o atención lineal más allá de las propias de ModernBERT.

## Capacidades
- Generación de representaciones dispersas (sparse embeddings) para recuperación léxica, compatibles con esquemas SPLADE.
- Expansión de términos mediante pesos aprendidos sobre el vocabulario, con normalización BM25.
- Extracción de características (feature-extraction) mediante sentence-transformers.
- Codificación eficiente de documentos y consultas en inglés, con velocidad superior a encoders BPE estándar según el autor.
- Punto de partida para ajuste fino supervisado en tareas de recuperación (el checkpoint es de preentrenamiento, no de recuperación final).
- Compatibilidad con Text Embeddings Inference y endpoints estándar del Hub.
- No dispone de generación de texto, razonamiento, código, matemáticas, visión, tool calling ni capacidades de agente: es un modelo de recuperación, no un LLM generativo.
- Soporte multilingüe: no; únicamente inglés.

## Casos de uso
- Búsqueda documental léxica en inglés: el modelo genera representaciones dispersas que se indexan en motores como OpenSearch o Lucene, permitiendo recuperación con expansión de términos y pesos BM25 normalizados, más rápida que con encoders BPE convencionales.
- Ajuste fino para dominios verticales: al ser un checkpoint de preentrenamiento contrastivo, equipos de búsqueda pueden afinarlo con pares consulta-documento propios (por ejemplo, catálogos legales o técnicos) para obtener un retriever SPLADE específico.
- Reranking y primera etapa de pipelines RAG: las representaciones dispersas sirven como etapa de recuperación inicial de bajo coste antes de un reranker denso o un LLM, reduciendo el número de candidatos a evaluar.
- Indexación de grandes corpus con requisitos de latencia: la codificación 2× más rápida que un encoder BPE estándar (según el autor) lo hace adecuado para procesar colecciones masivas en pipelines de ingesta.
- Búsqueda empresarial interna: integración en sistemas de búsqueda sobre documentación interna en inglés, aprovechando la licencia Apache 2.0 para despliegue comercial sin restricciones.
- Investigación en recuperación dispersa: como baseline reproducible de preentrenamiento contrastivo con normalización BM25 para comparar estrategias de ajuste fino o de expansión de vocabulario.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: al tratarse de un encoder de 150M de parámetros, la inferencia en fp16 requiere aproximadamente 0,3-0,5 GB de VRAM para los pesos, más memoria para activaciones según la longitud de secuencia (no disponible el dato exacto).
- GPU recomendadas: cualquier GPU con al menos 4-8 GB de VRAM es suficiente; modelos como RTX 3060, RTX 4090, A100 o H100 pueden ejecutarlo, aunque las GPU de gama alta no son necesarias.
- Cabe en GPU de consumo: sí, en prácticamente cualquier GPU consumer moderna (RTX 20/30/40, incluso integradas con suficiente memoria).
- Opciones de despliegue: sentence-transformers, Text Embeddings Inference (TEI), y servidores compatibles con endpoints del Hub; no se indica soporte explícito de llama.cpp, Ollama o vLLM en la información disponible.
- Latencia y throughput estimados: no disponibles; el autor afirma una codificación aproximadamente 2× más rápida que encoders BPE estándar, sin cifras concretas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tipo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Linkup-racine-sparse-pretrain | 150M | no disponible | Sparse (SPLADE) sobre ModernBERT | Apache 2.0 | Hugging Face |
| SPLADE (naver/splade-cocondenser-ensembledistil) | ~110M | 512 tokens (típico) | Sparse (SPLADE) sobre BERT | MIT (según repositorio) | Hugging Face |
| BGE-M3 (sparse) | ~568M | 8192 tokens | Híbrido denso+sparse | MIT | Hugging Face |
| ModernBERT-base | ~149M | 8192 tokens | Encoder denso | Apache 2.0 | Hugging Face |

Nota: los datos de los modelos comparables provienen de conocimiento general y no de la información proporcionada en esta búsqueda; verificar antes de usarlos en producción.

## Limitaciones y advertencias
- Es un checkpoint de preentrenamiento contrastivo, no un modelo de recuperación afinado: su rendimiento en tareas finales depende del ajuste fino posterior.
- Solo soporta inglés; no es adecuado para consultas o corpus en otros idiomas.
- La longitud de contexto no está documentada en la información disponible, lo que impide planificar el truncado de documentos largos.
- Requiere código personalizado (custom_code) y lógica de normalización BM25; no es un modelo estándar de sentence-transformers sin dependencias adicionales.
- Riesgo de alucinación no aplica en el sentido generativo, pero sí existe riesgo de expansión de términos excesiva o no deseada en representaciones dispersas, que puede introducir falsos positivos en la recuperación.
- Sesgos: no se documentan sesgos conocidos en la información disponible; al entrenarse sobre un dataset curado en inglés, puede heredar sesgos de ese corpus.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las obligaciones de atribución y el estado del código personalizado asociado.
- El modelo tiene 0 descargas y 2 likes en el momento de la consulta, lo que indica una validación comunitaria muy limitada.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/Linkup-Platform/linkup-racine-sparse-pretrain
- Modelo base: https://huggingface.co/Linkup-Platform/linkup-racine-base
- Dataset de entrenamiento: https://huggingface.co/datasets/lightonai/embeddings-pre-training-curated
- Paper (arXiv): https://arxiv.org/abs/2612.31336
- Web de Linkup: https://www.linkup.so/
- LinkedIn de Linkup: https://www.linkedin.com/company/linkup-platform/
- X (Twitter) de Linkup: https://x.com/Linkup_platform
