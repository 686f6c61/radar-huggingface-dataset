# characteragent/gemma-4-E2B-it-qat-q4_0-gguf

## Resumen

Gemma 4 E2B es un modelo multimodal de Google (familia Gemma 4) distribuido en formato GGUF para su ejecución con llama.cpp. Esta ficha concreta, publicada por el usuario `characteragent`, empaqueta los pesos oficiales de Google cuantizados con entrenamiento consciente de cuantización (QAT) en Q4_0, junto con un codificador visual separado en Q8_0. El resultado es un paquete de unos 3,6 GB pensado para inferencia en dispositivos móviles, con entrada de texto e imagen y salida de texto.

El modelo base es `google/gemma-4-E2B-it-qat-q4_0-gguf`, una variante instruction-tuned de la familia E2B (la más pequeña de Gemma 4). Los pesos principales no se han modificado: solo se ha regenerado el componente de visión en un fichero `mmproj` independiente, eliminando el codificador de audio para reducir el peso de descarga y de memoria en aproximadamente 760 MB.

La relevancia de esta ficha es práctica: demuestra cómo desplegar un modelo multimodal de Google en llama.cpp con cuantización Q4_0 oficial (QAT) y un proyector visual Q8_0 verificado contra el original de 16 bits, con un error RMS relativo máximo de 0,0066 en los tensores de visión. Está orientada a aplicaciones que envían únicamente texto e imágenes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (familia Gemma 4), con codificador visual y proyector; codificador de audio omitido en esta ficha |
| Parametros totales | 4.628.569.635 (según safetensors del modelo base) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_0 (pesos principales, QAT oficial de Google); Q8_0 (codificador visual y proyector) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura de la familia Gemma 4 en su variante E2B, con un cuerpo de lenguaje transformer y un codificador visual acoplado mediante un proyector. Los pesos principales corresponden a la versión instruction-tuned con cuantización consciente de cuantización (QAT) en Q4_0, publicada por Google; esta ficha no los modifica. El componente visual se ha extraído de la versión sin cuantizar (`google/gemma-4-E2B-it-qat-q4_0-unquantized`) y se ha convertido a GGUF con `convert_hf_to_gguf.py --mmproj --outtype q8_0` de llama.cpp (revisión `8ca4060b7e30e76baaa5670ee1ec1b760b7f8552`).

La verificación del codificador visual confirma que contiene los mismos 659 tensores de visión con las mismas formas que el lector de 16 bits de Google, con una diferencia máxima de 0,0066 de error RMS relativo en los pesos Q8_0 y el resto idénticos. El codificador de audio (unos 300 M de parámetros) se ha excluido deliberadamente. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni las etapas de RLHF/DPO en la información proporcionada.

## Capacidades

- Generación de texto conversacional (modelo instruction-tuned).
- Comprensión de imágenes: entrada image-text-to-text con codificador visual Q8_0.
- Descripción y análisis de imágenes en combinación con prompts de texto.
- Inferencia en llama.cpp, incluido entorno móvil.
- Compatible con endpoints (tag `endpoints_compatible`).
- No incluye capacidad de audio en esta ficha (codificador de audio omitido).
- Soporte de tool calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.

## Casos de uso

- Descripción de imágenes en movilidad: el paquete de 3,6 GB y la cuantización Q4_0 permiten ejecutar el modelo en un teléfono con llama.cpp para describir fotos o responder preguntas sobre ellas sin conexión.
- Asistencia visual accesible: lectura de documentos, etiquetas o escenas mediante la entrada image-text-to-text, con el codificador visual Q8_0 manteniendo fidelidad cercana al original de 16 bits.
- Aplicaciones de campo sin conectividad: al caber en memoria de dispositivos móviles, el modelo puede desplegarse en entornos remotos para tareas de texto e imagen.
- Prototipado rápido de pipelines multimodales: el formato GGUF y la compatibilidad con llama.cpp permiten integrar el modelo en scripts y herramientas existentes sin infraestructura de GPU dedicada.
- Filtrado y moderación de imágenes: clasificación y descripción automática de contenido visual en lotes pequeños, aprovechando la ventana de contexto del modelo base (no disponible en esta ficha).
- Educación y demostraciones: ejemplo reproducible de cómo separar y cuantizar un codificador visual de un modelo multimodal de Google, útil para investigación y docencia sobre cuantización.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: los pesos principales ocupan 3.349.516.256 bytes (unos 3,35 GB) y el codificador visual 227.218.048 bytes (unos 227 MB); el total del repo es de 3,6 GB.
- GPU recomendadas: no disponible en la información proporcionada.
- Cabe en GPU de consumo: el tamaño de los pesos sugiere que puede ejecutarse en GPUs con 4-6 GB de memoria libre, aunque no se confirma en la información disponible.
- Despliegue: llama.cpp (formato GGUF); compatibilidad declarada con endpoints.
- Latencia y throughput: no disponible en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidad | Licencia | Formato |
|---|---|---|---|---|---|
| Gemma 4 E2B (esta ficha) | 4.628.569.635 | no disponible | texto + imagen | Apache 2.0 | GGUF Q4_0 / Q8_0 |
| Gemma 4 E2B (Google, sin cuantizar) | 4.628.569.635 | no disponible | texto + imagen + audio | Apache 2.0 | safetensors |
| Alternativas de mismo tamaño | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento comparativo en la información proporcionada.

## Limitaciones y advertencias

- El codificador de audio se ha eliminado: esta ficha no puede procesar audio, a diferencia del modelo original de Google.
- El codificador visual está cuantizado a Q8_0, con un error RMS relativo máximo de 0,0066 frente al original de 16 bits; puede haber diferencias menores en descripciones de imágenes.
- No se dispone de información sobre sesgos, riesgo de alucinación ni limitaciones idiomáticas del modelo base.
- La licencia es Apache 2.0, pero el enlace de licencia de la model card apunta a los términos específicos de Gemma 4 de Google; conviene revisarlos antes de uso comercial.
- El modelo tiene 0 descargas y 1 like en el momento de la ficha; es una publicación reciente sin validación comunitaria extensa.
- La fecha de creación (2026-12-13) es posterior a la información de referencia disponible; verificar la integridad de los ficheros mediante los SHA-256 publicados antes de desplegar en producción.

## Enlaces

- Hugging Face: https://huggingface.co/characteragent/gemma-4-E2B-it-qat-q4_0-gguf
- Modelo base (GGUF oficial): https://huggingface.co/google/gemma-4-E2B-it-qat-q4_0-gguf
- Modelo base sin cuantizar: https://huggingface.co/google/gemma-4-E2B-it-qat-q4_0-unquantized
- Licencia Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
- llama.cpp: https://github.com/ggml-org/llama.cpp
