# chimpanzeetaxidriver/Qwen4-35B-A3B-oQ6h-fp16-mtp

## Resumen

Qwen4-35B-A3B-oQ6h-fp16-mtp es una cuantizacion mixta de precisión del modelo base Qwen/Qwen4-35B-A3B, publicada por el usuario chimpanzeetaxidriver. El modelo base es un transformer MoE (mixture of experts) multimodal de tipo image-text-to-text desarrollado por el equipo Qwen (Alibaba), con 31.389 millones de parametros totales en el checkpoint cuantizado y una arquitectura que combina atencion estandar con un cabezal MTP (multi-token prediction) y una tabla de embeddings N-gram de gran tamano.

La relevancia de esta ficha radica en que se trata de una publicacion derivada (una cuantizacion) y no del modelo original: el autor ha aplicado cuantizacion mixta de precision mediante la herramienta oQ (oMLX v0.8.5), combinando bloques de 6 y 8 bits con capas en FP16/FP32 y una tabla N-gram cuantizada a 6 bits. El resultado es un checkpoint de 49.5 GB en formato MLX safetensors, disenado para ejecutarse en hardware Apple Silicon mediante la libreria MLX.

El modelo conserva la licencia Apache 2.0 del modelo base y esta orientado a inferencia multimodal (imagen y texto) con soporte de tool calling y razonamiento multi-paso, aunque la informacion publicada sobre el modelo base es limitada en esta ficha y muchos datos tecnicos deben marcarse como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (qwen4_moe) con cabezal MTP y tabla de embeddings N-gram |
| Parametros totales | 31.389.186.707 (31.389B en el checkpoint cuantizado) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Mixta: affine 6-bit grupo 64, affine 8-bit grupo 128, affine 8-bit grupo 64, FP16, FP32, U32, N-gram affine 6-bit grupo 32 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), mixed-precision oQ |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura MoE (mixture of experts) multimodal con pipeline image-text-to-text. El checkpoint cuantizado desglosa sus componentes en: modelo de lenguaje (9.604B parametros logicos, 27.125 GiB), tabla de embeddings N-gram (20.480B parametros logicos, 16.690 GiB), torre de vision (0.447B, 1.664 GiB) y cabezal MTP (0.859B, 0.663 GiB). La presencia de un cabezal MTP (multi-token prediction) sugiere que el modelo base fue entrenado con decodificacion especulativa o prediccion multi-token, una innovacion orientada a acelerar la generacion.

La cuantizacion aplicada por el autor no es uniforme: el 65.247% de los pesos logicos (la tabla N-gram) se almacena en affine 6-bit grupo 32 (7.00 bits/peso efectivos), mientras que el modelo de lenguaje combina bloques de 6 y 8 bits y algunas capas en FP16/FP32. El promedio efectivo es de 23.191 bits/peso excluyendo la tabla N-gram, o 12.627 bits/peso para el checkpoint completo. No se dispone de informacion sobre el numero de tokens de entrenamiento, composicion del dataset ni si hubo RLHF/DPO en el modelo base.

## Capacidades

- Generacion de texto y razonamiento multimodal (image-text-to-text): el pipeline declarado admite entradas de imagen y texto.
- Razonamiento multi-paso y agentes: la presencia de cabezal MTP y la naturaleza MoE del modelo base apuntan a soporte de razonamiento encadenado, aunque no se detalla en la informacion disponible.
- Tool calling / function calling: no confirmado explicitamente en la informacion proporcionada; el modelo base Qwen4 probablemente lo soporta, pero debe verificarse en la model card original.
- Capacidades multilingues: no disponibles.
- Capacidades especiales: cabezal MTP (multi-token prediction) para decodificacion acelerada; torre de vision integrada.
- Requiere Trust Remote Code: el tokenizer y el renderizado de chat ejecutan codigo Python incluido en el repositorio.

## Casos de uso

- Inferencia multimodal en Apple Silicon: el formato MLX y la cuantizacion mixta permiten ejecutar el modelo en Macs con memoria unificada alta, aprovechando la tabla N-gram comprimida para reducir el uso de memoria.
- Analisis de documentos con imagenes: al ser image-text-to-text, puede procesar capturas, diagramas o formularios combinados con texto, adecuado para extraccion de informacion en entornos locales.
- Prototipado de agentes con razonamiento multi-paso: el cabezal MTP y la arquitectura MoE permiten generar respuestas encadenadas con menor latencia en hardware Apple.
- Asistentes de codigo en local: si el modelo base conserva las capacidades de codigo de la familia Qwen, puede integrarse en editores o pipelines locales sin depender de la nube.
- Investigacion en cuantizacion: el checkpoint sirve como caso de estudio de cuantizacion mixta de precision con tabla N-gram, util para comparar tecnicas de compresion.
- Despliegue en entornos con requisitos de privacidad: al ejecutarse localmente con MLX, evita el envio de datos a servicios externos, adecuado para datos sensibles.
- Evaluacion comparativa de checkpoints cuantizados: util para medir la degradacion de calidad frente al modelo base en tareas de vision y lenguaje.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria estimada: el checkpoint ocupa 49.5 GB en disco (46.141 GiB de pesos); la inferencia requiere al menos esa cantidad de memoria unificada, mas overhead de activaciones y KV cache.
- GPU recomendadas: hardware Apple Silicon con memoria unificada de 64 GB o superior (M2 Max, M2 Ultra, M3 Max, M3 Ultra, M4 Max). No es compatible de forma nativa con CUDA sin conversion de formato.
- Cabe en consumer GPU: no en GPUs de consumo convencionales de 24 GB; requiere el formato MLX y memoria unificada de Apple.
- Opciones de despliegue: MLX (libreria nativa), con Trust Remote Code activado obligatoriamente. No se indica soporte de vLLM, llama.cpp, Ollama o TGI para este checkpoint concreto.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-oQ6h-fp16-mtp | 31.389B (cuantizado) | no disponible | Apache 2.0 | MLX safetensors | Hugging Face (120 descargas) |
| Qwen/Qwen4-35B-A3B (base) | no disponible | no disponible | Apache 2.0 | safetensors | Hugging Face |
| Otros checkpoints cuantizados de Qwen4 | no disponible | no disponible | Apache 2.0 | variable | no disponible |

La comparativa con alternativas de la misma categoria no puede completarse con los datos disponibles; se recomienda consultar la model card del modelo base para obtener parametros activos, contexto y benchmarks.

## Limitaciones y advertencias

- Es una cuantizacion, no el modelo original: la precision mixta puede introducir degradacion en tareas sensibles comparado con el checkpoint base en FP16/BF16.
- Requiere Trust Remote Code: el tokenizer y el renderizado de chat ejecutan codigo Python del repositorio, lo que implica un riesgo de seguridad si no se audita el codigo.
- Solo compatible con MLX: no es directamente usable en CUDA, vLLM o llama.cpp sin conversion.
- Sesgos conocidos: no disponibles en la informacion proporcionada; hereda los del modelo base Qwen4.
- Riesgo de alucinacion: no cuantificado en la informacion disponible.
- Limitaciones de contexto e idioma: no disponibles.
- Licencia Apache 2.0 permite uso comercial, pero debe verificarse que el modelo base y los componentes derivados mantengan la misma licencia.
- Repositorio con muy baja traccion (120 descargas, 1 like): no hay validacion comunitaria extensa de su calidad.

## Enlaces

- Hugging Face: https://huggingface.co/chimpanzeetaxidriver/Qwen4-35B-A3B-oQ6h-fp16-mtp
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Herramienta de cuantizacion oQ (oMLX): https://github.com/jundot/omlx
