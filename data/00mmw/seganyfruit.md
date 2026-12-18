# 00mmw/SegAnyFruit

## Resumen

SegAnyFruit (familia SAF) es un conjunto de modelos de segmentación de instancias class-agnostic orientados a fruta, desarrollado por el usuario 00mmw y publicado bajo licencia Apache 2.0. Cada modelo predice una máscara independiente por cada pieza de fruta, sin distinguir especie, lo que lo hace útil como modelo base para percepción agrícola y tareas de representación visual en el dominio de la fruticultura.

La familia agrupa tres arquitecturas: SAF-YOLO26-seg (variantes n/s/m/l), SAF-RF-DETR (M/L/XL) y SAF-DINOv3-B16-Mask2Former. Cada checkpoint se etiqueta según la etapa de entrenamiento (`pre`, `pre-mid`, `pre-mid-post`), lo que permite elegir entre un modelo preentrenado en SA-1B para fine-tuning, uno adaptado a escenas diversas con WebFruits, o uno especializado en racimos densos de huerto con PaperFruits.

El modelo más destacado, SAF-RF-DETR-XL, alcanza 69,06 Mask AP50:95 de media en siete conjuntos de test de fruta (69,42 en un checkpoint alternativo de la misma ejecución). El repositorio ocupa 6,0 GB y acumula 3 likes y 0 descargas en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Familia con tres arquitecturas: YOLO26-seg (n/s/m/l), RF-DETR (M/L/XL) y DINOv3-B16-Mask2Former |
| Parametros totales | No disponible |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible (modelo de visión, no de lenguaje) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (modelo visual, sin capacidades de lenguaje) |
| Licencia | Apache 2.0 |
| Formato de pesos | `.pth` (PyTorch) |
| Tarea | Segmentación de instancias class-agnostic de fruta |
| Etapas de entrenamiento | `pre`, `pre-mid`, `pre-mid-post` |
| Tamaño del repositorio | 6,0 GB |

## Arquitectura y entrenamiento

La familia SAF reúne tres backbones de segmentación de instancias: YOLO26-seg en cuatro escalas (n, s, m, l), RF-DETR en tres escalas (M, L, XL) y DINOv3-B16 con cabecera Mask2Former. Todos son modelos class-agnostic: predicen una máscara por instancia de fruta sin clasificar la especie, lo que simplifica el entrenamiento y facilita la generalización entre cultivos.

El entrenamiento se organiza en tres etapas acumulativas. La etapa `pre` parte de pesos preentrenados en SA-1B (el dataset de Segment Anything), pensada como punto de partida para fine-tuning en nuevas tareas de segmentación. La etapa `pre-mid` añade entrenamiento sobre WebFruits, orientada a segmentación de fruta en escenas diversas. La etapa `pre-mid-post` adapta adicionalmente sobre PaperFruits, enfocada en imágenes de huerto con fruta densamente agrupada. El autor no detalla el número de tokens, la composición exacta de los datasets ni si se emplearon técnicas de RLHF/DPO (no aplicables a un modelo de segmentación).

## Capacidades

- Segmentación de instancias class-agnostic de fruta: genera una máscara separada por cada pieza, independientemente de la especie.
- Representación visual preentrenada en SA-1B, reutilizable como base para fine-tuning en tareas de segmentación.
- Adaptación a escenas diversas (WebFruits) y a huertos con racimos densos (PaperFruits) según la etapa del checkpoint.
- Tres familias de arquitectura para ajustar el compromiso entre velocidad y precisión (YOLO26-seg para despliegue ligero, RF-DETR y DINOv3-Mask2Former para mayor calidad).
- No soporta generación de texto, tool calling, agentes ni capacidades multilingües: es un modelo puramente visual.
- No se documenta modo thinking, visión generalista ni audio.

## Casos de uso

- Conteo y estimación de cosecha en huerto: usar `pre-mid-post` sobre imágenes de árboles con fruta densamente agrupada para obtener una máscara por pieza y derivar recuentos por árbol o parcela.
- Seguimiento de maduración y calibre en línea de confección: desplegar `SAF-YOLO26-seg` (n/s) sobre cámara industrial para segmentar cada fruta en la cinta y medir área proyectada a alta frecuencia.
- Fine-tuning para un cultivo concreto: partir de un checkpoint `pre` (preentrenado en SA-1B) y ajustar con un dataset propio pequeño de la especie objetivo, aprovechando que el modelo es class-agnostic.
- Robótica de recolección: integrar `SAF-RF-DETR-M/L` en el lazo de percepción de un brazo robótico para localizar y segmentar fruta antes de la pinza, con la precisión de máscara necesaria para planificar el agarre.
- Análisis de imágenes de satélite o dron: emplear la variante `pre-mid` para segmentar fruta en escenas diversas capturadas desde plataformas aéreas.
- Control de calidad post-cosecha: segmentar fruta en bandejas o cajas para detectar solapamientos, huecos y estimar ocupación, usando la máscara por instancia como entrada a un clasificador posterior.
- Investigación en representación visual agrícola: usar los pesos `pre` como backbone congelado para extraer características en tareas downstream (clasificación de variedades, detección de plagas).

