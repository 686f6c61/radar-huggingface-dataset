# ElDudeGuy/fast-line-art-onnx

## Resumen

`ElDudeGuy/fast-line-art-onnx` es un paquete de modelos ONNX derivados de FastSketchPlugin 1.0.2, orientados al postprocesado de mapas de lineas (line maps) generados por `line-drawings.onnx`. El autor, ElDudeGuy, publica ocho variantes que cubren dos redes distintas, `SketchyModel` (arquitectura `tinyTinier`, 2.060.849 parametros) y `SmoothModel` (arquitectura `typicalDeep`, 12.613.809 parametros), en formatos fijo y dinamico y con precision FP32 o FP16 con computo FP32.

El modelo resuelve un problema concreto de un pipeline de dibujo: limpiar y suavizar el mapa de lineas resultante de una etapa previa de rasterizacion, reduciendo el ruido y mejorando la cobertura frente a una linea base sin limpieza (chamfer sum medio de 8,20). Esta pensado para ejecutarse en navegador mediante ONNX Runtime Web 1.31.x (proveedor WASM por defecto, WebGPU opcional) y tambien en Node o Python.

Su relevancia practica es la de un componente ligero de inferencia local: el repositorio completo ocupa 0,2 GB, las variantes `sketchy` pesan entre 4,1 y 8,2 MB y las `smooth` entre 25,2 y 50,5 MB, lo que permite integrarlo en aplicaciones web sin servidor dedicado. La licencia es GPL-3.0-or-later, heredada del proyecto upstream.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CNN de limpieza de line maps; dos redes: `tinyTinier` (`SketchyModel`) y `typicalDeep` (`SmoothModel`) |
| Parametros totales | 2.060.849 (`SketchyModel`, `tinyTinier`) y 12.613.809 (`SmoothModel`, `typicalDeep`) |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no aplica; entrada espacial `[1, 1, 256, 256]` fija o `[1, 1, H, W]` dinamica |
| Tipos de cuantizacion | FP32 y FP16 en almacenamiento con computo FP32 (`fp16w`) |
| Idiomas soportados | no disponible (modelo de imagen, no de texto) |
| Licencia | GPL-3.0-or-later |
| Formato de pesos | ONNX (8 ficheros `.onnx`) |

## Arquitectura y entrenamiento

Ambos modelos son redes convolucionales de una sola entrada y una sola salida, con tensor `x` de tipo `float32` y forma `[1, 1, 256, 256]` en las variantes fijas o `[1, 1, H, W]` en las dinamicas. La entrada es escala de grises en `[0, 1]` con papel blanco a 1 y tinta a 0, y la salida `y` es una sigmoide en `[0, 1]` con la misma forma espacial. `SketchyModel` usa `invert: false`; `SmoothModel` aplica `invert: true`, es decir, `1 - x` antes de la inferencia y `1 - y` despues, porque los grafos ONNX son las redes en bruto.

Los pesos originales proceden de los modelos OpenVINO IR v11 de FastSketchPlugin 1.0.2 (`SketchyModel.xml/.bin` y `SmoothModel.xml/.bin`), con constantes FP16 parseadas desde el XML/bin y exportadas como FP32 o como FP16 con `Cast` a FP32 antes de las operaciones para reproducir la semantica del IR. `SmoothModel` conserva los pesos originales `typicalDeep`, mientras que `SketchyModel` utiliza un `tinyTinier` ajustado con un salto residual desde la entrada, entrenado solo con pares sinteticos deterministas de boceto y tinta de produccion propia (sin paginas de test esperadas). No se documenta el numero de tokens ni de muestras de entrenamiento, ni si hubo RLHF o DPO, por tratarse de un modelo de vision.

La inferencia de forma fija sigue el troceado del plugin: tile de 256, margen de 40 (paso efectivo de 176), lienzo rellenado a multiplo de 16 y relleno de contexto cero alrededor de los tiles. La inferencia dinamica procesa el mapa completo rellenado, con ejes espaciales alineados a multiplos de 8 como minimo (16 en el wrapper del plugin y de evaluacion).

## Capacidades

