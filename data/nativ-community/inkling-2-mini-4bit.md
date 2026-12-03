# nativ-community/Inkling-2-Mini-4bit

## Resumen

Inkling-2-Mini-4bit es una exportación en formato MLX del modelo multimodal Inkling-2-Mini desarrollado por Thinking Machines Lab. Se trata de un transformer de arquitectura Mixture of Experts (MoE) con capacidad de procesar texto e imágenes y generar texto, cuantizado en 4 bits con modo affine y tamaño de grupo 64 para su ejecución eficiente en hardware Apple Silicon. El repositorio lo mantiene nativ-community, una comunidad de terceros que adapta pesos originales a ecosistemas alternativos.

El modelo original emplea una arquitectura poco convencional: 24 capas físicas de decodificador que ejecutan 48 visitas a través de un bucle intermedio (loop), lo que duplica efectivamente la profundidad de cómputo sin aumentar el número de capas almacenadas. Los pesos totales suman aproximadamente 26.400 millones de parámetros, con 72 proyecciones de expertos cuantizadas junto con módulos de atención, embedding y cabeza de salida (250 módulos en total). El resultado es un checkpoint de 15,355 GB distribuido en tres shards, más un draft especulativo DSpark de 0,636 GB incluido.

La relevancia de esta ficha radica en que permite ejecutar un modelo MoE multimodal de gran tamaño en equipos Apple con memoria unificada, algo que con pesos BF16 sería inviable en la mayoría de estaciones de trabajo consumer. No obstante, al derivarse de una reconstrucción intermedia en BF16 a partir de pesos ya cuantizados en origen (NVFP4/MXFP8), existe una pérdida de precisión acumulada que el autor advierte explícitamente.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE con bucle intermedio (inkling2_loop), 24 capas físicas y 48 visitas |
| Parámetros totales | 26.388.641.280 (~26,4 mil millones) |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | 4 bits affine, tamaño de grupo 64; pesos originales NVFP4/MXFP8 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), 3 shards; draft DSpark separado |
| Tamaño de pesos | 15,355 GB (modelo) + 0,636 GB (draft) |
| Módulos cuantizados | 250 (72 proyecciones de expertos, atención, embedding, cabeza de salida) |
| Módulos en coma flotante | Torre de visión, routers, controladores de bucle, convoluciones, normalizaciones, tensores FP32 protegidos |
| Pipeline | image-text-to-text |
| Librería | MLX / MLX-VLM |

## Arquitectura y entrenamiento

La arquitectura combina un esquema Mixture of Experts con una estructura de bucle recurrente: 24 capas físicas de decodificador se ejecutan en 48 visitas a través de un controlador de bucle intermedio, lo que incrementa la profundidad efectiva de cómputo sin duplicar el almacenamiento de pesos. El modelo integra una torre de visión que permanece en coma flotante tras la cuantización, lo que permite procesar entradas de imagen junto con texto. Los routers de los expertos, los controladores y consultas del bucle, las convoluciones y las normalizaciones también se mantienen en precisión flotante para preservar la estabilidad del enrutamiento y del control de bucle.

El proceso de cuantización de este repositorio es un punto crítico: Thinking Machines Lab publica los pesos de los expertos en formato mixto NVFP4/MXFP8, que nativ-community dequantizó a una reconstrucción intermedia en BF16 y posteriormente recuantizó a 4 bits affine con grupo 64. El autor advierte que no se trata de un checkpoint BF16 original previo a la cuantización, por lo que no es posible recuperar la precisión perdida en el origen y la recuantización puede añadir error adicional. Se incluye un draft especulativo DSpark (0,636 GB) para decodificación especulativa, validado con coincidencia de SHA-256 respecto al original. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO.

## Capacidades

- Generación de texto conversacional multi-turno.
- Comprensión de imágenes y respuesta en texto (image-text-to-text) mediante torre de visión integrada.
- Razonamiento aritmético básico (validado con 17 × 19 = 323).
- Modo de razonamiento configurable mediante el parámetro `reasoning_effort` (valores como "none"); el razonamiento puede aparecer igualmente y requiere preservar los tokens de mensaje para separarlo de la respuesta final.
- Decodificación especulativa con draft DSpark integrado, que acelera la generación.
- Capacidades multilingües: no disponible en la información proporcionada.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible explícitamente; el modo de razonamiento sugiere capacidad de cadena de pensamiento, pero no se documenta soporte de agentes.
- Entrada de audio: no soportada en esta exportación.

## Casos de uso

