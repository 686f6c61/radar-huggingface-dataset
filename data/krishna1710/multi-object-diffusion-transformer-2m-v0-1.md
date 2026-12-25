# Krishna1710/multi-object-diffusion-transformer-2m-v0.1

## Resumen

Multi-Object Diffusion Transformer 2M v0.1 es un modelo compacto de difusion basado en transformer, desarrollado desde cero por Krishna Kant (investigacion independiente), orientado a la generacion sintetica de imagenes geometricas de 64 x 64 RGB con exactamente dos objetos. No es un generador texto-a-imagen de proposito general, sino un banco de pruebas para estudiar generalizacion composicional y el efecto del condicionamiento espacial en modelos de difusion.

El modelo cuenta con 2.060.928 parametros, 4 capas, 6 cabezas de atencion y una dimension de embedding de 192, con parches de 8 x 8 pixeles y 1.000 pasos de difusion (50 pasos DDIM en inferencia). Su interes actual reside en que el autor publica una evaluacion comparativa rigurosa con 22.464 generaciones y tres semillas independientes, que contrasta cuatro variantes de condicionamiento con el mismo numero de parametros.

Los resultados muestran que el condicionamiento espacial (unbound y object-bound) alcanza un 100 % de acierto en el endpoint principal, frente al 97,57 % del condicionamiento global y el 85,07 % del prefix-only. La variante object-bound no mejora a la unbound, por lo que el autor desplego la unbound. Todos los checkpoints se distribuyen en SafeTensors FP32 de 7,87 MiB bajo licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Diffusion transformer (DiT) con condicionamiento espacial no ligado (unbound) |
| Parametros totales | 2.060.928 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de difusion sobre imagenes, no de texto) |
| Tipos de cuantizacion | No disponible; checkpoints en FP32 |
| Idiomas soportados | No disponible (sin componente textual) |
| Licencia | Apache 2.0 |
| Formato de pesos | SafeTensors (FP32, 7,87 MiB por checkpoint) |

Especificaciones adicionales de arquitectura:

| Parametro | Valor |
|---|---|
| Resolucion de imagen | 64 x 64 RGB |
| Capas / cabezas / dim. de embedding | 4 / 6 / 192 |
| Tamano de parche | 8 x 8 |
| Condicionamiento | Espacial no ligado (unbound spatial conditioning) |
| Pasos de difusion / pasos DDIM | 1.000 / 50 |
| Objetivo de entrenamiento | MSE sobre x0 |
| Optimizador | AdamW |
| Learning rate / weight decay | 0,0003 / 0,01 |
| Batch / pasos de entrenamiento | 64 / 30.000 |
| Precision de entrenamiento | Pesos FP32, autocast BF16 en CUDA |
| Datos de entrenamiento | Imagenes geometricas generadas proceduralmente |
| Inicializacion preentrenada | Ninguna (entrenado desde cero) |
| Checkpoints | 3 semillas (1307411, 1307412, 1307413), no forman un ensemble |

## Arquitectura y entrenamiento

El modelo es un diffusion transformer de 2.060.928 parametros entrenado desde cero, sin inicializacion preentrenada, sobre imagenes geometricas generadas proceduralmente. Opera sobre imagenes de 64 x 64 RGB divididas en parches de 8 x 8, con 4 capas transformer, 6 cabezas de atencion y dimension de embedding de 192. El proceso de difusion usa 1.000 pasos de entrenamiento y 50 pasos DDIM en inferencia, con un objetivo de error cuadratico medio sobre la prediccion de x0.

La innovacion tecnica evaluada es el esquema de condicionamiento: el experimento compara cuatro variantes con identico numero de parametros (prefix-only, condicionamiento global, condicionamiento espacial no ligado y condicionamiento espacial ligado a objetos) para determinar si asociar explicitamente embeddings de apariencia con campos espaciales individuales mejora la generalizacion composicional conjunta frente al pooling de apariencia. Se entrenaron tres semillas independientes por arquitectura hasta 30.000 pasos y se evaluaron 22.464 generaciones en total con muestreo DDIM de 50 pasos en CPU FP32. No se menciona uso de RLHF, DPO ni tecnicas de alineacion.

## Capacidades

- Generacion de imagenes sinteticas de 64 x 64 RGB con exactamente dos objetos geometricos por imagen.
- Formas soportadas: circulo, cuadrado, triangulo y rombo.
- Colores soportados: rojo, verde, azul y amarillo.
- Condicionamiento espacial por objeto: cada objeto se define con forma, color, coordenadas x e y y radio en pixeles.
- Restricciones geometricas validadas en el runtime: radios entre 6 y 10; cada centro debe cumplir `radio <= coordenada < 64 - radio`; la distancia de Chebyshev entre centros debe ser al menos la suma de radios mas 4 pixeles.
- Generacion determinista en CPU con semilla configurable; tres semillas de entrenamiento disponibles.
- No soporta texto a imagen, tool calling, agentes, razonamiento multi-paso, vision de entrada ni capacidades multilingues.

