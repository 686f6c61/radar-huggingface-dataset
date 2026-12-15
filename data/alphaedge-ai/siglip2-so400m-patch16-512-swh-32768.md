# alphaedge-ai/siglip2-so400m-patch16-512-swh-32768

## Resumen

`siglip2-so400m-patch16-512-swh-32768` es una version recortada (trimmed) del codificador vision-lenguaje `google/siglip2-so400m-patch16-512`, publicada por el usuario `alphaedge-ai`. El modelo original es un SigLIP 2 de la familia SO400M con parches de 16x16 a resolucion 512, orientado a tareas de clasificacion de imagen zero-shot y similitud texto-imagen. La variante recortada reduce el vocabulario de 256.000 a 32.768 tokens para optimizar el modelo en suajili (swh), lo que se traduce en un 87,20% menos de vocabulario y un 22,63% menos de parametros totales (de 1.136.555.698 a 879.392.434).

El modelo resuelve el problema del coste de almacenamiento y memoria de los codificadores vision-lenguaje multilingues cuando solo se necesita un idioma concreto: al eliminar los tokens poco frecuentes en suajili, el checkpoint pasa a ocupar 3,5 GB en el repositorio y mantiene el pipeline de `zero-shot-image-classification` y de embeddings texto-imagen via `sentence-transformers`. Es relevante ahora porque el metodo de trimming se ha popularizado como tecnica de compresion de vocabulario aplicada a modelos base de Hugging Face, y este checkpoint es un ejemplo practico de reduccion de huella para despliegues en regiones o idiomas especificos (etiqueta `region:eu`).

La ficha se basa exclusivamente en los metadatos del Hub y en la model card del autor; no se han publicado resultados de benchmarks propios en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SigLIP 2 (codificador vision-lenguaje tipo transformer con atencion sigmoide), variante SO400M con patch size 16 y resolucion 512 |
| Parametros totales | 879.392.434 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de embeddings; no aplica ventana de contexto generativa) |
| Tipos de cuantizacion | no disponible (checkpoint en safetensors; el autor no documenta cuantizaciones GGUF/INT8) |
| Idiomas soportados | suajili (swh) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |
| Tamano del repositorio | 3,5 GB |
| Modelo base | google/siglip2-so400m-patch16-512 |
| Relacion con el modelo base | quantized / trimmed (reduccion de vocabulario) |
| Vocabulario | 32.768 tokens (frente a 256.000 del original; -87,20%) |
| Libreria | sentence-transformers |
| Pipeline | zero-shot-image-classification |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura SigLIP 2 del checkpoint `google/siglip2-so400m-patch16-512`: un codificador de imagenes con patch size 16 a 512x512 y un codificador de texto, entrenados conjuntamente con una funcion de perdida sigmoide en lugar de softmax contrastiva. SigLIP 2 incorpora mejoras de comprension semantica, localizacion y caracteristicas densas respecto a SigLIP 1, segun el paper arXiv:2502.14786. El checkpoint base tiene 1.136.555.698 parametros.

El proceso de trimming aplicado por `alphaedge-ai` consiste en reducir el vocabulario del tokenizador y de la matriz de embeddings de texto de 256.000 a 32.768 tokens, conservando los tokens mas frecuentes en suajili. Para seleccionar esos tokens se minaron 200.000 textos del dataset `lbourdois/fineweb-2-trimming`. El resultado elimina el 87,20% de las entradas del vocabulario y reduce el total de parametros en un 22,63%. No se documenta en la informacion disponible si hubo reentrenamiento adicional, fine-tuning o calibracion tras el recorte; la model card indica que el modelo recortado "deberia comportarse de forma similar al original" en suajili, pero advierte de que puede degradarse en otros idiomas.

## Capacidades

- Clasificacion de imagen zero-shot: permite asignar etiquetas candidatas en suajili a una imagen y obtener puntuaciones de probabilidad.
- Similitud texto-imagen: genera embeddings de imagen y de texto comparables mediante `sentence-transformers`, utiles para busqueda multimodal y recuperacion.
- Codificacion de imagenes a 512x512 con parches de 16x16.
- Codificacion de texto en suajili con un vocabulario reducido de 32.768 tokens.
- Integracion con los pipelines de `transformers` (`zero-shot-image-classification`) y con `sentence-transformers`.
- No es un modelo generativo: no produce texto libre ni soporta tool calling, agentes, razonamiento multi-paso ni modos de pensamiento.
- No se documentan capacidades de vision densa (deteccion, segmentacion) en la informacion disponible, aunque el modelo base SigLIP 2 las soporta a nivel de arquitectura.

## Casos de uso

