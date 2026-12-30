# fastforks/sam3

## Resumen

SAM 3 (Segment Anything Model 3) es un modelo de segmentación promptable desarrollado por Meta que, a diferencia de las versiones anteriores centradas en puntos y cajas, incorpora prompts de texto y cajas de ejemplo positivas y negativas para segmentar instancias coincidentes en una imagen. La arquitectura combina un vision transformer, una pirámide de características, un codificador de texto CLIP, un codificador de geometría, un encoder y decoder DETR con token de presencia, y un decoder de máscaras. Devuelve cajas, puntuaciones y máscaras.

La variante SAM 3.1 añade seguimiento de vídeo con agrupación de hasta 16 objetos promptados por banco de memoria, el método `concept_video` para rastrear coincidencias de texto y detectar instancias nuevas que entran en escena, y `get_video_embeddings` para reutilizar el codificador de imagen entre prompts sobre el mismo clip.

El repositorio `fastforks/sam3` es una model card de integración, no un alojamiento de pesos: fastforks descarga los pesos originales de Meta, los valida contra hashes SHA-256 y ofrece backends `portable` y `kernels` con aceleración de hasta 3x respecto a la implementación original en PyTorch fp32. El modelo es relevante porque unifica segmentación por texto, cajas, puntos y máscaras con seguimiento de vídeo en una sola pila de modelos, algo que antes requería combinar detectores y segmentadores separados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision transformer + pirámide de características + codificador de texto CLIP + codificador de geometría + encoder/decoder DETR con token de presencia + decoder de máscaras |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (entrada de imagen redimensionada a 1008x1008; admite cualquier H x W >= 1) |
| Tipos de cuantizacion | fp16 (backend portable); fp32 en implementación original; se menciona TensorRT en fp16; no se detallan otros formatos |
| Idiomas soportados | no disponible (prompts de texto vía codificador CLIP) |
| Licencia | SAM License (LicenseRef-SAM-License) para los pesos; código del repositorio con LicenseRef-SAM-License AND Apache-2.0 |
| Formato de pesos | safetensors (variante `sam3`); PyTorch `.pt` (`sam3.1_multiplex.pt` para `sam3.1`); ficheros auxiliares `vocab.json` y `merges.txt` |

## Arquitectura y entrenamiento

SAM 3 segmenta instancias coincidentes con un prompt de texto o con cajas de ejemplo positivas y negativas, devolviendo cajas, puntuaciones y máscaras. Para prompts de punto o máscara previa se comporta como SAM 2, segmentando el objeto seleccionado. La pila incluye un vision transformer que genera características, una pirámide de características multi-escala, un codificador de texto CLIP para prompts textuales, un codificador de geometría para puntos y cajas, un encoder y decoder DETR con token de presencia (que indica si el concepto solicitado está presente en la imagen) y un decoder de máscaras que produce las máscaras finales.

En vídeo, la variante `sam3.1` agrupa hasta 16 objetos promptados por banco de memoria y expone `concept_video`, que rastrea coincidencias de texto a lo largo del clip y detecta nuevas instancias que aparecen en fotogramas posteriores. El método `get_video_embeddings` permite calcular una vez las representaciones del clip y reutilizarlas entre prompts. El método `module()` exporta el codificador de imagen para su uso portátil. En MLX, SAM 3 soporta prompts de texto y caja, además de seguimiento de vídeo.

Los datos de entrenamiento provienen del motor de datos SA-Co (anotaciones de imagen y vídeo) junto con conjuntos públicos e internos, según el paper; no se distribuyen como un único dataset. No se detalla en la información disponible si hubo fases de RLHF o DPO, ni el número exacto de tokens o imágenes vistas.

## Capacidades

- Segmentación de imagen con prompt de texto: identificando instancias del concepto solicitado en la imagen.
- Segmentación con cajas de ejemplo positivas y negativas.
- Segmentación con puntos o con una máscara previa, al estilo de SAM 2.
- Salida conjunta de cajas, puntuaciones, máscaras (`masks`, `pred_masks`) y puntuaciones de calidad (`scores`, `iou_scores`).
- Seguimiento de objetos en vídeo a partir de prompts (puntos, cajas o máscaras) aplicados en el primer fotograma (`video` en PyTorch).
- Seguimiento de conceptos por texto en vídeo y detección de instancias nuevas con `concept_video` (SAM 3.1).
- Agrupación de hasta 16 objetos promptados por banco de memoria en SAM 3.1.
- Reutilización de embeddings de vídeo entre prompts mediante `get_video_embeddings`.
- Soporte en MLX de prompts de texto, caja y seguimiento de vídeo.
- No es un modelo generativo de texto: no produce lenguaje natural, código ni razonamiento textual.

