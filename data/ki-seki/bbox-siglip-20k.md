# Ki-Seki/BBox-SigLIP-20k

## Resumen

BBox-SigLIP-20k es un modelo de vision-lenguaje desarrollado por Ki-Seki, un checkpoint intermedio de la familia BBox-SigLIP construido sobre `google/siglip2-base-patch16-naflex`. Su proposito es la recuperacion de imagenes (image retrieval y text-to-image retrieval) con soporte explicito de cajas delimitadoras (bounding boxes): el modelo codifica una consulta formada por una descripcion textual y una caja en coordenadas normalizadas, y la compara contra las representaciones de imagen para localizar la region descrita.

El modelo tiene 376.695.298 parametros y un repositorio de 1,5 GB en formato safetensors, con pipeline `image-feature-extraction` y licencia Apache-2.0. Es relevante porque propone una alternativa a la recuperacion texto-imagen clasica: en lugar de preguntar "que imagen contiene esto", permite preguntar "que imagen contiene esto **en esta zona concreta**", lo que habilita busquedas con restricciones espaciales.

Se trata de un checkpoint de 20.000 pasos de entrenamiento, no del modelo final. El propio autor indica que, para uso en recuperacion, debe emplearse la version completa BBox-SigLIP (200.000 pasos); este checkpoint sirve como referencia en la comparativa de codificacion de consultas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SigLIP2 (vision transformer con patch embedding NaFlex) con codificadores separados de imagen y de consulta (texto + caja) |
| Parametros totales | 376.695.298 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (el texto se procesa con `padding="max_length"`; la comparativa menciona 64 y 128 posiciones de texto) |
| Tipos de cuantizacion | no disponible (solo pesos safetensors en el repositorio) |
| Idiomas soportados | no disponible (el entrenamiento y los ejemplos de la model card estan en ingles) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (libreria transformers, requiere `trust_remote_code=True`) |

## Arquitectura y entrenamiento

El modelo parte de `google/siglip2-base-patch16-naflex`, un codificador de vision-lenguaje SigLIP2 con patch embedding de 16x16 y procesamiento NaFlex (resolucion flexible por numero de parches, configurable con `max_num_patches`, por ejemplo 1024). Sobre esa base, Ki-Seki anade un codificador de cajas que combina la descripcion textual con una caja delimitadora expresada en milesimas de la anchura y altura de la imagen (`x1, y1, x2, y2`), y expone dos metodos de inferencia: `encode_queries` (texto + cajas) y `encode_images`.

El checkpoint corresponde a 20.000 pasos de entrenamiento, frente a los 200.000 del modelo de referencia BBox-SigLIP. La model card compara tres variantes de codificacion de consulta a 20.000 pasos: JSON unico de caja y descripcion con 128 posiciones de texto (nDCG@10 medio de 0,519), codificador de caja con 128 posiciones (0,529) y codificador de caja con 64 posiciones (0,534, que es la variante de este checkpoint). No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO.

## Capacidades

- Extraccion de caracteristicas de imagen (`image-feature-extraction`) y de consulta (texto + caja delimitadora).
- Recuperacion texto-imagen (text-to-image retrieval) y recuperacion de imagenes (image-retrieval).
- Recuperacion condicionada espacialmente: la consulta incluye una caja en coordenadas normalizadas (milesimas de ancho y alto de la imagen).
- Procesamiento de imagen con resolucion flexible mediante NaFlex (`max_num_patches` configurable).
- Puntuacion por similitud coseno entre embeddings de consulta y de imagen (`encode_queries(...) @ encode_images(...).T`).
- No se documentan capacidades de generacion de texto, razonamiento, codigo, matematicas, tool calling, agentes, vision generativa ni audio.

## Casos de uso

- Busqueda en catalogos visuales con restriccion espacial: localizar imagenes donde un objeto descrito aparezca en una zona concreta del encuadre (por ejemplo, "perro tumbado en la hierba" en la mitad inferior), usando la caja como filtro adicional a la descripcion textual.
- Recuperacion de recortes o regiones de interes: dado un texto y una caja, recuperar imagenes cuya region correspondiente coincide con la descripcion, util en anotacion asistida de datasets.
- Indexacion de archivos fotograficos: generar embeddings de imagen con `encode_images` y consultarlos con `encode_queries` para busquedas semanticas con pistas de posicion.
- Verificacion de coincidencia texto-region: puntuar si una descripcion y una caja concretas encajan con una imagen candidata, como paso de re-ranking en pipelines de recuperacion.
- Alimentar sistemas de deteccion abierta de vocabulario: usar las puntuaciones consulta-imagen como senal auxiliar para proponer regiones candidatas en imagenes.
- Referencia para experimentos de investigacion: el checkpoint de 20.000 pasos sirve como linea base reproducible en comparativas de codificacion de consultas (JSON frente a codificador de caja, 64 frente a 128 posiciones de texto).
- Filtrado de datasets de entrenamiento: descartar pares imagen-texto donde la region descrita no coincide con la zona indicada.

