# gustine/FLUX.2-klein-4B-SDNQ-8bit-dynamic-hadamard256

## Resumen

FLUX.2-klein-4B-SDNQ-8bit-dynamic-hadamard256 es una version cuantizada a INT8 del modelo de difusion FLUX.2 [klein] 4B de Black Forest Labs, publicada por el usuario gustine en Hugging Face. La cuantizacion se ha realizado con SDNQ (Stochastic Differentiable Neural Quantization) empleando cuantizacion dinamica de 8 bits junto con una rotacion de Hadamard de grupo 256, una tecnica que reduce la varianza de los valores activados antes de cuantizarlos y que permite mantener la calidad de generacion con un menor consumo de memoria.

El modelo resultante conserva los 3.879.138.816 parametros del original (no es pruning) pero almacena los pesos en precision reducida, lo que reduce el tamano del repositorio a 8,7 GB. Su pipeline declarado en diffusers es image-to-image y la licencia es Apache 2.0. Es relevante para desarrolladores que quieran ejecutar FLUX.2 klein 4B en GPUs con VRAM limitada sin recurrir a cuantizaciones de menor precision (4 bits) y aceptando el pequeño sobrecoste de calculo que introduce la rotacion de Hadamard.

No se dispone de informacion adicional sobre el entrenamiento, los idiomas o resultados de evaluacion en la documentacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de difusion (FLUX.2 [klein] 4B), detalles internos no disponibles |
| Parametros totales | 3.879.138.816 (pesos completos segun metadatos del Hub) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | INT8 dinamica con rotacion de Hadamard, group size 256 (SDNQ) |
| Idiomas soportados | no disponible (la entrada de texto del modelo de difusion es en lenguaje natural; no hay lista oficial) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria diffusers) |

## Arquitectura y entrenamiento

Se trata de una version cuantizada del modelo FLUX.2 [klein] 4B de Black Forest Labs, un modelo de difusion orientado a generacion y edicion de imagenes con 3,88 mil millones de parametros. La cuantizacion se ha aplicado con SDNQ 0.2.0, mediante cuantizacion dinamica INT8 y rotacion de Hadamard con tamano de grupo 256. La rotacion de Hadamard es una transformacion ortogonal que distribuye la energia de los vectores de activacion/peso de forma mas uniforme, reduciendo los outliers que degradan la precision de la representacion en 8 bits.

Los datos de entrenamiento del modelo base (numero de tokens, composicion del dataset, uso de RLHF o DPO, etc.) no estan disponibles en la informacion proporcionada. Tampoco se detalla si la cuantizacion fue calibrada con un conjunto de imagenes concreto, aunque el uso de cuantizacion dinamica sugiere que los factores de escala se calculan en tiempo de inferencia por grupo.

El uso recomendado por el autor indica CFG 1 y 4 pasos de muestreo, lo que sugiere que el modelo base incorpora destilacion o un schedule de pocos pasos.

## Capacidades

