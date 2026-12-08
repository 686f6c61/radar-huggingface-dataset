# MarBad/metaclip-2-worldwide-l14-eng-4096-coco-train

## Resumen

`MarBad/metaclip-2-worldwide-l14-eng-4096-coco-train` es un derivado del modelo de vision-lenguaje MetaCLIP 2 de Meta (checkpoint `facebook/metaclip-2-worldwide-l14`), en el que se ha aplicado una tecnica de poda de vocabulario (*vocabulary trimming*). Concretamente, el vocabulario del codificador de texto se ha reducido a los 4.096 tokens mas frecuentes en el split de entrenamiento de COCO, manteniendo intacto el resto de parametros del modelo base. El autor del derivado es el usuario de Hugging Face MarBad.

El modelo conserva la arquitectura original de MetaCLIP 2: un transformer de doble torre (imagen y texto) con un codificador visual ViT-L/14 y un codificador de texto tipo CLIP, disenado para alineamiento imagen-texto mediante aprendizaje contrastivo a gran escala. Con 392.816.896 parametros totales y un repositorio de 1,6 GB en formato safetensors, es un modelo de embedding multimodal de tamano medio, adecuado para tareas de recuperacion y clasificacion cero-disparo.

La relevancia de esta variante es practica: al reducir el vocabulario del tokenizador de texto a 4.096 entradas, disminuye el numero de parametros de la matriz de embedding del texto y se acelera la tokenizacion e inferencia textual en escenarios donde el dominio linguistico esta acotado (descripciones de imagenes en ingles, corpus tipo COCO). Segun la model card, los textos cuyos tokens estan completamente cubiertos por el vocabulario reducido producen exactamente los mismos vectores que el modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de doble torre (imagen-texto) contrastivo, ViT-L/14 + codificador de texto CLIP |
| Parametros totales | 392.816.896 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; sin variantes GGUF publicadas) |
| Idiomas soportados | no disponible oficialmente; el vocabulario reducido esta orientado a ingles (sufijo `eng`) |
| Licencia | no disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo base `facebook/metaclip-2-worldwide-l14` es un CLIP de segunda generacion de Meta que emplea un codificador visual ViT-L/14 y un codificador de texto transformer, entrenados con un objetivo contrastivo imagen-texto. MetaCLIP 2 se caracteriza por su curaduria de datos a escala mundial y por el uso de un vocabulario y un pipeline de preprocesado disenados para mejorar la cobertura multilingue y la calidad de los pares imagen-texto. No se dispone en la informacion proporcionada del numero exacto de tokens de entrenamiento ni de la composicion detallada del dataset del modelo base.

La variante aqui descrita no reentrena el modelo: aplica *vocabulary trimming* sobre el tokenizador y la matriz de embedding del texto, conservando los 4.096 tokens mas frecuentes en el split de entrenamiento de COCO. El resto de pesos es identico al modelo base. La model card afirma que los textos enteramente cubiertos por el vocabulario reducido generan exactamente los mismos vectores que la base, lo que implica que la poda es funcionalmente transparente para ese subconjunto del vocabulario. No se documentan en la informacion disponible detalles sobre RLHF, DPO ni innovaciones adicionales de decodificacion.

## Capacidades

- Generacion de embeddings multimodales alineados imagen-texto (representaciones conjuntas para recuperacion y similitud).
- Clasificacion de imagenes cero-disparo mediante prompts textuales.
- Recuperacion imagen-texto y texto-imagen (image retrieval, text retrieval).
- Descripcion y emparejamiento de imagenes con leyendas en ingles, dado el vocabulario reducido orientado a ese idioma.
- No soporta generacion de texto libre: es un modelo de representacion, no un modelo generativo autoregresivo.
- Soporte de tool calling / function calling: no disponible (no aplica a esta arquitectura).
- Soporte de agentes y razonamiento multi-paso: no disponible (no aplica).
- Capacidades multilingues: limitadas por el vocabulario reducido a ingles; el modelo base es multilingue, pero esta variante no lo es de forma fiable.
- Capacidad especial: eficiencia de tokenizacion y menor huella de parametros en el codificador de texto gracias a la poda de vocabulario.

