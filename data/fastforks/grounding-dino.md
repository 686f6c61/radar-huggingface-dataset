# fastforks/grounding-dino

## Resumen

`fastforks/grounding-dino` es una tarjeta de modelo (sin pesos alojados) que empaqueta y verifica los checkpoints de la familia Grounding DINO para detección de objetos open-vocabulary. Grounding DINO (Liu et al., 2023, IDEA Research) combina un backbone de imagen Swin con un codificador de texto BERT dentro de un transformer deformable estilo DINO, de modo que un conjunto de 900 queries puntúa cada token de la descripción textual introducida en tiempo de inferencia. El resultado es un detector que no depende de un vocabulario cerrado de clases: se le pasa un texto (por defecto las 80 clases COCO) y devuelve cajas, etiquetas y puntuaciones.

La tarjeta agrupa tres linajes sobre la misma red: Grounding DINO original, MM-Grounding-DINO (OpenMMLab, con cabeza contrastiva escalada y decodificadores no compartidos, reentrenado sobre Objects365, GoldG y V3Det) y LLMDet (SYSU, ajuste fino con supervisión adicional de regiones y captions generados por un LLM). Cada linaje está disponible en variantes Swin-T, Swin-B y Swin-L, todas con licencia Apache-2.0 y uso comercial permitido.

Es relevante porque ofrece detección guiada por lenguaje con pesos abiertos y verificados por SHA-256, integrable mediante la librería `fastforks` (backends `portable` y `kernels`) sin depender de un pipeline cerrado. La imagen se redimensiona a 800 px en el lado corto y como máximo 1333 px en el lado largo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Detector open-set: backbone de imagen Swin (T/B/L) + codificador de texto BERT, fusionados en un transformer deformable estilo DINO con 900 queries |
| Parametros totales | no disponible (no se indica el recuento por variante) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (caption de texto variable; por defecto las 80 clases COCO unidas en una frase) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; no se documentan variantes GGUF/INT8/INT4) |
| Idiomas soportados | no disponible (el codificador de texto es BERT uncased, vocabulario en inglés) |
| Licencia | Apache-2.0 (uso comercial permitido) |
| Formato de pesos | safetensors (config.json, model.safetensors, vocab.txt); no se alojan en este repo, se descargan de los repos de los autores |
| Variantes | grounding-dino-base/tiny, llmdet-tiny/base/large, mm-grounding-dino-tiny/base/large |
| Entrada | una imagen RGB |
| Salida | boxes, scores, labels (la tarjeta menciona tambien instance masks) |
| Backends | portable, kernels |
| Libreria | fastforks |

## Arquitectura y entrenamiento

Grounding DINO fusiona un backbone visual Swin con un codificador textual BERT (uncased) en un decoder DINO deformable. Cada una de las 900 queries del decoder puntúa todos los tokens del caption de texto; la puntuación de una clase se obtiene como media de las puntuaciones de los tokens de su nombre. La variante `portable` de `module()` corresponde al lado de imagen con las características textuales del caption COCO fijadas como constantes.

MM-Grounding-DINO mantiene la misma red pero introduce una cabeza contrastiva de clases escalada y con sesgo, y decodificadores no compartidos; se reentrena con Objects365, GoldG y V3Det (la variante `large` añade GRIT). LLMDet reutiliza el mismo código y cargador de MM-Grounding-DINO y lo ajusta con supervisión extra procedente de regiones y captions de imagen generados por un LLM; los checkpoints contienen solo el detector.

No se documentan en la información disponible el número de tokens de entrenamiento, la composición detallada del dataset ni si se empleó RLHF o DPO (no aplica en un detector). El código de referencia es el de `huggingface/transformers` en el commit `c4c4605f9618`.

## Capacidades

- Detección de objetos open-vocabulary: se especifican las clases como texto en tiempo de llamada (`text=[...]`), sin reentrenar.
- Detección guiada por descripciones en lenguaje natural, no solo por nombres de clase.
- Salida de cajas delimitadoras, etiquetas de clase y puntuaciones de confianza.
- Capacidad de segmentación de instancias según las etiquetas de la tarjeta (`instance-segmentation`), aunque la salida principal documentada son cajas.
- Detección en una imagen RGB con redimensionado a 800 px en el lado corto (máximo 1333 px en el lado largo).
- Integración con dos backends de ejecución: `portable` y `kernels` (este último con kernels publicados en `fastforks/kernel-libs`).
- Verificación de integridad de los pesos mediante SHA-256 declarados en la tarjeta.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, visión generativa, audio ni modo de pensamiento.

## Casos de uso

