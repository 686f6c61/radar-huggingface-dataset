# DavCd/Qwen4-35B-A3B-Uncensored-HauhauCS-Balanced-NVFP4-Basalt

## Resumen

Qwen4-35B-A3B-Uncensored-HauhauCS-Balanced-NVFP4-Basalt es una cuantizacion en formato `.basalt` del modelo Qwen4-35B-A3B en su variante "uncensored" HauhauCS-Balanced, empaquetada por DavCd para el motor de inferencia Basalt. Se trata de un modelo MoE multimodal de 35.000 millones de parametros totales con aproximadamente 3.000 millones activos por token, derivado del Qwen4-35B-A3B de Qwen, con la capa de alineacion de seguridad parcialmente retirada o modificada respecto al original.

El empaquetado emplea una receta NVFP4 (formato de punto flotante de 4 bits de NVIDIA) sin calibracion, con proyecciones densas y cabeza de salida en INT8, tabla Engram/PLE en IQ4_N y torre de vision preservada, lo que reduce el tamano del repositorio a 34,4 GB frente a los pesos en precision completa. Incluye soporte para MTP (multi-token prediction) y DFlash2 como drafter para decodificacion especulativa, asi como una ventana de contexto configurable de hasta 1.048.576 tokens en el ejemplo de despliegue.

Es relevante porque combina tres elementos poco frecuentes en un mismo paquete: arquitectura MoE de bajo coste de inferencia, capacidades multimodales (image-text-to-text) y una cuantizacion agresiva a 4 bits pensada para maximizar el contexto residente en GPU. Su licencia Apache 2.0 facilita el uso comercial, aunque el caracter "uncensored" introduce consideraciones de gobernanza relevantes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (según tags: moe, multimodal, mtp) |
| Parametros totales | 35B (según denominacion del modelo) |
| Parametros activos | ~3B (según denominacion A3B) |
| Longitud de contexto | Hasta 1.048.576 tokens (configuracion de ejemplo en Basalt) |
| Tipos de cuantizacion | NVFP4 (expertos enrutados), INT8 (proyecciones densas y cabeza de salida), FP8 (hc), IQ4_N (tabla Engram/PLE) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `.basalt` (pack propietario del motor Basalt); safetensors de origen disponibles en repositorios enlazados |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura de mezcla de expertos (MoE) con aproximadamente 35.000 millones de parametros totales y unos 3.000 millones activos por token, lo que reduce el coste computacional de inferencia respecto a un modelo denso del mismo tamano. Incorpora componentes multimodales (torre de vision, segun el pipeline image-text-to-text) y soporte MTP (multi-token prediction) junto con DFlash2 como modelo borrador para decodificacion especulativa. El pack tambien menciona una tabla Engram/PLE, un mecanismo de memoria o embeddings externos cuantizada en IQ4_N.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO en el modelo base Qwen4-35B-A3B. El modelo original fue desarrollado por Qwen; la variante "Uncensored-HauhauCS-Balanced" es un ajuste comunitario que modifica la alineacion de seguridad, y el pack `.basalt` es una cuantizacion posterior realizada por DavCd mediante scripts propios, una libreria SIMD de cuantizacion NVFP4 y una version modificada de `convert.py` del motor Basalt con una libreria C++ externa para acelerar la conversion. La cuantizacion NVFP4 se realizo sin calibracion por falta de recursos de computo del autor.

## Capacidades

- Generacion de texto y razonamiento en un modelo MoE de gran tamano con coste de inferencia reducido.
- Procesamiento multimodal de imagen y texto (pipeline image-text-to-text): descripcion de imagenes, preguntas visuales y tareas combinadas.
- Generacion de codigo y matematicas (capacidad esperable en la familia Qwen, no verificada en la informacion disponible).
- Soporte de contexto muy largo, configurable hasta 1.048.576 tokens en el ejemplo de despliegue de Basalt.
- Decodificacion especulativa mediante MTP y DFlash2 para incrementar el throughput.
- Comportamiento "uncensored": la alineacion de seguridad del modelo original ha sido modificada, lo que amplia el rango de respuestas sin rechazo.
- Soporte de tool calling y agentes: no disponible en la informacion proporcionada.

## Casos de uso

