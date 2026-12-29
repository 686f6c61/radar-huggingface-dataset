# Advantech-EIOT/AMD_google-gemma-3-4b-it_GGUF-Q4-K-M

## Resumen

AMD_google-gemma-3-4b-it_GGUF-Q4-K-M es una redistribución del modelo Gemma 3 4B en su variante instruction-tuned (IT) de Google, convertido a formato GGUF y cuantizado a Q4_K_M, orientado a la ejecución en el hardware GenAI de Advantech con procesadores AMD P100 (CPU e iGPU) mediante llama.cpp. El repositorio, publicado por Advantech-EIOT, no introduce cambios propios: los archivos son idénticos byte a byte a los de ggml-org/gemma-3-4b-it-GGUF.

El modelo resuelve el problema de desplegar un modelo multimodal (texto e imagen) de forma local en dispositivos con recursos limitados de memoria y cómputo, sin depender de GPUs de gran formato. Al estar en GGUF con cuantización Q4_K_M, el modelo de lenguaje ocupa 2,49 GB y el proyector de visión F16 ocupa 0,85 GB, lo que permite ejecutar inferencia en CPU o iGPU con una huella de memoria muy contenida.

Es relevante ahora porque permite a desarrolladores de sistemas embebidos y edge computing integrar un modelo conversacional con capacidad de visión y una ventana de contexto de 128 000 tokens en equipos AMD P100, usando la pila estándar de llama.cpp. La arquitectura es Gemma 3 con 34 capas y tamaño oculto de 2560, con 3 880 099 328 parámetros en los pesos completos.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Gemma 3, 34 capas, hidden size 2560 |
| Parametros totales | 3 880 099 328 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 128 000 tokens |
| Tipos de cuantizacion | Q4_K_M (modelo de lenguaje), F16 (proyector de visión) |
| Idiomas soportados | No disponible |
| Licencia | Gemma (Gemma Terms of Use) |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Gemma 3 de Google, con 34 capas y una dimensión oculta de 2560. Se trata de la variante instruction-tuned de 4B parámetros, con pesos completos de 3 880 099 328 parámetros. La inferencia de texto se realiza con el archivo GGUF cuantizado a Q4_K_M, y la entrada de imágenes se gestiona mediante un proyector de visión separado en F16 (mmproj-model-f16.gguf), lo que confirma el pipeline image-text-to-text.

No hay información proporcionada sobre el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de RLHF, DPO u otras. Tampoco se detallan innovaciones técnicas adicionales en el material disponible. La redistribución de Advantech no modifica los pesos ni el proceso de conversión: los archivos provienen sin cambios de ggml-org/gemma-3-4b-it-GGUF en la revisión d0976223747697cb51e056d85c532013931fe52e, que a su vez convirtió y cuantizó desde google/gemma-3-4b-it.

## Capacidades

- Generación de texto conversacional e instruccional en modo chat, con plantilla de chat embebida en los metadatos del GGUF.
- Comprensión de imágenes mediante el proyector de visión mmproj-model-f16.gguf, con salida de texto.
- Razonamiento multi-turno aprovechando la ventana de contexto de 128 000 tokens.
- Capacidades multilingües: no disponibles en la información proporcionada (el modelo base las incluye según Google, pero no se enumeran en esta ficha).
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades especiales (modo pensamiento, audio, etc.): no disponible en la información proporcionada.

## Casos de uso

- Asistente conversacional en dispositivos edge: el modelo puede gestionar conversaciones multi-turno con contexto de 128 000 tokens en equipos AMD P100, gracias a la huella reducida de la cuantización Q4_K_M (2,49 GB para el modelo de lenguaje).
- Análisis de imágenes en entorno local: mediante el proyector de visión F16 (0,85 GB), se pueden procesar imágenes junto con texto en aplicaciones de inspección, documentación o asistencia visual sin enviar datos a la nube.
- Integración en aplicaciones industriales de Advantech: el despliegue sobre CPU e iGPU AMD P100 con llama.cpp permite incorporar un asistente conversacional multimodal en sistemas embebidos con memoria limitada.
- Prototipado rápido en llama.cpp: el formato GGUF y la compatibilidad con llama.cpp facilitan pruebas con distintas configuraciones de cuantización y comparación de rendimiento en hardware de consumo.
- Asistencia en tareas de documentación técnica: el modelo puede resumir manuales, extraer información de capturas o diagramas y generar respuestas en un flujo conversacional con contexto largo.
- Aplicaciones de accesibilidad con entrada de imagen: descripción de imágenes o lectura asistida de contenido visual en dispositivos sin GPU dedicada, aprovechando el tamaño contenido del modelo.
- Evaluación de modelos base en pipelines de desarrollo: útil como referencia para comparar el rendimiento de Gemma 3 4B IT en formato cuantizado frente a otras alternativas antes de optar por despliegues mayores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 2,49 GB para el modelo de lenguaje en Q4_K_M más 0,85 GB para el proyector de visión F16, en torno a 3,4 GB de memoria en total para uso multimodal.
- GPU recomendadas: el repositorio está orientado a AMD P100 (CPU e iGPU) con llama.cpp. No se especifican otras GPU en la información disponible.
- Cabe en GPU de consumo: sí, por tamaño, aunque la información no enumera modelos concretos. El tamaño total del repositorio es de 3,3 GB.
- Opciones de despliegue: llama.cpp (con soporte GGUF). No se mencionan vLLM, Ollama ni TGI en la información disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| AMD_google-gemma-3-4b-it_GGUF-Q4-K-M | 3 880 099 328 | 128 000 tokens | GGUF (Q4_K_M + F16 mmproj) | Gemma | Redistribución de ggml-org/gemma-3-4b-it-GGUF |
| google/gemma-3-4b-it | 3 880 099 328 (pesos completos) | 128 000 tokens | Safetensors (base) | Gemma | Modelo original de Google |
| ggml-org/gemma-3-4b-it-GGUF | 3 880 099 328 | 128 000 tokens | GGUF | Gemma | Fuente directa de los archivos de este repositorio |

No se dispone de datos de rendimiento comparativo para otros modelos de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la información proporcionada; al ser una redistribución de Gemma 3 4B IT, hereda las limitaciones del modelo base.
- Riesgo de alucinación: no cuantificado en la información disponible; como modelo de 4B parámetros, cabe esperar riesgo de alucinación en tareas de conocimiento factual, aunque no se documenta específicamente.
- Limitaciones de contexto o idioma: la ventana de contexto es de 128 000 tokens; los idiomas soportados no están disponibles en la información proporcionada.
- Restricciones de licencia: sujeta a Gemma Terms of Use y Gemma Prohibited Use Policy; el uso comercial debe verificarse contra dichos términos.
- Caveats para producción: los archivos son idénticos a los de ggml-org/gemma-3-4b-it-GGUF; el mantenimiento y soporte dependen del repositorio original. La orientación a hardware AMD P100 está documentada por el autor, pero no se detallan pruebas de rendimiento.
- No se incluyen datos sobre tool calling, agentes ni modo pensamiento, por lo que no deben asumirse en producción sin validación adicional.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Advantech-EIOT/AMD_google-gemma-3-4b-it_GGUF-Q4-K-M
- Modelo base: https://huggingface.co/google/gemma-3-4b-it
- Archivos GGUF de origen: https://huggingface.co/ggml-org/gemma-3-4b-it-GGUF
- Gemma Terms of Use: https://ai.google.dev/gemma/terms
- Gemma Prohibited Use Policy: https://ai.google.dev/gemma/prohibited_use_policy
