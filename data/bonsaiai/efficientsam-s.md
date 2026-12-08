# bonsaiai/EfficientSAM-S

## Resumen

EfficientSAM-S es un modelo de segmentación de imágenes basado en la arquitectura EfficientSAM, desarrollado originalmente por el equipo de Yunyang Xiong y publicado en el repositorio `yunyangx/EfficientSAM`. Este modelo concreto, alojado bajo el identificador `bonsaiai/EfficientSAM-S`, es una conversión y cuantización del modelo original realizada por bonsaiai para ejecutarse sobre unidades de procesamiento neuronal (NPU) específicas: AMD Ryzen AI (XDNA2), Apple Neural Engine y CPU mediante Core ML. No se trata de un modelo en formato transformers, llama.cpp u ONNX, sino de artefactos empaquetados para el runtime propio de bonsaiai.

El modelo resuelve la tarea de generación de máscaras de segmentación (pipeline `mask-generation`), es decir, dado un prompt de puntos o cajas sobre una imagen, produce máscaras binarias que delimitan objetos. EfficientSAM-S emplea un backbone ViT-Small, lo que lo sitúa en la variante más ligera de la familia EfficientSAM, con un coste computacional aproximadamente tres veces mayor que la variante EfficientSAM-Ti pero con máscaras de mayor fidelidad.

La relevancia de esta ficha reside en que el repositorio no contiene los pesos en un formato convencional, sino exportaciones compiladas para NPUs concretas. El tamaño del repositorio es de 0,2 GB y la licencia es Apache 2.0, heredada del modelo original. No se dispone de información sobre idiomas soportados ni sobre benchmarks en la información proporcionada.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | EfficientSAM con backbone ViT-Small (encoder de imagen) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, no de texto) |
| Tipos de cuantizacion | fp16 (exportaciones `coreai` y `coreml`); cuantización para NPU AMD XDNA2 (IRON) |
| Idiomas soportados | no disponible (modelo de visión, sin procesamiento de lenguaje) |
| Licencia | Apache 2.0 |
| Formato de pesos | Core AI (`coreai`), Core ML (`.mlpackage`), exportación IRON para AMD XDNA2 (`.amd-npu2`), archivos `.onnxpart` auxiliares |

## Arquitectura y entrenamiento

EfficientSAM-S sigue la arquitectura EfficientSAM, que combina un encoder de imagen ViT-Small con un decoder ligero de máscaras inspirado en el paradigma de Segment Anything (SAM). La innovación principal de EfficientSAM es el uso de destilación de características desde un SAM más grande (ViT-H) hacia un backbone ViT-Small, lo que permite obtener máscaras de calidad cercana a SAM con una fracción del coste computacional. El modelo original fue entrenado sobre el dataset SA-1B, aunque los detalles exactos de composición y número de tokens de entrenamiento no se especifican en la información proporcionada.

Esta versión concreta no incluye el proceso de entrenamiento, sino únicamente la conversión y cuantización de los pesos originales (commit `1cf49585c39567bfc49e991ab8eb31f491ad4877`) a formatos ejecutables en NPU. Las exportaciones incluyen un encoder a resolución 1024 (fp16) para Core AI y Core ML, y una exportación IRON para AMD XDNA2. No se documentan innovaciones adicionales más allá de la cuantización y el empaquetado para NPU.

## Capacidades

- Generación de máscaras de segmentación de imágenes a partir de prompts de puntos o cajas.
- Segmentación de objetos individuales y generación de máscaras múltiples (mask generation).
- Ejecución en NPU de AMD Ryzen AI (XDNA2: Strix Point y posteriores) mediante exportación IRON.
- Ejecución en Apple Neural Engine (todos los Mac con Core AI, macOS 27 o posterior) mediante exportación Core AI.
- Ejecución en CPU mediante Core ML en cualquier sistema operativo soportado por bonsaiai.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües (es un modelo puramente visual).
- No dispone de modo thinking, visión generativa ni audio.

## Casos de uso

