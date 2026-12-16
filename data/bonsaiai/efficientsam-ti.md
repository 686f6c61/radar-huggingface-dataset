# bonsaiai/EfficientSAM-Ti

## Resumen

EfficientSAM-Ti es una variante del modelo EfficientSAM de Meta AI (repositorio original `yunyangx/EfficientSAM`) orientada a la generación de máscaras de segmentación a partir de indicaciones puntuales o de caja, es decir, el mismo paradigma de "promptable segmentation" de Segment Anything. El modelo emplea un backbone ViT-Tiny que procesa imágenes de 1024 x 1024 píxeles y cuenta con aproximadamente 10 millones de parámetros, lo que lo sitúa en la gama ultraligera dentro de la familia de modelos de segmentación.

El repositorio `bonsaiai/EfficientSAM-Ti` no contiene los pesos originales en formato estándar, sino una conversión cuantizada y empaquetada específicamente para su ejecución en NPUs mediante la librería `bonsaiai`. Incluye exportaciones para AMD XDNA2 (Ryzen AI), Apple Neural Engine (Core AI), Qualcomm Hexagon (a través de ggml) y CPU (Core ML). No es un modelo compatible con transformers, llama.cpp ni ONNX Runtime de forma directa: requiere el runtime propietario `bonsaiai`.

Su relevancia radica en demostrar que modelos de segmentación de 10 millones de parámetros pueden ejecutarse íntegramente en aceleradores de IA integrados en portátiles y dispositivos de consumo, con descargas de apenas 30 MB y un consumo de memoria de 0,4-0,5 GB, lo que habilita segmentación interactiva local sin depender de GPU dedicada ni de servicios en la nube.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ViT-Tiny (Vision Transformer) para segmentación promptable; encoder de imagen a 1024 x 1024 |
| Parametros totales | 6.912.448 (~10M según la model card) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de visión, no de texto) |
| Tipos de cuantizacion | FP16 (exportaciones Core AI / Core ML); cuantización específica para NPU AMD y ggml-hexagon no detallada |
| Idiomas soportados | no disponible (modelo de visión, sin componente lingüístico) |
| Licencia | Apache 2.0 |
| Formato de pesos | Formatos propietarios de `bonsaiai`: IRON (AMD NPU), Core AI, Core ML `.mlpackage`, ggml-hexagon (GGUF) |
| Tarea (pipeline) | mask-generation |
| Modelo base | yunyangx/EfficientSAM (commit 1cf49585c39567bfc49e991ab8eb31f491ad4877) |
| Tamaño del repositorio | 0,1 GB |
| Descarga por máquina | ~0,03 GB |
| Memoria en ejecución | 0,4-0,5 GB |

## Arquitectura y entrenamiento

EfficientSAM-Ti se basa en la arquitectura EfficientSAM, que emplea un Vision Transformer de tamaño Tiny (ViT-Tiny) como encoder de imagen y un decodificador de máscaras que responde a indicaciones (puntos o cajas) para producir la máscara del objeto seleccionado. La resolución de entrada es de 1024 x 1024 píxeles. El modelo original fue desarrollado por Meta AI (repositorio `yformer/EfficientSAM`) y se distribuye bajo licencia Apache 2.0.

Este repositorio concreto es una conversión cuantizada realizada por `bonsaiai` a partir de los pesos originales, empaquetada para ejecutarse en NPUs sin necesidad de conversión previa por parte del usuario. No se dispone en la información proporcionada de detalles sobre el dataset de entrenamiento, el número de tokens o imágenes vistas, ni sobre si se aplicaron técnicas de ajuste fino como RLHF o DPO (no aplicables habitualmente a modelos de segmentación). Tampoco se documentan innovaciones técnicas adicionales más allá de las propias de EfficientSAM (destilación desde SAM para reducir el coste computacional manteniendo la calidad de segmentación).

## Capacidades

- Segmentación de imágenes a partir de indicaciones: genera la máscara del objeto señalado por un punto o delimitado por una caja.
- Segmentación promptable al estilo Segment Anything (SAM): el usuario proporciona la indicación y el modelo devuelve la máscara correspondiente.
- Procesamiento de imágenes a resolución 1024 x 1024 píxeles.
- Ejecución en NPUs de consumo: AMD Ryzen AI (XDNA2, Strix Point y posteriores), Apple Neural Engine (macOS 27 o superior con Core AI), Qualcomm Hexagon (Windows on Arm, vía ggml) y CPU (Core ML).
- No soporta generación de texto, razonamiento, código, matemáticas, tool calling, agentes ni capacidades multilingües: es exclusivamente un modelo de visión para segmentación.
- No dispone de modo de razonamiento ni etiquetas think.

## Casos de uso

