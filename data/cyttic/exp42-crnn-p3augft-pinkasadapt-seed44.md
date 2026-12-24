# cyttic/exp42-crnn-p3augft-pinkasadapt-seed44

## Resumen

`exp42-crnn-p3augft-pinkasadapt-seed44` es un punto de control de un experimento de reconocimiento óptico de escritura manuscrita (HWR/OCR) sobre texto histórico en hebreo, publicado por el usuario `cyttic` en Hugging Face. Se trata de un lector CRNN (red convolucional recurrente) con decodificación CTC, afinado a partir del modelo previo `cyttic/exp42-crnn-p3pre-aug-pinkasglyph-llmgen-50k` con la semilla 44 y adaptado a 564 líneas reales procedentes de 18 páginas del corpus Pinkas.

El modelo resuelve la transcripción de líneas de manuscritos históricos del corpus Pinkas, que contiene registros comunitarios judíos. Con 5.329.926 parámetros totales, es un modelo pequeño, orientado a inferencia eficiente y a experimentos de adaptación de dominio sobre un lector preentrenado, no a un uso generalista. Su relevancia es acotada: documenta una iteración concreta de una línea de trabajo de investigación sobre reconocimiento de escritura histórica.

El autor reporta sobre 3 páginas de desarrollo (108 líneas, con estirado de contraste y decodificación voraz) un CER de 0,1055 y un WER de 0,3693. El repositorio incluye los pesos en `safetensors`, `results.json`, `dev_predictions.tsv` y el registro de entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CRNN con decodificacion CTC (lector de lineas de texto manuscrito) |
| Parametros totales | 5.329.926 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (entrenado sobre texto manuscrito del corpus Pinkas) |
| Licencia | cc-by-nc-sa-4.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un lector CRNN con decodificacion CTC, es decir, una red que combina componentes convolucionales para extraer rasgos de la imagen de la linea con una etapa recurrente que modela la secuencia, seguida de una salida CTC que alinea los caracteres sin necesidad de segmentacion previa. No se especifican en la informacion disponible la profundidad, el numero de capas recurrentes, el tipo de celda ni la resolucion de entrada.

El entrenamiento consiste en un ajuste fino (*finetune*) partiendo del punto de control `cyttic/exp42-crnn-p3pre-aug-pinkasglyph-llmgen-50k`, ejecutado con la semilla 44 y sobre 564 lineas reales de 18 paginas adaptadas del corpus Pinkas. Durante el entrenamiento no se aplico aumento de datos (*train-time augmentation: off*). El corpus Pinkas proviene de Rabaev, Kurar Barakat y El-Sana, *The Pinkas Dataset* (Zenodo, 2019, licencia CC-BY-4.0). No se indica el numero de tokens, pasos ni epocas de entrenamiento, ni si hubo tecnicas de optimizacion adicionales.

## Capacidades

- Reconocimiento de lineas de texto manuscrito historico en hebreo procedentes del corpus Pinkas.
- Transcripcion de secuencias de caracteres mediante decodificacion CTC.
- Adaptacion de dominio mediante ajuste fino sobre un pequeno conjunto de lineas reales anotadas.
- Evaluacion reproducible: el repositorio incluye `results.json`, `dev_predictions.tsv` y el registro de entrenamiento.
- Soporte de tool calling, agentes, razonamiento multi-paso, vision general, audio u otras modalidades: no disponible (no es un modelo de lenguaje generalista).
- Capacidad multilingue: no disponible; el autor no declara idiomas soportados.

## Casos de uso

