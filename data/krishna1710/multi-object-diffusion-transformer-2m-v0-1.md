# Krishna1710/multi-object-diffusion-transformer-2m-v0.1

## Resumen

Multi-Object Diffusion Transformer 2M v0.1 es un modelo de difusion basado en transformer, desarrollado por Krishna Kant como investigacion independiente, entrenado desde cero para la generacion de imagenes geometricas estructuradas de dos objetos sobre fondo sintetico a 64 x 64 pixeles RGB. No es un generador texto-a-imagen de proposito general: es un banco de pruebas controlado para estudiar el condicionamiento espacial en modelos de difusion.

El modelo tiene 2.060.928 parametros, 4 capas, 6 cabezas de atencion y dimension de embedding de 192, con patches de 8 x 8 y 1.000 pasos de difusion (50 pasos DDIM en inferencia). Se distribuye en tres checkpoints independientes (semillas 1307411, 1307412 y 1307413), cada uno en un fichero SafeTensors FP32 de 7,87 MiB, sin ensemble entre ellos.

Su relevancia es metodologica: el autor compara cuatro variantes de condicionamiento con el mismo numero de parametros sobre 22.464 generaciones evaluadas, y documenta que el condicionamiento espacial sin vinculo (unbound spatial conditioning) alcanza un 100 % de acierto en el endpoint principal de pares joint-split, frente al 85,07 % del condicionamiento prefix-only. Publicado el 25 de diciembre de 2026 y actualizado el 29 de diciembre de 2026, el repositorio registra 0 descargas y 1 like en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Diffusion transformer (DiT) con condicionamiento espacial unbound |
| Parametros totales | 2.060.928 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (checkpoints publicados en FP32) |
| Idiomas soportados | No disponibles (modelo de generacion de imagen, sin interfaz de texto) |
| Licencia | Apache 2.0 |
| Formato de pesos | SafeTensors (FP32, 7,87 MiB por checkpoint) |

Especificaciones adicionales declaradas en la model card:

| Parametro | Valor |
|---|---|
| Resolucion de imagen | 64 x 64 RGB |
| Capas / cabezas / dimension de embedding | 4 / 6 / 192 |
| Tamano de patch | 8 x 8 |
| Pasos de difusion / pasos DDIM | 1.000 / 50 |
| Objetivo de entrenamiento | Error cuadratico medio sobre x0 |
| Optimizador | AdamW |
| Learning rate / weight decay | 0,0003 / 0,01 |
| Batch / pasos de entrenamiento | 64 / 30.000 |
| Precision de entrenamiento | Pesos FP32, autocast BF16 en CUDA |
| Datos de entrenamiento | Imagenes geometricas generadas proceduralmente |
| Inicializacion preentrenada | Ninguna |

## Arquitectura y entrenamiento

El modelo es un diffusion transformer compacto entrenado desde cero, sin inicializacion preentrenada. Procesa imagenes de 64 x 64 RGB divididas en patches de 8 x 8, con 4 capas de transformer, 6 cabezas de atencion y dimension de embedding de 192. El condicionamiento es espacial y no ligado (unbound spatial conditioning): las apariencias de los objetos se asocian a campos espaciales sin vincular cada embedding a un objeto concreto. La difusion usa 1.000 timesteps durante el entrenamiento y 50 pasos DDIM en inferencia, con objetivo de error cuadratico medio sobre la prediccion de x0.

El entrenamiento se realizo durante 30.000 pasos con batch de 64, optimizador AdamW, learning rate de 0,0003, weight decay de 0,01 y autocast BF16 sobre CUDA con pesos en FP32. Los datos son imagenes geometricas generadas proceduralmente, no datos naturales. El autor publica tres semillas independientes (1307411, 1307412, 1307413), cada una con su checkpoint, y aclara explicitamente que no forman un ensemble y que la semilla 1307411 es la predeterminada sin que ello implique superioridad.

La innovacion evaluada es el diseno del condicionamiento: el experimento compara cuatro arquitecturas con el mismo numero de parametros (prefix-only, global conditioning, unbound spatial conditioning y object-bound spatial conditioning) bajo tres semillas y checkpoints bloqueados a 30.000 pasos. El contraste principal fue nulo: las dos variantes espaciales empataron en 288/288 pares, por lo que el condicionamiento object-bound no demostro mejora sobre el unbound.

## Capacidades

