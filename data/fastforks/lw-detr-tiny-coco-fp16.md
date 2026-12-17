# fastforks/lw-detr-tiny-coco-fp16

## Resumen

`fastforks/lw-detr-tiny-coco-fp16` es una conversion a precision FP16 del checkpoint `AnnaZhang/lwdetr_tiny_60e_coco`, que a su vez es una version para Transformers del detector de objetos LW-DETR (Lightweight DETR) de Chen et al. (Atten4Vis). No se trata de un modelo de lenguaje, sino de un modelo de vision por computador para deteccion de objetos, entrenado sobre COCO y Objects365.

La relevancia de esta publicacion es puramente operativa: FastForks ha reconvertido los pesos sin reentrenar, reduciendo el tamano del checkpoint de 48,27 MB a 26,74 MB, manteniendo en FP32 los vectores y tensores sensibles a la precision. El objetivo es acelerar la descarga y el almacenamiento en entornos de inferencia CUDA FP16, sin alterar las salidas del modelo.

La arquitectura subyacente es LW-DETR, un transformer de deteccion de objetos de la familia DETR con backbone ligero, disenado para inferencia eficiente. El modelo es de tamano "tiny", con licencia Apache-2.0 y sin datos de parametros, contexto ni idiomas aplicables (no es un modelo linguistico).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LW-DETR (transformer de deteccion de objetos, familia DETR) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision) |
| Tipos de cuantizacion | FP16 (con vectores y tensores sensibles en FP32) |
| Idiomas soportados | no aplica (modelo de vision) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

LW-DETR (Lightweight DETR) es un detector de objetos basado en transformer, desarrollado por Chen et al. en el grupo Atten4Vis. La familia LW-DETR se caracteriza por combinar un backbone ligero con un decoder transformer de tipo DETR, orientado a reducir el coste computacional frente a detectores DETR clasicos. El checkpoint original fue entrenado sobre COCO y Objects365, segun indica la model card.

Esta version concreta no ha sido reentrenada: FastForks ha convertido el checkpoint fuente `AnnaZhang/lwdetr_tiny_60e_coco` a FP16 el 2026-12-17. Los vectores y tensores seleccionados por sensibilidad a la precision permanecen en FP32. La validacion se realizo en una NVIDIA RTX 5060 Ti, comparando los tensores materializados y las salidas de referencia entre el checkpoint fuente y el convertido para inferencia CUDA FP16: 376 tensores en modo portable (1 llamada de referencia) y 376 tensores en modo kernels (2 llamadas de referencia), con resultados identicos. El proceso de conversion es reproducible mediante el script `convert_fp16.py` del repositorio FastForks, con SHA-256 esperado del fichero convertido `5465c91fcd74854fee9df54ceb1d88399f8a3079ffdf031ca8ceb9425068fab3`.

## Capacidades

- Deteccion de objetos en imagenes (bounding boxes y clases), heredada del checkpoint LW-DETR entrenado en COCO y Objects365.
- Inferencia en precision FP16 sobre CUDA, con vectores y tensores sensibles mantenidos en FP32.
- Carga mediante la libreria `fastforks` (library_name declarado en la model card).
- Compatibilidad con el flujo de FastForks, que descarga automaticamente esta copia en una descarga CUDA FP16 nueva y obtiene los ficheros companeros originales por separado.
- No es un modelo de lenguaje: no soporta generacion de texto, tool calling, agentes, razonamiento multi-paso ni capacidades multilingues.

## Casos de uso