- Limpieza y suavizado de mapas de lineas procedentes de un pipeline de dibujo a linea.
- Postprocesado de la salida de `line-drawings.onnx` en el pipeline FastSketchPlugin.
- Inferencia en navegador con ONNX Runtime Web 1.31.x (WASM por defecto, WebGPU opcional).
- Inferencia en Node y Python con ONNX Runtime.
- Variantes de forma fija (256x256) para despliegue con troceado y de forma dinamica para resoluciones arbitrarias alineadas.
- Variantes `fp16w` con la mitad de peso que las `fp32` y paridad exacta en el computo.
- Conversion entre la convencion web `lineMap` (255 = papel, 0 = tinta) y la escala de grises del modelo (`lineMap / 255` y `output * 255`).
- No dispone de generacion de texto, razonamiento, codigo, tool calling, agentes, capacidades multilingues, vision general ni modo de razonamiento.

## Casos de uso

- Limpieza de bocetos en un editor web: integrar la variante `sketchy-fixed-fp16w.onnx` (4,1 MB) en ONNX Runtime Web con proveedor WASM para suavizar el line map tras la rasterizacion, sin enviar imagenes a un servidor y con un coste de descarga minimo.
- Postprocesado de mayor calidad en escritorio: usar `smooth-fixed-fp32.onnx` (50,5 MB) cuando se prioriza fidelidad de trazo sobre tamano de descarga, aplicando la inversion `1 - x` y `1 - y` que exige `SmoothModel`.
- Pipeline de dibujo a linea de extremo a extremo: encadenar `line-drawings.onnx` con `sketchy-x2` despues de la rasterizacion, configuracion que reduce el chamfer sum medio de 8,20 a 7,04 (delta de -1,16) sobre las cuatro parejas de referencia.
- Procesado por lotes en backend Node o Python: usar las variantes dinamicas (`sketchy-dynamic-fp16w.onnx`, `smooth-dynamic-fp16w.onnx`) para limpiar mapas de lineas de resolucion variable sin troceado manual, rellenando los ejes a multiplos de 16.
- Aplicacion de dibujo colaborativa en tiempo real: el modelo `sketchy` de 2,06 M de parametros y 4,1 MB en FP16 permite ejecutar la limpieza en el cliente en cada trazo o al cerrar una region, manteniendo la latencia baja en equipos sin GPU.
- Extension de plugin de escritorio: sustituir los modelos OpenVINO IR originales por los ONNX equivalentes en FastSketchPlugin para unificar el runtime en ONNX Runtime y aprovechar la paridad verificada (error absoluto maximo por debajo de 2e-4).
- Evaluacion y regresion de calidad: emplear los ocho ficheros con sus SHA-256 documentados como referencia determinista en pruebas de paridad entre variantes fijas, dinamicas y de precision.

## Benchmarks y rendimiento

La model card incluye una matriz de evaluacion sobre cuatro parejas de referencia (`basketball_photo`, `cat_in_kitchen_photo`, `cat_meme_with_text_photo`, `hockey_player_photo`), reproduciendo la normalizacion de etapa 3 y la rasterizacion de etapa 5 sin limpieza como linea base, con un chamfer sum medio de 8,20.

| Configuracion | Posicion | Forma | Precision | Chamfer sum medio | Delta vs linea base | Cobertura media propia | Cobertura media esperada |
|---|---|---|---:|---:|---:|---:|---:|
| sketchy-x2 | after | fixed | fp32 | 7,04 | -1,16 | 8,72 % | 5,20 % |
| sketchy-x2 | after | fixed | fp16w | 7,04 | -1,16 | 8,72 % | 5,20 % |
| sketchy-x2 | after | dynamic | fp32 | 7,40 | -0,81 | 8,80 % | 5,20 % |
| sketchy-x2 | after | dynamic | fp16w | 7,40 | -0,81 | 8,80 % | 5,20 % |
| sketchy | after | fixed | fp32 | 7,60 | -0,60 | 7,37 % | 5,20 % |
| sketchy | after | fixed | fp16w | 7,60 | -0,60 | 7,37 % | 5,20 % |
| sketchy | after | dynamic | fp32 | 7,60 | -0,60 | 7,38 % | 5,20 % |
| sketchy | after | dynamic | fp16w | 7,60 | -0,60 | 7,38 % | 5,20 % |

