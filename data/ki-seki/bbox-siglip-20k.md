# Ki-Seki/BBox-SigLIP-20k

## Resumen

BBox-SigLIP-20k es un modelo de extracción de características de imagen y recuperación texto-imagen desarrollado por Ki-Seki, derivado mediante ajuste fino de google/siglip2-base-patch16-naflex. Su peculiaridad es que incorpora la caja delimitadora (bounding box) como parte de la consulta: el usuario puede buscar "un perro tumbado en la hierba" restringido a una región concreta de la imagen, codificando la posición como milésimas del ancho y alto. Resuelve el problema de la recuperación texto-imagen con localización espacial, útil en tareas donde la posición del objeto es tan relevante como su descripción.

Con 376.695.298 parámetros en pesos completos, arquitectura SigLIP2 con codificador de texto y de imagen, y una ventana de 64 posiciones de texto para la consulta con caja, este checkpoint corresponde a las 20.000 iteraciones de entrenamiento de la familia BBox-SigLIP, y se publica explícitamente como referencia de comparación frente a los checkpoints de 200.000 pasos. El autor recomienda usar BBox-SigLIP (entrenamiento completo) para producción, reservando este modelo para reproducir experimentos de codificación de consulta.

La relevancia actual radica en que demuestra un enfoque ligero para añadir conciencia espacial a un modelo de recuperación multimodal sin rediseñar la arquitectura, con licencia Apache-2.0 heredada de SigLIP2 y pesos en safetensors.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SigLIP2 (vision-language dual encoder, variante patch16-naflex) con codificador de cajas adicional |
| Parametros totales | 376.695.298 (pesos completos, metadatos del Hub) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 64 posiciones de texto para la codificacion de la consulta con caja (variante pos64); la variante pos128 usa 128 |
| Tipos de cuantizacion | no disponible (pesos en safetensors; soporte de cuantizacion no documentado) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de google/siglip2-base-patch16-naflex, un codificador dual de texto e imagen de la familia SigLIP2 con parcheo adaptativo (naflex) que permite procesar imágenes con un número variable de parches (en el ejemplo de uso se fija `max_num_patches=1024`). Sobre esa base, Ki-Seki añade un mecanismo de codificación de caja delimitadora: las coordenadas (x1, y1, x2, y2) expresadas en milésimas de ancho y alto se inyectan en la rama de texto para producir un embedding de consulta que combina descripción y posición.

El entrenamiento se realizó durante 20.000 pasos (frente a los 200.000 del checkpoint BBox-SigLIP completo). La model card compara tres variantes de codificación de consulta con la misma cantidad de pasos: JSON con caja y descripción en un único texto (128 posiciones, nDCG@10 medio de 0.513), codificador de caja con 128 posiciones de texto (0.526) y codificador de caja con 64 posiciones (0.534). No se detallan la composición del dataset, el número de tokens de entrenamiento ni si se emplearon técnicas de RLHF o DPO; el código, el entrenamiento y la evaluación están en el repositorio github.com/Ki-Seki/bbox-siglip.

## Capacidades

- Extracción de características de imagen (pipeline `image-feature-extraction`).
- Recuperación texto-imagen (`text-to-image-retrieval`) e `image-retrieval`.
- Codificación de consultas con caja delimitadora: `encode_queries` acepta texto y coordenadas de caja en milésimas de ancho y alto.
- Procesamiento de imágenes con número variable de parches (`max_num_patches`).
- Requiere `trust_remote_code=True` por el uso de código personalizado (`custom_code`).
- Capacidades multilingües: no disponibles (idiomas no documentados).
- Soporte de tool calling, agentes, visión generativa, audio o modo thinking: no disponible; el modelo es un codificador, no un generador.

## Casos de uso

- Búsqueda de objetos en bases de imágenes: el modelo permite filtrar por descripción textual restringida a una región de la imagen, útil para catalogar productos donde la posición del objeto dentro del encuadre importa.
- Indexación de catálogos de comercio electrónico: codificar imágenes y consultar con texto más caja para recuperar variantes localizadas (por ejemplo, "el bolso en la esquina inferior derecha").
- Recuperación en archivos históricos o periodísticos: localizar fotografías por descripción del contenido y la posición del sujeto en el marco.
- Análisis de imágenes de satélite o aéreas: consultar por descripción más coordenadas normalizadas para identificar elementos situados en una zona concreta del recorte.
- Reproducción de experimentos de comparación de codificación de consulta: este checkpoint es la referencia de 20.000 pasos para comparar JSON frente a codificador de caja y 64 frente a 128 posiciones.
- Verificación de alineación espacial en pipelines de anotación: puntuar la similitud entre una caja etiquetada y una descripción para detectar etiquetas incoherentes.
- Prototipado de sistemas de búsqueda visual en entornos de investigación académica, dado su bajo coste de despliegue (374 M de parámetros) y licencia permisiva.

