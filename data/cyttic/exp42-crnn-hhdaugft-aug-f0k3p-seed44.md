# cyttic/exp42-crnn-hhdaugft-aug-f0k3p-seed44

## Resumen

`exp42-crnn-hhdaugft-aug-f0k3p-seed44` es un modelo de reconocimiento óptico de caracteres manuscritos (HCR/OCR) desarrollado por el usuario de Hugging Face `cyttic` en el marco de su serie experimental "Pinkas pilot (exp42)". Se trata de un modelo CRNN (red neuronal convolucional recurrente) con decodificación CTC especializado en la lectura de líneas de escritura manuscrita histórica procedente del corpus Pinkas. El modelo no es un modelo de lenguaje generalista: su salida es una transcripción de texto a partir de una imagen de línea manuscrita.

Técnicamente parte de un ajuste fino (finetune) del checkpoint `cyttic/optionb-crnn-hhdonly-aug-s42` con semilla 44, entrenado sobre 108 líneas reales del corpus Pinkas correspondientes a tres páginas de adaptación. Incorpora aumento de datos en tiempo de entrenamiento (`exp42_pinkas/pinkas_augment.py`) con un pliegue de rotación A1. El resultado publicado en la model card es un CER (Character Error Rate) de 0,1647 y un WER (Word Error Rate) de 0,5044 sobre tres páginas de desarrollo (108 líneas), evaluado con estiramiento de contraste y decodificación voraz (greedy).

Su relevancia es acotada pero específica: documenta un experimento reproducible de ajuste fino para OCR de manuscritos históricos con poco volumen de datos etiquetados, con métricas publicadas y artefactos de evaluación adjuntos. No hay pipeline declarado en el Hub, cuenta con 0 descargas y 0 likes en el momento de la consulta, y el tamaño del repositorio figura como 0.0 GB en los metadatos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CRNN con decodificacion CTC (red convolucional recurrente) |
| Parametros totales | 5.329.926 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (no es un modelo de contexto textual; opera sobre imagenes de linea) |
| Tipos de cuantizacion | No disponible en la informacion proporcionada; pesos en safetensors sin cuantizacion declarada |
| Idiomas soportados | No disponibles (el corpus de entrenamiento, Pinkas, es de manuscritos historicos en hebreo segun la fuente citada, aunque la model card no declara el idioma explicitamente) |
| Licencia | CC-BY-NC-SA 4.0 |
| Formato de pesos | safetensors (repo: `model.safetensors`; incluye `results.json`, `dev_predictions.tsv` y log de entrenamiento) |

## Arquitectura y entrenamiento

El modelo es un CRNN, es decir, una pila de capas convolucionales que extraen características de la imagen de una línea manuscrita seguida de capas recurrentes que modelan la secuencia temporal y una cabeza de clasificación entrenada con pérdida CTC. Esta arquitectura permite transcribir secuencias de longitud variable sin segmentación explícita de caracteres. En el caso de este checkpoint, se trata de un ajuste fino del modelo `cyttic/optionb-crnn-hhdonly-aug-s42` con semilla 44.

El entrenamiento se realizó sobre 108 líneas reales de Pinkas extraídas de tres páginas de adaptación, con aumento de datos activado en tiempo de entrenamiento mediante el script `exp42_pinkas/pinkas_augment.py` (pliegue de rotación A1). Las páginas retenidas para evaluación (held-out) son `pinkas:Page 127_1`, `pinkas:Page 122_2`, `pinkas:Page 113_2`, `pinkas:Page 121_1`, `pinkas:Page 114_2` y `pinkas:Page 116_1`. Los datos proceden del corpus Pinkas de Rabaev, Kurar Barakat y El-Sana (Zenodo 2019, licencia CC-BY-4.0). No se documenta el uso de RLHF, DPO ni ninguna innovación técnica destacable más allá del pipeline de aumentación mencionado.

## Capacidades

- Reconocimiento óptico de escritura manuscrita a nivel de línea (transcripción de imagen de línea manuscrita a texto).
- Decodificación CTC con estrategia voraz (greedy), utilizada en la evaluación (CER 0,1647 / WER 0,5044 en el conjunto de desarrollo).
- Especialización en el dominio del corpus Pinkas (manuscritos históricos).
- No consta soporte de generación de texto generalista, razonamiento, matemáticas, código, visión genérica, tool calling, agents, multimodalidad ni modo "thinking".
- Evaluación reproducible: el repositorio incluye predicciones sobre desarrollo (`dev_predictions.tsv`) y resultados en JSON (`results.json`).

## Casos de uso

