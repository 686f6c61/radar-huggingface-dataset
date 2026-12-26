# artha-agastya/indobert-base-p1-sarcasm-id-balanced-groq

## Resumen

IndoBERT Base P1 — Indonesian Sarcasm Detection (`balanced_groq`) es un modelo BERT fine-tuneado para clasificación binaria de sarcasmo en indonesio. Lo publica el usuario de Hugging Face `artha-agastya` como derivado de `indobenchmark/indobert-base-p1`, un encoder BERT de 12 capas y 124,4 millones de parámetros, al que se le ha añadido una cabeza de clasificación de dos etiquetas (`not_sarcastic` y `sarcastic`) inicializada desde cero.

La particularidad del modelo es su estrategia de aumento de datos: el conjunto de entrenamiento original de Twitter (1.878 filas) se equilibra hasta 2.816 filas añadiendo 938 ejemplos sintéticos de sarcasmo generados con `qwen/qwen3.8-27b` a través de Groq. El objetivo declarado es mejorar el recall de la clase minoritaria y la estabilidad de ranking (ROC-AUC) frente a la línea base no aumentada.

Es relevante ahora como ejemplo reproducible de aumento sintético para clasificación de texto en idiomas de bajos recursos: el autor documenta manifiesto de reproducibilidad con hashes SHA-256, mantiene las particiones de validación y test sin aumentar y compara explícitamente los efectos del aumento en dos dominios (Twitter y Reddit), incluida una degradación severa en el dominio cruzado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT (IndoBERT Base P1), encoder transformer de 12 capas con cabeza de clasificación secuencial de 2 etiquetas |
| Parametros totales | 124.442.882 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la model card; los ejemplos de inferencia usan `max_length=128` |
| Tipos de cuantizacion | no disponible (pesos en safetensors; no se documentan variantes GGUF ni cuantizadas) |
| Idiomas soportados | indonesio (`id`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería transformers) |
| Pipeline | text-classification |
| Repositorio | 0,5 GB en el Hub, 48 descargas, 0 likes |
| Fechas | creado 2026-12-23, actualizado 2026-12-26 |
| Compatibilidad de despliegue | text-embeddings-inference, endpoints_compatible |

## Arquitectura y entrenamiento

El modelo parte de `indobenchmark/indobert-base-p1`, un BERT base (12 capas, 124.442.882 parámetros) preentrenado para indonesio. Sobre el encoder se añade una cabeza `AutoModelForSequenceClassification` con `num_labels=2`, inicializada desde cero, con etiquetas `not_sarcastic` y `sarcastic` mapeadas mediante `id2label`/`label2id`. La receta de entrenamiento reportada es `lr=2e-5`, `batch_size=16`, `epochs=12` y `seed=42`, con el mejor epoch de validación seleccionado en el quinto epoch según la tabla de evaluación.

Los datos de entrenamiento son `twitter_train_balanced_groq.jsonl` (2.816 filas): 1.878 filas originales de Twitter más 938 filas sintéticas de sarcasmo deduplicadas generadas con Groq usando `qwen/qwen3.8-27b`, con caché de reanudación en `.synth_only.jsonl`. El equilibrado de clases se aplica exclusivamente al split de entrenamiento; validación (`twitter_val.jsonl`) y test permanecen sin aumentar. Se incluye un `repro_manifest.json` con hashes SHA-256 de splits y configuración de entrenamiento. No se documenta RLHF, DPO ni otras técnicas de alineación, ni innovaciones de decodificación especulativa.

## Capacidades

- Clasificación binaria de texto en indonesio: devuelve probabilidades para `not_sarcastic` y `sarcastic` mediante softmax.
- Detección de sarcasmo en registros informales de redes sociales (Twitter), con ejemplos en la model card como "Wah rajin banget ya, tugas dikumpul tepat jam 23.59.".
- Integración directa con `transformers` (`pipeline` y `AutoModelForSequenceClassification`) y compatibilidad con text-embeddings-inference y endpoints.
- Ajuste de umbral y calibración mediante `logits` y `softmax`, ya que el autor expone el acceso a `p[model.config.label2id["sarcastic"]]`.
- Soporte de lotes con padding y truncación (`max_length=128` en los ejemplos).
- Multilingüe: no; solo indonesio.
- Tool calling, agentes, razonamiento multi-paso, visión, audio o modo de pensamiento: no disponibles; es un encoder de clasificación, no un modelo generativo.

