# fastforks/alltracker-fp16

## Resumen

`fastforks/alltracker-fp16` es una conversion a precision mixta (FP16 con tensores sensibles retenidos en FP32) del checkpoint `aharley/alltracker` de Adam W. Harley, publicada por el proyecto FastForks el 17 de diciembre de 2026. No es un modelo de lenguaje: el checkpoint original corresponde a AllTracker, un sistema de seguimiento de puntos en video (tracking) basado en una red convolucional con modulos de refinamiento y embeddings temporales, segun se deduce de los nombres de tensores presentes en el proceso de conversion (`cnn.features.*`, `time_emb`, `update_block.refine.*`, `upsample_weight`).

La relevancia de esta publicacion es de infraestructura, no de capacidad: reduce el peso del checkpoint de 66,01 MB a 45,60 MB (un 30,9 % menos) sin reentrenamiento, lo que disminuye el coste de descarga y almacenamiento para inferencia en CUDA FP16. El autor de la conversion valida que los tensores y las salidas golden son identicos a los del checkpoint original cargado en CUDA FP16 sobre una RTX 5060 Ti.

La ficha se limita a lo documentado en la model card y en los metadatos de Hugging Face; al tratarse de una conversion de pesos y no de un modelo publicado con documentacion tecnica exhaustiva, numerosos datos de arquitectura, entrenamiento y benchmarks no estan disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red convolucional con refinamiento iterativo y embeddings temporales (derivada de `aharley/alltracker`; no se detalla en la informacion disponible) |
| Parametros totales | no disponible (checkpoint de 45,60 MB en FP16 mixto; el original pesa 66,01 MB) |
| Parametros activos | no aplica (no es un modelo MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FP16 con precision mixta: vectores y tensores sensibles a la precision se mantienen en FP32 |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | MIT (hereda la del modelo base `aharley/alltracker`; las herramientas de conversion estan bajo Apache-2.0) |
| Formato de pesos | safetensors (`alltracker-fp16.safetensors`) |
| Tamano del repositorio | 0,0 GB segun metadatos de Hugging Face |
| Libreria | `fastforks` |
| Modelo base | `aharley/alltracker` |
| SHA-256 esperado del safetensors | `45f17b0ae025032cfb9f4f2a0f45661c26c7ba7c04ab656916df8729c09a11cd` |

## Arquitectura y entrenamiento

El checkpoint procede de AllTracker (`aharley/alltracker`), un modelo de vision por computador para seguimiento de puntos en video. Los nombres de tensores que aparecen en el comando de conversion revelan una columna vertebral convolucional por etapas (`cnn.features.0` a `cnn.features.5`, con bloques internos `block.5` y parametros `layer_scale` tipo LayerScale), un modulo de embedding temporal (`time_emb`), un bloque de actualizacion con refinamiento iterativo (`update_block.refine.0` a `update_block.refine.5`, con proyecciones de atencion `attn.to_q`) y una etapa de sobremuestreo (`upsample_weight.2`). No se dispone de informacion sobre el numero de capas, dimensiones de los canales, resolucion de entrada ni numero de puntos rastreados.

No hubo entrenamiento ni ajuste fino en esta publicacion: FastForks convirtio el checkpoint original el 17 de diciembre de 2026 manteniendo en FP32 los vectores y los tensores sensibles a la precision (LayerScale, escalas aplicadas a proyecciones y a los embeddings temporales, y los bloques `block.5` de cada etapa). La conversion requiere la version de FastForks con los cambios de empaquetado de AllTracker y excluye los videos de entrenamiento. El proceso de reproduccion se documenta con dos scripts (`flatten_checkpoint.py` y `convert_fp16.py`) y una lista explicita de prefijos de tensores que se conservan en FP32.

## Capacidades

- Seguimiento de puntos en secuencias de video (point tracking), heredado del modelo base `aharley/alltracker`.
- Inferencia en precision mixta FP16 en CUDA con tensores criticos en FP32, pensada para reducir el peso del checkpoint sin perdida de fidelidad numerica respecto al original en FP16.
- Modos de ejecucion `portable` (236 tensores) y `kernels` (209 tensores) en el runner de FastForks.
- No es un modelo generativo de texto: no hay generacion de lenguaje, razonamiento, codigo, matematicas ni capacidades multilingues.
- No dispone de tool calling, function calling ni soporte de agentes.
- No dispone de modo de razonamiento (etiquetas think), vision generativa, audio ni otras capacidades multimodales mas alla del procesamiento de video propio de la tarea de tracking.

## Casos de uso

- Seguimiento de puntos en video para analisis de movimiento: el modelo rastrea puntos a lo largo de fotogramas, util en biomecanica, deporte o animacion; la version FP16 reduce el peso en disco y el tiempo de carga en pipelines de inferencia CUDA.
- Integracion en pipelines de vision por computador con FastForks: el archivo esta pensado para que FastForks lo seleccione automaticamente en nuevas descargas para inferencia CUDA FP16, simplificando el despliegue.
- Prototipado en equipos con GPU consumer: el checkpoint de 45,60 MB cabe holgadamente en cualquier GPU moderna (validado en una RTX 5060 Ti), lo que facilita experimentar con tracking en estaciones de trabajo modestas.
- Distribucion de modelos en entornos con ancho de banda limitado: la reduccion del 30,9 % en tamano respecto al original abarata la descarga y el almacenamiento en registros internos o contenedores.
- Reproduccion y auditoria de conversiones: el repositorio incluye SHA-256 esperado, scripts de conversion y lista de tensores preservados en FP32, lo que permite verificar la integridad del checkpoint en entornos regulados.
- Evaluacion comparativa de precision numerica: util para comprobar que la conversion FP16 mixta produce tensores y salidas golden identicos al original en CUDA FP16 antes de adoptarla en produccion.
- Base para futuras conversiones: el patron de conservar en FP32 LayerScale, escalas de proyeccion y embeddings temporales sirve de referencia para cuantizar otros checkpoints de la familia AllTracker.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica validacion reportada es de equivalencia numerica frente al checkpoint original en CUDA FP16 sobre una RTX 5060 Ti:

| Modo | Tensores | Llamadas golden | Resultado |
|---|---:|---:|---|
| portable | 236 | 1 | Tensores y salidas golden identicos al original en CUDA FP16 |
| kernels | 209 | 1 | Tensores y salidas golden identicos al original en CUDA FP16 |

Cada comparacion usa el mismo modo para ambos archivos. No se reportan metricas de calidad de tracking (por ejemplo, error de posicion o precision en datasets de video).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el checkpoint ocupa 45,60 MB en disco, por lo que la huella en memoria es pequena y el cuello de botella sera el coste de procesar fotogramas, no el peso del modelo.
- GPU recomendadas: no se especifican; la validacion se realizo en una RTX 5060 Ti en CUDA FP16.
- Cabe en GPU consumer: si, cualquier GPU NVIDIA con soporte CUDA FP16 deberia poder cargar el checkpoint; no se documentan requisitos minimos.
- Opciones de despliegue: el unico runtime documentado es FastForks, con los modos `portable` y `kernels`; no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo de tracking).
- Latencia y throughput: no disponibles.
- Requisito de software: FastForks con los cambios de empaquetado de AllTracker (rama `778bab609cecdff90cb76087260830800bfa1d4b` del repositorio `kleinicke/fastforks`).