- Transcripcion de archivos historicos: el modelo convierte imagenes de lineas manuscritas en texto plano, util para digitalizar documentos de archivo. Es adecuado para este escenario por su entrenamiento especifico en manuscritos historicos del corpus Pinkas, aunque con CER de 0,1647 exige revision humana posterior.
- Procesos de historia genealogica y similares (aplicacion de la que proviene el nombre del corpus Pinkas): extraccion de lineas de registros manuscritos para indexacion y busqueda.
- Construccion de datasets de entrenamiento para OCR: usar las predicciones del modelo como etiquetas pseudo-reales filtradas manualmente para ampliar corpus de lineas etiquetadas.
- Benchmarking interno de pipelines OCR: dado que publica CER y WER con preprocesado concreto (estiramiento de contraste, greedy), sirve como referencia reproducible en pruebas de comparacion de modelos OCR.
- Evaluacion de tecnicas de aumento de datos: el checkpoint documenta el efecto de `pinkas_augment.py` (rotacion A1) sobre un ajuste fino con pocas lineas (108), util para estudiar regimenes de pocos datos en OCR.
- Reproduccion experimental: el repositorio incluye log de entrenamiento, `results.json` y predicciones, lo que permite validar la reproducibilidad de resultados en investigacion academica.
- Integracion en analisis de manuscritos con correccion posterior: combinado con un corrector ortografico o un modelo de lenguaje sobre el dominio del documento para reducir el WER (0,5044 bruto).

## Benchmarks y rendimiento

| Metrica | Valor | Conjunto / condiciones |
|---|---|---|
| CER | 0,1647 | Dev, 3 paginas (108 lineas), contraste estirado, greedy |
| WER | 0,5044 | Dev, 3 paginas (108 lineas), contraste estirado, greedy |

No se han publicado resultados adicionales de benchmarks (MMLU, HumanEval, GSM8K o similares no son aplicables) en la informacion disponible. No hay comparacion con otros modelos en la model card.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. Con 5,33 M de parametros, los pesos en precisión estándar ocupan del orden de decenas de MB (cálculo orientativo a partir del recuento de parámetros; no publicado por el autor).
- GPU recomendadas: no disponibles. Un modelo de este tamaño es ejecutable en CPU y en GPUs de consumo, aunque las cifras concretas de rendimiento no están documentadas.
- Opciones de despliegue: no disponibles. Se proporciona `model.safetensors`; el frame de ejecución (PyTorch u otro) no se declara en la model card.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Arquitectura | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `cyttic/exp42-crnn-hhdaugft-aug-f0k3p-seed44` | 5,33 M | CRNN + CTC | No aplica | CC-BY-NC-SA 4.0 | Hub (0 descargas) |
| `cyttic/optionb-crnn-hhdonly-aug-s42` (modelo base del finetune) | No disponible | CRNN + CTC | No aplica | No disponible en la informacion proporcionada | Hub |
| Otros modelos OCR del Hub o CRNN publicos | No disponible | No disponible | No aplica | No disponible | No disponible |

No hay datos de rendimiento comparativos publicados para esta ficha.

## Limitaciones y advertencias

- Licencia CC-BY-NC-SA 4.0: prohibido el uso comercial sin licencia adicional; cualquier obra derivada debe mantener la misma licencia y el reconocimiento de attrs (ShareAlike).
- Alto WER (0,5044) y CER de 0,1647 sobre solo 108 líneas de desarrollo: rendimiento insuficiente para producción sin revisión humana, y la muestra de evaluación es pequeña.
- Entrenado con solo 108 líneas (3 páginas de adaptación) y ajustado desde otro checkpoint propio: alta dependencia de ese checkpoint base y riesgo de sobreajuste al dominio Pinkas.
- El corpus de entrenamiento (Pinkas) está bajo CC-BY-4.0 y procede de manuscritos históricos; el modelo puede presentar sesgos propios de ese dominio (estilo caligráfico, idioma) y no se garantiza generalización fuera de él.
- No se declara el idioma tal como se solicita en los metadatos del Hub ("Idiomas: no disponibles"); la model card no explicita el idioma de salida.
- No hay pipeline declarado en el Hub, por lo que la capacidad de carga directa mediante `pipeline()` no está garantizada.
- Riesgo de alucinación característico de CTC en OCR: omitir o insertar caracteres en zonas degradadas, no un fallo de coherencia semántica.
- Repo con 0 descargas y 0 likes; tamaño de repo 0.0 GB en metadatos, lo que puede indicar que los artefactos no están completos o que las cifras no se han actualizado.
- No inventar: no hay cuantizaciones declaradas ni benchmarks comparativos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cyttic/exp42-crnn-hhdaugft-aug-f0k3p-seed44
- Modelo base del finetune: https://huggingface.co/cyttic/optionb-crnn-hhdonly-aug-s42
- Dataset citado (Pinkas Dataset, Zenodo 2019, CC-BY-4.0; Rabaev, Kurar Barakat, El-Sana): no se proporciona URL en la informacion disponible.
- Script de aumento de datos citado (`exp42_pinkas/pinkas_augment.py`): no se proporciona URL en la informacion disponible.
- Papers, blogs, repos o demos adicionales: no disponibles.
