# neavo/LGTextMask-20261227-ONNX

## Resumen

LGTextMask-20261227-ONNX es un modelo ligero de segmentación de máscaras de texto en tres canales, desarrollado por el usuario neavo y publicado en formato ONNX FP32 para su ejecución en CPU. Está orientado a la traducción de cómics, mangas, ilustraciones CG de doujinshi, webtoons y elementos de interfaz de videojuegos: a partir de un recuadro de detección de texto aportado por un modelo OCR externo, produce de forma simultánea tres mapas de probabilidad a nivel de píxel (máscara de borrado completa, núcleo de glifo puro y contorno principal sólido).

El modelo emplea una arquitectura encoder-decoder con un backbone MobileNetV3-Large de cinco niveles y un decodificador con Detail-Skip 1/1, con 2.901 millones de parámetros y un peso de solo 11,07 MB. La inferencia se ejecuta íntegramente en CPU con latencias de entre 6 y 29 ms por recorte, lo que lo hace viable en pipelines de traducción automática de imágenes sin necesidad de GPU.

Su relevancia radica en sustituir los enfoques clásicos de máscara binaria más heurísticas de extracción de color por una salida ortogonal de tres canales que permite, en una sola pasada, tanto el borrado limpio del texto como la extracción de color de relleno y de contorno para la recompaginación tipográfica posterior.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder-decoder convolucional: MobileNetV3-Large de 5 niveles + decodificador con Detail-Skip 1/1, BatchNorm2d plegada estáticamente, Sigmoid embebida |
| Parametros totales | 2,901 M (2.901.000 aproximadamente) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de visión); entrada `float32 [1, 4, H, W]` con H y W múltiplos de 32 |
| Tipos de cuantizacion | FP32 (ONNX, opset 17); no se documentan variantes cuantizadas |
| Idiomas soportados | zh, ja, en, ko |
| Licencia | No disponible |
| Formato de pesos | ONNX (fichero único `model.onnx`, sin datos externos) |

## Arquitectura y entrenamiento

El modelo es una red convolucional de segmentación con backbone MobileNetV3-Large estructurado en cinco niveles de codificación y un decodificador con conexiones Detail-Skip 1/1 que preserva detalle fino de 1 píxel. El grafo ONNX tiene las capas `BatchNorm2d` plegadas estáticamente y la función `Sigmoid` integrada, de modo que la salida `mask` es directamente un tensor `float32 [1, 3, H, W]` con valores en `[0.0, 1.0]`. La entrada combina tres canales RGB normalizados a `[0.0, 1.0]` y un cuarto canal binario con la caja de detección de texto como prompt.

Los datos de entrenamiento descritos en la model card combinan 2.249 imágenes de fondo limpio sin texto sobre las que se sintetizaron de forma exacta las tres máscaras, más 5.500 páginas de cómic real, incluyendo versiones traducidas a chino simplificado y tradicional, cómic comercial a color y onomatopeyas dibujadas a mano. La cobertura incluye casos difíciles como texto blanco con contorno de color, texto oscuro con contorno blanco grueso, contornos triples al estilo japonés (núcleo negro, borde blanco grueso y marco negro fino), tramas de impresión sobre texto en blanco y negro, onomatopeyas caligráficas de gran tamaño, furigana densa y elementos de UI con texto gris de bajo contraste, degradados metálicos y glifos de 1 píxel. No se documenta el uso de RLHF ni DPO, ni el número total de tokens, al no tratarse de un modelo de lenguaje.

## Capacidades

