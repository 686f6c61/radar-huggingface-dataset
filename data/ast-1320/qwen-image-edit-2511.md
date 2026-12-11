# AST-1320/Qwen-Image-Edit-2511

## Resumen

Qwen-Image-Edit-2511 (publicado en el repositorio AST-1320/Qwen-Image-Edit-2511) es una conversión al formato Diffusers de los pesos del transformer del modelo Qwen-Image-Edit-Rapid-AIO, desarrollado originalmente por el usuario Phr00t. Se trata de un modelo de edición de imágenes (pipeline image-to-image) construido sobre la familia Qwen-Image-Edit de Alibaba Qwen, concretamente sobre las variantes Qwen/Qwen-Image-Edit-2509 y Qwen/Qwen-Image-Edit-2511. El repositorio no entrena ni modifica pesos: solo reempaqueta los tensores del transformer en safetensors fragmentados de unos 5 GB con un fichero de índice, de modo que puedan cargarse directamente con `QwenImageTransformer2DModel.from_pretrained(..., subfolder=...)`.

La relevancia de este repositorio es práctica: facilita el uso de los checkpoints Rapid-AIO dentro del ecosistema Diffusers sin necesidad de convertir manualmente los ficheros originales. Cada versión del modelo vive en su propia carpeta (`V.1`, `V.15`, `V.23`, etc.), y el usuario debe cargar el text encoder, tokenizer, processor y VAE desde el modelo base correspondiente, ya que el repositorio solo incluye el transformer y su `config.json`.

Es importante señalar que la mayoría de versiones (de `V.1` a `V.14.x` y de `V.16` en adelante) están etiquetadas como NSFW y solo `V.15` se marca como SFW. El repositorio tiene un tamaño de 735,5 GB, lo que refleja la acumulación de múltiples versiones del transformer en precisión bfloat16. La licencia declarada es Apache-2.0, heredada de los modelos base de Qwen.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de difusion para edicion de imagen (QwenImageTransformer2DModel, familia Qwen-Image-Edit) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (los pesos se distribuyen en bfloat16; el autor indica que no hay re-cuantizacion respecto al original) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors fragmentados (~5 GB por shard) con fichero de indice; config.json incluido |

## Arquitectura y entrenamiento

El modelo es un transformer de difusion para edicion de imagenes condicionada por texto, integrado en Diffusers como `QwenImageTransformer2DModel` y usado con el pipeline `QwenImageEditPlusPipeline`. El repositorio no documenta la arquitectura interna (numero de capas, dimensiones, atencion, etc.) ni el proceso de entrenamiento del modelo original Rapid-AIO; solo se indica que los tensores se copian tal cual desde el checkpoint de Phr00t, sin re-cuantizacion, y que los nombres de los tensores se verificaron para coincidir exactamente con los esperados por Diffusers.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si hubo tecnicas de alineacion como RLHF o DPO. El modelo base Qwen-Image-Edit-2509/2511 procede del equipo Qwen de Alibaba, pero los detalles de su entrenamiento no se incluyen en la informacion proporcionada. La innovacion principal de este repositorio es puramente de empaquetado: la conversion a layout Diffusers con sharding y verificacion de nombres de tensores.

## Capacidades

- Edicion de imagenes image-to-image condicionada por texto, mediante el pipeline `QwenImageEditPlusPipeline`.
- Carga selectiva de versiones: cada release (`V.1`, `V.15`, `V.23`, etc.) se carga con `subfolder="<version>/transformer"`.
- Compatibilidad con el ecosistema Diffusers (integracion con `from_pretrained`, `torch_dtype=torch.bfloat16`).
- Variantes con distinto numero de pasos de muestreo (por ejemplo `V.1-8step`, `V.9-Lite`), segun la nomenclatura del repositorio.
- Separacion de contenido SFW (solo `V.15`) y NSFW (resto de versiones).
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso ni multilingues en la informacion disponible.

## Casos de uso