- Generacion de imagenes sinteticas de 64 x 64 RGB con exactamente dos objetos geometricos por imagen.
- Formas soportadas: circulo, cuadrado, triangulo y rombo.
- Colores soportados: rojo, verde, azul y amarillo.
- Control posicional explicito por objeto: forma, color, coordenada x, coordenada y y radio en pixeles.
- Restricciones geometricas aplicadas en el runtime: radios entre 6 y 10; cada centro debe cumplir radio <= coordenada < 64 - radio; distancia de Chebyshev entre centros al menos la suma de radios mas cuatro pixeles.
- Inferencia determinista en CPU en el entorno probado, con paridad exacta frente a la referencia standalone.
- Ejecucion en CPU (con hilos configurables de PyTorch) y en GPU NVIDIA CUDA.
- No soporta texto-a-imagen, tool calling, function calling, agentes, razonamiento multi-paso, vision de entrada, audio ni capacidades multilingues.

## Casos de uso

- Generacion de datos sinteticos etiquetados para entrenar o depurar modelos de vision: el runtime acepta una escena JSON con forma, color y coordenadas exactas, de modo que cada imagen generada lleva su anotacion perfecta sin etiquetado manual.
- Pruebas de regresion de pipelines de difusion: al ser determinista en CPU y con salida reproducible, sirve como fixture verificable para detectar cambios no deseados en una implementacion de sampling DDIM.
- Investigacion sobre condicionamiento espacial: el codigo y los cuatro conjuntos de resultados permiten replicar la comparativa entre condicionamiento prefix-only, global y espacial con el mismo presupuesto de parametros.
- Benchmarking de hardware de inferencia: con 2,06 M de parametros y 41-61 MiB de VRAM pico asignada, es util para medir el escalado de throughput por batch entre CPU y GPU sin que el modelo sature la memoria.
- Validacion de portabilidad numerica entre dispositivos: el autor documenta las diferencias CPU-GPU (188 de 24.576 pixeles RGB con diferencia maxima de 1 nivel en un canal de 8 bits), lo que convierte al modelo en una sonda para estudiar no determinismo en kernels de difusion.
- Docencia y prototipado de diffusion transformers: la arquitectura de 4 capas y la API de escenas JSON permiten explicar el flujo completo (patching, embedding de timestep, condicionamiento, muestreo DDIM) en un coste computacional minimo.

## Benchmarks y rendimiento

Evaluacion comparativa de arquitecturas (cuatro variantes con el mismo numero de parametros, tres semillas, checkpoints a 30.000 pasos, FP32 en CPU, 50 pasos DDIM, 22.464 generaciones en total):

| Arquitectura | Precision emparejada joint-split | Imagenes superadas (todas las divisiones) |
|---|---:|---:|
| Prefix-only | 85,07 % | 5.102 / 5.616 |
| Global conditioning | 97,57 % | 5.569 / 5.616 |
| Unbound spatial conditioning | 100 % | 5.616 / 5.616 |
| Object-bound spatial conditioning | 100 % | 5.614 / 5.616 |

El endpoint primario comprende 96 pares joint-split por semilla (288 por arquitectura); las dos variantes espaciales superaron 288/288 pares y el contraste primario fue de cero puntos porcentuales. Unbound fue la variante seleccionada para despliegue tras la evaluacion.

Rendimiento de inferencia (RTX 5070, FP32, TF32 desactivado, 50 pasos DDIM; CPU con cuatro hilos de PyTorch; tres semillas, dos calentamientos y cinco iteraciones medidas por semilla y batch; 90 llamadas cronometradas y 945 imagenes por dispositivo):

| Batch | Imagenes/s en CPU | Imagenes/s en GPU | Aceleracion en el mismo batch | VRAM pico asignada (MiB) |
|---:|---:|---:|---:|---:|
| 1 | 9,566 | 8,464 | 0,885x | 41,625 |
| 2 | 11,838 | 16,810 | 1,420x | 42,254 |
| 4 | 14,043 | 30,299 | 2,158x | 43,517 |
| 8 | 16,261 | 62,976 | 3,873x | 46,042 |
| 16 | 17,570 | 123,471 | 7,027x | 51,094 |
| 32 | 16,878 | 222,121 | 13,160x | 61,415 |

El batch 32 fue la mejor configuracion probada en GPU, sin que se afirme que sea un optimo global. La VRAM reservada pico fue de 92 MiB. Las mediciones del allocator excluyen el contexto CUDA, el driver y otros procesos; los tiempos excluyen la codificacion de imagen, la escritura en disco y el hashing de salida, por lo que no son latencia de aplicacion de extremo a extremo. En batch 1, la CPU fue mas rapida que la GPU. No se publican resultados de benchmarks estandar como MMLU, HumanEval o GSM8K, que no aplican a la naturaleza de este modelo.

## Requisitos de hardware

