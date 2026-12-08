# fastforks/sam2-1-hiera-base-plus-fp16

## Resumen

sam2-1-hiera-base-plus-fp16 es una conversión a float16 del checkpoint oficial SAM 2.1 (Segment Anything Model 2.1) en su variante Hiera Base+, publicada por el usuario fastforks. No se trata de un modelo nuevo ni reentrenado: es exactamente el mismo conjunto de pesos que el original de Meta AI (Facebook AI Research), pero almacenado parcialmente en precisión reducida para ocupar menos espacio en disco y en memoria. El repositorio tiene 0,3 GB y contiene un único archivo safetensors de 251 MB, frente a los 323,6 MB del checkpoint float32 original.

El modelo subyacente, SAM 2.1, es un sistema de segmentación de imágenes y vídeo "promptable": dado un fotograma o un clip y una indicación (un punto, una caja, una máscara previa), devuelve máscaras de segmentación de alta calidad y las propaga a lo largo del tiempo. La arquitectura combina un codificador de imagen Hiera (jerárquico y eficiente, sin las ventanas de atención clásicas del ViT), un codificador de memoria para el seguimiento temporal en vídeo y un decodificador de máscaras ligero que consume los prompts.

La relevancia de esta ficha es doble. Por un lado, documenta una conversión de precisión con verificación numérica explícita (comparación byte a byte de los tensores que el runner mantiene en float16 y comparación de salidas contra el original). Por otro, sirve como referencia para quien necesite desplegar SAM 2.1 en entornos con VRAM limitada y quiera saber qué se gana, qué se pierde y qué tensores permanecen obligatoriamente en float32.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SAM 2.1: codificador de imagen Hiera (ViT jerárquico) + codificador de memoria + decodificador de máscaras con prompt encoder |
| Parametros totales | no disponible (el repo no publica el recuento; el checkpoint pesa 251 MB en fp16 mixto y 323,6 MB en fp32) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de visión; procesa imágenes y secuencias de vídeo, no texto) |
| Tipos de cuantizacion | float16 mixto (61 de 615 tensores en fp16; el resto permanece en float32) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (float16 mixto); el original es un torch pickle float32 |

## Arquitectura y entrenamiento

El modelo es la variante Base+ de SAM 2.1, cuyo backbone es un Hiera preentrenado. Hiera es un transformer de visión jerárquico que elimina componentes costosos de los ViT clásicos (ventanas de atención, sesgos relativos de posición) y escala mejor en resolución. Sobre ese tronco, SAM 2 añade un codificador de memoria que almacena representaciones de fotogramas anteriores para propagar máscaras en vídeo, un prompt encoder que transforma puntos, cajas y máscaras en embeddings, y un mask decoder que fusiona ambas señales. El resultado es un modelo que segmenta objetos arbitrarios sin clase predefinida y los sigue en el tiempo.

No hay entrenamiento nuevo en este repositorio. La conversión parte del checkpoint oficial `sam2.1_hiera_base_plus.pt` (float32, torch pickle, SHA-256 `a2345aed...`) y aplica `convert_fp16.py` de fastforks de forma determinista. La política de precisión es conservadora: solo 61 tensores pasan a float16; se mantienen en float32 las estadísticas de normalización, embeddings de posición y de tokens, tensores 0-d y 1-d, y cualquier matriz que el redondeo a fp16 alteraría de forma apreciable (valores absolutos superiores a 65504 o error relativo mayor que 1e-3). También se preservan en float32 bloques completos del image encoder, el memory encoder, los embeddings de "sin memoria" y "sin objeto", y los módulos `sam_mask_decoder` y `sam_prompt_encoder`, porque el runner de fastforks los computa en float32 (plegando en convolución y repaquetando para kernel). Los nombres de claves, las formas y los tensores enteros no cambian.

## Capacidades

- Segmentación promptable de imágenes: acepta puntos, cajas delimitadoras y máscaras previas como indicaciones y devuelve máscaras de objetos.
- Segmentación y seguimiento en vídeo: propaga máscaras a lo largo de fotogramas mediante el codificador de memoria.
- Segmentación de múltiples objetos simultáneamente dentro de una misma secuencia.
- Refinamiento iterativo: el usuario puede corregir una máscara añadiendo puntos positivos o negativos.
- Puntuación de calidad (IoU) de las máscaras generadas, útil para filtrar resultados automáticamente.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso: no es un modelo generativo de texto.
- Capacidades multilingües: no aplica.
- Modo "thinking", visión multimodal conversacional, audio: no disponibles.

## Casos de uso

- Anotación automática de datasets de visión: generar máscaras preliminares sobre imágenes y revisarlas manualmente, reduciendo el coste de etiquetado en proyectos de segmentación semántica o de instancias.
- Seguimiento de objetos en vídeo de vigilancia o análisis deportivo: introducir una caja sobre el objeto de interés en el primer fotograma y dejar que el codificador de memoria lo siga en el resto del clip.
- Edición y postproducción: aislar sujetos o fondos para composición, rotoscopia asistida o sustitución de fondo en flujos de trabajo con muchas tomas.
- Segmentación interactiva en herramientas de imagen médica: delimitar órganos o lesiones con pocos clics, aprovechando la puntuación IoU para descartar máscaras dudosas.
- Robótica y manipulación: extraer la silueta de objetos sobre la mesa para planificar agarres o calcular poses, con la ventaja de que el modelo no requiere clases predefinidas.
- Preprocesado en pipelines de visión por computador: generar máscaras para recortes, aumentación de datos o entrenamiento de modelos posteriores (detección, clasificación) con menos esfuerzo manual.
- Despliegue en GPUs de gama media: al ocupar 251 MB en fp16 mixto, cabe holgadamente en tarjetas consumer y permite ejecutar segmentación en tiempo casi real sobre vídeo de resolución moderada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card únicamente incluye una verificación numérica de la conversión frente al original float32:

