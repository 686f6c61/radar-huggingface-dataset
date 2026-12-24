# Krishna1710/independent-image-transformer-2m-v0.1

## Resumen

Independent Image Transformer 2M - v0.1 es un modelo de difusion condicional para generacion de imagenes sinteticas, desarrollado por Krishna Kant en el marco de su proyecto de investigacion VRAM-Efficient AI Lab. Se trata de un transformer de 2.062.080 parametros entrenado integramente desde cero, sin emplear modelos preentrenados, codificadores de texto ni autoencoders externos. Genera imagenes RGB de 64 x 64 pixeles que contienen un unico objeto geometrico (circulo, cuadrado, triangulo o rombo) con control explicito sobre forma, color, posicion y tamano.

El modelo resulta relevante como caso de estudio de reproducibilidad e investigacion de diffusion en CPU: el checkpoint ocupa 7,87 MiB en formato safetensors, se ejecuta en FP32 con PyTorch 2.11.0+cpu y completa una generacion de 50 pasos DDIM en 84,14 ms medios con 4 hilos de CPU. No obstante, su alcance es estrictamente academico: no soporta lenguaje natural, no genera fotografias ni video y su generalizacion composicional es imperfecta.

La version 0.1 incluye tres checkpoints (semillas de entrenamiento 130611, 130612 y 130613) publicados por transparencia, con una precisión conjunta media de generalizacion del 52,60% en combinaciones no vistas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de difusion condicional (image transformer), patch size 8 x 8, 4 capas, 6 cabezas de atencion, dimension de embedding 192, condicionamiento global, objetivo de prediccion de imagen limpia x0, 1.000 pasos de difusion, muestreo DDIM determinista |
| Parametros totales | 2.062.080 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica: modelo de generacion de imagen, no de texto) |
| Tipos de cuantizacion | no disponible (los checkpoints se distribuyen y ejecutan en FP32) |
| Idiomas soportados | no disponibles (el modelo no procesa texto ni lenguaje natural) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (7,87 MiB por checkpoint) |

## Arquitectura y entrenamiento

El modelo es un transformer de difusion condicional que opera sobre parches de 8 x 8 pixeles de imagenes RGB de 64 x 64, con dimension de embedding de 192, 4 capas y 6 cabezas de atencion. Utiliza condicionamiento global para introducir las condiciones de forma, color, coordenadas X e Y y radio, y se entrena con el objetivo de prediccion directa de la imagen limpia (x0) sobre un proceso de difusion de 1.000 pasos. La inferencia emplea muestreo DDIM determinista en 50 pasos a precision FP32.

El entrenamiento se realizo desde cero, sin pesos preentrenados externos, sobre un conjunto de 12.288 imagenes de entrenamiento, 2.816 de validacion y 2.816 de test final. Se ejecutaron 30.000 actualizaciones de optimizador por modelo con tamano de lote 64, tasa de aprendizaje 0,0003 y weight decay 0,01, usando autocast BF16 con pesos FP32 sobre una NVIDIA GeForce RTX 5070. El experimento completo evaluo cinco arquitecturas de condicionamiento y tres semillas (130611, 130612 y 130613), con un total de 42.240 generaciones en el test final. No se documenta el uso de RLHF, DPO ni tecnicas de refinamiento por preferencias.

## Capacidades

- Generacion de imagenes sinteticas RGB de 64 x 64 con un unico objeto geometrico.
- Condicionamiento explicito sobre forma (circulo, cuadrado, triangulo, rombo), color (rojo, verde, azul, amarillo), coordenada X (16,75 a 47,25 px), coordenada Y (18,75 a 45,25 px) y radio (5,5 a 12,5 px).
- Muestreo determinista reproducible mediante DDIM con semilla de ruido controlada.
- Inferencia exclusiva en CPU con PyTorch, verificada sin soporte CUDA.
- No dispone de codificador de texto: no acepta prompts en lenguaje natural.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso.
- No dispone de capacidades multilingues, de vision por comprension, audio ni modo de razonamiento.

## Casos de uso

