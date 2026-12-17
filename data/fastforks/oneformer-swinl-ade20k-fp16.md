# fastforks/oneformer-swinl-ade20k-fp16

## Resumen

`fastforks/oneformer-swinl-ade20k-fp16` es una conversion a FP16 del checkpoint `shi-labs/oneformer_ade20k_swin_large`, un modelo OneFormer de segmentacion semantica entrenado sobre ADE20K y desarrollado originalmente por SHI Labs (Jain et al.). No es un modelo de lenguaje: es un modelo de vision para segmentacion de imagenes, con backbone Swin Transformer Large y un modulo de consultas (query transformer) que permite resolver tareas de segmentacion con una sola arquitectura unificada.

La contribucion de `fastforks` es exclusivamente de empaquetado: convierte los pesos originales en PyTorch (`pytorch_model.bin`, 879,52 MB) a safetensors en FP16 (449,47 MB) sin reentrenar, manteniendo en FP32 los tensores sensibles a la precision (vectores y el task encoder y query transformer del decodificador). El resultado reduce a la mitad el peso en disco y en descarga, con salidas identicas verificadas en una RTX 5060 Ti.

Es relevante para quien necesite desplegar segmentacion semantica ADE20K con menor huella de almacenamiento y carga en CUDA FP16, aceptando que el modelo solo cubre segmentacion semantica (no panoptica ni de instancias) y que la licencia MIT del checkpoint no cubre los terminos del dataset ADE20K.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | OneFormer (Swin Transformer Large como backbone + query transformer / task encoder) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision) |
| Tipos de cuantizacion | FP16 (pesos convertidos), con tensores seleccionados en FP32 |
| Idiomas soportados | no disponible (modelo de vision, sin componente linguistico) |
| Licencia | MIT (checkpoint); Apache-2.0 para el conversor; aviso Swin de Microsoft; terminos ADE20K para el dataset |
| Formato de pesos | safetensors (`oneformer-swinl-ade20k-fp16.safetensors`, SHA-256 `a57bed793a118b99977b76d60c9d9c9b48748c2310f5162453861f6b33f7e1f9`) |

## Arquitectura y entrenamiento

OneFormer combina un backbone Swin Transformer Large con un query transformer que genera un conjunto de consultas compartidas para distintas tareas de segmentacion, condicionadas por un task token. En esta variante el checkpoint esta especializado en segmentacion semantica sobre ADE20K (150 clases). El modelo original fue entrenado por SHI Labs; esta publicacion no reentrena nada: solo convierte el checkpoint fuente a FP16 y safetensors.

La conversion mantiene en FP32 los tensores de vectores y los prefijos `model.task_encoder.` y `model.transformer_module.decoder.query_transformer.`, que son los mas sensibles a la precision. El conversor (`convert_fp16.py`, Apache-2.0) y el script `flatten_checkpoint.py` estan en el repositorio `kleinicke/fastforks`. La validacion reportada compara los tensores materializados y las salidas de referencia entre checkpoint original y convertido en CUDA FP16 sobre una NVIDIA RTX 5060 Ti: 898 tensores y 1 llamada de referencia en modo portable, y 912 tensores y 1 llamada en modo kernels, con resultados identicos.

## Capacidades

- Segmentacion semantica de imagenes sobre el espacio de etiquetas de ADE20K (150 clases).
- Inferencia en CUDA FP16 con resultados equivalentes al checkpoint original segun la validacion del autor.
- Carga mediante la libreria `fastforks`, que selecciona automaticamente esta copia FP16 en descargas CUDA FP16 nuevas y recupera los ficheros complementarios originales por separado.
- No incluye segmentacion panoptica ni de instancias en esta variante (solo semantica).
- No dispone de generacion de texto, razonamiento, codigo, tool calling, agentes ni capacidades multilingues: es un modelo puramente visual.
- No se documentan modos especiales (thinking, vision-language, audio) ni soporte de prompts en lenguaje natural.

## Casos de uso

