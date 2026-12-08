# MarBad/metaclip-2-worldwide-huge-378-eng-4096-fineweb-2

## Resumen

metaclip-2-worldwide-huge-378-eng-4096-fineweb-2 es un derivado del modelo multimodal MetaCLIP 2 de Meta (facebook/metaclip-2-worldwide-huge-378), publicado por el usuario MarBad en Hugging Face. Se trata de un experimento de recorte de vocabulario (vocabulary trimming): el texto del modelo original se ha reducido a un subconjunto de 4.096 tokens seleccionados a partir de frecuencias en el corpus fineweb-2, manteniendo intacto el resto de la arquitectura y de los pesos. El objetivo es reducir el coste computacional y de memoria asociado al codificador de texto sin reentrenar el modelo desde cero.

El modelo conserva la arquitectura del MetaCLIP 2 original, un modelo de vision-lenguaje basado en pares imagen-texto con codificadores separados y entrenado con el enfoque de curacion de datos de CLIP. Con aproximadamente 940 millones de parametros en el checkpoint publicado y un tamano de repositorio de 3,8 GB en formato safetensors, es un modelo de escala media-alta dentro de la familia CLIP. La relevancia actual reside en que demuestra una tecnica de compresion de vocabulario aplicable a modelos de recuperacion multimodal, aunque su adopcion practica es limitada por la falta de documentacion sobre licencia, idiomas y evaluacion.

La model card esta redactada en frances y es muy escueta: solo indica que el vocabulario se ha recortado a 4.096 tokens y que los textos completamente cubiertos por el nuevo vocabulario producen exactamente los mismos vectores que el modelo base. No se documentan resultados de benchmarks, composicion del dataset de seleccion ni limitaciones conocidas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-lenguaje tipo CLIP (dos torres: codificador de imagen y codificador de texto), base MetaCLIP 2 |
| Parametros totales | 940.315.392 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (solo se publican pesos safetensors) |
| Idiomas soportados | no disponible (el recorte de vocabulario se hizo sobre fineweb-2, de cobertura multilingue, pero no se declaran idiomas) |
| Licencia | no disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de facebook/metaclip-2-worldwide-huge-378, un modelo de correspondencia imagen-texto de la familia CLIP con dos torres: un codificador visual y un codificador de texto que proyectan a un espacio latente comun. El autor no aporta detalles adicionales sobre el backbone concreto, la dimension de las representaciones ni la resolucion de entrada, mas alla del sufijo "378" del nombre base.

El cambio respecto al modelo original es exclusivamente el vocabulario del tokenizador de texto: se ha reducido a 4.096 tokens seleccionados por frecuencia en fineweb-2. No se indica si se ha realizado reentrenamiento, ajuste fino o solo una reindexacion de las filas de la matriz de embeddings. La model card afirma que los textos completamente cubiertos por el nuevo vocabulario generan exactamente los mismos vectores que la base, lo que sugiere que la operacion es una proyeccion de embeddings sin cambios en los pesos del resto de la red. No se documentan datos de entrenamiento, numero de tokens, uso de RLHF/DPO ni innovaciones tecnicas adicionales.

## Capacidades

- Correspondencia imagen-texto: generacion de embeddings conjuntos para busqueda y recuperacion multimodal.
- Clasificacion zero-shot de imagenes mediante prompts textuales.
- Recuperacion imagen-a-texto y texto-a-imagen en espacios vectoriales compartidos.
- Reduccion del coste del codificador de texto gracias al vocabulario de 4.096 tokens.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no declaradas; el recorte se basa en fineweb-2, de cobertura multilingue, pero no se especifican idiomas.
- Capacidades especiales (modo thinking, vision, audio): vision y texto; no se documentan otras.

## Casos de uso

- Busqueda semantica de imagenes en catalogos: usar los embeddings del modelo para indexar un corpus de imagenes y consultar con texto, aprovechando el vocabulario reducido para abaratar el codificador de texto en el pipeline de indexacion.
- Moderacion de contenido visual: clasificacion zero-shot de imagenes en categorias definidas por prompts de texto, con un coste de inferencia menor en la rama textual.
- Etiquetado automatico de imagenes en datasets: generar etiquetas candidatas comparando embeddings de imagen con descripciones textuales, util para preanotar grandes volumenes antes de revision humana.
- Sistemas de recomendacion visual: calcular similitud entre imagenes y descripciones de producto para sugerir articulos relacionados en un e-commerce.
- Filtrado de pares imagen-texto para curacion de datos: descartar pares con baja similitud en el espacio latente antes de entrenar otros modelos multimodales.
- Prototipos de recuperacion multimodal en entornos con recursos limitados: el recorte de vocabulario reduce la memoria y el tiempo del codificador de texto, lo que facilita desplegar el modelo en infraestructura modesta para pruebas de concepto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; con 940 millones de parametros en fp32 el checkpoint ronda los 3,8 GB, y en fp16/bf16 aproximadamente 1,9 GB, a lo que hay que sumar el codificador de imagen y los estados intermedios.
- GPU recomendadas: no disponibles; por tamano, una GPU consumer de gama media-alta (por ejemplo, RTX 3090 o RTX 4090) deberia poder cargar el modelo en precision reducida, aunque no hay datos oficiales.
- Cabe en GPU consumer: probablemente si en tarjetas con 8 GB o mas en fp16, sin confirmacion del autor.
- Opciones de despliegue: no documentadas; al ser un modelo tipo CLIP, seria compatible con frameworks de inferencia estandar, pero no se confirma soporte en vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MarBad/metaclip-2-worldwide-huge-378-eng-4096-fineweb-2 | 940.315.392 | no disponible | no disponible | no disponible | Hugging Face |
| facebook/metaclip-2-worldwide-huge-378 | no disponible en la informacion | no disponible | no disponible | no disponible | Hugging Face |
| CLIP ViT-L/14 (OpenAI) | no disponible en la informacion | no disponible | no disponible | no disponible | Hugging Face |

No se dispone de datos de rendimiento ni de especificaciones completas de los modelos comparables en la informacion proporcionada, por lo que la comparacion cuantitativa no es posible.

## Limitaciones y advertencias

- El recorte de vocabulario a 4.096 tokens puede degradar la calidad en textos con tokens fuera del vocabulario seleccionado; el autor solo garantiza equivalencia para textos completamente cubiertos.
- La model card no documenta sesgos conocidos, pero al derivar de MetaCLIP 2 hereda los sesgos de los datos de entrenamiento del modelo base.
- Riesgo de alucinacion en tareas generativas: el modelo es de correspondencia imagen-texto, no un generador, por lo que este riesgo se limita a la calidad de las representaciones.
- No se declaran idiomas soportados ni limitaciones de contexto, lo que dificulta evaluar su idoneidad multilingue.
- La licencia no esta disponible, por lo que no se puede confirmar el uso comercial ni las restricciones de redistribucion.
- Es un modelo con 0 descargas y 0 likes, sin validacion externa; conviene tratarlo como experimental.
- No se documenta si el recorte requiere reentrenamiento del tokenizador o si introduce incompatibilidades con el tokenizador original.

## Enlaces

- Hugging Face: https://huggingface.co/MarBad/metaclip-2-worldwide-huge-378-eng-4096-fineweb-2
- Modelo base: https://huggingface.co/facebook/metaclip-2-worldwide-huge-378
- Corpus fineweb-2 (referencia del autor, sin enlace explicito en la informacion): no disponible
