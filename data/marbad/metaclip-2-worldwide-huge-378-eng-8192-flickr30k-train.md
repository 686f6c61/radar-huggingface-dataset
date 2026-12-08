# MarBad/metaclip-2-worldwide-huge-378-eng-8192-flickr30k-train

## Resumen

MarBad/metaclip-2-worldwide-huge-378-eng-8192-flickr30k-train es un derivado de facebook/metaclip-2-worldwide-huge-378, el modelo de vision-lenguaje de Meta basado en CLIP con arquitectura de doble torre (encoder de imagen y encoder de texto). Este derivado concreto aplica una tecnica de recorte de vocabulario (vocabulary trimming) sobre el tokenizador de texto: reduce el vocabulario a 8.192 tokens seleccionados a partir de su frecuencia de aparicion en el split de entrenamiento de flickr30k, manteniendo intactos el resto de pesos del modelo base.

El objetivo de esta modificacion es reducir el tamano de la matriz de embeddings de texto, lo que disminuye el numero de parametros y el uso de memoria en inferencia, a cambio de perder cobertura sobre tokens poco frecuentes. Segun la model card, los textos cuyos tokens quedan cubiertos por el vocabulario recortado producen exactamente los mismos vectores que el modelo base, lo que permite usar este checkpoint como sustituto directo en los dominios cubiertos por flickr30k.

El modelo tiene 944.509.696 parametros segun los pesos en safetensors, con un repositorio de 3,8 GB. Es un modelo de investigacion con cero descargas y cero likes en el momento de la consulta, orientado a experimentos de eficiencia en recuperacion imagen-texto sobre el dominio de flickr30k. No se dispone de informacion sobre licencia ni idiomas en los metadatos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CLIP de doble torre (encoder de imagen ViT + encoder de texto transformer), base metaclip-2-worldwide-huge-378 |
| Parametros totales | 944.509.696 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 77 tokens de texto (estandar en CLIP; no confirmado en la informacion disponible) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (el vocabulario recortado se selecciono sobre textos en ingles de flickr30k) |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Resolucion de imagen | 378 px (segun el nombre del modelo base) |
| Vocabulario de texto | 8.192 tokens (recortado desde el vocabulario original) |
| Tamano del repositorio | 3,8 GB |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de MetaCLIP 2 worldwide, un modelo de alineamiento imagen-texto de tipo CLIP con dos torres independientes: un Vision Transformer para imagenes a resolucion 378 y un transformer de texto. El entrenamiento original del modelo base lo realizo Meta a partir de pares imagen-texto a escala web, con el objetivo de aprender un espacio compartido donde imagen y texto quedan proximos si son semanticamente equivalentes.

Este checkpoint no reentrena el modelo: aplica un recorte de vocabulario sobre el tokenizador de texto, conservando los 8.192 tokens mas relevantes en el split de entrenamiento de flickr30k y eliminando el resto. La matriz de embeddings de texto se reduce en consecuencia, lo que explica la diferencia de parametros respecto al modelo base. La model card afirma que los textos completamente cubiertos por el vocabulario recortado generan exactamente los mismos vectores que el modelo original, de modo que la fidelidad se mantiene dentro del dominio de flickr30k. No se especifica en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si hubo etapas de RLHF o DPO (no aplicables en la practica a un modelo CLIP).

## Capacidades

- Recuperacion imagen-texto (image-text retrieval): calculo de similitud coseno entre embeddings de imagen y de texto en un espacio compartido.
- Clasificacion zero-shot de imagenes mediante prompts de texto.
- Generacion de embeddings multimodales para busqueda semantica y sistemas de recomendacion visual.
- Alineamiento texto-imagen para tareas de captioning evaluativo (scoring de candidatos, no generacion libre).
- Dominio optimizado para flickr30k: el vocabulario recortado cubre los tokens frecuentes de ese corpus.
- No soporta tool calling, function calling ni razonamiento multi-paso: no es un modelo generativo de instrucciones.
- Capacidades multilingues: no disponibles; el recorte se hizo sobre textos en ingles.

## Casos de uso

