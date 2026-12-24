# cyttic/exp42-crnn-p3ft-k1p-seed43

## Resumen
`exp42-crnn-p3ft-k1p-seed43` es un checkpoint experimental publicado por el usuario `cyttic` en Hugging Face, correspondiente a la ejecución `crnn_p3ft_k1_s43` del proyecto `exp42` («Pinkas pilot»). Se trata de un lector CRNN con cabecera CTC (red convolucional recurrente con Connectionist Temporal Classification) orientado al reconocimiento de texto manuscrito en líneas de documentos históricos del dataset Pinkas. El modelo se obtiene por fine-tuning del checkpoint `cyttic/exp42-crnn-p3pre-pinkasglyph-k1p-llmgen-50k` con semilla 43, entrenado con 12 líneas reales de Pinkas procedentes de una única página de adaptación.

El interés del checkpoint es metodológico: documenta un experimento de adaptación de dominio con muy pocos datos reales (12 líneas) sobre un modelo preentrenado, y publica métricas de desarrollo (CER 0,5969 y WER 0,9830 sobre 3 páginas, 108 líneas, con contraste estirado y decodificación greedy). Los resultados indican que el modelo todavía no es utilizable en producción para transcripción de manuscritos: el WER cercano a 1 implica que prácticamente ninguna línea se transcribe correctamente de forma completa.

Con 5.329.926 parámetros, es un modelo pequeño, adecuado para experimentación en GPU de consumo, pero su licencia CC BY-NC-SA 4.0 restringe el uso comercial. No se dispone de información sobre arquitectura detallada, idiomas o cuantizaciones en los metadatos proporcionados.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | CRNN con cabecera CTC (red convolucional recurrente + Connectionist Temporal Classification) |
| Parametros totales | 5.329.926 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de reconocimiento de líneas, no de contexto textual) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | cc-by-nc-sa-4.0 |
| Formato de pesos | safetensors (junto con results.json, dev_predictions.tsv y log de entrenamiento) |

## Arquitectura y entrenamiento
El modelo sigue una arquitectura CRNN (Convolutional Recurrent Neural Network) con decodificación CTC, un esquema clásico para reconocimiento de texto en imagen: las capas convolucionales extraen características visuales de la línea de texto y las capas recurrentes modelan la secuencia antes de la salida CTC, que permite alinear secuencia de imagen y transcripción sin segmentación previa. El checkpoint es un fine-tuning del modelo `cyttic/exp42-crnn-p3pre-pinkasglyph-k1p-llmgen-50k` con semilla 43, sobre 12 líneas reales de Pinkas distribuidas en 1 página de adaptación.

Los datos provienen del Pinkas Dataset (Rabaev, Kurar Barakat y El-Sana, Zenodo 2019, licencia CC-BY-4.0), un corpus de manuscritos históricos. No consta en la información disponible el detalle de hiperparámetros, número de épocas, composición del conjunto de preentrenamiento ni si se aplicaron técnicas como aumento de datos o regularización. Las métricas de desarrollo se obtuvieron sobre 3 páginas (108 líneas) con contraste estirado y decodificación greedy, lo que sugiere que el pipeline de evaluación aplica un preprocesado específico a las imágenes.

## Capacidades
- Reconocimiento óptico de escritura manuscrita (HTR) a nivel de línea mediante CRNN + CTC.
- Transcripción de líneas de documentos del corpus Pinkas y, potencialmente, de otros manuscritos similares tras adaptación.
- Salida de secuencia alineada mediante CTC, sin necesidad de segmentación manual de caracteres.
- No dispone de capacidades de generación de texto libre, razonamiento, código, matemáticas, visión general, tool calling, agentes ni multilingüismo documentadas.
- No se documenta modo de razonamiento (etiquetas think) ni procesamiento de audio.

## Casos de uso
- Investigación en HTR de manuscritos históricos: el modelo sirve como punto de partida para experimentos de adaptación de dominio con muy pocos datos etiquetados (12 líneas), permitiendo medir el efecto del fine-tuning sobre un checkpoint preentrenado.
- Reproducción de experimentos: al publicarse con semilla fija (seed 43), log de entrenamiento, `results.json` y `dev_predictions.tsv`, es útil para reproducir y auditar resultados de investigación.
- Evaluación de pipelines de preprocesado: las métricas se obtienen con contraste estirado y decodificación greedy, por lo que el checkpoint puede emplearse para comparar mejoras en el pipeline de imagen (binarización, normalización de altura, etc.).
- Benchmark interno de modelos CRNN: con 5,3 M de parámetros, sirve como referencia ligera frente a modelos mayores en tareas de transcripción de líneas.
- Docencia y prototipado: su tamaño reducido permite ejecutar inferencia en GPU de consumo y en CPU para demostraciones de OCR/HTR.
- Generación de pseudoetiquetas en un bucle de autoentrenamiento: aunque el WER es alto (0,9830), las predicciones guardadas en `dev_predictions.tsv` pueden analizarse para estudiar patrones de error y guiar la selección de datos.
- No es adecuado como caso de uso de transcripción en producción dado el CER de 0,5969 y el WER de 0,9830.

