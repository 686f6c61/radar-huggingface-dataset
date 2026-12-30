# cyttic/exp46-vit-pinkas-ft-r-k3p-seed44

## Resumen
`exp46-vit-pinkas-ft-r-k3p-seed44` es el resultado de un experimento del autor `cyttic` (cuyo log indica "Pinkas pilot (exp42)") en el que se afina un lector CTC basado en Vision Transformer (ViT) para el reconocimiento de texto en manuscritos históricos del dataset Pinkas, un corpus de documentos hebreos antiguos publicado por Rabaev, Kurar Barakat y El-Sana (2019). La ejecución concreta corresponde a la variante `ft_R_s44`, un *fine-tuning* desde cero con semilla 44.

El modelo se entrega como un único archivo `model.safetensors` de aproximadamente 88,5 millones de parámetros (0,4 GB en total en el repositorio). Su utilidad inmediata en la comunidad es servir como referencia reproducible (semilla, log de entrenamiento, predicciones de validación en TSV y `results.json`) para tareas de reconocimiento de texto manuscrito (*HWR*/*HTR*) sobre documentos sefardíes/hebreos transcritos como "Pinkas".

La relevancia de esta ficha es limitada: el repositorio no tiene descargas ni likes, la model card es mínima y los únicos datos publicados son de validación (CER 0,4375 / WER 0,9554 sobre 3 páginas y 108 líneas). Aun así, puede ser útil para investigadores que comparen configuraciones de ViT-CTC sobre manuscritos históricos.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Vision Transformer (ViT) con cabeza CTC (lector de texto) |
| Parámetros totales | 88.496.664 |
| Parámetros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible (no es un transformer autoregresivo con ventana de contexto token) |
| Tipos de cuantización | No disponible (el repo solo tiene `model.safetensors`) |
| Idiomas soportados | No disponible en la ficha del Hub; la tarea apunta a manuscritos hebreos |
| Licencia | MIT |
| Formato de pesos | `safetensors` |

## Arquitectura y entrenamiento
El modelo sigue un esquema lector ViT + CTC: un Vision Transformer procesa las imágenes de las líneas manuscritas y una cabeza de Clasificación Temporal Conexa decodifica la secuencia de caracteres. La model card indica "vit CTC reader" y "finetune from scratch", es decir, una puesta a punto (fine-tuning) partiendo de una inicialización aleatoria desde cero, con semilla 44.

El entrenamiento utilizó 83 líneas reales del dataset Pinkas extraídas de 3 páginas de "adapt page(s)", con aumento de datos activado ("Train-time augmentation: on (exp42_pinkas/pinkas_augment.py)"). La evaluación se realizó en 3 páginas de validación (108 líneas) con imágenes con estiramiento de contraste (*contrast-stretched*) y decodificación greedy. No se detalla número de épocas, tamaño de batch, optimizador ni esquema de RLHF/DPO (no aplica en un modelo CTC).

## Capacidades
- Reconocimiento óptico de texto manuscrito (HTR) a nivel de línea para documentos del dataset Pinkas.
- Lectura de manuscritos hebreos antiguos con variabilidad de estilo (el corpus Pinkas recopila documentos históricos sefardíes).
- Decodificación de secuencia mediante CTC con decodificación greedy.
- Salida a nivel de carácter con métricas CER y WER disponibles en `results.json` y `dev_predictions.tsv`.
- Aumento de datos durante entrenamiento (referenciado en la model card como `pinkas_augment.py`), orientado a robustecer la lectura frente a variaciones de contraste/estilo.
- No consta soporte de tool calling, function calling, agentes, visión general, audio ni modos de razonamiento.

## Casos de uso
- Digitalización de archivos históricos hebreos: el modelo puede aplicarse como lección de línea sobre recortes de manuscritos del tipo Pinkas, clasificando la secuencia de caracteres para integrarla en plataformas de transcripción asistida.
- Investigación reproducible en HTR: al incluir semilla (44), log de entrenamiento, `results.json` y predicciones de validación, sirve como punto de partida fijo para estudios comparativos de lectores línea a línea basados en ViT.
- Prototipado de pipelines de OCR medieval: utilizable como modelo base para un sistema que, tras un detector de líneas, aplique este lector sobre documentos de archivo con estilos próximos al corpus Pinkas.
- Reentrenamiento con aumento de datos: el script `pinkas_augment.py` citado permite reproducir o ampliar la estrategia de augmentación sobre otros conjuntos de manuscritos con escritura hebrea.
- Evaluación comparativa de modelos ViT-CTC: sus métricas (CER 0,4375 / WER 0,9554 sobre 3 páginas) permiten confrontarlo con alternativas más grandes como TrOCR o Kraken en tareas similares.
- Generación de conjuntos sintéticos de supervisión: combinando la salida del modelo con revisión humana y el `dev_predictions.tsv`, se pueden construir juegos de entrenamiento pseudoetiquetados para pasar a modelos mayores.

## Benchmarks y rendimiento

| Conjunto | Páginas | Líneas | Decodificación | CER | WER |
|---|---|---|---|---|---|
| Validación (dev) | 3 | 108 | Greedy, contraste estirado | 0,4375 | 0,9554 |
| Entrenamiento | 3 | 83 | — | — | — |

No se han publicado resultados de benchmarks en la información disponible más allá de las métricas de validación citadas. No hay datos de MMLU, HumanEval, GSM8K ni métricas comparativas frente a otros modelos en el material proporcionado.

## Requisitos de hardware
- Modelo denso de ~88,5 M de parámetros con pesos `safetensors` (~0,4 GB). La VRAM estimada en FP32 ronda los 350-400 MB más el overhead de activaciones, por lo que cabe en cualquier GPU de consumo actual.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM (GTX 1650, RTX 3050, RTX 4060, RTX 4090, A100, H100) es suficiente; el modelo no requiere tarjetas de datacenter.
- Cabe en GPU de consumo tipo RTX 4090, RTX 3090, RTX 4060, incluso en tarjetas integradas con suficiente RAM unificada.
- Opciones de despliegue: al estar solo en `safetensors` y no ser un modelo de lenguaje estándar, no se puede cargar directamente en vLLM, Ollama o llama.cpp; el despliegue requiere el código de inferencia del autor (no incluido en el repo) o una implementación propia compatible con ViT + CTC.
- Latencia y throughput estimados: no disponibles. La model card no reporta tiempos por imagen ni por línea.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto / tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `cyttic/exp46-vit-pinkas-ft-r-k3p-seed44` | ViT + CTC (HTR línea) | 88,5 M | Línea manuscrita hebrea (Pinkas) | MIT | HF (0 descargas) |
| TrOCR (base/large) | ViT + decoder | 62 M / 334 M | Línea manuscrita impresa y cursiva | MIT | Hugging Face |
| Kraken (modelos HTR) | CNN + BiLSTM + CTC | Depende del modelo | Línea manuscrita multilingüe | Apache 2.0 / variable | Repositorio GitLab/GitHub |
| CRNN clásico sobre Pinkas | CNN + LSTM + CTC | ~5-20 M | Línea manuscrita | Variable | Papers académicos |

Los datos comparativos para TrOCR, Kraken y los CRNN clásicos **no están incluidos en la información proporcionada**; las filas anteriores solo indican categorías conocidas por la comunidad y no métricas verificadas en este repositorio.

## Limitaciones y advertencias
- Sesgos conocidos: entrenado con solo 83 líneas reales de 3 páginas de un único corpus (Pinkas), por lo que el sesgo hacia los estilos y escribas de esas páginas es muy alto.
- Riesgo de alucinación: en HTR el riesgo se manifiesta como sustituciones y omisiones de caracteres; el CER de 0,4375 indica que aproximadamente el 44 % de los caracteres son incorrectos en validación.
- El WER de 0,9554 implica que la salida a nivel de palabra es prácticamente inservible sin corrección posterior.
- No se especifican idiomas soportados en el Hub; la tarea es hebrea histórica, no multilingüe general.
- El uso comercial está permitido por la licencia MIT del modelo, pero el dataset Pinkas se publica bajo CC-BY-4.0 (Rabaev, Kurar Barakat y El-Sana, Zenodo 2019) y debe respetarse la atribución.
- No se adjunta el código de inferencia ni el script de carga, lo que dificulta el uso reproductivo; detectar exactamente qué variante de ViT y CTC se empleó requiere ingeniería inversa del checkpoint.
- El modelo se entrenó desde cero con pocos datos: no incorpora conocimiento transferido de corpus grandes, por lo que el rendimiento fuera del corpus Pinkas es incierto.
- No hay garantías de soporte ni mantenimiento: el repo tiene 0 descargas y 0 likes.

## Enlaces
- Hugging Face: https://huggingface.co/cyttic/exp46-vit-pinkas-ft-r-k3p-seed44
- Dataset Pinkas: Rabaev, Kurar Barakat, El-Sana, *The Pinkas Dataset*, Zenodo 2019 (CC-BY-4.0) — https://zenodo.org/record/3555451 (referencia indicada en la model card)
- Archivos incluidos en el repositorio: `model.safetensors`, `results.json`, `dev_predictions.tsv`, train log, `exp42_pinkas/pinkas_augment.py` (no enlazables desde el Hub en la información disponible).
