# Gabriel/diffu-htr-page-prep

## Resumen

`Gabriel/diffu-htr-page-prep` es un paquete de tres modelos pequenos de preprocesado de imagenes de documentos manuscritos, disenado como paso previo a un lector de texto (OCR/HTR) llamado `Gabriel/diffu-nemotron-parse-htr`, que solo trabaja con paginas individuales y enderezadas. El paquete resuelve tres problemas concretos: detectar si un escaneo es una apertura de dos paginas y donde esta el pliegue (gutter), determinar la orientacion de la pagina (0, 90, 180 o 270 grados) y, opcionalmente, clasificar el tipo de contenido mediante cabezas de regresion logistica sobre vectores de DINOv3 y TIPSv2. Esta entrenado con escaneos del Archivo Nacional de Suecia (Riksarkivet) de los siglos XVII a XX.

El modelo es relevante porque las metricas presentadas por el autor muestran que leer una apertura sin cortar produce un 7,80 % de tasa de error de caracteres (CER) frente al 3,45 % si se cortan las dos paginas y se leen por separado (7 aperturas con verdad humana); en 150 aperturas evaluadas contra etiquetas de un lector anterior, la diferencia es de 21,3 % frente a 13,1 %. Se trata, por tanto, de un componente de infraestructura de bajo coste computacional (los modelos de gutter y orientacion son CNN de 0,21 M y 0,19 M parametros que corren en CPU) que mejora de forma medible la calidad del pipeline de lectura de archivo historico.

El repositorio ocupa 0,0 GB y contiene pesos en `safetensors` y `npz`, ademas de scripts (`page_prep.py`, `ray_pipeline.py`) para ejecutar el preprocesado en local o encadenado con servidores vLLM mediante Ray Data. No se dispone de informacion sobre licencia ni sobre el numero total de parametros del clasificador (que depende de los backbones DINOv3 y TIPSv2 externos).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Tres componentes: (1) cabezas de regresion logistica sobre vectores de DINOv3 y TIPSv2; (2) CNN de 0,21 M de parametros para deteccion de gutter; (3) CNN de 0,19 M de parametros para orientacion |
| Parametros totales | No disponible (los modelos de gutter y orientacion suman 0,40 M; el clasificador depende de los backbones externos DINOv3 y TIPSv2) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelos de vision; entrada de 384 x 256 y 256 x 256 en escala de grises) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Sueco (`sv`) |
| Licencia | No disponible |
| Formato de pesos | `safetensors` (gutter y orientacion) y `npz` (cabezas de clasificacion) |

## Arquitectura y entrenamiento

El paquete se organiza en tres pasos secuenciales. El primero, opcional, clasifica el escaneo mediante cabezas de regresion logistica entrenadas sobre vectores de dos backbones de vision: DINOv3 (`facebook/dinov3-vitl16-pretrain-lvd1689m`, con acceso restringido) y TIPSv2 (`google/tipsv2-l14`). Estas cabezas predicen tres atributos: `table` (tipo de tabla o contenido), `kind` (tipo de texto, por ejemplo `handwritten_text`) y `layout` (por ejemplo `opening_both_pages_written`). El segundo paso es una CNN de 0,21 M de parametros que procesa una miniatura en escala de grises de 384 x 256 y devuelve, para cada una de 96 columnas, la probabilidad de que el pliegue (gutter) se encuentre en esa posicion; la mejor columna entre el 15 % y el 85 % del ancho es la respuesta y, a partir de una puntuacion de 0,5, el escaneo se corta por ahi. El tercer paso es una CNN de 0,19 M de parametros sobre miniaturas de 256 x 256 que estima el giro de la pagina (0, 90, 180 o 270 grados) junto con su probabilidad.

El entrenamiento se realizo sobre escaneos del Archivo Nacional de Suecia (Riksarkivet) de los siglos XVII a XX. La CNN de gutter se entreno con aperturas en las que ambas paginas contienen lineas etiquetadas, de modo que el corte se situa entre el texto de ambas. No se dispone de informacion sobre el numero de tokens, la composicion exacta del dataset, ni sobre el uso de tecnicas de ajuste como RLHF o DPO (no aplicables en un modelo de vision de este tipo). Como innovacion practica, el paquete incluye un umbral configurable (`--turn-from`, por defecto 0,9) para decidir cuando aplicar el giro detectado, y un pipeline en Ray Data (`ray_pipeline.py`) que encadena clasificacion, preparacion y lectura con servidores vLLM.

