# fastforks/wd-tagger

## Resumen

WD Tagger v3 (fastforks) es una ficha de modelo que empaqueta los taggers de imagenes de anime WD v3 desarrollados originalmente por SmilingWolf. El repositorio `fastforks/wd-tagger` no contiene pesos: actua como tarjeta de modelo que apunta a los pesos de los repositorios del autor original y verifica su integridad mediante hashes SHA-256. La tarea es clasificacion de imagenes multi-etiqueta sobre un vocabulario de 10 861 etiquetas derivadas de Danbooru, con salida de logits.

La familia WD v3 incluye cuatro variantes con arquitecturas distintas de la libreria `timm`: ViT (base y large), ConvNeXt y EVA-02 large. Todas operan sobre una entrada RGB fija de 448x448 y estan entrenadas sobre ilustraciones de anime etiquetadas por la comunidad de Danbooru (IDs de imagen hasta 7 220 105). El empaquetado de fastforks anade backends `portable` y `kernels`, con optimizaciones de velocidad y memoria documentadas.

Es relevante para quienes necesitan etiquetado automatico de imagenes de anime en pipelines de curacion de datasets, moderacion o generacion asistida, con opciones que van desde un ViT base que consume 0,2 GiB en fp16 hasta un EVA-02 large que requiere 0,7 GiB, todas bajo licencia Apache-2.0 y por tanto aptas para uso comercial segun la evidencia recogida.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de vision (ViT), ConvNeXt y EVA-02, via `timm` |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (clasificacion de imagen, entrada fija 448x448) |
| Tipos de cuantizacion | fp32 (original), fp16, TensorRT fp16; no se documentan otras |
| Idiomas soportados | no disponible (etiquetas en ingles derivadas de Danbooru) |
| Licencia | Apache-2.0 (codigo y pesos de las cuatro variantes) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un clasificador de imagenes multi-etiqueta. Cada variante emplea un backbone distinto de `timm`: `wd-vit-tagger-v3` y `wd-vit-large-tagger-v3` usan Vision Transformer; `wd-convnext-tagger-v3` usa ConvNeXt; y `wd-eva02-large-tagger-v3` usa EVA-02 large. La entrada se redimensiona por el lado corto a 448 pixeles y se recorta al centro a 448x448, produciendo logits sobre 10 861 etiquetas. La salida es `logits` (clasificacion), no texto generativo.

El entrenamiento se realizo sobre Danbooru, un corpus de ilustraciones de anime con etiquetas aportadas por la comunidad, con IDs de imagen hasta 7 220 105. La model card no detalla el numero de tokens ni la composicion exacta del dataset, ni si hubo etapas de RLHF o DPO (no aplicables a una tarea de clasificacion). La innovacion tecnica del empaquetado fastforks reside en los backends de ejecucion: `portable` (PyTorch) y `kernels` (kernels optimizados), con soporte de `torch.compile` y TensorRT, y verificacion de pesos por SHA-256.

## Capacidades

- Clasificacion de imagenes multi-etiqueta sobre 10 861 etiquetas de Danbooru (personajes, atributos, composicion, estilo).
- Salida de logits por etiqueta, apta para umbralizado configurable en pipelines posteriores.
- Cuatro variantes con distinto compromiso velocidad/precision: ViT base, ViT large, ConvNeXt y EVA-02 large.
- Ejecucion en backends `portable` (PyTorch) y `kernels`, con aceleracion via `torch.compile` y TensorRT.
- Entrada RGB unica de 448x448 con preprocesado fijo (resize lado corto + center crop).
- No soporta tool calling, agentes, razonamiento multi-paso ni generacion de texto.
- No dispone de capacidades multilingues ni de modalidades adicionales (audio, video, texto).

## Casos de uso

