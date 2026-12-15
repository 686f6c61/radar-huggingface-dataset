# mobilint/efficientformerv2_l_snap_dist_in1k

## Resumen

`mobilint/efficientformerv2_l_snap_dist_in1k` es una publicacion de Mobilint del clasificador de imagenes EfficientFormerV2-L, originalmente entrenado por el equipo de timm sobre ImageNet-1k con la receta `snap_dist`. El repositorio no redistribuye los pesos originales de PyTorch, sino un artefacto compilado en formato MXQv7 (34,7 MB) destinado a la aceleracion de inferencia en hardware Aries-RB de Mobilint, con modos de ejecucion `single`, `multi`, `global4` y `global8`.

El modelo resuelve clasificacion de imagen a 1.000 clases de ImageNet y sirve como referencia reproducible para validar el toolchain de compilacion de Mobilint frente al checkpoint de timm. La model card reporta una accuracy top-1 de 0,832 sobre las 50.000 imagenes de validacion de ImageNet, con una retencion del 99,48 % respecto al modelo de referencia, lo que indica una perdida minima por cuantizacion y compilacion.

Su relevancia es practica mas que cientifica: es un ejemplo de publicacion auditable (hash SHA-256, run de release check, toolchain hash y dataset de evaluacion con hashes de anotaciones) que permite a desarrolladores verificar la fidelidad de un despliegue de vision por computador en hardware dedicado. No es un modelo de lenguaje: no genera texto, no tiene ventana de contexto y no soporta tool calling.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | EfficientFormerV2-L (vision transformer hibrido con reduccion de dimensiones y repeticion de modulos, sin normalizacion por atencion) |
| Parametros totales | no disponible (la model card no declara el recuento; EfficientFormerV2-L en timm ronda las decenas de millones, pero no se confirma en la informacion) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision; entrada de imagen, no secuencia de texto) |
| Tipos de cuantizacion | no disponible como lista; el artefacto publicado es MXQv7 compilado con esquema de inferencia `all` |
| Idiomas soportados | no disponible (clasificacion de imagenes; no aplica idioma) |
| Licencia | apache-2.0 (codigo de timm Apache-2.0; la model card del checkpoint declara apache-2.0) |
| Formato de pesos | MXQv7 (artefacto compilado para Aries-RB); pesos originales en timm, no incluidos en este repo |

Datos adicionales del artefacto: tamano 34.722.629 bytes (34,7 MB), SHA-256 `ca9600027f8565f82accaca9ce9daf6f84de178f00b27a2f5e3e0d7015ef9a50`, release check 1.5.1, run `20261205T111608Z-11f76a0e`, toolchain hash `2ce0bc8a4676`.

## Arquitectura y entrenamiento

EfficientFormerV2 es una familia de redes de vision disenada para ser eficiente tanto en parametros como en latencia de inferencia. Combina bloques de tipo transformer con modulos de agregacion local y reduce el coste de atencion mediante un diseno de dimensiones progresivas y una atencion simplificada sin normalizacion. La variante `L` es la mayor de la familia en timm y se entrena con la receta `snap_dist`, que aplica destilacion con un modelo profesor junto con data augmentation y regularizacion propias de timm.

El entrenamiento se realizo sobre ImageNet-1k segun la model card. No se especifican en la informacion disponible el numero de tokens equivalentes ni el detalle del dataset mas alla de `imagenet-1k`, ni si hubo fases de RLHF/DPO (no aplican a un clasificador). La innovacion relevante de esta publicacion concreta no esta en la arquitectura, sino en el pipeline de compilacion de Mobilint: el checkpoint se convierte a MXQv7 y se valida con un protocolo reproducible (`imagenet/imagenet-top1@1`, conjunto `imagenet/val/all-50000`) que incluye hashes de anotaciones y de lista de muestras.

## Capacidades

- Clasificacion de imagenes en 1.000 clases de ImageNet (top-1 de 0,832 sobre el conjunto de validacion de 50.000 muestras).
- Inferencia compilada para hardware Aries-RB con cuatro modos de ejecucion: `single`, `multi`, `global4` y `global8`.
- Extraccion de caracteristicas visuales mediante los embeddings internos del backbone (uso no documentado explicitamente en la model card, pero habitual en modelos timm).
- No soporta generacion de texto, razonamiento, codigo, matematicas ni vision generativa.
- No soporta tool calling, function calling ni agentes.
- No tiene capacidades multilingues: no procesa lenguaje.
- No dispone de modo de razonamiento ni de etiquetas think.

## Casos de uso

