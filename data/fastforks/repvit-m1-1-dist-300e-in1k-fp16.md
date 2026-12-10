# fastforks/repvit-m1-1-dist-300e-in1k-fp16

## Resumen

repvit-m1-1-dist-300e-in1k-fp16 es una version cuantizada a float16 del modelo de clasificacion de imagenes RepViT-M1.1 entrenado por destilacion durante 300 epocas sobre ImageNet-1k, publicado originalmente por el equipo de timm. El autor de esta ficha de pesos es fastforks, un proyecto de herramientas de conversion que no tiene vinculacion con los autores originales del modelo. El modelo base es un backbone de vision de tipo RepViT (Reparameterized Vision Transformer), una arquitectura hibrida que combina bloques convolucionales y mecanismos de atencion de estilo transformer con reparametrizacion, disenada para obtener la precision de un transformer con el coste computacional de una CNN ligera.

La relevancia de esta publicacion es practica: reduce el peso del checkpoint de 35,5 MB a 27,2 MB (un 23,4 % menos) mediante dos transformaciones aplicadas sin reentrenamiento. Primero se pliegan 56 capas BatchNorm dentro de las convoluciones o capas lineales precedentes, eliminando esos tensores del fichero. Despues se convierte a float16 un subconjunto de tensores (30 de 391 tensores de coma flotante), manteniendo en float32 aquellos cuya conversion introduciria error numerico apreciable o desbordamiento. El resultado es un checkpoint mas pequeno y rapido de cargar, con verificacion byte a byte de equivalencia frente al original en modo portatil y de kernels sobre CUDA.

El modelo resuelve la tarea de clasificacion de imagenes en ImageNet-1k (1000 clases) y sirve como extractor de caracteristicas para tareas de vision por computador. No es un modelo generativo ni de lenguaje: no procesa texto ni mantiene conversaciones. Su interes para desarrolladores esta en el despliegue eficiente en entornos con recursos limitados, ya que su tamano reducido permite inferencia en CPU y en GPUs de consumo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RepViT (Reparameterized Vision Transformer), hibrida convolucional-atencion |
| Parametros totales | no disponible (checkpoint de 27,2 MB en float16 mixto) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, entrada de imagen) |
| Tipos de cuantizacion | float16 (mixta: 30 de 391 tensores en fp16, resto en fp32) |
| Idiomas soportados | no aplica (clasificacion de imagenes, sin capacidad linguistica) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (float16 mixto con BatchNorm plegado) |

## Arquitectura y entrenamiento

La arquitectura base es RepViT-M1.1, una variante de la familia RepViT que combina bloques de convolucion con mecanismos de atencion inspirados en transformers y emplea reparametrizacion estructural: durante el entrenamiento se usan ramas multiples que en inferencia se fusionan en una sola convolucion equivalente. El modelo base fue entrenado por destilacion (distillation) durante 300 epocas sobre ImageNet-1k, segun indica el nombre del checkpoint original de timm. El modelo resultante esta pensado para clasificacion de imagenes a resolucion estandar (tipicamente 224x224) y para extraccion de caracteristicas visuales.

Esta ficha de pesos concreta no reentrena nada: aplica un plegado de 56 capas BatchNorm en las convoluciones o capas lineales previas usando la formula w' = w * gamma / sqrt(var + eps), b' = (b - mean) * gamma / sqrt(var + eps) + beta, y despues convierte a float16 solo los tensores que no sufren error relativo superior a 1e-3 ni desbordamiento (|x| > 65504). Se conservan en float32 las estadisticas de normalizacion, los embeddings de posicion y de tokens, los tensores 0-d y 1-d, la cabeza de clasificacion y determinados bloques de las etapas 0 a 3. La verificacion realizada con `tools/fp16_autokeep.py` sobre una RTX 5060 Ti con torch 2.14.1+cu130 confirma que todos los tensores que el runner mantiene en memoria son byte-identicos a los del original tras el casteo, tanto en modo portatil como en modo kernels.

## Capacidades

- Clasificacion de imagenes en las 1000 clases de ImageNet-1k.
- Extraccion de caracteristicas visuales (embeddings) para tareas aguas abajo como deteccion, segmentacion o recuperacion por similitud.
- Inferencia eficiente en CPU y GPU gracias al tamano reducido del checkpoint (27,2 MB).
- Carga determinista y reproducible: la conversion esta documentada con script, commit y SHA-256.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No tiene capacidades multilingues ni de generacion de texto.
- No dispone de modo thinking, vision generativa ni audio.

## Casos de uso

