# Krishna1710/independent-image-transformer-2m-v0.1

## Resumen

Independent Image Transformer 2M v0.1 es un difusor de imagenes condicional, de arquitectura transformer y 2.062.080 parametros, desarrollado desde cero por Krishna Kant en el marco del proyecto de investigacion VRAM-Efficient AI Lab. Genera imagenes RGB de 64 x 64 pixeles que contienen un unico objeto geometrico controlado mediante condiciones globales (forma, color, posicion y radio), sin emplear modelos preentrenados externos, codificadores de texto ni autocodificadores.

El modelo esta pensado como banco de pruebas reproducible para investigacion en difusion ligera, experimentacion con transformers pequenos y evaluacion de condicionamiento espacial. Su interes actual radica en que es completamente ejecutable en CPU (84,14 ms por generacion media con 4 hilos), se distribuye en safetensors con 7,87 MiB por checkpoint y publica tres semillas de entrenamiento junto con su evaluacion completa, lo que permite analizar la varianza entre inicializaciones.

Los resultados muestran una generalizacion heterogenea: 99,90 % de precision conjunta en combinaciones vistas frente a 56,71 % en apariencia retenida y 52,60 % en combinacion conjunta retenida, con una precision de generalizacion entre semillas que oscila entre el 33,98 % y el 72,27 %. Es, por tanto, una base experimental, no un generador de imagenes de proposito general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de difusion condicional (objetivo de prediccion de imagen limpia x0) |
| Parametros totales | 2.062.080 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (no hay contexto textual; ventana de atencion sobre parches de 8 x 8 en 64 x 64 px) |
| Tipos de cuantizacion | No disponible; el autor documenta inferencia en FP32 |
| Idiomas soportados | No disponibles (no tiene codificador de texto) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (7,87 MiB por checkpoint) |

Otras especificaciones declaradas por el autor: resolucion 64 x 64 RGB, patch size 8 x 8, dimension de embedding 192, 4 capas de transformer, 6 cabezas de atencion, 1.000 pasos de difusion, muestreo DDIM determinista con 50 pasos de inferencia y condicionamiento global.

## Arquitectura y entrenamiento

Se trata de un diffusion transformer pequeno que opera directamente sobre parches de 8 x 8 pixeles con dimension de embedding de 192 y 4 capas de 6 cabezas de atencion. La difusion usa 1.000 pasos de ruido y un objetivo de prediccion de la imagen limpia x0, con condicionamiento global de las variables de control y muestreo DDIM determinista de 50 pasos. Todo el entrenamiento se realizo desde cero, sin pesos preentrenados externos, sin codificador de texto y sin autocodificador latente.

El conjunto de datos es sintetico: 12.288 imagenes de entrenamiento, 2.816 de validacion y 2.816 de test final. Cada modelo recibio 30.000 actualizaciones de optimizador con batch de 64, tasa de aprendizaje 0,0003, weight decay 0,01 y autocast en BF16 con pesos en FP32, sobre una NVIDIA GeForce RTX 5070. Se entrenaron y liberaron tres semillas (130611, 130612 y 130613); la evaluacion completa abarco cinco arquitecturas de condicionamiento, tres semillas y 42.240 generaciones en el test final. El autor indica que la novedad arquitectonica no esta establecida.

## Capacidades

- Generacion de imagenes sinteticas de 64 x 64 RGB con un unico objeto geometrico condicionado por forma, color, posicion y tamano.
- Formas soportadas: circulo, cuadrado, triangulo y rombo.
- Colores soportados: rojo, verde, azul y amarillo.
- Control espacial en pixeles: X de 16,75 a 47,25; Y de 18,75 a 45,25; radio de 5,5 a 12,5.
- Muestreo determinista: DDIM con 50 pasos y resultados repetibles (12/12 coincidencias exactas por semilla y por pixel en la verificacion en CPU).
- No dispone de generacion de texto, razonamiento, codigo, matematicas, vision de entrada, tool calling, soporte de agentes ni capacidades multilingues; el condicionamiento es numerico y categorico, no en lenguaje natural.

## Casos de uso

- Investigacion de difusion en CPU: permite ejecutar un pipeline completo de generacion en entornos sin GPU con 84,14 ms por imagen media, util para experimentos que requieren muchas iteraciones y no dependen de latencia.
- Validacion de tecnicas de muestreo: los 50 pasos DDIM deterministas con coincidencia exacta hacen al modelo adecuado para comparar schedulers, pasos y ruido semilla sin ruido estocastico que contamine la medicion.
- Bancos de pruebas de condicionamiento espacial: el rango continuo de coordenadas y radio permite medir errores de localizacion y escalado de forma controlada.
- Aprendizaje y demostraciones docentes: el repo incluye script de inferencia, ejemplos por semilla y pesos de 7,87 MiB, lo que permite explicar difusion y transformers sin depender de infraestructura.
- Estudio de reproducibilidad: el autor documenta preinstalacion exacta (PyTorch 2.11.0+cpu, NumPy 2.5.5, Pillow 13.0.0, safetensors 0.8.0), hilos de CPU y verificacion de coincidencia bit a bit, ideal para trabajos de replicacion.
- Generacion de datos sinteticos etiquetados: al controlar forma, color, posicion y radio se pueden producir conjuntos de imagenes con atributos conocidos para validar modelos de vision o pipelines de deteccion.
- Analisis de varianza entre semillas: la liberacion de tres checkpoints con precisiones de generalizacion de 72,27 %, 33,98 % y 51,56 % permite estudiar sensibilidad a la inicializacion con resultados publicos.