En la verificacion de paridad, los ocho ficheros se comprobaron sobre una entrada determinista de 256x256: las variantes `Smooth` contra el oraculo OpenVINO `SmoothModel` y las `Sketchy` contra la referencia PyTorch del `tinyTinier` ajustado con residual. El error absoluto maximo observado es inferior a 2e-4 y la comparacion FP16 en almacenamiento frente a FP32 es exacta. No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; por tamano de fichero, las variantes `sketchy` ocupan entre 4,1 y 8,2 MB y las `smooth` entre 25,2 y 50,5 MB, por lo que caben en cualquier GPU consumer y en CPU.
- GPU recomendadas: no disponible; el caso de uso principal es ONNX Runtime Web con proveedor WASM (CPU) y WebGPU como opcion.
- Cabe en GPU consumer: si, en cualquier GPU con soporte de ONNX Runtime o WebGPU; tambien en CPU sin GPU dedicada.
- Opciones de despliegue: ONNX Runtime Web 1.31.x (WASM por defecto, WebGPU opt-in), ONNX Runtime para Node y Python.
- Latencia y throughput estimados: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Entrada | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| `ElDudeGuy/fast-line-art-onnx` (`sketchy`) | 2.060.849 | `[1, 1, 256, 256]` o `[1, 1, H, W]` | GPL-3.0-or-later | ONNX | Variante ligera, 4,1-8,2 MB |
| `ElDudeGuy/fast-line-art-onnx` (`smooth`) | 12.613.809 | `[1, 1, 256, 256]` o `[1, 1, H, W]` | GPL-3.0-or-later | ONNX | Variante de mayor capacidad, 25,2-50,5 MB |
| FastSketchPlugin 1.0.2 (OpenVINO IR) | 2.060.849 / 12.613.809 | `[1, 1, 256, 256]` | GPL-3.0-or-later | OpenVINO IR | Origen de los pesos; runtime OpenVINO |
| `fast-line-art` (upstream) | no disponible | no disponible | GPL-2.0-or-later | no disponible | Proyecto upstream con el tooling de conversion, paridad y evaluacion |

No se dispone de datos de otros modelos comparables de limpieza de line maps en la informacion proporcionada.

## Limitaciones y advertencias

- La licencia GPL-3.0-or-later impone obligaciones de copyleft: cualquier distribucion de software que integre estos artefactos debe cumplir las condiciones de la GPL, lo que condiciona su uso en productos propietarios.
- La evaluacion de calidad se limita a cuatro parejas de referencia; el rendimiento fuera de ese dominio no esta cuantificado.
- `SketchyModel` no usa los pesos originales: emplea un `tinyTinier` ajustado con un residual desde la entrada y entrenado solo con pares sinteticos deterministas de produccion propia, por lo que su comportamiento en bocetos reales puede diferir del modelo OpenVINO original.
- `SmoothModel` requiere la inversion `1 - x` a la entrada y `1 - y` a la salida; omitirla produce resultados incorrectos.
- Las variantes dinamicas exigen ejes espaciales alineados a multiplos de 8 como minimo (16 en el wrapper del plugin y de evaluacion); no se garantiza el comportamiento con otras dimensiones.
- La inferencia de forma fija esta atada a la configuracion de troceado del plugin (tile 256, margen 40, paso efectivo 176, lienzo a multiplo de 16, relleno de contexto cero); desviarse de esos parametros invalida la paridad verificada.
- La convencion de entrada es escala de grises de un solo canal en `[0, 1]`; hay que convertir explicitamente desde la convencion web `lineMap` (255 = papel, 0 = tinta).
- No hay informacion sobre sesgos, alucinacion, idiomas ni limitaciones de contexto, al no ser un modelo de texto.
- El modelo no tiene pipeline declarado en Hugging Face y el repositorio registra 0 descargas y 0 likes en la informacion disponible, por lo que no existe validacion de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/ElDudeGuy/fast-line-art-onnx
- Proyecto upstream `fast-line-art`: no disponible como URL en la informacion proporcionada
- FastSketchPlugin 1.0.2: no disponible como URL en la informacion proporcionada
- Paper, blog, repositorio adicional o demo: no disponible en la informacion proporcionada
