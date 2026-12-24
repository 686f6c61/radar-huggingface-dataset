# cyttic/exp42-crnn-real-f1k12p

## Resumen

exp42-crnn-real-f1k12p es un modelo de reconocimiento óptico de caracteres manuscritos (OCR/HTR) basado en una red neuronal recurrente convolucional (CRNN) con decodificación CTC, publicado por el usuario cyttic en Hugging Face. Se trata de un experimento (exp42, run `crnn_f1k12p_real_s42`) entrenado desde cero con semilla 42 sobre líneas reales del dataset Pinkas, un corpus de manuscritos históricos en hebreo, y cuenta con 5.329.926 parámetros totales.

El modelo resuelve la transcripción automática de líneas de texto manuscrito procedentes de páginas del Pinkas. Su relevancia es acotada: es un artefacto de investigación con 0 descargas y 0 likes en el Hub, orientado a validar una configuración experimental concreta (fine-tuning desde cero, sin aumento de datos en entrenamiento) y a documentar métricas de desarrollo sobre tres páginas reservadas.

No se dispone de información sobre arquitectura interna más allá de la designación CRNN CTC, ni sobre idiomas formalmente declarados, pipeline de Hugging Face ni cuantizaciones publicadas. El repositorio ocupa 0.0 GB según los metadatos del Hub.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CRNN (red convolucional recurrente) con decodificacion CTC |
| Parametros totales | 5.329.926 |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | cc-by-nc-sa-4.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo sigue el esquema clásico de lectura de líneas basado en CRNN con salida CTC: capas convolucionales para extraer características espaciales de la imagen de la línea, seguidas de capas recurrentes que modelan la secuencia y una cabeza de clasificación entrenada con pérdida CTC, lo que permite alinear imagen y transcripción sin segmentación explícita a nivel de carácter. El nombre del run (`crnn_f1k12p_real_s42`) indica que se entrenó desde cero ("from scratch") con semilla 42 sobre 374 líneas reales del Pinkas correspondientes a 12 páginas del split de adaptación.

El entrenamiento se realizó sin aumento de datos ("train-time augmentation: off") y con un esquema de validación cruzada de tipo fold (A1 rotation fold 1). Las páginas reservadas para evaluación ("held-out") son pinkas:Page 130_2, pinkas:Page 115_1, pinkas:Page 121_2, pinkas:Page 130_1, pinkas:Page 107_1 y pinkas:Page 122_1. En el conjunto de desarrollo (3 páginas, 108 líneas, con contraste estirado y decodificación greedy) se reporta un CER de 0.1679 y un WER de 0.5157. No se menciona uso de RLHF, DPO ni otras técnicas de alineación.

## Capacidades

- Reconocimiento de texto manuscrito en líneas de imagen (HTR/OCR a nivel de línea).
- Decodificación CTC con estrategia greedy en la evaluación reportada.
- Entrenamiento y evaluación sobre el dataset Pinkas de manuscritos históricos en hebreo.
- No se documenta soporte de generación de texto libre, razonamiento, código, matemáticas, visión general, tool calling, agentes ni capacidades multilingües declaradas.
- No se documenta modo de pensamiento ni etiquetas think.
- No se documenta uso como modelo de chat ni instrucciones de prompt.

## Casos de uso

- Transcripción de líneas de manuscritos históricos: el modelo puede procesar recortes de líneas de imagen de páginas del Pinkas y devolver una secuencia de caracteres mediante CTC, útil en proyectos de digitalización de archivos con escritura hebrea histórica.
- Investigación en HTR: sirve como línea base reproducible (semilla 42, sin aumento de datos) para comparar configuraciones de CRNN y estrategias de aumento o fine-tuning en manuscritos.
- Validación de pipelines de preprocesado: al medir CER y WER sobre páginas de desarrollo con contraste estirado, permite evaluar el impacto de etapas de binarización o mejora de imagen en la transcripción final.
- Recuperación de texto en corpus históricos: las transcripciones generadas pueden alimentar índices de búsqueda de contenidos en documentos archivísticos digitalizados.
- Análisis de errores en OCR de escritura manuscrita: el archivo `dev_predictions.tsv` del repositorio facilita inspeccionar confusiones a nivel de carácter y palabra para orientar mejoras del modelo.
- Prototipado académico de reconocimiento de manuscritos: por su tamaño reducido (5,3 M de parámetros) el modelo es adecuado para experimentar en entornos de laboratorio con recursos limitados, siempre respetando la licencia no comercial.

## Benchmarks y rendimiento

Las únicas métricas publicadas corresponden al conjunto de desarrollo (3 páginas, 108 líneas, contraste estirado, decodificación greedy):

| Metrica | Valor | Conjunto |
|---|---|---|
| CER | 0.1679 | Dev (3 paginas, 108 lineas) |
| WER | 0.5157 | Dev (3 paginas, 108 lineas) |

No se han publicado resultados de benchmarks comparativos (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- Con 5,3 M de parámetros, los pesos en safetensors ocupan del orden de decenas de megabytes, aunque el repositorio informa de 0.0 GB (redondeo del Hub).
- VRAM estimada para inferencia: muy reducida (por debajo de 1 GB en FP32); cabe con holgura en cualquier GPU de consumo.
- GPU recomendadas: dada la escala del modelo, funcional en GPUs de gama baja y en CPU; no se requieren A100 ni H100. No hay datos específicos del autor.
- Integración con vLLM, llama.cpp, Ollama o TGI: no disponible; el Hub no declara pipeline y se trata de un modelo de OCR de líneas, no de un modelo de lenguaje generativo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. En la información proporcionada no se identifican modelos comparables de la misma categoría (HTR/CRNN con CTC sobre Pinkas) con los que contrastar parámetros, contexto, rendimiento, licencia y disponibilidad.

## Limitaciones y advertencias

- Licencia cc-by-nc-sa-4.0: uso comercial prohibido y obligación de compartir bajo la misma licencia las obras derivadas.
- Modelo experimental con 0 descargas y 0 likes en el Hub; no hay evidencia de pruebas en producción.
- Entrenado sobre un conjunto muy pequeño (374 líneas reales, 12 páginas del split de adaptación), lo que limita su generalización a otras páginas, fuentes manuscritas o dominios visuales.
- Métricas de evaluación modestas: CER de 0.1679 y WER de 0.5157 en desarrollo, con decodificación greedy y contraste estirado; el rendimiento puede degradarse con otro tipo de preprocesado.
- Entrenamiento sin aumento de datos, por lo que puede ser sensible a rotaciones, ruido, deformaciones u otras variaciones no vistas.
- Idiomas no declarados en los metadatos del Hub; la model card asocia el entrenamiento a líneas del Pinkas, pero no se documenta explícitamente la cobertura lingüística.
- No se declara pipeline de Hugging Face ni instrucciones de uso en inferencia; hay que consultar el repositorio (`results.json`, `dev_predictions.tsv`, log de entrenamiento) para reproducir el procedimiento.
- Riesgo de alucinación a nivel de transcripción: la decodificación CTC puede emitir secuencias plausibles pero incorrectas en líneas degradadas o con caracteres ambiguos.

## Enlaces

- Hugging Face: https://huggingface.co/cyttic/exp42-crnn-real-f1k12p
- Dataset de referencia (citado en la model card): Rabaev, Kurar Barakat, El-Sana, *The Pinkas Dataset*, Zenodo 2019 (CC-BY-4.0). Enlace directo a Zenodo no disponible en la informacion proporcionada.
- Otros enlaces (papers, blogs, repos, demos): no disponibles en la informacion proporcionada.
