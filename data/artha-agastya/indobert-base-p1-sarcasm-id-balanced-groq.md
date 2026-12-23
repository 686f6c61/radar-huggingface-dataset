# artha-agastya/indobert-base-p1-sarcasm-id-balanced-groq

## Resumen

El modelo `artha-agastya/indobert-base-p1-sarcasm-id-balanced-groq` es un clasificador binario de sarcasmo en indonesio obtenido mediante fine-tuning de `indobenchmark/indobert-base-p1` con una cabeza de clasificación de dos etiquetas inicializada desde cero. Lo desarrolla el usuario artha-agastya y se publica bajo licencia MIT en Hugging Face, con pipeline `text-classification` y soporte para la librería `transformers`.

El problema que aborda es la detección de sarcasmo en texto de redes sociales indonesias, un dominio con clases desbalanceadas y fuerte dependencia del registro lingüístico. La aportación principal es el uso de aumentación de datos sintéticos generada con Groq (`qwen/qwen3.8-27b`) para equilibrar la clase minoritaria en el conjunto de entrenamiento de Twitter, pasando de 1.878 filas originales a 2.816 filas (938 sintéticas deduplicadas, marcadas con `is_synthetic=True`).

Es relevante ahora porque documenta con detalle el compromiso entre recall y precisión al introducir datos sintéticos, y porque evalúa explícitamente el desplazamiento de dominio entre Twitter (in-domain) y Reddit (cross-domain), un escenario habitual en moderación de contenido y análisis de opinión multilingüe.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (IndoBERT Base P1, base de `indobenchmark/indobert-base-p1`) con cabeza de clasificación binaria inicializada desde cero |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos estándar de transformers; cuantizaciones GGUF/ONNX no publicadas) |
| Idiomas soportados | indonesio (`id`) |
| Licencia | MIT |
| Formato de pesos | pesos de `transformers` (safetensors/PyTorch; no se especifica en la información disponible) |
| Numero de etiquetas | 2 (sarcasmo / no sarcasmo) |
| Datasets de entrenamiento | `w11wo/twitter_indonesia_sarcastic`, `w11wo/reddit_indonesia_sarcastic` |
| Metricas declaradas | F1, precision, recall, ROC-AUC |

## Arquitectura y entrenamiento

La arquitectura es un encoder tipo BERT (IndoBERT Base P1) con una cabeza de clasificación de dos clases añadida desde cero. El entrenamiento se realizó sobre `twitter_train_balanced_groq.jsonl`, que combina 1.878 filas originales de Twitter con 938 filas sintéticas de sarcasmo deduplicadas generadas mediante Groq con el modelo `qwen/qwen3.8-27b`, reanudable a través de caché `.synth_only.jsonl`. Las filas sintéticas quedan etiquetadas con `is_synthetic=True` y su `source`. Los conjuntos de validación (`twitter_val.jsonl`) y de test (`twitter_test.jsonl`, `reddit_test.jsonl`) permanecen sin aumentación.

La receta de entrenamiento declarada es `lr=2e-5`, `batch_size=16`, `epochs=12` y `seed=42`, con los valores por defecto del `Trainer` verificables en `src/train_eval.py`. El repositorio incluye un `repro_manifest.json` con hashes SHA-256 del split balanceado, de validación y de test. El autor advierte de que la reproducibilidad es de pipeline (JSONL guardado más manifiesto), no byte a byte, porque las llamadas a la API del LLM generador no son deterministas. También se indica que la variante con augmentación de OpenAI `gpt-4o` (`balanced_gpt4o`) quedó bloqueada por cuota (`HTTP 429: You have no credits remaining`) y no forma parte de los pesos publicados.

## Capacidades

- Clasificación binaria de sarcasmo en texto indonesio (etiqueta positiva/negativa).
- Salida con probabilidad por clase, apta para umbralización y cálculo de ROC-AUC.
- Entrenado específicamente sobre registros de Twitter y evaluado también en Reddit.
- No dispone de generación de texto, razonamiento multi-paso, tool calling, function calling ni capacidades de agente.
- No dispone de visión, audio ni modo thinking.
- Soporte multilingüe limitado al indonesio; no se declaran otros idiomas.

## Casos de uso

- Moderación asistida de comentarios en redes sociales indonesias: el clasificador puede puntuar cada mensaje con una probabilidad de sarcasmo para priorizar revisiones humanas, aunque el autor recomienda no usarlo como moderación automática sin supervisión.
- Análisis de opinión y sentimiento en tuits: separar sarcasmo de sentimiento literal mejora la calidad de los agregados de polaridad en estudios de opinión pública.
- Investigación académica sobre augmentación sintética: el checkpoint sirve como referencia reproducible (con manifiesto SHA-256) para comparar el efecto de datos sintéticos en clases desbalanceadas.
- Ablaciones de desplazamiento de dominio: al incluir evaluación separada en `reddit_test.jsonl`, permite medir cuánto generaliza un modelo ajustado en Twitter a otro foro.
- Filtrado previo en pipelines de anotación: usar el score de sarcasmo para enrutar ejemplos ambiguos a anotadores humanos y reducir coste de etiquetado.
- Detección de ironía en encuestas abiertas o formularios: aplicar el modelo a respuestas de texto libre en indonesio para marcar posibles respuestas irónicas antes del análisis estadístico.