## Casos de uso

- Generacion de datasets sinteticos etiquetados: el modelo produce pares objeto-apariencia con parametros exactos de posicion, forma, color y radio, lo que permite crear conjuntos de validacion para tareas de deteccion y conteo sin anotacion manual.
- Banco de pruebas para investigacion en generalizacion composicional: su evaluacion publicada de 22.464 generaciones y tres semillas lo hace adecuado como fixture reproducible para comparar esquemas de condicionamiento en difusion.
- Pruebas de regresion en pipelines de difusion: el runtime valida restricciones geometricas y ofrece paridad numerica documentada en CPU, util para verificar cambios en kernels, exportacion o cuantizacion.
- Prototipado rapido en CPU: con 9,5 imagenes por segundo a batch 1 en CPU de cuatro hilos, permite generar lotes pequenos en portatiles sin GPU.
- Generacion masiva en GPU para aumentacion de datos: a batch 32 alcanza 222 imagenes por segundo con 61,4 MiB de VRAM pico en una RTX 5070, adecuado para producir cientos de miles de imagenes en una sola tarjeta.
- Ensenanza de modelos de difusion: la arquitectura de 2M parametros, los checkpoints de 7,87 MiB y el codigo de inferencia autocontenido permiten estudiar el ciclo completo de entrenamiento, muestreo DDIM y condicionamiento espacial en un entorno de clase.
- Validacion de cuantizacion y portabilidad: al ser un modelo muy pequeno con salidas verificables pixel a pixel, sirve para medir la degradacion numerica de tecnicas de cuantizacion o de cambio entre dispositivos.

## Benchmarks y rendimiento

Evaluacion comparativa de arquitecturas (tres semillas, checkpoints bloqueados a 30.000 pasos, CPU FP32, 50 pasos DDIM, 22.464 generaciones):

| Arquitectura | Precision pareada en joint-split | Imagenes superadas (todas las particiones) |
|---|---:|---:|
| Prefix-only | 85,07 % | 5.102 / 5.616 |
| Condicionamiento global | 97,57 % | 5.569 / 5.616 |
| Condicionamiento espacial unbound | 100 % | 5.616 / 5.616 |
| Condicionamiento espacial object-bound | 100 % | 5.614 / 5.616 |

El endpoint primario comprende 96 pares joint-split por semilla (288 por arquitectura). Las dos variantes espaciales superaron 288/288 pares; el contraste primario entre unbound y object-bound fue de cero puntos porcentuales.

Rendimiento de inferencia (RTX 5070, FP32, TF32 desactivado, 50 pasos DDIM; CPU con cuatro hilos de PyTorch; tres semillas, dos calentamientos y cinco iteraciones medidas por semilla y batch):

| Batch | Imagenes/s en CPU | Imagenes/s en GPU | Aceleracion a mismo batch | VRAM pico asignada (MiB) |
|---:|---:|---:|---:|---:|
| 1 | 9,566 | 8,464 | 0,885x | 41,625 |
| 2 | 11,838 | 16,810 | 1,420x | 42,254 |
| 4 | 14,043 | 30,299 | 2,158x | 43,517 |
| 8 | 16,261 | 62,976 | 3,873x | 46,042 |
| 16 | 17,570 | 123,471 | 7,027x | 51,094 |
| 32 | 16,878 | 222,121 | 13,160x | 61,415 |

El batch 32 fue la mejor configuracion de throughput medida en GPU, no un optimo global demostrado. La VRAM reservada pico fue de 92 MiB. Las mediciones del asignador excluyen el contexto CUDA, el driver y otros procesos; los tiempos excluyen la codificacion de imagen, la escritura en disco y el hash de salida.

## Requisitos de hardware

