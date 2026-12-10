# Lucasgitguy-co/Unlimited-Vector

## Resumen

Unlimited-Vector es un modelo de reconstruccion imagen-a-SVG desarrollado por Lucasgitguy-co, derivado mediante post-entrenamiento de baidu/Unlimited-SVG. Su proposito es convertir imagenes de graficos simples (barras, lineas, puntos) en SVG editable, anadiendo una cabeza de lectura de graficos ("chart readout") sobre el backbone visual de Baidu. La innovacion principal es que propone rectangulos, polilineas y circulos editables para graficos cuadrados, y en inferencia renderiza cada candidato para compararlo con la imagen de entrada y con la reconstruccion del decodificador original, reteniendo la salida original en iconos y entradas no graficas.

El modelo parte del checkpoint base b639846504cd82058351bd2db65da17c4a848b6c de Baidu y anade una cabeza de 60.587 parametros entrenados, ademas de dos regresores que corrigen estimaciones de bordes de trazo para alturas de barras y posiciones de marcadores de linea. El entrenamiento se realizo con 632 graficos sinteticos generados y 120 iconos normalizados de lucide-static 0.468.0, con validacion sobre 8 imagenes separadas. El resultado es un modelo especializado, no generalista: fotografias, ilustraciones densas, diagramas con texto y estilos de grafico generales quedan fuera del benchmark medido.

La relevancia actual es acotada: se trata de un experimento de post-entrenamiento sobre un modelo existente, con licencia MIT y un repo de 6,7 GB, pero con un alcance de tarea muy restringido (graficos cuadrados simples, una sola serie de datos, tres a seis valores, eje compartido). Es util como referencia para quienes investigan vectorizacion estructurada y post-entrenamiento ligero, no como solucion de produccion general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer visual-decodificador (derivado de baidu/Unlimited-SVG) con cabeza de lectura de graficos anadida |
| Parametros totales | no disponible (repo de 6,7 GB en 7 shards) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (presupuesto de decodificacion por defecto de 8.192 tokens nuevos; 1.536 tokens en evaluacion) |
| Tipos de cuantizacion | no disponible en la model card (existen repos GGUF, MLX y ONNX) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (checkpoint Transformers sharded); GGUF, MLX y ONNX en repos separados |

## Arquitectura y entrenamiento

El modelo reutiliza el backbone visual y el decodificador de baidu/Unlimited-SVG. Sobre el encoder de imagen congelado y los tokens visuales proyectados a 512 x 512 pixeles, se anade una cabeza de clasificacion de layout de grafico y dos regresores que aprenden correcciones a las estimaciones de bordes de trazo (alturas de barra y posiciones de marcadores de linea). La cabeza de lectura tiene 60.587 parametros entrenados y considera layouts con tres a seis valores, una unica serie de datos y eje compartido; el color de relleno se estima a partir de la imagen de entrada. En inferencia, el sistema renderiza cada candidato raster y los compara usando solapamiento de primer plano (foreground IoU) y error RGB medio, reteniendo la salida del decodificador original cuando la propuesta no mejora.

El entrenamiento uso 632 graficos generados mas 120 iconos normalizados de lucide-static 0.468.0, con 8 imagenes separadas para validacion. Los graficos sinteticos de entrenamiento y evaluacion comparten generador y convenciones de layout, lo que limita la generalizacion. Se probo tambien un experimento inicial con LoRA de rango 16 que redujo la entropia cruzada de validacion pero obtuvo peor foreground IoU en su evaluacion de 16 imagenes, por lo que se descarto. El checkpoint publicado integra la cabeza entrenada y los pesos originales del decodificador en un unico checkpoint Transformers sharded, con siete shards de menos de 1 GB cada uno.

## Capacidades

- Reconstruccion imagen-a-SVG de graficos simples (barras, lineas, puntos) con elementos editables: rectangulos, polilineas y circulos.
- Seleccion de layout de grafico limitada a tres a seis valores, una serie de datos y eje compartido.
- Estimacion del color de relleno a partir de la imagen de entrada.
- Comparacion de candidatos raster mediante foreground IoU y error RGB medio para decidir entre la salida estructurada y la del decodificador original.
- Reconstruccion de iconos mediante el decodificador original de Baidu (sin la cabeza de graficos).
- Entradas no cuadradas se enrutan directamente al decodificador de Baidu.
- Interfaz `infer(..., eval_mode=True, image_file=...)` de estilo upstream, que aplica la seleccion de graficos al texto devuelto; `generate()` de bajo nivel devuelve el candidato original del decodificador.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, vision general, audio ni modo thinking.

## Casos de uso

- Digitalizacion de graficos de barras y lineas simples en documentacion tecnica: el modelo propone SVG editable con rectangulos y polilineas, lo que permite sustituir capturas raster por vectores escalables en manuales y papers.
- Extraccion de datos de graficos en informes: a partir de una imagen de grafico cuadrado de tres a seis valores, el modelo reconstruye los elementos y permite recuperar alturas y posiciones aproximadas para su tabulacion manual posterior.
- Conversion de iconos a SVG: para entradas de iconos, el modelo retiene la salida del decodificador original de Baidu, util para pipelines de asset management que necesitan vectores limpios.
- Prototipado de herramientas de edicion vectorial: la salida estructurada (rectangulos, polilineas, circulos) es directamente manipulable en editores SVG, lo que sirve como base para utilidades de edicion semiautomatica.
- Evaluacion de post-entrenamiento ligero: el repo incluye scripts de entrenamiento, calibracion y evaluacion (`cloud.py`, `refit.py`, `build_data.py`) que sirven como referencia reproducible para investigadores que quieran anadir cabezas especializadas a un backbone congelado.
- Despliegue en navegador o dispositivos Apple: los repos ONNX (WebGPU) y MLX permiten ejecutar la vectorizacion en entornos sin GPU NVIDIA dedicada, util para demos interactivas.
- Generacion de fixtures de test para pipelines de vision: los graficos sinteticos y las evaluaciones publicadas (`evaluation-published/`) pueden reutilizarse como casos de prueba en sistemas de vectorizacion.

