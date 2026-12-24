# cyttic/exp42-crnn-p3ft-f0k3p

## Resumen

`cyttic/exp42-crnn-p3ft-f0k3p` es un modelo de reconocimiento óptico de caracteres manuscritos (OCR/HWR) basado en una red neuronal convolucional recurrente (CRNN) con decodificación CTC, desarrollado por el usuario `cyttic` dentro de su línea experimental "exp42". El modelo es un ajuste fino (fine-tuning) de `cyttic/exp42-crnn-p3pre-pinkasglyph-f0k3p-llmgen-50k` sobre 108 líneas reales del corpus Pinkas, correspondientes a tres páginas de adaptación, con semilla 42.

El problema que resuelve es la transcripción automática de manuscritos históricos del corpus Pinkas (registros comunitarios judíos), un dominio con escritura cursiva y variabilidad gráfica alta. Con 5.329.926 parámetros, es un modelo compacto orientado a la transcripción de líneas de texto, no a generación libre. Su relevancia radica en que documenta un experimento reproducible de ajuste fino con validación cruzada por páginas (rotación A1, fold 0), lo que permite evaluar el efecto del fine-tuning sobre un lector CTC preentrenado.

No dispone de pipeline declarado en el Hub, no tiene descargas ni likes, y su model card es escueta: no especifica longitud de contexto, idiomas ni cuantizaciones, por lo que muchos campos de esta ficha deben marcarse como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CRNN (convolutional recurrent neural network) con decodificacion CTC |
| Parametros totales | 5.329.926 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de transcripcion de lineas, sin contexto de secuencia declarado) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (entrenado sobre lineas manuscritas del corpus Pinkas) |
| Licencia | cc-by-nc-sa-4.0 |
| Formato de pesos | safetensors (tambien incluye results.json, dev_predictions.tsv y train log) |

## Arquitectura y entrenamiento

La arquitectura es una CRNN con cabeza CTC: capas convolucionales para extraer características de la imagen de la línea manuscrita, seguidas de capas recurrentes que modelan la secuencia y una decodificación CTC que alinea la salida con la transcripción sin segmentación previa por carácter. El modelo parte del checkpoint `cyttic/exp42-crnn-p3pre-pinkasglyph-f0k3p-llmgen-50k` y se ajusta con 108 líneas reales de Pinkas correspondientes a tres páginas de adaptación.

El entrenamiento usa la semilla 42, sin aumentos de datos en tiempo de entrenamiento (`Train-time augmentation: off`), y aplica una rotación A1 (fold 0) con páginas retenidas para evaluación: `pinkas:Page 127_1`, `pinkas:Page 122_2`, `pinkas:Page 113_2`, `pinkas:Page 121_1`, `pinkas:Page 114_2` y `pinkas:Page 116_1`. La evaluación en desarrollo se realiza sobre tres páginas (108 líneas) con contraste estirado y decodificación greedy. No se documenta el número de tokens, la composición completa del dataset de preentrenamiento ni el uso de RLHF/DPO, que no aplica en un modelo CTC de transcripción.

## Capacidades

- Reconocimiento de texto manuscrito (HWR) a nivel de línea sobre el corpus Pinkas, con salida de transcripción directa mediante decodificación CTC.
- Decodificación greedy documentada en la evaluación de desarrollo.
- Ajuste fino sobre un lector CTC preentrenado, lo que permite adaptar el modelo a un subconjunto reducido de páginas.
- Evaluación reproducible con métricas CER y WER sobre páginas retenidas.
- Soporte de tool calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponibles; el modelo card no declara idiomas.
- Capacidades de visión general, audio o thinking mode: no disponibles (solo transcripción de imagen de línea manuscrita).

## Casos de uso

