# cyttic/exp42-crnn-real-k6p-seed44

## Resumen

exp42-crnn-real-k6p-seed44 es un modelo de reconocimiento óptico de caracteres (OCR) de escritura manuscrita histórica, publicado por el usuario cyttic en Hugging Face. Se trata de una red neuronal convolucional recurrente (CRNN) con función de pérdida CTC, entrenada para leer líneas de texto de documentos manuscritos del corpus Pinkas (registros comunitarios judíos históricos). El modelo no es un modelo de lenguaje generativo: es un lector de líneas que transforma una imagen de texto manuscrito en una secuencia de caracteres.

El modelo forma parte de una serie de experimentos identificada como "pinkas pilot (exp42)", con la ejecución concreta `crnn_real_k6_s44`. Se ha entrenado desde cero (finetune from scratch) sobre 136 líneas reales del corpus Pinkas extraídas de 6 páginas adaptadas, con semilla 44. Su tamaño es muy reducido: 5.329.926 parámetros en formato safetensors, lo que lo hace viable en hardware modesto.

Su relevancia es acotada y experimental: se trata de un artefacto de investigación con métricas de validación modestas (CER 0,3287 y WER 0,8078 sobre 3 páginas de desarrollo), orientado a la transcripción asistida de manuscritos históricos en hebreo. No dispone de pipeline declarado ni de descargas o interacciones registradas en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CRNN (red convolucional recurrente) con CTC |
| Parametros totales | 5.329.926 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de OCR por líneas, sin ventana de contexto de texto) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (el corpus Pinkas es manuscrito hebreo histórico) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura es una CRNN con decodificación CTC, el esquema clásico para reconocimiento de texto en imágenes: un extractor convolucional procesa la imagen de la línea de texto, una capa recurrente modela la secuencia de rasgos y la salida se alinea con la transcripción mediante CTC, lo que permite entrenar sin segmentación a nivel de carácter. El modelo se ha inicializado desde cero (no se indica un preentrenamiento previo) y se ha ajustado sobre 136 líneas reales del corpus Pinkas procedentes de 6 páginas adaptadas, con semilla 44.

Los datos de entrenamiento provienen del Pinkas Dataset de Rabaev, Kurar Barakat y El-Sana (Zenodo, 2019), distribuido bajo licencia CC-BY-4.0. No se especifican en la información disponible el número de épocas, la composición exacta del conjunto de entrenamiento, el uso de aumento de datos ni si hubo etapas de refinamiento adicionales. La evaluación se realizó en modo greedy sobre 3 páginas de desarrollo (108 líneas) con contraste estirado, obteniendo CER 0,3287 y WER 0,8078.

## Capacidades

- Reconocimiento de texto manuscrito en imágenes de líneas completas (OCR de línea), no de páginas completas.
- Transcripción de escritura manuscrita histórica del corpus Pinkas (registros comunitarios en hebreo).
- Decodificación CTC en modo greedy, sin modelo de lenguaje externo ni corrección posterior.
- No soporta tool calling ni function calling.
- No soporta razonamiento multi-paso ni comportamiento de agente.
- No dispone de modo thinking ni de capacidades de visión general más allá del OCR de línea.
- No se documentan capacidades multilingües; el entrenamiento se limita a un corpus concreto.

## Casos de uso

