# Inaba2Meguru/DiffusorRT-Android-Qwen3-MDLM-0.6B-V79

## Resumen

DiffusorRT-Android-Qwen3-MDLM-0.6B-V79 es un paquete de ejecución compilado para Android que contiene los pesos en FP16 del modelo Qwen3-0.6B-diffusion-mdlm-v0.1 (publicado por dllm-hub) convertidos a binarios de contexto qnn.htp para la NPU Hexagon V79 de Qualcomm, generados con QAIRT 2.45.0.260326. Lo publica el usuario Inaba2Meguru dentro del proyecto DiffusorRT, una aplicación de inferencia local en teléfono.

El modelo subyacente es un Qwen3 de 0,6 mil millones de parámetros adaptado a difusión de tipo MDLM (Masked Diffusion Language Model), es decir, genera texto mediante un proceso iterativo de desenmascarado en lugar de decodificación autorregresiva clásica. El paquete está pensado para dos funciones concretas en la app: chat y "Polish" (reescritura de un fragmento seleccionado mediante difusión).

Su relevancia es de nicho pero técnica: demuestra la ejecución de un modelo de difusión de lenguaje de 0,6B en la NPU de un SoC móvil concreto (Snapdragon 8 Elite, SM8750), con artefactos listos para integrar en una app Android. No es un checkpoint de Transformers utilizable directamente en un servidor; es un artefacto de despliegue específico de hardware.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de difusión enmascarada (MDLM) derivado de Qwen3-0.6B |
| Parametros totales | ~0,6 mil millones (según el nombre del modelo base) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | FP16 (pesos en el paquete); binarios qnn.htp compilados para Hexagon V79 |
| Idiomas soportados | No disponibles en la información proporcionada (la model card menciona chat y Polish) |
| Licencia | Apache-2.0 |
| Formato de pesos | Binarios de contexto qnn.htp (QAIRT 2.45.0.260326) + `phone.json` y `bpe.json`; no es safetensors ni GGUF |

## Arquitectura y entrenamiento

El modelo base es dllm-hub/Qwen3-0.6B-diffusion-mdlm-v0.1, una adaptación del Qwen3-0.6B a un esquema de difusión enmascarada (MDLM): el texto se genera de forma iterativa desenmascarando tokens, en lugar de predecir el siguiente token de izquierda a derecha. La model card no aporta detalles sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO.

El paquete publicado no contiene los pesos originales en formato estándar, sino los artefactos compilados para la NPU Hexagon V79 mediante QAIRT 2.45.0.260326, junto con la configuración de la app (`phone.json`) y el tokenizador (`bpe.json`). La model card indica que el paquete de ejecución está en `package/` y que la integración en la app se guía por `android-pack.json`, que detalla rutas, tamaños y SHA-256 de cada archivo, además de referencias a un paquete para iPhone (4,34 GB en total). Los binarios de contexto solo se ejecutan en la NPU de ese SoC.

## Capacidades

- Generación de texto mediante difusión enmascarada (decodificación iterativa no autorregresiva).
- Modo chat.
- Función "Polish": reescritura de un fragmento de texto seleccionado mediante difusión.
- Ejecución local en la NPU Hexagon V79 de Snapdragon 8 Elite (SM8750).
- Soporte de tool calling, agentes, visión, audio o razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Chat local en Android sin conexión: la app DiffusorRT puede usar el paquete para mantener conversaciones en el propio teléfono, aprovechando la NPU Hexagon V79 y evitando enviar datos a la nube.
- Reescritura de texto seleccionado ("Polish"): el usuario selecciona un fragmento en la app y el modelo lo reescribe mediante difusión, útil para edición rápida de borradores o correos.
- Integración en aplicaciones Android con Snapdragon 8 Elite: el paquete incluye `phone.json`, `bpe.json` y `android-pack.json`, lo que facilita fijar una revisión concreta y verificar la integridad de los archivos por SHA-256.
- Prototipado de modelos de difusión de lenguaje en móvil: sirve como referencia para investigadores que quieran medir el rendimiento de un MDLM de 0,6B en NPU móvil frente a decodificación autorregresiva.
- Evaluación de despliegue con QAIRT: el paquete documenta la versión exacta de QAIRT (2.45.0.260326) y el SoC objetivo, lo que permite reproducir el flujo de compilación a binarios qnn.htp.
- Demostración de inferencia privada en dispositivo: al ejecutarse íntegramente en el teléfono, encaja en escenarios donde no se permite salida de datos, como notas personales o documentos internos.
- Comparación de latencia y calidad entre chat y Polish: la model card señala que los resultados de hardware, cuando se reportan, son específicos del dispositivo y del prompt, por lo que el paquete sirve para hacer esas mediciones.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card solo indica que los resultados de hardware, cuando se reportan, son específicos del dispositivo y del prompt.