## Benchmarks y rendimiento

Resultados declarados en la model card, comparando el escenario `baseline` (1.878 filas de Twitter) con `balanced_groq` (2.816 filas, con 938 sintéticas):

| Escenario | Dominio | Filas de entrenamiento | Sarcasm F1 | Macro F1 | Sarcasm Precision | Sarcasm Recall | ROC-AUC |
|---|---|---:|---:|---:|---:|---:|---:|
| `baseline` | Twitter | 1.878 | 0.7097 | 0.8114 | 0.7719 | 0.6567 | 0.8894 |
| `baseline` | Reddit | 1.878 | 0.2765 | 0.5428 | 0.3446 | 0.2309 | 0.5698 |
| `balanced_groq` | Twitter | 2.816 | 0.7273 | 0.8116 | 0.6626 | 0.8060 | 0.9313 |
| `balanced_groq` | Reddit | 2.816 | 0.3186 | 0.4352 | 0.2326 | 0.5057 | 0.4965 |

Lectura de los datos: en Twitter, la augmentación eleva el recall de 0.6567 a 0.8060 y el ROC-AUC de 0.8894 a 0.9313, a costa de bajar la precisión de 0.7719 a 0.6626. En Reddit, el recall sube de 0.2309 a 0.5057, pero Macro F1 cae de 0.5428 a 0.4352 y ROC-AUC baja de 0.5698 a 0.4965 (por debajo de 0.50). El autor señala que el mejor epoch de validación del escenario `baseline` fue el 5.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; al tratarse de un encoder base, la inferencia en fp32 suele situarse en el rango de 1-2 GB, pero no hay dato confirmado en la ficha.
- GPU recomendadas: no disponible. No se especifican A100, H100 ni RTX 4090.
- Compatibilidad con GPU de consumo: no confirmada explícitamente; no se indica.
- Opciones de despliegue: la librería declarada es `transformers`, con pipeline `text-classification` y etiqueta `endpoints_compatible`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `artha-agastya/indobert-base-p1-sarcasm-id-balanced-groq` | no disponible (base IndoBERT) | no disponible | Clasificación binaria de sarcasmo en indonesio | MIT | Hugging Face |
| `indobenchmark/indobert-base-p1` (modelo base) | no disponible | no disponible | Encoder indonesio de propósito general | no disponible en la información | Hugging Face |
| `balanced` (escenario baseline de la propia model card) | mismo backbone | no disponible | Clasificación binaria de sarcasmo en indonesio | MIT | Mismo repositorio, sin checkpoint separado publicado |
| `balanced_gpt4o` (escenario descartado) | mismo backbone | no disponible | Clasificación binaria de sarcasmo en indonesio | no disponible (excluido) | No publicado: bloqueado por cuota HTTP 429 |

No se han identificado en la información proporcionada otros modelos comparables de detección de sarcasmo en indonesio con datos públicos de rendimiento.

## Limitaciones y advertencias

- Artefactos de augmentación sintética: las 938 filas generadas con Groq pueden introducir plantillas estilísticas, marcadores exagerados y ruido de etiqueta (falsos positivos en casos de ironía ambigua).
- Desplazamiento de dominio persistente: equilibrar las etiquetas de Twitter no resuelve el cambio de dominio hacia Reddit; en Reddit el ROC-AUC cae a 0.4965 y el Macro F1 a 0.4352.
- Sesgo del modelo profesor y sociolecto: las salidas reflejan los priors y los límites de seguridad de `qwen/qwen3.8-27b` y los registros urbanos de redes sociales indonesias.
- Riesgo de alucinación de etiqueta: al ser un clasificador, el error se manifiesta como falsos positivos o negativos, no como texto inventado; la precisión en Twitter baja a 0.6626 con la augmentación.
- Limitación de idioma: solo indonesio; no se declara cobertura de otros idiomas ni de variantes dialectales.
- Restricciones de licencia: MIT permite uso comercial, pero el autor restringe explícitamente el uso ético a investigación académica y ablaciones de augmentación, y desaconseja moderación automática, acoso o decisiones de alto riesgo sin supervisión humana.
- Reproducibilidad: los splits generados por LLM son reproducibles a nivel de pipeline mediante JSONL y hashes SHA-256, pero no byte a byte entre llamadas futuras a la API.
- Caveat de producción: el checkpoint publicado corresponde a `balanced_groq`, no a `balanced_gpt4o`; no debe citarse como resultado de augmentación con GPT-4o.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/artha-agastya/indobert-base-p1-sarcasm-id-balanced-groq
- Modelo base: https://huggingface.co/indobenchmark/indobert-base-p1
- Dataset de Twitter: https://huggingface.co/datasets/w11wo/twitter_indonesia_sarcastic
- Dataset de Reddit: https://huggingface.co/datasets/w11wo/reddit_indonesia_sarcastic
- No se han encontrado en la información proporcionada papers, blogs, repositorios de código ni demos adicionales.
