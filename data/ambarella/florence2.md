# Ambarella/Florence2

## Resumen

Florence-2 es un modelo fundacional de visión unificado que emplea aprendizaje basado en prompts para resolver una amplia gama de tareas de visión y visión-lenguaje con una única arquitectura y un único marco de entrenamiento. El repositorio `Ambarella/Florence2` distribuye la variante Florence-2-base, un modelo de aproximadamente 0,23 mil millones de parámetros (230M) que equilibra precisión y eficiencia computacional, y que soporta tareas como generación de descripciones de imágenes, respuesta visual a preguntas, detección de objetos, grounding y comprensión visual general.

El modelo original fue desarrollado por Microsoft y publicado en el paper "Advancing a Unified Representation for a Variety of Vision Tasks" (arXiv:2311.06242). Ambarella lo redistribuye en este repositorio en formato de pesos de 8 bits comprimidos para su despliegue en sus SoCs de visión (N1-655, X7, CV7, CV72 y CV75) mediante el SDK Cooper. La relevancia actual radica en que permite ejecutar un modelo vision-lenguaje de propósito general en hardware de borde con resolución de 3x768x768 (o 3x384x384 en CV75), algo poco común en esta categoría de dispositivos.

El repositorio ocupa 1,6 GB y se actualizó por última vez el 23 de diciembre de 2026. La información disponible sobre licencia, idiomas soportados y pipeline no está publicada en este repositorio, por lo que los datos correspondientes se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision foundation model unificado con aprendizaje basado en prompts (transformer multimodal, detalles internos no disponibles) |
| Parametros totales | Aproximadamente 0,23B (230M), segun la nomenclatura `florence2_0.23B` del repositorio |
| Parametros activos | No disponible (no es un modelo MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Pesos de 8 bits (8-bit weights) para los binarios de SoC; cuantizaciones adicionales no disponibles |
| Idiomas soportados | No disponible |
| Licencia | No disponible en este repositorio (el modelo original de Microsoft se publica bajo licencia MIT, pero no se confirma aqui) |
| Formato de pesos | PyTorch (repositorio `pytorch`); binarios `.tar.gz` con pesos de 8 bits para SoC Ambarella; safetensors y GGUF no disponibles |

## Arquitectura y entrenamiento

Florence-2 se presenta como un modelo fundacional visual unificado que utiliza aprendizaje basado en prompts: una sola arquitectura y un solo marco de entrenamiento resuelven múltiples tareas (captioning, VQA, detección, grounding, segmentación, entre otras) mediante instrucciones en lenguaje natural que seleccionan la tarea a ejecutar. La implementación de referencia está disponible en el repositorio `microsoft/Florence-2` de GitHub, y los pesos originales en `microsoft/Florence-2-base`.

Los detalles concretos de entrenamiento (número de tokens, composición del dataset, uso de RLHF o DPO, innovaciones como decodificación especulativa o atención lineal) no están disponibles en la información proporcionada. El paper asociado es arXiv:2311.06242. Esta distribución de Ambarella no aporta información adicional sobre el proceso de entrenamiento; únicamente especifica la resolución de entrada (3x768x768, o 3x384x384 en CV75) y la compresión a pesos de 8 bits para los distintos SoCs.

## Capacidades

- Generación de descripciones de imágenes (image captioning) mediante prompts en lenguaje natural.
- Respuesta visual a preguntas (visual question answering).
- Detección de objetos y grounding visual (localización de objetos descritos en texto).
- Comprensión visual de propósito general a través de prompts unificados.
- Soporte de múltiples tareas con una única arquitectura y marco de entrenamiento.
- Ejecución en hardware de borde Ambarella (N1-655, X7, CV7, CV72, CV75) mediante el SDK Cooper 3.0.0 y Cooper Foundry 3.0.
- Soporte de tool calling, agentes, razonamiento multi-paso, modo thinking, visión avanzada adicional, audio y capacidades multilingües: no disponible en la información proporcionada.

## Casos de uso

- Sistemas de videovigilancia en el borde: el modelo se ejecuta en SoCs Ambarella (N1-655, X7, CV7, CV72, CV75) con pesos de 8 bits, permitiendo generar descripciones de escenas y detectar objetos localmente sin enviar vídeo a la nube.
- Automoción y ADAS: la resolución de 3x768x768 (3x384x384 en CV75) y la detección/grounding visual permiten identificar y localizar objetos relevantes en la escena captada por la cámara del vehículo.
- Análisis de imágenes industriales: el modelo puede responder preguntas visuales sobre piezas o procesos y generar descripciones automáticas para control de calidad en línea.
- Asistentes de accesibilidad: generación de descripciones de imágenes en tiempo real para personas con discapacidad visual, ejecutándose en dispositivos de bajo consumo.
- Indexación y etiquetado automático de archivos multimedia: el captioning y el VQA permiten enriquecer metadatos de imágenes y vídeos en sistemas de gestión documental o bibliotecas de medios.
- Robótica de bajo consumo: el grounding visual y la detección de objetos sirven para que un robot identifique y localice objetivos descritos por el usuario mediante prompts de texto.
- Integración en pipelines de visión existentes: al soportar prompts unificados, se puede sustituir varios modelos especializados por uno solo, simplificando el despliegue en dispositivos con recursos limitados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con ~230M de parámetros, la inferencia en precisión completa requiere del orden de 1 GB de memoria, y con pesos de 8 bits aproximadamente 0,25 GB más las activaciones.
- GPU recomendadas: no se especifican en la información disponible; el destino principal son los SoCs Ambarella N1-655, X7, CV7, CV72 y CV75 con SDK Cooper 3.0.0 y Cooper Foundry 3.0.
- Compatibilidad con GPU de consumo: no disponible (no confirmada en la información proporcionada).
- Opciones de despliegue: SDK Cooper de Ambarella (versión 3.0.0), Cooper Foundry (versión 3.0) y la implementación de referencia de PyTorch `microsoft/Florence-2`; vLLM, llama.cpp, Ollama y TGI no están mencionados en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de rendimiento ni de especificaciones detalladas de modelos comparables en la información proporcionada; la comparativa queda como no disponible.

## Limitaciones y advertencias

- La licencia no está indicada en este repositorio; antes de usar el modelo en producción conviene verificar la licencia del modelo original de Microsoft (`microsoft/Florence-2-base`).
- Los idiomas soportados no están documentados en esta distribución; el comportamiento multilingüe no está garantizado.
- La longitud de contexto no está disponible, lo que limita la planificación de cargas de trabajo con prompts extensos.
- Los binarios distribuidos aquí están comprimidos a pesos de 8 bits y orientados a SoCs Ambarella específicos; no están garantizadas la compatibilidad ni la paridad de precisión con los pesos originales en PyTorch.
- Riesgo de alucinación y sesgos conocidos: no documentados en la información disponible; al ser un modelo de visión-lenguaje, debe validarse en el dominio de aplicación antes de desplegarlo.
- Este repositorio tiene 30 descargas y 0 likes, lo que sugiere una adopción muy limitada y poca validación comunitaria.
- El tamaño de repositorio (1,6 GB) incluye varios binarios de SoC; verificar el binario correcto antes del despliegue.

## Enlaces

- Repositorio de Hugging Face: https://huggingface.co/Ambarella/Florence2
- Paper: https://arxiv.org/abs/2311.06242
- Implementación de referencia: https://github.com/microsoft/Florence-2
- Pesos originales: https://huggingface.co/microsoft/Florence-2-base
- Binario N1-655: https://huggingface.co/Ambarella/Florence2/blob/main/n1-655_florence2_0.23B.tar.gz
- Binario X7: https://huggingface.co/Ambarella/Florence2/blob/main/x7_florence2_0.23B.tar.gz
- Binario CV7: https://huggingface.co/Ambarella/Florence2/blob/main/cv7_florence2_0.23B.tar.gz
- Binario CV72: https://huggingface.co/Ambarella/Florence2/blob/main/cv72_florence2_0.23B.tar.gz
- Binario CV75: https://huggingface.co/Ambarella/Florence2/blob/main/cv75_florence2_0.23B.tar.gz