## Benchmarks y rendimiento

Resultados reportados por el autor sobre 32 entradas nuevas (16 iconos y 16 graficos, la mitad con transformacion de paleta), presupuesto de decodificacion greedy de 1.536 tokens:

| Metrica | Modelo base | Unlimited-Vector |
|---|---|---|
| Foreground IoU medio | 0,9353 | 0,9692 |
| RGB SSIM medio | 0,9721 | 0,9812 |
| Vectores renderizables | 32/32 | 32/32 |
| Chart IoU | 0,9322 | 1,0000 |
| Icon IoU | 0,9384 | 0,9384 (empate) |

Sobre cuatro fixtures publicados de Observable Plot fuera de los layouts de entrenamiento:

| Metrica | Modelo base | Unlimited-Vector |
|---|---|---|
| Foreground IoU medio | 0,7633 | 0,7633 (empate) |
| RGB SSIM medio | 0,8748 | 0,8748 (empate) |
| Salidas renderizables | 4/4 | 4/4 |
| Retencion de salida original | — | 4/4 |

No se han publicado resultados en benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible; el modelo no esta orientado a esas tareas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el repo original ocupa 6,7 GB en safetensors, por lo que en BF16 se requiere al menos esa cantidad mas overhead de activaciones.
- GPU recomendadas: NVIDIA con soporte BF16 (la model card menciona "BF16-capable NVIDIA GPU" para inferencia local); no se especifican modelos concretos como A100, H100 o RTX 4090.
- Cabe en GPU consumer: probablemente si, dado el tamano del checkpoint, pero no se confirma en la informacion disponible.
- Opciones de despliegue: Transformers con implementacion custom incluida en el repo; repos GGUF, MLX (Apple Silicon) y ONNX (navegador, WebGPU); ejecucion remota via Modal (`cloud.py`).
- Latencia y throughput: no disponibles. La decodificacion por defecto usa 8.192 tokens nuevos y la evaluacion 1.536 tokens greedy.
- Requisitos de sistema: Python 3.11 y libreria Cairo para inferencia local; Python 3.12 con `modal==1.6.4` para ejecucion remota.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Unlimited-Vector (este) | no disponible (repo 6,7 GB) | no disponible | Imagen-a-SVG de graficos simples e iconos | MIT | HF + GGUF + MLX + ONNX |
| baidu/Unlimited-SVG (base) | no disponible | no disponible | Imagen-a-SVG general | MIT (segun model card) | HF |
| StarVector (alternativa de vectorizacion) | no disponible en la informacion | no disponible | Imagen-a-SVG | no disponible | no disponible |
| VTracer / Potrace (no neuronales) | no aplica | no aplica | Trazado vectorial clasico | GPL / otras | Amplia |

No se dispone de datos de benchmarks comparativos con alternativas neuronales de vectorizacion en la informacion proporcionada; la comparativa con StarVector y trazadores clasicos es cualitativa y debe verificarse antes de usarse en produccion.

## Limitaciones y advertencias

- Alcance muy restringido: solo layouts de grafico de tres a seis valores, una serie de datos y eje compartido; fotografias, ilustraciones densas, diagramas con texto y estilos de grafico generales quedan fuera del benchmark medido.
- Los graficos sinteticos de entrenamiento y evaluacion comparten generador y convenciones de layout, lo que puede inflar las metricas de validacion respecto a datos reales.
- En los cuatro fixtures publicados de Observable Plot el modelo no mejoro al base (empate en IoU y SSIM), lo que sugiere poca generalizacion fuera de sus layouts.
- Riesgo de alucinacion estructural: la cabeza de lectura puede proponer geometrias incorrectas en graficos no soportados; la comparacion raster mitiga pero no elimina este riesgo.
- Idiomas soportados no documentados; el modelo no esta orientado a texto multilingue.
- El checkpoint se distribuye como un unico repo de 6,7 GB con codigo custom (`custom_code`), lo que exige confiar en la implementacion incluida y complica la auditoria.
- La licencia MIT se hereda del modelo base, pero conviene verificar las condiciones de baidu/Unlimited-SVG y de lucide-static 0.468.0 para uso comercial.
- El modelo se creo y actualizo en diciembre de 2026 segun los metadatos, con solo 17 descargas y 2 likes; no hay validacion independiente de los resultados reportados.
- La inferencia local requiere Cairo y Python 3.11, y la remota depende de un workspace privado de Modal, lo que anade dependencias operativas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Lucasgitguy-co/Unlimited-Vector
- Repo GGUF: https://huggingface.co/Lucasgitguy-co/Unlimited-Vector-GGUF
- Repo MLX: https://huggingface.co/Lucasgitguy-co/Unlimited-Vector-MLX
- Repo ONNX (navegador, WebGPU): https://huggingface.co/Lucasgitguy-co/Unlimited-Vector-ONNX
- Codigo, scripts de entrenamiento y evaluacion: https://github.com/Gitguy268/unlimited-vector
- Modelo base: https://huggingface.co/baidu/Unlimited-SVG
- Paquete de iconos lucide-static 0.468.0: no disponible como enlace directo en la informacion (referenciado como archivo npm `.tgz`)
