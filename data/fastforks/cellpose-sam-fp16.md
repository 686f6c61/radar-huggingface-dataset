# fastforks/cellpose-sam-fp16

## Resumen

cellpose-sam-fp16 es una conversion a float16 del modelo de segmentacion celular mouseland/cellpose-sam (tambien conocido como `cpsam`), publicada por el proyecto fastforks. No se trata de un modelo nuevo ni de un reentrenamiento: es el mismo checkpoint del autor original, con los pesos convertidos de float32 a float16 de forma determinista para reducir a la mitad el espacio en disco y la memoria de inferencia en GPU. El autor original del modelo base es el equipo de MouseLand (Cellpose), y la conversion la mantienen los responsables de fastforks, que no estan afiliados a los autores.

El modelo base es un segmentador de imagenes de microscopia basado en el paradigma Cellpose-SAM, que combina el backbone de Segment Anything (SAM) con la cabeza de prediccion de flujos de Cellpose para segmentar celulas y nucleos en imagenes de microscopia. Es relevante porque la segmentacion celular es una tarea central en biologia celular y analisis de imagen biomedica, y esta version reduce el peso del checkpoint de 1233,6 MB a 612,3 MB sin perdida medible en la salida, lo que facilita su despliegue en GPUs de consumo.

La informacion disponible no detalla el numero de parametros, la longitud de contexto (no aplica, es un modelo de vision) ni los idiomas. La ficha se limita a lo que la model card y los metadatos de Hugging Face permiten afirmar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Segmentador de imagenes basado en backbone tipo SAM con cabeza de flujos de Cellpose (detalles exactos no disponibles) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision) |
| Tipos de cuantizacion | float16 (101 de 348 tensores en coma flotante convertidos; el resto se mantiene en float32) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | BSD-3-Clause |
| Formato de pesos | safetensors (fichero unico `cellpose-sam-fp16.safetensors`, 612,3 MB) |

## Arquitectura y entrenamiento

El modelo base cellpose-sam es un segmentador de imagenes de microscopia que integra el backbone de Segment Anything (SAM) con la estrategia de prediccion de flujos de Cellpose, que modela el movimiento de cada pixel hacia el centro de su celula para separar instancias. La model card no detalla el numero de capas, la dimension de los embeddings ni el dataset de entrenamiento, por lo que esos datos no estan disponibles en la informacion proporcionada.

La conversion realizada por fastforks no implica reentrenamiento ni ajuste fino. El checkpoint original en float32 (formato torch pickle, 1233,6 MB) se lee con `torch.load(weights_only=True)`, se aplana a safetensors float32 y despues se convierte a float16 con `convert_fp16.py`. La conversion es selectiva: solo 101 de los 348 tensores en coma flotante pasan a float16; se mantienen en float32 las estadisticas de normalizacion, los embeddings de posicion y de tokens, los tensores 0-d y 1-d, y cualquier matriz en la que float16 introduciria un error relativo superior a 1e-3 o valores absolutos mayores que 65504. Los nombres de las claves, las formas y los tensores enteros quedan inalterados.

## Capacidades

- Segmentacion de celulas y nucleos en imagenes de microscopia (la tarea principal del modelo base).
- Deteccion de instancias celulares mediante prediccion de flujos, lo que permite separar celulas en contacto.
- Inferencia en float16 sobre CUDA con el runner de fastforks, con resultados identicos a los del checkpoint original segun la verificacion del autor de la conversion.
- Carga como safetensors estandar con `load_state_dict`, que convierte los tensores float16 al dtype del modelo.
- No soporta generacion de texto, razonamiento, codigo, matematicas, vision general, tool calling ni agentes: es un modelo especializado de segmentacion.
- Capacidades multilingues no aplicables.

## Casos de uso

- Analisis de imagenes de microscopia de fluorescencia: el modelo segmenta celulas y nucleos en cultivos celulares, lo que permite contar celulas y medir morfologia en pipelines de analisis de imagen biomedica.
- Cuantificacion de confluencia celular: al segmentar instancias, se puede calcular el area ocupada por celulas en placas de cultivo para experimentos de proliferacion o citotoxicidad.
- Seguimiento de experimentos de high-content screening: la reduccion a float16 permite procesar lotes grandes de imagenes en GPUs de consumo, abaratando el analisis a escala de placas multi-pocillo.
- Segmentacion en entornos con VRAM limitada: al ocupar aproximadamente la mitad que el checkpoint original, cabe en GPUs de consumo como la RTX 5060 Ti empleada en la verificacion, lo que facilita el despliegue en estaciones de trabajo de laboratorio.
- Integracion en pipelines de investigacion reproducible: al ser un safetensors determinista con SHA-256 documentado, se puede fijar la version exacta del checkpoint en un flujo de analisis reproducible.
- Preprocesado para downstream de biologia computacional: las mascaras de instancias generadas sirven de entrada para tareas posteriores como clasificacion de fenotipos o analisis de expresion por celula.
- Despliegue en servidores de inferencia ligeros: el formato safetensors plano y el menor tamano simplifican la carga en servicios que no quieren depender de pickles de torch.