- Curacion de datasets de anime: el modelo etiqueta automaticamente lotes de ilustraciones con las 10 861 etiquetas de Danbooru, permitiendo filtrar por personaje, atributo o composicion antes de entrenar modelos generativos; la variante ViT base procesa una imagen en 4,09 ms en el backend `portable`.
- Moderacion y clasificacion de contenido: los logits permiten aplicar umbrales por etiqueta para detectar categorias sensibles o no deseadas en plataformas de imagenes, con la variante ConvNeXt a 6,11 ms por imagen.
- Indexacion y busqueda semantica de galerias: generar vectores de etiquetas para cada imagen y construir indices consultables por atributos, usando EVA-02 large cuando se prioriza cobertura de etiquetas sobre latencia.
- Etiquetado asistido en herramientas de dibujo: sugerir etiquetas al artista mientras sube una ilustracion, con la variante ViT base por su bajo consumo (0,2 GiB en fp16) apta para GPUs de consumo.
- Preprocesado en pipelines de difusion: clasificar imagenes de referencia antes de pasarlas a un modelo texto-a-imagen para condicionar la generacion o validar la salida.
- Auditoria de sesgos en datasets: medir la distribucion de etiquetas de personajes y atributos en un corpus para detectar desequilibrios, aprovechando el vocabulario fijo y comparable entre variantes.
- Despliegue en produccion con TensorRT: la variante ConvNeXt alcanza 3,10 ms por imagen con TensorRT fp16, adecuada para servicios de alto throughput en GPUs como la RTX 5060 Ti.

## Benchmarks y rendimiento

Los datos disponibles son de velocidad y memoria, no de calidad de clasificacion (no se publican metricas como mAP o precision por etiqueta). Mediciones sobre RTX 5060 Ti 16 GB (sm_120), entrada 448x448:

| Modelo | Tiempo original fp32 (ms) | Original (ms) | Portable (ms) | Kernels (ms) | Aceleracion kernels vs original | Memoria pico portable (MiB alloc/reserved) |
|---|---|---|---|---|---|---|
| wd-convnext-tagger-v3 | 15,3 | 9,60 | 6,11 | 4,51 | 2,1x | 262 / 308 |
| wd-eva02-large-tagger-v3 | 84,4 | 26,6 | 18,3 | 14,1 | 1,9x | 685 / 886 |
| wd-vit-large-tagger-v3 | 76,8 | 19,9 | 12,9 | 12,6 | 1,6x | 671 / 756 |
| wd-vit-tagger-v3 | 19,0 | 5,78 | 4,09 | 4,12 | 1,4x | 248 / 334 |

Rendimiento con `torch.compile` y TensorRT (fp16):

| Modelo | Portable (ms) | compile (ms) | TensorRT (ms) | Kernels (ms) | Preparacion compile (s) | ONNX + engine (s) |
|---|---|---|---|---|---|---|
| wd-convnext-tagger-v3 | 6,11 | 4,45 | 3,10 | 4,51 | 12,2 | 39,7 |
| wd-eva02-large-tagger-v3 | 18,3 | 15,7 | 12,4 | 14,1 | 22,4 | 39,5 |
| wd-vit-large-tagger-v3 | 12,9 | 13,3 | 11,2 | 12,6 | 13,5 | 36,2 |
| wd-vit-tagger-v3 | 4,09 | 5,33 | 3,32 | 4,12 | 9,55 | 18,8 |

Tiempos de carga y primera llamada (448x448): la carga oscila entre 2,25 s (ViT base, portable) y 5,56 s (ViT large, portable); la primera llamada entre 0,06 s (ViT base, kernels) y 0,48 s (ConvNeXt, original). No se han publicado resultados de benchmarks de calidad de clasificacion en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: entre 0,2 GiB (ViT base, fp16) y 0,7 GiB (EVA-02 large y ViT large, fp16) de memoria pico asignada; reservada hasta 0,9 GiB en EVA-02 large.
- GPU recomendadas: cualquier GPU con al menos 1-2 GiB libres; probado en RTX 5060 Ti 16 GB (sm_120). A100, H100 y RTX 4090 son sobradamente suficientes.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU consumer moderna (RTX 3060 en adelante), e incluso en GPUs de gama baja.
- Opciones de despliegue: backends `portable` (PyTorch) y `kernels` del paquete fastforks; `torch.compile`; exportacion ONNX y TensorRT. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI (no aplicables a clasificacion de imagen).
- Latencia: de 3,10 ms (ConvNeXt con TensorRT fp16) a 18,3 ms (EVA-02 large, portable) por imagen en RTX 5060 Ti. Throughput no documentado de forma explicita, pero implicaria cientos de imagenes por segundo en las variantes pequenas con TensorRT.
- Memoria con TensorRT: hasta 1280 MiB reservados en EVA-02 large (engine + torch), frente a 886 MiB en portable.

