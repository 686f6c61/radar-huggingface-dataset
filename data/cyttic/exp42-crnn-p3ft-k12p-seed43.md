# cyttic/exp42-crnn-p3ft-k12p-seed43

## Resumen

`exp42-crnn-p3ft-k12p-seed43` es un modelo de reconocimiento de texto manuscrito (HWR/OCR) basado en una red CRNN (Convolutional Recurrent Neural Network) con salida CTC, desarrollado por el autor `cyttic` dentro de la serie experimental `exp42` (denominada "Pinkas pilot"). El modelo está afinado específicamente sobre líneas manuscritas del dataset histórico Pinkas (Rabaev, Kurar Barakat y El-Sana, Zenodo 2019) y parte de un modelo previo de la misma familia, `cyttic/exp42-crnn-p3pre-pinkasglyph-k12p-llmgen-50k`.

Con algo más de 5,3 millones de parámetros, es un modelo muy ligero orientado a la transcripción de líneas de manuscritos históricos, no a generación de texto general. Su relevancia radica en ser un punto de control reproducible (seed 43) de una línea de experimentación sobre datos Pinkas reales, con métricas publicadas de CER/WER en páginas de desarrollo y artefactos de evaluación incluidos en el repositorio.

El modelo se distribuye en formato `safetensors` y bajo licencia CC BY-NC-SA 4.0, lo que restringe el uso comercial. No dispone de pipeline declarado en el Hub ni de descargas registradas en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CRNN (red convolucional + recurrente) con decodificación CTC |
| Parametros totales | 5.329.926 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de lectura de líneas, no generativo) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (entrenado sobre líneas manuscritas históricas del dataset Pinkas) |
| Licencia | CC BY-NC-SA 4.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un lector CRNN con salida CTC, es decir, una etapa convolucional para extraer rasgos de la imagen de la línea manuscrita seguida de una etapa recurrente que modela la secuencia y una capa de clasificación con pérdida CTC para alinear caracteres sin segmentación previa. El artefacto corresponde al run `crnn_p3ft_k12_s43`, un finetune del checkpoint `cyttic/exp42-crnn-p3pre-pinkasglyph-k12p-llmgen-50k` con semilla 43.

El ajuste fino se realizó sobre 326 líneas reales de Pinkas procedentes de 12 páginas de adaptación. Los datos provienen del Pinkas Dataset (Rabaev, Kurar Barakat y El-Sana, Zenodo 2019, CC-BY-4.0). La evaluación en desarrollo se hizo sobre 3 páginas (108 líneas) con contraste estirado y decodificación greedy, obteniendo CER 0.1625 y WER 0.5057. No se detallan en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset ni el uso de RLHF/DPO (no aplicable a un modelo CTC de reconocimiento).

## Capacidades

- Reconocimiento de texto manuscrito a nivel de línea mediante decodificación CTC.
- Transcripción de manuscritos históricos del corpus Pinkas.
- Evaluación reproducible con artefactos incluidos (`results.json`, `dev_predictions.tsv`, log de entrenamiento).
- No es un modelo generativo: no soporta chat, tool calling, agentes ni razonamiento multi-paso.
- Capacidades multilingües: no disponible.
- Capacidades de visión general (VQA, detección, descripción): no disponibles; el modelo está especializado en lectura de líneas.

## Casos de uso

- Digitalización de archivos históricos: transcribir líneas manuscritas de registros tipo Pinkas a texto plano para su indexación y búsqueda posterior, aprovechando el ajuste específico sobre ese corpus.
- Proyectos de humanidades digitales: generar transcripciones preliminares de manuscritos que luego un paleógrafo revisa, reduciendo el tiempo de tecleado manual.
- Evaluación de pipelines HWR: usar el modelo como línea base reproducible (seed 43) frente a otros lectores CRNN o modelos basados en transformers.
- Investigación en reconocimiento de escritura histórica: comparar el efecto del finetune con 326 líneas reales frente al checkpoint precursor `exp42-crnn-p3pre-pinkasglyph-k12p-llmgen-50k`.
- Extracción de datos estructurados de registros: alimentar un pipeline posterior que parsee fechas, nombres y cantidades a partir de las líneas transcritas.
- Docencia y prototipado: al tener ~5,3 M de parámetros, es viable ejecutarlo en CPU o GPU modesta para demostraciones de OCR manuscrito sin infraestructura pesada.
- Control de calidad de datasets: usar `dev_predictions.tsv` y `results.json` para auditar el comportamiento del modelo antes de integrarlo en un flujo mayor.

