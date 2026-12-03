# lik93/cjk-en-semantic-highlighter-mmbert-small

## Resumen

El semantic sentence highlighter de lik93 es un modelo de extracción de frases (feature-extraction) construido sobre el encoder ModernBERT `jhu-clsp/mmBERT-small` (140,5 millones de parámetros). Su tarea es, dada una consulta y un documento, marcar qué frases del documento responden a esa consulta, con la misma interfaz de entrada/salida que `opensearch-semantic-highlighter-v1` del proyecto OpenSearch. La novedad es que está entrenado específicamente para japonés y chino (simplificado y tradicional), además de inglés, cubriendo un hueco que el modelo v1 de OpenSearch no resuelve.

El modelo resuelve el problema del resaltado semántico en buscadores sobre idiomas CJK, donde el modelo original de OpenSearch rinde muy por debajo de lo aceptable (F1 de 0,14-0,16 en japonés y chino simplificado, y 0,07 en chino tradicional) porque su divisor de frases no reconoce la puntuación CJK y porque ML Commons no segmenta correctamente los tokens en idiomas sin espacios. Este modelo alcanza F1 de 0,921 en japonés (JSQuAD), 0,939 en chino simplificado (CMRC 2018) y 0,924 en chino tradicional (DRCD).

Es relevante ahora porque encaja directamente en el ecosistema OpenSearch ML Commons como modelo de tipo `sentence_highlighting`, aunque su estado es experimental: requiere dos parches no fusionados en ML Commons para funcionar correctamente dentro de OpenSearch. En inglés, su soporte es un respaldo y no supera a v1 fuera del dominio de entrenamiento (F1 0,652 frente a 0,753 en Natural Questions).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder ModernBERT (base `jhu-clsp/mmBERT-small`) con cabeza de mean-pooling por frase y capa lineal de 2 clases |
| Parametros totales | 140.493.696 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Ventanas de 512 tokens con stride 128 (valores por defecto de ML Commons) |
| Tipos de cuantizacion | No disponible (el autor no documenta cuantizaciones; se distribuye en safetensors y TorchScript) |
| Idiomas soportados | Japones, chino (simplificado y tradicional), ingles |
| Licencia | CC BY-SA 4.0 |
| Formato de pesos | Safetensors (libreria transformers) y TorchScript (zip para OpenSearch ML Commons) |

## Arquitectura y entrenamiento

El modelo es un encoder ModernBERT de 140 millones de parámetros (`jhu-clsp/mmBERT-small`) al que se le añade una cabeza de clasificación por frase: se aplica mean-pooling sobre los tokens de cada frase y una capa lineal de dos clases que decide si la frase responde a la consulta. Los tokens se asignan a frases por desplazamiento de caracteres (character offset), lo que permite manejar correctamente japonés y chino, idiomas sin espacios entre palabras. Una frase se marca cuando su probabilidad es al menos 0,5; a diferencia de v1, no hay regla de respaldo que marque siempre la frase superior, porque el autor comprobó que bajaba el F1 en todos los idiomas probados. La inferencia se hace en ventanas de 512 tokens con stride 128, y cada ventana decide sobre sus propias frases; los resaltados se combinan después.

Los datos de entrenamiento son JSQuAD (JGLUE), CMRC 2018, DRCD y 30.000 preguntas de entrenamiento de SQuAD v1.1. Una frase es positiva cuando solapa con una respuesta anotada; se añaden párrafos vecinos como distractores y las frases vecinas que contienen la cadena de respuesta se tratan como casos adicionales. La model card no detalla el número total de tokens de entrenamiento ni si hubo RLHF o DPO; al ser un modelo de extracción de frases, el ajuste es supervisado sobre etiquetas de solapamiento, no un ajuste por preferencias.

## Capacidades

