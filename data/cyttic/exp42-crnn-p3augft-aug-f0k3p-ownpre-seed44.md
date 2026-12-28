# cyttic/exp42-crnn-p3augft-aug-f0k3p-ownpre-seed44

## Resumen

exp42-crnn-p3augft-aug-f0k3p-ownpre-seed44 es un modelo de reconocimiento óptico de caracteres (OCR) manuscrito basado en una red neuronal recurrente convolucional (CRNN) con decodificación CTC, entrenado por el usuario cyttic para transcribir líneas de texto del dataset Pinkas. El modelo es un ajuste fino (finetune) del checkpoint `cyttic/exp42-crnn-p3pre-aug-pinkasglyph-f0k3p-llmgen-50k-seed44`, con semilla 44, realizado sobre 108 líneas reales de 3 páginas de adaptación. Su relevancia radica en que aborda la lectura de manuscritos históricos en hebreo, un dominio de nicho con escasez de soluciones entrenadas específicamente para él.

El modelo emplea un pipeline clásico de OCR: extracción de características convolucionales, modelado secuencial recurrente y decodificación CTC para alinear la salida con la secuencia de caracteres. Con aproximadamente 5,3 millones de parámetros, es un modelo compacto orientado a la transcripción de líneas de documentos históricos. El entrenamiento incorpora aumentación de datos (rotación, entre otros transformadores) con pliegue de rotación A1 y páginas de validación cruzada excluidas explícitamente.

El resultado en el conjunto de desarrollo (3 páginas, 108 líneas, con estiramiento de contraste y decodificación greedy) es un CER de 0,1582 y un WER de 0,5038. El modelo se distribuye con licencia MIT y pesos en formato safetensors.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | CRNN (red neuronal recurrente convolucional) con CTC |
| Parámetros totales | 5.329.926 |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible (datos del dataset Pinkas; manuscrito hebreo histórico) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura CRNN: capas convolucionales para extraer rasgos locales de la imagen de línea, seguida de capas recurrentes que modelan la secuencia temporal y una cabeza de salida con pérdida CTC que permite entrenar sin alineamientos explícitos entre imagen y texto. Con 5.329.926 parámetros, es un modelo pequeño pensado para inferencia rápida línea por línea.

El ajuste fino parte del checkpoint `cyttic/exp42-crnn-p3pre-aug-pinkasglyph-f0k3p-llmgen-50k-seed44` y se realizó sobre 108 líneas reales procedentes de 3 páginas del dataset Pinkas. El entrenamiento usa aumentación de datos activada (`exp42_pinkas/pinkas_augment.py`) con pliegue de rotación A1. Se excluyeron como held-out las páginas 127_1, 122_2, 113_2, 121_1, 114_2 y 116_1. El repositorio incluye el log de entrenamiento, `results.json` y `dev_predictions.tsv`. Los datos de entrenamiento proceden de *The Pinkas Dataset* (Rabaev, Kurar Barakat y El-Sana, Zenodo 2019, CC-BY-4.0).

## Capacidades

- Reconocimiento de texto manuscrito en líneas de imagen (OCR de líneas).
- Decodificación CTC para alineamiento automático entre imagen y secuencia de caracteres.
- Ajuste específico sobre el estilo de escritura del dataset Pinkas (manuscritos históricos en hebreo).
- Salida de predicciones en bruto en formato TSV (`dev_predictions.tsv`).
- No soporta tool calling, function calling ni agentes.
- No dispone de modo de razonamiento (thinking) ni capacidades de visión más allá del OCR.
- Soporte multilingüe no disponible: el entrenamiento se limita al dominio del dataset Pinkas.

## Casos de uso

