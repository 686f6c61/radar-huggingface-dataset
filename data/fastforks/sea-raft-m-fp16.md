# fastforks/sea-raft-m-fp16

## Resumen

`fastforks/sea-raft-m-fp16` es una version en precision float16 del modelo SEA-RAFT (Simple, Efficient, Accurate RAFT for Optical Flow), publicado por Wang, Lipson y Deng en ECCV 2024 desde el Princeton Vision & Learning Lab. No se trata de un modelo de lenguaje, sino de una red neuronal especializada en estimacion de flujo optico (optical flow), es decir, el calculo del movimiento aparente entre pixeles de dos imagenes consecutivas de un video. El repositorio lo publica el proyecto `fastforks`, que se limita a convertir los pesos originales de float32 a float16 sin reentrenamiento.

El checkpoint base es `MemorySlices/Tartan-C-T-TSKH432x960-M`, una variante de tamano medio (M) entrenada sobre la combinacion de datasets TartanAir, FlyingChairs, FlyingThings3D, Sintel, KITTI y HD1K. El modelo original pesa 78,8 MB en float32 y esta version cuantizada ocupa 39,5 MB, aproximadamente la mitad, manteniendo las mismas claves, formas y tensores enteros.

Su relevancia es acotada pero concreta: permite ejecutar inferencia de flujo optico con la mitad de memoria y, potencialmente, mayor velocidad en GPUs que aprovechan float16, con una verificacion numerica documentada que demuestra que la salida es practicamente identica a la del modelo original. No es un modelo generativo ni tiene capacidades de texto, razonamiento o codigo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SEA-RAFT (RAFT simplificado y eficiente) con backbone ResNet preentrenado en ImageNet |
| Parametros totales | no disponible (peso del checkpoint: 39,5 MB en float16) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision para pares de imagenes) |
| Tipos de cuantizacion | float16 (conversion desde float32 original) |
| Idiomas soportados | no aplica (no es un modelo de lenguaje) |
| Licencia | BSD-3-Clause |
| Formato de pesos | safetensors (`Tartan-C-T-TSKH432x960-M-fp16.safetensors`) |

## Arquitectura y entrenamiento

SEA-RAFT es una evolucion del paradigma RAFT para estimacion de flujo optico. Emplea un backbone convolucional tipo ResNet (inicializado con pesos de ImageNet via torchvision) que extrae caracteristicas de ambas imagenes, seguido de un modulo de correlacion y un refinador iterativo que actualiza el campo de flujo de forma recurrente. La variante "M" corresponde a un tamano intermedio dentro de la familia SEA-RAFT, disenada para equilibrar precision y coste computacional. El modelo no ha sido reentrenado en esta version: la conversion a float16 es puramente numerica y determinista.

El entrenamiento original usa los datasets TartanAir, FlyingChairs y FlyingThings3D (fases C+T), seguidos de ajuste fino sobre Sintel, KITTI y HD1K (TSKH), y finalmente fine-tunes sobre Spring y KITTI. La conversion de fastforks mantiene en float32 los tensores sensibles: 116 tensores por nombre (estadisticas de normalizacion, embeddings de posicion y de tokens), 200 tensores de dimension 0 o 1 (sesgos, afines de normalizacion, escalas) y cualquier matriz que float16 alteraria de forma notable. Solo 78 de los 394 tensores de punto flotante pasan a float16.

## Capacidades

- Estimacion de flujo optico denso entre pares de imagenes consecutivas.
- Inferencia en dos modos documentados: `portable` (compatible con distintos backends) y `kernels` (optimizado para GPU).
- Integracion con la libreria `fastforks` mediante `fastforks.flow.load("sea-raft-m", weights=...)`.
- Carga como safetensors estandar mediante `load_state_dict` fuera de fastforks, con casteo automatico a float32.
- No soporta generacion de texto, razonamiento, codigo, tool calling, agentes ni capacidades multilingues.
- No dispone de modo thinking, vision general, audio ni funciones conversacionales.

## Casos de uso