- Generacion de imagenes a partir de texto (image-to-image pipeline en diffusers).
- Edicion de imagenes guiada por prompt, al tratarse de un pipeline image-to-image.
- Muestreo en pocos pasos: el autor recomienda 4 pasos con CFG 1.
- Compatible con aceleracion por Triton (requerido segun la model card).
- No se documentan capacidades de tool calling, agentes, vision de entrada, audio ni razonamiento multi-paso.
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Prototipado de pipelines de generacion de imagenes en equipos con GPUs de 12-16 GB de VRAM: la version INT8 reduce el espacio de pesos frente al modelo original y permite cargar el modelo en tarjetas consumer de gama alta.
- Edicion de imagenes en produccion con requisitos moderados de calidad: el pipeline image-to-image permite aplicar transformaciones guiadas por prompt sobre imagenes existentes con 4 pasos de muestreo, lo que reduce el coste por imagen.
- Integracion en aplicaciones web con backend diffusers: al mantener el formato safetensors y la libreria diffusers, se puede sustituir el modelo base por esta variante sin reescribir el pipeline de carga.
- Generacion de variaciones de producto para catalogos de comercio electronico: el modo image-to-image permite partir de una foto base y generar variantes de estilo o fondo con prompts controlados.
- Investigacion sobre cuantizacion de modelos de difusion: el modelo sirve como referencia para evaluar el impacto de INT8 dinamico con rotacion de Hadamard (group size 256) en la fidelidad de generacion frente a FP16/BF16 y frente a cuantizacion de 4 bits.
- Despliegue en entornos con memoria compartida o inferencia por lotes pequenos: el menor tamano de pesos (8,7 GB en repositorio) facilita servir varias instancias o compartir GPU con otros servicios.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo incluye una imagen de muestra generada con el prompt "A cat holding a sign that says hello world" y semilla 922520, sin metricas cuantitativas (FID, CLIP score, etc.).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial. Como referencia orientativa, un modelo de ~3,88 mil millones de parametros en INT8 con group size 256 ocupa aproximadamente 4 GB de pesos; el total en GPU depende de los buffers de activacion, del VAE y del codificador de texto del pipeline, que no se detallan en la informacion.
- GPU recomendadas: no disponibles en la informacion proporcionada. El requisito de Triton sugiere GPUs NVIDIA compatibles con Triton (Ampere o posteriores).
- ¿Cabe en consumer GPU?: no se indica de forma explicita; por el tamano de pesos en INT8 es plausible en GPUs consumer con 12 GB o mas, pero no hay confirmacion en la documentacion.
- Opciones de despliegue: diffusers (Git), Torch, SDNQ 0.2.0 y Triton, segun la model card. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a modelos de difusion en el formato descrito).
- Latencia y throughput: no disponibles. La recomendacion de 4 pasos con CFG 1 indica un coste de muestreo bajo, pero no hay cifras medidas.

## Comparativa con modelos similares

| Modelo | Parametros | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|
| gustine/FLUX.2-klein-4B-SDNQ-8bit-dynamic-hadamard256 | 3.879.138.816 | INT8 dinamica + Hadamard (grupo 256) | Apache 2.0 | Hugging Face (0 descargas, 0 likes en el momento de la consulta) |
| black-forest-labs/FLUX.2-klein-4B (base) | 4B (segun nombre) | Ninguna (pesos originales) | No especificada en la informacion proporcionada | Hugging Face |
| Otras variantes cuantizadas de FLUX.2 klein 4B | no disponible | no disponible | no disponible | no disponible |

La comparativa con modelos de otros fabricantes (por ejemplo, otros modelos de difusion de ~4B) no se puede elaborar con datos de la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan en la informacion disponible; al ser un modelo de difusion entrenado con datos web, es esperable que herede sesgos del dataset base, pero no hay analisis publicado en la ficha.
- Riesgo de alucinacion visual: no hay evaluaciones de fidelidad al prompt en la informacion; la cuantizacion INT8 puede introducir artefactos en imagenes de detalle fino.
- Limitaciones de contexto o idioma: no se especifican idiomas soportados ni longitud de prompt maxima.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero se debe verificar que la licencia del modelo base (FLUX.2 klein 4B) sea compatible, ya que la informacion proporcionada no la detalla.
- La cuantizacion SDNQ requiere la libreria SDNQ 0.2.0 y Triton; sin estas dependencias el modelo no se puede cargar correctamente.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta; no hay validacion comunitaria ni resultados independientes que confirmen la calidad de la cuantizacion.
- Se recomienda CFG 1 y 4 pasos; usar otros valores puede degradar la calidad, pero no se documenta el efecto.
- El enlace de sample.png y el prompt de ejemplo son la unica evidencia visual de calidad disponible.

## Enlaces

- Hugging Face: https://huggingface.co/gustine/FLUX.2-klein-4B-SDNQ-8bit-dynamic-hadamard256
- Modelo base: https://huggingface.co/black-forest-labs/FLUX.2-klein-4B
- Repositorio SDNQ: https://github.com/Disty0/sdnq
- No se han encontrado otros enlaces relevantes en la busqueda web (los resultados devueltos corresponden a una artista musical, una localidad de California y una pagina de desambiguacion, sin relacion con el modelo).
