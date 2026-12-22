# Ki-Seki/GlyphPeel

## Resumen

GlyphPeel es un modelo de segmentación de texto a nivel de píxel desarrollado por Ki-Seki. Recibe una imagen y devuelve una máscara booleana de los trazos de texto presentes en ella, cubriendo tanto fotografías como documentos, carteles y diseños gráficos. El modelo está construido sobre la arquitectura BiRefNet-V2, afinada a partir del checkpoint ZhengPeng7/BiRefNet-V2-DIS5K, y cuenta con 312,4 millones de parámetros totales.

Su relevancia radica en que unifica la segmentación de texto en escena natural y en diseño gráfico en un único modelo, con soporte para escrituras latina, china, japonesa, coreana, árabe y devanagari. Según la model card, sobre ocho conjuntos de prueba (5.897 imágenes) promedia 82,0 fgIoU, por delante de todos los modelos open source evaluados por el autor y de Gemini Nano Banana 3 (77,6), con un tiempo de inferencia de 0,15 s por imagen. El procesamiento se realiza en ventanas de 1024 x 1024 a la resolución original de la imagen, de modo que el texto pequeño no se pierde por reescalado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BiRefNet-V2 (backbone derivado de DINOv3) |
| Parametros totales | 312.370.807 (aproximadamente 0,3B) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de vision, procesa ventanas de 1024 x 1024) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | Escrituras latina, china, japonesa, coreana, arabe y devanagari |
| Licencia | MIT para el codigo y pesos de BiRefNet-V2; el backbone procede de DINOv3 y queda bajo la DINOv3 License |
| Formato de pesos | safetensors |
| Pipeline | image-segmentation |
| Tamano del repositorio | 1,2 GB |
| Modelo base | ZhengPeng7/BiRefNet-V2-DIS5K |
| Libreria | transformers (custom_code) |

## Arquitectura y entrenamiento

GlyphPeel emplea la arquitectura BiRefNet-V2, un modelo de segmentación de imagen binaria de alta resolución cuyo backbone deriva de DINOv3. El modelo parte del checkpoint ZhengPeng7/BiRefNet-V2-DIS5K y se afina para la tarea específica de segmentación de texto a nivel de píxel. La inferencia se realiza por ventanas de 1024 x 1024 a la resolución nativa de la imagen, lo que preserva los trazos de texto de pequeño tamaño.

La model card no detalla el número de tokens de entrenamiento, la composición exacta del dataset ni si se emplearon técnicas de RLHF o DPO. El autor remite al repositorio de GitHub (github.com/Ki-Seki/glyphpeel) para el código, el entrenamiento y la evaluación. La evaluación se realizó sobre ocho conjuntos de prueba que suman 5.897 imágenes, con métricas de fgIoU, F-score y tasa de palabras no detectadas (word miss rate).

## Capacidades

- Segmentación de texto a nivel de píxel: devuelve una máscara binaria (H x W, True = texto) a partir de una imagen.
- Segmentación de texto en escena natural (scene text) y en diseño gráfico (carteles, documentos, logotipos).
- Soporte multiescritura: latina, china, japonesa, coreana, árabe y devanagari.
- Procesamiento a resolución nativa mediante ventanas de 1024 x 1024, sin pérdida de texto pequeño por reescalado.
- Inferencia rápida: 0,15 s por imagen según la model card.
- Uso mediante CLI (`python -m glyphpeel.infer`) y API de Python (`load_model`, `predict`).
- No se documentan capacidades de generación de texto, tool calling, agentes, visión general ni modo de razonamiento; es un modelo exclusivamente de segmentación.

## Casos de uso

- Digitalización de documentos: extraer la máscara de texto de escaneos y fotografías de documentos para aislar los trazos antes de aplicar OCR o de reconstruir el texto, evitando que el fondo interfiera en el reconocimiento.
- Limpieza y edición de carteles y diseños gráficos: obtener la máscara de texto de un cartel permite eliminar, sustituir o recolorear la tipografía sin afectar al resto de la composición.
- Preprocesado para pipelines de OCR en escena natural: la máscara de texto sirve como etapa previa para localizar y recortar regiones de texto en fotografías, mejorando la detección en imágenes con fondos complejos.
- Extracción de texto en logotipos y marcas: la evaluación en TextLogo3K (83,0 fgIoU) indica que el modelo es adecuado para segmentar tipografía integrada en logotipos y elementos de marca.
- Indexación y accesibilidad de imágenes: generar máscaras de texto en grandes volúmenes de imágenes para construir índices de contenido textual o para sistemas de descripción automática.
- Análisis de documentos multilingües: con soporte para seis sistemas de escritura, puede procesar documentos y carteles en árabe, devanagari, chino, japonés o coreano dentro de un mismo pipeline.
- Investigación en segmentación de texto: servir como modelo base o referencia para experimentos de segmentación de texto a nivel de píxel, dado que el código y la evaluación están publicados en GitHub.