- Análisis de inventario en comercio electrónico: pasar como texto las categorías del catálogo (por ejemplo, "zapatilla", "bolso de mano") y detectar y contar productos en fotos de usuario sin reentrenar el modelo.
- Moderación de contenido visual: detectar objetos o elementos concretos descritos en texto (armas, señales, productos restringidos) en flujos de subida de imágenes, aprovechando que el vocabulario se define en tiempo de inferencia.
- Etiquetado automático de datasets: generar cajas y etiquetas preliminares sobre grandes volúmenes de imágenes para preanotar y reducir el trabajo manual de revisión.
- Robótica y automatización industrial: localizar piezas o herramientas descritas por texto en la imagen de una cámara para guiar la pinza o el brazo, usando la variante tiny en dispositivos con recursos limitados.
- Análisis de imágenes de satélite o aéreas: consultar por descripciones abiertas ("vehículo", "edificio en construcción") para inventariado y seguimiento, sin depender de un detector cerrado por dominio.
- Sistemas de accesibilidad: localizar y describir objetos relevantes en una escena a partir de consultas textuales del usuario, integrándose en asistentes que traducen preguntas en lenguaje natural a detecciones.
- Búsqueda visual en archivos multimedia: indexar imágenes por detecciones obtenidas de captions o etiquetas libres y permitir búsquedas por texto sobre el índice resultante.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita. Como referencia orientativa, las variantes Swin-T son las más ligeras y las Swin-L las más pesadas, pero la tarjeta no publica cifras de memoria ni de parámetros.
- GPU recomendadas: no disponible. La tarjeta incluye la etiqueta `cuda`, por lo que se asume ejecución en GPU NVIDIA, sin modelos concretos indicados.
- Compatibilidad con GPU de consumo: no confirmada en la información disponible; las variantes tiny son las candidatas razonables para GPUs de consumo, pero no hay datos publicados.
- Opciones de despliegue: librería `fastforks` con backends `portable` y `kernels`; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplican a un detector).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Contexto / vocabulario | Licencia | Disponibilidad |
|---|---|---|---|---|
| fastforks/grounding-dino (esta ficha) | Detector open-vocabulary (Swin + BERT, DINO deformable) | Texto libre en tiempo de inferencia; 900 queries | Apache-2.0 | Tarjeta en HF; pesos descargados de repos de autores |
| IDEA-Research/grounding-dino-base | Detector open-vocabulary original | Texto libre; 900 queries | Apache-2.0 | Pesos en HF |
| openmmlab-community/mm_grounding_dino_* | Detector open-vocabulary reentrenado (Objects365, GoldG, V3Det) | Texto libre; cabeza contrastiva | Apache-2.0 | Pesos en HF |
| iSEE-Laboratory/llmdet_* | Detector open-vocabulary con supervisión de LLM | Texto libre; mismo cargador que MM-Grounding-DINO | Apache-2.0 | Pesos en HF |

No se dispone de datos de rendimiento comparativo (mAP u otras métricas) en la información proporcionada.

## Limitaciones y advertencias

- Este repositorio es solo la tarjeta de modelo: no contiene pesos. La ejecución requiere descargar los checkpoints de los repositorios de los autores y verificar su SHA-256.
- El codificador de texto es BERT uncased, por lo que las consultas en lenguaje natural están orientadas al inglés; no se documenta soporte multilingüe.
- Riesgo de alucinación de detecciones: al ser un detector open-vocabulary, las consultas poco representadas en los datos de entrenamiento pueden producir cajas con puntuaciones poco fiables; no se publican umbrales recomendados.
- La tarjeta marca el nivel como "experimental", lo que desaconseja su uso directo en producción sin validación propia.
- El redimensionado fijo a 800 px en el lado corto (máximo 1333 px en el largo) puede degradar objetos muy pequeños o imágenes de relación de aspecto extrema.
- No se documentan sesgos conocidos, límites de idioma distintos del inglés ni restricciones de licencia adicionales; la licencia Apache-2.0 permite uso comercial según la propia tarjeta.
- La salida de máscaras de instancia se menciona en la tarjeta, pero la descripción de la salida principal se centra en cajas, puntuaciones y etiquetas; conviene verificar el comportamiento real antes de depender de las máscaras.

## Enlaces

- Tarjeta del modelo: https://huggingface.co/fastforks/grounding-dino
- Repositorio de código fastforks: https://github.com/kleinicke/fastforks
- Kernels para el backend `kernels`: https://huggingface.co/fastforks/kernel-libs
- Paper Grounding DINO (arXiv:2303.05499): https://arxiv.org/abs/2303.05499
- Pesos Grounding DINO base: https://huggingface.co/IDEA-Research/grounding-dino-base
- Pesos Grounding DINO tiny: https://huggingface.co/IDEA-Research/grounding-dino-tiny
- Pesos LLMDet tiny: https://huggingface.co/iSEE-Laboratory/llmdet_tiny
- Pesos LLMDet base: https://huggingface.co/iSEE-Laboratory/llmdet_base
- Pesos LLMDet large: https://huggingface.co/iSEE-Laboratory/llmdet_large
- Pesos MM-Grounding-DINO tiny: https://huggingface.co/openmmlab-community/mm_grounding_dino_tiny_o365v1_goldg_v3det
- Pesos MM-Grounding-DINO base: https://huggingface.co/openmmlab-community/mm_grounding_dino_base_o365v1_goldg_v3det
- Pesos MM-Grounding-DINO large: https://huggingface.co/openmmlab-community/mm_grounding_dino_large_all
- Código de referencia en transformers: https://github.com/huggingface/transformers (commit `c4c4605f9618`)
