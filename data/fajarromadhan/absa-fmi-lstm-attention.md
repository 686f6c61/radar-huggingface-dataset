# fajarromadhan/absa-fmi-lstm-attention

## Resumen

ABSA-FMI (Aspect-Based Sentiment Analysis Fashion Marketplace Indonesia) es un modelo de clasificación de texto desarrollado por Fajar Romadhan y coautores, publicado en IEEE ICVEE 2026. Resuelve un problema concreto: el análisis de sentimiento a nivel de aspecto sobre reseñas de moda en indonesio procedentes de marketplaces como Shopee. A diferencia de un clasificador de sentimiento global, el modelo emite simultáneamente la polaridad para seis aspectos de producto (calidad, material, talla, diseño, color y comodidad), cada uno con tres clases posibles.

Técnicamente no es un transformer: se trata de una red LSTM unidireccional multi-salida con mecanismo de atención aditiva y embeddings Word2Vec preentrenados de 200 dimensiones, implementada en Keras. El vocabulario es de 3829 tokens y la longitud máxima de secuencia es de 47 tokens, lo que refleja el dominio acotado de reseñas cortas de comercio electrónico.

Su relevancia radica en que aborda el desbalance extremo de clases (los aspectos negativos son infrecuentes) mediante focal loss, ponderación balanceada de clases y aumento de datos por sinónimos dirigido, logrando un macro-F1 de 0,7568 frente al 0,2734 de la línea base de clase mayoritaria. Es un modelo pequeño, ligero y desplegable en CPU, pensado para producción de bajo coste en el nicho del NLP indonesio de comercio electrónico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LSTM unidireccional multi-salida con atención aditiva (Keras) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 47 tokens (max_len de entrada) |
| Tipos de cuantizacion | no disponible (pesos Keras nativos en float) |
| Idiomas soportados | indonesio (id) |
| Licencia | MIT |
| Formato de pesos | Keras nativo (`.keras`), tokenizer en pickle, configuracion en JSON |

## Arquitectura y entrenamiento

El modelo es una red LSTM unidireccional con una cabeza de clasificación dedicada de 64 unidades para el aspecto "calidad" y cabezas compartidas para el resto de aspectos, sobre embeddings Word2Vec de 200 dimensiones preentrenados. Incorpora un mecanismo de atención aditiva que pondera las representaciones ocultas de la secuencia antes de la clasificación. El vocabulario es de 3829 tokens y la entrada se trunca o rellena a 47 tokens. El preprocesamiento incluye stemming con Sastrawi, con una caché precalculada (`stem_cache_absa.pkl`) para acelerar la inferencia.

El entrenamiento emplea focal loss y ponderación balanceada de clases para compensar la baja prevalencia de sentimiento negativo (aproximadamente el 2,51 % de los casos), junto con aumento de datos por sinónimos dirigido a los aspectos. No se especifica en la información disponible el número de tokens de entrenamiento ni la composición exacta del dataset, aunque el conjunto de test contiene 1232 ejemplos. No se menciona el uso de RLHF ni DPO, algo esperable en un modelo discriminativo de este tipo.

## Capacidades

- Clasificación multi-salida de sentimiento para seis aspectos de producto: calidad, material, talla, diseño, color y comodidad.
- Cada aspecto devuelve tres clases: no evaluado (0), positivo (1) y negativo (2).
- Procesamiento de reseñas cortas de comercio electrónico en indonesio, con normalización y stemming mediante Sastrawi.
- Detección de menciones de aspecto ausentes o sin contenido evaluativo (clase "no evaluado").
- Manejo de desbalance de clases gracias al entrenamiento con focal loss y ponderación balanceada.
- No soporta tool calling ni function calling.
- No soporta razonamiento multi-paso ni comportamiento de agente.
- No tiene capacidades de visión, audio ni modo de razonamiento extendido.
- Monolingüe: únicamente indonesio.

## Casos de uso

- Monitorización de reseñas en marketplaces de moda: el modelo procesa cada reseña de Shopee o plataformas similares y desglosa la opinión por aspecto, permitiendo a los vendedores identificar si las quejas se concentran en talla, material o comodidad. Su ventana de 47 tokens encaja con la longitud típica de estas reseñas.
- Cuadros de mando de calidad de producto: agregando las salidas por aspecto a lo largo de miles de reseñas se obtienen métricas de satisfacción por dimensión que orientan decisiones de catálogo y proveedores.
- Priorización de atención al cliente: la detección fiable de sentimiento negativo en aspectos concretos (por ejemplo, material con F1 negativo de 0,6207) permite enrutar automáticamente las reseñas más críticas a equipos de soporte.
- Análisis competitivo de marcas: comparar la distribución de sentimiento por aspecto entre productos o vendedores competidores dentro de una misma categoría de moda.
- Investigación académica en NLP indonesio: el modelo y el corpus anotado publicados sirven como línea base reproducible para experimentos de ABSA en lenguas de bajos recursos.
- Despliegue ligero en producción: al ser un modelo Keras pequeño con tokenizer y caché de stemming, puede servirse mediante FastAPI en CPU sin GPU, como demuestra el Space de inferencia del autor, con coste operativo mínimo.
- Filtrado de reseñas para moderación: la clase "no evaluado" ayuda a descartar reseñas sin contenido evaluativo antes de pasarlas a análisis posteriores o a sistemas de reputación.