- Procesamiento de documentos extensos: con hasta 1.048.576 tokens de contexto configurable, el modelo puede analizar libros completos, expedientes o repositorios de codigo en una sola pasada sin troceado, usando `--kv-resident 32768` para mantener en GPU las porciones mas activas.
- Analisis de imagenes en flujos tecnicos: gracias a la torre de vision y al pipeline image-text-to-text, puede extraer informacion de capturas, diagramas o documentos escaneados combinados con texto.
- Inferencia en GPU de consumo o VRAM limitada: al ser MoE con ~3B parametros activos y cuantizacion NVFP4, el coste por token es bajo, lo que permite servir el modelo en una unica GPU con el motor Basalt.
- Generacion de codigo y asistencia tecnica: el modelo puede integrarse en asistentes de desarrollo; la decodificacion especulativa con DFlash2 reduce la latencia en respuestas largas.
- Investigacion sobre alineacion y seguridad: la variante "uncensored" permite estudiar el comportamiento de modelos sin capas restrictivas, util en evaluacion de riesgos y red-teaming controlado.
- Chatbot de dominio con contexto persistente: el modo `--kv-resident` y la ventana de contexto amplia permiten mantener conversaciones multi-turno con memoria extensa de la sesion.
- Despliegue con cuantizacion personalizada: el pack `.basalt` sirve como referencia para quien quiera reproducir la receta NVFP4 sin calibracion sobre otros modelos MoE.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio ocupa 34,4 GB en disco; en inferencia, el peso cuantizado a 4 bits de los expertos mas las proyecciones INT8 sugiere un consumo de VRAM en el entorno de 20-30 GB, dependiendo de la longitud de contexto y del modo `--kv-resident`.
- GPU recomendadas: no disponible en la informacion proporcionada; por tamano, encaja en GPUs de 24 GB o superiores (por ejemplo, RTX 4090, RTX 5090, A6000, L40S) y en GPUs de datacenter (A100, H100) con margen amplio.
- Cabe en GPU de consumo: previsiblemente si, en GPUs de 24 GB o mas, siempre que se limite el contexto residente y el numero de peticiones concurrentes (`--max-running 1` en el ejemplo).
- Opciones de despliegue: motor Basalt (`basalt serve`), con flags como `--max-context`, `--kv int8`, `--spec 8`, `--drafter dflash2`, `--kv-resident 32768`, `--max-running 1`, `--vision` y `--gpu 0`. Soporte en vLLM, llama.cpp, Ollama o TGI: no disponible.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen4-35B-A3B-Uncensored-HauhauCS-Balanced-NVFP4-Basalt | 35B totales / ~3B activos | Hasta 1.048.576 (config. Basalt) | Apache 2.0 | Pack `.basalt` en Hugging Face |
| HauhauCS/Qwen4-35B-A3B-Uncensored-HauhauCS-Balanced | 35B totales / ~3B activos | No disponible | Apache 2.0 | Safetensors en Hugging Face |
| Qwen/Qwen4-35B-A3B | 35B totales / ~3B activos | No disponible | Apache 2.0 | Safetensors en Hugging Face |
| DavCd/Qwen4-35B-A3B-Uncensored-HauhauCS-Balanced-Dequantized-Safetensors | 35B totales / ~3B activos | No disponible | Apache 2.0 | Safetensors en Hugging Face |

Los tres modelos comparables son el origen y los pasos intermedios del pack; no se dispone de datos sobre modelos de terceros con los que comparar rendimiento.

## Limitaciones y advertencias

- La variante "uncensored" ha modificado la alineacion de seguridad del Qwen4-35B-A3B original; puede generar contenido que el modelo base rechazaria. Requiere politicas de moderacion en produccion.
- La cuantizacion NVFP4 se realizo sin calibracion, lo que puede degradar la calidad respecto a los pesos originales, especialmente en tareas sensibles a precision numerica.
- El pack depende del motor Basalt (libreria `basalt`); no hay evidencia de soporte en vLLM, llama.cpp, Ollama o TGI, lo que limita la portabilidad.
- Riesgo de alucinacion: no hay datos publicados de evaluacion; los modelos MoE cuantizados a 4 bits sin calibracion son propensos a errores en tareas de razonamiento largo.
- Idiomas soportados: no disponible; no se puede garantizar cobertura multilingue.
- Licencia Apache 2.0 heredada del modelo original: permite uso comercial, pero el autor del pack no ofrece garantias ni soporte.
- El repositorio tiene pocas descargas (2.877) y likes (2); es un artefacto comunitario sin validacion extensa.
- El contexto de 1.048.576 tokens es una configuracion de ejemplo del motor, no una capacidad verificada del modelo; el rendimiento con contextos muy largos puede degradarse.

## Enlaces

- Pack en Hugging Face: https://huggingface.co/DavCd/Qwen4-35B-A3B-Uncensored-HauhauCS-Balanced-NVFP4-Basalt
- Modelo base (variante uncensored): https://huggingface.co/HauhauCS/Qwen4-35B-A3B-Uncensored-HauhauCS-Balanced
- Modelo original Qwen: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Safetensors deintercalados: https://huggingface.co/DavCd/Qwen4-35B-A3B-Uncensored-HauhauCS-Balanced-Dequantized-Safetensors
- Motor Basalt: https://github.com/jesdga95/basalt
