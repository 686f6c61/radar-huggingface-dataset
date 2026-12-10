# fastforks/romav2

## Resumen

RoMa v2 es un modelo de correspondencia densa de características (dense feature matching) entre pares de imágenes tomadas desde cualquier punto de vista. Lo desarrollan Edstedt, Nordström, Wadenbäck, Felsberg y colaboradores (2025), y esta ficha corresponde al empaquetado `fastforks/romav2`, que no aloja pesos propios: descarga los pesos originales de los autores y los verifica contra un SHA-256. El modelo resuelve el problema de, dado un píxel de la primera imagen, estimar su posición en la segunda y la probabilidad de que sea visible en ambas.

La arquitectura combina un descriptor DINOv3 ViT-L/16 congelado que codifica ambas imágenes a una resolución cuadrada gruesa, un ViT multivista con atención alternada y una cabeza DPT que convierten las coincidencias coseno globales en un warp grueso y un logit de solapamiento, y refinadores convolucionales sobre características VGG19-BN (correlación local a strides 4, 2 y 1) que afinan el resultado primero a resolución gruesa y luego fina. El resultado es un campo denso de correspondencias con mapa de certeza.

Es relevante porque ofrece matching denso con calidad de estado del arte en un único checkpoint, con backend portable y kernels optimizados, y con requisitos de memoria moderados (unos 2 GiB en fp16 para 768x1024). Está marcado como tier experimental y su licencia combina MIT con la licencia DINOv3 de Meta, lo que condiciona el uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrida: DINOv3 ViT-L/16 congelado + ViT multivista con atencion alternada + cabeza DPT + refinadores convolucionales sobre VGG19-BN |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, no de texto); entrada de cualquier H x W >= 32, rellenada a multiplo de 32 |
| Tipos de cuantizacion | fp32 y fp16 (bfloat16 en evaluacion); no se documentan GGUF ni int8/int4 |
| Idiomas soportados | no disponible (modelo de vision, sin procesamiento de lenguaje) |
| Licencia | MIT AND LicenseRef-DINOv3-License (codigo y pesos); uso comercial permitido con condiciones de la licencia DINOv3 |
| Formato de pesos | checkpoint `.pt` (PyTorch); no se distribuyen safetensors ni GGUF en este repo |

## Arquitectura y entrenamiento

El modelo sigue un diseno en cascada. Un ViT-L/16 de DINOv3, congelado, describe ambas imágenes a un tamano cuadrado grueso. Un ViT multivista con atención alternada y una cabeza DPT transforman las coincidencias coseno globales en un warp grueso y un logit de solapamiento. Posteriormente, refinadores convolucionales operan sobre características de VGG19-BN con correlación local a strides 4, 2 y 1, afinando el warp primero a la resolución gruesa y después a una resolución fina. La salida es, para cada píxel de la primera imagen, su posición (x, y en píxeles) en la segunda y una certeza de visibilidad.

El entrenamiento utiliza una mezcla de conjuntos de datos de matching de línea base amplia, siguiendo los protocolos de UFM y MapAnything (MegaDepth y otros, según el paper). El descriptor DINOv3 congelado fue preentrenado sobre LVD-1689M, un dataset no liberado. No se documenta en la información disponible el número de tokens de entrenamiento ni si se aplicaron etapas de RLHF o DPO (no procede en un modelo de visión). La innovación destacable es la combinación de un descriptor fundacional congelado con refinamiento convolucional multi-escala y la disponibilidad de kernels optimizados que reducen el tiempo de inferencia frente al código original.

## Capacidades

- Correspondencia densa de características entre dos imágenes RGB de una misma escena desde cualquier punto de vista.
- Predicción, para cada píxel de la primera imagen, de su posición en la segunda (coordenadas x, y en píxeles).
- Estimación de certeza de visibilidad por píxel (logit de solapamiento), útil para filtrar correspondencias no fiables.
- Soporte de entradas de cualquier tamaño H x W >= 32, rellenadas a múltiplo de 32; probado hasta 3000x4000 en fp16.
- Dos backends de ejecución: `portable` y `kernels` (kernels CUDA optimizados).
- Compatibilidad con torch.compile y exportación a ONNX/TensorRT.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües: es un modelo puramente visual de matching.
- Salidas `warp` y `certainty`, integrables en pipelines de reconstrucción 3D (structure from motion).

