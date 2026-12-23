# artha-agastya/indobert-base-p1-sarcasm-id-baseline

## Resumen

`artha-agastya/indobert-base-p1-sarcasm-id-baseline` es un modelo de clasificación de texto en indonesio obtenido mediante fine-tuning de `indobenchmark/indobert-base-p1` para detección binaria de sarcasmo. Lo publica el usuario artha-agastya como línea base (`baseline`) de un estudio sobre cambio de dominio (domain shift) entre Twitter y Reddit en indonesio, con licencia MIT y pipeline `text-classification`.

El modelo se entrena sobre el split original desbalanceado `twitter_train.jsonl` (1.878 filas) de `w11wo/twitter_indonesia_sarcastic`, sin aumento sintético de datos, con una cabeza de clasificación de 2 etiquetas inicializada desde cero. Su interés radica en que sirve como referencia reproducible (incluye `repro_manifest.json` con hashes SHA-256 de los splits y la configuración de entrenamiento) para medir cuánto degrada el rendimiento al transferir de Twitter a Reddit: el F1 de sarcasmo cae de 0,7097 en dominio a 0,2765 en el dominio cruzado.

No es un modelo generativo: no produce texto ni razonamiento, solo una etiqueta binaria (sarcasmo / no sarcasmo) y su probabilidad asociada. Su relevancia es metodológica y académica, no de producto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (IndoBERT Base P1, familia BERT) con cabeza de clasificación binaria |
| Parametros totales | no disponible (el autor no publica el recuento; la base IndoBERT Base P1 ronda los 124 millones, dato no confirmado en la model card) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible en la model card (los modelos BERT base suelen soportar 512 tokens, dato no confirmado) |
| Tipos de cuantizacion | no disponible (pesos en precisión de entrenamiento; no se documentan versiones cuantizadas) |
| Idiomas soportados | indonesio (`id`) |
| Licencia | MIT |
| Formato de pesos | safetensors / pesos de `transformers` (no se especifica explícitamente en la model card) |

## Arquitectura y entrenamiento

El modelo parte de `indobenchmark/indobert-base-p1` y añade una cabeza de clasificación con `num_labels=2` inicializada desde cero. El entrenamiento se realiza sobre el split de entrenamiento de Twitter (1.878 filas) con la receta `lr=2e-5`, `batch_size=16`, `epochs=12` y `seed=42`, según el manifiesto de reproducibilidad del repositorio. La validación se hace sobre `twitter_val.jsonl` (268 filas) y el mejor checkpoint se observa en la época 5, antes de que el sobreajuste se agrave en épocas posteriores.

No se documenta uso de RLHF, DPO ni aumento sintético en esta variante `baseline`. El autor menciona dos escenarios adicionales (`balanced_groq` con 2.816 filas y `balanced_gpt4o`), pero el segundo quedó bloqueado por cuota de facturación (`HTTP 429`) y excluido de los pesos; el autor advierte explícitamente de no etiquetar `balanced_dry_run` ni `balanced_groq` como `balanced_gpt4o`. La innovación técnica destacable no es arquitectónica, sino metodológica: la evaluación cruzada Twitter → Reddit y el manifiesto de reproducibilidad con hashes SHA-256.

## Capacidades

- Clasificación binaria de sarcasmo en texto indonesio (etiqueta positiva / negativa con probabilidad).
- Evaluación de cambio de dominio entre registros distintos (Twitter frente a Reddit).
- Métricas reportadas: F1 de sarcasmo, macro F1, precisión, recall y ROC-AUC.
- No soporta generación de texto, razonamiento multi-paso ni matemáticas.
- No soporta tool calling ni function calling.
- No soporta uso como agente ni planificación.
- Capacidad multilingüe limitada al indonesio; no se documenta cobertura de otros idiomas.
- No dispone de modo de razonamiento (thinking mode), visión ni audio.

## Casos de uso

- Línea base académica para investigación en detección de sarcasmo en indonesio: se usa como referencia contra la que comparar variantes con aumento de datos o modelos más grandes, gracias a que el repositorio incluye manifiesto de reproducibilidad con hashes de los splits.
- Estudio de domain shift: el modelo permite cuantificar la caída de rendimiento al pasar de Twitter a Reddit (F1 de 0,7097 a 0,2765), útil para diseñar estrategias de adaptación de dominio.
- Etiquetado asistido de corpus de Twitter en indonesio: con ROC-AUC de 0,8894 en dominio, puede priorizar candidatos sarcásticos para revisión humana en lugar de clasificar automáticamente.
- Filtrado de ruido en datasets de opinión: descartar o marcar publicaciones irónicas antes de análisis de sentimiento, siempre con revisión humana posterior.
- Experimentos de sensibilidad a checkpoint: el autor documenta sobreajuste (pérdida de entrenamiento de 0,000761 en época 9 frente a pérdida de validación de 0,8331), lo que lo convierte en un caso de estudio para selección de checkpoint por validación.
- Benchmarking de robustez sociolectal: sirve para medir sesgos frente a dialectos regionales o indonesio formal, ya que el autor advierte de que la supervisión desbalanceada de Twitter infrarepresenta señales minoritarias de sarcasmo.

