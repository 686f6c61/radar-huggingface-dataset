# mobilint/ViT_L_16.tv1_in1k

## Resumen

ViT_L_16.tv1_in1k es una version cuantizada y compilada del clasico Vision Transformer ViT-L/16 preentrenado en ImageNet-1K (variante IMAGENET1K_V1 de torchvision), publicada por Mobilint dentro de su ecosistema de despliegue para aceleradores NPU Aries-RB. El modelo original divide cada imagen en parches de 16x16 pixeles, los proyecta a embeddings y procesa la secuencia resultante con un transformer de 24 capas y 16 cabezas de atencion, alcanzando una precision top-1 de 79,732 % sobre las 50 000 imagenes de validacion de ImageNet.

El artefacto distribuido en Hugging Face no contiene pesos en safetensors ni GGUF, sino un unico fichero en formato propietario MXQv7 (316 888 373 bytes, SHA-256 a6dbf531...) generado por la toolchain de Mobilint (release 1.5.1, run 20261205T091501Z-b0913fee). Es relevante para desarrolladores que despliegan clasificadores de imagen en hardware de borde de Mobilint, ya que ofrece un paquete listo para ejecutar con modos de inferencia single, multi, global4 y global8, y con una retencion de precision del 100,09 % respecto al modelo de referencia.

No es un modelo generativo ni multimodal: es un backbone de clasificacion de imagenes de proposito general, util como extractor de caracteristicas o como clasificador cerrado sobre las 1000 clases de ImageNet.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision Transformer (ViT-L/16), 24 capas, patch size 16x16, 16 cabezas de atencion |
| Parametros totales | ~304 millones (arquitectura ViT-L/16 de torchvision; no confirmado en la model card) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplicable (entrada de imagen; 196 tokens de parche para 224x224) |
| Tipos de cuantizacion | cuantizacion propietaria MXQv7 de Mobilint (no se detalla bit-width) |
| Idiomas soportados | no disponible (modelo de vision, sin componente linguistico) |
| Licencia | BSD-3-Clause |
| Formato de pesos | MXQv7 (fichero unico de 316 888 373 bytes); no se distribuyen safetensors ni GGUF |
| Tamano del repositorio | 2,3 GB |
| Modos de inferencia soportados | single, multi, global4, global8 |
| Tag de pipeline | image-classification |
| Libreria | mobilint |

## Arquitectura y entrenamiento

El modelo subyacente es el ViT-L/16 de torchvision (IMAGENET1K_V1), un transformer puro de vision con 24 bloques encoder, dimension de embedding 1024, 16 cabezas de atencion y patch embedding de 16x16. La imagen se tokeniza en una secuencia de parches que se procesa con self-attention completa; la representacion del token CLS se pasa a una cabeza lineal de 1000 clases. El preentrenamiento original se realizo sobre ImageNet-1K con aumentos de datos y regularizacion fuerte (mixup, cutmix, random erasing) segun la receta publicada por Dosovitskiy et al. y la implementacion de torchvision.

Sobre ese backbone, Mobilint ha aplicado un proceso de compilacion y cuantizacion para su runtime y aceleradores Aries-RB, produciendo el fichero MXQv7. La model card documenta el resultado de la release check 1.5.1 (run 20261205T091501Z-b0913fee, toolchain hash 2ce0bc8a4676) sobre las 50 000 imagenes de validacion de ImageNet: top-1 accuracy de 0,79732, con una retencion del 100,0879 % respecto al modelo de referencia, lo que indica que la cuantizacion no degrada la precision (incluso la mejora ligeramente). No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de ajuste fino adicionales.

## Capacidades

- Clasificacion de imagenes en las 1000 clases de ImageNet-1K.
- Extraccion de representaciones visuales (token CLS o features de los bloques) para tareas downstream como recuperacion, deteccion de similitud o clasificacion con cabeza personalizada.
- Inferencia en cuatro modos de ejecucion (single, multi, global4, global8) orientados a distintos esquemas de paralelismo o batching en el acelerador Aries-RB.
- Ejecucion compilada para NPU de Mobilint mediante la libreria `mobilint`.
- No soporta generacion de texto, tool calling, agentes, razonamiento multi-paso ni capacidades multilingues.
- No incluye modo de vision-lenguaje ni salida en lenguaje natural: la salida es un vector de logits de 1000 clases.

## Casos de uso

- Clasificacion automatica de imagenes en produccion sobre hardware Aries-RB: el modelo se carga como fichero MXQv7 y se ejecuta en modo single o multi para etiquetar lotes de imagenes con latencia determinista, sin necesidad de recompilar.
- Filtrado y moderacion de contenido visual: clasificar imagenes subidas por usuarios en categorias conocidas de ImageNet como primer nivel de triaje antes de un modelo mas especifico.
- Extraccion de features para busqueda por similitud: usar la representacion del token CLS como embedding de 1024 dimensiones para indexar un catalogo de imagenes y recuperar vecinos cercanos.
- Clasificacion en el borde (edge) con presupuesto de potencia limitado: al estar compilado para NPU y cuantizado, es adecuado para camaras inteligentes o dispositivos industriales que necesitan inferencia local sin GPU.
- Validacion de pipelines de vision: servir como referencia reproducible (top-1 79,732 % en ImageNet val) para comparar precision y throughput de despliegues propios en Aries-RB.
- Base para fine-tuning ligero: aunque el artefacto es de inferencia, el backbone ViT-L/16 original de torchvision puede reentrenarse con una cabeza nueva para dominios especificos (defectos industriales, especies, productos) y recompilarse despues con la toolchain de Mobilint.
- Benchmarking de cuantizacion: usar la metrica de retencion (100,09 %) como caso de estudio de que la cuantizacion MXQv7 preserva la precision en transformers de vision.