- Segmentacion semantica de escenas interiores y exteriores: el modelo asigna una de las 150 clases ADE20K a cada pixel, util para anotacion automatica de imagenes en pipelines de vision por computador.
- Preetiquetado para entrenamiento de modelos downstream: generar mascaras semanticas iniciales sobre datasets propios y revisarlas manualmente, reduciendo el coste de anotacion.
- Analisis de imagenes aereas o de satelite con clases ADE20K (vegetacion, edificios, carreteras): util como baseline rapido antes de entrenar un modelo especifico.
- Prototipado en entornos con VRAM y disco limitados: al ocupar 449,47 MB en lugar de 879,52 MB, cabe y carga mas rapido en GPUs consumer como la RTX 5060 Ti usada en la validacion.
- Integracion en servicios de moderacion o clasificacion de contenido visual: segmentar la imagen para localizar regiones de interes (personas, vehiculos, vegetacion) antes de aplicar reglas o clasificadores.
- Evaluacion comparativa de segmentadores: usar este checkpoint FP16 como referencia reproducible en benchmarks internos de segmentacion semantica ADE20K, siempre que se respeten los terminos del dataset.
- Despliegue en aplicaciones de edicion o retoque asistido: obtener mascaras por clase para seleccionar objetos o fondos en herramientas de imagen.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica validacion reportada es de equivalencia numerica entre checkpoint original y convertido en CUDA FP16 (898 y 912 tensores materializados, 1 llamada de referencia por modo, resultados identicos en RTX 5060 Ti). No hay cifras de mIoU, mAP ni latencia.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el checkpoint FP16 pesa 449,47 MB, por lo que la inferencia en FP16 requiere del orden de 1-2 GB de VRAM contando activaciones, aunque el autor no publica la cifra.
- GPU recomendadas: la validacion se realizo en una NVIDIA RTX 5060 Ti; no se documentan pruebas en A100, H100 ni otras GPU.
- Cabe en GPU consumer: si, al menos en RTX 5060 Ti segun la validacion; no se especifican otras.
- Opciones de despliegue: libreria `fastforks` (la unica soportada explicitamente en la model card); no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a un modelo de segmentacion.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `fastforks/oneformer-swinl-ade20k-fp16` | no disponible | no aplica | equivalencia FP16 verificada; sin mIoU publicado | MIT (checkpoint) | Hugging Face |
| `shi-labs/oneformer_ade20k_swin_large` | no disponible | no aplica | checkpoint original en FP32 | MIT | Hugging Face |
| Otros segmentadores ADE20K (p. ej. Mask2Former, SegFormer) | no disponible | no aplica | no disponible en la informacion proporcionada | no disponible | no disponible |

La comparativa se limita al checkpoint original del que deriva, ya que la informacion proporcionada no incluye datos de otros modelos.

## Limitaciones y advertencias

- Solo segmentacion semantica: no cubre segmentacion panoptica ni de instancias, pese a que la arquitectura OneFormer original las soporta en otros checkpoints.
- La licencia MIT cubre el checkpoint, pero el dataset ADE20K tiene sus propios terminos (`ade20k.csail.mit.edu/terms/`) que deben respetarse por separado; el paquete no incluye imagenes ni anotaciones de entrenamiento.
- El backbone Swin Transformer esta sujeto al aviso de Microsoft incluido en `LICENSE-Swin`; conviene revisarlo antes de uso comercial.
- La conversion a FP16 puede introducir diferencias numericas fuera del entorno validado (CUDA FP16 en RTX 5060 Ti); para maxima precision debe usarse el checkpoint original.
- El modelo depende de la libreria `fastforks` y de una version que liste este fichero en la model card; no se documenta compatibilidad con `transformers` estandar.
- Riesgo de sesgos y alucinacion visual: no hay informacion sobre sesgos del modelo ni sobre clases mal representadas en ADE20K.
- Sin datos de latencia, throughput ni requisitos de VRAM medidos, lo que dificulta planificar despliegues en produccion.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de adopcion ni mantenimiento continuado.

## Enlaces

- Hugging Face: https://huggingface.co/fastforks/oneformer-swinl-ade20k-fp16
- Modelo base: https://huggingface.co/shi-labs/oneformer_ade20k_swin_large
- Checkpoint fuente (PyTorch): https://huggingface.co/shi-labs/oneformer_ade20k_swin_large/resolve/4a5bac8e64f82681a12db2e151a4c2f4ce6092b2/pytorch_model.bin
- README del modelo base: https://huggingface.co/shi-labs/oneformer_ade20k_swin_large/blob/4a5bac8e64f82681a12db2e151a4c2f4ce6092b2/README.md
- Repositorio OneFormer (SHI Labs): https://github.com/SHI-Labs/OneFormer
- Licencia MIT original: https://raw.githubusercontent.com/SHI-Labs/OneFormer/4962ef6a96ffb76a76771bfa3e8b3587f209752b/LICENSE
- Conversor FastForks: https://github.com/kleinicke/fastforks/blob/0432b01e2f2acfe6705d1c9f8a892da156bfe70f/tools/convert_fp16.py
- Terminos del dataset ADE20K: https://ade20k.csail.mit.edu/terms/