- Clasificacion automatica de imagenes en suajili: usar el pipeline `zero-shot-image-classification` con etiquetas candidatas en suajili para etiquetar fotos de inventario, productos o contenido editorial sin entrenar un clasificador especifico.
- Busqueda multimodal en suajili: indexar un catalogo de imagenes con `sentence-transformers` y recuperar imagenes a partir de consultas de texto en suajili mediante similitud de embeddings.
- Moderacion de contenido visual: clasificar imagenes en categorias definidas en suajili (por ejemplo, contenido sensible, tipo de escena) con etiquetas zero-shot, aprovechando que el modelo no requiere fine-tuning para nuevas categorias.
- Organizacion de archivos y bibliotecas de imagenes: generar etiquetas en suajili para grandes volumenes de imagenes y construir un indice semantico que permita busquedas por texto.
- Verificacion de coincidencia imagen-texto: comprobar si el texto en suajili que acompana a una imagen (pie de foto, descripcion de producto) es coherente con el contenido visual, comparando embeddings.
- Despliegue con recursos limitados: al ser un 22,63% mas pequeno que el original y ocupar 3,5 GB en el repositorio, es adecuado para entornos con restricciones de memoria o almacenamiento donde solo se necesita suajili, por ejemplo en servicios regionales de Africa Oriental.
- Prototipado rapido de sistemas de vision-lenguaje: usar el modelo como codificador congelado para experimentos de clasificacion y recuperacion antes de invertir en fine-tuning.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye tablas de MMLU, HumanEval, GSM8K ni metricas especificas de clasificacion o recuperacion para este checkpoint recortado; solo indica que "deberia comportarse de forma similar al original" en suajili.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. Como referencia orientativa, un checkpoint de 879 millones de parametros en FP32 ocupa aproximadamente 3,5 GB de pesos; en FP16/BF16 aproximadamente 1,8 GB; en INT8 aproximadamente 0,9 GB. Estas cifras son estimaciones derivadas del numero de parametros, no datos publicados por el autor.
- GPU recomendadas: no disponible. Por tamano, el modelo es compatible con GPU de consumo como RTX 3090, RTX 4090 o RTX A6000 en FP16, y con GPU de datacenter como A100 o H100.
- Cabe en GPU de consumo: si, previsiblemente en cualquier GPU con al menos 4 GB de VRAM en FP16, aunque el autor no lo documenta.
- Opciones de despliegue: `transformers` (pipeline `zero-shot-image-classification`), `sentence-transformers`. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI, que no son adecuados para un codificador vision-lenguaje de este tipo.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Vocabulario | Contexto / entrada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| alphaedge-ai/siglip2-so400m-patch16-512-swh-32768 | 879.392.434 | 32.768 | imagen 512x512, patch 16 | apache-2.0 | Hugging Face |
| google/siglip2-so400m-patch16-512 | 1.136.555.698 | 256.000 | imagen 512x512, patch 16 | no disponible en la informacion | Hugging Face |
| SigLIP 2 (familia general, otros tamanos) | no disponible | no disponible | no disponible | no disponible | Hugging Face |

El modelo recortado reduce un 22,63% los parametros y un 87,20% el vocabulario respecto a su base, a cambio de perder cobertura en idiomas distintos del suajili. No se dispone de datos de rendimiento comparativo entre ambos checkpoints en la informacion proporcionada.

## Limitaciones y advertencias

- El recorte de vocabulario elimina tokens poco frecuentes en suajili; el modelo puede degradarse notablemente en otros idiomas, incluido el espanol.
- No es un modelo generativo: no puede usarse para chat, generacion de texto, codigo ni razonamiento.
- Riesgo de alucinacion en el sentido de etiquetas mal asignadas en clasificacion zero-shot, especialmente con etiquetas candidatas ambiguas o poco representadas en el vocabulario recortado.
- La model card no documenta sesgos conocidos ni evaluaciones de robustez; al derivar de SigLIP 2, hereda los sesgos del dataset de entrenamiento del modelo base, que no se detallan en la informacion disponible.
- Licencia apache-2.0: permite uso comercial, pero se recomienda verificar las condiciones del modelo base `google/siglip2-so400m-patch16-512`, cuya licencia no aparece en la informacion proporcionada.
- Solo se ha validado (segun el autor) para suajili; no hay evidencia publicada de su rendimiento en tareas de vision densa (deteccion, segmentacion) tras el recorte.
- El numero de descargas (8) y likes (0) es muy bajo, por lo que no hay validacion comunitaria del checkpoint.
- No se documenta si el recorte se acompano de reentrenamiento; existe riesgo de que la matriz de embeddings de texto recortada no este perfectamente alineada con el codificador de imagenes.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alphaedge-ai/siglip2-so400m-patch16-512-swh-32768
- Modelo base: https://huggingface.co/google/siglip2-so400m-patch16-512
- Dataset de minado: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
- Blog sobre trimming: https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Paper SigLIP 2: https://arxiv.org/abs/2502.14786
- Imagen de comparativa de estadisticas: https://raw.githubusercontent.com/lbourdois/blog/refs/heads/master/assets/images/Trimming/siglip2-so400m-patch16-512-32768.png
