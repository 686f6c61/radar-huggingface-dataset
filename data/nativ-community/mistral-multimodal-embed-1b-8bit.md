# nativ-community/Mistral-Multimodal-Embed-1B-8bit

## Resumen

Mistral-Multimodal-Embed-1B-8bit es una conversion cuantizada a 8 bits del modelo Mistral-Multimodal-Embed-1B (tambien conocido como Clipstral) desarrollado por Mistral AI. Se trata de un encoder multimodal que proyecta texto, imagenes y video en un espacio compartido de 1.024 dimensiones, lo que permite calcular similitudes coseno entre modalidades para tareas de recuperacion (retrieval). No genera texto: su proposito es producir embeddings normalizados en FP32.

La version aqui descrita la publica nativ-community como port nativo a MLX, el framework de Apple para silicio propio. Incorpora 1.241.620.225 parametros (aproximadamente 1,24 mil millones) y emplea cuantizacion afin de 8 bits con tamano de grupo 64, lo que reduce el peso de los pesos a 1,751 GB. Solo se cuantizan la tabla de embeddings de texto y las capas lineales del transformer de texto; las dos torres visuales, las normalizaciones y las proyecciones finales permanecen en BF16.

Su relevancia radica en que ofrece un encoder multimodal de referencia ejecutable en Apple silicon sin PyTorch ni codigo remoto, con verificacion numerica documentada frente al checkpoint original. Es util para equipos que construyen sistemas de busqueda semantica, recuperacion imagen-texto o text-to-video sobre hardware Apple.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder multimodal contrastivo (transformer de texto + torres visuales + encoder temporal de 4 capas con 3D RoPE) |
| Parametros totales | 1.241.620.225 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 8-bit affine, group size 64 (solo texto); torres visuales y proyecciones en BF16 |
| Idiomas soportados | multilingue (validado en ingles, frances, polaco y chino; lista completa no disponible) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), 1,751 GB |
| Dimension del embedding | 1.024 |
| Libreria | mlx-vlm |
| Modelo base | mistralai/Mistral-Multimodal-Embed-1B |
| Pipeline | feature-extraction |

## Arquitectura y entrenamiento

El modelo base es un encoder contrastivo que combina un transformer de texto con dos torres visuales (imagen y video) y un encoder temporal aprendido de 4 capas con 3D RoPE para secuencias de fotogramas. Las tres modalidades se proyectan a un espacio comun de 1.024 dimensiones donde se calculan similitudes coseno. El pooling de texto utiliza el primer token EOS, por lo que es necesario conservar los tokens BOS/EOS del tokenizer. Las imagenes se procesan preservando la relacion de aspecto, redimensionando el lado largo a 448 pixeles y redondeando cada dimension a un multiplo de 28; el video se decodifica en 16 fotogramas equiespaciados a 224 pixeles.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO en la informacion proporcionada. La conversion a MLX se realizo directamente desde el checkpoint BF16 original mediante `mlx_vlm convert`, sin recuantizar desde otro cuantizado. Se verificaron 319 tensores sin cuantizar para comprobar valores y dtypes exactos tras el mapeo de layout de convoluciones, y se validaron los shards de pesos, la cobertura del indice y las tres modalidades.

## Capacidades

- Generacion de embeddings de texto en un espacio de 1.024 dimensiones.
- Generacion de embeddings de imagen con procesamiento de resolucion variable sin padding ni atencion cruzada entre imagenes.
- Generacion de embeddings de video mediante encoder temporal de 4 capas con 3D RoPE sobre 16 fotogramas.
- Recuperacion imagen-texto (image-text-retrieval) y texto-video (text-to-video-retrieval).
- Similitud coseno entre modalidades en espacio compartido.
- Soporte multilingue (validado en ingles, frances, polaco y chino).
- API Python con soporte de video; endpoint `/v1/embeddings` para peticiones de texto e imagen.
- Proyecciones de texto sin normalizar disponibles mediante `get_text_features(..., normalize=False)`.
- No soporta generacion de texto, tool calling ni razonamiento multi-paso.

## Casos de uso

