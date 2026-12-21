# Extempo/sam2.1-tiny

## Resumen

Extempo/sam2.1-tiny es una copia sin modificaciones del export a Core ML que Apple publicó de SAM 2.1 Tiny, el modelo de segmentación de imágenes y vídeo de Meta AI. Lo mantiene el usuario Extempo con un único propósito: que su aplicación de macOS pueda descargarlo desde Ajustes ▸ Modelos y utilizarlo en la función "Clean Selection (Tiny, live)", que limpia los bordes de una selección sobre una imagen en reproducción.

No es un modelo de lenguaje ni un modelo generativo de texto: es un modelo de segmentación guiado por prompts (puntos, cajas o máscaras) que produce máscaras binarias de alta calidad. La variante Tiny de SAM 2.1 es la más pequeña de la familia y está pensada para inferencia en tiempo real en hardware de consumo, lo que explica su empaquetado en Core ML con pesos en FLOAT16.

El repositorio ocupa aproximadamente 0,1 GB, no tiene descargas ni likes registrados y se publicó en diciembre de 2026. Su interés práctico es limitado fuera del ecosistema Apple: sirve como ejemplo de distribución de un modelo de segmentación empaquetado en `.mlpackage` para macOS e iOS, y como referencia de los ficheros y hashes que componen el export oficial de Apple.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SAM 2.1 (encoder de imagen tipo transformer + prompt encoder + mask decoder), exportada a Core ML |
| Parametros totales | No disponible de forma explícita; los pesos suman aproximadamente 79,4 MB en FLOAT16 (unos 39,7 M de parámetros equivalentes) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de visión, no de texto) |
| Tipos de cuantizacion | FLOAT16 (pesos en `weight.bin` de los tres `.mlpackage`) |
| Idiomas soportados | No disponible (modelo de visión, sin componente de lenguaje) |
| Licencia | Apache 2.0 |
| Formato de pesos | Core ML (`.mlpackage` con `model.mlmodel` y `weight.bin`) |
| Pipeline | `mask-generation` |
| Libreria | `coreml` |
| Tamano del repositorio | 0,1 GB |
| Modelo base | `apple/coreml-sam2.1-tiny` (commit `39ae0a8a83e5e6cd196e804bf7cccc5f8171f306`) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura SAM 2.1 de Meta AI, diseñada para segmentación "promptable" de imágenes y vídeo. Se descompone en tres módulos que en este export se distribuyen como tres paquetes Core ML independientes: un image encoder (`SAM2_1TinyImageEncoderFLOAT16.mlpackage`, 67,07 MB de pesos), un prompt encoder (`SAM2_1TinyPromptEncoderFLOAT16.mlpackage`, 2,10 MB) y un mask decoder (`SAM2_1TinyMaskDecoderFLOAT16.mlpackage`, 10,22 MB). El image encoder calcula embeddings de la imagen; el prompt encoder codifica puntos, cajas o máscaras de entrada; y el mask decoder fusiona ambos para producir la máscara de salida.

Los datos de entrenamiento originales corresponden al conjunto SA-V de Meta, publicado bajo CC BY 4.0 según la model card. No se detallan en la información disponible el número de tokens, la composición del dataset ni si hubo etapas de ajuste fino con RLHF o DPO, algo por otra parte esperable en un modelo de segmentación y no de lenguaje. La innovación relevante de esta copia no es algorítmica sino de despliegue: el export de Apple a Core ML en FLOAT16 permite ejecutar el modelo con el runtime nativo de Apple (Core ML / Neural Engine) en macOS, sin dependencias de PyTorch.

## Capacidades

- Segmentación de imágenes guiada por prompts: puntos positivos y negativos, cajas delimitadoras y máscaras previas.
- Generación de máscaras de objetos con bordes limpios, orientada a selección interactiva en tiempo real.
- Segmentación de vídeo con propagación de máscaras entre fotogramas (capacidad propia de SAM 2.1; la model card solo describe el uso en imagen en reproducción dentro de la app Extempo).
- Ejecución en el runtime Core ML de Apple, con aceleración por Neural Engine y GPU en chips Apple Silicon.
- No soporta generación de texto, razonamiento, código, matemáticas, tool calling, agentes ni capacidades multilingües: es exclusivamente un modelo de visión.
- No dispone de modo de razonamiento ni de etiquetas think.

## Casos de uso