## Casos de uso

- Reconstrucción 3D y structure from motion: el modelo proporciona correspondencias densas con certeza entre pares de imágenes, que alimentan la estimación de poses de cámara en pipelines SfM. Es adecuado por su salida densa y su mapa de visibilidad, que permite descartar correspondencias poco fiables.
- Fotogrametría y modelado de edificios: con imágenes aéreas o de dron de gran tamaño (probado hasta 3000x4000), el modelo genera warps densos que permiten triangular nubes de puntos y reconstruir geometría de escenas.
- Registro de imágenes médicas o satelitales: al soportar cualquier resolución y puntos de vista amplios, puede alinear pares de imágenes de una misma zona captadas en momentos o sensores distintos, usando la certeza para filtrar zonas ocluidas.
- Realidad aumentada y seguimiento visual: la correspondencia píxel a píxel entre fotogramas permite estimar movimiento de cámara y alinear elementos virtuales con la escena, con latencias de 350 ms por par a 768x1024 en el backend de kernels.
- Odometría visual y SLAM: integrado como módulo de matching entre fotogramas consecutivos o con salto, aporta correspondencias densas que alimentan estimadores de pose; su modo fp16 reduce memoria a unos 2 GiB.
- Automatización de control de calidad industrial: comparar imágenes de una pieza desde ángulos distintos para detectar desplazamientos o deformaciones, usando el warp para cuantificar el desplazamiento por píxel y la certeza para localizar oclusiones.
- Procesamiento por lotes en GPU de consumo: con 2 GiB de memoria en fp16 y compatibilidad con TensorRT (353 ms a 768x1024), puede desplegarse en una RTX 5060 Ti de 16 GB para lotes moderados.

## Benchmarks y rendimiento

Precisión en MegaDepth-1500 (AUC de pose relativa @5 / @10 / @20 grados, protocolo OpenCV RANSAC a 0,5 px):

| Variante | Dataset | Original fp32 | Original fp16 | Portable | Portable fp32 | Kernels |
|---|---|---|---|---|---|---|
| romav2 | MegaDepth-1500 | no disponible | 63,2 / 77,1 / 86,7 | 63,0 / 76,9 / 86,5 | no disponible | 62,9 / 76,9 / 86,4 |
| romav2 | MegaDepth-1500, cada 5.o par | 64,6 / 78,0 / 87,1 | 64,7 / 78,2 / 87,3 | 64,7 / 78,3 / 87,3 | 64,3 / 78,0 / 87,0 | 64,4 / 77,9 / 86,9 |

Rendimiento de matching sintético a 768x1024 (RTX 5060 Ti 16 GB, sm_120):

| Modelo | Tiempo original fp32 | Original | Portable | Kernels | Aceleración kernels vs original | vs portable | Memoria pico original (MiB) | Portable | Kernels |
|---|---|---|---|---|---|---|---|---|---|
| romav2 | 1412 ms | 741 ms | 550 ms | 350 ms | 2,1x | 1,6x | 9881 / 10124 | 1989 / 2476 | 1890 / 2460 |

Arranque y primera llamada:

| Modelo | Carga (s): original / portable / kernels | Primera llamada (s): original / portable / kernels |
|---|---|---|
| romav2 | 5,45 / 0,85 / 0,96 | 2,09 / 0,91 / 0,62 |

torch.compile y TensorRT (768x1024):

| Modelo | Portable | Compile | TensorRT (fp16) | Kernels | Compilación en frío | ONNX + engine build | Memoria pico portable / compile / kernels / TensorRT (MiB) |
|---|---|---|---|---|---|---|---|
| romav2 | 550 ms | 723 ms | 353 ms | 350 ms | 360 s | 185 s | 1989/2476 · 3030/3144 · 1890/2460 · 6694/6740 |

## Requisitos de hardware