- Edicion fotografica asistida por texto: el modelo recibe una imagen y una instruccion textual y devuelve una version editada; adecuado para retoque, cambio de estilo o modificacion de elementos concretos en un flujo image-to-image con Diffusers.
- Prototipado rapido en Python: al cargarse con `QwenImageEditPlusPipeline.from_pretrained` junto al modelo base, permite integrar la edicion de imagenes en scripts y notebooks sin conversiones manuales de pesos.
- Evaluacion comparativa de versiones: la estructura de carpetas por version permite cambiar de checkpoint (`subfolder`) para comparar resultados entre releases Rapid-AIO en un mismo pipeline.
- Pipelines de generacion de variantes: util para producir multiples ediciones de una misma imagen base en tareas de diseno grafico o marketing, siempre que se respeten las restricciones de contenido.
- Investigacion sobre modelos de difusion: sirve como punto de partida para estudiar el comportamiento de distintos checkpoints de la familia Qwen-Image-Edit dentro de Diffusers.
- Despliegue en entornos con GPU de gran memoria: al requerir el transformer completo en bfloat16 y los componentes del modelo base, encaja en infraestructura con A100/H100 para experimentacion a gran escala.
- Uso recreativo o artistico con contenido para adultos: las versiones NSFW estan pensadas para adultos, con la responsabilidad de uso sobre el usuario.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- El repositorio completo ocupa 735,5 GB, pero solo se descarga la carpeta de la version elegida (`<version>/transformer`), con shards de unos 5 GB.
- El transformer se carga en bfloat16; se necesita ademas el text encoder, tokenizer, processor y VAE del modelo base Qwen-Image-Edit-2509 o 2511, lo que incrementa los requisitos de VRAM.
- VRAM estimada para inferencia: no disponible de forma exacta en la informacion proporcionada; por el tamano de los shards y el uso de bfloat16, se requiere una GPU de gama alta (A100, H100) o varias GPU.
- No se garantiza que quepa en GPU de consumo (RTX 4090 y similares); no hay datos publicados al respecto en la informacion disponible.
- Opciones de despliegue: Diffusers (libreria declarada), con `QwenImageEditPlusPipeline` y `QwenImageTransformer2DModel`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| AST-1320/Qwen-Image-Edit-2511 | no disponible | no disponible | Apache-2.0 | safetensors (Diffusers) | Conversion de Rapid-AIO; solo transformer |
| Phr00t/Qwen-Image-Edit-Rapid-AIO | no disponible | no disponible | no disponible | safetensors | Checkpoint original del que deriva |
| Qwen/Qwen-Image-Edit-2511 | no disponible | no disponible | Apache-2.0 | safetensors | Modelo base oficial de Qwen |
| Qwen/Qwen-Image-Edit-2509 | no disponible | no disponible | Apache-2.0 | safetensors | Modelo base de las versiones V.1 a V.14.x |

No se dispone de datos de rendimiento comparativo entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- La mayoria de versiones (`V.1` a `V.14.x` y `V.16` en adelante) estan etiquetadas como NSFW y solo para adultos; solo `V.15` se marca como SFW.
- El repositorio no incluye text encoder, tokenizer, processor ni VAE; es obligatorio cargarlos desde el modelo base correspondiente, y usar el base equivocado (2509 frente a 2511) puede producir resultados incorrectos.
- Los pesos son una copia de los de Phr00t; el repositorio no es afiliado ni al autor original ni al equipo Qwen.
- No hay informacion sobre sesgos, riesgo de alucinacion visual, limitaciones de idioma ni evaluaciones de calidad.
- Aunque la licencia declarada es Apache-2.0, el uso comercial debe verificar las condiciones del modelo base y del checkpoint original.
- El contenido generado con versiones NSFW puede infringir normativas locales o las politicas de las plataformas de despliegue; la responsabilidad recae en el usuario.
- El gran tamano del repositorio (735,5 GB) y la necesidad de descargar shards de ~5 GB pueden complicar el almacenamiento y la transferencia.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/AST-1320/Qwen-Image-Edit-2511
- Modelo original de Phr00t: https://huggingface.co/Phr00t/Qwen-Image-Edit-Rapid-AIO
- Modelo base Qwen-Image-Edit-2509: https://huggingface.co/Qwen/Qwen-Image-Edit-2509
- Modelo base Qwen-Image-Edit-2511: https://huggingface.co/Qwen/Qwen-Image-Edit-2511