## Capacidades

- Deteccion de aperturas de dos paginas y localizacion del pliegue (gutter) con una puntuacion de confianza por columna.
- Corte automatico de la apertura en dos paginas individuales cuando la puntuacion de gutter es al menos 0,5.
- Estimacion de la orientacion de la pagina (0, 90, 180 o 270 grados) con probabilidad asociada.
- Clasificacion opcional del tipo de contenido: `table`, `kind` y `layout`.
- Generacion de imagenes de pagina recortadas y enderezadas en formato JPEG.
- Salida estructurada en JSON por pagina (campos `scan`, `page`, `side`, `gutter_score`, `gutter_x`, `turn`, `turn_p`).
- Integracion con pipelines distribuidos mediante Ray Data y servidores vLLM.
- Procesamiento por lotes de carpetas de escaneos, con salida en Parquet.
- No soporta generacion de texto, razonamiento, codigo ni matematicas: es un modelo de vision para preprocesado.

## Casos de uso

- Digitalizacion masiva de fondos de archivo historico: el paquete corta automaticamente las aperturas de dos paginas y endereza cada pagina antes de pasarla a un lector HTR, reduciendo el CER de forma medible (7,80 % a 3,45 % en las 7 aperturas con verdad humana citadas).
- Pipeline de OCR/HTR en produccion con Ray Data: `ray_pipeline.py` encadena clasificacion (GPU, opcional), preparacion (CPU) y lectura (servidores vLLM) y escribe los resultados en Parquet, lo que permite procesar carpetas completas de escaneos con paralelismo por etapas.
- Filtrado previo de material no apto: el clasificador identifica escaneos que no son texto manuscrito corrido (por ejemplo, tablas) y los marca con `finish: "not read"`, evitando que el lector procese imagenes para las que no esta entrenado.
- Normalizacion de orientacion en colecciones heterogeneas: la CNN de orientacion detecta paginas giradas 90, 180 o 270 grados y las endereza antes de la lectura, algo habitual en escaneos de archivo de los siglos XVII a XX.
- Investigacion en humanidades digitales: investigadores que necesitan transcribir corpus suecos historicos pueden usar el paquete como paso previo reproducible y de bajo coste (CPU) antes de aplicar un modelo de lectura.
- Integracion en sistemas de gestion documental: el script `page_prep.py` expone una API en Python (`pp.Gutter()`, `pp.Orientation()`, `pp.Classifier()`, `pp.prepare()`) que permite incorporar el preprocesado a cualquier flujo existente sin levantar servidores.
- Evaluacion comparativa de lectores HTR: al separar el preprocesado del lector, permite medir el impacto del corte y el enderezado sobre distintos modelos de lectura con las mismas imagenes de entrada.

## Benchmarks y rendimiento

Los unicos datos de rendimiento publicados en la informacion disponible son las tasas de error de caracteres (CER) del lector `Gabriel/diffu-nemotron-parse-htr` con y sin el preprocesado:

| Condicion | CER (7 aperturas, verdad humana) | CER (150 aperturas, etiquetas de lector anterior) |
|---|---|---|
| Apertura leida sin cortar | 7,80 % | 21,3 % |
| Dos paginas cortadas y leidas por separado | 3,45 % | 13,1 % |

No se han publicado resultados de benchmarks propios (exactitud de deteccion de gutter, exactitud de orientacion o del clasificador) en la informacion disponible. El autor indica que la etapa de preparacion se probo en 20 escaneos (38 paginas) en CPU y que la etapa de lectura se probo contra un servidor simulado (stub); no se ha ejecutado el pipeline completo contra un servidor vLLM real ni la etapa de clasificacion dentro de Ray en GPU (el clasificador si se probo en CPU).

## Requisitos de hardware

