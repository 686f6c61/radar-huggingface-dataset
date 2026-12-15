# mobilint/efficientformerv2_s2_snap_dist_in1k

## Resumen

`efficientformerv2_s2_snap_dist_in1k` es un modelo de clasificacion de imagenes EfficientFormerV2 en su variante S2, publicado por Mobilint como artefacto compilado en formato MXQv7 para su toolchain de despliegue (etiqueta `aries-rb`). El modelo original procede de la coleccion `timm` de Hugging Face (`timm/efficientformerv2_s2.snap_dist_in1k`), entrenado sobre ImageNet-1k con destilacion ("snap_dist") y la configuracion estandar de EfficientFormerV2.

El problema que resuelve es la clasificacion de imagenes de alta eficiencia computacional: EfficientFormerV2 esta disenado como una red hibrida de atencion y convolucion con un diseno de token mixer y dimensionado de profundidad optimizado para latencia baja en hardware edge. La relevancia de esta publicacion concreta es que Mobilint distribuye el checkpoint ya compilado y verificado contra el conjunto de validacion de ImageNet, con una precision top-1 reportada de 0,81768 sobre 50 000 muestras.

Se trata de un artefacto de inferencia, no de un modelo de lenguaje: no procesa texto ni tiene ventana de contexto, y su interfaz esperada es la del runtime de Mobilint (modos `single`, `multi`, `global4` y `global8`).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | EfficientFormerV2 (hibrida de atencion y convolucion, variante S2) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de vision, sin contexto de texto) |
| Tipos de cuantizacion | MXQv7 (formato propio de Mobilint); cuantizaciones adicionales no disponibles |
| Idiomas soportados | no disponible (clasificacion de imagenes, sin componente linguistico) |
| Licencia | Apache-2.0 (codigo timm Apache-2.0; la model card del checkpoint declara Apache-2.0) |
| Formato de pesos | MXQv7 (directorio `aries-rb/`), tamano 20 578 733 bytes; SHA-256 `e3bff0ce245ea851af041c261a45c7d217d99660275f69781bce7824fcc3e43b` |

## Arquitectura y entrenamiento

EfficientFormerV2 es una familia de redes de vision que combina bloques de atencion con bloques convolucionales y aplica un esquema de dimensionado conjunto de profundidad y anchura, con el objetivo de reducir el coste de inferencia manteniendo la precision de clasificacion. La variante S2 corresponde a uno de los escalados pequenos de la familia; el sufijo `snap_dist_in1k` indica que el checkpoint se entreno sobre ImageNet-1k con destilacion desde un modelo profesor (variante "snap_dist" de la coleccion timm).

No se dispone en la informacion proporcionada del numero exacto de parametros, del numero de tokens/imagenes vistas durante el entrenamiento, ni de la composicion detallada del dataset mas alla de la referencia a ImageNet-1k. Tampoco se documenta el uso de tecnicas de ajuste como RLHF o DPO, que no aplican a un clasificador de imagenes. La innovacion relevante de esta publicacion es de despliegue: el checkpoint se compila a MXQv7 y se verifica con el release check 1.5.1 (run `20261205T111608Z-9908a736`, toolchain `2ce0bc8a4676`), con una retencion de precision top-1 del 99,5156 % respecto al modelo de referencia.

## Capacidades

- Clasificacion de imagenes en las 1000 clases de ImageNet-1k.
- Inferencia compilada para el runtime de Mobilint, con soporte de los modos `single`, `multi`, `global4` y `global8`.
- Ejecucion sobre hardware edge/acelerador compatible con la toolchain `aries-rb`.
- No soporta generacion de texto, razonamiento, codigo, matematicas, vision generativa, tool calling, agentes ni capacidades multilingues.
- No dispone de modo de razonamiento ni de etiquetas think.

## Casos de uso

- Clasificacion de imagenes en produccion edge: el modelo se despliega como clasificador de 1000 clases con un artefacto de aproximadamente 20 MB, adecuado para dispositivos con memoria limitada donde no cabe un backbone de mayor tamano.
- Filtrado previo en pipelines de vision: usar la prediccion top-1 como etapa de descarte rapido antes de pasar imagenes a un modelo mayor o a un revisor humano.
- Moderacion de contenido basada en categorias: clasificar imagenes entrantes en categorias de ImageNet para enrutar casos sensibles a revision.
- Etiquetado automatico de datasets: preanotar grandes volumenes de imagenes con las clases de ImageNet-1k y reducir el trabajo manual de anotacion.
- Monitorizacion de camaras o sensores: inferencia de baja latencia en el propio dispositivo para tareas de deteccion de presencia de objetos genericos.
- Benchmarking de hardware: el modelo, con su precision top-1 verificada de 0,81768 sobre 50 000 muestras, sirve como referencia reproducible para medir throughput y latencia de la toolchain de Mobilint en distintos modos de ejecucion.
- Validacion de pipelines de compilacion: comprobar que una version del toolchain mantiene la precision esperada comparando contra la retencion reportada del 99,5156 %.

