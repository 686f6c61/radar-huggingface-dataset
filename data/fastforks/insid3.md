# fastforks/insid3

## Resumen

INSID3 es un método de segmentación en contexto (in-context segmentation) sin entrenamiento, publicado en 2026 por el grupo VISINF y empaquetado para su uso práctico por el proyecto fastforks. Dado un conjunto de imágenes de referencia con sus máscaras y una imagen objetivo, el sistema localiza y segmenta el mismo concepto en la imagen objetivo sin necesidad de reentrenar ni ajustar ningún peso. No es un modelo generativo de lenguaje: es un pipeline de visión por computador para segmentación promptable.

Técnicamente, INSID3 no entrena nada. Se apoya en características de parche (patch features) extraídas de un backbone DINOv3 ViT-L/16 congelado, sobre las que aplica corrección de sesgo posicional, emparejamiento forward/backward y clustering por enlace promedio (average-linkage) de los parches de la imagen objetivo. El resultado son máscaras con puntuaciones de calidad y un mapa de similitud. El repositorio de Hugging Face es únicamente una model card: no aloja pesos, sino que descarga el checkpoint de DINOv3 de Meta y lo verifica contra un SHA-256 registrado.

Su relevancia actual radica en que ofrece segmentación guiada por concepto sin coste de entrenamiento ni fine-tuning, con backend optimizado para GPU (kernels CUDA propios) y una aceleración de hasta 4,5x frente al código original en fp32. Está pensado como componente experimental dentro de pipelines de visión, no como producto final.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Pipeline de segmentación sin entrenamiento sobre backbone DINOv3 ViT-L/16 (transformer de visión) |
| Parámetros totales | No disponible (el backbone ViT-L/16 de DINOv3 ronda los 300 M, pero la model card no lo confirma) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica; entrada de imagen redimensionada internamente a 1024x1024 |
| Tipos de cuantización | fp16 (por defecto en GPU), fp32; sin cuantizaciones de pesos publicadas |
| Idiomas soportados | No disponible (tarea de visión; los prompts de texto no se detallan por idioma) |
| Licencia | Código Apache-2.0; pesos del backbone bajo DINOv3 License (gated, con atribución y condiciones) |
| Formato de pesos | safetensors (checkpoint de DINOv3 descargado del repo de Meta) |

## Arquitectura y entrenamiento

INSID3 es un método de segmentación sin entrenamiento (training-free). No hay fase de entrenamiento propia: el sistema toma un backbone DINOv3 ViT-L/16 congelado, extrae características de parche de las imágenes de referencia y de la imagen objetivo, y opera sobre ellas con tres etapas: corrección del sesgo posicional de las características, emparejamiento forward/backward entre referencia y objetivo, y clustering por enlace promedio de los parches objetivo. El backbone se entrenó de forma auto-supervisada sobre LVD-1689M (1.689 millones de imágenes de Instagram curadas), un dataset no publicado.

La innovación práctica no está en el método de segmentación en sí, sino en la implementación: el proyecto fastforks ofrece tres backends (portable, kernels y original) con paridad numérica verificada frente al código de referencia en un commit fijado (diferencia máxima absoluta de 0,002 en CPU fp32; media de 0,002 y p99 de 0,005 en GPU fp16 sobre la salida de similitud). Los kernels CUDA propios y el clustering en GPU reducen el tiempo de inferencia de 1649 ms (original fp32) a 157 ms con kernels, y existe una ruta TensorRT que baja a 64,1 ms solo para el codificador de imagen.

## Capacidades

- Segmentación promptable en contexto: dada una o varias imágenes de referencia con máscaras, segmenta el mismo concepto en una imagen objetivo.
- Entrada de prompt por punto, caja o texto, además de las referencias visuales.
- Salida de máscaras booleanas con puntuaciones de calidad y un mapa de similitud.
- Funciona sin entrenamiento ni fine-tuning: no requiere ajustar pesos para nuevos conceptos.
- Backends intercambiables: portable (PyTorch), kernels (CUDA propio) y original (código de referencia).
- Compatibilidad con torch.compile y exportación a ONNX/TensorRT.
- Resolución de entrada flexible (cualquier H x W >= 1), redimensionada internamente a 1024x1024.
- Capacidades multilingües de texto: no disponible.

## Casos de uso

- Anotación semiautomática de datasets: usar unas pocas imágenes etiquetadas de una clase como referencia para generar máscaras del mismo concepto en imágenes nuevas, reduciendo el trabajo manual de etiquetado.
- Segmentación de producto en catálogos de e-commerce: con una imagen de referencia del producto y su máscara, aislar el mismo producto en fotos de distintas sesiones o fondos.
- Control de calidad industrial: detectar y delimitar un componente concreto a partir de una referencia validada, comparando la máscara generada con la esperada para detectar defectos o piezas ausentes.
- Segmentación en imágenes médicas o científicas: localizar estructuras de interés usando ejemplos anotados como referencia, sin entrenar un modelo específico por tarea.
- Edición y posproducción de imagen: generar máscaras de un objeto o concepto concreto para recorte, sustitución de fondo o efectos, usando una referencia visual en lugar de dibujar la máscara a mano.
- Investigación en visión: servir de baseline reproducible para experimentos de segmentación en contexto, con paridad numérica garantizada frente al código original y backends medidos.
- Preprocesado en pipelines de robótica o conducción: aislar objetos de una categoría a partir de ejemplos de referencia para tareas posteriores de detección o seguimiento.