- Selección interactiva de objetos en aplicaciones de edición de imagen en macOS: el modelo recibe un clic o una caja del usuario y devuelve una máscara con bordes limpios en milisegundos, aprovechando el image encoder de 67 MB y el decodificador de 10 MB.
- Limpieza de bordes en vídeo en reproducción: es el uso declarado por Extempo ("Clean Selection (Tiny, live)"), donde la máscara se recalcula por fotograma sobre la imagen que se está mostrando.
- Recorte automático de productos en herramientas de catálogo: se pasa una caja delimitadora y se obtiene la máscara del producto para generar fondos transparentes.
- Rotoscopia asistida en flujos de posproducción: el usuario marca el objeto en el primer fotograma y SAM 2.1 propaga la máscara en los siguientes, reduciendo el trabajo manual.
- Anotación de datasets de visión por computador: generación de máscaras pseudoetiquetadas para entrenar modelos de segmentación semántica o de instancias.
- Segmentación médica o industrial como paso previo de análisis: separar regiones de interés en imágenes de microscopio o de inspección visual antes de medir áreas o contar objetos.
- Integración en apps iOS/iPadOS: al estar en Core ML, el mismo paquete puede embeberse en una app Swift sin servidor de inferencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card no incluye métricas de segmentación (mIoU, J&F, precisión de máscara) ni comparativas con otras variantes de SAM 2.1.

## Requisitos de hardware

- VRAM/RAM estimada: los pesos suman unos 79,4 MB en FLOAT16; en ejecución hay que añadir las activaciones del image encoder, por lo que el consumo real de memoria es mayor pero sigue siendo apto para dispositivos de gama media.
- GPU recomendadas: no aplica en el sentido de CUDA; el modelo está empaquetado para Core ML y se ejecuta en Apple Silicon (M1 y posteriores) y en chips A-series compatibles con Core ML.
- Cabe en hardware de consumo: sí, es la variante Tiny de SAM 2.1 y está diseñada para inferencia en tiempo real en dispositivos Apple.
- Opciones de despliegue: runtime Core ML en macOS/iOS. No se distribuyen pesos en GGUF, safetensors ni formatos para vLLM, llama.cpp, Ollama o TGI, ya que no es un modelo de lenguaje.
- Latencia y throughput: no disponibles en la información proporcionada; la model card solo indica que se usa en modo "live" sobre vídeo en reproducción.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Extempo/sam2.1-tiny | ~39,7 M equivalentes (79,4 MB FLOAT16) | No aplica | No disponible | Apache 2.0 | Core ML, copia de apple/coreml-sam2.1-tiny |
| apple/coreml-sam2.1-tiny | Idénticos (es el original) | No aplica | No disponible | Apache 2.0 | Core ML |
| SAM 2.1 (variantes Small, Base, Large de Meta) | Mayores que Tiny; cifras no disponibles en la información | No aplica | No disponible | Apache 2.0 | PyTorch en facebookresearch/sam2 |
| SAM 2.1 Tiny original (PyTorch) | Mismos pesos que el export Core ML | No aplica | No disponible | Apache 2.0 | PyTorch en facebookresearch/sam2 |

La comparativa se limita a variantes de la misma familia porque no se han proporcionado datos de modelos alternativos de segmentación promptable (por ejemplo, variantes de SAM 1 o modelos de segmentación de terceros).

## Limitaciones y advertencias

- Es una copia byte a byte del export de Apple; cualquier corrección o actualización debe venir del repositorio original `apple/coreml-sam2.1-tiny`.
- Solo funciona en el ecosistema Apple (Core ML). No es utilizable en Linux, Windows ni con runtimes de Python estándar sin conversión.
- No es un modelo de lenguaje: no genera texto, no razona y no admite prompts en lenguaje natural.
- La model card no documenta sesgos, tasas de alucinación ni límites de resolución de imagen; al ser un modelo de segmentación, el riesgo principal es una máscara incorrecta en objetos ambiguos u ocluidos.
- La licencia Apache 2.0 permite uso comercial, pero la atribución a Meta AI (SAM 2.1) y a Apple (export Core ML) debe mantenerse, y los datos de entrenamiento SA-V están bajo CC BY 4.0.
- El repositorio no tiene descargas ni likes y se publicó en diciembre de 2026; no hay garantía de mantenimiento por parte de Extempo.
- El uso declarado está acotado a la función "Clean Selection (Tiny, live)" de la app Extempo; no se documentan otros usos validados.

## Enlaces

- Hugging Face: https://huggingface.co/Extempo/sam2.1-tiny
- Repositorio original del export: https://huggingface.co/apple/coreml-sam2.1-tiny
- Código de SAM 2.1 (Meta AI): https://github.com/facebookresearch/sam2
- Commit de origen citado en la model card: `39ae0a8a83e5e6cd196e804bf7cccc5f8171f306`
