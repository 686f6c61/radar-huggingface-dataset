# MarBad/siglip2-giant-opt-patch16-384-eng-32768-flickr30k-train

## Resumen

SigLIP 2 Giant OPT es un modelo de vision-lenguaje desarrollado originalmente por Google, basado en la familia SigLIP 2 (Sigmoid Loss for Language Image Pre-training). Esta variante concreta, publicada por el usuario MarBad, es un derivado de `google/siglip2-giant-opt-patch16-384` al que se le ha practicado un recorte de vocabulario (*vocabulary trimming*): se ha reducido el vocabulario del tokenizer de texto a los 32.768 tokens considerados mas relevantes segun el conjunto de datos flickr30k-train, en su version en ingles.

El modelo conserva intacta la arquitectura y los pesos del modelo base salvo por la capa de embeddings de texto, que se ha recortado para alinearse con el nuevo vocabulario. Segun la model card, los textos que quedan completamente cubiertos por el vocabulario recortado producen exactamente los mismos vectores que el modelo original, lo que permite mantener el comportamiento del base para ese subconjunto de entradas.

La relevancia de esta ficha es acotada: se trata de un experimento de optimizacion de vocabulario sobre un modelo de embeddings vision-lenguaje de gran tamano (1.614.722.162 parametros, ~6,5 GB en safetensors), con cero descargas y cero likes en el momento de la consulta, y sin pipeline, licencia ni idiomas declarados en Hugging Face. Es util como referencia para quienes estudien tecnicas de reduccion de vocabulario aplicadas a modelos SigLIP 2.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SigLIP 2 (vision transformer + encoder de texto tipo OPT), patch 16, resolucion 384 |
| Parametros totales | 1.614.722.162 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (la model card menciona vocabulario en ingles, "eng") |
| Licencia | no disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo base `google/siglip2-giant-opt-patch16-384` es un modelo de alineacion imagen-texto de la familia SigLIP 2, que combina un vision transformer con parches de 16x16 a 384 px de resolucion y un encoder de texto de tipo OPT. SigLIP 2 se entrena con una funcion de perdida sigmoidea en lugar de softmax contrastivo, lo que permite entrenamiento por pares imagen-texto sin normalizacion global del lote.

Esta variante concreta no ha sido reentrenada: la model card indica que "el resto del modelo es identico a la base" y que solo se ha recortado el vocabulario de texto a 32.768 tokens seleccionados sobre flickr30k-train. El tokenizer pasa el texto a minusculas, tal como en el entrenamiento original de SigLIP 2. No se especifican en la informacion disponible detalles sobre el criterio exacto de seleccion de tokens, el numero de tokens de entrenamiento, ni si hubo etapas de RLHF o DPO (en un modelo de embeddings contrastivos no seria el caso habitual).

## Capacidades

- Generacion de embeddings conjuntos imagen-texto para tareas de recuperacion y similitud.
- Clasificacion zero-shot de imagenes mediante prompts textuales.
- Recuperacion imagen-texto y texto-imagen (image-text retrieval).
- Descripcion de imagenes y matching semantico entre modalidades.
- Procesamiento de texto en ingles (segun la model card, vocabulario "eng").
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, vision generativa, audio ni modo thinking.

## Casos de uso

- Recuperacion multimodal en buscadores internos: indexar un corpus de imagenes con los embeddings del encoder visual y consultar con texto en ingles, usando la similitud coseno entre ambos espacios.
- Filtrado y moderacion de contenido visual: comparar embeddings de imagenes con prompts textuales de categorias sensibles para clasificacion zero-shot.
- Organizacion automatica de bibliotecas de imagenes: agrupar y etiquetar fotos por similitud semantica con descripciones textuales.
- Evaluacion de tecnicas de vocabulario recortado: servir como referencia para medir la perdida de calidad al reducir el tokenizer frente al modelo base completo.
- Prototipado de sistemas de recomendacion visual: generar embeddings de productos y consultas de usuario para recuperacion aproximada.
- Investigacion en eficiencia de modelos: comparar el tamano efectivo y el rendimiento de esta variante recortada frente a `google/siglip2-giant-opt-patch16-384` en tareas de retrieval sobre flickr30k.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en precision completa (fp32): en torno a 6,5 GB solo para pesos, mas activaciones; se recomienda al menos 12-16 GB.
- En fp16/bf16: aproximadamente 3,2-3,5 GB para pesos, con margen adicional para el encoder visual a 384 px.
- GPU recomendadas: A100, H100 o L40S para lotes grandes; RTX 4090 o RTX 3090 para inferencia en fp16 con lotes moderados.
- Cabe en GPU de consumo: si, en tarjetas con 8 GB o mas en fp16, y en 4-6 GB si se cuantiza (aunque no se documentan cuantizaciones oficiales).
- Opciones de despliegue: transformers con PyTorch, vLLM no aplica (no es un modelo generativo), TGI no aplica; para servir embeddings se puede usar un servidor propio con transformers o ONNX Runtime.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| MarBad/siglip2-giant-opt-patch16-384-eng-32768-flickr30k-train | 1.614.722.162 | no disponible | no disponible | Hugging Face (0 descargas) |
| google/siglip2-giant-opt-patch16-384 | no disponible en la informacion | no disponible | no disponible | Hugging Face (modelo base) |
| SigLIP 2 variantes menores (base/large/so400m) | no disponible en la informacion | no disponible | no disponible | Hugging Face |

No se dispone de datos de rendimiento comparativo en la informacion proporcionada.

## Limitaciones y advertencias

- El recorte de vocabulario puede degradar el rendimiento en textos que contengan tokens eliminados; la model card solo garantiza equivalencia para textos completamente cubiertos por el vocabulario recortado.
- El tokenizer pasa el texto a minusculas, lo que puede afectar a tareas sensibles a mayusculas (entidades, siglas).
- Vocabulario orientado al ingles y a flickr30k-train: el soporte multilingue es muy probablemente limitado o inexistente.
- No se declara licencia en Hugging Face; antes de uso comercial debe verificarse la licencia del modelo base de Google.
- Riesgo de alucinacion en descripciones generadas: al ser un modelo de embeddings y no generativo, no produce texto libre, pero las similitudes pueden ser erroneas en dominios alejados del entrenamiento.
- Cero descargas y cero likes: no hay evidencia de validacion por parte de la comunidad.
- No hay informacion sobre sesgos, datos de entrenamiento ni evaluaciones de robustez.

## Enlaces

- Hugging Face: https://huggingface.co/MarBad/siglip2-giant-opt-patch16-384-eng-32768-flickr30k-train
- Modelo base: https://huggingface.co/google/siglip2-giant-opt-patch16-384
