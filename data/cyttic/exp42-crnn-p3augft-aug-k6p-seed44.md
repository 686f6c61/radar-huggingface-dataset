# cyttic/exp42-crnn-p3augft-aug-k6p-seed44

## Resumen

`cyttic/exp42-crnn-p3augft-aug-k6p-seed44` es un modelo de reconocimiento óptico de caracteres (OCR) de escritura manuscrita histórica, concretamente un lector CTC basado en una red neuronal convolucional recurrente (CRNN). Lo desarrolla el usuario `cyttic` en el contexto de un proyecto de investigación sobre el corpus Pinkas, un conjunto de manuscritos hebreos históricos procedentes de libros de registro comunitarios (pinkasim) digitalizados por Rabaev, Kurar Barakat y El-Sana (Zenodo, 2019). El modelo no es un modelo de lenguaje generativo: es un sistema de transcripción de líneas de texto manuscrito a secuencia de caracteres.

Se trata de un ajuste fino (finetune) del checkpoint `cyttic/exp42-crnn-p3pre-aug-pinkasglyph-k6p-llmgen-50k`, entrenado con semilla 44 sobre 136 líneas reales del corpus Pinkas repartidas en 6 páginas del conjunto de adaptación, con aumento de datos activado. El resultado es un modelo muy pequeño, de 5.329.926 parámetros, empaquetado en formato safetensors y publicado bajo licencia MIT.

Su relevancia es acotada y experimental: se enmarca en una serie de experimentos (exp42) orientados a evaluar el efecto del ajuste fino con datos reales y aumento de datos sobre un lector CTC preentrenado con glifos sintéticos generados por LLM. El repositorio tiene 0 descargas y 0 likes, y el tamaño del repo es de 0.0 GB, lo que confirma que se trata de un artefacto de investigación más que de un modelo listo para producción.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | CRNN (red convolucional recurrente) con decodificación CTC |
| Parámetros totales | 5.329.926 |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de líneas de imagen, no de texto) |
| Tipos de cuantización | no disponible (pesos en safetensors, sin variantes GGUF publicadas) |
| Idiomas soportados | no disponible en la model card; por el corpus de entrenamiento, escritura hebrea manuscrita histórica |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura es una CRNN con salida CTC, el esquema clásico para reconocimiento de texto en imágenes: un extractor convolucional que procesa la imagen de la línea de texto, seguido de capas recurrentes que modelan la secuencia temporal y una cabeza de clasificación de caracteres entrenada con la función de pérdida CTC, que permite alinear secuencias sin segmentación previa a nivel de carácter. El número exacto de capas, canales y unidades recurrentes no está detallado en la información disponible.

El entrenamiento parte del checkpoint `cyttic/exp42-crnn-p3pre-aug-pinkasglyph-k6p-llmgen-50k`, un modelo preentrenado con glifos Pinkas generados por LLM (aproximadamente 50k muestras sintéticas, según el nombre del checkpoint). El ajuste fino se realiza sobre 136 líneas reales del corpus Pinkas correspondientes a 6 páginas del conjunto de adaptación, con semilla 44 y aumento de datos activado mediante el script `exp42_pinkas/pinkas_augment.py`. No se especifican en la información disponible el número de épocas, la tasa de aprendizaje ni la composición exacta del pipeline de aumento. Los datos Pinkas provienen del dataset de Rabaev, Kurar Barakat y El-Sana (Zenodo, 2019), publicado bajo CC-BY-4.0.

## Capacidades

- Reconocimiento de líneas de texto manuscrito histórico: transcribe una imagen de línea a una secuencia de caracteres mediante decodificación CTC.
- Decodificación greedy: los resultados reportados en la model card se obtuvieron con decodificación greedy sobre páginas con contraste estirado.
- Adaptación a dominio específico: ajustado sobre el corpus Pinkas, por lo que está especializado en la paleografía de ese conjunto.
- Aumento de datos en entrenamiento: el pipeline incluye transformaciones de imagen para mejorar la robustez frente a variaciones de contraste y trazo.
- No soporta tool calling ni function calling: no es un modelo de lenguaje.
- No soporta agentes ni razonamiento multi-paso.
- Capacidades multilingües: no disponibles; el alcance documentado es la escritura hebrea manuscrita histórica del corpus Pinkas.
- No dispone de modo de razonamiento (thinking mode), visión general ni audio.

## Casos de uso