- Segmentación interactiva en herramientas de edición de imagen: el modelo permite al usuario hacer clic sobre un objeto y obtener una máscara precisa, ejecutándose en la NPU del portátil sin necesidad de GPU dedicada, lo que habilita edición en tiempo real en equipos con AMD Ryzen AI o Apple Silicon.
- Automatización de flujos de recorte en pipelines de diseño gráfico: integrado en un script que procesa lotes de imágenes, el modelo genera máscaras para cada objeto detectado y las exporta como capas separadas, aprovechando la ejecución en CPU vía Core ML para servidores sin NPU.
- Preprocesado para modelos de visión downstream: las máscaras generadas pueden alimentar tareas de segmentación semántica, detección de objetos o eliminación de fondo, actuando como un paso rápido de propuesta de regiones en un pipeline más amplio.
- Anotación asistida de datasets: el modelo acelera el etiquetado manual al pregenerar máscaras que el anotador solo debe corregir, desplegado en estaciones de trabajo con NPU AMD o Apple Neural Engine para reducir la latencia por imagen.
- Segmentación en aplicaciones de realidad aumentada: al ejecutarse en la NPU del dispositivo (Ryzen AI o Apple Neural Engine), permite separar al sujeto del fondo en tiempo real sin enviar imágenes a la nube, preservando la privacidad.
- Procesamiento de imágenes médicas o industriales en entornos con CPU: la exportación Core ML permite ejecutar el modelo en cualquier sistema operativo sin NPU, facilitando su integración en servidores convencionales para tareas de segmentación de regiones de interés.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica (el modelo se ejecuta en NPU o CPU; no se especifica VRAM para GPU).
- Memoria en ejecución: 0,45 GB en AMD Ryzen AI NPU (XDNA2); 0,5 GB en Apple Neural Engine; sin dato para CPU.
- Descarga: 0,07 GB para AMD XDNA2; 0,06 GB para Apple Neural Engine; sin dato para CPU.
- Memoria mínima de máquina: 16 GB para las variantes NPU (AMD XDNA2 y Apple Neural Engine).
- GPU recomendadas: no aplica; el modelo está diseñado para NPU (AMD XDNA2, Apple Neural Engine) y CPU (Core ML).
- ¿Cabe en GPU consumer? No aplica; no se distribuyen pesos en formato GPU convencional (safetensors, GGUF).
- Opciones de despliegue: exclusivamente mediante el runtime bonsaiai (`bonsaiai-image segment -m EfficientSAM-S`). No es compatible con vLLM, llama.cpp, Ollama, TGI ni transformers.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| EfficientSAM-S (esta versión) | no disponible (ViT-Small) | no aplica | no disponible | Apache 2.0 | Solo runtime bonsaiai (NPU/CPU) |
| EfficientSAM-S original (`yunyangx/EfficientSAM`) | no disponible (ViT-Small) | no aplica | no disponible en la información | Apache 2.0 | Pesos originales en Hugging Face |
| EfficientSAM-Ti | no disponible (ViT-Tiny) | no aplica | no disponible en la información | Apache 2.0 | Pesos originales en Hugging Face |
| Segment Anything (SAM) ViT-H | no disponible | no aplica | no disponible en la información | Apache 2.0 | Pesos originales en Meta |

No se dispone de datos de rendimiento comparativo en la información proporcionada. La comparativa se limita a aspectos de licencia y disponibilidad de formato.

## Limitaciones y advertencias

- El modelo solo funciona con el runtime bonsaiai; no es compatible con transformers, llama.cpp, ONNX ni otras herramientas estándar. El `config.json` incluido no es un config de transformers.
- Los archivos están cuantizados y compilados para NPUs específicas; la calidad de las máscaras puede diferir de la del modelo original en fp32.
- No se proporcionan datos sobre sesgos del modelo; al ser un modelo de segmentación visual, los sesgos potenciales estarían en el dataset SA-1B subyacente, no documentados aquí.
- Riesgo de alucinación: no aplica en el sentido generativo, pero puede producir máscaras incorrectas en objetos ambiguos o de bajo contraste.
- Limitaciones de idioma: no aplica (modelo sin texto).
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero la licencia del modelo original debe respetarse; la conversión deriva de los pesos originales y mantiene la misma licencia.
- La memoria mínima de máquina indicada es de 16 GB para las variantes NPU, lo que excluye equipos con menos RAM.
- La compatibilidad con Windows a través de XRT para AMD XDNA2 no está verificada según la model card.
- No se especifican latencias ni throughput, lo que dificulta evaluar su idoneidad en producción en tiempo real.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/bonsaiai/EfficientSAM-S
- Modelo base original: https://huggingface.co/yunyangx/EfficientSAM
- Repositorio del runtime bonsaiai: https://github.com/shibukawa/bonsaiai
- Licencia del modelo original: https://github.com/yformer/EfficientSAM/blob/main/LICENSE
- Commit del modelo base: `1cf49585c39567bfc49e991ab8eb31f491ad4877`