## Benchmarks y rendimiento

Evaluacion en el test final, promediada sobre los tres checkpoints liberados. La precision conjunta exige cumplir a la vez validez, forma, color, posicion, tamano y no solapamiento con el objetivo:

| Particion de test | Precision conjunta |
|---|---:|
| Combinaciones vistas | 99,90 % |
| Apariencia retenida | 56,71 % |
| Espacial retenida | 98,50 % |
| Conjunta retenida | 52,60 % |
| Interpolacion espacial | 97,66 % |

Precision de generalizacion conjunta por semilla de entrenamiento:

| Semilla | Precision de generalizacion conjunta |
|---|---:|
| 130611 | 72,27 % |
| 130612 | 33,98 % |
| 130613 | 51,56 % |

Verificacion de inferencia solo en CPU (Python 3.12.10, PyTorch 2.11.0+cpu, 4 hilos, sin CUDA): tiempo medio de generacion de 84,14 ms, 12/12 coincidencias exactas en coma flotante, 12/12 en pixeles, 12/12 en repeticiones deterministas y diferencia numerica maxima observada de cero. Los tiempos excluyen la carga del modelo y la preparacion del entorno. No se publican MMLU, HumanEval, GSM8K ni comparativas numericas frente a otros modelos.

## Requisitos de hardware

- Inferencia en CPU: validada en un entorno con 4 hilos a 84,14 ms por imagen, sin soporte CUDA.
- VRAM en GPU: no disponible; con 2.062.080 parametros en FP32 el peso ocupa 7,87 MiB, por lo que la huella es marginal en cualquier GPU consumer.
- GPU recomendadas: no disponibles para este modelo; el entrenamiento se realizo en una NVIDIA GeForce RTX 5070.
- Cabe en GPU consumer: si, con FP32 y sin cuantizacion, dado el tamano de 7,87 MiB por checkpoint.
- Despliegue: PyTorch puro con script `inference.py` incluido. No hay soporte declarado para vLLM, TGI, Ollama ni llama.cpp (no se publican pesos GGUF).
- Latencia y throughput: 84,14 ms por generacion en CPU con 4 hilos; throughput en GPU no disponible.
- Precision: FP32; el autor advierte de que la equivalencia bit a bit entre plataformas no esta garantizada y que el rendimiento depende del hardware.

## Comparativa con modelos similares

| Modelo | Parametros | Resolucion / tarea | Condicionamiento | Licencia | Notas |
|---|---|---|---|---|---|
| Independent Image Transformer 2M v0.1 (este) | 2.062.080 | 64 x 64 RGB, objeto unico | Global numerico (forma, color, X, Y, radio) | Apache 2.0 | 3 checkpoints, ejecutable en CPU |
| Multi-Object Diffusion Transformer 2M v0.1 | 2M (segun el nombre del repo) | Objetos multiples | Espacial multiobjeto | No disponible | Continuacion del mismo laboratorio; datos no verificados en esta ficha |
| Modelos de difusion de proposito general | No disponible | Imagen natural | Texto | Diversas | No hay comparativa numerica publicada por el autor |

El autor declara explicitamente que no esta establecida la superioridad frente a modelos de proposito general y que la novedad arquitectonica no se ha demostrado. No se dispone de comparativas cuantitativas con alternativas del mismo tamano. Para el resto de la categoria, "no disponible".

## Limitaciones y advertencias

- Restringido a imagenes sinteticas con un unico objeto geometrico; no genera fotografias realistas ni video.
- Sin codificador de texto en lenguaje natural: las condiciones son categorias y rangos numericos fijos.
- Generalizacion composicional imperfecta: 56,71 % en apariencia retenida y 52,60 % en combinatoria retenida, frente al 99,90 % en combinaciones vistas.
- Alta varianza entre semillas: la precision de generalizacion conjunta va del 33,98 % al 72,27 %, por lo que la eleccion de checkpoint es critica.
- No todas las combinaciones soportadas estan igual de bien aprendidas.
- La correspondencia bit a bit entre plataformas no esta garantizada; los tiempos dependen del hardware de prueba.
- Novedad arquitectonica no establecida y superioridad frente a modelos generales no demostrada.
- Licencia Apache 2.0 sobre el material desarrollado por el autor; las dependencias de terceros mantienen sus propias licencias.
- No se han documentado sesgos sociales ni riesgos de generacion danina, dado que el dominio de salida es geometrico y acotado; no obstante, no hay auditoria independiente publicada.
- Uso en produccion no recomendado: el autor lo enmarca como proyecto de investigacion y no publica garantias de estabilidad, soporte ni mantenimiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Krishna1710/independent-image-transformer-2m-v0.1
- Paper relacionado (preprint): https://doi.org/10.21203/rs.3.rs-12242851/v1
- Evidencia experimental multiobjeto: https://doi.org/10.5281/zenodo.25748252
- Multi-Object Diffusion Transformer 2M v0.1: https://huggingface.co/Krishna1710/multi-object-diffusion-transformer-2m-v0.1
- ORCID del autor: https://orcid.org/0009-0005-5629-5770
- Archivos de evaluacion citados en la model card: `benchmarks/p1_evaluation_summary.json` y `benchmarks/clean_cpu_verification.json` (dentro del repositorio)
