# fastforks/repvit-m2-3-dist-450e-in1k-fp16

## Resumen

`fastforks/repvit-m2-3-dist-450e-in1k-fp16` es una conversion a precision mixta (FP16) del checkpoint `timm/repvit_m2_3.dist_450e_in1k`, un modelo de vision por computador de la familia RepViT (RepViT by Wang et al., THU-MIG) distribuido por la libreria `timm`. No es un modelo de lenguaje: se trata de un backbone de clasificacion de imagenes preentrenado sobre ImageNet-1k con destilacion (etiqueta `dist_450e_in1k`, 450 epocas). La conversion la realiza el proyecto FastForks sin reentrenamiento, manteniendo en FP32 los tensores sensibles a la precision y los vectores, y plegando 116 capas BatchNorm en capas adyacentes.

El objetivo de esta version es reducir el peso del checkpoint de 95,54 MB a 50,96 MB para descargas e inferencia en CUDA FP16, manteniendo salidas identicas al original en las pruebas del autor. Es relevante para desarrolladores que despliegan clasificadores de imagen en produccion con requisitos de almacenamiento y ancho de banda ajustados, y que usan el ecosistema FastForks para seleccionar automaticamente la variante FP16.

La arquitectura es RepViT (RepViTBlock con token mixer y canal mixer, inspirada en arquitecturas hibridas CNN-ViT), orientada a eficiencia en dispositivos moviles. El tamano del repo es de 0,1 GB y la licencia es Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RepViT (RepViTBlock, hibrida CNN-ViT para vision) |
| Parametros totales | no disponible (checkpoint de 50,96 MB en FP16; el original pesa 95,54 MB) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de vision, no de lenguaje) |
| Tipos de cuantizacion | FP16 con vectores y tensores sensibles en FP32 (precision mixta) |
| Idiomas soportados | no disponible (modelo de vision, sin procesamiento de lenguaje) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (requiere loader compatible con FastForks para el archivo convertido) |

## Arquitectura y entrenamiento

El modelo base es `repvit_m2_3.dist_450e_in1k`, un RepViT de la variante M2.3 entrenado durante 450 epocas sobre ImageNet-1k con destilacion de un modelo profesor. RepViT combina bloques con token mixer (atención/mezcla de tokens) y canal mixer, buscando el rendimiento de ViT con la eficiencia de las CNN moviles. El checkpoint original se distribuye a traves de `timm` y esta fijado en el commit `4849e0914b6d4e692a558a51fe4c09698685d4cc`.

La conversion a FP16 se realizo sin reentrenamiento el 2026-12-17 con el conversor `fp16_autokeep.py` de FastForks. El proceso pliega 116 capas BatchNorm en capas adyacentes usando la misma aritmetica que el loader de inferencia, aplica una lista fija de tensores a mantener en FP32 (principalmente los `token_mixer` de todos los bloques y el `head`) y verifica cada tensor retenido en ambos modos CUDA. El SHA-256 esperado del archivo convertido es `bf4971776d0fc52119bee94cba672656b280b696ee78f7d27e91f6c2b6f6eb6f`. No se dispone de datos sobre el numero de tokens de entrenamiento ni sobre el uso de RLHF/DPO, ya que no aplica a un modelo de vision.

## Capacidades

- Clasificacion de imagenes (ImageNet-1k como tarea de preentrenamiento).
- Extraccion de caracteristicas visuales como backbone para tareas downstream (deteccion, segmentacion, clasificacion fine-tuned).
- Inferencia en CUDA FP16 con salidas identicas al checkpoint original segun la validacion del autor.
- No soporta generacion de texto, tool calling, agentes, razonamiento multi-paso ni capacidades multilingues.
- No dispone de modo thinking, vision generativa, audio ni otras capacidades especiales.
- Compatible con el ecosistema `timm` para carga y uso como backbone.

## Casos de uso