- VRAM estimada para inferencia: los modelos de gutter (0,9 MB) y orientacion (0,8 MB) corren en CPU; el clasificador requiere los backbones DINOv3 y TIPSv2 en GPU en la practica, aunque el autor indica que el clasificador se probo en CPU.
- GPU recomendadas: no se especifican modelos concretos; el clasificador necesita acceso a `facebook/dinov3-vitl16-pretrain-lvd1689m` (restringido) y ejecuta el codigo de `google/tipsv2-l14`.
- Cabe en GPU de consumo: si, para el clasificador (backbones ViT-L/16 y ViT-L/14); los modelos de gutter y orientacion no necesitan GPU.
- Opciones de despliegue: scripts locales (`page_prep.py`), API Python, y pipeline distribuido con Ray Data (`ray_pipeline.py`) que se conecta a servidores vLLM del lector. Dependencias: `torch`, `numpy`, `pillow`, `safetensors`, `huggingface_hub`; para el clasificador, `transformers` y `sentencepiece`; para el pipeline, `ray[data]`, `httpx` y `pandas`.
- Latencia y throughput estimados: no disponibles. El pipeline se disena con `--in-flight 128` y un actor de lectura por servidor vLLM, y el autor cita una medicion de 2.000 paginas con 128 peticiones en vuelo en `ray_read.py`, pero no se publican tiempos concretos.

## Comparativa con modelos similares

No se dispone de informacion sobre modelos comparables en la busqueda web realizada (los resultados obtenidos no guardan relacion con el modelo). Los unicos modelos relacionados citados en la model card son:

| Modelo | Relacion | Parametros | Contexto | Licencia |
|---|---|---|---|---|
| Gabriel/diffu-htr-page-prep | Este modelo (preprocesado) | 0,40 M (CNN) + cabezas sobre backbones | No aplica | No disponible |
| Gabriel/diffu-nemotron-parse-htr | Lector HTR al que alimenta | No disponible | No disponible | No disponible |
| facebook/dinov3-vitl16-pretrain-lvd1689m | Backbone del clasificador | No disponible | No disponible | No disponible (acceso restringido) |
| google/tipsv2-l14 | Backbone del clasificador | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Sesgos conocidos: el modelo esta entrenado exclusivamente con escaneos del Archivo Nacional de Suecia (Riksarkivet) de los siglos XVII a XX; su comportamiento en otros fondos, idiomas o epocas no esta documentado.
- Riesgo de alucinacion: no aplica en el sentido generativo, pero la deteccion de gutter y orientacion puede fallar en escaneos con ruido, dobleces atipicos o paginas en blanco; el umbral de 0,5 para el corte y el de 0,9 para el giro son parametros que conviene ajustar por coleccion.
- Limitaciones de contexto o idioma: solo sueco (`sv`); el clasificador depende de dos backbones externos, uno de ellos con acceso restringido (`facebook/dinov3-vitl16-pretrain-lvd1689m`), lo que condiciona la reproducibilidad.
- Restricciones de licencia: la licencia no esta disponible en la informacion proporcionada; no se puede confirmar el uso comercial sin consultar al autor.
- Caveats para produccion: el pipeline no se ha ejecutado de extremo a extremo contra un servidor vLLM real, y la etapa de clasificacion dentro de Ray en GPU no se ha probado; el lector no procesa tablas y el pipeline no incluye un modelo de tablas (es un paso separado fuera de este repositorio).
- El repositorio ocupa 0,0 GB y tiene 0 descargas y 0 likes, lo que sugiere un proyecto reciente o poco difundido; conviene validar su comportamiento en datos propios antes de adoptarlo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Gabriel/diffu-htr-page-prep
- Lector HTR asociado: https://huggingface.co/Gabriel/diffu-nemotron-parse-htr
- Backbone DINOv3: https://huggingface.co/facebook/dinov3-vitl16-pretrain-lvd1689m
- Backbone TIPSv2: https://huggingface.co/google/tipsv2-l14
- Seccion de servicio del lector: https://huggingface.co/Gabriel/diffu-nemotron-parse-htr#serving-it-faster