- Busqueda semantica multilingue: indexar documentos en varios idiomas y recuperar por similitud coseno en el espacio de 1.024 dimensiones, aprovechando el soporte validado en ingles, frances, polaco y chino.
- Recuperacion imagen-texto en catalogos: generar embeddings de imagenes de producto y de consultas textuales para un motor de busqueda visual en hardware Apple.
- Recuperacion texto-video: indexar clips de 16 fotogramas y recuperar por descripcion textual, util para archivos audiovisuales o plataformas de contenido.
- Sistemas de recomendacion por contenido: calcular similitud entre items multimodales (imagenes, videos, descripciones) para sugerir contenido relacionado.
- Moderacion y deduplicacion de contenido visual: comparar embeddings de imagenes o videos para detectar duplicados o contenido similar a gran escala.
- Prototipado en Apple silicon: ejecutar el encoder en Mac con MLX sin PyTorch ni codigo remoto, lo que simplifica entornos de desarrollo y despliegues locales.
- Clasificacion zero-shot por similitud: comparar embeddings de imagenes con embeddings de etiquetas textuales para categorizar sin entrenamiento adicional.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de recuperacion en la informacion disponible. La model card documenta unicamente verificaciones numericas y de humo frente al checkpoint original:

| Metrica | Resultado |
|---|---|
| Acuerdo minimo de coseno en texto (vs. referencia FP32) | 0,999594 |
| Acuerdo minimo de coseno en imagen | 0,996366 |
| Acuerdo minimo de coseno en video | 0,999348 |
| Error absoluto en modelos FP32 de CPU | dentro de 1,8e-7 |
| Ejemplos de recuperacion en ingles con candidato correcto | 3 de 3 |

Estas cifras son comprobaciones de fidelidad numerica, no puntuaciones de retrieval ni validacion de textos largos, videos largos o alta resolucion.

## Requisitos de hardware

- VRAM/unified memory estimada: los pesos ocupan 1,751 GB en 8 bits; con overhead de activaciones y procesamiento de imagen/video se recomienda al menos 4-6 GB de memoria unificada.
- Hardware objetivo: Apple silicon con MLX (probado con MLX 0.32.5 y Transformers 5.23.0).
- Cabe en GPU de consumo Apple (serie M1 en adelante con memoria suficiente); no se documenta soporte CUDA ni ROCm para esta conversion.
- Despliegue: MLX-VLM instalado desde el commit validado `87d5492e4711c2db754aa70dc11b05500a3487fb`; endpoint `/v1/embeddings` para texto e imagen.
- No requiere PyTorch ni codigo remoto (`trust_remote_code=False`).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidades | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Mistral-Multimodal-Embed-1B-8bit (esta ficha) | 1,24 B | no disponible | texto, imagen, video | Apache 2.0 | MLX (Apple silicon) |
| mistralai/Mistral-Multimodal-Embed-1B | 1,24 B | no disponible | texto, imagen, video | Apache 2.0 | BF16 original (Hugging Face) |
| Otros encoders multimodales de ~1B | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa con alternativas de la misma categoria no esta disponible en la informacion proporcionada. La diferencia principal frente al modelo base es la cuantizacion a 8 bits y el soporte nativo MLX.

## Limitaciones y advertencias

- Solo produce embeddings; no genera texto ni soporta razonamiento, tool calling o agentes.
- La cuantizacion a 8 bits del texto puede alterar rankings en conjuntos de candidatos grandes; se recomienda comparar calidad en datos propios de retrieval.
- Las verificaciones documentadas no validan textos largos, videos largos ni alta resolucion.
- La longitud de contexto no esta especificada; el pooling usa el primer EOS y requiere conservar BOS/EOS.
- La lista completa de idiomas soportados no esta disponible; solo se validaron cuatro idiomas.
- Restringido a Apple silicon con MLX; no hay soporte documentado para CUDA u otras plataformas en esta conversion.
- Requiere instalar MLX-VLM desde un commit concreto del repositorio fuente, no desde PyPI.
- Riesgo de sesgos heredado del modelo base y de los datos de entrenamiento originales, no documentado en la informacion disponible.
- Licencia Apache 2.0 permite uso comercial, pero se debe mantener la atribucion a Mistral AI y a nativ-community.

## Enlaces

- Hugging Face: https://huggingface.co/nativ-community/Mistral-Multimodal-Embed-1B-8bit
- Modelo base: https://huggingface.co/mistralai/Mistral-Multimodal-Embed-1B
- Revision fuente: https://huggingface.co/mistralai/Mistral-Multimodal-Embed-1B/tree/4d0e936674cff0439f1727058fcf98fc15066090
- Implementacion de referencia: https://github.com/mistralai/mistral-multimodal-embed
- Commit de conversion: https://github.com/Neywa-Labs/mlx-vlm/commit/26c376dd9691128e080f9cc77c6154ec2a069ab0
- Instalacion validada: https://github.com/Neywa-Labs/mlx-vlm.git (commit 87d5492e4711c2db754aa70dc11b05500a3487fb)