- VRAM para inferencia: 41,6 MiB asignados a batch 1 y 61,4 MiB a batch 32 en FP32 sobre RTX 5070; VRAM reservada pico de 92 MiB. El contexto CUDA y el driver anaden consumo no contabilizado en esas cifras.
- GPU recomendadas: cualquier GPU NVIDIA con CUDA y al menos 1 GiB de VRAM libre; el autor midio sobre una RTX 5070. No se han publicado mediciones en A100, H100 ni RTX 4090.
- Compatibilidad con GPU de consumo: si, el modelo cabe en practicamente cualquier GPU de consumo, e incluso en CPU con cuatro hilos a unas 9,5 imagenes por segundo a batch 1.
- Opciones de despliegue: runtime propio de PyTorch incluido en el repositorio (`inference.py`), con entorno probado Python 3.12.10, PyTorch 2.11.0+cu128, NumPy 2.5.5, Pillow 13.0.0 y SafeTensors 0.8.0. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplicables a un modelo de difusion de este tipo).
- Latencia y throughput: a batch 32 en GPU, 222 imagenes/s (unos 4,5 ms por imagen en regimen agregado); a batch 1 en CPU, 9,566 imagenes/s (unos 104 ms por imagen).
- Nota de rendimiento: en batch 1 la CPU fue mas rapida que la GPU (0,885x), por lo que para generacion de una sola imagen conviene usar CPU o aumentar el batch en GPU.

## Comparativa con modelos similares

No se dispone de comparaciones publicadas frente a otros modelos de difusion en la informacion proporcionada. La unica comparativa disponible es interna, entre las cuatro variantes de condicionamiento del propio experimento:

| Variante | Parametros | Precision pareada joint-split | Imagenes superadas | Licencia |
|---|---:|---:|---:|---|
| Prefix-only | 2.060.928 | 85,07 % | 5.102 / 5.616 | Apache 2.0 |
| Condicionamiento global | 2.060.928 | 97,57 % | 5.569 / 5.616 | Apache 2.0 |
| Condicionamiento espacial unbound (desplegada) | 2.060.928 | 100 % | 5.616 / 5.616 | Apache 2.0 |
| Condicionamiento espacial object-bound | 2.060.928 | 100 % | 5.614 / 5.616 | Apache 2.0 |

Comparativa con modelos de proposito general (Stable Diffusion, SDXL, FLUX y similares): no disponible.

## Limitaciones y advertencias

- Dominio muy restringido: solo genera imagenes de 64 x 64 RGB con exactamente dos objetos; no acepta prompts de texto ni produce escenas arbitrarias.
- Catalogo cerrado: solo cuatro formas (circulo, cuadrado, triangulo, rombo) y cuatro colores (rojo, verde, azul, amarillo).
- Restricciones geometricas estrictas: radios entre 6 y 10, centros dentro de `radio <= coordenada < 64 - radio` y distancia de Chebyshev minima igual a la suma de radios mas 4 pixeles; las entradas fuera de rango no son validas.
- Ejemplos no representativos: las imagenes de muestra son fixtures sinteticos verificados, no una muestra representativa de entradas arbitrarias.
- Semilla por defecto sin superioridad demostrada: la semilla 1307411 es la predeterminada, pero el autor indica explicitamente que no es una afirmacion de superioridad, y los tres checkpoints no forman un ensemble.
- Paridad entre dispositivos incompleta: las salidas en CPU y GPU no son identicas bit a bit; en seis imagenes fixture difirieron 188 de 24.576 pixeles RGB, con una diferencia maxima de un nivel en 8 bits. No se establece paridad general entre dispositivos.
- Tolerancia de permutacion de slots: dos de los tres checkpoints cumplieron la tolerancia original de 1e-5 en el forward FP32 ante permutacion de slots de objeto; los diagnosticos de mayor precision redujeron las diferencias, y el texto disponible sobre este punto esta truncado.
- Sesgos: no se documentan sesgos demograficos (el dominio es geometrico), pero el modelo hereda las limitaciones de su generador procedural de datos, no descrito en detalle.
- Riesgo de alucinacion: no aplica en el sentido de texto, pero si puede producir objetos con forma o color incorrectos fuera de la distribucion de entrenamiento.
- Uso comercial: la licencia Apache 2.0 permite uso comercial, pero el modelo es una pieza de investigacion y no esta validado para aplicaciones de produccion.
- Estado del repositorio: 0 descargas, 1 like y tamano de repo de 0,0 GB reportado, lo que sugiere un artefacto muy reciente o escasamente difundido; verificar la integridad de los ficheros antes de integrarlo.

## Enlaces

- Hugging Face: https://huggingface.co/Krishna1710/multi-object-diffusion-transformer-2m-v0.1
- Metodologia de benchmark (referenciada en la model card): benchmarks/README.md del repositorio
- Resultados agregados CPU/GPU (referenciados en la model card): benchmarks/cpu_gpu_comparison.csv del repositorio
- Ejemplos de escenas: examples/scenes.json del repositorio
- Checkpoints: seed_1307411/model.safetensors, seed_1307412/model.safetensors, seed_1307413/model.safetensors