## Casos de uso

- Detección de sarcasmo en monitorización de redes sociales en indonesio: clasificar tweets o comentarios con probabilidad de sarcasmo para enrutar contenido a revisión humana, aprovechando el recall alto de la clase `sarcastic` (0,8060) en el dominio Twitter.
- Investigación sobre aumento de datos sintéticos: usar el modelo y su manifiesto de reproducibilidad como caso de estudio de cómo el aumento con LLM altera recall, precisión y ROC-AUC frente a la línea base (0,7273 de F1 de sarcasmo y 0,9313 de ROC-AUC en Twitter).
- Evaluación de domain shift: servir como referencia para medir la caída de rendimiento al transferir un clasificador entrenado en Twitter a Reddit (F1 de sarcasmo 0,3186 y ROC-AUC 0,4965 en el conjunto `balanced_groq`).
- Clasificación de comentarios en plataformas de contenido indonesio con umbral ajustado: el modelo permite fijar el umbral de decisión con `AutoModel` y `logits`, ajustando el compromiso entre precisión (0,6626) y recall (0,8060) en Twitter.
- Análisis de opinión o moderación semiautomática en productos propios en indonesio: como señuelo o primera pasada que prioriza candidatos a revisión humana, dado que el autor recomienda no usarlo en moderación automática ni decisiones de alto riesgo.
- Extracción de características de estilo para estudios lingüísticos del sociolecto urbano indonesio en redes sociales, usando las probabilidades de sarcasmo como variable continua tras calibración.
- Benchmarking de pipelines de inferencia: el modelo, de 124 millones de parámetros y 0,5 GB, es adecuado para pruebas comparativas de despliegue con text-embeddings-inference, ONNX o frameworks equivalentes en entornos de baja latencia.

## Benchmarks y rendimiento

Resultados reportados en la model card, comparando línea base (`baseline`, 1.878 filas de entrenamiento) y variante aumentada (`balanced_groq`, 2.816 filas):

| Escenario | Dominio | Filas de entrenamiento | F1 sarcasmo | Macro F1 | Precision sarcasmo | Recall sarcasmo | ROC-AUC | Notas |
|---|---|---:|---:|---:|---:|---:|---:|---|
| baseline | Twitter | 1.878 | 0,7097 | 0,8114 | 0,7719 | 0,6567 | 0,8894 | Mejor epoch de validación: 5 |
| baseline | Reddit | 1.878 | 0,2765 | 0,5428 | 0,3446 | 0,2309 | 0,5698 | Domain shift severo |
| balanced_groq | Twitter | 2.816 | 0,7273 | 0,8116 | 0,6626 | 0,8060 | 0,9313 | Mayor recall y ROC-AUC, menor precisión |
| balanced_groq | Reddit | 2.816 | 0,3186 | 0,4352 | 0,2326 | 0,5057 | 0,4965 | El recall sube, pero Macro F1 y ROC-AUC caen por debajo de 0,50 |

Nota del autor: el aumento con OpenAI `gpt-4o` (`balanced_gpt4o`) quedó bloqueado por facturación y cuota (HTTP 429, sin créditos restantes) y no está incluido en los pesos publicados. La variante `balanced_dry_run` se mantiene solo como comprobación del pipeline y no se publica en el Hub.

## Requisitos de hardware