- Transcripción de registros históricos manuscritos: el modelo puede procesar líneas de páginas del corpus Pinkas y devolver la transcripción en texto plano, aprovechando que fue ajustado específicamente sobre 108 líneas reales de ese dominio.
- Digitalización de archivos comunitarios: integrado en un pipeline de segmentación de líneas previo, permite convertir imágenes de página en texto editable para catálogos y bases de datos de archivo.
- Evaluación de técnicas de adaptación de dominio: sirve como referencia reproducible (semilla 42, rotación A1 fold 0) para comparar el efecto del fine-tuning con y sin aumento de datos sobre un lector CTC base.
- Investigación en reconocimiento de escritura cursiva histórica: el modelo permite medir CER y WER sobre páginas retenidas concretas y analizar errores con `dev_predictions.tsv`.
- Línea base para experimentos de OCR con pocos datos: con solo 108 líneas de adaptación, es un punto de partida para estudiar cuánto mejora un lector preentrenado con un conjunto mínimo de anotaciones.
- Generación de transcripciones para revisión humana asistida: las predicciones greedy pueden volcarse a TSV y usarse como borrador que un paleógrafo corrige, reduciendo el tiempo de transcripción manual.
- Reproducción de experimentos académicos: al incluir el log de entrenamiento y los resultados, permite replicar el ajuste fino y verificar las métricas reportadas.

## Benchmarks y rendimiento

| Metrica | Valor | Condiciones |
|---|---|---|
| CER | 0.2662 | Dev: 3 paginas, 108 lineas, contraste estirado, greedy |
| WER | 0.7117 | Dev: 3 paginas, 108 lineas, contraste estirado, greedy |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible, ni comparaciones con modelos similares en la model card.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 5,33 millones de parámetros, el modelo es muy pequeño y cabría en cualquier GPU consumer moderna (el peso en fp32 rondaría los 21 MB, cifra estimada a partir del número de parámetros, no reportada por el autor).
- GPU recomendadas: no disponible; por tamaño, cualquier GPU consumer (por ejemplo, RTX 3060 o superior) sería suficiente, aunque el autor no lo documenta.
- Cabe en consumer GPU: sí, por el tamaño de parámetros, aunque no hay confirmación oficial en la model card.
- Opciones de despliegue: no disponible; el repo incluye `model.safetensors`, pero no se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI (herramientas orientadas a LLM, no a CRNN CTC).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se han encontrado modelos comparables documentados en la informacion disponible. El modelo pertenece a la serie experimental `cyttic/exp42`, de la que solo se referencia el checkpoint base `cyttic/exp42-crnn-p3pre-pinkasglyph-f0k3p-llmgen-50k`, sin datos de rendimiento de ese checkpoint en la información proporcionada.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| cyttic/exp42-crnn-p3ft-f0k3p | 5.329.926 | no disponible | CER 0.2662 / WER 0.7117 (dev) | cc-by-nc-sa-4.0 | Hugging Face |
| cyttic/exp42-crnn-p3pre-pinkasglyph-f0k3p-llmgen-50k | no disponible | no disponible | no disponible | no disponible | Hugging Face (referenciado como base) |
| Otros modelos comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Licencia CC-BY-NC-SA-4.0: prohíbe el uso comercial y exige atribución y compartir igual; cualquier despliegue en producto comercial requiere autorización expresa.
- Riesgo de alucinación en transcripción: con CER de 0.2662 y WER de 0.7117 en desarrollo, aproximadamente una de cada cuatro secuencias de caracteres contiene errores, y más de siete de cada diez palabras presentan discrepancias; no es apto para transcripción automática sin revisión humana.
- Dominio muy restringido: entrenado sobre 108 líneas de tres páginas del corpus Pinkas; la generalización a otras manos, épocas o idiomas no está evaluada.
- Idioma no declarado: la model card no especifica los idiomas soportados, lo que impide asumir cobertura multilingüe.
- Evaluación limitada: las métricas provienen de un único split de desarrollo (3 páginas, 108 líneas) con contraste estirado y decodificación greedy; no hay validación en test independiente ni intervalos de confianza.
- Sin aumentos en entrenamiento: `Train-time augmentation: off`, lo que puede limitar la robustez frente a variaciones de rotación, ruido o contraste.
- Ausencia de pipeline en el Hub: el modelo no declara `pipeline`, por lo que la integración requiere cargar `model.safetensors` con el código de inferencia adecuado, no documentado en la model card.
- Repositorio sin descargas ni likes: no hay evidencia comunitaria de uso ni validación independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cyttic/exp42-crnn-p3ft-f0k3p
- Checkpoint base referenciado: https://huggingface.co/cyttic/exp42-crnn-p3pre-pinkasglyph-f0k3p-llmgen-50k
- Dataset Pinkas (Rabaev, Kurar Barakat, El-Sana, Zenodo 2019, CC-BY-4.0): https://zenodo.org (referencia sin URL directa en la informacion disponible)
