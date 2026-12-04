# AARecords/AAR-AnimeReID

## Resumen

AAR-AnimeReID es un modelo de extracción de características visuales (image feature extraction) especializado en re-identificación de personajes de anime y búsqueda inversa de imágenes. Lo desarrolla AAR (AARecords) y se construye mediante fine-tuning sobre `facebook/dinov2-with-registers-large` de Meta AI, un transformer de visión con 1.100 millones de parámetros y mecanismo de "registers" que mejora la calidad de los mapas de atención. El modelo genera embeddings de 1024 dimensiones optimizados para similitud coseno, pensados para recuperación de identidades en conjuntos abiertos (open-set).

El problema que resuelve es concreto: reconocer al mismo personaje de anime a través de ilustraciones oficiales, fanart, capturas de pantalla degradadas, cosplay y escenas multitudinarias, algo que los modelos de visión generalistas y los sistemas comerciales multimodales resuelven con tasas de acierto muy bajas. El autor reporta mejoras sustanciales frente a baselines comerciales y frente a DeepGHS CCIP en su propio benchmark.

La relevancia actual radica en su orientación a producción: el repositorio incluye pesos en safetensors y ONNX, soporte declarado para TensorRT en FP16 y FP8, y un pipeline de post-recuperación con re-ranking CSLS + LogSumExp. La licencia Apache 2.0 facilita su uso comercial, aunque el modelo solo distribuye pesos, no imágenes ni bases de datos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision Transformer (DINOv2 con registers), fine-tuned para metric learning |
| Parametros totales | Aproximadamente 1.100 millones (heredados de dinov2-with-registers-large) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de visión; resolución de entrada no especificada, típicamente 518 px en DINOv2-L) |
| Tipos de cuantizacion | FP16 y FP8 (vía TensorRT, según la model card); no se detallan otras |
| Idiomas soportados | No disponible (modelo de visión, sin procesamiento de texto) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors, ONNX (y TensorRT) |
| Dimension del embedding | 1024 |
| Metrica de similitud | Coseno |
| Modelo base | facebook/dinov2-with-registers-large |
| Tamano del repositorio | 3,1 GB |

## Arquitectura y entrenamiento

El modelo parte de DINOv2-with-registers-large, un Vision Transformer de Meta AI que incorpora tokens "register" para absorber artefactos de atención y producir representaciones más limpias. Sobre esa base, AAR aplica un fine-tuning de metric learning mediante un "Two-Stage Contrastive Curriculum" (currículo contrastivo en dos etapas). El entrenamiento cubre 89.824 personajes únicos de anime y aproximadamente 1,01 millones de vistas multi-dominio, combinando retratos oficiales, ilustraciones de Zerochan y fanart de Danbooru.

La innovación principal no está en la arquitectura sino en el pipeline de recuperación: el autor combina el embedding del modelo con recorte de perfil de cabeza (profile crop), re-ranking CSLS + LogSumExp y una galería multi-vista de 228.462 imágenes. La evaluación se realiza con aislamiento estricto de fuga de datos (zero-leakage), excluyendo los personajes de test del entrenamiento y de los objetivos de la galería, y enmascarando la imagen de consulta para evitar coincidencias triviales.

## Capacidades

- Extracción de embeddings visuales de 1024 dimensiones para recuperación por similitud coseno.
- Re-identificación de personajes de anime en conjuntos abiertos (open-set), incluyendo personajes no vistos en entrenamiento.
- Búsqueda inversa de imágenes (reverse image search) sobre galerías de gran escala.
- Robustez ante imágenes degradadas: recortes del 58-78 %, rotaciones de ±7 grados y compresión JPEG de calidad 65.
- Invariancia a pose, ángulo, expresión y vestimenta en consultas cross-pose.
- Manejo de escenas multi-personaje (2-3 o más personajes por imagen).
- Coincidencia entre fanart, ilustraciones oficiales, capturas web y fotografías de cosplay real.
- Exportación a ONNX y despliegue con TensorRT (FP16/FP8) para inferencia acelerada.
- No soporta tool calling, agentes ni procesamiento de texto: es exclusivamente un modelo de visión.

## Casos de uso

- Búsqueda inversa de personajes para plataformas de arte: indexar un catálogo de ilustraciones y permitir que el usuario suba una imagen para localizar al personaje y obras relacionadas, usando los embeddings de 1024 dimensiones y similitud coseno.
- Moderación y atribución en comunidades de fanart: detectar si una imagen subida corresponde a un personaje concreto y enlazarla a su ficha, apoyándose en la robustez frente a recortes y recompresión.
- Identificación en escenas de grupo: procesar fotogramas de episodios con varios personajes y recuperar cada identidad por separado, aprovechando las métricas Any@k y All@k del pipeline.
- Enriquecimiento de bases de datos de anime: etiquetar automáticamente imágenes de Danbooru o Zerochan con el personaje correspondiente mediante búsqueda en la galería vectorial.
- Detección de cosplay: emparejar una fotografía real de cosplay con el retrato oficial del personaje, un caso que el autor incluye explícitamente en sus pruebas de usuario.
- Sistemas de recomendación visual: construir un índice vectorial de personajes y sugerir contenido similar a partir de la identidad detectada, con re-ranking CSLS + LogSumExp para mejorar la precisión.
- Despliegue en producción con latencia baja: servir la extracción de embeddings mediante TensorRT en FP16/FP8 sobre GPU, con un throughput reportado de 228,5 imágenes por segundo en una NVIDIA L4.