- Busqueda de imagenes por texto en un corpus tipo flickr30k: se indexan embeddings de imagen con la torre visual y se consultan con embeddings de texto; el recorte de vocabulario reduce memoria del encoder de texto sin degradar la recuperacion en ese dominio.
- Clasificacion zero-shot de imagenes en catalogos pequenos: se construyen prompts por clase y se asigna la clase con mayor similitud; util cuando no hay datos etiquetados y el vocabulario del dominio es acotado.
- Filtrado y deduplicacion de datasets multimodales: se calculan embeddings de pares imagen-texto para detectar pares mal alineados o duplicados antes de entrenar otros modelos.
- Prototipado de sistemas de recomendacion visual: embeddings de producto e imagen de usuario en un mismo espacio para recuperacion aproximada con FAISS o similar.
- Evaluacion de modelos de captioning: se puntua la similitud entre caption generado e imagen para metricas automaticas de calidad.
- Despliegue en entornos con memoria limitada: al reducir la matriz de embeddings de texto, el checkpoint de 944 M de parametros ocupa menos que el base y puede servirse en GPUs de gama media para inferencia por lotes.
- Investigacion sobre eficiencia de vocabularios: punto de partida para estudiar el equilibrio entre cobertura lexica y coste computacional en modelos CLIP.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: en fp32, 944 M de parametros suponen aproximadamente 3,8 GB de pesos; en fp16, unos 1,9 GB; en int8, alrededor de 1 GB (estimacion a partir del numero de parametros, no confirmada por el autor).
- GPU recomendadas: cualquier GPU con al menos 4-6 GB de VRAM para inferencia en fp16 con lotes pequenos; A100 o H100 para indexacion masiva de corpus.
- Cabe en GPUs de consumo: si, en RTX 3060, RTX 4060, RTX 4090 y similares con 8 GB o mas.
- Opciones de despliegue: transformers (carga de safetensors), ONNX Runtime y TensorRT para optimizacion; no se documenta soporte de vLLM, llama.cpp ni Ollama, que estan orientados a modelos generativos de texto.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto de texto | Vocabulario | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MarBad/metaclip-2-worldwide-huge-378-eng-8192-flickr30k-train | 944,5 M | 77 tokens (estandar CLIP) | 8.192 | no disponible | Hugging Face, 0 descargas |
| facebook/metaclip-2-worldwide-huge-378 (base) | mayor que el derivado (no disponible el dato exacto) | 77 tokens (estandar CLIP) | completo | no disponible | Hugging Face |
| CLIP ViT-L/14 de OpenAI | ~428 M | 77 tokens | 49.408 | MIT (pesos publicados) | Hugging Face |

La comparativa se limita a la familia CLIP porque no se dispone de resultados de benchmarks del derivado ni del base en la informacion proporcionada. La diferencia principal frente al modelo base es el vocabulario reducido y la consiguiente reduccion de parametros; frente a CLIP ViT-L/14, el derivado es mayor en parametros y usa resolucion 378 frente a 224.

## Limitaciones y advertencias

- El recorte de vocabulario elimina tokens poco frecuentes: cualquier texto fuera del dominio de flickr30k puede tokenizarse de forma distinta al modelo base y producir embeddings no equivalentes.
- No es un modelo generativo: no responde instrucciones ni genera texto libre; su uso se limita a embeddings y similitud.
- Riesgo de alucinacion no aplicable en el sentido generativo, pero si de falsos positivos en recuperacion cuando el texto consultado contiene tokens fuera del vocabulario recortado.
- Sesgos heredados del modelo base de Meta, entrenado con datos web; no se documentan evaluaciones de sesgo en este checkpoint.
- Licencia no disponible: no se puede confirmar el uso comercial; conviene verificar la licencia del modelo base antes de desplegar.
- Idiomas no documentados; el recorte se hizo sobre textos en ingles, por lo que el rendimiento en otros idiomas es incierto.
- Modelo con cero descargas y cero likes: sin validacion externa ni reportes de la comunidad.
- Repositorio creado en 2026-12-08 segun los metadatos; verificar la integridad de los pesos antes de usarlo en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/MarBad/metaclip-2-worldwide-huge-378-eng-8192-flickr30k-train
- Modelo base: https://huggingface.co/facebook/metaclip-2-worldwide-huge-378
- Dataset flickr30k: https://huggingface.co/datasets/nlphuji/flickr30k
- Paper de MetaCLIP 2 (referencia del modelo base): no disponible en la informacion proporcionada.
