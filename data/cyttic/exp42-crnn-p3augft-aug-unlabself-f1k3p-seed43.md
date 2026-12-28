# cyttic/exp42-crnn-p3augft-aug-unlabself-f1k3p-seed43

## Resumen

`exp42-crnn-p3augft-aug-unlabself-f1k3p-seed43` es un modelo de reconocimiento óptico de escritura manuscrita (HWR/OCR de línea) publicado por el usuario `cyttic` en Hugging Face. Corresponde al experimento 42 (run `both_f1_s43`) de una serie de pruebas centrada en la lectura de líneas del corpus Pinkas, un conjunto de manuscritos hebreos históricos anotados a nivel de línea. El modelo se basa en una arquitectura CRNN (red convolucional recurrente) con decodificación CTC, el estándar de facto para reconocimiento de texto en imagen cuando no se dispone de transcripciones alineadas a nivel de carácter.

El modelo se obtiene mediante fine-tuning del checkpoint `cyttic/exp42-crnn-p3pre-aug-pinkasglyph-unlab-f1k3p-llmgen-50k-seed43` con semilla 43 sobre 83 líneas reales de Pinkas procedentes de 3 páginas del conjunto de adaptación, más 145 líneas de otras páginas cuyas etiquetas fueron generadas por un modelo de 3 páginas (autoetiquetado, sin transcripciones humanas). Incorpora aumentado de datos en tiempo de entrenamiento (rotación A1 con fold 1, script `exp42_pinkas/pinkas_augment.py`).

El resultado publicado por el autor en las páginas de desarrollo (3 páginas, 108 líneas, contraste estirado y decodificación greedy) es un CER de 0,1484 y un WER de 0,4912. Es relevante porque documenta una estrategia de adaptación de bajo coste (autoetiquetado + fine-tuning con aumentado) para dominios históricos con muy pocas transcripciones reales, y porque libera artefactos verificables (`results.json`, `dev_predictions.tsv`, log de entrenamiento) bajo licencia MIT.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | CRNN con decodificación CTC |
| Parámetros totales | 5.329.926 (metadatos del Hub) |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de imagen a secuencia, no de contexto textual) |
| Tipos de cuantización | no disponibles (solo safetensors; el repo pesa 0.0 GB según el Hub) |
| Idiomas soportados | no disponible (orientado a escritura manuscrita del corpus Pinkas) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura es una CRNN (red neuronal convolucional recurrente) con decodificación CTC, que procesa la imagen de una línea de texto manuscrito y emite la secuencia de caracteres directamente, sin necesidad de segmentación previa de caracteres ni de alineaciones a nivel de glifo. El checkpoint parte de un modelo previo (`exp42-crnn-p3pre-aug-pinkasglyph-unlab-f1k3p-llmgen-50k-seed43`) entrenado con aumentado y datos no etiquetados y generados por LLM en el dominio Pinkas.

El fine-tuning se ejecuta con semilla 43 sobre 83 líneas reales de Pinkas de 3 páginas de adaptación y 145 líneas adicionales de otras páginas cuyas etiquetas fueron generadas por un modelo de 3 páginas (sin transcripciones humanas). Se aplica aumentado en tiempo de entrenamiento con rotación A1 (fold 1). Las páginas retenidas para evaluación son Pinkas:Page 130_2, 115_1, 121_2, 130_1, 107_1 y 122_1. El conjunto de desarrollo (3 páginas, 108 líneas) se evalúa tras estirar el contraste de la imagen y con decodificación greedy, sin búsqueda de haz ni modelo de lenguaje externo. No se documenta el número de tokens de entrenamiento (no procede en un modelo de imagen) ni el detalle de las capas convolucionales o recurrentes.

## Capacidades

- Reconocimiento de texto manuscrito en imágenes de líneas del corpus Pinkas (dominio histórico hebreo).
- Decodificación CTC de imagen a secuencia sin segmentación de caracteres.
- Evaluación reproducible por línea con predicciones de desarrollo publicadas (`dev_predictions.tsv`) y métricas (`results.json`).
- Fine-tuning adicional sobre pocas líneas etiquetadas (adaptación de bajo coste).
- No dispone de generación de texto conversacional, razonamiento, código, matemáticas, visión general ni tool calling.
- No dispone de modo thinking ni etiquetas think.
- Capacidades multilingües: no disponibles; el alcance documentado es el corpus Pinkas y los datos del experimento.

## Casos de uso