## Benchmarks y rendimiento

Resultados reportados en la model card sobre la galería de producción de 228.462 imágenes y 89.824 personajes (pipeline completo con recorte de perfil y CSLS + LSE):

| Benchmark | Baseline comercial | AAR-AnimeReID (pipeline completo) |
|---|---|---|
| Consultas mixtas reales (10 imgs) | 30,0 % Hit@1 | 100,0 % Hit@1, MRR@10 = 1,0000 |
| Personajes no vistos (1.000) | 21,6 % Hit@1 | 77,90 % Hit@1 / 89,20 % @10, MRR 0,8171 |
| Fanart web OOD, no vistos (38) | 5,26 % Hit@1 | 73,68 % Hit@1 / 78,95 % @10 |
| Fanart web OOD, todos no entrenados (50) | 8,0 % Hit@1 | 62,00 % Hit@1 / 76,00 % @10 |
| Safebooru solo a gran escala (1.500) | No disponible | 60,67 % Hit@1 / 74,20 % @10 |
| Safebooru solo, subconjunto no visto (84) | No disponible | 72,62 % Hit@1 / 89,29 % @10 |
| Escenas multi-personaje (1.500) | No disponible | 51,53 % Any@1 / 20,93 % All@10 |
| Recortes degradados (300) | 60,33 % (MM) / 88,67 % (BoVW) | 97,33 % Hit@1 |
| Cross-pose (400 personajes) | 17,75 % Hit@1 | 79,25 % Hit@1 / 90,50 % @10 |
| Frente a DeepGHS CCIP (val3k, L4) | 59,3 % Hit@1, 75,5 img/s | 79,80 % Hit@1, 228,5 img/s |

Los resultados provienen exclusivamente del autor del modelo y no se han verificado de forma independiente.

## Requisitos de hardware

- VRAM estimada: alrededor de 2,2 GB en FP16 para los pesos (1.100 millones de parámetros); en FP32, unos 4,4 GB. El pico real depende del tamaño de lote y de la resolución de entrada.
- GPU recomendadas: NVIDIA L4 (usada en las pruebas del autor), A100, H100 para despliegues de alto throughput; RTX 4090 y RTX 3090 para inferencia en servidor de gama consumer.
- Cabe en GPU consumer: sí, en tarjetas con 8 GB o más de VRAM en FP16 (RTX 3060 Ti, RTX 4060 Ti, RTX 3070 y superiores).
- Opciones de despliegue: TensorRT (FP16/FP8, recomendado por el autor), ONNX Runtime, transformers con PyTorch, y servidores de embeddings vectoriales propios.
- Latencia y throughput: 228,5 imágenes por segundo en NVIDIA L4 según el autor, unas 3 veces más rápido que DeepGHS CCIP en el mismo hardware.

## Comparativa con modelos similares

| Modelo | Parametros | Tipo | Hit@1 (val3k) | Licencia |
|---|---|---|---|---|
| AAR-AnimeReID | ~1.100 M | ViT + metric learning | 79,80 % | Apache 2.0 |
| DeepGHS CCIP | No disponible | Modelo especializado en personajes de anime | 59,3 % | No disponible |
| facebook/dinov2-with-registers-large | ~1.100 M | ViT generalista | Inferior al fine-tuned (sin cifra concreta en la card) | Apache 2.0 |
| Baselines comerciales multimodales | No disponible | Modelos propietarios | 5-60 % según suite | Propietaria |

La comparación se limita a los datos publicados por el autor; no se dispone de evaluaciones independientes de CCIP ni de los baselines comerciales en las mismas condiciones.

## Limitaciones y advertencias

- Todos los benchmarks proceden del autor del modelo; no hay validación independiente y las suites son pequeñas en algunos casos (10, 38 o 50 imágenes), lo que reduce la significancia estadística.
- El modelo está especializado en personajes de anime; su rendimiento en dominios visuales ajenos (fotografía general, documentos, productos) no está documentado.
- Riesgo de falsos positivos en personajes visualmente similares o con diseños derivados; el pipeline mitiga parte del problema con re-ranking, pero no lo elimina.
- El rendimiento en escenas multi-personaje es notablemente inferior (51,53 % Any@1, 20,93 % All@10), por lo que no es adecuado para conteo o identificación exhaustiva de grupos.
- No procesa texto ni lenguaje natural: no admite tool calling, agentes ni instrucciones en lenguaje natural.
- La licencia Apache 2.0 permite uso comercial de los pesos, pero el autor no redistribuye imágenes ni bases de datos; el usuario debe verificar los derechos de las imágenes que indexe.
- El repositorio no incluye información sobre sesgos demográficos ni sobre el tratamiento de personajes ambiguos o de género no determinado.
- La fecha de creación del repositorio (2026) y la ausencia de descargas y likes en el momento de la consulta sugieren una adopción aún muy limitada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/AARecords/AAR-AnimeReID
- Modelo base: https://huggingface.co/facebook/dinov2-with-registers-large
- Paper de referencia citado (arXiv:2309.16588): https://arxiv.org/abs/2309.16588