## Benchmarks y rendimiento

Precisión en segmentación en contexto sobre COCO val2017 (episodios one-shot, 3 pares por clase, mIoU por clase en %):

| Variante | Original fp32 | Original fp16 | Portable | Portable fp32 | Kernels |
|---|---|---|---|---|---|
| insid3-vitl16 | 57,61 | 57,56 | 57,28 | 57,61 | 57,21 |

Velocidad y memoria en segmentación promptable sintética a 1024x1024 (RTX 5060 Ti 16 GB):

| Modelo | Tiempo original fp32 (ms) | Original (ms) | Portable (ms) | Kernels (ms) | Aceleración kernels vs original | Memoria pico portable (MiB alloc/reserved) |
|---|---|---|---|---|---|---|
| insid3-vitl16 | 1649 | 713 | 255 | 157 | 4,5x | 986 / 1228 |

Arranque y primera llamada:

| Modelo | Carga original (s) | Carga portable (s) | Carga kernels (s) | Primera llamada original (s) | Primera llamada portable (s) | Primera llamada kernels (s) |
|---|---|---|---|---|---|---|
| insid3-vitl16 | 1,06 | 2,69 | 1,39 | 1,11 | 0,44 | 0,46 |

Ruta TensorRT (1024x1024, fp16): 64,1 ms solo para el codificador de imagen, con 42,1 s de construcción de ONNX + engine y 1339/1508 MiB de memoria pico (engine + torch).

## Requisitos de hardware

- VRAM estimada: alrededor de 1 GiB de memoria pico asignada en fp16 para 1080x1920 (1,0 GiB asignada, 1,3 reservada) en el backend portable; en 1024x1024, 986 MiB asignados y 1228 MiB reservados.
- GPU recomendadas: cualquier GPU CUDA con suficiente VRAM; las mediciones se hicieron en una RTX 5060 Ti 16 GB (sm_120). Para TensorRT, se recomienda una GPU con soporte de TensorRT actualizado.
- Cabe en GPU de consumo: sí, con holgura; una GPU de 8 GB es suficiente para la resolución probada.
- Opciones de despliegue: el paquete fastforks (`promptable_segmentation.load`), backends portable y kernels; exportación a ONNX y TensorRT; torch.compile disponible.
- Latencia y throughput: 157 ms por llamada con kernels a 1024x1024; 255 ms con portable; 64,1 ms solo el codificador de imagen con TensorRT. El throughput no se publica como imágenes por segundo.

## Comparativa con modelos similares

| Modelo | Tipo | Entrenamiento | Contexto de entrada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| INSID3 (fastforks) | Segmentación en contexto sin entrenamiento sobre DINOv3 ViT-L/16 | Ninguno (backbone congelado) | Imagen redimensionada a 1024x1024, referencias múltiples | Código Apache-2.0; pesos DINOv3 License (gated) | Hugging Face (solo model card), GitHub |
| Segment Anything (SAM) | Segmentación promptable con punto/caja | Entrenado específicamente | Imagen fija, sin referencias de concepto | Apache-2.0 (según versión) | Pública |
| DINOv3 ViT-L/16 | Backbone auto-supervisado | LVD-1689M auto-supervisado | Imagen | DINOv3 License (gated) | Hugging Face (gated) |

No se dispone de datos de benchmarks comparativos directos con SAM u otros métodos de segmentación en contexto en la información proporcionada.

## Limitaciones y advertencias

- El repositorio no contiene pesos: es solo una model card; la descarga del checkpoint DINOv3 depende del repo de Meta, que está gated y requiere aceptar la licencia.
- La licencia del backbone (DINOv3 License) impone atribución y condiciones; hay que revisarla antes de cualquier uso comercial, aunque la model card indique "commercial use: yes" para la variante.
- Es un componente experimental (tier: experimental), no un producto listo para producción.
- No hay datos publicados sobre sesgos del modelo ni sobre su comportamiento en dominios distintos de COCO.
- Riesgo de fallo en conceptos ambiguos o poco representados en las referencias; la calidad depende de la calidad de las máscaras de referencia.
- La resolución interna está fijada a 1024x1024, lo que puede degradar objetos muy pequeños o imágenes de relación de aspecto extrema.
- No se documentan capacidades multilingües ni de texto más allá de la mención a prompts de texto.
- Los benchmarks de velocidad se midieron en una única GPU (RTX 5060 Ti); el rendimiento en otros hardware puede variar.

## Enlaces

- Model card en Hugging Face: https://huggingface.co/fastforks/insid3
- Repositorio fastforks: https://github.com/kleinicke/fastforks
- Kernels del backend: https://huggingface.co/fastforks/kernels
- Código original de INSID3: https://github.com/visinf/INSID3
- Licencia del código original: https://github.com/visinf/INSID3/blob/0c165a10cf52ab91f335883d06260de86854adbe/LICENSE
- Pesos del backbone DINOv3 ViT-L/16: https://huggingface.co/facebook/dinov3-vitl16-pretrain-lvd1689m
- Documentación de benchmarks: https://github.com/kleinicke/fastforks/blob/main/docs/benchmarks.md
- Ficha de la variante (card.toml): https://github.com/kleinicke/fastforks/blob/main/src/fastforks/promptable_segmentation/models/insid3/card.toml