## Benchmarks y rendimiento

La model card no incluye resultados de benchmarks estandar (mIoU, Dice, etc.) del modelo base ni de la version float16. Lo que si documenta es una verificacion de equivalencia numerica frente al checkpoint original, ejecutada el 2026-12-08 en una NVIDIA GeForce RTX 5060 Ti con torch 2.14.1+cu130:

| Modo | Este fichero: error medio / maximo | Original: error medio / maximo | Salida este fichero vs original | Resultado |
|---|---|---|---|---|
| portable | boxes: 0,008621 / 0 (limite 0,02 / 0,25) | boxes: 0,008621 / 0 (limite 0,02 / 0,25) | identica | PASS |
| kernels | boxes: 0 / 0 (limite 0,02 / 0,25) | boxes: 0 / 0 (limite 0,02 / 0,25) | identica | PASS |

No se han publicado resultados de benchmarks de calidad de segmentacion en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el checkpoint ocupa 612,3 MB en disco; en inferencia hay que sumar activaciones y buffers, no cuantificados en la model card. Como referencia, la verificacion se ejecuto en una RTX 5060 Ti (16 GB de VRAM) sin incidencias.
- GPU recomendadas: cualquier GPU CUDA con soporte float16; la verificacion se hizo en RTX 5060 Ti. Para lotes grandes de imagenes conviene una GPU con mas VRAM (A100, H100, RTX 4090), aunque no hay datos de throughput publicados.
- Cabe en GPU de consumo: si, al menos en RTX 5060 Ti; el checkpoint original en float32 tambien cabria, pero esta version reduce el uso de memoria.
- Opciones de despliegue: el runner de fastforks (modos portable y kernels) y carga estandar con `load_state_dict` desde safetensors. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a un modelo de vision de este tipo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| cellpose-sam-fp16 (este) | no disponible | no aplica | safetensors float16 | BSD-3-Clause | Conversion float16 del base, 612,3 MB |
| mouseland/cellpose-sam | no disponible | no aplica | torch pickle float32 | BSD-3-Clause | Modelo base original, 1233,6 MB |
| Cellpose (versiones previas) | no disponible | no aplica | varios | BSD-3-Clause | Familia de segmentadores de MouseLand; datos concretos no disponibles en la informacion |

No se dispone de datos de otros segmentadores comparables (por ejemplo, variantes de SAM para microscopia) en la informacion proporcionada.

## Limitaciones y advertencias

- Es una conversion de pesos, no un modelo nuevo: hereda cualquier limitacion del modelo base cellpose-sam, cuyos detalles de entrenamiento y sesgos no se documentan en la informacion disponible.
- Riesgo de error en la segmentacion en imagenes fuera de la distribucion de entrenamiento (microscopias atipicas, tinciones no vistas); la model card no cuantifica este riesgo.
- La conversion float16 mantiene en float32 los tensores sensibles, pero no se documenta el impacto en imagenes de alta dinamica mas alla de la prueba de equivalencia realizada.
- Licencia BSD-3-Clause: permite uso comercial con atribucion y sin endoso; el copyright permanece con los autores originales y la conversion es de los mantenedores de fastforks.
- fastforks no esta afiliado a los autores del modelo base; para produccion conviene validar contra el checkpoint original.
- No apta para tareas de lenguaje, razonamiento ni agentes: es un segmentador de imagenes especializado.
- El repo tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia de uso comunitario.

## Enlaces

- Hugging Face: https://huggingface.co/fastforks/cellpose-sam-fp16
- Modelo base: https://huggingface.co/mouseland/cellpose-sam
- Revision concreta del base: https://huggingface.co/mouseland/cellpose-sam/tree/7c61431b5fbb078f3296754bd15d9f51b320f837
- Repositorio fastforks: https://github.com/kleinicke/fastforks
- Licencia upstream de Cellpose: https://github.com/MouseLand/cellpose/blob/HEAD/LICENSE
