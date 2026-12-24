# cyttic/exp42-crnn-real-aug-k3p-seed43

## Resumen
El modelo `exp42-crnn-real-aug-k3p-seed43`, publicado por el usuario cyttic, es un lector de líneas de texto basado en una red neuronal convolucional recurrente (CRNN) con capa de salida CTC, diseñado para reconocimiento óptico de escritura manuscrita histórica. Forma parte de un experimento piloto denominado Pinkas (exp42) y se ha entrenado desde cero con la semilla 43 sobre 83 líneas reales del conjunto de datos Pinkas, correspondientes a tres páginas adaptadas.

El modelo resuelve una tarea muy específica: transcribir líneas de manuscrito de documentos históricos (registros de la comunidad judía sefardí) a texto plano. Con 5.329.926 parámetros, es un modelo pequeño pensado para investigación y experimentación más que para despliegue generalista. Su relevancia radica en servir como referencia reproducible de un pipeline de entrenamiento con aumentación de datos activada, documentado en un README que reporta métricas de validación (CER 0.3834 y WER 0.8631 en tres páginas de dev con estiramiento de contraste y decodificación greedy).

Se trata de un artefacto de investigación con licencia no comercial (CC-BY-NC-SA-4.0) y sin datos publicados sobre cuantizaciones, idiomas o formato GGUF, por lo que debe evaluarse como una pieza experimental dentro de un flujo académico de HTR (handwritten text recognition).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CRNN (red convolucional recurrente) con decodificacion CTC |
| Parametros totales | 5.329.926 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponibles |
| Licencia | cc-by-nc-sa-4.0 |
| Formato de pesos | safetensors (repo con model.safetensors, results.json, dev_predictions.tsv y log de entrenamiento) |

## Arquitectura y entrenamiento
El modelo es un CRNN con salida CTC, es decir, una arquitectura híbrida que combina extracion de rasgos visuales mediante capas convolucionales con modelado secuencial recurrente, seguida de una capa CTC que permite alinear secuencias de longitud variable sin necesidad de segmentación a nivel de carácter. No se dispone de detalle publicado sobre número de capas, dimensión oculta, tipo de celda recurrente (LSTM, GRU u otra) ni tamaño de imagen de entrada.

El entrenamiento es un fine-tuning desde cero ("finetune from scratch"), con semilla 43, sobre 83 líneas reales del conjunto Pinkas (tres páginas adaptadas). Se aplicó aumentación de datos en tiempo de entrenamiento mediante el módulo `exp42_pinkas/pinkas_augment.py`. No hay información sobre número de épocas, tamaño de lote, optimizador, tasa de aprendizaje ni si se usó validación cruzada. Los datos proceden de Rabaev, Kurar Barakat y El-Sana, *The Pinkas Dataset* (Zenodo, 2019, CC-BY-4.0).

## Capacidades
- Reconocimiento de líneas de texto manuscrito (transcripción línea a línea) en documentos históricos del dominio Pinkas.
- Decodificación CTC con estrategia greedy, tal como se documenta en la evaluación de dev.
- Evaluación reproducible mediante CER (cer de carácter) y WER (tasa de error de palabra) sobre páginas de desarrollo con estiramiento de contraste.
- No se dispone de evidencia de soporte de tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingües generales.
- Tamaño reducido (5,3 M parámetros) que permite entrenamiento y experimentación en recursos modestos.
- No se documentan capacidades de visión general, audio, thinking mode ni modo agente.