- Digitalizacion de archivos historicos comunitarios: el modelo transcripcion linea a linea documentos manuscritos del corpus Pinkas para construir indices de busqueda y transcripciones editables.
- Extraccion de informacion para investigacion genealogica e historica: el lector CRNN convierte imagenes de paginas manuscritas en texto susceptible de ser anotado y analizado con herramientas de busqueda de nombres y fechas.
- Generacion de transcripciones de referencia (*silver labels*) para preetiquetado: sirve como primer pase sobre imagenes historicas antes de la revision humana, dado su tamano reducido y su coste de inferencia bajo.
- Experimentacion academica sobre adaptacion de dominio: sus 564 lineas reales y su comparacion con el punto de partida permiten evaluar el efecto del ajuste fino con un dataset pequeno.
- Reproducibilidad de resultados de investigacion: el repositorio incluye predicciones y registro de entrenamiento, lo que permite auditar la evaluacion reportada (CER 0,1055 / WER 0,3693 sobre 108 lineas de desarrollo).
- Mejora de pipelines OCR de corpus historicos: integrable como etapa de reconocimiento de lineas dentro de un pipeline mayor que haga deteccion de lineas y postprocesado linguistico, aunque su error de palabra es aun considerable para uso sin revision.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks comparativos (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. El autor reporta unicamente la evaluacion en el conjunto de desarrollo:

| Conjunto | Paginas | Lineas | CER | WER | Decodificacion |
|---|---|---|---|---|---|
| Dev (Pinkas, adaptado) | 3 | 108 | 0,1055 | 0,3693 | Voraz (*greedy*) |

Condiciones indicadas por el autor: imagenes con estirado de contraste (*contrast-stretched*). No se proporcionan resultados de otros modelos en el mismo conjunto, por lo que no es posible establecer una comparativa numerica interna.

## Requisitos de hardware

- Inferencia en CPU: viable por tamano (5,3 M de parametros, aproximadamente 21 MB en float32, 11 MB en float16), aunque no se dispone de metricas medidas de latencia.
- Inferencia en GPU: un modelo de este tamano se ajusta holgadamente en cualquier GPU de consumo; se puede ejecutar en tarjetas como GTX 1660, RTX 3060, RTX 4090 o superiores, y tambien en acceleradores de borde (Jetson, NPU) si se dispone de exportacion.
- VRAM estimada: no disponible en la informacion; por el tamano de los pesos, el requisito es minimo en comparacion con modelos de lenguaje.
- Opciones de despliegue: al ser un CRNN con pesos en safetensors, la carga se realiza tipicamente con PyTorch; no se ofrece integracion con vLLM, llama.cpp, Ollama o TGI, que no aplican a esta arquitectura.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No disponible: la informacion proporcionada no incluye puntos de control comparables de la misma categoria. Como referencia interna, el autor indica que el modelo parte de `cyttic/exp42-crnn-p3pre-aug-pinkasglyph-llmgen-50k`, pero no se dispone de sus metricas ni de otros lectores CRNN del corpus Pinkas para tabular.

| Modelo | Parametros | Contexto | CER (dev) | WER (dev) | Licencia |
|---|---|---|---|---|---|
| exp42-crnn-p3augft-pinkasadapt-seed44 | 5.329.926 | no disponible | 0,1055 | 0,3693 | cc-by-nc-sa-4.0 |
| Alternativas similares | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Licencia CC-BY-NC-SA-4.0: no permite uso comercial y exige atribucion y compartir igual, por lo que no es apta para productos de pago sin autorizacion.
- Sesgos conocidos: no se documenta analisis de sesgo en la informacion disponible.
-Sobreajuste al dominio: el ajuste se realizo con solo 564 lineas de 18 paginas, por lo que la generalizacion a otras colecciones o escribanos es incierta.
- Riesgo de alucinacion: en OCR el riesgo equivalente es la insercion o sustitucion de caracteres; el WER reportado (0,3693) implica que mas de un tercio de las palabras presentan errores y requiere revision humana.
- Limitacion de idioma: el autor no declara idiomas soportados; el modelo se entreno con texto del corpus Pinkas y no hay garantia fuera de el.
- Limitacion de contexto: no disponible.
- Caveat de produccion: el repositorio figura con 0 descargas y 0 likes, sin pipeline declarado, y el tamano del repo se registra como 0.0 GB; conviene verificar la integridad de los artefactos antes de desplegar.
- No se dispone de informacion sobre composicion del dataset de entrenamiento, procedimiento de limpieza ni participacion humana en revision.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/cyttic/exp42-crnn-p3augft-pinkasadapt-seed44
- Modelo base referenciado por el autor: https://huggingface.co/cyttic/exp42-crnn-p3pre-aug-pinkasglyph-llmgen-50k
- Conjunto de datos Pinkas: Rabaev, Kurar Barakat y El-Sana, *The Pinkas Dataset*, Zenodo, 2019 (CC-BY-4.0); no se proporciona el enlace directo en la informacion disponible.