- Transcripción asistida de manuscritos históricos: el modelo puede procesar imágenes de líneas de documentos Pinkas y producir una hipótesis de transcripción que un investigador revisa y corrige manualmente, reduciendo el esfuerzo de tecleado en archivos históricos.
- Investigación en OCR de escritura manuscrita: sirve como línea base reproducible (semilla fija, pesos publicados) para comparar arquitecturas CRNN-CTC en corpus históricos de bajo recurso.
- Experimentos de aumento de datos y preprocesado: al incluir el registro de entrenamiento y las predicciones de desarrollo, permite analizar el efecto del estiramiento de contraste y otras transformaciones sobre el CER.
- Digitalización de archivos comunitarios: en flujos de preservación documental donde se requiere una primera pasada automática sobre lotes de líneas segmentadas antes de la revisión humana.
- Evaluación de pipelines de segmentación de línea: el modelo consume líneas ya recortadas, por lo que se puede usar para medir el impacto de errores de segmentación en la calidad final de la transcripción.
- Docencia y prototipado: su tamaño reducido (5,3 M de parámetros) permite ejecutarlo y modificarlo en entornos de aprendizaje sin infraestructura especializada.

## Benchmarks y rendimiento

Los únicos datos publicados en la información disponible son las métricas de desarrollo del propio autor:

| Metrica | Valor | Conjunto |
|---|---|---|
| CER | 0,3287 | 3 páginas de desarrollo (108 líneas), decodificación greedy, contraste estirado |
| WER | 0,8078 | 3 páginas de desarrollo (108 líneas), decodificación greedy, contraste estirado |

No se han publicado resultados comparativos con otros modelos (MMLU, HumanEval, GSM8K u otros) en la información disponible, ni tiene sentido aplicarlos a un modelo de OCR.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en precisión completa, dado el tamaño de 5,3 M de parámetros; no se dispone de cifras oficiales.
- GPU recomendadas: cualquier GPU con al menos 2 GB de memoria es suficiente; no se requieren A100 ni H100.
- Cabe en GPU de consumo: sí, en cualquier tarjeta moderna (GTX 1050, RTX 2060, RTX 4090) e incluso en CPU para lotes pequeños.
- Opciones de despliegue: no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI; al ser un modelo de OCR, requeriría un servicio de inferencia propio (por ejemplo, TorchServe o un script de PyTorch) junto con un segmentador de líneas.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| exp42-crnn-real-k6p-seed44 | 5,3 M | no aplica | CER 0,3287 / WER 0,8078 en dev | MIT | Hugging Face |
| TrOCR (Microsoft) | ~334 M (base) | no aplica | no disponible en esta ficha | MIT | Hugging Face |
| Kraken / OCRopus (CRNN-CTC) | variable | no aplica | no disponible en esta ficha | Apache 2.0 / otras | GitHub |

La comparación es orientativa: no se dispone de resultados de benchmarks de los modelos alternativos en la información proporcionada, y las diferencias de corpus de evaluación impiden una comparación directa de métricas.

## Limitaciones y advertencias

- Métricas de validación modestas: CER 0,3287 implica que aproximadamente un tercio de los caracteres se reconocen incorrectamente; no es apto para transcripción automática sin revisión humana.
- Entrenamiento con solo 136 líneas reales, lo que limita la generalización a otras manos, épocas o estilos caligráficos.
- Depende de un preprocesado concreto (contraste estirado) y de líneas ya segmentadas; cambios en el pipeline pueden degradar el rendimiento.
- No se documentan sesgos específicos, pero al derivar de un corpus histórico único puede reflejar las peculiaridades ortográficas y de escritura de ese conjunto.
- Riesgo de alucinación en el sentido de producir secuencias plausibles pero incorrectas, habitual en decodificación CTC sin modelo de lenguaje.
- Licencia MIT permite uso comercial, pero los datos de entrenamiento (Pinkas Dataset) están bajo CC-BY-4.0, lo que exige atribución al corpus original.
- No hay pipeline declarado ni documentación de inferencia; el uso en producción requiere implementar el preprocesado y la decodificación por cuenta del integrador.
- El repositorio tiene 0 descargas y 0 likes, sin evidencia de validación externa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cyttic/exp42-crnn-real-k6p-seed44
- Pinkas Dataset (Rabaev, Kurar Barakat, El-Sana, Zenodo 2019): https://zenodo.org/records/2584020 (referencia citada en la model card; no se incluye URL exacta en la información disponible)