## Benchmarks y rendimiento

La model card publica una unica metrica: nDCG@10 medio sobre seis galerias, para tres variantes de codificacion de consulta a 20.000 pasos de entrenamiento.

| Variante (20.000 pasos) | Codificacion de consulta | Posiciones de texto | nDCG@10 medio |
|---|---|---:|---:|
| BBox-SigLIP-20k-json | Caja y descripcion como un unico JSON | 128 | 0,519 |
| BBox-SigLIP-20k-pos128 | Codificador de caja | 128 | 0,529 |
| BBox-SigLIP-20k | Codificador de caja | 64 | 0,534 |

No se han publicado en la informacion disponible resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, Recall@K, etc.) ni comparaciones con modelos externos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 376,7 millones de parametros, los pesos en fp32 ocupan aproximadamente 1,5 GB, en fp16/bf16 unos 0,75 GB y en int8 unos 0,38 GB, a lo que hay que sumar activaciones y memoria del procesador de imagen (dependiente de `max_num_patches`).
- GPU recomendadas: no disponibles en la informacion proporcionada; por tamano, el modelo cabe en GPU de consumo con al menos 4 GB de VRAM en fp16, aunque no se documentan pruebas.
- Cabe en GPU de consumo: si, por tamano de pesos; sin datos de latencia ni de memoria pico medidas.
- Opciones de despliegue: `transformers` con `AutoModel.from_pretrained(..., trust_remote_code=True)` y `AutoProcessor.from_pretrained(...)`, segun el ejemplo de la model card. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / posiciones de texto | nDCG@10 medio (6 galerias) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| BBox-SigLIP-20k (este) | 376.695.298 | 64 posiciones de texto | 0,534 | Apache-2.0 | Hugging Face (Ki-Seki) |
| BBox-SigLIP-20k-pos128 | no disponible | 128 posiciones de texto | 0,529 | Apache-2.0 (segun el autor) | Hugging Face (Ki-Seki) |
| BBox-SigLIP-20k-json | no disponible | 128 posiciones de texto | 0,519 | Apache-2.0 (segun el autor) | Hugging Face (Ki-Seki) |
| BBox-SigLIP (referencia, 200.000 pasos) | no disponible | no disponible | no disponible | Apache-2.0 (segun el autor) | Hugging Face (Ki-Seki) |
| google/siglip2-base-patch16-naflex | no disponible | no disponible | no disponible | no disponible en esta ficha | Hugging Face (Google) |

No se dispone de datos de benchmarks de los modelos comparables en la informacion proporcionada, por lo que la comparativa se limita a parametros, licencia y disponibilidad.

## Limitaciones y advertencias

- Es un checkpoint intermedio de 20.000 pasos: el autor recomienda explicitamente usar BBox-SigLIP (200.000 pasos) para tareas de recuperacion.
- Requiere `trust_remote_code=True`, lo que implica ejecutar codigo personalizado del autor; debe revisarse antes de desplegar en produccion.
- Las cajas se expresan en milesimas de la anchura y altura de la imagen (`x1, y1, x2, y2`); un formato incorrecto degrada silenciosamente las puntuaciones.
- No se documentan sesgos conocidos, tasas de alucinacion ni evaluaciones multilingues; los ejemplos de la model card estan en ingles.
- La licencia Apache-2.0 permite uso comercial, pero el modelo base (`google/siglip2-base-patch16-naflex`) tiene su propia licencia que debe verificarse por separado.
- No hay datos publicados de cuantizacion, latencia, throughput ni requisitos de hardware medidos.
- El numero de descargas (8) y de likes (0) indica un modelo muy reciente y poco validado por la comunidad.
- No se ha publicado informacion sobre el dataset de entrenamiento, por lo que no puede evaluarse la cobertura de dominios ni el riesgo de sobreajuste a las seis galerias de evaluacion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Ki-Seki/BBox-SigLIP-20k
- Modelo de referencia BBox-SigLIP: https://huggingface.co/Ki-Seki/BBox-SigLIP
- Variante JSON: https://huggingface.co/Ki-Seki/BBox-SigLIP-20k-json
- Variante con 128 posiciones de texto: https://huggingface.co/Ki-Seki/BBox-SigLIP-20k-pos128
- Codigo, entrenamiento y evaluacion: https://github.com/Ki-Seki/bbox-siglip
- Modelo base: https://huggingface.co/google/siglip2-base-patch16-naflex