- Digitalización de manuscritos históricos: aplicar el modelo línea a línea sobre digitalizaciones de páginas Pinkas para obtener transcripciones preliminares, dado su diseño específico de lectura por línea con CTC.
- Investigación en reconocimiento de manuscritos: usar el checkpoint como punto de partida en experimentos de HWR con conjuntos de datos históricos, aprovechando los artefactos de evaluación incluidos.
- Validación de estrategias de autoetiquetado: replicar el flujo de etiquetas generadas por un modelo de 3 páginas más fine-tuning sobre pocas líneas reales para medir la ganancia frente a transcripciones humanas.
- Pipeline de transcripción asistida: entregar salidas candidatas con CER ~0,15 a revisores humanos para corrección, reduciendo el esfuerzo de transcripción manual en lotes de páginas.
- Estudio comparativo de aumento de datos: reproducir el efecto del aumentado por rotación A1 (fold 1) comparando con el checkpoint base `exp42-crnn-p3pre-aug-pinkasglyph-unlab-f1k3p-llmgen-50k-seed43`.
- Reproducción de experimentos: reentrenar el run `both_f1_s43` con la semilla 43 y comparar `results.json` y el log de entrenamiento publicados para validar la metodología.

## Benchmarks y rendimiento

| Conjunto de evaluación | Métrica | Valor |
|---|---|---|
| Dev Pinkas (3 páginas, 108 líneas, contraste estirado, greedy) | CER | 0,1484 |
| Dev Pinkas (3 páginas, 108 líneas, contraste estirado, greedy) | WER | 0,4912 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible; además, no resultan aplicables a un modelo de OCR/HWR de línea. Tampoco se comparan resultados con modelos similares en la información proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible explícitamente; con 5.329.926 parámetros, el modelo es pequeño (decenas de MB en fp32, unos pocos MB en fp16 o int8), pero el dato no está publicado.
- GPU recomendadas: no disponibles; por tamaño, el modelo es apto para GPU consumer, aunque el autor no indica GPU concretas (A100, H100, RTX 4090, etc.).
- Cabe en GPU consumer: sí, por tamaño del checkpoint, aunque no se confirma con pruebas publicadas.
- Opciones de despliegue: no disponibles; no se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI (no es un modelo de lenguaje).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `cyttic/exp42-crnn-p3augft-aug-unlabself-f1k3p-seed43` | 5.329.926 | no aplica | CER 0,1484 / WER 0,4912 (dev Pinkas) | MIT | Hugging Face |
| `cyttic/exp42-crnn-p3pre-aug-pinkasglyph-unlab-f1k3p-llmgen-50k-seed43` (modelo base del fine-tuning) | no disponible | no aplica | no disponible | no disponible | Hugging Face (referenciado) |
| Otros modelos CRNN+CTC de HWR de referencia | no disponible | no aplica | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento de los modelos comparables en la información proporcionada; la comparación se limita al checkpoint base citado en la model card.

## Limitaciones y advertencias

- Riesgo de alucinación en la transcripción: el WER de 0,4912 en desarrollo indica que aproximadamente la mitad de las palabras difieren de la transcripción de referencia, con CER de 0,1484; no es apto para transcripción automática sin revisión humana.
- Dominio muy restringido: el modelo está entrenado y evaluado sobre el corpus Pinkas; no hay garantía de generalización a otros manuscritos, scripts o idiomas.
- Idiomas: no se documenta el conjunto de idiomas soportados; no debe asumirse cobertura multilingüe.
- Sesgos: no documentados por el autor; los sesgos derivarían de la composición del conjunto Pinkas y de las etiquetas generadas automáticamente.
- Autoetiquetado como fuente de ruido: 145 de las 228 líneas de entrenamiento tienen etiquetas generadas por un modelo de 3 páginas, lo que puede propagar errores sistemáticos.
- Restricciones de licencia: el modelo se publica con licencia MIT, pero el corpus Pinkas (Rabaev, Kurar Barakat, El-Sana, Zenodo 2019) se distribuye bajo CC-BY-4.0, con obligación de atribución; conviene revisar ambas condiciones en uso comercial.
- Uso en producción: no se han publicado latencias, throughput ni pruebas de robustez; además, el conteo de descargas y likes es 0 en el momento de la consulta, lo que sugiere un artefacto de investigación sin validación externa.
- Repositorio con tamaño declarado de 0.0 GB: los artefactos pueden ser muy pequeños o no estar completos en el Hub; conviene verificar los ficheros antes de desplegar.

## Enlaces

- Hugging Face: https://huggingface.co/cyttic/exp42-crnn-p3augft-aug-unlabself-f1k3p-seed43
- Modelo base del fine-tuning: https://huggingface.co/cyttic/exp42-crnn-p3pre-aug-pinkasglyph-unlab-f1k3p-llmgen-50k-seed43
- Dataset Pinkas (Rabaev, Kurar Barakat, El-Sana, Zenodo 2019, CC-BY-4.0): no disponible enlace directo en la información proporcionada
- Paper o blog del experimento: no disponible
- Repositorio de código (script `exp42_pinkas/pinkas_augment.py`): no disponible enlace directo en la información proporcionada
