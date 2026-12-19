# bn22/wd_eva02_videovit_timm_base

## Resumen

`bn22/wd_eva02_videovit_timm_base` es un checkpoint de clasificacion de imagenes publicado en Hugging Face por el usuario `bn22`, con arquitectura EVA-02 en su variante base y pesos distribuidos en formato compatible con la libreria `timm`. El nombre del repositorio sugiere una variante hibrida o adaptada de EVA-02 con componentes de VideoViT, aunque la model card no documenta la arquitectura con detalle. El modelo cuenta con 365.572.653 parametros totales segun los metadatos del Hub y ocupa 2,9 GB en el repositorio.

Su relevancia es limitada: se trata de un checkpoint de uso interno o experimental con 0 descargas y 0 likes en el momento de la consulta, sin documentacion tecnica publicada mas alla de las etiquetas YAML. Resulta util como referencia para quien necesite pesos EVA-02 base en `timm` bajo licencia Apache 2.0, pero no hay evidencia publicada de su rendimiento ni de su proceso de entrenamiento.

La ficha se elabora a partir exclusivamente de los metadatos del Hub y de la model card disponible; cualquier dato no documentado se indica como "no disponible".

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | EVA-02 (variante base) con componentes VideoViT segun el nombre del repositorio; detalles no disponibles |
| Parametros totales | 365.572.653 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible (modelo de vision, no de lenguaje) |
| Tipos de cuantizacion | no disponible; pesos en safetensors, cuantizacion no documentada |
| Idiomas soportados | no disponible (tarea de clasificacion de imagenes, sin etiquetas de idioma) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria `timm`, compatible con `transformers`) |

## Arquitectura y entrenamiento

La arquitectura declarada corresponde a EVA-02, una familia de Vision Transformers con atencion por ventanas y preentrenamiento con destilacion de caracteristicas desde un modelo CLIP, en variantes que van de tiny a giant. El nombre del repositorio anade `videovit`, lo que sugiere que los pesos pueden incorporar bloques o adaptaciones para video, pero la model card no detalla si se trata de un fine-tuning sobre video, de una inicializacion hibrida o de un simple renombrado. El numero de parametros (365,5 millones) es coherente con una variante base de EVA-02 con cabecera de clasificacion.

No hay informacion publicada sobre el dataset de entrenamiento, el numero de tokens o imagenes vistas, la resolucion de entrada, el uso de RLHF/DPO (no aplica en clasificacion) ni innovaciones tecnicas especificas como decodificacion especulativa o atencion lineal. Tampoco se documenta si el checkpoint fue entrenado desde cero, fine-tuned o destilado.

## Capacidades

- Clasificacion de imagenes (pipeline declarado: `image-classification`).
- Extraccion de caracteristicas visuales mediante la libreria `timm`, util como backbone para tareas downstream.
- Compatibilidad con `transformers` y con el ecosistema `timm` para carga de pesos en safetensors.
- Soporte de tool calling / function calling: no disponible (no es un modelo de lenguaje).
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no aplica ni esta documentado.
- Capacidades especiales (modo thinking, vision, audio): solo vision por imagen; no se documenta audio ni video explicito pese al nombre `videovit`.

## Casos de uso

- Clasificacion de imagenes en produccion: el modelo puede cargarse con `timm.create_model` y usarse como clasificador directo sobre un conjunto cerrado de clases, siempre que se valide su rendimiento en el dominio objetivo, ya que no hay benchmarks publicados.
- Backbone para fine-tuning: al ser un EVA-02 base con 365,5 millones de parametros y licencia Apache 2.0, es adecuado como inicializacion para tareas de deteccion, segmentacion o clasificacion especifica tras ajustar la cabecera.
- Extraccion de embeddings visuales: los pesos pueden emplearse para generar representaciones de imagen que alimenten un sistema de busqueda por similitud o un recuperador multimodal.
- Prototipado de investigacion en vision: util para experimentar con variantes EVA-02 y comparar frente a otros backbones de `timm` en un entorno controlado.
- Filtrado y moderacion de imagenes: como clasificador binario o multiclase tras fine-tuning, puede integrarse en pipelines de revision de contenido, aunque requiere validacion previa por la ausencia de metricas publicadas.
- Clasificacion de fotogramas en video: si la variante `videovit` incorpora adaptaciones temporales, podria aplicarse a fotogramas individuales o secuencias cortas, pero esta capacidad no esta confirmada en la documentacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en precision completa (fp32): aproximadamente 1,5 GB solo para pesos (365,5 millones de parametros), mas activaciones; en fp16/bf16, alrededor de 0,75 GB de pesos.
- GPU recomendadas: cualquier GPU con al menos 4-6 GB de VRAM para inferencia en fp16 a resoluciones moderadas; A100, H100 o RTX 4090 sobran para este tamano.
- Cabe en GPU de consumo: si, en tarjetas como RTX 3060, RTX 4060, RTX 4070 o superiores, siempre que la resolucion de entrada no sea excesiva.
- Opciones de despliegue: carga via `timm` o `transformers` en PyTorch; exportacion a ONNX o TorchScript posible pero no documentada; no se indica soporte para vLLM, llama.cpp, Ollama ni TGI (no aplican a un clasificador de vision).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `bn22/wd_eva02_videovit_timm_base` | 365,5 M | no aplica | no disponible | Apache 2.0 | Hugging Face, 0 descargas |
| EVA-02 base oficial (BAAI/EVA) | ~86 M (variante base estandar) | no aplica | publicado en papers de EVA-02 | Apache 2.0 / licencia del proyecto | Hugging Face y GitHub |
| ViT-Base (google/vit-base-patch16-224) | ~86 M | no aplica | publicado en paper ViT | Apache 2.0 | Hugging Face |
| VideoViT / VideoMAE base | ~87 M | no aplica | publicado en papers VideoMAE | Apache 2.0 | Hugging Face |

Nota: la comparativa se basa en familias conocidas; los datos exactos de rendimiento de este checkpoint concreto no estan disponibles, por lo que no se puede establecer una comparacion cuantitativa fiable.

## Limitaciones y advertencias

- Ausencia total de documentacion tecnica: la model card solo contiene etiquetas YAML, sin descripcion de entrenamiento, datos, resolucion de entrada ni metricas.
- Riesgo de alucinacion no aplica en sentido estricto (es un clasificador), pero si existe riesgo de predicciones erroneas sin calibracion conocida.
- Sesgos conocidos: no disponibles; al no documentarse el dataset, no se puede evaluar el sesgo de dominio ni de clases.
- Limitaciones de contexto o idioma: no aplica; no es un modelo de lenguaje.
- Restricciones de licencia: Apache 2.0 permite uso comercial con atribucion y sin garantias; conviene revisar si los pesos derivan de un modelo con licencia adicional no declarada.
- Caveat para produccion: con 0 descargas y 0 likes, el checkpoint no ha sido validado por la comunidad; se recomienda evaluarlo en el dominio objetivo antes de cualquier despliegue.
- El nombre del repositorio sugiere capacidades de video no confirmadas; no asumir soporte temporal sin verificacion empirica.

## Enlaces

- Hugging Face: https://huggingface.co/bn22/wd_eva02_videovit_timm_base
- Repositorio `timm`: https://github.com/huggingface/pytorch-image-models
- Paper EVA-02: https://arxiv.org/abs/2303.11331
- Paper VideoMAE (referencia VideoViT): https://arxiv.org/abs/2203.12602