## Benchmarks y rendimiento

Datos publicados en la model card (fgIoU, cuanto mayor mejor):

| Conjunto de prueba | GlyphPeel (0,3B) | GlyphPeel-Lite (35M) |
|---|---:|---:|
| Media fgIoU (8 conjuntos, 5.897 imagenes) | 82,0 | 78,9 |
| F-score | 88,4 | 86,4 |
| Word miss rate | 5,0% | 6,4% |
| HierText | 85,8 | 82,6 |
| WAS-R | 85,5 | 80,4 |
| TextLogo3K | 83,0 | 80,4 |
| ICDAR13 FST | 74,7 | 71,5 |
| COCO-TS | 61,1 | 58,8 |
| MLT-S | 83,4 | 83,1 |
| Crello | 93,9 | 90,4 |
| MLD-TS | 88,5 | 83,9 |

Comparativa citada en la model card: GlyphPeel obtiene 82,0 fgIoU de media frente a 77,6 de Gemini Nano Banana 3, y queda por delante de todos los modelos open source evaluados por el autor. El tiempo de inferencia indicado es de 0,15 s por imagen.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita. Con 312,4 millones de parámetros en precisión completa (fp32) los pesos ocupan aproximadamente 1,25 GB; en fp16/bf16, unos 0,6 GB. A ello hay que sumar la memoria de activaciones por ventana de 1024 x 1024, no cuantificada en la información disponible.
- GPU recomendadas: no disponibles. Por tamaño, el modelo es compatible con GPUs de consumo, aunque la información proporcionada no especifica modelos concretos (A100, H100, RTX 4090, etc.).
- Cabe en GPU de consumo: previsiblemente sí, dado el tamaño de 0,3B parámetros, aunque no se detallan modelos concretos.
- Opciones de despliegue: librería transformers (custom_code), paquete `glyphpeel` con CLI e inferencia en Python. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 0,15 s por imagen según la model card (hardware no especificado).

## Comparativa con modelos similares

| Modelo | Parametros | Media fgIoU | F-score | Word miss rate | Licencia |
|---|---:|---:|---:|---:|---|
| GlyphPeel | 0,3B | 82,0 | 88,4 | 5,0% | MIT (codigo/pesos BiRefNet-V2) + DINOv3 License (backbone) |
| GlyphPeel-Lite | 35M | 78,9 | 86,4 | 6,4% | no disponible en la informacion |
| Gemini Nano Banana 3 | no disponible | 77,6 | no disponible | no disponible | propietaria |

No se dispone de datos de otros modelos comparables en la información proporcionada. La model card indica que GlyphPeel supera a todos los modelos open source evaluados por el autor, pero no enumera cuáles ni sus resultados.

## Limitaciones y advertencias

- El rendimiento es notablemente inferior en COCO-TS (61,1 fgIoU) e ICDAR13 FST (74,7 fgIoU) frente al resto de conjuntos, lo que sugiere dificultades en escenas naturales complejas y en texto de escena con condiciones adversas.
- La model card no documenta sesgos conocidos, tasas de alucinación ni limitaciones específicas por idioma más allá de los sistemas de escritura soportados.
- Licencia dual: el código y los pesos de BiRefNet-V2 son MIT, pero el backbone deriva de DINOv3 y queda sujeto a la DINOv3 License (`LICENSE-DINOv3.md` en el repositorio). Es necesario revisar esa licencia antes de un uso comercial.
- No se especifican requisitos de hardware ni opciones de cuantización, por lo que el despliegue en producción requiere validación propia.
- El modelo es exclusivamente de segmentación: no genera texto ni realiza OCR; su salida es una máscara binaria.
- El número de descargas (51) y de likes (0) es bajo, lo que indica un modelo reciente y con poca validación comunitaria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Ki-Seki/GlyphPeel
- GlyphPeel-Lite: https://huggingface.co/Ki-Seki/GlyphPeel-Lite
- Repositorio GitHub (codigo, entrenamiento y evaluacion): https://github.com/Ki-Seki/glyphpeel
- Modelo base: https://huggingface.co/ZhengPeng7/BiRefNet-V2-DIS5K