- Transcripción asistida de manuscritos históricos: el modelo convierte imágenes de líneas de un pinkas en texto plano, lo que permite a historiadores indexar y buscar contenido sin teclear manualmente cada línea. Es adecuado por su especialización en la paleografía del corpus Pinkas.
- Investigación en HTR (handwritten text recognition): sirve como punto de partida o línea base para experimentos de ajuste fino con datos reales frente a datos sintéticos, dado que su preentrenamiento usó glifos generados por LLM.
- Evaluación comparativa de pipelines de aumento de datos: al estar entrenado con `pinkas_augment.py` activado, permite medir el impacto del aumento de datos frente a otros checkpoints de la misma serie exp42.
- Digitalización de archivos comunitarios: para instituciones que conservan pinkasim, el modelo puede integrarse en un flujo de segmentación de líneas más transcripción para acelerar la catalogación.
- Reproducibilidad de experimentos: con semilla 44 fija y resultados en `results.json` y `dev_predictions.tsv`, el checkpoint permite replicar exactamente la evaluación reportada.
- Docencia y prototipado en OCR histórico: su tamaño reducido (5,3 M de parámetros) permite ejecutarlo en CPU o en GPU de gama baja para demostraciones y prácticas de HTR.

## Benchmarks y rendimiento

Los únicos datos de rendimiento publicados en la model card son los del conjunto de desarrollo (3 páginas, 108 líneas, contraste estirado, decodificación greedy):

| Métrica | Valor |
|---|---|
| CER (character error rate) | 0.1447 |
| WER (word error rate) | 0.4661 |
| Conjunto de evaluación | 3 páginas de desarrollo, 108 líneas, contraste estirado |
| Decodificación | greedy |

No se han publicado resultados comparativos con otros modelos (MMLU, HumanEval, GSM8K u otros) en la información disponible, ya que no son benchmarks aplicables a un modelo de OCR.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en precisión completa, dado que el modelo tiene 5,3 M de parámetros (unos 21 MB en fp32 y unos 11 MB en fp16).
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de VRAM; no requiere A100 ni H100.
- Cabe en GPU de consumo: sí, en cualquier GPU consumer moderna (GTX 1050, RTX 2060, RTX 4090, etc.) e incluso en CPU para inferencia por lotes pequeños.
- Opciones de despliegue: al ser un checkpoint CRNN en safetensors, requiere el código de inferencia del proyecto original (no es compatible con vLLM, llama.cpp, Ollama ni TGI, que están orientados a modelos de lenguaje). El despliegue típico sería un script de PyTorch que cargue los pesos y aplique el pipeline de preprocesado de imagen.
- Latencia y throughput estimados: no disponibles en la información proporcionada; por el tamaño del modelo, se espera una latencia muy baja por línea en GPU, pero no hay cifras publicadas.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. Los checkpoints de la misma serie exp42 (por ejemplo, `cyttic/exp42-crnn-p3pre-aug-pinkasglyph-k6p-llmgen-50k`) serían las alternativas más directas, pero no se han publicado sus métricas en esta ficha. Se indica, por tanto, "no disponible" para una comparativa cuantitativa con alternativas externas.

## Limitaciones y advertencias

- Sesgos conocidos: el modelo está entrenado exclusivamente sobre el corpus Pinkas; su rendimiento fuera de esa paleografía y de ese tipo de documento es desconocido y probablemente degradado.
- Riesgo de alucinación: en OCR, el equivalente es la sustitución o inserción de caracteres; el CER de 0.1447 y el WER de 0.4661 indican que aproximadamente una de cada siete letras y casi la mitad de las palabras del conjunto de desarrollo contienen errores, por lo que la transcripción requiere revisión humana.
- Limitaciones de contexto o idioma: no es un modelo de lenguaje y no procesa texto de entrada; no dispone de ventana de contexto. El alcance lingüístico documentado es la escritura hebrea manuscrita histórica.
- Restricciones de licencia: los pesos se publican bajo MIT, pero los datos de entrenamiento Pinkas están bajo CC-BY-4.0, lo que exige atribución en usos derivados. Conviene verificar la compatibilidad de ambas licencias en un uso comercial.
- Caveats para producción: el modelo se ha validado sobre solo 3 páginas de desarrollo (108 líneas) con contraste estirado; no hay evidencia de robustez sobre imágenes sin ese preprocesado. El repositorio tiene 0 descargas y 0 likes, y no incluye pipeline declarado en Hugging Face, por lo que la integración requiere trabajo adicional.
- El tamaño del repo es de 0.0 GB y la fecha de creación (2026-12-04) es posterior a la fecha actual, lo que sugiere un artefacto de investigación con metadatos posiblemente incompletos o sintéticos; debe tratarse con cautela.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cyttic/exp42-crnn-p3augft-aug-k6p-seed44
- Checkpoint base: https://huggingface.co/cyttic/exp42-crnn-p3pre-aug-pinkasglyph-k6p-llmgen-50k
- Dataset Pinkas (Rabaev, Kurar Barakat, El-Sana, Zenodo 2019): no se dispone de URL directa en la información proporcionada; referencia bibliográfica citada en la model card.
