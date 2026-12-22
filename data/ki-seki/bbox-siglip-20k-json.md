# Ki-Seki/BBox-SigLIP-20k-json

## Resumen

BBox-SigLIP-20k-json es un modelo de vision-lenguaje derivado de google/siglip2-base-patch16-naflex, desarrollado por Ki-Seki, que permite recuperar imagenes a partir de una consulta compuesta por una caja delimitadora (bounding box) y una descripcion textual. A diferencia de la variante original BBox-SigLIP-20k, que anade un codificador de cajas, esta version codifica la caja y la descripcion como un unico texto JSON, de modo que el modelo es un SigLIP2 estandar cuya tabla de posiciones de texto se ha estirado de 64 a 128 posiciones.

La propuesta es relevante porque simplifica el pipeline: no requiere modulos adicionales ni cambios en la arquitectura del codificador de texto, lo que facilita la integracion con `transformers` y reduce la superficie de mantenimiento en produccion. Con 375.283.202 parametros totales y licencia Apache-2.0, el modelo se posiciona como una alternativa ligera para tareas de image retrieval y text-to-image retrieval con restriccion espacial, logrando un nDCG@10 medio de 0.519 sobre seis galerias tras 20.000 pasos de entrenamiento, muy cerca de las variantes con codificador de cajas (0.529 y 0.534).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer vision-lenguaje SigLIP2 (base, patch16, naflex) con tabla de posiciones de texto ampliada de 64 a 128 |
| Parametros totales | 375.283.202 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 128 posiciones de texto (ampliadas desde 64); numero de parches de imagen configurable via `max_num_patches`, con 1024 en el ejemplo de uso |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no se especifica en la model card) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un SigLIP2 base con parches de 16 y atencion naflex, es decir, un codificador de imagen y un codificador de texto contrastivos de tipo transformer. La unica modificacion estructural respecto a google/siglip2-base-patch16-naflex es el estiramiento de la tabla de posiciones de texto de 64 a 128 posiciones, lo que permite codificar consultas mas largas sin anadir un modulo de cajas separado. La consulta se serializa como JSON con las claves `bbox` (coordenadas x1, y1, x2, y2 en milesimas del ancho y alto de la imagen) y `description`, y se procesa con `padding="max_length"` y `max_length=128`.

El entrenamiento se realizo durante 20.000 pasos sobre un conjunto de 20.000 ejemplos (segun el nombre del modelo y la tabla comparativa de la model card). No se detalla en la informacion disponible la composicion del dataset, el numero de tokens, ni si se emplearon tecnicas de RLHF o DPO; al tratarse de un modelo contrastivo de recuperacion, el objetivo habitual es una perdida tipo SigLIP, pero no se confirma explicitamente. El codigo de entrenamiento y evaluacion esta publicado en el repositorio github.com/Ki-Seki/bbox-siglip.

## Capacidades

- Recuperacion de imagenes a partir de una consulta que combina caja delimitadora y descripcion textual (text-to-image retrieval con restriccion espacial).
- Clasificacion zero-shot de imagenes mediante similitud texto-imagen.
- Extraccion de caracteristicas de imagen (pipeline `image-feature-extraction`).
- Codificacion de consultas en formato JSON con coordenadas normalizadas en milesimas.
- Procesamiento de imagenes con numero variable de parches (`max_num_patches`), gracias a la atencion naflex del SigLIP2 base.
- No se indica soporte de tool calling, agentes, modo de razonamiento, vision generativa, audio ni capacidades multimodales adicionales distintas de la recuperacion texto-imagen.

## Casos de uso

- Busqueda visual con restriccion espacial en catalogos: el modelo permite consultas como "el perro tumbado en la hierba" limitadas a una region concreta de la imagen, util para localizar productos o elementos en fotografias de escena compleja.
- Recuperacion en galerias de imagenes etiquetadas: con 128 posiciones de texto y una consulta JSON compacta, se pueden indexar galerias y recuperar las imagenes mas relevantes mediante similitud de embeddings, como demuestra la evaluacion sobre seis galerias.
- Moderacion de contenido asistida por region: al acotar la busqueda a una caja, se puede verificar si una zona concreta de una imagen contiene un objeto o escena descrita, reduciendo falsos positivos frente a consultas globales.
- Anotacion y curacion de datasets: el modelo sirve para recuperar imagenes candidatas a partir de descripciones y cajas, acelerando la creacion de conjuntos etiquetados para entrenar otros modelos.
- Sistemas de recomendacion visual: integrado como codificador de caracteristicas, permite puntuar imagenes frente a consultas textuales y espaciales en pipelines de recomendacion.
- Clasificacion zero-shot en produccion: al ser un SigLIP2 estandar con licencia Apache-2.0, se puede desplegar con `transformers` sin modulos adicionales, lo que simplifica el mantenimiento y la portabilidad entre entornos.
- Busqueda en archivos de vigilancia o teledeteccion: la combinacion de caja y descripcion permite localizar objetos en regiones especificas de imagenes aereas o de camaras, siempre que el dominio este cubierto por el entrenamiento.