## Benchmarks y rendimiento

Resultados publicados por el autor (fine-tuning sobre `indobenchmark/indobert-base-p1`, evaluación en splits de test de Twitter y Reddit):

| Escenario | Dominio | Filas de entrenamiento | F1 sarcasmo | Macro F1 | Precisión sarcasmo | Recall sarcasmo | ROC-AUC | Notas |
|---|---|---|---|---|---|---|---|---|
| `baseline` | Twitter | 1.878 | 0,7097 | 0,8114 | 0,7719 | 0,6567 | 0,8894 | Mejor checkpoint en época 5 |
| `baseline` | Reddit | 1.878 | 0,2765 | 0,5428 | 0,3446 | 0,2309 | 0,5698 | Cambio de dominio severo |
| `balanced_groq` | Twitter | 2.816 | 0,7273 | 0,8116 | 0,6626 | 0,8060 | 0,9313 | Mayor recall y ROC-AUC, menor precisión (`qwen/qwen3.8-27b`) |
| `balanced_groq` | Reddit | 2.816 | 0,3186 | 0,4352 | 0,2326 | 0,5057 | 0,4965 | Sube el recall, caen macro F1 y ROC-AUC por debajo de 0,50 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible, algo esperable al tratarse de un modelo de clasificación y no generativo.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la model card; para un encoder BERT base de esta familia, la inferencia en fp32 suele requerir del orden de 1-2 GB, cifra no confirmada por el autor.
- GPU recomendadas: no disponible; el autor no publica requisitos de hardware ni throughput.
- Cabe en GPU de consumo: no confirmado en la información proporcionada; por tamaño de la familia base es previsible que sí, pero no hay dato del autor.
- Opciones de despliegue: compatible con `transformers` (etiqueta `endpoints_compatible` en el repositorio). No se documentan recetas para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | F1 sarcasmo (Twitter) | F1 sarcasmo (Reddit) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| `artha-agastya/indobert-base-p1-sarcasm-id-baseline` | no disponible (base IndoBERT Base P1) | no disponible | 0,7097 | 0,2765 | MIT | Hugging Face, 0 descargas, 0 likes |
| `balanced_groq` (misma familia, escenario del autor) | no disponible (base IndoBERT Base P1) | no disponible | 0,7273 | 0,3186 | MIT (según el repositorio del autor) | Referenciado en la model card; pesos no confirmados en la información disponible |
| `indobenchmark/indobert-base-p1` (modelo base) | no disponible en la información | no disponible | no aplica (no entrenado para sarcasmo) | no aplica | no disponible en la información | Hugging Face (referenciado como origen) |

No se dispone de datos de otros modelos comparables de detección de sarcasmo en indonesio en la información proporcionada.

## Limitaciones y advertencias

- Cambio de dominio severo (Twitter → Reddit): el F1 de sarcasmo cae de 0,7097 a 0,2765 y el ROC-AUC de 0,8894 a 0,5698, atribuido a diferencias en longitud de hilos, convenciones discursivas y jerga.
- Sobreajuste y sensibilidad al checkpoint: la pérdida de entrenamiento bajó a 0,000761 en la época 9 mientras la de validación subió a 0,8331; debe usarse el checkpoint seleccionado por validación (época 5) y no la época final.
- Sesgo sociolectal y de clase: la supervisión desbalanceada de Twitter infrarepresenta señales minoritarias de sarcasmo y puede clasificar mal dialectos regionales o indonesio formal.
- Riesgo de falsos positivos y negativos en producción: con precisión de 0,7719 y recall de 0,6567 en dominio, un tercio de los casos positivos reales se escapan y cerca de una cuarta parte de las predicciones positivas son erróneas.
- Restricción de uso ético: el autor indica que el modelo es para investigación académica y benchmarking de domain shift, y prohíbe su uso como sistema automatizado de moderación, difamación o disciplina sin revisión humana.
- Licencia MIT: permite uso comercial según el texto de la licencia, pero el autor restringe explícitamente el despliegue automatizado en los escenarios citados.
- Cobertura lingüística única (indonesio) y ausencia de datos sobre longitud de contexto efectiva.
- Repositorio sin tracción: 0 descargas y 0 likes en el momento de la consulta, sin evidencia de validación externa.

## Enlaces

- Hugging Face: https://huggingface.co/artha-agastya/indobert-base-p1-sarcasm-id-baseline
- Modelo base: https://huggingface.co/indobenchmark/indobert-base-p1
- Dataset Twitter: https://huggingface.co/datasets/w11wo/twitter_indonesia_sarcastic
- Dataset Reddit: https://huggingface.co/datasets/w11wo/reddit_indonesia_sarcastic
