# cyttic/exp42-crnn-p0augft-aug-f0k12p-seed44

## Resumen

exp42-crnn-p0augft-aug-f0k12p-seed44 es un modelo de reconocimiento óptico de caracteres (OCR) especializado en escritura manuscrita histórica, concretamente en textos hebreos del corpus Pinkas. Lo desarrolla el usuario cyttic dentro de una serie experimental denominada exp42, orientada a la lectura automática de manuscritos documentales. El modelo resuelve el problema de transcribir líneas de texto manuscrito a secuencias de caracteres mediante una arquitectura CRNN con decodificación CTC.

Se trata de un modelo pequeño (5.329.926 parámetros) entrenado como ajuste fino a partir del checkpoint cyttic/exp42-crnn-p0pre-aug-human10bi-hhdgeom-llmgen-50k, con semilla 44 y sobre 428 líneas reales del dataset Pinkas distribuidas en 12 páginas adaptadas. Incorpora aumento de datos en tiempo de entrenamiento mediante el script exp42_pinkas/pinkas_augment.py y validación cruzada con páginas retenidas.

Su relevancia es acotada y experimental: no es un modelo de propósito general ni un LLM, sino un componente especializado de un pipeline de digitalización de manuscritos. Resulta útil para investigadores en humanidades digitales que trabajen con corpus históricos hebreos y necesiten un punto de partida reproducible con métricas de validación publicadas (CER 0,1064 y WER 0,3668 en el conjunto de desarrollo).

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CRNN (red neuronal convolucional recurrente) con decodificación CTC |
| Parametros totales | 5.329.926 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de líneas de imagen, no de texto) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (orientado a escritura hebrea manuscrita histórica) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura CRNN, es decir, una pila de capas convolucionales que extraen rasgos visuales de la imagen de la línea de texto seguida de capas recurrentes que modelan la secuencia temporal, y una cabeza de salida entrenada con la función de pérdida CTC (Connectionist Temporal Classification). Esta combinación es el estándar de facto para OCR de manuscritos porque permite alinear secuencias de imagen de longitud variable con transcripciones sin necesidad de segmentación explícita a nivel de carácter.

El entrenamiento parte de un ajuste fino del checkpoint cyttic/exp42-crnn-p0pre-aug-human10bi-hhdgeom-llmgen-50k, con semilla 44, sobre 428 líneas reales del corpus Pinkas extraídas de 12 páginas adaptadas. Se aplicó aumento de datos en tiempo de entrenamiento mediante exp42_pinkas/pinkas_augment.py, con una configuración de rotación (A1, fold 0). La partición de validación retiene las páginas pinkas:Page 127_1, pinkas:Page 122_2, pinkas:Page 113_2, pinkas:Page 121_1, pinkas:Page 114_2 y pinkas:Page 116_1. El conjunto de desarrollo consta de 3 páginas y 108 líneas, evaluadas con contraste estirado y decodificación greedy. No se especifican en la información disponible el número total de tokens de entrenamiento ni la composición detallada del dataset más allá de las líneas Pinkas citadas.

## Capacidades

- Reconocimiento de texto manuscrito en imágenes de líneas de documentos históricos hebreos (corpus Pinkas).
- Transcripción a nivel de carácter y de palabra mediante decodificación CTC greedy.
- Funcionamiento sobre imágenes con contraste estirado, según la configuración de evaluación del autor.
- Aumento de datos integrado en el pipeline de entrenamiento (rotación y transformaciones geométricas).
- No dispone de tool calling, function calling ni capacidades de agente.
- No dispone de modo de razonamiento, visión general, audio ni procesamiento multilingüe declarado.
- No es un modelo generativo de texto libre: su salida está restringida a la transcripción de la imagen de entrada.

## Casos de uso

- Digitalización de manuscritos históricos hebreos: el modelo transcribe líneas de documentos del corpus Pinkas, lo que permite a archivos y bibliotecas convertir imágenes en texto buscable sin transcripción manual línea a línea.
- Investigación en humanidades digitales: sirve como componente base reproducible (semilla 44, métricas publicadas) para experimentos de OCR histórico y para comparar variantes de aumento de datos dentro de la serie exp42.
- Preprocesado de corpus para búsqueda y análisis lingüístico: las transcripciones generadas pueden indexarse para búsquedas de términos, análisis de frecuencia o estudios paleográficos asistidos.
- Punto de partida para ajuste fino: al ser un checkpoint intermedio de una cadena de entrenamiento, puede reutilizarse como inicialización para nuevos corpus manuscritos con características similares.
- Evaluación de pipelines de OCR: sus resultados en dev (CER 0,1064, WER 0,3668) permiten calibrar umbrales de calidad y comparar contra otros motores de OCR en dominios históricos.
- Docencia y reproducción experimental: el modelo y sus artefactos (results.json, dev_predictions.tsv, log de entrenamiento) permiten reproducir el experimento en cursos o talleres de aprendizaje automático aplicado a documentos.

## Benchmarks y rendimiento

| Metrica | Conjunto | Valor |
|---|---|---|
| CER (Character Error Rate) | Dev, 3 páginas, 108 líneas, contraste estirado, greedy | 0,1064 |
| WER (Word Error Rate) | Dev, 3 páginas, 108 líneas, contraste estirado, greedy | 0,3668 |

No se han publicado resultados de benchmarks comparativos con otros modelos en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en precisión completa, dado el tamaño de 5,3 millones de parámetros; cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU moderna sirve; una RTX 3060 o superior es más que suficiente, e incluso CPU es viable para lotes pequeños.
- Cabe en GPU consumer: sí, en todas las GPU consumer actuales e incluso en hardware integrado.
- Opciones de despliegue: no se especifican en la información disponible; al ser un modelo CRNN con pesos safetensors, requeriría un script de inferencia propio del autor o un wrapper compatible con PyTorch.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye comparaciones con otros modelos de OCR de manuscritos ni con alternativas de la misma categoría.

## Limitaciones y advertencias

- Modelo experimental de nicho: entrenado sobre 428 líneas de un corpus concreto (Pinkas), por lo que su generalización a otros manuscritos o estilos caligráficos es limitada y no está documentada.
- Riesgo de error de transcripción: el CER de 0,1064 y el WER de 0,3668 en dev implican que aproximadamente una de cada tres palabras puede contener errores; no es apto para transcripción sin revisión humana.
- Sesgos de dominio: el rendimiento depende del preprocesado (contraste estirado) y de las condiciones de captura de las páginas de entrenamiento.
- Idiomas: no se declaran idiomas soportados más allá del contexto hebreo del corpus; no debe asumirse capacidad multilingüe.
- Licencia MIT: permite uso comercial y modificación, pero el corpus Pinkas subyacente está bajo CC-BY-4.0 (Rabaev, Kurar Barakat, El-Sana, Zenodo 2019), lo que conviene verificar si se redistribuyen datos derivados.
- Sin métricas de producción: no hay datos de latencia, throughput ni robustez fuera del conjunto de desarrollo; requiere validación propia antes de desplegar.
- Repositorio sin descargas ni likes: no hay evidencia de uso comunitario ni de soporte activo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cyttic/exp42-crnn-p0augft-aug-f0k12p-seed44
- Checkpoint base: https://huggingface.co/cyttic/exp42-crnn-p0pre-aug-human10bi-hhdgeom-llmgen-50k
- Dataset Pinkas (Zenodo 2019, Rabaev, Kurar Barakat, El-Sana): no disponible en la información proporcionada (referencia citada en la model card sin URL)
