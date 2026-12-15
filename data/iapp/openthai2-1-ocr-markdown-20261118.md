# iapp/OpenThai2.1-OCR-Markdown-20261118

## Resumen

OpenThai2.1-OCR-Markdown-20261118 es un modelo de visión-lenguaje especializado en OCR y parsing de documentos tailandeses e ingleses a Markdown, desarrollado por iApp Technology dentro de la familia OpenThai (anteriormente OpenThaiGPT). Es un ajuste fino sobre el modelo base NVIDIA Nemotron-3.5-Parse, con 630,8 millones de parámetros totales y una arquitectura de tipo transformer multimodal orientada a image-text-to-text. Su propósito es convertir páginas de documentos (escaneos, PDF e imágenes de móvil) en Markdown estructurado, preservando cajas de layout, clases de bloque, orden de lectura y tablas representadas en HTML con rowspan y colspan.

El modelo es relevante porque la OCR de tailandés presenta dificultades específicas (sin separación de palabras, diacríticos complejos, tablas densas) que los modelos genéricos resuelven con menor precisión. OpenThai2.1 ofrece una alternativa de 0,6B parámetros que, según la documentación del autor, supera en precisión a Typhoon OCR V2 0.8B en documentos tailandeses con tablas y en texto impreso tailandés, manteniendo compatibilidad con el stack de despliegue de Nemotron Parse (vLLM y `DocumentParser`). El repositorio acumula más de 150.000 descargas y 72 likes en Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal image-text-to-text (Nemotron Parse) |
| Parametros totales | 630.800.504 (aproximadamente 0,63B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (la configuración de ejemplo de vLLM usa `--max-model-len 16384`) |
| Tipos de cuantizacion | No disponible explícitamente; el repo incluye pesos en safetensors y ONNX |
| Idiomas soportados | Tailandés (th) e inglés (en) |
| Licencia | openmdw-1.1 (etiquetada como "other" en el Hub) |
| Formato de pesos | safetensors y ONNX |
| Tamano del repositorio | 7,8 GB |
| Modelo base | nvidia/Nemotron-3.5-Parse |
| Pipeline | image-text-to-text |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de NVIDIA Nemotron-3.5-Parse, un modelo multimodal de tipo image-text-to-text diseñado específicamente para parsing de documentos. Mantiene las capacidades estructurales del base: detección de cajas de layout, clasificación de bloques, orden de lectura y generación de Markdown con tablas en HTML. El ajuste fino realizado por iApp adapta estos componentes al tailandés y al inglés, conservando el stack de servicio (vLLM y `DocumentParser`) para que el modelo pueda desplegarse donde lo hace Parse.

Los datos de entrenamiento no están detallados en la información disponible, salvo la mención a 9.000 fotografías simuladas de móvil en ángulos pronunciados y pantallas fotografiadas empleadas en la versión 2.2 de la familia. El modelo incorpora decodificación especulativa mediante DFlash2 de NVIDIA (un block drafter de 32 tokens incluido en el directorio `dflash2/`), que según el autor acelera la inferencia aproximadamente 3× respecto al modo sin drafting, sin degradar la precisión. También soporta un modo opcional de orientación y enderezado de fotografías mediante modelos auxiliares (UVDoc para dewarping y OpenThai2.2-OCR-Text para rotación).

## Capacidades

- Conversión de páginas de documentos (escaneos, PDF, capturas de pantalla y fotos de móvil) a Markdown estructurado.
- Extracción de tablas como HTML con atributos `rowspan` y `colspan`.
- Representación de fórmulas matemáticas como `$$...$$` (aunque es el punto más débil del modelo según el autor).
- Detección de cajas de layout y clasificación de bloques, devueltos en orden de lectura.
- Procesamiento de documentos en tailandés e inglés, con especial énfasis en texto impreso tailandés.
- Soporte opcional de orientación automática de páginas (rotación de fotos giradas o invertidas) y enderezado de fotos curvadas o inclinadas.
- Compatibilidad con decodificación especulativa DFlash2 para acelerar la inferencia.
- Integración con el stack de Nemotron Parse (`DocumentParser`, vLLM con `--trust-remote-code`).
- Modo conversacional declarado en los tags del Hub.

## Casos de uso

- Digitalización de archivos administrativos tailandeses: el modelo convierte escaneos de documentos oficiales con tablas en Markdown estructurado, preservando la estructura de filas y columnas mediante HTML, lo que facilita su posterior indexación en sistemas de búsqueda o bases de datos.
- Extracción de tablas de informes financieros: gracias a la representación HTML con `rowspan` y `colspan`, es adecuado para pipelines que necesitan reconstruir tablas complejas de balances o facturas en tailandés sin perder la estructura original.
- Procesamiento de fotos de documentos tomadas con móvil: con las opciones de orientación y enderezado activadas, el modelo puede procesar fotos inclinadas o giradas, lo que resulta útil en aplicaciones de captura documental en campo.
- Pipeline de OCR en producción con vLLM: el modelo se sirve con `vllm serve` y el cliente `DocumentParser`, permitiendo integrarlo en servicios de parsing documental con latencias del orden de 0,5 s por página en una H100 con DFlash2.
- Indexación de corpus documentales para RAG: al generar Markdown limpio con bloques clasificados y orden de lectura, el modelo sirve como etapa previa a la fragmentación (chunking) y vectorización en sistemas de recuperación aumentada.
- Digitalización de documentación técnica en tailandés e inglés: al soportar ambos idiomas, puede procesar manuales o especificaciones bilingües y producir una salida Markdown unificada.
- Automatización de extracción de datos de formularios y recibos: la clasificación de bloques y el orden de lectura permiten localizar campos concretos en documentos estructurados.

## Benchmarks y rendimiento

Los datos publicados en la model card comparan OpenThai2.2 0.6B (versión posterior a la 2.1 de esta ficha) con Typhoon OCR V2 0.8B. Se reproducen a continuación como referencia del rendimiento de la familia:

| Benchmark | OpenThai2.2 0.6B | Typhoon OCR V2 0.8B | Resultado |
|---|---|---|---|
| Documentos tailandeses con tablas | 95,0 | 89,0 | Victoria (+6,0) |
| Texto impreso tailandés (12 conjuntos) | 90,55 | 85,06 | Victoria (+5,5) |
| ThaiOCRBench tables | 67,9 | 67,9 | Empate |
| Fotos de móvil (MDPBench) | 86,1 | 84,7 | Empate |
| Fotos solo en tailandés | 84,4 | 81,0 | Empate |
| Páginas fallidas | 0 de 2.270 | No disponible | — |
| Velocidad, una página a la vez | 0,51 s | 1,71 s | 3,4× más rápido |
| Velocidad, 16 páginas a la vez | 2,35 s | 4,70 s | 2,0× más rápido |

Según el autor, Typhoon OCR V2 0.8B supera a OpenThai en benchmarks de inglés y fórmulas: olmOCR-bench 81,7 frente a 72,4 y OmniDocBench v1.6 89,4 frente a 77,9. Las mediciones de velocidad se realizaron en una H100 con decodificación especulativa (DFlash2 para OpenThai, EAGLE-3 para Typhoon).

Para la versión 2.1 (la de esta ficha), la model card de 2.2 indica los valores previos: documentos tailandeses con tablas 94,0, texto tailandés 90,24 y ThaiOCRBench tables 69,5.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 630,8 millones de parámetros, en FP16 el modelo ocupa aproximadamente 1,3 GB de pesos, más el overhead de vLLM y del procesador de imagen.
- GPU recomendadas: el autor reporta mediciones en H100; no se especifican otras GPU en la información disponible.
- Cabe en GPU de consumo: no confirmado en la documentación; por tamaño de parámetros sería viable en GPU con 8-16 GB de VRAM, pero no hay datos oficiales de despliegue en consumer GPU.
- Opciones de despliegue: vLLM (Linux nativo, Windows bajo WSL2) con `--trust-remote-code`; el repo incluye pesos ONNX; el cliente es `DocumentParser` del paquete `nemotron_parse`.
- Latencia y throughput: 0,51 s por página en una H100 con DFlash2 (32 tokens especulativos); aproximadamente 1,5 s con el draft head integrado de un token y 2,6 s sin drafting. En procesamiento por lotes de 16 páginas: 2,35 s.
- Coste adicional de preprocesado opcional: rotación ~0,7 s de CPU por foto de 12 megapíxeles; enderezado ~0,45 s.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (docs tailandeses con tablas) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OpenThai2.1-OCR-Markdown | 0,63B | No disponible | 94,0 (versión 2.1) | openmdw-1.1 | Hugging Face (iapp) |
| Typhoon OCR V2 0.8B | 0,8B | No disponible | 89,0 | No disponible | No disponible en la información |
| NVIDIA Nemotron-3.5-Parse | No disponible | No disponible | Modelo base | No disponible | Hugging Face (nvidia) |

El modelo base Nemotron-3.5-Parse es la referencia directa; OpenThai añade el ajuste para tailandés. Frente a Typhoon OCR V2 0.8B, OpenThai gana en documentos tailandeses con tablas y texto impreso tailandés, empata en ThaiOCRBench tables y MDPBench, y pierde en inglés y fórmulas.

## Limitaciones y advertencias

- Las fórmulas matemáticas son el punto más débil del modelo según el propio autor (OmniDocBench v1.6 de 77,9 frente a 89,4 de Typhoon).
- El rendimiento en inglés y en benchmarks con muchas fórmulas es inferior al de Typhoon OCR V2 0.8B.
- El modelo está especializado en tailandés e inglés; no se declara soporte para otros idiomas.
- La licencia openmdw-1.1 está etiquetada como "other" en el Hub; es necesario revisar los términos en https://openmdw.ai/license/1-1/ antes de uso comercial.
- Requiere `--trust-remote-code` en vLLM, lo que implica ejecutar código personalizado del repositorio.
- Las versiones de vLLM con DFlash2 nativo pueden devolver el carácter tailandés ำ como dos caracteres; `DocumentParser` lo recompone con `standard_output=True`.
- La decodificación especulativa DFlash2 requiere una build de vLLM 0.34.0 o superior y un entorno separado sin el extra `[vllm]` del paquete.
- La ruta del directorio del modelo no debe contener la palabra "dflash", ya que vLLM infiere el método de drafting a partir de la ruta.
- Las opciones de orientación y enderezado están desactivadas por defecto y añaden dependencias (onnxruntime, opencv-python-headless, pyclipper) y tiempo de CPU.
- No se han publicado datos de sesgos del modelo en la información disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/iapp/OpenThai2.1-OCR-Markdown-20261118
- Licencia openmdw-1.1: https://openmdw.ai/license/1-1/
- Guía de ejecución (inglés): https://iapp.co.th/en/blog/openthai2p0-ocr-how-to-run
- Guía de ejecución (tailandés): https://iapp.co.th/blog/openthai2p0-ocr-how-to-run
- Guía de ejecución (chino): https://iapp.co.th/zh-CN/blog/openthai2p0-ocr-how-to-run
- Modelo base: https://huggingface.co/nvidia/Nemotron-3.5-Parse
- Modelo auxiliar de orientación: https://huggingface.co/iapp/OpenThai2.2-OCR-Text-20261127
- Modelo auxiliar de enderezado (UVDoc ONNX): https://huggingface.co/PaddlePaddle/UVDoc_onnx
- Referencia arXiv citada en tags: arxiv:2611.27494