## Comparativa con modelos similares

| Modelo | Parametros / tamano | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `fastforks/alltracker-fp16` | 45,60 MB (FP16 mixto) | no aplica | Equivalente al original en CUDA FP16 (validacion en RTX 5060 Ti) | MIT | Hugging Face, libreria `fastforks` |
| `aharley/alltracker` (original) | 66,01 MB (checkpoint `.pth`) | no aplica | Referencia de precision completa | MIT | Hugging Face |
| Otros modelos de point tracking | no disponible | no disponible | no disponible | no disponible | no disponible |

La unica alternativa comparable documentada es el checkpoint original `aharley/alltracker`, del que esta version deriva. No se dispone de informacion sobre otros modelos de seguimiento de puntos para establecer una comparativa tecnica.

## Limitaciones y advertencias

- No es un modelo de lenguaje ni multimodal generativo: no debe evaluarse con criterios de LLM (contexto, idiomas, tool calling).
- La model card no documenta sesgos, tasas de alucinacion ni limitaciones de contexto; al ser un modelo de vision, estos conceptos no aplican directamente, pero tampoco se reportan limitaciones de dominio (oclusiones, cambios de iluminacion, videos largos).
- La validacion de equivalencia es limitada: una llamada golden por modo y un unico hardware (RTX 5060 Ti); no se garantiza comportamiento identico en otras GPUs, versiones de CUDA o modos de ejecucion.
- Requiere una version concreta de FastForks con los cambios de empaquetado de AllTracker; con versiones anteriores el checkpoint puede no cargar.
- La licencia MIT del modelo base se mantiene, pero las herramientas de conversion estan bajo Apache-2.0; conviene revisar ambos textos antes de redistribuir.
- El repositorio figura con 0,0 GB en los metadatos de Hugging Face pese a que la model card indica 45,60 MB para el safetensors; verificar el SHA-256 antes de usar el archivo en produccion.
- No se incluyen los videos de entrenamiento en la conversion, por lo que no es posible reproducir el entrenamiento a partir de este repositorio.
- La fecha de creacion (diciembre de 2026) y la ausencia de descargas o likes indican que es una publicacion reciente y sin adopcion documentada.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/fastforks/alltracker-fp16
- Modelo base: https://huggingface.co/aharley/alltracker
- Model card del modelo base (version fijada): https://huggingface.co/aharley/alltracker/blob/c8ba31225828cab9ec512d0627f0f826e641a877/README.md
- Checkpoint original: https://huggingface.co/aharley/alltracker/resolve/c8ba31225828cab9ec512d0627f0f826e641a877/alltracker.pth
- Licencia del modelo base: https://raw.githubusercontent.com/aharley/alltracker/e7553135e7b361590dbccd10e2b274b024f41cd6/LICENSE
- Cambios de empaquetado de AllTracker en FastForks: https://github.com/kleinicke/fastforks/tree/778bab609cecdff90cb76087260830800bfa1d4b/src/fastforks/tracking/models/alltracker
- Herramientas de conversion de FastForks: https://github.com/kleinicke/fastforks/tree/778bab609cecdff90cb76087260830800bfa1d4b/tools
- Archivo `config.json` con `base_model_sha256`: https://huggingface.co/fastforks/alltracker-fp16/blob/main/config.json