## Casos de uso

- Anotación automática de datasets de segmentación: dada una imagen y un prompt de texto como "coche" o "árbol", SAM 3 devuelve máscaras y cajas listas para revisión, reduciendo el coste de etiquetado manual en pipelines de datos.
- Edición de imágenes y vídeo asistida por texto: un editor puede seleccionar objetos mediante un prompt textual y aplicar operaciones de recorte, relleno o sustitución sin dibujar máscaras manuales.
- Seguimiento de objetos en vídeo de vigilancia o vídeo industrial: `video` en SAM 3.1 permite seguir hasta 16 objetos promptados en el primer fotograma usando bancos de memoria, útil para conteo y monitorización.
- Búsqueda visual por concepto en archivos de vídeo: `concept_video` rastrea coincidencias de texto y detecta nuevas instancias que aparecen en fotogramas posteriores, permitiendo indexar clips por conceptos como "persona con casco" sin detector específico.
- Segmentación interactiva en aplicaciones de diseño y anotación: con prompts de punto o máscara previa, el modelo replica el comportamiento de SAM 2 para refinado iterativo en interfaces de anotación.
- Análisis de imagen médica o científica como capa de segmentación de instancias: la salida de máscaras con puntuaciones de calidad permite filtrar resultados por umbral de IoU en pipelines posteriores.
- Integración en producción con backends acelerados: el backend `kernels` ofrece 86,1-86,2 ms por prompt a 1024x1024, adecuado para servicios de segmentación bajo demanda con latencia controlada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks (MMLU, HumanEval, GSM8K u otros de la categoría) en la información disponible. Sí se publican mediciones de latencia y memoria propias del repositorio:

| Modelo | Entrada | Tiempo original fp32 | Original fp16 | Portable | Kernels | Aceleración kernels vs original |
|---|---|---|---|---|---|---|
| `sam3` | 1024x1024 | 695 ms | 254 ms | 160 ms | 86,2 ms | 2,9x |
| `sam3.1` | 1024x1024 | 699 ms | 259 ms | 159 ms | 86,1 ms | 3,0x |

Memoria pico a 1024x1024 (MiB, asignada / reservada): original `sam3` 2052/2124, portable 1815/1864, kernels 1952/2046; original `sam3.1` 1998/2106, portable 1815/1864, kernels 1952/2046.

Carga y primera llamada: `sam3` carga en 1,35 s (original), 1,22 s (portable), 1,41 s (kernels), con primera llamada de 0,26/0,29/0,21 s; `sam3.1` carga en 2,09/1,14/1,44 s y primera llamada en 0,26/0,23/0,24 s.

Con `torch.compile` y TensorRT: `sam3` tarda 167 ms con compile y 89,5 ms con TensorRT (solo codificador de imagen); `sam3.1` tarda 158 ms y 90,2 ms. Los tiempos de preparación son 66,6 s (compile) y 54,2 s (ONNX + engine) para `sam3`, y 39,1 s y 119 s para `sam3.1`.

## Requisitos de hardware

- Memoria pico en inferencia a 1024x1024: aproximadamente 1,8-2,1 GiB (portable, fp16) y en torno a 2,0 GiB con el backend `kernels`, según las mediciones del repositorio.
- Probado en una RTX 5060 Ti de 16 GB con imágenes de hasta 1080x1920: `sam3` con 1,9 GiB asignados y 2,1 reservados; `sam3.1` con 1,8 GiB asignados y 2,0 reservados.
- Con TensorRT (fp16) el pico ronda 2,9 GiB para `sam3` y 1,1 GiB para `sam3.1`, incluyendo motor y tensores de PyTorch.
- Cabe con holgura en GPU consumer de 8-16 GB; no se publican mediciones para GPUs de menor VRAM ni para modelos A100 o H100.
- Backends de ejecución: `portable` (PyTorch) y `kernels`; además se documentan `torch.compile` y exportación a ONNX con TensorRT.
- El método `module()` permite exportar el codificador de imagen para despliegues portátiles.
- Latencia por prompt a 1024x1024: 160 ms (portable) y 86 ms (kernels); a 480x640, 720x1280 y 1080x1920 el backend portable se mantiene en 179,8-182,6 ms, y `kernels` baja a 116,3 ms a 480x640.
- Throughput no disponible.