## Benchmarks y rendimiento

| Metrica | Valor | Protocolo |
|---|---|---|
| Top-1 accuracy | 0,81768 | ImageNet, 50 000 muestras (`imagenet/val/all-50000`) |
| Retencion top-1 | 99,5156 % | Respecto al modelo de referencia |
| Release check | 1.5.1 | Run `20261205T111608Z-9908a736`, toolchain `2ce0bc8a4676` |

No se han publicado en la informacion disponible resultados de otros benchmarks (top-5, throughput, latencia) ni comparaciones numericas con modelos alternativos.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; el artefacto MXQv7 ocupa 20 578 733 bytes, por lo que la huella de pesos es de aproximadamente 20 MB, a la que hay que sumar activaciones y buffers del runtime.
- GPU recomendadas: no disponible; el tag `aries-rb` apunta al acelerador/runtime de Mobilint, no a GPUs de proposito general.
- Compatibilidad con GPU de consumo: no disponible; no se documenta soporte para RTX 4090 u otras GPUs consumer.
- Opciones de despliegue: runtime de Mobilint con la toolchain `aries-rb` y los modos `single`, `multi`, `global4` y `global8`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de artefacto.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| efficientformerv2_s2_snap_dist_in1k (esta ficha) | no disponible | no aplica (vision) | top-1 0,81768 en ImageNet (50 000 muestras) | Apache-2.0 | Hugging Face (Mobilint) y archivo `mblt-model-arxiv` |
| timm/efficientformerv2_s2.snap_dist_in1k | no disponible | no aplica (vision) | no disponible en la informacion | Apache-2.0 | Hugging Face (timm) |
| Otras variantes EfficientFormerV2 (S0, S1, L) | no disponible | no aplica (vision) | no disponible en la informacion | Apache-2.0 (timm) | Hugging Face (timm) |

No se dispone de datos de benchmarks de los modelos comparables en la informacion proporcionada, por lo que la comparacion se limita a licencia y disponibilidad.

## Limitaciones y advertencias

- Modelo exclusivamente de clasificacion de imagenes: no genera texto, no responde preguntas y no admite instrucciones en lenguaje natural.
- El dominio de clases esta fijado a las 1000 categorias de ImageNet-1k; cualquier objeto fuera de ese vocabulario se asignara a la clase mas cercana, con el riesgo de error consecuente.
- Riesgo de sesgo heredado del dataset ImageNet-1k y de la distribucion de sus anotaciones; no se documenta ninguna evaluacion de sesgo en la informacion disponible.
- La precision reportada (0,81768 top-1) corresponde al artefacto compilado y verificado con el release check 1.5.1; cambios de version del toolchain o del modo de ejecucion pueden alterar el resultado.
- El formato MXQv7 es propietario de Mobilint: la portabilidad a otros runtimes no esta documentada y probablemente requiera reconvertir desde el checkpoint original de timm.
- La licencia Apache-2.0 del codigo timm y la declaracion Apache-2.0 de la model card del checkpoint son aplicables, pero no se registraron terminos especificos del dataset de entrenamiento (ImageNet-1k) en el onboarding; conviene revisar los terminos de uso de ImageNet para uso comercial.
- No se documentan requisitos de hardware, latencia ni throughput, por lo que no se puede garantizar un rendimiento concreto en produccion sin medirlo en el hardware objetivo.

## Enlaces

- Hugging Face: https://huggingface.co/mobilint/efficientformerv2_s2_snap_dist_in1k
- Checkpoint original en timm: https://huggingface.co/timm/efficientformerv2_s2.snap_dist_in1k
- Repositorio pytorch-image-models: https://github.com/huggingface/pytorch-image-models
- Licencia timm (Apache-2.0): https://github.com/huggingface/pytorch-image-models/blob/5d535d7a2d4b435b1b5c1177fd8f04a12b942b9a/LICENSE
- Archivo de modelos de Mobilint: https://github.com/mobilint/mblt-model-arxiv/tree/main/models/image_classification/efficientformerv2_s2_snap_dist_in1k