## Benchmarks y rendimiento

| Modelo | Metrica | Valor |
|---|---|---|
| SAF-RF-DETR-XL (checkpoint del paper, seleccionado en validación) | Mask AP50:95 (media de 7 test sets de fruta) | 69,06 |
| SAF-RF-DETR-XL (checkpoint de otra época, misma ejecución) | Mask AP50:95 (media de 7 test sets de fruta) | 69,42 |

No se han publicado resultados de benchmarks para el resto de variantes (YOLO26-seg, RF-DETR M/L, DINOv3-B16-Mask2Former) en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita. El repositorio completo ocupa 6,0 GB, pero el tamaño por checkpoint individual no se detalla.
- GPU recomendadas: no disponible. Por la familia de arquitecturas, los checkpoints YOLO26-seg (n/s) son los candidatos más ligeros para GPU de consumo; RF-DETR-XL y DINOv3-B16-Mask2Former requieren previsiblemente GPUs de mayor VRAM (A100/H100 o RTX 4090), aunque el autor no publica cifras.
- Cabe en GPU de consumo: probable para las variantes YOLO26-seg n/s; no confirmado para el resto.
- Opciones de despliegue: los pesos están en formato `.pth` (PyTorch), por lo que el despliegue requiere cargar el checkpoint con el código de la arquitectura correspondiente (Ultralytics para YOLO26-seg, RF-DETR, Mask2Former). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no aplicables a un modelo de segmentación).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| SegAnyFruit (SAF-RF-DETR-XL) | Segmentación de instancias class-agnostic de fruta | No disponible | No aplica | 69,06 Mask AP50:95 (media 7 test sets) | Apache 2.0 | Hugging Face (00mmw/SegAnyFruit) |
| Segment Anything (SAM) | Segmentación class-agnostic generalista | No disponible en la información | No aplica | No disponible | No disponible en la información | Público |
| Mask2Former | Segmentación de instancias/semántica generalista | No disponible en la información | No aplica | No disponible | No disponible en la información | Público |
| RF-DETR (base) | Detección/segmentación generalista | No disponible en la información | No aplica | No disponible | No disponible | Público |

Nota: SAM, Mask2Former y RF-DETR se citan como referencia de categoría; los datos concretos de parámetros y rendimiento no están en la información proporcionada. SegAnyFruit se diferencia por estar especializado en fruta y por ofrecer checkpoints en tres etapas de entrenamiento.

## Limitaciones y advertencias

- Modelo puramente visual: no procesa texto ni tiene capacidades de lenguaje, tool calling o agentes.
- Class-agnostic: no identifica la especie de fruta; si se necesita clasificación, hay que añadir un cabezal o un modelo posterior.
- Riesgo de degradación fuera del dominio agrícola: los pesos están entrenados en SA-1B, WebFruits y PaperFruits; su comportamiento en escenas no relacionadas con fruta no está documentado.
- Sin datos publicados de sesgos, tasas de alucinación (no aplica en segmentación) ni robustez frente a oclusión, iluminación adversa o fruta no madura.
- Licencia Apache 2.0: permite uso comercial con atribución y sin restricciones copyleft, pero conviene revisar las licencias de los datasets de entrenamiento (SA-1B, WebFruits, PaperFruits) si se redistribuyen derivados.
- Repositorio con 0 descargas y 3 likes: ecosistema muy incipiente, sin garantía de mantenimiento ni soporte.
- No se documentan requisitos de hardware, latencias ni formatos de despliegue alternativos (ONNX, TensorRT, GGUF).
- El checkpoint recomendado en el paper (69,06) no es el de mayor métrica (69,42); el autor lo justifica por selección en validación, pero conviene validar ambos en el caso de uso concreto.

## Enlaces

- Hugging Face: https://huggingface.co/00mmw/SegAnyFruit
- No se han encontrado otros enlaces (paper, blog, repositorio o demo) en la información disponible.