## Requisitos de hardware

- SoC obligatorio: Snapdragon 8 Elite (SM8750) con NPU Hexagon V79; los binarios de contexto qnn.htp solo se ejecutan en esa NPU.
- VRAM/RAM: no disponible de forma explícita; el paquete completo ocupa 4,34 GB según la model card, y el repositorio en Hugging Face ocupa 5,7 GB.
- GPU de escritorio: no aplica; no hay pesos en safetensors ni GGUF para ejecutar en A100, H100 o RTX 4090.
- Opciones de despliegue: aplicación DiffusorRT para Android con QAIRT 2.45.0.260326; no se indica soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; dependen del dispositivo y del prompt según la propia model card.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DiffusorRT-Android-Qwen3-MDLM-0.6B-V79 | ~0,6B | No disponible | qnn.htp (NPU Hexagon V79) | Apache-2.0 | Solo Android/Snapdragon 8 Elite |
| dllm-hub/Qwen3-0.6B-diffusion-mdlm-v0.1 | ~0,6B | No disponible | Pesos upstream (no detallado) | No disponible | Hugging Face, checkpoint de referencia |
| Qwen3-0.6B (autorregresivo) | ~0,6B | No disponible | Safetensors, GGUF | Apache-2.0 | Amplia, multiplataforma |

La comparativa se limita a estos tres por ser los únicos relacionados en la información disponible; no hay datos de benchmarks que permitan comparar rendimiento.

## Limitaciones y advertencias

- El paquete solo funciona en la NPU Hexagon V79 del Snapdragon 8 Elite (SM8750); no es portable a otros SoC ni a GPU de escritorio.
- No es un checkpoint de Transformers: no se puede cargar directamente con `transformers`, vLLM o llama.cpp.
- La model card no documenta sesgos, idiomas soportados ni riesgos de alucinación; al ser un modelo de 0,6B, cabe esperar precisión limitada en tareas complejas.
- Los resultados de hardware reportados, si existen, son específicos del dispositivo y del prompt, por lo que no deben generalizarse.
- La licencia Apache-2.0 aplica al paquete, pero los pesos originales y la atribución pertenecen a dllm-hub/Qwen3-0.6B-diffusion-mdlm-v0.1 en la revisión c8d24a3f; conviene revisar el LICENSE del repositorio.
- El repositorio tiene 0 descargas y 0 likes, y no hay pipeline declarado; es un artefacto reciente y poco validado por la comunidad.
- Para integrar en una app hay que fijar una revisión concreta y verificar rutas, tamaños y SHA-256 mediante `android-pack.json`.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Inaba2Meguru/DiffusorRT-Android-Qwen3-MDLM-0.6B-V79
- Modelo base: https://huggingface.co/dllm-hub/Qwen3-0.6B-diffusion-mdlm-v0.1
- Revisión del modelo base citada: https://huggingface.co/dllm-hub/Qwen3-0.6B-diffusion-mdlm-v0.1/tree/c8d24a3f4adaeef46881b450e1bf7d1005203bd7
- Licencia del repositorio: https://huggingface.co/Inaba2Meguru/DiffusorRT-Android-Qwen3-MDLM-0.6B-V79/blob/main/LICENSE
