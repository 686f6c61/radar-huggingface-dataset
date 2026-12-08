# MarBad/metaclip-2-worldwide-b16-384-eng-4096-coco-train

## Resumen

metaclip-2-worldwide-b16-384-eng-4096-coco-train es un derivado de facebook/metaclip-2-worldwide-b16-384, el modelo de vision-lenguaje de Meta basado en CLIP con arquitectura ViT-B/16 y 384 pixeles de resolucion. Lo desarrolla el usuario MarBad y su unica modificacion respecto al modelo base es la reduccion del vocabulario del tokenizador de texto a 4096 tokens, seleccionados por frecuencia sobre el split coco-train. El resto de los pesos, incluido el encoder de texto y el encoder de imagen, permanece identico al original.

La relevancia de esta variante es practica: un vocabulario mas pequeno reduce el tamano de la matriz de embeddings del encoder de texto y puede acelerar el preprocesado y el calculo de similitudes en tareas de retrieval o clasificacion zero-shot donde el corpus este mayoritariamente en ingles. El autor indica que los textos cuyos tokens quedan cubiertos por el vocabulario recortado producen exactamente los mismos vectores que el modelo base, lo que permite sustituir uno por otro sin recalibrar umbrales en esos casos.

El modelo tiene 126.712.832 parametros (dato real de los safetensors), un repositorio de 0,5 GB y se distribuye en formato safetensors. No hay pipeline declarado, ni licencia especificada en la ficha de Hugging Face, ni idiomas declarados, por lo que la informacion sobre condiciones de uso es incompleta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de doble torre (ViT-B/16 para imagen y encoder de texto) tipo CLIP, base facebook/metaclip-2-worldwide-b16-384 |
| Parametros totales | 126.712.832 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; no se documentan variantes GGUF, AWQ ni GPTQ) |
| Idiomas soportados | no disponibles (el vocabulario recortado se selecciono sobre coco-train, predominantemente ingles) |
| Licencia | no disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de MetaCLIP 2: dos encoders independientes, un Vision Transformer con parches de 16x16 y resolucion de entrada de 384x384 para las imagenes, y un encoder de texto transformer que proyecta las secuencias de tokens al mismo espacio latente. El entrenamiento contrastivo alinea pares imagen-texto mediante similitud coseno, de forma que el modelo aprende representaciones conjuntas sin cabeza generativa. El modelo base se entreno sobre datos multilingues a escala web (de ahi el sufijo worldwide), aunque la ficha no detalla el numero de tokens ni la composicion exacta del dataset.

La unica modificacion de esta variante es el recorte del vocabulario a 4096 tokens, elegidos por frecuencia de aparicion en el split coco-train. No se documenta reentrenamiento de los pesos: el autor afirma que el resto del modelo es identico a la base y que los textos completamente cubiertos por el vocabulario recortado generan los mismos embeddings. No se indica si hubo RLHF, DPO ni ninguna fase de ajuste fino adicional.

## Capacidades

- Representaciones conjuntas imagen-texto para retrieval y similitud cross-modal.
- Clasificacion zero-shot de imagenes mediante prompts de texto.
- Busqueda de imagenes por texto y de texto por imagen en un espacio latente compartido.
- Extraccion de embeddings de imagen y de texto por separado para pipelines de indexacion.
- Procesamiento de vocabulario reducido (4096 tokens) orientado a corpus en ingles.
- No se documentan capacidades generativas, tool calling, razonamiento multi-paso, vision densa (deteccion, segmentacion) ni audio.
- No se documenta modo thinking ni ninguna capacidad agentica.

## Casos de uso

- Busqueda semantica de imagenes en catalogos: indexar los embeddings de imagen una vez y consultar con texto en ingles; el vocabulario recortado reduce el coste del encoder de texto en cada consulta.
- Clasificacion zero-shot de imagenes en produccion: definir clases con prompts de texto y asignar etiquetas por similitud, util en moderacion de contenido o triaje de imagenes cuando no hay datos etiquetados.
- Filtrado y deduplicacion de datasets multimodales: calcular similitud imagen-texto para descartar pares mal alineados antes de entrenar otros modelos.
- Recomendacion visual en comercio electronico: emparejar descripciones de producto en ingles con imagenes del catalogo mediante embeddings.
- Etiquetado asistido de imagenes medicas o industriales: usar el modelo como extractor de features congelado y entrenar una cabeza lineal ligera encima.
- Prototipado rapido en entornos con poca VRAM: al ser un ViT-B/16 de 126 millones de parametros, cabe en GPUs de consumo y permite iterar sin infraestructura dedicada.
- Sistemas de recuperacion aumentada multimodal: combinar los embeddings de imagen con un indice vectorial para responder consultas sobre una base de capturas o documentos escaneados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 0,5 GB de pesos mas activaciones; en fp16 o bf16 baja a unos 0,25 GB de pesos.
- GPU recomendadas: cualquier GPU con al menos 4-8 GB de VRAM; RTX 3060, RTX 4060, RTX 4090, A100 y H100 son validas segun el volumen de peticiones.
- Cabe en GPU de consumo: si, practicamente cualquier GPU moderna de 8 GB o mas, e incluso en CPU para cargas por lotes pequenas.
- Opciones de despliegue: transformers con el codigo de MetaCLIP 2, ONNX Runtime u OpenVINO para CPU; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que estan orientadas a modelos generativos.
- Latencia y throughput: no disponibles; dependeran del hardware y del tamano de lote.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| metaclip-2-worldwide-b16-384-eng-4096-coco-train | 126.712.832 | no disponible | no disponible | Hugging Face (repo de 0,5 GB) |
| facebook/metaclip-2-worldwide-b16-384 (base) | mismo orden (ViT-B/16) | no disponible | no disponible | Hugging Face |
| CLIP ViT-B/32 de OpenAI | ~151 millones | no disponible | no disponible en la informacion | Hugging Face |
| SigLIP base (ViT-B/16) | ~203 millones | no disponible | no disponible en la informacion | Hugging Face |

La comparacion cuantitativa de rendimiento entre estos modelos no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- El recorte de vocabulario a 4096 tokens degrada o invalida los embeddings de cualquier texto que contenga tokens fuera de ese conjunto; el propio autor advierte que solo los textos totalmente cubiertos mantienen los vectores originales.
- El vocabulario se selecciono sobre coco-train, un corpus predominantemente en ingles: el rendimiento en otros idiomas puede ser peor que el del modelo base worldwide.
- No se especifica licencia en la ficha de Hugging Face, por lo que el uso comercial queda sin cobertura legal clara hasta consultar la licencia del modelo base.
- Riesgo de alucinacion no aplica en el sentido generativo, pero si existe riesgo de falsos positivos en clasificacion zero-shot por sensibilidad a la redaccion del prompt.
- No hay datos publicados de benchmarks que permitan verificar la degradacion real frente al modelo base.
- El repositorio tiene 0 descargas y 0 likes, y se creo y actualizo el mismo dia: no hay evidencia de uso en produccion ni de validacion por terceros.
- No se documentan sesgos especificos, pero al heredar los pesos de un modelo entrenado con datos web es probable que arrastre los sesgos del corpus original.

## Enlaces

- Hugging Face: https://huggingface.co/MarBad/metaclip-2-worldwide-b16-384-eng-4096-coco-train
- Modelo base: https://huggingface.co/facebook/metaclip-2-worldwide-b16-384