- Segmentación de texto en tres canales ortogonales: `erase` (máscara completa de borrado), `core` (núcleo de glifo puro) y `stroke` (contorno sólido principal), en una única pasada.
- Generación de máscaras de borrado listas para inpainting, con cierre automático de huecos de hasta 192 píxeles en el núcleo del glifo.
- Extracción de color de texto y de contorno para recompaginación tipográfica, con umbrales recomendados de confianza (0,72 / 0,55 / 0,35 para el núcleo; 0,55 para el contorno) y criterio de diferencia de color ΔE ≥ 24.
- Funcionamiento en CPU pura con latencias de milisegundos, sin necesidad de GPU.
- Cobertura multilingüe de texto en chino, japonés, inglés y coreano (los idiomas en los que aparece el texto de las imágenes procesadas, no del modelo en sí).
- Capacidad de operar sobre recortes locales con una máscara de prompt binaria de cajas de detección o polígonos manuales.
- No incluye detección de texto autónoma ni reparación de fondo; depende de un detector OCR aguas arriba y de un modelo de inpainting aguas abajo.

## Casos de uso

- Pipeline de traducción automática de manga: el modelo recibe los recortes de las burbujas detectadas por un OCR y produce la máscara `erase` que se envía a un modelo de inpainting como LaMa para eliminar el texto original antes de superponer la traducción.
- Recompaginación con tipografía coherente: usando los canales `core` y `stroke` se extraen los colores del texto original y del contorno para reproducir el estilo visual en el texto traducido, manteniendo la estética del cómic comercial.
- Limpieza de ilustraciones CG de doujinshi con texto superpuesto: el canal `erase` cierra automáticamente los huecos de hasta 192 píxeles, lo que permite eliminar rótulos complejos antes de un reescalado o reutilización de la ilustración.
- Procesado de webtoons de formato vertical: la estrategia de reescalado con presupuesto de píxeles (768 × 768) y límite de lado mayor (1280) conserva la nitidez de contornos de 1-2 píxeles en tiradas largas y estrechas.
- Limpieza de elementos de interfaz de videojuegos para localización: el modelo maneja texto gris de bajo contraste, degradados metálicos y glifos de 1 píxel, y para PNG transparentes se recomienda componer sobre fondo gris de valor 20 (texto claro) o 240 (texto oscuro) antes de la inferencia.
- Extracción de цвет de contorno en onomatopeyas dibujadas a mano: el canal `stroke` distingue contornos reales de sombras suaves o brillos exteriores, lo que permite reconstruir el estilo de las SFX tras la traducción.
- Automatización de localización de cómic en producción editorial: al ejecutarse en CPU con latencias de 5-10 ms por zona, puede integrarse en procesos por lotes sobre miles de páginas sin coste de GPU.

## Benchmarks y rendimiento

Resultados de velocidad e inferencia en CPU con 4 hilos (ONNX Runtime):

| Input | Error absoluto máximo PyTorch vs ONNX | Tiempo mediano |
|---|---|---|
| 128 × 256 | 6,56e-6 | 5,96 ms |
| 256 × 256 | 1,16e-5 | 8,40 ms |
| 192 × 512 | 1,20e-5 | 14,87 ms |
| 256 × 768 | 1,21e-5 | 29,12 ms |
| 192 × 1024 | 8,43e-6 | 28,67 ms |

Latencia media por zona en 147 imágenes reales (CPU pura): UI de videojuego 5,6 ms, manga convencional 7,8 ms, manga comercial/localizado 7,1 ms y categorías cruzadas 10,6 ms.

Evaluación de extremo a extremo en cuatro dominios (180 imágenes con verdad de referencia, 409 grupos de texto independientes, inpainting con `lama-manga` original):

| Dominio | LPIPS de borrado (techo oracle) | ΔE del núcleo (mediana / p90) | Detección de contorno Rec / FPR | ΔE del contorno (mediana / p90) |
|---|---|---|---|---|
| Cómic a color / CG | 0,0490 (0,0431) | 0,00 / 0,00 | 93,3 % / 1,7 % | 0,00 / 0,00 |
| Manga blanco y negro | 0,0402 (0,0362) | 0,00 / 0,00 | 97,4 % / 3,3 % | 0,00 / 0,00 |
| UI de juego de alta fidelidad | 0,0455 (0,0383) | 0,00 / 1,44 | 65,9 % / 1,8 % | 0,00 / 6,76 |
| UI de juego con efectos intensos | 0,0669 (0,0605) | 0,00 / 6,32 | 92,5 % / 41,4 % | 0,00 / 1,78 |