- Clasificacion de imagenes en produccion sobre hardware Aries-RB: el artefacto MXQv7 esta compilado para ese acelerador, por lo que se carga directamente en el runtime de Mobilint y se ejecuta en los modos `single`, `multi`, `global4` o `global8` segun el compromiso entre latencia y rendimiento deseado.
- Validacion de toolchain de compilacion: el JSON de la model card incluye `retention_percent` (99,48 %), `run_id` y `toolchain_hash`, lo que permite comparar el resultado compilado con el checkpoint de timm y detectar regresiones de cuantizacion en cada nueva version del compilador.
- Filtrado y moderacion de contenido visual: al clasificar en las 1.000 clases de ImageNet, puede usarse como primera etapa para etiquetar imagenes subidas por usuarios y derivar a revision humana las categorias sensibles.
- Organizacion automatica de bibliotecas de imagenes: etiquetado masivo de fotografias en categorias de ImageNet para indexacion, busqueda y deduplicacion en repositorios medianos.
- Pipeline de control de calidad industrial: clasificacion de imagenes de producto o de linea de montaje en categorias predefinidas, con la ventaja de que el modelo compilado ofrece un coste de inferencia bajo en el acelerador objetivo.
- Baseline reproducible para investigacion en vision eficiente: sirve como punto de comparacion con accuracy top-1 conocida (0,832) y protocolo de evaluacion documentado con hashes, util para replicar experimentos de cuantizacion o poda.
- Deteccion previa en sistemas de vision embebida: como etapa de clasificacion gruesa antes de un detector o de un modelo mas pesado, reduciendo el numero de imagenes que llegan a la segunda etapa.

## Benchmarks y rendimiento

| Modelo | Dataset | Metrica | Valor |
|---|---|---|---|
| efficientformerv2_l_snap_dist_in1k (MXQv7 compilado) | ImageNet val, 50.000 muestras | top-1 accuracy | 0,832 |
| efficientformerv2_l_snap_dist_in1k (referencia timm) | ImageNet val | retencion top-1 | 99,48 % respecto al original |

No se han publicado en la informacion disponible resultados de otros benchmarks (top-5, throughput, latencia) ni comparaciones con modelos alternativos. El unico dato de rendimiento reportado es la accuracy top-1 y el porcentaje de retencion tras la compilacion.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada; el artefacto ocupa 34,7 MB en disco, pero no se indica el consumo de memoria del runtime.
- GPU recomendadas: el artefacto esta compilado para el acelerador Aries-RB de Mobilint; no se documenta compatibilidad con GPU NVIDIA (A100, H100, RTX 4090) ni con CPU.
- Cabe en GPU consumer: no disponible; el formato MXQv7 es especifico del hardware objetivo y no se indica que pueda ejecutarse en GPUs de consumo general.
- Opciones de despliegue: runtime de Mobilint para Aries-RB con los modos `single`, `multi`, `global4` y `global8`. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a un clasificador de imagenes).
- Latencia y throughput estimados: no disponibles; la model card no reporta tiempos de ejecucion por modo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| mobilint/efficientformerv2_l_snap_dist_in1k | no disponible | no aplica | top-1 0,832 en ImageNet (MXQv7) | apache-2.0 | Hugging Face, formato MXQv7 para Aries-RB |
| timm/efficientformerv2_l.snap_dist_in1k | no disponible | no aplica | checkpoint de referencia (retencion 99,48 % del compilado) | apache-2.0 | Hugging Face, pesos PyTorch |
| Otras variantes EfficientFormerV2 (S, M) | no disponible | no aplica | no disponible en la informacion | apache-2.0 (timm) | Hugging Face / timm |

No se dispone en la informacion proporcionada de datos de parametros, contexto ni rendimiento de los modelos comparables, por lo que la comparativa se limita a licencia y formato de disponibilidad.

## Limitaciones y advertencias

- El artefacto publicado es un binario MXQv7 para Aries-RB; no es un checkpoint PyTorch generico y no puede cargarse con `timm.create_model` sin el runtime de Mobilint.
- La model card no declara el numero de parametros, la memoria necesaria ni la latencia, lo que dificulta planificar el despliegue sin medir en el hardware objetivo.
- La licencia Apache-2.0 cubre el codigo de timm y la model card del checkpoint; no se registro un analisis de terminos del dataset de entrenamiento (ImageNet-1k), por lo que el uso comercial debe revisarse contra las condiciones de ImageNet.
- El modelo clasifica exclusivamente en las 1.000 clases de ImageNet; cualquier imagen fuera de esa taxonomia se asignara a la clase mas proxima, con riesgo de etiquetas erroneas.
- No hay informacion sobre sesgos del modelo ni sobre su comportamiento en dominios distintos de ImageNet (imagenes medicas, satelite, documentos).
- La fecha de creacion del repositorio (2026-12-15) y el run de release check (`20261205T111608Z-11f76a0e`) son posteriores a la fecha habitual de publicaciones de timm; conviene verificar la procedencia del artefacto antes de usarlo en produccion.
- No se reportan resultados de cuantizacion mas alla de la retencion top-1; no hay datos de calibracion ni de sensibilidad por clase.

## Enlaces

- Hugging Face: https://huggingface.co/mobilint/efficientformerv2_l_snap_dist_in1k
- Checkpoint de referencia en timm: https://huggingface.co/timm/efficientformerv2_l.snap_dist_in1k/blob/092a1c107ec0fdc2207a470f81c696022f17a42e/README.md
- Repositorio pytorch-image-models: https://github.com/huggingface/pytorch-image-models
- Licencia de timm: https://github.com/huggingface/pytorch-image-models/blob/5d535d7a2d4b435b1b5c1177fd8f04a12b942b9a/LICENSE
- Carpeta del artefacto en mblt-model-arxiv: https://github.com/mobilint/mblt-model-arxiv/tree/main/models/image_classification/efficientformerv2_l_snap_dist_in1k