## Benchmarks y rendimiento

| Benchmark | Metrica | Valor | Notas |
|---|---|---|---|
| ImageNet-1K (val, 50 000 muestras) | top-1 accuracy | 0,79732 (79,732 %) | Release check 1.5.1, run 20261205T091501Z-b0913fee |
| ImageNet-1K (val) | retencion top-1 vs referencia | 100,0879 % | Respecto al modelo de referencia de la release check |

No se han publicado en la informacion disponible resultados de otros benchmarks (top-5, throughput, latencia) ni comparativas numericas con modelos alternativos.

## Requisitos de hardware

- VRAM/RAM estimada: el fichero MXQv7 ocupa 316 888 373 bytes (~302 MiB); el repositorio completo pesa 2,3 GB. La memoria de trabajo en inferencia depende del modo (single, multi, global4, global8) y del tamano de lote, no detallada en la model card.
- GPU recomendadas: no aplica en sentido estricto; el artefacto esta compilado para aceleradores NPU Aries-RB de Mobilint. No se documenta soporte para GPU NVIDIA/AMD con este fichero.
- Cabe en GPU consumer: no disponible con el formato MXQv7; para ejecutar el ViT-L/16 original en GPU consumer seria necesario usar los pesos de torchvision, no este repositorio.
- Opciones de despliegue: runtime `mobilint` con los modos single, multi, global4 y global8. No se indica compatibilidad con vLLM, llama.cpp, Ollama ni TGI (no son aplicables a un clasificador de vision).
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/entrada | Rendimiento | Licencia | Formato |
|---|---|---|---|---|---|
| ViT_L_16.tv1_in1k (este) | ~304 M (ViT-L/16) | Imagen 224x224 (196 parches) | top-1 79,732 % en ImageNet val | BSD-3-Clause | MXQv7 |
| ViT-L/16 IMAGENET1K_V1 (torchvision) | ~304 M | Imagen 224x224 | top-1 ~79,7 % (referencia) | BSD-3-Clause | PyTorch/safetensors |
| ViT-B/16 IMAGENET1K_V1 (torchvision) | ~86 M | Imagen 224x224 | top-1 ~77,9 % (referencia) | BSD-3-Clause | PyTorch/safetensors |
| ConvNeXt-Large (torchvision) | ~198 M | Imagen 224x224 | top-1 ~84,4 % (referencia) | BSD-3-Clause | PyTorch/safetensors |

Nota: los valores de los modelos comparables son referencias conocidas de torchvision y no se han extraido de la informacion proporcionada; se incluyen solo como orientacion. La ventaja diferencial de este artefacto no es la precision sino el formato compilado para Aries-RB.

## Limitaciones y advertencias

- El fichero distribuido es MXQv7 propietario: no se puede cargar con PyTorch, ONNX Runtime, TensorFlow ni herramientas estandar; requiere el runtime `mobilint` y, presumiblemente, hardware Aries-RB.
- La cuantizacion aplicada no detalla bit-width ni esquema (por canal, por tensor), lo que limita la reproducibilidad de la receta.
- Clasificador cerrado a 1000 clases de ImageNet: no reconoce categorias fuera de ese vocabulario y no genera descripciones ni texto.
- Riesgo de sesgo heredado del dataset ImageNet-1K (desequilibrios de clase, sesgos geograficos y culturales en las anotaciones).
- Precision top-1 del ~79,7 %: insuficiente para aplicaciones criticas sin umbral de confianza o verificacion humana.
- No hay informacion sobre robustez frente a imagenes corruptas, adversariales o dominios desplazados.
- Licencia BSD-3-Clause: permite uso comercial con atribucion y sin endorsement; no obstante, el uso del runtime y del hardware de Mobilint puede estar sujeto a condiciones adicionales no cubiertas por la licencia del modelo.
- El modelo no tiene capacidades linguisticas ni multimodales; no debe emplearse para tareas de texto.
- Los datos de la release check corresponden a una toolchain concreta (hash 2ce0bc8a4676); resultados con otras versiones pueden variar.

## Enlaces

- Hugging Face: https://huggingface.co/mobilint/ViT_L_16.tv1_in1k
- Repositorio de referencia del modelo (torchvision): https://github.com/pytorch/vision
- Carpeta del modelo en mblt-model-arxiv: https://github.com/mobilint/mblt-model-arxiv/tree/main/models/image_classification/ViT_L_16_IMAGENET1K_V1