## Casos de uso

- Busqueda semantica de imagenes en catalogos: se indexan embeddings visuales y se consultan con descripciones textuales en ingles; el vocabulario reducido acelera la tokenizacion de consultas cortas tipicas de e-commerce.
- Moderacion y etiquetado automatico de contenido visual: clasificacion cero-disparo de imagenes en categorias definidas por texto, aprovechando la alineacion contrastiva del modelo base.
- Sistemas de recomendacion visual: calculo de similitud entre imagenes de producto y descripciones de usuario para ranking de resultados.
- Organizacion de fototecas y archivos multimedia: agrupacion y busqueda por lenguaje natural en corpus con leyendas en ingles, donde la poda de vocabulario es transparente.
- Filtrado y deduplicacion de datasets imagen-texto: generacion de embeddings para detectar pares duplicados o mal alineados en pipelines de curaduria de datos.
- Prototipado de aplicaciones de vision-lenguaje en entornos con recursos limitados: al tener 392,8 M de parametros y 1,6 GB en safetensors, cabe en GPU de consumo para inferencia de embeddings.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP32: aproximadamente 1,6 GB de pesos mas overhead de activaciones; en FP16/BF16, en torno a 0,8-1 GB de pesos.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para lotes pequenos; A100, H100 o RTX 4090 para alto throughput por lotes.
- Cabe en GPU de consumo: si, en tarjetas como RTX 3060, RTX 4060, RTX 4070 o superiores.
- Opciones de despliegue: al ser un modelo de embedding safetensors, se puede servir con PyTorch/Transformers, ONNX Runtime o TensorRT; no se dispone de variantes GGUF para llama.cpp ni de soporte documentado en Ollama o vLLM en la informacion proporcionada.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| MarBad/metaclip-2-worldwide-l14-eng-4096-coco-train | 392,8 M | no disponible | no disponible | Hugging Face (0 descargas) |
| facebook/metaclip-2-worldwide-l14 (base) | no disponible | no disponible | no disponible | Hugging Face |
| CLIP ViT-L/14 de OpenAI | ~428 M | 77 tokens de texto | MIT (pesos) | Hugging Face, widely available |

La comparativa con CLIP ViT-L/14 de OpenAI es orientativa por tamano y tarea; no se dispone de datos de rendimiento de esta variante para establecer una comparacion cuantitativa. El modelo base de Meta es la referencia directa, y esta variante se diferencia unicamente por la poda de vocabulario.

## Limitaciones y advertencias

- El vocabulario reducido a 4.096 tokens limita la cobertura linguistica: textos con tokens fuera del vocabulario pueden tokenizarse de forma degradada o con tokens desconocidos, afectando a la calidad de los embeddings.
- Orientado a ingles y al dominio de COCO; su uso en otros idiomas o dominios muy alejados puede degradar el rendimiento respecto al modelo base.
- Licencia no disponible: no se puede confirmar el uso comercial sin consultar la licencia del modelo base `facebook/metaclip-2-worldwide-l14`.
- Riesgo de alucinacion en tareas de clasificacion cero-disparo cuando las categorias no estan bien representadas en el vocabulario reducido.
- Modelo con 0 descargas y 0 likes: sin validacion comunitaria ni evidencia de robustez en produccion.
- No es un modelo generativo: no debe emplearse para generar texto ni para tareas de razonamiento o agentes.
- La afirmacion de equivalencia de vectores con el modelo base solo esta garantizada para textos completamente cubiertos por el vocabulario reducido; no se extiende a todos los casos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/MarBad/metaclip-2-worldwide-l14-eng-4096-coco-train
- Modelo base: https://huggingface.co/facebook/metaclip-2-worldwide-l14