## Casos de uso
- Transcripción asistida de registros históricos de la comunidad sefardí: el modelo puede generar transcripciones preliminares línea a línea de páginas del corpus Pinkas, que luego un humano revisa; su valor es como base de un flujo HTR con post-edición humana, no como transcripción automática final dada la tasa de error reportada.
- Investigación en reconocimiento de manuscritos históricos (HTR): sirve como línea base reproducible para comparar técnicas de aumentación de datos, dado que el README documenta la semilla y la configuración del experimento.
- Generación de datos etiquetados para entrenar modelos mayores: las predicciones (dev_predictions.tsv) pueden usarse para análisis de errores y selección de ejemplos difíciles.
- Pruebas de pipelines de OCR histórico con estiramiento de contraste: el modelo se ha evaluado específicamente en páginas con contraste estirado, por lo que encaja en experimentos de preprocesado de imagen para documentos antiguos.
- Docencia y demostración de CRNN + CTC: el tamaño (5,3 M parámetros) y el formato safetensors permiten cargarlo en entornos educativos para ilustrar el flujo de entrenamiento y decodificación CTC sin infraestructura pesada.
- Reproducibilidad de experimentos de semilla: la semilla 43 fija y los artefactos (log de entrenamiento, results.json) hacen del modelo un punto de comparación para estudiar variabilidad entre ejecuciones.

## Benchmarks y rendimiento
El README reporta únicamente métricas de desarrollo del propio experimento, sin comparación publicada con modelos de referencia:

| Metrica | Valor | Contexto |
|---|---|---|
| CER | 0.3834 | 3 páginas de dev, 108 líneas, contraste estirado, greedy |
| WER | 0.8631 | 3 páginas de dev, 108 líneas, contraste estirado, greedy |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible. Con 5.329.926 parámetros en safetensors (precisión probable en float32 por defecto, ~21 MB de pesos), la huella de memoria debería ser muy pequeña y perfectamente ejecutable en CPU, pero no se ha publicado una estimación oficial.
- GPU recomendadas: no disponible.
- Cabe en GPU de consumo: sí, por el tamaño del modelo; cualquiera con unos pocos MB de memoria libre puede cargarlo, aunque no se documentan requisitos específicos.
- Opciones de despliegue: no disponible. No se mencionan vLLM, llama.cpp, Ollama ni TGI; al ser un CRNN con CTC y salida no generativa de lenguaje, los servidores LLM estándar no son aplicables sin adaptación.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| exp42-crnn-real-aug-k3p-seed43 (este) | 5.329.926 | no disponible | CC-BY-NC-SA-4.0 | CRNN+CTC, dominio Pinkas |
| Alternativas HTR publicadas | no disponible | no disponible | no disponible | No se dispone de datos comparables en la información proporcionada |

No se dispone de comparativa con modelos de la misma categoría en la información disponible.

## Limitaciones y advertencias
- El modelo está entrenado sobre solo 83 líneas reales de tres páginas adaptadas; su generalización a otras páginas o documentos es altamente incierta.
- Las métricas de dev (CER 0.3834, WER 0.8631) indican una precisión baja para uso final: aproximadamente el 38 % de los caracteres y el 86 % de las palabras tienen error en el conjunto de evaluación, por lo que requiere post-edición humana.
- La evaluación se realizó con páginas de contraste estirado y decodificación greedy; se desconoce el rendimiento con otras condiciones de imagen.
- Idiomas soportados no disponibles: asumiendo el corpus Pinkas, el dominio es manuscrito histórico (posiblemente hebreo/judeoespañol), pero no se documenta.
- Licencia CC-BY-NC-SA-4.0: prohíbe el uso comercial y obliga a compartir igual, además de exigir atribución; no es apta para productos comerciales.
- Riesgo de alucinación: en OCR, el modelo puede generar caracteres o palabras plausibles no presentes en la imagen; no hay mecanismos de abstención documentados.
- Sin datos de cuantización ni formatos alternativos (GGUF), lo que limita su despliegue en entornos optimizados para modelos cuantizados.
- Experimento piloto con 0 descargas y 0 likes en el Hub en el momento de la consulta: sin validación comunitaria externa.
- El repositorio no incluye código de inferencia visible en la model card; no se documenta cómo cargar y ejecutar el modelo.

## Enlaces
- Hugging Face: https://huggingface.co/cyttic/exp42-crnn-real-aug-k3p-seed43
- Dataset citado: Rabaev, Kurar Barakat, El-Sana, *The Pinkas Dataset*, Zenodo 2019 (CC-BY-4.0)
- Módulo de aumentación citado en la model card: `exp42_pinkas/pinkas_augment.py` (sin URL pública disponible)
- Paper, blog, repositorio o demo adicionales: no disponibles.
