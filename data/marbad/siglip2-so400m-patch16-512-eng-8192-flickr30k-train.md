# MarBad/siglip2-so400m-patch16-512-eng-8192-flickr30k-train

## Resumen

`siglip2-so400m-patch16-512-eng-8192-flickr30k-train` es una variante del modelo vision-lenguaje SigLIP 2 de Google, concretamente la version SO400M con parches de 16x16 y resolucion de imagen de 512x512. El autor, MarBad, ha aplicado una tecnica de poda de vocabulario (vocabulary trimming) sobre el tokenizer original: en lugar de mantener el vocabulario completo del modelo base, lo ha reducido a 8192 tokens seleccionados a partir del corpus flickr30k-train. El resto de pesos del modelo permanece identico al base.

La propuesta es relevante para escenarios de despliegue con recursos limitados, ya que un vocabulario mas pequeno reduce el tamano de la matriz de embeddings y la cabeza de proyeccion textual, lo que puede traducirse en menor uso de memoria y latencia en tareas de retrieval o clasificacion imagen-texto. Es un modelo de investigacion con cero descargas y sin licencia declarada, pensado para experimentacion mas que para produccion.

El modelo conserva la arquitectura SigLIP 2 (encoder visual ViT + encoder textual) y los 851 millones de parametros del checkpoint base. No se trata de un modelo generativo de texto libre, sino de un modelo de alineacion imagen-texto (contrastivo) utilizable para zero-shot classification, image-text retrieval y tareas de embedding multimodal.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SigLIP 2 (ViT para vision + encoder textual transformer, entrenamiento contrastivo sigmoide) |
| Parametros totales | 851.080.882 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (depende de la configuracion del encoder textual del base, no declarada en la model card) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; no se documentan variantes GGUF/INT8) |
| Idiomas soportados | ingles (vocabulario reducido a tokens de flickr30k-train; el base soporta multilingue, esta variante no) |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Resolucion de imagen | 512x512, parches 16x16 |
| Tamano de vocabulario | 8192 tokens |
| Tamano del repo | 3.4 GB |

## Arquitectura y entrenamiento

El modelo parte de `google/siglip2-so400m-patch16-512`, un checkpoint SigLIP 2 con encoder visual tipo Vision Transformer de aproximadamente 400M de parametros (SO400M) y parches de 16x16 sobre imagenes de 512x512. SigLIP 2 emplea una funcion de perdida sigmoide en lugar de softmax contrastivo, lo que permite entrenamiento por pares imagen-texto sin normalizacion global del batch. El modelo base fue entrenado por Google con datos multilingues y tecnicas de destilacion y captioning, pero esta variante concreta no documenta el proceso de entrenamiento original.

La unica modificacion respecto al base es la poda del vocabulario del tokenizer a 8192 tokens, seleccionados como los mas frecuentes en el split flickr30k-train. Segun la model card, los textos completamente cubiertos por el vocabulario reducido producen exactamente los mismos vectores que el modelo base, lo que indica que los embeddings de los tokens conservados no se han reentrenado. El tokenizer aplica minusculas al texto, coherente con el preprocesamiento de SigLIP 2. No se documenta ningun proceso de fine-tuning adicional, RLHF ni DPO; el resto de pesos es identico al checkpoint de Google.

## Capacidades

- Alineacion imagen-texto mediante embeddings contrastivos: genera representaciones conjuntas de imagenes y textos para similitud coseno.
- Clasificacion zero-shot de imagenes usando prompts textuales como clases.
- Image-text retrieval (busqueda de imagenes por texto y viceversa) sobre vocabulario ingles acotado.
- Generacion de embeddings visuales y textuales para indexacion y busqueda semantica.
- Capacidad multilingue: no disponible en esta variante (vocabulario reducido a ingles de flickr30k).
- Tool calling / function calling: no soportado (no es un modelo generativo de instrucciones).
- Razonamiento multi-paso o agentes: no soportado.
- Modo thinking: no disponible.
- Vision: si, encoder visual ViT integrado.
- Audio: no soportado.

## Casos de uso