- Clasificacion de imagenes en produccion con recursos limitados: el checkpoint de 27,2 MB cabe holgadamente en memoria y permite servir peticiones de clasificacion en CPUs o GPUs de gama baja, con menor tiempo de carga que el original de 35,5 MB.
- Preprocesado en pipelines de vision: usar el modelo como extractor de caracteristicas para alimentar un clasificador o un sistema de recuperacion de imagenes por similitud, aprovechando que la salida de embeddings se mantiene numericamente equivalente al original.
- Filtrado y moderacion de contenido visual: clasificar imagenes entrantes en categorias amplias antes de pasarlas a un modelo mayor, reduciendo coste computacional en la primera etapa del embudo.
- Etiquetado automatico de datasets: generar etiquetas preliminares de ImageNet-1k sobre grandes volumenes de imagenes en estaciones de trabajo sin GPU dedicada.
- Despliegue en dispositivos de borde: el tamano reducido y el plegado de BatchNorm simplifican el grafo de inferencia, lo que facilita la exportacion y ejecucion en entornos embebidos o contenedores ligeros.
- Prototipado e investigacion reproducible: al incluir SHA-256 del fichero y del original, ademas del script de conversion, sirve como referencia para validar pipelines de cuantizacion y plegado de capas sin reentrenar.
- Validacion de herramientas de conversion: util para comparar el comportamiento de fastforks frente a otras rutas de exportacion (ONNX, TorchScript) manteniendo la equivalencia numerica documentada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card unicamente documenta la verificacion de equivalencia numerica frente al checkpoint original (tensores byte-identicos en modo portatil y de kernels sobre CUDA, y superacion de los limites de `tests/test_golden.py`), pero no incluye cifras de precision top-1/top-5 en ImageNet-1k ni latencias medidas para esta ficha concreta.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en float16 mixto; el checkpoint ocupa 27,2 MB y el pico de memoria lo determina el tamano del lote y la resolucion de entrada, no los pesos.
- GPU recomendadas: cualquier GPU con soporte CUDA moderna; la verificacion se realizo en una NVIDIA GeForce RTX 5060 Ti. Tambien funciona en GPUs de gama de entrada y en CPU.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU de consumo actual e incluso en iGPUs, dado el reducido tamano del modelo.
- Opciones de despliegue: el modelo esta empaquetado para la libreria fastforks, que carga los pesos en modo portatil o de kernels. No se documenta soporte directo para vLLM, llama.cpp, Ollama ni TGI, que estan orientados a modelos de lenguaje. Para otros runtimes seria necesaria una exportacion adicional (por ejemplo a ONNX) no incluida en la informacion disponible.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| fastforks/repvit-m1-1-dist-300e-in1k-fp16 | no disponible (27,2 MB) | imagen 224x224 (tipico) | Apache-2.0 | Hugging Face (fastforks) | Version fp16 mixta con BatchNorm plegado |
| timm/repvit_m1_1.dist_300e_in1k | no disponible (35,5 MB) | imagen 224x224 (tipico) | Apache-2.0 | Hugging Face (timm) | Original float32, sin plegar |
| Otros backbones ligeros de timm (p. ej. MobileNetV3, EfficientNet-B0) | no disponible | imagen | Apache-2.0 / BSD | Hugging Face (timm) | Alternativas de la misma categoria de vision ligera; comparacion cuantitativa no disponible |

No se dispone de datos de rendimiento comparativo entre estas opciones en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo exclusivamente de vision: no procesa texto ni mantiene conversaciones; no debe presentarse como un modelo de lenguaje.
- Sesgos: al entrenarse sobre ImageNet-1k hereda los sesgos de etiquetado y de representacion de ese dataset; no se documenta ninguna mitigacion adicional en esta ficha.
- Riesgo de alucinacion: no aplica en el sentido generativo, pero el clasificador puede asignar etiquetas erroneas con alta confianza en imagenes fuera de la distribucion de ImageNet-1k.
- Limitaciones de contexto e idioma: no aplica contexto textual; las clases de salida estan fijadas a las 1000 de ImageNet-1k, sin soporte multilingue.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero el autor de la ficha (fastforks) no esta afiliado a los autores del modelo original; conviene conservar los avisos de licencia y atribucion.
- Conversion sin reentrenamiento: la equivalencia numerica esta verificada para el runner de fastforks, pero otros runtimes pueden no reproducir el mismo comportamiento si no aplican el plegado de BatchNorm de la misma forma.
- Compatibilidad: al estar empaquetado para la libreria fastforks, su uso con otras herramientas requiere conversion adicional no documentada en la informacion disponible.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay evidencia de uso en produccion ni de validacion por terceros.

## Enlaces

- Hugging Face: https://huggingface.co/fastforks/repvit-m1-1-dist-300e-in1k-fp16
- Modelo base en Hugging Face: https://huggingface.co/timm/repvit_m1_1.dist_300e_in1k/tree/425555381cd50f8def98edea8161378390389cb0
- Repositorio fastforks: https://github.com/kleinicke/fastforks
- Script de plegado y conversion: https://github.com/kleinicke/fastforks/blob/2d336cac46fc4adf2f242c197ff615e1a09e6a71/tools/fp16_autokeep.py