- Estimacion de movimiento en video: el modelo calcula el campo de flujo entre fotogramas consecutivos, util para estabilizacion, interpolacion o analisis de escenas dinamicas.
- Vision por computador en robotica: permite estimar desplazamientos de camara o de objetos en tiempo real sobre GPUs de gama media gracias al menor peso del checkpoint float16.
- Preprocesamiento para tareas de profundidad o segmentacion: el flujo optico sirve como senal auxiliar en pipelines de percepcion.
- Analisis de trafico y videovigilancia: deteccion de direccion y magnitud del movimiento de vehiculos o peatones entre fotogramas.
- Investigacion en vision: reproduccion de resultados de SEA-RAFT con menor huella de memoria, util para experimentos en GPUs con VRAM limitada.
- Postproduccion audiovisual: generacion de mapas de movimiento para interpolacion de frames o efectos de motion blur.
- Evaluacion comparativa de metodos de flujo optico: el checkpoint cuantizado permite ejecutar barridos de hiperparametros con menor coste de almacenamiento y memoria.

## Benchmarks y rendimiento

La model card documenta unicamente la verificacion numerica de la conversion, comparando la salida del archivo float16 con la del original float32 frente a una salida de referencia almacenada. Cada celda muestra la media y el maximo del error absoluto del flujo optico en pixeles.

| Modo | Este archivo (media / max) | Original (media / max) | Cota | Este archivo vs original | Resultado |
|---|---|---|---|---|---|
| portable | 0,000701 / 0,00307 | 0,000701 / 0,00307 | 0,002 / 0,014 | identico | PASS |
| kernels | 0,00104 / 0,00438 | 0,00101 / 0,00411 | 0,0041 / 0,024 | 0,000608 / 0,0148 | PASS |

No se han publicado resultados de benchmarks estandar de flujo optico (Sintel, KITTI) en la informacion disponible para esta version cuantizada.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja, en torno a 1-2 GB para el checkpoint y los tensores intermedios, dado el tamano del modelo (39,5 MB de pesos).
- GPU recomendadas: cualquier GPU con soporte float16; la verificacion se realizo en una RTX 5060 Ti con torch 2.14.1+cu130.
- Cabe holgadamente en GPUs de consumo (RTX 3060, RTX 4060, RTX 5060, entre otras).
- Opciones de despliegue: libreria `fastforks` (`fastforks.flow.load`) o carga directa con safetensors y `load_state_dict` en PyTorch.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros / peso | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| fastforks/sea-raft-m-fp16 | 39,5 MB (float16) | no aplica | error < 0,005 px frente a referencia | BSD-3-Clause | Hugging Face |
| MemorySlices/Tartan-C-T-TSKH432x960-M | 78,8 MB (float32) | no aplica | referencia original | BSD-3-Clause | Hugging Face |
| RAFT original (princeton-vl) | no disponible | no aplica | no disponible | BSD-3-Clause | GitHub |

No se dispone de datos de benchmarks comparativos con otras variantes de flujo optico en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo especializado exclusivamente en flujo optico; no sirve para tareas de lenguaje, razonamiento ni generacion de texto.
- La conversion a float16 puede introducir pequenas diferencias numericas, aunque la verificacion documentada las mantiene dentro de tolerancia.
- Requiere la libreria `fastforks` para el flujo de carga recomendado; fuera de ella, el usuario debe gestionar el casteo de dtypes manualmente.
- `fastforks` no usa este repositorio por defecto: la model card de `sea-raft-m` sigue apuntando al archivo float32 original.
- El modelo no ha sido reentrenado ni validado en dominios distintos a los de su entrenamiento (TartanAir, Sintel, KITTI, HD1K, Spring); el rendimiento puede degradarse en escenas muy distintas.
- La licencia BSD-3-Clause permite uso comercial, pero el copyright permanece en Princeton Vision & Learning Lab y la conversion es de los mantenedores de fastforks.
- No se documentan sesgos especificos, pero al ser un modelo de vision puede heredar sesgos de los datasets de entrenamiento en cuanto a condiciones de iluminacion, clima o tipos de escena.
- Riesgo de alucinacion no aplica en el sentido de modelos generativos, pero el flujo estimado puede ser incorrecto en regiones ocluidas o con movimiento no rigido.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/fastforks/sea-raft-m-fp16
- Modelo base: https://huggingface.co/MemorySlices/Tartan-C-T-TSKH432x960-M
- Repositorio fastforks: https://github.com/kleinicke/fastforks
- Script de conversion: https://github.com/kleinicke/fastforks/blob/f1afffdf1c2590a1c9bab0541e8f1ee54c69dda4/tools/convert_fp16.py
- Codigo de SEA-RAFT: https://github.com/princeton-vl/SEA-RAFT
- Paper SEA-RAFT (ECCV 2024): no disponible como enlace directo en la informacion proporcionada