- Digitalización de manuscritos históricos: transcripción línea a línea de documentos del dataset Pinkas para proyectos de archivo digital, aprovechando el ajuste fino específico al estilo de escritura de esa colección.
- Investigación en OCR histórico: punto de partida para experimentos de mejora con aumentación de datos y ajuste sobre corpus de manuscritos en hebreo, dado que el repositorio incluye log de entrenamiento y configuración de aumentación.
- Evaluación de modelos base en OCR de líneas: usar este checkpoint como línea base con CER y WER documentados (CER 0,1582; WER 0,5038 en dev) para comparar arquitecturas o estrategias de preprocesamiento.
- Integración en pipelines de laboratorio: ejecución offline en CPU o GPUs modestas dado su reducido tamaño (5,3 M de parámetros) para experimentos de investigación.
- Generación de conjuntos de datos etiquetados: comparar las predicciones del modelo con transcripciones reales para localizar líneas problemáticas y expandir el corpus de entrenamiento.
- Estudio de técnicas de aumentación: el modelo sirve de referencia para medir el impacto de la aumentación (rotación, estiramiento de contraste) en OCR de manuscritos, gracias a la configuración documentada y al checkpoint previo disponible.

## Benchmarks y rendimiento

| Conjunto | Métrica | Valor |
|---|---|---|
| Dev (3 páginas, 108 líneas, contraste estirado, greedy) | CER | 0,1582 |
| Dev (3 páginas, 108 líneas, contraste estirado, greedy) | WER | 0,5038 |

No se han publicado resultados de benchmarks adicionales en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: dado su tamaño (5,3 M de parámetros, pesos en fp32 ~21 MB), el consumo de memoria es mínimo y cabe en cualquier GPU consumer.
- GPU recomendadas: no es necesario hardware dedicado; una CPU moderna o una GPU básica (GTX 1050, RTX 3050) es suficiente para inferencia.
- Cabe en cualquier GPU consumer (RTX 4090, RTX 3060, incluso iGPU) y en CPU.
- Opciones de despliegue: no hay información de soporte para vLLM, llama.cpp, Ollama o TGI; al ser un modelo de visión/OCR no estándar, la inferencia requiere el código específico del pipeline CRNN del autor.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Tipo | Datos específicos | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| exp42-crnn-p3augft-aug-f0k3p-ownpre-seed44 | ~5,3 M | CRNN + CTC | Finetune sobre Pinkas | MIT | Hugging Face |
| cyttic/exp42-crnn-p3pre-aug-pinkasglyph-f0k3p-llmgen-50k-seed44 | no disponible | CRNN + CTC | Preentrenamiento (modelo base) | no disponible en los datos | Hugging Face |
| Modelos genéricos de OCR manuscrito (p. ej. TrOCR, Kraken) | no disponible | Transformer / LSTM | Generales | variable | Hugging Face / repositorios |

No se dispone de datos de rendimiento de los modelos comparables en la información proporcionada, por lo que la comparativa cuantitativa queda no disponible.

## Limitaciones y advertencias

- WER alto (0,5038): la tasa de error por palabra es elevada; el modelo es más fiable a nivel de carácter (CER 0,1582) que de palabra.
- Entrenado sobre solo 108 líneas de 3 páginas: es probable que la generalización a otras colecciones o estilos de escritura sea muy limitada.
- Dominio restringido al dataset Pinkas; no hay datos sobre idiomas ni estilos fuera de ese corpus.
- El modelo requiere el pipeline CRNN/CTC específico del autor y no es directamente ejecutable con estándares como llama.cpp, vLLM u Ollama.
- Riesgo de alucinación o predicciones erróneas en líneas con degradación, manchas o rotación no cubierta por el pliegue de aumentación A1.
- Licencia MIT permite uso comercial, pero los datos de entrenamiento (Pinkas, CC-BY-4.0) imponen obligaciones de atribución.
- Las páginas held-out (127_1, 122_2, 113_2, 121_1, 114_2, 116_1) no formaron parte del entrenamiento, por lo que los resultados en dev no deben interpretarse como rendimiento en datos completamente nuevos.
- No se ha verificado el tamaño del repositorio ni la disponibilidad de scripts de inferencia en los datos proporcionados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cyttic/exp42-crnn-p3augft-aug-f0k3p-ownpre-seed44
- Modelo base de preentrenamiento: https://huggingface.co/cyttic/exp42-crnn-p3pre-aug-pinkasglyph-f0k3p-llmgen-50k-seed44
- Dataset Pinkas: Rabaev, Kurar Barakat, El-Sana, *The Pinkas Dataset*, Zenodo 2019 (CC-BY-4.0) — enlace directo no disponible en la información proporcionada.