- Investigacion de diffusion en CPU: permite experimentar con transformers de difusion y muestreo DDIM sin GPU, con generaciones de 84,14 ms en 4 hilos, ideal para validar pipelines de investigacion en equipos modestos.
- Benchmarking de condicionamiento espacial: el modelo expone metricas de precision conjunta por particion (vistas, apariencia no vista, espacial no vista, interpolacion espacial), lo que permite evaluar arquitecturas de condicionamiento con un protocolo reproducible.
- Docencia y demostraciones educativas: su tamano de 2 millones de parametros y su peso de 7,87 MiB lo hacen adecuado para explicar el funcionamiento interno de un transformer de difusion paso a paso en aula.
- Generacion de datos sinteticos controlados: puede producir conjuntos de imagenes con forma, color y posicion etiquetados de forma exacta para entrenar o validar modelos auxiliares de vision o detectores de objetos geometricos.
- Estudios de reproducibilidad: la inclusion de tres checkpoints con semillas distintas (130611, 130612, 130613) y de diferencias de precision conjunta del 72,27%, 33,98% y 51,56% permite analizar la varianza entre semillas de entrenamiento.
- Pruebas de regresion de infraestructura de inferencia: la verificacion CPU reporta 12/12 coincidencias exactas en punto flotante, 12/12 en pixeles y 12/12 en repeticiones deterministas, util para validar entornos de ejecucion reproducibles.

## Benchmarks y rendimiento

Precision conjunta media en el test final a traves de los tres checkpoints publicados:

| Particion de test | Precision conjunta |
|---|---:|
| Combinaciones vistas | 99,90% |
| Apariencia no vista (held-out appearance) | 56,71% |
| Espacial no vista (held-out spatial) | 98,50% |
| Conjunta no vista (held-out joint) | 52,60% |
| Interpolacion espacial | 97,66% |

Precision de generalizacion conjunta por semilla de entrenamiento:

| Semilla de entrenamiento | Precision de generalizacion conjunta |
|---|---:|
| 130611 | 72,27% |
| 130612 | 33,98% |
| 130613 | 51,56% |

La precision conjunta exige satisfacer simultaneamente los requisitos de validez, forma, color, posicion, tamano y solapamiento con el objetivo. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, FID, IS) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica; el modelo esta disenado y verificado para ejecucion en CPU sin CUDA. El checkpoint pesa 7,87 MiB en FP32.
- GPU recomendadas: no disponibles; el entrenamiento se realizo en una NVIDIA GeForce RTX 5070, pero no se documenta el uso de GPU para inferencia.
- Cabe en GPU consumer: si, por tamano (2 millones de parametros), aunque no se han publicado pruebas de inferencia en GPU.
- Opciones de despliegue: PyTorch 2.11.0+cpu con numpy 2.5.5, Pillow 13.0.0 y safetensors 0.8.0 en un entorno Python 3.12.10. No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: 84,14 ms de generacion media en CPU con 4 hilos, excluyendo carga del modelo y preparacion del entorno. El resultado es especifico del hardware probado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / resolucion | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Independent Image Transformer 2M v0.1 | 2,06 M | 64 x 64 RGB | Precision conjunta 52,60% en held-out joint | Apache 2.0 | Publico en Hugging Face (1 like, 0 descargas) |
| Alternativas comparables en la misma categoria | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de informacion sobre modelos comparables del mismo autor, tamano o protocolo de evaluacion. La model card indica explicitamente que no se ha establecido la superioridad sobre modelos de proposito general ni la novedad arquitectonica.

## Limitaciones y advertencias

- Restringido a imagenes sinteticas de un unico objeto geometrico; no genera escenas complejas, fotografias realistas ni video.
- Sin codificador de texto: no acepta instrucciones en lenguaje natural, solo condiciones numericas y categoricas.
- Generalizacion composicional imperfecta: la precision en held-out joint cae al 52,60% y la de held-out appearance al 56,71%.
- Alta varianza entre semillas de entrenamiento: la precision conjunta oscila entre el 33,98% y el 72,27% segun el checkpoint.
- Riesgo de alucinacion: no aplica en el sentido textual, pero el modelo puede producir salidas que no cumplen las condiciones solicitadas o con solapamientos incorrectos.
- No todas las combinaciones de condiciones soportadas estan igualmente bien aprendidas, segun reconoce el autor.
- No se garantiza equivalencia bit a bit entre plataformas.
- El rendimiento depende del hardware; la verificacion CPU es especifica del entorno probado.
- La licencia Apache 2.0 permite uso comercial del material desarrollado de forma independiente, pero las dependencias de terceros conservan sus propias licencias.
- No se ha establecido la novedad arquitectonica ni la superioridad frente a modelos de proposito general, por lo que no es apto como componente de produccion sin una evaluacion adicional.

## Enlaces

- Hugging Face: https://huggingface.co/Krishna1710/independent-image-transformer-2m-v0.1
- Repositorio de evaluacion: benchmarks/p1_evaluation_summary.json (referenciado en la model card)
- Verificacion CPU: benchmarks/clean_cpu_verification.json (referenciado en la model card)
- Script de inferencia: inference.py (incluido en el repositorio)
- Licencia: LICENSE (Apache 2.0, incluida en el repositorio)