## Benchmarks y rendimiento

La model card incluye una comparativa de nDCG@10 medio sobre seis galerias tras 20.000 pasos de entrenamiento:

| Codificacion de consulta (20.000 pasos) | nDCG@10 medio |
|---|---:|
| Caja y descripcion como un unico texto JSON, 128 posiciones: BBox-SigLIP-20k-json | 0.519 |
| Codificador de cajas, 128 posiciones: BBox-SigLIP-20k-pos128 | 0.529 |
| Codificador de cajas, 64 posiciones: BBox-SigLIP-20k | 0.534 |

No se han publicado en la informacion disponible resultados de benchmarks estandar como MMLU, HumanEval o GSM8K, que no aplican a un modelo de recuperacion imagen-texto.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 375 millones de parametros, en fp32 los pesos ocupan aproximadamente 1,5 GB, y en fp16/bf16 alrededor de 0,75 GB, a lo que hay que sumar activaciones y el procesamiento de hasta 1024 parches por imagen.
- GPU recomendadas: no se especifican en la informacion disponible; por tamano, el modelo es apto para GPU de consumo con al menos 4-8 GB de VRAM en precision reducida, y para GPU de datacenter (A100, H100) en escenarios de indexacion masiva.
- Cabe en GPU de consumo: si, previsiblemente en tarjetas con 6-8 GB o mas en fp16, aunque el dato no esta confirmado en la model card.
- Opciones de despliegue: `transformers` (libreria indicada en los metadatos), con soporte de `AutoModel` y `AutoProcessor`; no se mencionan vLLM, llama.cpp, Ollama ni TGI, y al no haber pesos GGUF publicados no se puede confirmar su uso con llama.cpp u Ollama.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto de texto | nDCG@10 medio | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| BBox-SigLIP-20k-json | 375.283.202 | 128 posiciones | 0.519 | apache-2.0 | Hugging Face |
| BBox-SigLIP-20k-pos128 | no disponible | 128 posiciones | 0.529 | no disponible en la informacion | Hugging Face |
| BBox-SigLIP-20k | no disponible | 64 posiciones | 0.534 | no disponible en la informacion | Hugging Face |
| google/siglip2-base-patch16-naflex (modelo base) | no disponible en la informacion | 64 posiciones (tabla original) | no disponible | no disponible en la informacion | Hugging Face |

La comparativa se limita a las variantes de la misma familia; no se dispone de datos de otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- El rendimiento de recuperacion (0.519 de nDCG@10 medio) es ligeramente inferior al de las variantes con codificador de cajas (0.529 y 0.534), por lo que en escenarios donde la precision espacial sea critica puede ser preferible una de ellas.
- La consulta debe serializarse como JSON con las claves `bbox` y `description` y coordenadas en milesimas del ancho y alto; un formato incorrecto degrada la recuperacion sin aviso.
- La tabla de posiciones de texto se ha estirado de 64 a 128, pero no se documenta el comportamiento con consultas mas largas ni con textos que superen ese limite.
- No se especifican los idiomas soportados; aunque el modelo base SigLIP2 es multilingue en cierta medida, no hay confirmacion para esta variante.
- No se detalla la composicion del dataset de entrenamiento, lo que impide evaluar sesgos de dominio o geograficos.
- Riesgo de alucinacion y sesgos: no se documentan en la model card; al ser un modelo contrastivo de recuperacion, el riesgo se manifiesta como falsos positivos en la recuperacion mas que como texto generado.
- La licencia Apache-2.0 permite uso comercial, pero se recomienda verificar las condiciones del modelo base google/siglip2-base-patch16-naflex, ya que la model card indica "Apache-2.0, as SigLIP2" sin mas detalle.
- El modelo tiene un numero muy bajo de descargas y likes en el Hub (6 descargas, 0 likes en el momento de la consulta), lo que sugiere poca validacion por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Ki-Seki/BBox-SigLIP-20k-json
- Variante con codificador de cajas, 128 posiciones: https://huggingface.co/Ki-Seki/BBox-SigLIP-20k-pos128
- Variante con codificador de cajas, 64 posiciones: https://huggingface.co/Ki-Seki/BBox-SigLIP-20k
- Modelo base: google/siglip2-base-patch16-naflex (referenciado en los metadatos del Hub)
- Codigo, entrenamiento y evaluacion: https://github.com/Ki-Seki/bbox-siglip
