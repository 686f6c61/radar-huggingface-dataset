# fastforks/eomt-l-dinov2-ade20k-fp16

## Resumen

`eomt-l-dinov2-ade20k-fp16` es una conversion a FP16 del checkpoint de segmentacion semantica EoMT (Encoder-only Mask Transformer) de Kerssies et al., del Mobile Perception Systems Lab de la Universidad Tecnologica de Eindhoven (TU/e), publicada por el usuario `fastforks`. El modelo original, `tue-mps/ade20k_semantic_eomt_large_512`, esta especializado en segmentacion semantica sobre el dataset ADE20K y emplea un backbone DINOv2 de Meta AI en su variante large.

La aportacion de esta ficha no es un modelo nuevo, sino un paquete de pesos recomprimidos: la conversion reduce el tamano del checkpoint de 1264,13 MB a 886,61 MB sin reentrenamiento, manteniendo en FP32 los vectores y los tensores sensibles a la precision (las proyecciones de salida de atencion y de las bloques feed-forward de las 24 capas) para poder plegar LayerScale antes del redondeo. El autor valida que la inferencia en CUDA FP16 produce tensores y salidas de referencia identicos a los del checkpoint original en una NVIDIA RTX 5060 Ti.

Es relevante para desarrolladores que despliegan segmentacion semantica en produccion con restricciones de almacenamiento o ancho de banda, ya que permite descargar un 30 % menos de pesos manteniendo el comportamiento numerico del modelo de referencia. La licencia del paquete es MIT, aunque el backbone DINOv2 esta cubierto por Apache 2.0 y el uso de la base de datos ADE20K esta restringido a investigacion y educacion no comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder-only Mask Transformer (EoMT) con backbone DINOv2 large |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de vision; resolucion de entrada 512) |
| Tipos de cuantizacion | FP16 (pesos convertidos), FP32 para vectores y tensores sensibles; checkpoint original en precision completa |
| Idiomas soportados | no aplica (modelo de vision, sin capacidades linguisticas) |
| Licencia | MIT (paquete); backbone DINOv2 bajo Apache 2.0 |
| Formato de pesos | safetensors (FP16, 886,61 MB) |

## Arquitectura y entrenamiento

EoMT es un modelo de segmentacion semantica de tipo encoder-only Mask Transformer: utiliza un backbone DINOv2 large (ViT de 24 capas, segun se deduce de la lista de tensores preservados en la conversion) y sustituye el decodificador clasico de los Mask Transformer por un esquema de consultas de mascara integradas en el propio encoder. El checkpoint esta especializado en ADE20K con resolucion de entrada de 512 pixeles y fue entrenado por el Mobile Perception Systems Lab de TU/e; los detalles exactos de datos de entrenamiento, numero de tokens o uso de tecnicas de alineacion no estan disponibles en la informacion proporcionada.

La innovacion tecnica de este paquete concreto es la conversion de precision: el script `convert_fp16.py` de FastForks redondea a FP16 todos los tensores salvo los vectores y las proyecciones de salida de atencion (`attention.out_proj`) y de las capas feed-forward (`mlp.fc2`) de las 24 capas, que permanecen en FP32. Esto permite plegar LayerScale antes del redondeo y conservar la equivalencia numerica con el checkpoint original. El autor reporta 605 tensores en modo portable y 365 en modo kernels, con una llamada de referencia por modo, y salidas identicas en CUDA FP16 sobre una RTX 5060 Ti.

## Capacidades

- Segmentacion semantica densa sobre imagenes de entrada de 512 pixeles, con las clases del dataset ADE20K.
- Inferencia en precision FP16 en GPU CUDA con equivalencia numerica verificada frente al checkpoint original.
- Carga mediante la libreria `fastforks`, que selecciona automaticamente esta copia FP16 en descargas CUDA FP16 y obtiene los ficheros complementarios del repositorio original.
- No dispone de generacion de texto, razonamiento, codigo, matematicas, tool calling, agentes ni capacidades multilingues: es un modelo exclusivamente de vision.
- No dispone de modo thinking, vision multimodal ni audio.

## Casos de uso