- Asistente multimodal en local para Apple Silicon: el modelo puede recibir capturas de pantalla o fotografías y responder preguntas sobre ellas, ejecutándose íntegramente en un Mac con M5 Max y MLX-VLM, sin depender de servicios en la nube.
- Análisis de documentos con imágenes: extracción de información de diagramas, gráficos o formularios escaneados combinando la torre de visión con generación de texto descriptivo.
- Prototipado de aplicaciones de razonamiento visual: desarrolladores que necesiten validar pipelines image-text-to-text en hardware consumer pueden usar este checkpoint de 15,3 GB como banco de pruebas antes de escalar a infraestructura con los pesos nativos NVFP4.
- Educación y tutoría interactiva: resolución de problemas aritméticos y explicación de imágenes educativas (mapas, figuras geométricas, experimentos), con modo de razonamiento activable para descomponer problemas.
- Investigación en cuantización: el repositorio documenta el proceso completo de dequantización y recuantización, con archivos de validación, checksums y scripts de reproducción, lo que lo convierte en un caso de estudio para estudiar la pérdida de precisión en cadenas de cuantización sucesivas.
- Generación aumentada por recuperación con contexto visual: integración en asistentes que combinen texto recuperado e imágenes de referencia, aprovechando la decodificación especulativa para reducir latencia en respuestas largas.
- Evaluación comparativa de runtimes: comparar el rendimiento de MLX-VLM frente al runtime nativo de Thinking Machines en tareas de visión y razonamiento, usando los mismos prompts y midiendo latencia y calidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica explícitamente que las comprobaciones realizadas son de integridad de conversión y funcionalidad básica (respuesta correcta a 17 × 19 = 323, identificación de un círculo rojo, aritmética con el draft), no un benchmark de precisión ni una prueba de contexto completo, y no se reclama paridad numérica con el runtime original.

## Requisitos de hardware

- VRAM/memoria unificada estimada: al menos 15,4 GB solo para los pesos del modelo, más 0,64 GB del draft DSpark, más memoria adicional para cachés KV, activaciones y buffers de inferencia. En la práctica se recomienda un mínimo de 24-32 GB de memoria unificada.
- Hardware validado: Apple M5 Max con MLX 0.32.4, MLX-VLM 0.8.1 (fork de Neywa-Labs en revisión fijada) y Transformers 5.16.1.
- GPU consumer: no aplicable directamente, ya que el formato es MLX (Apple Silicon). Para GPUs NVIDIA sería necesario usar el export nativo NVFP4 o convertir los pesos.
- Cabe en Apple Silicon con memoria unificada de 32 GB o superior; en equipos de 16 GB no es viable por el tamaño de pesos más cachés.
- Opciones de despliegue: MLX-VLM (validado), con soporte de decodificación especulativa mediante `load_drafter`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI en esta exportación.
- Latencia y throughput: no disponibles. La decodificación especulativa con DSpark está pensada para reducir latencia, pero no se publican cifras.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Modalidad | Licencia | Formato |
|---|---|---|---|---|---|
| Inkling-2-Mini-4bit (este) | ~26,4 mil millones | no disponible | Texto + imagen | Apache 2.0 | MLX safetensors 4-bit |
| Inkling-2-Mini (original) | ~26,4 mil millones | no disponible | Texto + imagen (+ audio según original) | Apache 2.0 | NVFP4/MXFP8 nativo |
| Inkling-2-Mini-nvfp4 (export alternativo) | ~26,4 mil millones | no disponible | Texto + imagen | Apache 2.0 | NVFP4 nativo |

No se dispone de datos de benchmarks ni de otros modelos comparables de la misma categoría en la información proporcionada, por lo que no es posible establecer comparaciones de rendimiento con alternativas de otros autores.

## Limitaciones y advertencias

- Pérdida de precisión acumulada: los pesos se derivan de una reconstrucción BF16 a partir de pesos ya cuantizados en origen (NVFP4/MXFP8) y se recuantizan a 4 bits; no es posible recuperar la precisión perdida y la recuantización puede añadir error.
- No es paridad numérica con el runtime original: MLX-VLM usa activaciones en coma flotante en lugar de la cuantización de activaciones de referencia, lo que puede producir diferencias en las salidas.
- Sin benchmarks de precisión publicados: las validaciones son de integridad de conversión y funcionalidad básica, no de calidad en tareas reales.
- Entrada de audio no soportada en esta exportación, aunque el modelo original pudiera contemplarla.
- El razonamiento puede aparecer incluso con `reasoning_effort="none"`; es necesario preservar los tokens de mensaje para separar razonamiento de respuesta final, lo que complica la integración en producción.
- Compatibilidad limitada a Apple Silicon y al stack MLX-VLM en revisión fijada; no hay soporte documentado para vLLM, llama.cpp, Ollama o TGI.
- Idiomas soportados no documentados; riesgo de rendimiento desigual en castellano u otros idiomas no verificados.
- Riesgo de alucinación inherente a los modelos generativos; no se documentan evaluaciones de sesgo ni de robustez.
- Licencia Apache 2.0 permite uso comercial, pero al ser una exportación de terceros conviene revisar también la licencia y condiciones del modelo base original.
- Repositorio con muy pocas descargas (59) y sin likes, lo que sugiere escasa validación por parte de la comunidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/nativ-community/Inkling-2-Mini-4bit
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Export nativo en precisión original: https://huggingface.co/nativ-community/Inkling-2-Mini-nvfp4
- Revisión del modelo base utilizada: https://huggingface.co/thinkingmachines/Inkling-2-Mini/tree/c9d028302cd0f035fdf8e7e91f089a4ce94d2195
- Fork de MLX-VLM utilizado: https://github.com/Neywa-Labs/mlx-vlm/tree/91b37cd5c5d02282d1101e6d1fcfd199636a912c
- Script de conversión: convert_from_native.py (incluido en el repositorio)
- Archivos de validación: validation.json, conversion.json, checksums.json (incluidos en el repositorio)