- VRAM estimada para inferencia: 41,6 MiB (batch 1) a 61,4 MiB (batch 32) de memoria asignada pico en el allocator de PyTorch, con 92 MiB de VRAM reservada pico. Los pesos en FP32 ocupan 7,87 MiB por checkpoint.
- GPU recomendadas: el autor solo publica mediciones sobre una RTX 5070. Los requisitos reales son minimos, por debajo de 1 GiB de VRAM en cualquier GPU NVIDIA compatible con CUDA; de hecho, el modelo funciona nativamente en CPU con un rendimiento comparable por debajo de batch 2.
- Cabe en cualquier GPU consumer: si, incluidas GPUs integradas o de gama muy baja. No requiere descarga de pesos en cuantizacion porque no se publican variantes cuantizadas.
- Opciones de despliegue: runtime PyTorch propio incluido en el repositorio (`inference.py` y `requirements.txt`), con flag `--device cpu|cuda`, `--steps`, `--threads`, `--seed` y `--scene-file`. No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI; el modelo no es un modelo de lenguaje, sino un DiT con API personalizada de escenas.
- Entorno probado: Python 3.12.10, PyTorch 2.11.0+cu128, NumPy 2.5.5, Pillow 13.0.0 y SafeTensors 0.8.0.
- Latencia y throughput estimados: 9,566 imagenes/s en CPU (batch 1) y hasta 222,121 imagenes/s en RTX 5070 (batch 32) con 50 pasos DDIM. Por debajo de batch 2 la CPU es mas rapida que la GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Resolucion / dominio | Condicionamiento | Licencia | Estado |
|---|---|---|---|---|---|
| Multi-Object Diffusion Transformer 2M v0.1 | 2.060.928 | 64 x 64 RGB, escenas geometricas de dos objetos | Espacial unbound con escena JSON explicita | Apache 2.0 | Tres checkpoints FP32 publicados; 0 descargas |
| Variantes del propio estudio (prefix-only, global, object-bound) | 2.060.928 (identico) | 64 x 64 RGB, mismo dominio | Prefix, global y espacial ligado a objeto | Apache 2.0 | Implementadas y evaluadas; los pesos solo se publican para la variante unbound |
| Generadores texto-a-imagen de proposito general | No disponible | NATURAL, resoluciones altas | Texto | Variable | No comparables: el autor indica explicitamente que este modelo no es un generador texto-a-imagen general |

No se dispone en la informacion proporcionada de modelos alternativos de terceros comparables en parametros, dominio y tarea; la unica comparativa documentada es la interna del propio autor entre sus cuatro variantes.

## Limitaciones y advertencias

- Dominio cerrado y muy restringido: exactamente dos objetos por imagen, cuatro formas y cuatro colores. Cualquier entrada fuera de ese espacio no esta soportada.
- Resolucion fija de 64 x 64 RGB; no hay variantes de mayor resolucion publicadas.
- El modelo es de investigacion; el propio autor lo declara como no apto para generacion texto-a-imagen de proposito general.
- Riesgo de extrapolacion erronea: los resultados del 100 % en el endpoint joint-split corresponden a un benchmark propio de 96 pares por semilla, no a una evaluacion general de calidad.
- Paridad numerica entre dispositivos no garantizada: el autor documenta 188 de 24.576 pixeles RGB distintos entre CPU y GPU, con diferencia maxima de 1 nivel en un canal de 8 bits, en seis imagenes fixture. No establece paridad general CPU-GPU.
- Dos de los tres checkpoints cumplieron la tolerancia original de 1e-5 en permutacion de slots de objeto en propagacion FP32; con mayor precision las diferencias se reducen, pero se indica que la tolerancia original no se cumplio en todos los casos.
- El benchmark GPU-segun el autor es mas lento que la CPU en batch 1 (factor 0,885x), lo que hay que tener en cuenta al elegir dispositivo para inferencia de baja concurrencia.
- Las cifras de rendimiento no son latencia end-to-end: excluyen codificacion de imagen, escritura en disco, hashing, contexto CUDA y sobrecarga de driver.
- No hay resultados de benchmarks estandar ni metadatos de idioma, porque no aplican a este modelo.
- Licencia Apache 2.0: permite uso comercial, pero la ausencia de evaluacion en dominios reales desaconseja su uso en produccion fuera de tareas sinteticas controladas.
- El autor advierte que la seleccion de unbound spatial conditioning sobre object-bound no demuestra superioridad universal, solo la ausencia de diferencias en su benchmark.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Krishna1710/multi-object-diffusion-transformer-2m-v0.1
- Metodologia de benchmark (referencia en la model card): benchmarks/README.md
- Resultados agregados CPU/GPU (referencia en la model card): benchmarks/cpu_gpu_comparison.csv
- Escenas de ejemplo (referencia en la model card): examples/scenes.json
- Salidas de ejemplo por semilla (referencia en la model card): examples/generated_samples/
- Script de inferencia (referencia en la model card): inference.py
- Dependencias (referencia en la model card): requirements.txt