- Segmentacion semantica en pipelines de vision por computador: el modelo etiqueta cada pixel de una imagen de 512 pixeles con su clase ADE20K, adecuado para tareas de comprension de escena en investigacion y prototipado.
- Despliegue en entornos con almacenamiento o ancho de banda limitados: el paquete FP16 reduce la descarga de 1264,13 MB a 886,61 MB, lo que facilita distribuir el checkpoint en contenedores, nodos edge o entornos de CI con cache de modelos.
- Evaluacion comparativa de tecnicas de cuantizacion: al mantener equivalencia numerica verificada con el checkpoint original, sirve como referencia para medir el impacto de FP16 en modelos de segmentacion.
- Investigacion academica en segmentacion semantica: el checkpoint original esta pensado para experimentacion sobre ADE20K, y esta copia permite reproducir resultados con menor huella de disco.
- Integracion en aplicaciones de analisis de imagenes no comerciales: segmentacion de escenas para herramientas de investigacion o educativas, respetando los terminos de la base de datos ADE20K.
- Validacion de conversiones de pesos: el paquete incluye metadatos de conversion con URLs y hashes fijados, util para auditar la reproducibilidad de pipelines de conversion FP16.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor solo reporta una validacion de equivalencia numerica: en una NVIDIA RTX 5060 Ti, los modos portable (605 tensores) y kernels (365 tensores) produjeron tensores materializados y salidas de referencia identicos al cargar los checkpoints original y convertido para inferencia CUDA FP16.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el checkpoint FP16 ocupa 886,61 MB en disco, por lo que la VRAM necesaria sera del orden de 1 a 2 GB incluyendo activaciones a resolucion 512, aunque el dato exacto no esta publicado.
- GPU recomendadas: el autor valida la conversion en una NVIDIA RTX 5060 Ti; por tamano, el modelo cabe en GPUs consumer de gama media con soporte CUDA FP16.
- Cabe en GPU consumer: si, segun la validacion del autor en RTX 5060 Ti; no hay datos para otras GPU concretas.
- Opciones de despliegue: libreria `fastforks` (selecciona automaticamente la copia FP16 en descargas CUDA FP16); no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a un modelo de vision de este tipo.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / resolucion | Licencia | Disponibilidad |
|---|---|---|---|---|
| `fastforks/eomt-l-dinov2-ade20k-fp16` | no disponible | 512 px de entrada | MIT (DINOv2 Apache 2.0) | Hugging Face, 0 descargas |
| `tue-mps/ade20k_semantic_eomt_large_512` (original) | no disponible | 512 px de entrada | MIT (DINOv2 Apache 2.0) | Hugging Face |
| Otros modelos de segmentacion semantica ADE20K | no disponible | no disponible | no disponible | no disponible |

La unica comparativa directa disponible es con el checkpoint original del que deriva: misma arquitectura y mismas salidas en CUDA FP16, con un checkpoint un 30 % mas pequeno (886,61 MB frente a 1264,13 MB). No se dispone de datos de otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto, no razona, no soporta tool calling ni agentes; su unica funcion es la segmentacion semantica de imagenes.
- Riesgo de alucinacion en el sentido de clasificacion erronea de pixeles: como todo modelo de segmentacion, puede asignar clases incorrectas en escenas fuera de la distribucion de ADE20K; no hay datos de robustez publicados.
- Restriccion de licencia relevante: aunque el paquete y el checkpoint EoMT son MIT, los terminos de la base de datos ADE20K limitan el uso de la base de imagenes a investigacion y educacion no comercial; el paquete no contiene imagenes ni anotaciones.
- El backbone DINOv2 de Meta AI esta cubierto por Apache 2.0, con obligaciones de atribucion adicionales a la licencia MIT del paquete.
- La equivalencia numerica solo se ha validado en CUDA FP16 sobre una RTX 5060 Ti; no hay garantia documentada en otras GPU, precisiones o backends.
- Para precision completa debe usarse el checkpoint original; esta copia esta pensada para inferencia FP16.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin senales de adopcion ni mantenimiento comunitario.

## Enlaces

- Hugging Face: https://huggingface.co/fastforks/eomt-l-dinov2-ade20k-fp16
- Modelo base: https://huggingface.co/tue-mps/ade20k_semantic_eomt_large_512
- README del modelo base: https://huggingface.co/tue-mps/ade20k_semantic_eomt_large_512/blob/aeb262f5a0bc609236d27f1277c3173ce57aeb27/README.md
- Checkpoint original: https://huggingface.co/tue-mps/ade20k_semantic_eomt_large_512/resolve/aeb262f5a0bc609236d27f1277c3173ce57aeb27/model.safetensors
- Repositorio EoMT (TU/e): https://github.com/tue-mps/eomt
- Licencia EoMT: https://raw.githubusercontent.com/tue-mps/eomt/aa017c34afbe023de9462b17ae6067b52fef9867/LICENSE
- Script de conversion FastForks: https://github.com/kleinicke/fastforks/blob/e47bdc62287dd400966ea9f6b452d59d01afec5b/tools/convert_fp16.py
- DINOv2 (Meta AI): https://github.com/facebookresearch/dinov2
- Terminos de la base de datos ADE20K: https://ade20k.csail.mit.edu/terms/