## Benchmarks y rendimiento

Resultados sobre el conjunto de test (N = 1232), según la model card:

| Metrica | Valor |
|---|---|
| Accuracy | 0,9298 |
| Weighted F1 | 0,9286 |
| Macro-F1 | 0,7568 (línea base de clase mayoritaria: 0,2734) |
| F1 medio clase negativa | 0,4441 |
| AUC-ROC medio | 0,9036 (positivo 0,9638 / negativo 0,8433) |
| PR-AUC medio clase negativa | 0,4239 (19,6× sobre prevalencia del 2,51 %) |

Desglose por aspecto:

| Aspecto | Accuracy | Macro-F1 | Weighted F1 | F1 negativo | AUC pos | AUC neg | PR-AUC neg |
|---|---:|---:|---:|---:|---:|---:|---:|
| Calidad | 0,9196 | 0,7184 | 0,9180 | 0,3750 | 0,9683 | 0,7783 | 0,2905 |
| Material | 0,9334 | 0,8277 | 0,9322 | 0,6207 | 0,9717 | 0,9106 | 0,6337 |
| Talla | 0,9286 | 0,7203 | 0,9297 | 0,4364 | 0,9356 | 0,8772 | 0,4889 |
| Diseño | 0,9075 | 0,7453 | 0,9045 | 0,4444 | 0,9562 | 0,8178 | 0,3569 |
| Color | 0,9554 | 0,8249 | 0,9553 | 0,5484 | 0,9830 | 0,9383 | 0,5830 |
| Comodidad | 0,9343 | 0,7044 | 0,9321 | 0,2400 | 0,9681 | 0,7379 | 0,1902 |
| Media | 0,9298 | 0,7568 | 0,9286 | 0,4441 | 0,9638 | 0,8433 | 0,4239 |

## Requisitos de hardware

- VRAM estimada: inferior a 1 GB; el modelo es una LSTM pequeña con vocabulario de 3829 tokens y secuencias de 47 tokens, por lo que cabe holgadamente en cualquier GPU consumer e incluso en CPU.
- GPU recomendadas: no requiere GPU dedicada; funciona en CPU. Cualquier GPU consumer (GTX 1650, RTX 3060, RTX 4090) sirve para servir múltiples peticiones concurrentes.
- Cabe en cualquier GPU consumer y en entornos sin GPU.
- Opciones de despliegue: Keras/TensorFlow nativo, servidor FastAPI (como el Space del autor), contenedores Docker ligeros. No aplica vLLM, llama.cpp ni Ollama, al no ser un modelo generativo de pesos GGUF.
- Latencia y throughput: no se publican cifras concretas; por el tamaño del modelo y la caché de stemming precalculada, se espera latencia de milisegundos por reseña en CPU.

## Comparativa con modelos similares

No se dispone de datos de benchmarks de modelos comparables en la información proporcionada. Como referencia cualitativa, este modelo se sitúa en la categoría de clasificadores ABSA específicos de dominio, frente a alternativas como modelos transformer multilingües ajustados (XLM-R, mBERT) o LLMs generativos con prompting, que ofrecen mayor generalidad pero mayor coste computacional y latencia. No se han publicado comparaciones directas en la información disponible.

## Limitaciones y advertencias

- Dominio muy restringido: entrenado exclusivamente con reseñas de moda en indonesio de Shopee; el rendimiento fuera de ese dominio o plataforma no está garantizado.
- Ventana de contexto de solo 47 tokens: reseñas largas se truncan, lo que puede perder menciones de aspecto.
- Rendimiento desigual en la clase negativa: el F1 negativo de comodidad es solo 0,2400 y el de calidad 0,3750, por lo que la detección de quejas en esos aspectos es poco fiable.
- El macro-F1 de 0,7568 indica margen de mejora frente al accuracy de 0,9298, reflejo del desbalance de clases.
- Sesgos potenciales derivados del corpus de una única plataforma y categoría; no se documentan análisis de sesgo demográfico o geográfico.
- Riesgo de falsos negativos en sentimiento negativo, relevante si se usa para alertas críticas de atención al cliente.
- Licencia MIT: permite uso comercial y modificación con atribución, sin restricciones adicionales conocidas.
- Al ser un modelo discriminativo, no genera texto; no debe emplearse para tareas generativas.
- La fecha de creación del repositorio (2026) y la publicación asociada deben verificarse contra la fuente original antes de citarlas en producción.

## Enlaces

- Hugging Face: https://huggingface.co/fajarromadhan/absa-fmi-lstm-attention
- Paper IEEE Xplore: https://ieeexplore.ieee.org/document/11766515
- Repositorio GitHub: https://github.com/fajar-romadhan/Indonesia-Fashion-ABSA
- Dataset en Kaggle: https://www.kaggle.com/datasets/jareedhnnn/shopee-fashion-reviews-indonesian
- Space de inferencia (backend): https://huggingface.co/spaces/fajarromadhan/absa-lstm-backend
- Demo en vivo (Vercel): https://absa-lstm-project.vercel.app/