- Deteccion de objetos en pipelines de vision por computador: el modelo puede integrarse como etapa de deteccion en flujos de analisis de imagen, aprovechando que el checkpoint FP16 reduce el coste de descarga y almacenamiento frente al original de 48,27 MB.
- Despliegue en entornos con ancho de banda o almacenamiento limitado: al ocupar 26,74 MB en lugar de 48,27 MB, es adecuado para distribuir el detector en contenedores, edge devices o repositorios con cuotas estrictas.
- Inferencia CUDA FP16 en GPUs consumer: la validacion se realizo en una RTX 5060 Ti, por lo que el modelo es apto para GPUs de gama media con soporte FP16.
- Prototipado rapido de aplicaciones de deteccion: al cargarse mediante la libreria `fastforks` y descargar automaticamente la copia FP16, simplifica la puesta en marcha en entornos de desarrollo.
- Reproduccion de resultados de LW-DETR: al mantener salidas identicas al checkpoint fuente en CUDA FP16, sirve para replicar experimentos del modelo original con menor huella de disco.
- Integracion en sistemas de analisis de imagenes con requisitos de trazabilidad: la model card documenta SHA-256 del checkpoint fuente y del convertido, lo que facilita la verificacion de integridad en produccion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica validacion reportada es la equivalencia de salidas entre el checkpoint fuente y el convertido en CUDA FP16 sobre una RTX 5060 Ti (376 tensores, 1 y 2 llamadas de referencia en modos portable y kernels respectivamente).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el checkpoint pesa 26,74 MB en FP16, por lo que la huella de pesos es muy reducida y el consumo dominante sera el de activaciones y el backbone.
- GPU recomendadas: NVIDIA RTX 5060 Ti (validada por el autor de la conversion); cualquier GPU con soporte CUDA FP16 deberia ser apta.
- Cabe en GPU consumer: si, la validacion se hizo en una RTX 5060 Ti.
- Opciones de despliegue: libreria `fastforks` (library_name declarado); no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplicables a un detector de objetos).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| fastforks/lw-detr-tiny-coco-fp16 | no disponible | no aplica | equivalencia con el checkpoint fuente en CUDA FP16 | Apache-2.0 | Hugging Face (0 descargas, 0 likes) |
| AnnaZhang/lwdetr_tiny_60e_coco | no disponible | no aplica | checkpoint fuente en precision original | Apache-2.0 | Hugging Face |
| xbsu/LW-DETR (pesos originales) | no disponible | no aplica | pesos originales de Atten4Vis | no disponible en la informacion | Hugging Face |

## Limitaciones y advertencias

- Es un modelo de deteccion de objetos, no un modelo de lenguaje: no debe evaluarse con criterios de LLM (contexto, idiomas, tool calling).
- La licencia Apache-2.0 cubre los pesos, pero no otorga derechos sobre los datasets COCO y Objects365 usados en el entrenamiento.
- El checkpoint no incluye imagenes ni anotaciones de entrenamiento.
- La conversion FP16 mantiene vectores y tensores sensibles en FP32; para precision completa debe usarse el checkpoint original.
- La model card indica que debe usarse una version de FastForks que liste este fichero en la model card; una descarga CUDA FP16 nueva selecciona esta copia automaticamente.
- El repositorio figura con 0.0 GB y 0 descargas en el momento de la consulta, lo que sugiere un uso muy limitado o reciente.
- No hay datos publicados de precision (mAP u otras metricas) en la informacion disponible.

## Enlaces

- Hugging Face: https://huggingface.co/fastforks/lw-detr-tiny-coco-fp16
- Modelo base: https://huggingface.co/AnnaZhang/lwdetr_tiny_60e_coco
- Checkpoint fuente: https://huggingface.co/AnnaZhang/lwdetr_tiny_60e_coco/resolve/4b636b514dcf623f6eafc9e1ab63b8ad5c513925/model.safetensors
- Pesos originales LW-DETR: https://huggingface.co/xbsu/LW-DETR/tree/449a4679fefcc3d8321fa4e4695cf8970c81cb18
- Repositorio LW-DETR (Atten4Vis): https://github.com/Atten4Vis/LW-DETR/tree/d5e6e6c4add2d24dafb965ced8b50163c50b9788
- Script de conversion FastForks: https://github.com/kleinicke/fastforks/blob/687875142dbe1084af60cbc97b5eaf37354d4d9f/tools/convert_fp16.py