- Clasificacion de imagenes en produccion: el modelo puede clasificar imagenes en categorias ImageNet-1k o fine-tuned en dominios especificos, con un checkpoint de 50,96 MB que reduce el almacenamiento y el ancho de banda de descarga frente al original de 95,54 MB.
- Backbone para deteccion de objetos: se puede usar como extractor de caracteristicas en pipelines de deteccion (por ejemplo, integrado en frameworks que consumen backbones `timm`), aprovechando su eficiencia movil.
- Segmentacion semantica: como encoder en arquitecturas de segmentacion, donde la reduccion de peso facilita el despliegue en dispositivos con memoria limitada.
- Clasificacion en dispositivos edge: al ser un modelo RepViT orientado a eficiencia, es adecuado para inferencia en GPUs consumer o entornos con restricciones de VRAM, usando la variante FP16 para CUDA.
- Fine-tuning downstream: el checkpoint sirve como punto de partida para reentrenar en datasets propios de clasificacion, con la ventaja de partir de un modelo preentrenado con destilacion durante 450 epocas.
- Pipelines de vision en CI/CD: la verificacion de salidas identicas al original permite integrar la variante FP16 en tests de regresion sin cambiar los resultados esperados.
- Seleccion automatica en FastForks: los usuarios del ecosistema FastForks pueden usar esta version para que el loader seleccione automaticamente el archivo FP16 en nuevas descargas para inferencia CUDA FP16.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica validacion reportada por el autor es de equivalencia funcional en una RTX 5060 Ti: el checkpoint original cargado en CUDA FP16 y esta copia produjeron tensores de runner y salidas golden identicos en cada modo (modo portable: 432 tensores, 1 llamada golden; modo kernels: 487 tensores, 2 llamadas golden).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el checkpoint pesa 50,96 MB en FP16, por lo que la huella de memoria es muy reducida y cabe en cualquier GPU consumer.
- GPU recomendadas: el autor valido en una RTX 5060 Ti; por el tamano del modelo, es adecuado para GPUs consumer como RTX 3060, RTX 4060, RTX 4090, asi como A100/H100 para despliegues de alto throughput.
- Cabe en GPU consumer: si, con amplio margen, dado el tamano del checkpoint.
- Opciones de despliegue: el archivo convertido requiere un loader compatible con FastForks (usa metadatos de BatchNorm de FastForks); para uso generalista se recomienda el checkpoint original de `timm`. No se documentan opciones como vLLM, llama.cpp, Ollama o TGI, ya que no es un modelo de lenguaje.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `fastforks/repvit-m2-3-dist-450e-in1k-fp16` | no disponible (checkpoint 50,96 MB FP16) | no aplica (vision) | equivalencia funcional con el original en pruebas del autor | Apache-2.0 | Hugging Face (repo fastforks) |
| `timm/repvit_m2_3.dist_450e_in1k` | no disponible (checkpoint 95,54 MB) | no aplica (vision) | checkpoint original de referencia | Apache-2.0 | Hugging Face (timm) |
| Otras variantes RepViT de `timm` (p. ej. `repvit_m0_9`, `repvit_m1_0`, `repvit_m2_3`) | no disponible | no aplica (vision) | no disponible | Apache-2.0 | Hugging Face (timm) |

No se dispone de datos de benchmarks comparativos entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- El archivo convertido usa metadatos de BatchNorm de FastForks y requiere un loader compatible con FastForks; para uso generalista debe usarse el checkpoint original.
- La conversion no fue reentrenada; cualquier cambio de precision en tensores no retenidos podria afectar a tareas distintas de la validacion realizada por el autor.
- La validacion de equivalencia se realizo en una unica GPU (RTX 5060 Ti) y con dos modos concretos; no hay garantia de equivalencia en otras configuraciones.
- Es un modelo de vision: no procesa lenguaje, no tiene contexto textual ni capacidades multilingues.
- Riesgo de sesgo y alucinacion: no aplica en el sentido de modelos de lenguaje, pero un clasificador de imagen hereda los sesgos del dataset ImageNet-1k y del modelo profesor usado en la destilacion.
- Restricciones de licencia: Apache-2.0 permite uso comercial con atribucion y cumplimiento de los terminos de la licencia; debe conservarse el aviso NOTICE del repo.
- El repo tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia comunitaria de uso en produccion.
- No se documentan requisitos de version de CUDA ni de PyTorch mas alla de la reproduccion con PyTorch 2.14.1+cu130.

## Enlaces

- Hugging Face: https://huggingface.co/fastforks/repvit-m2-3-dist-450e-in1k-fp16
- Modelo base en Hugging Face: https://huggingface.co/timm/repvit_m2_3.dist_450e_in1k
- README del modelo base (commit fijado): https://huggingface.co/timm/repvit_m2_3.dist_450e_in1k/blob/4849e0914b6d4e692a558a51fe4c09698685d4cc/README.md
- Checkpoint original (safetensors): https://huggingface.co/timm/repvit_m2_3.dist_450e_in1k/resolve/4849e0914b6d4e692a558a51fe4c09698685d4cc/model.safetensors
- Repositorio FastForks: https://github.com/kleinicke/fastforks
- Conversor FP16 (commit fijado): https://github.com/kleinicke/fastforks/blob/a261f6af7f83bad9f9915f86f77f86f791f85d45/tools/fp16_autokeep.py