## Comparativa con modelos similares

| Modelo | Tipo de prompt | Seguimiento de vídeo | Contexto / entrada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SAM 3 (`sam3`) | Texto, cajas pos/neg, puntos, máscara | Sí (prompts en primer fotograma) | Imagen redimensionada a 1008x1008 | SAM License | Pesos gated en `facebook/sam3`; integración en fastforks |
| SAM 3.1 (`sam3.1`) | Texto, cajas pos/neg, puntos, máscara | Sí, con `concept_video` y hasta 16 objetos por banco de memoria | Imagen redimensionada a 1008x1008 | SAM License | Pesos gated en `facebook/sam3.1` |
| SAM 2 | Puntos, cajas, máscara | Sí | No disponible en esta ficha | SAM License | no disponible |
| Detectores + segmentadores separados | Cajas o texto (en el detector) | Requiere pila adicional | Depende de cada modelo | Diversas | no disponible |

No se dispone de datos de parámetros ni de benchmarks comparativos frente a SAM 2 u otras alternativas en la información proporcionada.

## Limitaciones y advertencias

- Sesgos del modelo: no disponibles en la documentación. El contenido de los prompts de texto CLIP condiciona qué instancias se recuperan, por lo que conviene validar el comportamiento con vocabulario específico del dominio.
- Riesgo de alucinación de máscaras: el token de presencia indica si el concepto está en la imagen, pero conviene filtrar por `iou_scores` y `scores` antes de usar las máscaras en producción.
- Direcciones de arte: la resolución interna es fija a 1008x1008 tras redimensionar, con lo que objetos muy pequeños en imágenes grandes pueden perderse.
- Restricciones de licencia: los pesos usan la SAM License de Meta (19 de noviembre de 2025), no Apache-2.0; el código del repositorio se distribuye como LicenseRef-SAM-License AND Apache-2.0. El propio repositorio advierte de que es un paquete de uso en investigación y recomienda revisar la licencia antes de cualquier otro uso. El uso comercial aparece marcado como "yes" en la tabla de variantes, pero las condiciones concretas de la SAM License no se han verificado en esta ficha.
- Los pesos están gated: es necesario aceptar la licencia en el repositorio de Meta y apuntar `FASTFORKS_WEIGHTS_PATH` a la copia local; fastforks no replica los ficheros.
- Este repositorio no contiene los pesos: solo la model card y la lógica de integración. Quien lo use debe descargar los ficheros de `facebook/sam3` o `facebook/sam3.1` y comprobar los SHA-256.
- Limitaciones de idioma: no disponibles; el codificador de texto CLIP puede degradar el rendimiento con idiomas distintos del inglés.
- En producción, los tiempos de preparación con `torch.compile` (hasta 66,6 s) y de construcción de motores TensorRT (hasta 119 s) son altos y deben incluirse en la planificación del despliegue.
- No se han publicado benchmarks estándar que permitan comparar calidad frente a SAM 2 u otros segmentadores.

## Enlaces

- Model card en Hugging Face: https://huggingface.co/fastforks/sam3
- Pesos originales SAM 3 (Meta): https://huggingface.co/facebook/sam3
- Pesos originales SAM 3.1 (Meta): https://huggingface.co/facebook/sam3.1
- Licencia SAM: https://huggingface.co/facebook/sam3/blob/main/LICENSE
- Código de fastforks: https://github.com/kleinicke/fastforks
- Kernels del backend `kernels`: https://huggingface.co/fastforks/kernel-libs
- Código original de Meta (commit 0570b3a): https://github.com/facebookresearch/sam3
- Card de metadatos con hashes SHA-256 completos: https://github.com/kleinicke/fastforks/blob/main/src/fastforks/promptable_segmentation/models/sam3/card.toml
