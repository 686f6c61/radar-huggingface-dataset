# fastforks/detr-r101-coco-fp16

## Resumen

`fastforks/detr-r101-coco-fp16` es una conversion a FP16 del checkpoint original DETR (Detection Transformer) con backbone ResNet-101 entrenado sobre COCO, publicado por el usuario fastforks. No es un modelo nuevo: es un artefacto de inferencia derivado del release oficial de Facebook Research (Meta AI), con las proyecciones query, key y value empaquetadas divididas de nuevo y 104 capas BatchNorm plegadas en las convoluciones adyacentes. Las cabezas de clasificacion y de cajas se mantienen en FP32.

El objetivo es reducir el peso en disco de 242,85 MB a 121,68 MB y acelerar la inferencia en GPU sin reentrenar. El autor verifica que, tras separar las proyecciones QKV, los 785 tensores originales coinciden por forma, dtype y SHA-256 con los tensores convertidos de la version de Transformers de Meta, lo que da garantias de equivalencia numerica.

Es relevante porque DETR es una referencia clasica de deteccion de objetos end-to-end sin NMS ni anchors, y esta version permite desplegarlo en GPUs de consumo con menor huella de memoria. La contrapartida es que depende de un loader especifico de FastForks que sepa leer los metadatos de plegado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder con backbone ResNet-101 (DETR) |
| Parametros totales | no disponible (repo de 0,1 GB en FP16) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, no de lenguaje) |
| Tipos de cuantizacion | FP16 (con cabezas `bbox_embed` y `class_embed` en FP32) |
| Idiomas soportados | no disponible (modelo de vision) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (generado por `tools/fp16_autokeep.py`) |

## Arquitectura y entrenamiento

DETR (Detection Transformer) es un detector de objetos end-to-end: un backbone ResNet-101 extrae caracteristicas, un encoder Transformer las procesa y un decoder Transformer con object queries aprende a predecir directamente conjuntos de cajas y clases, eliminando la necesidad de anchors y de supresion no maxima (NMS). El checkpoint original fue entrenado por Facebook Research sobre COCO.

Esta publicacion no incluye reentrenamiento. El proceso consiste en: (1) aplanar el checkpoint original `detr-r101-2c7b67e5.pth` a safetensors; (2) convertir a FP16 con la opcion `--fold` para plegar 104 capas BatchNorm en las convoluciones; y (3) mantener en FP32 los prefijos `bbox_embed.` y `class_embed.`. El autor reporta que todos los tensores fuente coinciden con los de `facebook/detr-resnet-101` por forma, dtype y SHA-256, salvo cuatro contadores de batch anadidos por Transformers.

## Capacidades

- Deteccion de objetos end-to-end sobre imagenes (cajas delimitadoras y clases COCO).
- Prediccion de conjuntos sin NMS ni anchors.
- Inferencia en FP16 con cabezas de regresion y clasificacion en FP32 para preservar precision.
- No soporta generacion de texto, tool calling, agentes, razonamiento multi-paso ni capacidades multilingues.
- No dispone de modo de pensamiento, vision multimodal generativa ni audio.

## Casos de uso

- Deteccion de objetos en pipelines de vision por computador: el modelo predice directamente conjuntos de cajas y etiquetas COCO, lo que simplifica el postprocesado al no requerir NMS.
- Prototipado rapido en GPUs de consumo: al ocupar la mitad en disco (121,68 MB) y ejecutarse en FP16, cabe comodamente en tarjetas como RTX 5060 Ti, donde el autor valido la conversion.
- Sistemas de conteo y localizacion en imagenes: util para tareas como conteo de vehiculos o personas en escenas, aprovechando las clases de COCO.
- Base para fine-tuning posterior: al estar bajo Apache-2.0 y coincidir tensor a tensor con el checkpoint de Meta, sirve como punto de partida con menor coste de almacenamiento.
- Validacion de equivalencia numerica: los modos `portable` y `kernels` reproducen bit a bit la ejecucion FP16 original, lo que permite usarlo como referencia en pruebas de regresion de inferencia.
- Integracion en entornos con loader FastForks: adecuado cuando el stack ya usa este runtime y selecciona automaticamente el archivo en una descarga CUDA FP16 nueva.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor solo reporta validacion de equivalencia bit a bit en una RTX 5060 Ti:

| Modo | Tensores | Llamadas de referencia |
|---|---:|---:|
| portable | 402 | 1 |
| kernels | 403 | 2 |

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; el peso en disco es de 121,68 MB en FP16, por lo que la huella de inferencia es reducida.
- GPU recomendadas: RTX 5060 Ti (validada por el autor); cualquier GPU CUDA con soporte FP16 deberia ser suficiente.
- Cabe en GPU de consumo: si, segun la validacion del autor en RTX 5060 Ti.
- Opciones de despliegue: loader de FastForks con soporte de metadatos de plegado; para precision completa, el checkpoint original de DETR. No se menciona compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| fastforks/detr-r101-coco-fp16 | no disponible (121,68 MB en FP16) | no aplica | equivalencia bit a bit con el original FP16 | Apache-2.0 | Hugging Face |
| facebook/detr-resnet-101 | no disponible | no aplica | checkpoint de referencia de Meta | Apache-2.0 | Hugging Face |
| DETR original (Facebook Research) | no disponible (242,85 MB) | no aplica | release oficial | Apache-2.0 | dl.fbaipublicfiles.com |

## Limitaciones y advertencias

- Requiere un loader de FastForks que lea los metadatos de plegado; no es un safetensors estandar cargable por cualquier runtime.
- Para precision completa debe usarse el archivo original; esta version es solo FP16.
- Las cabezas `bbox_embed` y `class_embed` permanecen en FP32, por lo que no es una conversion FP16 pura.
- Modelo de vision: no soporta texto, idiomas ni tareas de lenguaje.
- Solo detecta las clases del dataset COCO; no cubre categorias fuera de ese conjunto.
- Riesgo de alucinacion en el sentido de falsos positivos o cajas imprecisas propio de cualquier detector; no hay metricas publicadas en esta ficha para cuantificarlo.
- La licencia Apache-2.0 permite uso comercial, pero conviene revisar el archivo NOTICE de atribucion incluido en el repo.
- El repo tiene 0 descargas y 0 likes en el momento de la consulta; es un artefacto reciente sin validacion comunitaria amplia.

## Enlaces

- Hugging Face: https://huggingface.co/fastforks/detr-r101-coco-fp16
- Checkpoint original: https://dl.fbaipublicfiles.com/detr/detr-r101-2c7b67e5.pth
- Repositorio DETR de Facebook Research: https://github.com/facebookresearch/detr
- Version de Transformers de Meta: https://huggingface.co/facebook/detr-resnet-101
- Herramientas FastForks (commit fijado): https://github.com/kleinicke/fastforks/tree/0432b01e2f2acfe6705d1c9f8a892da156bfe70f/tools
- Repositorio FastForks: https://github.com/kleinicke/fastforks
