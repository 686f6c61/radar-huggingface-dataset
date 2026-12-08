# MarBad/siglip2-giant-opt-patch16-384-eng-16384-coco-train

## Resumen

`siglip2-giant-opt-patch16-384-eng-16384-coco-train` es un fine-tune del modelo vision-lenguaje SigLIP 2 de Google, concretamente de la variante `google/siglip2-giant-opt-patch16-384`. Lo desarrolla el usuario MarBad y su unica modificacion respecto al modelo base es la reduccion (trimming) del vocabulario del tokenizer de texto a 16.384 tokens, seleccionados a partir de los tokens mas frecuentes en el conjunto de datos COCO-train. El resto de los pesos permanece identico al modelo original.

Se trata de un modelo de tipo SigLIP (Sigmoid Loss for Language-Image Pre-training), pensado para tareas de alineacion imagen-texto como clasificacion zero-shot, retrieval multimodal o generacion de embeddings conjuntos. Con 1.595.847.794 parametros (unos 1,6 mil millones) y un repositorio de 6,4 GB en safetensors, ofrece una huella mas reducida en la parte textual al recortar el vocabulario, lo que puede interesar en despliegues con restricciones de memoria en la cabeza de embeddings.

La relevancia de esta variante es acotada: se publica sin pipeline declarado, sin licencia especificada, sin idiomas declarados y con cero descargas en el momento de la consulta. Su interes practico radica en el ahorro de parametros del embedding de texto y en la posibilidad de reproducir exactamente los vectores del modelo base para textos cubiertos por el vocabulario recortado, segun indica el autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SigLIP 2 (vision-lenguaje, transformer con atencion por parches y encoder de texto) |
| Parametros totales | 1.595.847.794 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; el autor no documenta cuantizaciones) |
| Idiomas soportados | no disponible (el tokenizer aplica minusculas; vocabulario recortado a 16.384 tokens) |
| Licencia | no disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de `google/siglip2-giant-opt-patch16-384`, un SigLIP 2 con parches de 16x16 y resolucion de entrada de 384x384. SigLIP 2 emplea una funcion de perdida sigmoidea en lugar de softmax para el preentrenamiento imagen-texto, lo que permite entrenar con pares independientes y mejora la calidad de los embeddings. La variante "giant" combina un encoder de vision de gran tamano con un encoder de texto tipo OPT, segun la nomenclatura del checkpoint base.

El unico cambio documentado por el autor es el recorte del vocabulario del tokenizer a 16.384 tokens, elegidos como los mas frecuentes en COCO-train. No se indica si se reentreno la matriz de embeddings de texto ni cuantos tokens de entrenamiento adicionales se usaron; la model card afirma que "el resto del modelo es identico a la base" y que los textos completamente cubiertos por el nuevo vocabulario producen exactamente los mismos vectores que el modelo original. No se documentan fases de RLHF, DPO ni datos de entrenamiento adicionales.

## Capacidades

- Generacion de embeddings conjuntos imagen-texto para tareas de alineacion multimodal.
- Clasificacion zero-shot de imagenes mediante prompts textuales.
- Retrieval imagen-texto y texto-imagen.
- Procesamiento de texto con tokenizer en minusculas, coherente con el entrenamiento original de SigLIP 2.
- Vocabulario de texto reducido a 16.384 tokens, lo que disminuye el tamano de la matriz de embeddings textual.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponibles; el vocabulario se selecciono sobre COCO-train en ingles.
- Capacidades especiales (thinking mode, vision, audio): vision si (encoder de imagen); audio no disponible.

## Casos de uso

- Clasificacion zero-shot de imagenes en catalogos: se usaria el encoder de vision y el de texto para puntuar pares imagen-etiqueta sin entrenamiento especifico, aprovechando el recorte de vocabulario para reducir memoria en la cabeza textual.
- Busqueda semantica multimodal: indexar imagenes y consultas textuales en un mismo espacio de embeddings para recuperacion cruzada en motores de busqueda internos.
- Moderacion de contenido asistida por imagen: comparar imagenes con descripciones textuales de politicas para filtrar contenido, con la ventaja de un vocabulario ingles acotado a terminos frecuentes.
- Etiquetado automatico de datasets de vision: generar embeddings de imagenes y emparejarlas con etiquetas de texto para preanotar grandes volumenes de datos.
- Prototipado de sistemas de recomendacion visual: calcular similitud entre imagenes de producto y descripciones de usuario en un espacio comun.
- Investigacion en eficiencia de tokenizers: servir como punto de comparacion frente al modelo base para estudiar el impacto del recorte de vocabulario en tareas de retrieval.
- Integracion en pipelines de evaluacion de modelos vision-lenguaje: usar los embeddings como baseline en benchmarks de alineacion imagen-texto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio pesa 6,4 GB en safetensors; en precision completa (fp32) se requeririan aproximadamente 6,4 GB solo para pesos, mas memoria para activaciones.
- En fp16/bf16 se estima un consumo de unos 3,2 GB para pesos, aunque no se documenta oficialmente.
- GPU recomendadas: no disponible; por tamano, una GPU con al menos 8 GB de VRAM podria alojar los pesos en fp16, y 16 GB o mas daria margen para lotes mayores.
- Cabe en GPU de consumo: previsiblemente si en tarjetas con 8-16 GB (por ejemplo, RTX 3060 12 GB, RTX 4070, RTX 4090), aunque no hay datos oficiales.
- Opciones de despliegue: al ser safetensors, es compatible con transformers y con servidores de inferencia que soporten SigLIP 2; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| MarBad/siglip2-giant-opt-patch16-384-eng-16384-coco-train | 1.595.847.794 | no disponible | no disponible | Hugging Face | Vocabulario recortado a 16.384 tokens |
| google/siglip2-giant-opt-patch16-384 | no disponible en la informacion | no disponible | no disponible en la informacion | Hugging Face | Modelo base original |
| Otros SigLIP 2 (variantes base/large/so400m) | no disponible | no disponible | no disponible | Hugging Face | No se dispone de datos comparativos en la informacion |

## Limitaciones y advertencias

- Sesgos conocidos: no documentados por el autor; al derivar de SigLIP 2, hereda los sesgos de los datos de preentrenamiento del modelo base.
- Riesgo de alucinacion: no aplica de forma directa al ser un modelo de embeddings, pero los emparejamientos imagen-texto pueden producir similitudes erroneas en dominios alejados del entrenamiento.
- Limitaciones de contexto o idioma: el vocabulario se recorto sobre COCO-train en ingles y el tokenizer pasa el texto a minusculas; textos fuera del vocabulario recortado pueden degradar la calidad de los embeddings.
- Restricciones de licencia: la licencia no esta disponible, por lo que no se puede confirmar el uso comercial; conviene verificar la licencia del modelo base de Google antes de usarlo en produccion.
- Caveat para produccion: el autor no documenta pipeline, idiomas ni evaluacion; el modelo tiene cero descargas y no se ha validado de forma independiente.
- El recorte de vocabulario puede afectar a la tokenizacion de terminos poco frecuentes, aunque el autor afirma que los textos cubiertos producen vectores identicos a la base.

## Enlaces

- Hugging Face: https://huggingface.co/MarBad/siglip2-giant-opt-patch16-384-eng-16384-coco-train
- Modelo base: https://huggingface.co/google/siglip2-giant-opt-patch16-384