## Benchmarks y rendimiento
| Metrica | Valor | Conjunto | Modo |
|---|---|---|---|
| CER | 0,5969 | Dev: 3 páginas, 108 líneas, contraste estirado | Greedy |
| WER | 0,9830 | Dev: 3 páginas, 108 líneas, contraste estirado | Greedy |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible. Tampoco se ofrecen métricas del checkpoint base `exp42-crnn-p3pre-pinkasglyph-k1p-llmgen-50k` para comparar la ganancia del fine-tuning.

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible en la documentación; con 5,3 M de parámetros en FP32 el peso ocupa aproximadamente 21 MB, por lo que la VRAM necesaria es mínima (del orden de cientos de MB incluyendo activaciones y lotes).
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de VRAM es suficiente; no se requieren A100, H100 ni RTX 4090.
- Cabe en GPU de consumo (GTX 1050, RTX 2060, RTX 3060, etc.) y probablemente en CPU para inferencia por lotes pequeños.
- Opciones de despliegue: no se documentan; al estar en safetensors habría que cargar los pesos con PyTorch u otro runtime compatible. No consta conversión a GGUF ni soporte en llama.cpp, Ollama, vLLM o TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares
| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `cyttic/exp42-crnn-p3ft-k1p-seed43` | 5,33 M | no aplica (HTR de líneas) | CER 0,5969 / WER 0,9830 en dev | CC BY-NC-SA 4.0 | Hugging Face |
| `cyttic/exp42-crnn-p3pre-pinkasglyph-k1p-llmgen-50k` (modelo base) | no disponible | no aplica | no disponible | no disponible | Hugging Face (referenciado en la model card) |
| Otros modelos HTR de líneas (p. ej. Kraken, Calamari) | no disponible | no aplica | no disponible en esta ficha | varía | software open source |

No se dispone de datos suficientes para una comparativa cuantitativa con alternativas de la misma categoría.

## Limitaciones y advertencias
- Rendimiento muy bajo en el conjunto de desarrollo: CER 0,5969 y WER 0,9830 indican que el modelo no es utilizable para transcripción fiable.
- Entrenamiento de adaptación con solo 12 líneas reales de 1 página: riesgo alto de sobreajuste y de generalización pobre a otras páginas, escribas o estilos.
- Evaluación sobre únicamente 3 páginas (108 líneas) con contraste estirado: los resultados pueden no reflejar el comportamiento sobre documentos sin ese preprocesado.
- Sesgos conocidos: no documentados; al entrenarse sobre un corpus histórico concreto (Pinkas), el modelo puede estar sesgado hacia ese tipo de escritura y soporte.
- Riesgo de alucinación: en HTR, la decodificación CTC puede producir transcripciones plausibles pero incorrectas; dado el WER de 0,9830, este riesgo es elevado.
- Limitaciones de idioma: los idiomas soportados no están documentados en los metadatos; el corpus Pinkas está asociado a manuscritos históricos, pero no se especifica el idioma.
- Licencia CC BY-NC-SA 4.0: prohíbe el uso comercial y exige compartir igual (ShareAlike) las obras derivadas; además requiere atribución.
- Caveat para producción: la licencia, las métricas y la naturaleza experimental del checkpoint lo desaconsejan para despliegues reales.
- El repositorio tiene 0 descargas y 0 likes, y el tamaño reportado es 0.0 GB, lo que sugiere que puede no estar completo o que los pesos no están disponibles por separado.

## Enlaces
- Hugging Face: https://huggingface.co/cyttic/exp42-crnn-p3ft-k1p-seed43
- Modelo base referenciado: https://huggingface.co/cyttic/exp42-crnn-p3pre-pinkasglyph-k1p-llmgen-50k
- Pinkas Dataset (Zenodo 2019): no se proporciona URL directa en la información disponible; referencia: Rabaev, Kurar Barakat, El-Sana, *The Pinkas Dataset*, Zenodo 2019 (CC-BY-4.0).
