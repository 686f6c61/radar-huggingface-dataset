# cyttic/exp42-crnn-p3ft-f1k12p-seed44

## Resumen

`exp42-crnn-p3ft-f1k12p-seed44` es un modelo de reconocimiento óptico de caracteres manuscritos (OCR/HWR) basado en una arquitectura CRNN con decodificación CTC, desarrollado por el usuario `cyttic` dentro de la serie experimental *exp42* (Pinkas pilot). El modelo está especializado en la lectura de líneas manuscritas del corpus histórico *Pinkas Dataset*, un conjunto de registros comunitarios judíos anotados con fines de investigación paleográfica.

Se trata de un ajuste fino (fine-tune) del checkpoint `cyttic/exp42-crnn-p3pre-pinkasglyph-f1k12p-llmgen-50k`, inicializado con semilla 44 y entrenado sobre 374 líneas reales de Pinkas correspondientes a 12 páginas de adaptación. El resultado reportado por el autor es un CER de 0,1424 y un WER de 0,4636 sobre un conjunto de desarrollo de 3 páginas (108 líneas) con estiramiento de contraste y decodificación greedy.

El modelo es relevante como ejemplo de pipeline de OCR histórico reproducible a pequeña escala: incluye pesos en `safetensors`, prediciones de validación (`dev_predictions.tsv`), fichero `results.json` y log de entrenamiento. Su licencia CC-BY-NC-SA-4.0 restringe el uso comercial, por lo que se orienta a investigación y proyectos académicos sobre transcripción de manuscritos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CRNN (red convolucional recurrente) con decodificacion CTC |
| Parametros totales | 5.329.926 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de lineas, sin ventana de contexto textual) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; no se publican variantes GGUF/INT8) |
| Idiomas soportados | no disponible (lectura de escritura manuscrita historica; alfabeto no especificado) |
| Licencia | CC-BY-NC-SA-4.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo sigue un esquema CRNN clásico: extractor convolucional de características seguido de capas recurrentes y una cabeza de salida CTC para alinear secuencias de caracteres sin segmentación previa. El checkpoint se obtiene por ajuste fino del modelo base `cyttic/exp42-crnn-p3pre-pinkasglyph-f1k12p-llmgen-50k` (semilla 44) sobre 374 líneas reales del corpus Pinkas, durante 12 páginas de adaptación. La nomenclatura de la variante (`f1k12p`, `p3ft`) sugiere un régimen de adaptación de bajo presupuesto, aunque el autor no detalla hiperparámetros como tasa de aprendizaje o número de épocas.

No se aplicó aumento de datos en tiempo de entrenamiento (`train-time augmentation: off`). El protocolo de validación emplea el pliegue A1 de rotación y reserva como páginas held-out las páginas `pinkas:Page 130_2`, `115_1`, `121_2`, `130_1`, `107_1` y `122_1`. El conjunto de desarrollo final tiene 3 páginas y 108 líneas, evaluadas con estiramiento de contraste y decodificación greedy. Los datos de origen proceden del *Pinkas Dataset* (Rabaev, Kurar Barakat y El-Sana, Zenodo 2019, CC-BY-4.0).

## Capacidades

- Reconocimiento de líneas de texto manuscrito histórico mediante OCR con salida por CTC.
- Transcripción de secuencias de caracteres sin segmentación a nivel de carácter.
- Especialización en el dominio del corpus Pinkas (registros históricos), no en texto impreso general.
- Evaluación reproducible con artefactos publicados (`dev_predictions.tsv`, `results.json`).
- No soporta tool calling, function calling ni razonamiento multi-paso.
- No dispone de modo thinking ni capacidades multimodales más allá del reconocimiento de imagen de línea.

## Casos de uso