- Edición de imágenes en local: un usuario selecciona un objeto con un clic o una caja y obtiene su máscara para recortarlo o aplicar efectos, ejecutándose en la NPU del portátil con 0,4-0,5 GB de memoria y sin conexión a internet.
- Herramientas de recorte automático en aplicaciones de escritorio: integración en software de fotografía o diseño para separar sujetos del fondo en macOS (Core AI), Windows on Arm (Hexagon) o Linux con Ryzen AI (XDNA2).
- Segmentación interactiva en dispositivos de consumo: aplicaciones de anotación de imágenes donde el usuario refina máscaras con indicaciones sucesivas, aprovechando la baja latencia de la NPU y la descarga de solo 30 MB.
- Preprocesado en pipelines de visión por computador: generación de máscaras previas para tareas posteriores (detección, clasificación, seguimiento) en entornos con recursos limitados, ejecutando el modelo en CPU mediante Core ML cuando no hay NPU disponible.
- Prototipado de aplicaciones de segmentación sin GPU: investigadores y desarrolladores que necesitan probar flujos de segmentación promptable en portátiles estándar con 8 GB de RAM, sin depender de CUDA ni de servicios en la nube.
- Automatización de tareas de recorte en lote: procesamiento por lotes de imágenes para extraer sujetos en flujos de trabajo de comercio electrónico o catalogación, donde el bajo consumo de memoria permite ejecutar el modelo junto a otras tareas en la misma máquina.
- Evaluación de despliegue en NPU: caso de uso meta, útil para equipos que quieran validar el runtime `bonsaiai` y comparar el rendimiento de segmentación entre XDNA2, Neural Engine y Hexagon antes de adoptar la herramienta en producción.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card remite a la ficha del modelo original (`yunyangx/EfficientSAM`) para conocer su calidad de segmentación, pero no incluye métricas propias (mIoU, latencia, throughput) de esta conversión cuantizada.

## Requisitos de hardware

- VRAM/RAM estimada: 0,4 GB en AMD Ryzen AI NPU (XDNA2); 0,5 GB en Apple Neural Engine y Qualcomm Hexagon; memoria no especificada para CPU.
- Máquina mínima: 8 GB de memoria en los tres casos con NPU (AMD, Apple, Qualcomm).
- GPU recomendadas: no aplica; el modelo está diseñado para NPUs integradas, no para GPU dedicadas. No se documenta soporte para A100, H100 ni RTX.
- Cabe en hardware de consumo: sí, en portátiles con AMD Ryzen AI (Strix Point o posterior), cualquier Mac con Core AI (macOS 27+) y dispositivos Windows on Arm con Qualcomm Hexagon. También en CPU de cualquier sistema operativo soportado por `bonsaiai`.
- Opciones de despliegue: exclusivamente mediante la librería `bonsaiai` (comando `bonsaiai-image segment -m EfficientSAM-Ti`). No es compatible con vLLM, llama.cpp, Ollama, TGI, transformers ni ONNX Runtime.
- Descarga: ~0,03 GB por máquina (solo se descarga la carpeta correspondiente al NPU detectado).
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Resolución | Licencia | Despliegue en NPU | Disponibilidad |
|---|---|---|---|---|---|
| EfficientSAM-Ti (bonsaiai) | ~6,9M (10M según card) | 1024 x 1024 | Apache 2.0 | Sí (AMD XDNA2, Apple ANE, Hexagon, CPU) | Hugging Face, runtime bonsaiai |
| EfficientSAM original (yunyangx) | ~10M (ViT-Tiny) | 1024 x 1024 | Apache 2.0 | No (requiere conversión) | Hugging Face, PyTorch |
| Segment Anything (SAM) ViT-B | ~91M | 1024 x 1024 | Apache 2.0 | No de forma nativa | Meta AI, Hugging Face |
| MobileSAM | ~9,8M | 1024 x 1024 | Apache 2.0 | No de forma nativa | GitHub, Hugging Face |

La ventaja diferencial de esta variante frente al EfficientSAM original y a MobileSAM es el empaquetado listo para NPU con descargas de 30 MB y consumo de 0,4-0,5 GB, a costa de depender del runtime `bonsaiai` y de no ofrecer pesos en formato estándar (safetensors, ONNX o PyTorch).

## Limitaciones y advertencias

- Dependencia total del runtime `bonsaiai`: los archivos no funcionan con transformers, llama.cpp ni ONNX Runtime; el `config.json` incluido es la lista de contenidos de bonsaiai, no una configuración de transformers.
- Modelo exclusivamente de segmentación: no genera texto, no razona, no soporta tool calling ni agentes; no debe evaluarse con benchmarks de lenguaje.
- Calidad de segmentación no verificada en esta conversión: al ser una versión cuantizada, puede haber degradación respecto al EfficientSAM original; no se publican métricas.
- Cobertura de plataformas desigual: Linux verificado en AMD XDNA2; Windows a través de XRT "no comprobado todavía"; Apple requiere macOS 27 o superior; Hexagon requiere Windows on Arm.
- En Mac sin carpeta específica de su chip (`coreai-<chip>`), la primera ejecución compila el modelo, lo que añade latencia inicial.
- Licencia Apache 2.0 permite uso comercial, pero la conversión deriva de los pesos originales y hereda la misma licencia; conviene conservar avisos de atribución.
- Sesgos y alucinaciones: no aplican en el sentido habitual de modelos de lenguaje, pero la segmentación puede fallar en objetos ambiguos, escenas densas o resoluciones muy distintas de 1024 x 1024.
- Sin información sobre idiomas ni datos de entrenamiento: no se puede evaluar sesgo demográfico ni de dominio de las imágenes.
- Repositorio con muy poca tracción (69 descargas, 0 likes en el momento de la consulta): menor probabilidad de soporte comunitario y de actualizaciones.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/bonsaiai/EfficientSAM-Ti
- Modelo base: https://huggingface.co/yunyangx/EfficientSAM
- Repositorio EfficientSAM (código y licencia): https://github.com/yformer/EfficientSAM
- Licencia Apache 2.0 del modelo original: https://github.com/yformer/EfficientSAM/blob/main/LICENSE
- Runtime bonsaiai: https://github.com/shibukawa/bonsaiai