- Resaltado semántico de frases: dada una consulta y un documento, devuelve las frases que responden a la consulta.
- Extracción de respuestas a nivel de frase en japonés, chino simplificado, chino tradicional e inglés.
- Manejo de idiomas sin espacios (japonés y chino) mediante mapeo de tokens a frases por desplazamiento de caracteres.
- Inferencia por ventanas deslizantes de 512 tokens con stride 128, con combinación de decisiones entre ventanas.
- Integración con OpenSearch ML Commons como modelo de tipo `sentence_highlighting` (con los parches requeridos).
- Uso en Python mediante el wrapper `highlighter.py` incluido en el repositorio.
- Exportación a TorchScript (PyTorch 2.5.1, la versión de libtorch que carga ML Commons).
- No soporta tool calling, agentes, visión, audio ni modo de razonamiento; es un modelo discriminativo de clasificación por frase.

## Casos de uso

- Búsqueda empresarial en japonés: en un índice OpenSearch con documentos japoneses, el modelo marca las frases que responden a la consulta del usuario, aprovechando su F1 de 0,921 en JSQuAD frente al 0,281 de v1.
- Búsqueda en chino simplificado y tradicional: para corpus de CMRC 2018 y DRCD, el modelo ofrece F1 de 0,939 y 0,924 respectivamente, lo que lo hace adecuado para portales de documentación y bases de conocimiento en chino.
- Resumen extractivo de respuestas: dado un documento largo, el modelo selecciona las frases relevantes para una pregunta, útil en asistentes de lectura o sistemas de preguntas y respuestas sobre manuales.
- Atención al cliente multilingüe: en un pipeline de soporte con documentación en japonés, chino e inglés, el modelo identifica la frase exacta de la política o del manual que responde a la consulta del cliente.
- Enriquecimiento de resultados de búsqueda: integrado en OpenSearch ML Commons, permite mostrar fragmentos resaltados en los resultados de búsqueda sin necesidad de un LLM generativo, con menor coste computacional.
- Evaluación de calidad de bases documentales: el modelo puede usarse para comprobar qué frases de un documento responden a preguntas de referencia, como herramienta de auditoría de contenido.
- Procesamiento por lotes en pipelines de datos: al ser un encoder de 140 millones de parámetros, se puede ejecutar en CPU o GPU modestas para preprocesar grandes volúmenes de documentos CJK.

## Benchmarks y rendimiento

Resultados de precisión, recall y F1 a nivel de frase sobre conjuntos de test retenidos, con documentos ampliados con párrafos vecinos (unos 5 párrafos) y ejecución con ventanas de 512 tokens y stride 128, igual que ML Commons.

| F1 | Japones (JSQuAD) | Chino simplificado (CMRC 2018) | Chino tradicional (DRCD) | Ingles (SQuAD) | Ingles fuera de dominio (Natural Questions) |
|---|---|---|---|---|---|
| opensearch-semantic-highlighter-v1 | 0,281 | 0,311 | 0,170 | 0,701 | **0,753** |
| este modelo | **0,921** | **0,939** | **0,924** | **0,872** | 0,652 |

Tamaños de test: 4.048 / 3.219 / 3.493 / 7.102 / 3.000 preguntas. Los conjuntos de japonés, chino y SQuAD provienen de los mismos datasets que los datos de entrenamiento (preguntas distintas; los artículos de test de SQuAD no están en entrenamiento). Natural Questions no fue visto por ninguno de los dos modelos y usa consultas reales de búsqueda sobre párrafos de Wikipedia. En Natural Questions, v1 también gana en ranking (frase superior correcta 0,80 frente a 0,71); con la regla de respaldo de v1, este modelo llega a 0,680, todavía por debajo. El autor advierte que la columna de SQuAD favorece a este modelo porque los datos de entrenamiento en inglés de v1 (MultiSpanQA, MASH-QA) no incluyen SQuAD, por lo que la comparación justa en inglés es Natural Questions.

## Requisitos de hardware