| Modo | Este archivo: error medio / máximo | Original: error medio / máximo | Resultado |
|---|---|---|---|
| portable | pred_masks: 0,00086 / 0,002976 (límite 0,0026 / 0,009); box_iou_scores: 4,3e-05 / 4,3e-05 | no disponible en el extracto | pasa |
| kernels | no disponible en el extracto | no disponible | pasa (según la model card) |

La verificación se realizó el 2026-12-08 en una NVIDIA GeForce RTX 5060 Ti con torch 2.14.1+cu130, y confirma que los tensores que el runner mantiene en float16 son byte-idénticos en modo portable y en modo kernels. No se aportan métricas de calidad de segmentación (J&F, mIoU) frente a otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia: el archivo de pesos ocupa 251 MB; con activaciones y buffers de vídeo, una estimación razonable es de 1-2 GB para imágenes sueltas y de 2-4 GB para clips cortos, aunque no se publica una cifra oficial.
- GPU recomendadas: cualquier GPU con soporte CUDA y al menos 4 GB de VRAM; el autor verificó en una RTX 5060 Ti. Para lotes grandes o vídeo de alta resolución se recomiendan A100, H100 o RTX 4090.
- Cabe en GPU consumer: sí, en la práctica totalidad de tarjetas modernas (RTX 3060 en adelante, así como GPUs de portátil con 4 GB o más).
- Opciones de despliegue: el repositorio está pensado para el runner de fastforks (modos portable y kernels). No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI, que no aplican a un modelo de segmentación. Para usar los pesos con el código oficial de SAM 2 habría que remapear las claves al formato esperado por `sam2`, algo que la model card no garantiza.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| sam2-1-hiera-base-plus-fp16 (este) | no disponible (251 MB fp16 mixto) | Imágenes y vídeo | Segmentación promptable | Apache-2.0 | Hugging Face (fastforks) |
| SAM 2.1 Hiera Base+ original | no disponible (323,6 MB fp32) | Imágenes y vídeo | Segmentación promptable | Apache-2.0 | dl.fbaipublicfiles.com (Meta) |
| SAM 2.1 Hiera Large / Small | no disponible | Imágenes y vídeo | Segmentación promptable | Apache-2.0 | Meta |
| SAM original (ViT-H) | no disponible | Solo imágenes | Segmentación promptable | Apache-2.0 | Meta |

La comparación relevante es frente al checkpoint original: mismos pesos, misma licencia, mismo comportamiento esperado, con un 22,4 % menos de tamaño en disco y una verificación numérica explícita. Frente a las variantes Small y Large de SAM 2.1, esta Base+ ocupa el punto intermedio de la familia en coste y calidad, aunque no se aportan métricas para cuantificar la diferencia.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto, no razona y no admite prompts en lenguaje natural. Cualquier uso conversacional es un error de categoría.
- La conversión a float16 es parcial y selectiva; no debe interpretarse como una cuantización agresiva tipo int8 o int4. Los tensores que el runner computa en float32 se mantienen así deliberadamente, y alterarlos rompería la equivalencia con el original.
- Solo se ha verificado con el runner de fastforks en una RTX 5060 Ti; no hay garantía de que otros frameworks (por ejemplo, el código oficial de SAM 2) carguen el archivo sin remapear claves.
- La model card no documenta sesgos del modelo base; al ser un segmentador sin clases, los sesgos se manifiestan en la calidad de las máscaras sobre determinados tipos de objeto, piel, iluminación o resoluciones, y no se han medido aquí.
- Riesgo de máscaras incorrectas en objetos ocluidos, de bajo contraste o en secuencias de vídeo con cortes de escena; la puntuación IoU ayuda a detectarlas pero no las elimina.
- Licencia Apache-2.0, que permite uso comercial, pero el autor aclara que fastforks no está afiliado a los autores originales; conviene citar tanto a Meta AI como la conversión si se redistribuye.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y fue creado y actualizado el mismo día (2026-12-08): no hay historial de uso ni validación comunitaria.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/fastforks/sam2-1-hiera-base-plus-fp16
- Checkpoint original float32: https://dl.fbaipublicfiles.com/segment_anything_2/092824/sam2.1_hiera_base_plus.pt
- Repositorio de fastforks: https://github.com/kleinicke/fastforks
- Commit de la herramienta de conversión: `0b15f09b9` (script `tools/convert_fp16.py`)
- Script de verificación: `tools/fp16_autokeep.py` (dentro del repositorio de fastforks)
- Test de referencia: `tests/test_golden.py` (dentro del repositorio de fastforks)