## Comparativa con modelos similares

| Modelo | Arquitectura | Etiquetas | Entrada | Licencia | Uso comercial | Disponibilidad |
|---|---|---|---|---|---|---|
| WD Tagger v3 (fastforks) | ViT / ConvNeXt / EVA-02 | 10 861 | 448x448 | Apache-2.0 | Si | Pesos en repos de SmilingWolf; empaquetado en fastforks |
| WD Tagger v3 (SmilingWolf, original) | ViT / ConvNeXt / EVA-02 | 10 861 | 448x448 | Apache-2.0 | Si | Hugging Face (repos del autor) |
| WD Tagger v2 (SmilingWolf) | ViT / ConvNeXt | ~6 000 (aprox., no verificado) | 448x448 | Apache-2.0 | Si | Hugging Face |
| CLIP zero-shot | ViT dual | vocabulario abierto | 224x224 | MIT (segun variante) | Si | Hugging Face |

La comparativa con CLIP es cualitativa: CLIP permite clasificacion de vocabulario abierto mediante prompts, mientras que WD Tagger v3 esta especializado en el vocabulario cerrado de Danbooru con mayor precision esperada en dominio anime, aunque no se aportan metricas comparativas en la informacion disponible. No se dispone de datos de benchmarks de calidad para establecer una comparacion cuantitativa con WD Tagger v2.

## Limitaciones y advertencias

- Dominio restringido: entrenado sobre ilustraciones de anime de Danbooru; el rendimiento en fotografia real o dominios fuera de distribucion no esta documentado y probablemente sea pobre.
- Vocabulario cerrado de 10 861 etiquetas: no puede describir conceptos fuera de ese conjunto.
- Sesgos de Danbooru: las etiquetas reflejan las convenciones y sesgos de la comunidad de Danbooru, incluidos sesgos de representacion de personajes y atributos.
- Riesgo de falsos positivos y negativos en etiquetas poco frecuentes; requiere calibracion de umbrales por etiqueta en produccion.
- La model card de fastforks no incluye metricas de calidad (precision, recall, mAP); no es posible evaluar la precision esperada a partir de la informacion disponible.
- Entrada fija 448x448 con center crop: imagenes con contenido relevante fuera del centro pueden perder informacion.
- Restricciones de licencia: Apache-2.0 en codigo y pesos segun la evidencia enlazada, pero la model card advierte que es un paquete de uso de investigacion y recomienda revisar las cadenas de licencia antes de otros usos.
- El repositorio `fastforks/wd-tagger` no aloja pesos; depende de la disponibilidad de los repositorios de SmilingWolf y de la verificacion SHA-256 para garantizar integridad.
- Fecha de creacion indicada como 2026-11-15, posterior a la fecha actual de referencia; conviene verificar la vigencia de los enlaces y hashes.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/fastforks/wd-tagger
- Codigo fastforks: https://github.com/kleinicke/fastforks
- Kernels fastforks: https://huggingface.co/fastforks/kernels
- Benchmarks fastforks: https://github.com/kleinicke/fastforks/blob/main/docs/benchmarks.md
- Card TOML con hashes completos: https://github.com/kleinicke/fastforks/blob/main/src/fastforks/classification/models/wd_tagger/card.toml
- Pesos wd-convnext-tagger-v3: https://huggingface.co/SmilingWolf/wd-convnext-tagger-v3
- Pesos wd-eva02-large-tagger-v3: https://huggingface.co/SmilingWolf/wd-eva02-large-tagger-v3
- Pesos wd-vit-large-tagger-v3: https://huggingface.co/SmilingWolf/wd-vit-large-tagger-v3
- Pesos wd-vit-tagger-v3: https://huggingface.co/SmilingWolf/wd-vit-tagger-v3
- Evidencia de licencia: https://huggingface.co/SmilingWolf/wd-vit-tagger-v3/blob/7f6b584d0bd3f55c4531f14ba3d4761b2bccdc0f/README.md
- Codigo original timm: https://github.com/huggingface/pytorch-image-models (commit `0df212b369a5`)
