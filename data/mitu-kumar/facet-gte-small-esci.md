# Mitu-kumar/facet-gte-small-esci

## Resumen

facet-gte-small-esci es un modelo de embeddings de frases (sentence-transformers) obtenido al afinar thenlper/gte-small sobre el subconjunto estadounidense del dataset Shopping Queries (ESCI) de Amazon. Lo publica el usuario Mitu-kumar en Hugging Face bajo licencia MIT. Su propósito es la búsqueda de productos en comercio electrónico: convierte consultas y descripciones de producto en vectores de 384 dimensiones comparables por similitud coseno.

El modelo parte de una arquitectura BERT con 33,36 millones de parámetros y un límite de entrada de 96 tokens, lo que lo sitúa en la gama ligera de encoders para recuperación densa. El ajuste fino se realizó con 137.988 pares (consulta, producto exacto), negativos en lote y un negativo duro por consulta extraído de productos que evaluadores humanos consideraron irrelevantes o solo complementarios.

Es relevante porque demuestra que un encoder pequeño, entrenable y desplegable en CPU, puede mejorar la recuperación sobre gte-small original en un dominio concreto (búsqueda de productos en inglés) y aportar ganancias medibles dentro de una tubería completa de búsqueda con fusión BM25, LambdaMART y cross-encoder.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT (encoder transformer, base thenlper/gte-small) |
| Parametros totales | 33.360.000 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 96 tokens de entrada |
| Tipos de cuantizacion | no disponible (pesos safetensors en fp32; cuantizaciones derivadas no publicadas) |
| Idiomas soportados | inglés (en) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un encoder BERT de 33,36 millones de parámetros heredado de thenlper/gte-small, con salida de embeddings de 384 dimensiones y ventana máxima de 96 tokens. No emplea arquitecturas MoE ni mecanismos de atención lineal; es un transformer estándar orientado a similitud semántica.

El ajuste fino utilizó 137.988 pares (consulta, producto exacto) del subconjunto estadounidense del dataset ESCI de Amazon, con negativos en lote (in-batch negatives) y un negativo duro por consulta seleccionado entre productos que los anotadores humanos marcaron como irrelevantes o solo complementarios. Las consultas empleadas para el ajuste de hiperparámetros, para el ranker posterior y para el conjunto de test se excluyeron del entrenamiento, evitando fuga de datos. No se documenta el uso de RLHF, DPO ni otras técnicas de alineación, algo esperable en un modelo de embeddings.

## Capacidades

- Generación de embeddings de 384 dimensiones para similitud semántica entre consultas y productos.
- Recuperación densa (dense retrieval) en catálogos de comercio electrónico en inglés.
- Codificación de consultas cortas y descripciones de producto dentro de un límite de 96 tokens.
- Integración con la librería sentence-transformers y con text-embeddings-inference (endpoints compatibles).
- Uso como encoder dentro de tuberías de búsqueda más amplias (fusión con BM25, reranking con LambdaMART o cross-encoder).
- No dispone de tool calling, modo de razonamiento, capacidades de agente, visión ni audio: es exclusivamente un modelo de embeddings.

## Casos de uso

- Búsqueda semántica en catálogos de producto: indexar descripciones de producto como vectores de 384 dimensiones y recuperar los más similares a la consulta del usuario mediante similitud coseno, con la ventaja de captar paráfrasis que BM25 no cubre.
- Recuperación previa a un reranker: usar el modelo como primera etapa de recuperación (por ejemplo, top-100) y pasar los candidatos a un cross-encoder o a LambdaMART para el ranking final, tal como se evaluó en la tubería del autor.
- Fusión híbrida con búsqueda léxica: combinar las puntuaciones del encoder con BM25 para compensar los casos en que la coincidencia exacta de términos (números de modelo, SKU) es decisiva.
- Deduplicación y agrupación de fichas de producto: calcular similitud entre descripciones para detectar listados duplicados o variantes del mismo artículo.
- Recomendación de productos complementarios: aprovechar que el ajuste incluyó negativos "complementarios" para distinguir productos relacionados pero no equivalentes, útil en secciones de "productos similares".
- Clasificación de relevancia consulta-producto: usar la similitud coseno como característica adicional en un modelo de ranking supervisado.
- Búsqueda en catálogos pequeños en CPU: al tener 33 millones de parámetros y 384 dimensiones, permite desplegar búsqueda vectorial en infraestructura sin GPU para volúmenes moderados.