- VRAM estimada: unos 2 GiB en fp16 para 768x1024 (pico asignado 1989 MiB, reservado 2476 MiB). En fp32 el pico sube a unos 9,9 GiB asignados. Probado hasta 3000x4000 en fp16 con 2,9 GiB de pico asignado y 4,7 GiB reservados.
- GPU recomendadas: RTX 5060 Ti 16 GB es la referencia de las pruebas; cualquier GPU con al menos 8 GB permite inferencia a resoluciones moderadas en fp16. Para imágenes grandes o fp32 se recomienda 16 GB o más (A100, H100, RTX 4090).
- Cabe en GPU de consumo: sí, en fp16 a resoluciones habituales (768x1024) con 4-8 GB; para 3000x4000 se necesitan al menos 8 GB.
- Opciones de despliegue: librería `fastforks` con backends `portable` y `kernels`; soporta torch.compile y exportación a ONNX/TensorRT (fp16). No se documentan integraciones con vLLM, llama.cpp ni Ollama, al no ser un modelo de lenguaje.
- Latencia y throughput: 350 ms por par a 768x1024 con kernels (741 ms en original fp16, 1412 ms en original fp32); 353 ms con TensorRT; primera llamada de 0,62 s con kernels y carga del modelo en menos de 1 s con portable o kernels.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto/entrada | MegaDepth-1500 AUC@5 | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| RoMa v2 (fastforks) | Matching denso | no disponible (DINOv3 ViT-L/16 + ViT + DPT) | cualquier H x W >= 32 | 63,0-64,7 | MIT AND DINOv3 License | Pesos en GitHub del autor, empaquetado en HF |
| LightGlue | Matching disperso | no disponible | keypoints de ambas imágenes | no disponible en esta ficha | no disponible | Ampliamente disponible |
| LoFTR | Matching denso | no disponible | imágenes de resolución fija | no disponible en esta ficha | no disponible | Ampliamente disponible |
| DeDoDe | Matching denso/disperso | no disponible | imágenes | no disponible en esta ficha | no disponible | Disponible |

No se dispone en la información proporcionada de resultados numéricos de LightGlue, LoFTR o DeDoDe bajo el mismo protocolo, por lo que la comparación cuantitativa directa no está disponible.

## Limitaciones y advertencias

- Modelo marcado como tier experimental: la propia model card lo etiqueta así, por lo que no debe asumirse estabilidad de API ni de resultados en producción sin validación previa.
- Licencia condicionada: el checkpoint incluye los pesos de DINOv3 ViT-L/16, sujetos a la DINOv3 License de Meta (atribución y condiciones). Aunque la tabla de variantes indica uso comercial permitido, es imprescindible revisar la licencia DINOv3 antes de cualquier explotación comercial.
- Este repositorio no aloja pesos: solo contiene la model card; la descarga depende de enlaces externos del autor y de la verificación SHA-256.
- Dependencia de CUDA y PyTorch: los kernels optimizados requieren GPU NVIDIA (probados en sm_120); el backend portable es más lento.
- Sin capacidades de lenguaje, tool calling ni agentes: es exclusivamente un modelo de visión para matching.
- Riesgo de correspondencias erróneas en regiones ocluidas o con poca textura; la certeza de visibilidad ayuda a filtrarlas, pero no elimina el error.
- El dataset de preentrenamiento del descriptor DINOv3 (LVD-1689M) no está liberado, lo que limita la reproducibilidad completa del entrenamiento.
- No se documentan sesgos específicos ni evaluación de robustez ante dominios distintos de los de entrenamiento (por ejemplo, imágenes médicas o satelitales).
- Resoluciones muy grandes incrementan la memoria y el tiempo de forma no lineal; conviene validar el consumo antes de desplegar en GPUs de gama baja.

## Enlaces

- Model card en Hugging Face: https://huggingface.co/fastforks/romav2
- Codigo de fastforks: https://github.com/kleinicke/fastforks
- Kernels para el backend `kernels`: https://huggingface.co/fastforks/kernels
- Codigo original de RoMa v2: https://github.com/Parskatt/romav2
- Licencia original: https://github.com/Parskatt/romav2/blob/95c9968145c8906b7b59383258e9f73b02853d89/README.md#license
- Pesos originales (romav2.0.1.pt): https://github.com/Parskatt/RoMaV2/releases/download/v2.0.1/romav2.0.1.pt
- Documentacion de benchmarks: https://github.com/kleinicke/fastforks/blob/main/docs/benchmarks.md
- Guia de structure from motion: ../sfm.md (referencia relativa de la model card)