## Benchmarks y rendimiento

| Codificacion de consulta, 20.000 pasos | nDCG@10 medio en tres galerias de test |
|---|---:|
| Box y descripcion como un unico texto JSON, 128 posiciones de texto (BBox-SigLIP-20k-json) | 0.513 |
| Codificador de caja, 128 posiciones de texto (BBox-SigLIP-20k-pos128) | 0.526 |
| Codificador de caja, 64 posiciones de texto (BBox-SigLIP-20k) | 0.534 |

No se han publicado en la informacion disponible resultados de MMLU, HumanEval, GSM8K ni de otros benchmarks estandar; el modelo es un codificador multimodal y no un modelo generativo.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la documentacion. Con 376,7 millones de parametros, el modelo en FP32 ocuparia aproximadamente 1,5 GB de pesos (tamano del repo: 1,5 GB); en FP16 aproximadamente 0,75 GB, mas el coste de activaciones creciente con `max_num_patches` (en el ejemplo se usa 1024).
- GPU recomendadas: no disponibles. Por tamano, cualquier GPU con 4 GB o mas de VRAM deberia ser suficiente para inferencia en precision media, aunque no se documenta.
- Cabe en GPU de consumo: previsiblemente si, dado el tamano, pero el dato no esta confirmado en la informacion disponible.
- Opciones de despliegue: transformers con `AutoModel` y `AutoProcessor` y `trust_remote_code=True`. Otros runners (vLLM, llama.cpp, Ollama, TGI) no estan documentados; el uso de `custom_code` limita la portabilidad a formatos como GGUF.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto de texto | nDCG@10 medio (20k pasos) | Licencia | Disponibilidad |
|---|---:|---|---:|---|---|
| Ki-Seki/BBox-SigLIP-20k | 376.695.298 | 64 posiciones | 0.534 | Apache-2.0 | Hugging Face, 41 descargas |
| Ki-Seki/BBox-SigLIP-20k-pos128 | no disponible | 128 posiciones | 0.526 | Apache-2.0 (heredada del base) | Hugging Face |
| Ki-Seki/BBox-SigLIP-20k-json | no disponible | 128 posiciones | 0.513 | Apache-2.0 (heredada del base) | Hugging Face |
| Ki-Seki/BBox-SigLIP (200k pasos) | no disponible | no disponible | no disponible | Apache-2.0 (heredada del base) | Hugging Face |
| google/siglip2-base-patch16-naflex (base) | no disponible | no disponible | no disponible | Apache-2.0 | Hugging Face |

## Limitaciones y advertencias

- Es un checkpoint intermedio de 20.000 pasos: el propio autor indica explicitamente que para recuperacion en produccion se use BBox-SigLIP, no este modelo.
- Requiere `trust_remote_code=True`, lo que implica ejecutar codigo personalizado del autor; conviene auditar el repositorio antes de desplegar.
- Las coordenadas de caja deben introducirse en milésimas del ancho y alto de la imagen (x1, y1, x2, y2); un formato incorrecto degrada la consulta sin aviso.
- La longitud de la consulta de texto esta fijada a 64 posiciones en esta variante; descripciones mas largas se truncan.
- Idiomas soportados no documentados; no hay garantia de comportamiento multilingue.
- No se documentan sesgos, tasas de alucinacion ni evaluaciones fuera de las tres galerias de test internas del autor; el nDCG@10 de 0.534 no es directamente comparable con benchmarks publicos de recuperacion.
- No dispone de capacidades generativas: no puede producir texto ni descripciones, solo embeddings.
- Aunque la licencia Apache-2.0 es permisiva para uso comercial, el modelo base y el codigo personalizado pueden añadir obligaciones de atribucion; revisar ambos repositorios.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Ki-Seki/BBox-SigLIP-20k
- Checkpoint de referencia completo: https://huggingface.co/Ki-Seki/BBox-SigLIP
- Variante JSON: https://huggingface.co/Ki-Seki/BBox-SigLIP-20k-json
- Variante 128 posiciones: https://huggingface.co/Ki-Seki/BBox-SigLIP-20k-pos128
- Modelo base: google/siglip2-base-patch16-naflex
- Codigo, entrenamiento y evaluacion: https://github.com/Ki-Seki/bbox-siglip