- Busqueda de imagenes por descripcion textual en un catalogo interno: se puede indexar un conjunto de imagenes con embeddings del encoder visual y consultar con texto en ingles, usando la similitud coseno entre embeddings. El vocabulario reducido acelera la codificacion de consultas cortas.
- Clasificacion zero-shot de imagenes en pipelines de etiquetado: se definen clases como prompts de texto ("a photo of a dog", "a photo of a cat") y se elige la clase con mayor similitud. Adecuado para prototipos rapidos sin entrenamiento adicional.
- Filtrado de contenido visual en moderacion: comparar embeddings de imagenes contra descripciones textuales de categorias prohibidas para un primer cribado automatico.
- Deduplicacion y clustering de imagenes: usar los embeddings visuales para agrupar imagenes similares en un dataset o repositorio de medios.
- Investigacion en eficiencia de tokenizers: el modelo sirve como caso de estudio de poda de vocabulario y su impacto en retrieval, comparandolo con el base completo.
- Prototipado de sistemas multimodal en entornos con poca VRAM: al reducir el vocabulario, la matriz de embeddings textuales es menor, lo que facilita el despliegue en GPUs de gama media para experimentos de retrieval.
- Evaluacion de robustez de SigLIP 2 ante vocabularios reducidos: util para medir la degradacion en tareas de retrieval cuando el texto de consulta contiene tokens fuera del vocabulario podado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas de retrieval (Recall@1, Recall@5), zero-shot accuracy ni comparaciones cuantitativas con el modelo base.

## Requisitos de hardware

- VRAM estimada para inferencia en FP32: aproximadamente 3.4 GB solo para pesos (851M parametros x 4 bytes), mas activaciones; en FP16 aproximadamente 1.7 GB de pesos.
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM para FP16 con batch pequeno (RTX 3060, RTX 4060, RTX 4090, A100, H100).
- Cabe en GPU consumer: si, en GPUs con 6-8 GB o mas en FP16; en cuantizacion INT8 cabria en GPUs de 4 GB.
- Opciones de despliegue: al ser un modelo de embeddings, se puede servir con PyTorch + Hugging Face Transformers, o exportar a ONNX para inferencia optimizada. No se documentan integraciones con vLLM, llama.cpp u Ollama (no es un modelo generativo).
- Latencia y throughput estimados: no disponibles; dependen del hardware y del tamano de batch. La reduccion de vocabulario puede disminuir el coste de la torre textual en consultas cortas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Vocabulario | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| siglip2-so400m-patch16-512-eng-8192-flickr30k-train | 851M | no disponible | 8192 | no disponible | Hugging Face (0 descargas) |
| google/siglip2-so400m-patch16-512 (base) | ~878M (aprox.) | no disponible | completo (multilingue) | no disponible en la informacion | Hugging Face (oficial) |
| SigLIP original (so400m-patch14-384) | ~878M (aprox.) | no disponible | completo | no disponible en la informacion | Hugging Face |

La comparativa cuantitativa de rendimiento no esta disponible: no se han publicado metricas de esta variante frente al base ni frente a otros modelos de alineacion imagen-texto como CLIP o SigLIP original. La diferencia principal frente al base es el vocabulario reducido y la especializacion en ingles de flickr30k.

## Limitaciones y advertencias

- Vocabulario limitado a 8192 tokens: cualquier texto con tokens fuera de ese conjunto puede degradar la calidad del embedding textual y, por tanto, el rendimiento en retrieval.
- Especializado en ingles: no soporta consultas multilingues aunque el modelo base si lo hiciera.
- Sesgos: al derivar del checkpoint de Google y del corpus flickr30k, puede heredar sesgos de genero, raza y cultura presentes en esos datos; no se documenta ninguna mitigacion.
- Riesgo de alucinacion: no aplica en el sentido generativo, pero la similitud coseno puede producir falsos positivos en clasificacion zero-shot.
- Licencia no declarada: no se especifican terminos de uso comercial; se debe consultar la licencia del modelo base de Google antes de cualquier uso en produccion.
- Cero descargas y sin validacion externa: no hay evidencia de que la poda preserve el rendimiento en dominios distintos de flickr30k-train.
- Sin benchmarks publicados: no se puede garantizar que los textos cubiertos por el vocabulario produzcan exactamente los mismos vectores en todos los casos; la model card solo lo afirma para textos completamente cubiertos.
- Fecha de creacion futura (2026-12-07): conviene verificar la integridad y procedencia del repositorio antes de usarlo.

## Enlaces

- Hugging Face: https://huggingface.co/MarBad/siglip2-so400m-patch16-512-eng-8192-flickr30k-train
- Modelo base: https://huggingface.co/google/siglip2-so400m-patch16-512
- Paper de SigLIP 2: no disponible en la informacion proporcionada
- Repositorio de codigo: no disponible en la informacion proporcionada
- Demo: no disponible en la informacion proporcionada