Agregado de los cuatro dominios: ΔE mediano del núcleo 0,00 (p90 = 0,75) y ΔE mediano del contorno 0,00. En 25 páginas reales de manga en blanco y negro, la cromaticidad máxima p99 tras el borrado fue de 1,0 (sin falsos puntos de color). En 45 páginas reales en blanco y negro, la tasa de falsos positivos de contorno en burbujas blancas fue del 6,0 %.

## Requisitos de hardware

- VRAM: no aplica; el modelo está diseñado para inferencia en CPU con 11,07 MB de pesos FP32 en memoria.
- GPU: no requiere GPU; es compatible con cualquier CPU moderna. No se publican datos de rendimiento en GPU.
- Cabe en cualquier equipo, incluido hardware de consumo y servidores sin aceleración.
- Opciones de despliegue: ONNX Runtime (recomendado con `intra_op_num_threads=4`, `allow_spinning=0` y `set_denormal_as_zero=1`). No se documentan despliegues con vLLM, llama.cpp, Ollama ni TGI, al no ser un modelo de lenguaje.
- Latencia: 5,6-10,6 ms por zona en CPU pura en imágenes reales; throughput escalable linealmente con número de hilos y número de núcleos disponibles.

## Comparativa con modelos similares

No se dispone de comparativas publicadas frente a otros modelos de segmentación de texto en cómic o UI en la información proporcionada. El modelo es una alternativa ligera a enfoques clásicos de máscara binaria más heurísticas de extracción de color (que no son modelos entrenados comparables en parámetros). Como referencias de la misma tarea:

| Aspecto | LGTextMask-20261227-ONNX | Detección + umbralización clásica | Modelos de inpainting (LaMa, lama-manga) |
|---|---|---|---|
| Parámetros | 2,901 M | No aplica | No disponible |
| Contexto / entrada | `[1, 4, H, W]` con H, W múltiplos de 32 | Depende del pipeline | No disponible |
| Rendimiento | LPIPS 0,040-0,067 según dominio | No disponible | Se usa como etapa posterior |
| Licencia | No disponible | Variable | No disponible |
| Disponibilidad | ONNX en Hugging Face | Variable | Variable |

## Limitaciones y advertencias

- Requiere obligatoriamente un prompt en el cuarto canal (caja de detección o polígono manual); no funciona como detector de texto a página completa sin esa indicación.
- No realiza reparación de fondo: solo produce la máscara de borrado. El inpainting posterior debe delegarse a otro modelo (LaMa o equivalente).
- En imágenes con canal alfa (PNG transparentes) conviene componer sobre fondo gris de valor 20 (texto claro) o 240 (texto oscuro) antes de inferir.
- El canal de contorno se degrada considerablemente en UI con efectos intensos: FPR del 41,4 % y ΔE p90 de 6,32 en ese dominio.
- La detección de contorno en UI de alta fidelidad cae al 65,9 % de recall, sustancialmente por debajo del 93-97 % de cómic y manga.
- No se documentan sesgos ni evaluaciones fuera de los dominios de cómic, manga y UI cubiertos.
- La licencia no está indicada en la información disponible, por lo que no puede confirmarse la habilitación para uso comercial.
- El modelo está entrenado para texto en zh, ja, en y ko; no se documenta su comportamiento con alfabetos adicionales.
- Al ser un modelo recién publicado (0 descargas y 0 likes en el momento de la ficha), no existe validación comunitaria independiente de sus métricas.

## Enlaces

- [Hugging Face: neavo/LGTextMask-20261227-ONNX](https://huggingface.co/neavo/LGTextMask-20261227-ONNX)
- No se han encontrado en la información proporcionada otros enlaces (papers, blogs, repositorios o demos) adicionales.