- VRAM estimada: los pesos suman 124.442.882 parámetros; en fp32 son aproximadamente 0,5 GB (coincide con el tamaño del repo) y en fp16 o bf16 alrededor de 0,25-0,3 GB, más activaciones según el tamaño de lote y la longitud de secuencia (128 tokens en los ejemplos).
- Cabe en cualquier GPU consumer: RTX 3060, RTX 4090, incluso en modo CPU, como se desprende del ejemplo de la model card con `device=0 if torch.cuda.is_available() else -1`.
- GPU de centro de datos (A100, H100) solo como opción de alto throughput en batching.
- Opciones de despliegue: `transformers` con `pipeline`, text-embeddings-inference (etiqueta explícita en el repo) y endpoints compatibles del Hub. No se documentan pesos GGUF ni recetas para llama.cpp u Ollama; TGI y vLLM no están confirmados en la información disponible.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Arquitectura / parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `artha-agastya/indobert-base-p1-sarcasm-id-balanced-groq` | BERT base, 124,4 M | no disponible (`max_length=128` en ejemplos) | F1 sarcasmo 0,7273 y ROC-AUC 0,9313 en Twitter; F1 0,3186 en Reddit | Apache 2.0 | Hugging Face Hub |
| `artha-agastya/indobert-base-p1-sarcasm-id-baseline` | BERT base, 124,4 M | no disponible | F1 sarcasmo 0,7097 y ROC-AUC 0,8894 en Twitter; F1 0,2765 en Reddit | no disponible (mismo autor) | Hugging Face Hub |
| `indobenchmark/indobert-base-p1` | BERT base de indonesio | no disponible | No es un clasificador de sarcasmo; es la base de preentrenamiento | no disponible en la información | Hugging Face Hub |
| Otras alternativas de clasificación de sarcasmo en indonesio | no disponible | no disponible | no disponible | no disponible | no disponible |

Ambos modelos del autor comparten el mismo backbone y el mismo número de parámetros; la diferencia es solo la estrategia de entrenamiento (aumento sintético en `balanced_groq`), lo que convierte la pareja en una comparativa interna controlada.

## Limitaciones y advertencias

- Domain shift severo de Twitter a Reddit: en `balanced_groq` el recall sube a 0,5057 pero el ROC-AUC cae a 0,4965 y el Macro F1 a 0,4352, es decir, rendimiento al azar o peor en el dominio cruzado.
- Sesgo de datos sintéticos y sociolecto: las plantillas de sarcasmo generadas por LLM y los registros urbanos de redes sociales pueden introducir falsos positivos o dejar fuera formulaciones formales y regionales.
- Calibración de probabilidades: el modelo tiende a producir probabilidades de `sarcastic` más altas y afiladas; el autor advierte de que no deben interpretarse como probabilidades calibradas sin escalado posterior (por ejemplo, temperature scaling) y recomienda ajustar el umbral en validación del dominio de destino.
- Uso responsable: declarado para investigación y evaluación de domain shift, no para moderación automática ni decisiones de alto riesgo sin revisión humana.
- Alcance lingüístico limitado al indonesio (`id`); no se documentan otros idiomas.
- Licencia Apache 2.0: permite uso comercial, pero el autor añade restricciones éticas de uso en la model card que conviene revisar antes de producción.
- Los resultados Reddit muestran precisión de 0,2326, insuficiente para sistemas con requisitos de precisión alta.
- La model card no documenta longitud de contexto máxima ni variantes cuantizadas; conviene verificar la configuración del tokenizador antes de desplegar en producción.
- El aumento con `gpt-4o` no se completó por falta de créditos, por lo que no existe evidencia publicada comparativa con esa fuente sintética.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/artha-agastya/indobert-base-p1-sarcasm-id-balanced-groq
- Modelo base de preentrenamiento: https://huggingface.co/indobenchmark/indobert-base-p1
- Línea base del mismo autor: https://huggingface.co/artha-agastya/indobert-base-p1-sarcasm-id-baseline
- Dataset Twitter indonesio sarcástico: https://huggingface.co/datasets/w11wo/twitter_indonesia_sarcastic
- Dataset Reddit indonesio sarcástico: https://huggingface.co/datasets/w11wo/reddit_indonesia_sarcastic