## Benchmarks y rendimiento

Resultados publicados por el autor en la model card. Recuperación sobre 1.000 consultas de ajuste y 291.136 productos (los productos sin juicio humano cuentan como irrelevantes):

| Modelo | nDCG@10 | Exact-match recall@100 |
|---|---|---|
| gte-small | 0,386 | 0,653 |
| facet-gte-small-esci | 0,396 | 0,669 |

En una tubería completa de búsqueda (fusión BM25, LambdaMART, cross-encoder) sobre 8.956 consultas reservadas y 247.190 productos, el nDCG@10 es 0,459 frente a 0,431 usando all-MiniLM-L6-v2 como encoder.

No se han publicado resultados de benchmarks generales (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32 (33,36 millones de parámetros, unos 133 MB de pesos); en fp16 alrededor de 70 MB.
- GPU recomendadas: cualquier GPU con al menos 1 GB de VRAM; funciona sin problemas en RTX 3060, RTX 4090, A100 o H100, aunque el modelo está sobredimensionado para estas últimas.
- Cabe en GPU de consumo: sí, en cualquier GPU consumer moderna e incluso en iGPU; también es viable en CPU.
- Opciones de despliegue: sentence-transformers, text-embeddings-inference (el repo incluye la etiqueta endpoints_compatible), FastAPI con ONNX Runtime o TorchScript; no se documentan conversiones a GGUF ni soporte en llama.cpp u Ollama.
- Latencia y throughput estimados: no disponibles en la información proporcionada. Por tamaño (33 millones de parámetros y 96 tokens de entrada), se espera latencia de milisegundos por lote en GPU y de decenas de milisegundos en CPU, pero son estimaciones no verificadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Dimension embedding | Licencia | Rendimiento en la evaluación del autor |
|---|---|---|---|---|---|
| facet-gte-small-esci | 33,36 M | 96 tokens | 384 | MIT | nDCG@10 0,396 (retrieval); 0,459 en tubería completa |
| thenlper/gte-small | 33,36 M | 512 tokens (modelo base) | 384 | MIT | nDCG@10 0,386 (retrieval) |
| all-MiniLM-L6-v2 | ~22,7 M | 256 tokens | 384 | Apache 2.0 | nDCG@10 0,431 en tubería completa (frente a 0,459 del modelo) |

La comparación se limita a los datos publicados por el autor; no hay resultados de terceros ni evaluaciones en benchmarks estándar de MTEB en la información disponible.

## Limitaciones y advertencias

- Entrenado y medido exclusivamente con consultas de compra en inglés; el rendimiento en otros idiomas, incluido el español, no está evaluado y previsiblemente será pobre.
- Límite de 96 tokens de entrada: las descripciones de producto largas se truncan, lo que puede perder información relevante.
- Riesgo de alucinación no aplica en el sentido generativo, pero sí existe riesgo de falsos positivos en recuperación cuando productos distintos comparten vocabulario.
- El ajuste se hizo sobre un único dataset (ESCI, Amazon EE. UU.); puede no generalizar a otros catálogos, dominios o distribuciones de consultas.
- Las métricas publicadas (nDCG@10 0,396 frente a 0,386) muestran una mejora modesta en recuperación aislada; la ganancia principal aparece dentro de la tubería completa.
- Licencia MIT: permite uso comercial sin restricciones significativas, pero el dataset base ESCI es Apache 2.0 y conviene conservar las atribuciones.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de uso en producción ni validación independiente.
- No se han publicado cuantizaciones optimizadas ni soporte para motores de inferencia distintos de sentence-transformers y text-embeddings-inference.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Mitu-kumar/facet-gte-small-esci
- Modelo base: https://huggingface.co/thenlper/gte-small
- Dataset ESCI (Amazon Shopping Queries): https://github.com/amazon-science/esci-data