- VRAM estimada para inferencia: al tratarse de un encoder de 140 millones de parámetros, la inferencia en fp32 requiere aproximadamente 0,6 GB de pesos; en fp16 alrededor de 0,3 GB. Con activaciones y ventanas de 512 tokens, el consumo total es de pocos GB.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; una RTX 4090 o RTX 3090 sobran para el modelo. En entornos de servidor, A100 o H100 no son necesarias para este tamaño.
- Cabe en GPU consumer: sí, en cualquier GPU con al menos 2-4 GB de VRAM, e incluso en CPU para volúmenes moderados.
- Opciones de despliegue: OpenSearch ML Commons (formato TorchScript), Python con transformers y el wrapper `highlighter.py`, y text-embeddings-inference (el tag `text-embeddings-inference` aparece en el repositorio). No se documenta soporte nativo para vLLM, llama.cpp ni Ollama, que están orientados a modelos generativos.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | F1 japones (JSQuAD) | F1 chino simplificado (CMRC) | F1 ingles fuera de dominio (NQ) | Licencia |
|---|---|---|---|---|---|---|---|
| lik93/cjk-en-semantic-highlighter-mmbert-small | 140M | 512 tokens (ventanas) | ja, zh, en | 0,921 | 0,939 | 0,652 | CC BY-SA 4.0 |
| opensearch-semantic-highlighter-v1 | No disponible | 512 tokens (ventanas) | en (principal) | 0,281 | 0,311 | 0,753 | No disponible en la informacion |
| jhu-clsp/mmBERT-small (modelo base) | 140M | No disponible | Multilingue | No aplica (no es highlighter) | No aplica | No aplica | No disponible en la informacion |

El modelo base `jhu-clsp/mmBERT-small` no es un highlighter, por lo que no compite directamente; se incluye como referencia de arquitectura. La comparación principal es con `opensearch-semantic-highlighter-v1`: este modelo gana claramente en japonés y chino, y pierde en inglés fuera de dominio.

## Limitaciones y advertencias

- Estado experimental: para funcionar dentro de OpenSearch requiere dos correcciones de ML Commons que no están fusionadas (mapeo de tokens a frases por desplazamiento de caracteres y división de frases tras `。`, `！` y `？`). Sin ellas, los tokens se agrupan en frases incorrectas y los tokens de la pregunta se cuentan como parte del documento.
- El soporte de inglés es un respaldo, no un sustituto de v1: en Natural Questions, v1 obtiene F1 0,753 frente a 0,652 de este modelo.
- Riesgo de alucinación no aplica en el sentido generativo, pero sí hay riesgo de falsos positivos y falsos negativos en la clasificación de frases; el umbral fijo de 0,5 puede no ser óptimo para todos los dominios.
- Sesgos conocidos: no se documentan en la model card; al entrenarse con JSQuAD, CMRC, DRCD y SQuAD, puede heredar sesgos de esos corpus.
- Limitaciones de contexto: la inferencia se hace en ventanas de 512 tokens con stride 128; documentos muy largos requieren combinar decisiones entre ventanas, lo que puede fragmentar respuestas que cruzan ventanas.
- Licencia CC BY-SA 4.0: permite uso comercial, pero exige atribución y compartir las obras derivadas bajo la misma licencia, lo que puede ser restrictivo para productos propietarios.
- No es un modelo generativo: no produce texto, solo etiqueta frases; no sirve para resúmenes abstractivos ni para responder preguntas sin un documento de contexto.
- No hay datos publicados sobre latencia, throughput ni cuantizaciones, lo que dificulta planificar despliegues a gran escala.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/lik93/cjk-en-semantic-highlighter-mmbert-small
- Modelo base: https://huggingface.co/jhu-clsp/mmBERT-small
- Modelo de referencia de OpenSearch: https://huggingface.co/opensearch-project/opensearch-semantic-highlighter-v1
- Repositorio del modelo (wrapper `highlighter.py` y TorchScript): https://huggingface.co/lik93/cjk-en-semantic-highlighter-mmbert-small/tree/main
- Descarga del TorchScript para OpenSearch: https://huggingface.co/lik93/cjk-en-semantic-highlighter-mmbert-small/resolve/main/cjk-en-semantic-highlighter-mmbert-small.zip