- Transcripción asistida de manuscritos históricos: el modelo puede utilizarse para generar transcripciones preliminares de líneas del corpus Pinkas, que después un paleógrafo revisa, reduciendo el esfuerzo manual en archivos de registro comunitario.
- Investigación en HTR (Handwritten Text Recognition): sirve como línea base reproducible al publicar checkpoint, semilla y predicciones de validación, lo que facilita comparar arquitecturas CRNN frente a modelos basados en transformadores.
- Construcción de datasets aumentados auditables: las predicciones de `dev_predictions.tsv` permiten analizar patrones de error (CER 0,1424, WER 0,4636) y decidir qué páginas reintroducir en entrenamiento.
- Sistemas de búsqueda sobre fondos documentales digitalizados: integrado en un pipeline de segmentación de línea más este CRNN, se puede indexar el contenido de registros para consulta posterior.
- Experimentación académica en adaptación de bajo presupuesto: con 12 páginas de adaptación y 374 líneas, el modelo sirve de referencia para estudiar hasta qué punto el fine-tuning breve mejora sobre el modelo base `p3pre`.
- Prototipos de lectura de documentos históricos en proyectos culturales: la licencia no comercial encaja con archivos, universidades y museos que publican transcripciones en abierto bajo condiciones equivalentes.
- Estudio de robustez a variaciones de contraste y rotación: el protocolo de rotación A1 y la evaluación con contraste estirado permiten medir sensibilidad del OCR a preprocesado de imagen.

## Benchmarks y rendimiento

| Metrica | Valor | Conjunto |
|---|---|---|
| CER | 0,1424 | Dev (3 paginas, 108 lineas, contraste estirado, greedy) |
| WER | 0,4636 | Dev (3 paginas, 108 lineas, contraste estirado, greedy) |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible, ya que el modelo es un sistema de OCR y no un modelo de lenguaje general.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en FP32 considerando 5,33 M de parámetros (más memoria de activaciones para imágenes de entrada; el valor exacto depende del tamaño de la línea de entrada, no disponible).
- GPU recomendadas: cualquier GPU consumer moderna (GTX 1660, RTX 3050 o superiores). El modelo cabe holgadamente en RTX 3060, RTX 4090, A10, A100 o H100, aunque no se requiere hardware de datacenter.
- El modelo cabe en GPU consumer de gama baja e incluso en CPU para procesamiento por lotes sin requisitos de baja latencia.
- Opciones de despliegue: inferencia directa con PyTorch cargando `model.safetensors`; no se publican conversiones a ONNX, GGUF ni integraciones con vLLM, TGI, Ollama o llama.cpp.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento reportado | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| `cyttic/exp42-crnn-p3ft-f1k12p-seed44` | CRNN + CTC para HTR | 5,33 M | no aplica | CER 0,1424 / WER 0,4636 (dev propio) | CC-BY-NC-SA-4.0 | Hugging Face |
| `cyttic/exp42-crnn-p3pre-pinkasglyph-f1k12p-llmgen-50k` | CRNN base del que parte el fine-tune | no disponible | no aplica | no disponible | no disponible | Hugging Face |
| Otros modelos HTR sobre Pinkas | no disponible | no disponible | no aplica | no disponible | no disponible | no disponible |

La comparativa con alternativas externas no está disponible en la información proporcionada. Los resultados propios (CER/WER) no son directamente comparables con modelos generalistas, ya que se evalúan sobre un conjunto de desarrollo reducido y específico del dominio.

## Limitaciones y advertencias

- Licencia CC-BY-NC-SA-4.0: prohibido el uso comercial y obligación de compartir derivados bajo la misma licencia, con atribución. No apto para productos comerciales cerrados.
- La evaluación se realiza sobre 108 líneas (3 páginas) con contraste estirado y decodificación greedy, sin búsqueda por haz, lo que puede infraestimar el rendimiento en condiciones distintas.
- El WER de 0,4636 indica que cerca de la mitad de las palabras tienen algún error; el CER de 0,1424 implica corrección posterior obligatoria.
- El modelo está entrenado sobre un subconjunto muy pequeño (374 líneas, 12 páginas) y la generalización a otras colecciones o estilos caligráficos no está verificada.
- No hay información sobre el alfabeto ni los idiomas soportados (probablemente hebreo por el corpus Pinkas, pero no confirmado en los metadatos).
- No se publican datos sobre sesgos, robustez a dominios desconocidos ni comportamiento con imágenes de baja calidad distintas a las de validación.
- Los parámetros activos no aplican por no tratarse de una arquitectura Mixture-of-Experts.
- El repositorio muestra 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia comunitaria de uso en producción.

## Enlaces

- Hugging Face: https://huggingface.co/cyttic/exp42-crnn-p3ft-f1k12p-seed44
- Modelo base: https://huggingface.co/cyttic/exp42-crnn-p3pre-pinkasglyph-f1k12p-llmgen-50k
- Pinkas Dataset (Rabaev, Kurar Barakat, El-Sana, Zenodo 2019): no se proporciona URL directa en la informacion disponible.
- Paper o blog del autor: no disponible.