## Benchmarks y rendimiento

| Metrica | Valor | Conjunto |
|---|---|---|
| CER | 0.1625 | Dev: 3 páginas, 108 líneas, contraste estirado, greedy |
| WER | 0.5057 | Dev: 3 páginas, 108 líneas, contraste estirado, greedy |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible, ya que el modelo no es de propósito general.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; con ~5,3 M de parámetros en safetensors, el peso ocupa del orden de decenas de MB en fp32 (estimación a partir del recuento de parámetros; no confirmada en la model card).
- GPU recomendadas: no se especifican; cualquier GPU consumer moderna (por ejemplo, RTX 3060 o superior) es sobrada para este tamaño.
- Cabe en GPU consumer: sí, previsiblemente en cualquier GPU con unos pocos GB de VRAM, e incluso en CPU para inferencia por lotes pequeños.
- Opciones de despliegue: no disponibles en la model card; al ser un CRNN CTC en safetensors, requeriría un script de inferencia propio (PyTorch) en lugar de servidores estándar como vLLM o TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `cyttic/exp42-crnn-p3ft-k12p-seed43` | 5.329.926 | no aplica | CER 0.1625 / WER 0.5057 (dev Pinkas) | CC BY-NC-SA 4.0 | Hugging Face |
| `cyttic/exp42-crnn-p3pre-pinkasglyph-k12p-llmgen-50k` | no disponible | no aplica | no disponible | no disponible | Hugging Face (checkpoint precursor) |
| Otros lectores HWR (p. ej. TrOCR, Kraken) | no disponible en esta ficha | no aplica | no disponible | variable | no disponible |

No se dispone de datos suficientes para una comparativa cuantitativa con alternativas externas; la única referencia directa es el checkpoint precursor del que parte el finetune.

## Limitaciones y advertencias

- Licencia CC BY-NC-SA 4.0: prohíbe el uso comercial y exige compartir bajo la misma licencia las obras derivadas; hay que revisar su compatibilidad antes de integrarlo en productos.
- Evaluación limitada: solo 3 páginas (108 líneas) de desarrollo con contraste estirado y decodificación greedy; el rendimiento en otras condiciones de imagen o corpus puede degradarse notablemente.
- WER de 0.5057 indica una tasa alta de errores a nivel de palabra, por lo que no es apto para transcripción automática sin revisión humana.
- Dataset de entrenamiento pequeño (326 líneas reales de 12 páginas): riesgo de sobreajuste a ese tipo de documento y de mala generalización a otras manos o formatos.
- Sesgos potenciales heredados del corpus Pinkas (época, caligrafía, idioma y convenciones del manuscrito); no se documentan análisis de sesgo.
- No es un modelo generativo: no admite instrucciones en lenguaje natural ni herramientas; cualquier uso requiere un pipeline de OCR específico.
- Metadatos incompletos en el Hub: sin pipeline declarado, sin idiomas listados, 0 descargas y tamaño de repositorio reportado como 0.0 GB pese a incluir pesos y artefactos, lo que puede indicar un error de medición del Hub.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cyttic/exp42-crnn-p3ft-k12p-seed43
- Checkpoint precursor: https://huggingface.co/cyttic/exp42-crnn-p3pre-pinkasglyph-k12p-llmgen-50k
- Dataset Pinkas (Rabaev, Kurar Barakat, El-Sana, Zenodo 2019, CC-BY-4.0): referencia citada en la model card; no se proporciona URL directa en la información disponible.
