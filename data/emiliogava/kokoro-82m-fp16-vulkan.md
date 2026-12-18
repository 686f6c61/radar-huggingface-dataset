# EmilioGava/Kokoro-82M-FP16-Vulkan

## Resumen

Kokoro-82M-FP16-Vulkan es una conversión de precisión mixta del modelo de síntesis de voz Hexgrad Kokoro-82M v1.0, publicada por Emilio Gava para su motor nativo Kokoro TTS con backend Vulkan. No se trata de un modelo nuevo ni de un reentrenamiento: es una reempaquetado de los pesos originales en un formato binario propio orientado a GPU Vulkan, con 197 tensores almacenados en FP16 (81.420.294 parámetros) y 351 tensores que conservan FP32 (343.116 parámetros).

El modelo resuelve la inferencia text-to-speech de baja latencia en hardware con soporte Vulkan 1.1 y acceso a storage buffers de 16 bits, evitando dependencias de PyTorch, Transformers u ONNX Runtime. Su relevancia radica en que permite ejecutar un TTS de 82 millones de parámetros con pesos empaquetados en un único fichero de 164.214.080 bytes, reduciendo el peso del repositorio a 0,2 GB.

La conversión pliega la normalización de pesos y reorganiza los kernels para Vulkan, pero no añade entrenamiento ni modifica las capacidades del modelo base. Las voces se distribuyen por separado desde el repositorio original de Hexgrad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible en la informacion proporcionada (modelo base Kokoro-82M, text-to-speech) |
| Parametros totales | 82 M (segun el nombre del modelo base); 81.763.410 parametros empaquetados en la conversion (81.420.294 en FP16 + 343.116 en FP32) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Precision mixta FP16/FP32 (197 tensores FP16, 351 tensores FP32) |
| Idiomas soportados | No disponible en la informacion proporcionada (remite a la model card del modelo base) |
| Licencia | Apache 2.0 |
| Formato de pesos | Binario Vulkan empaquetado propio (`model.bin`, little-endian); no compatible con `torch.load`, Transformers ni ONNX Runtime |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo base Kokoro-82M; la model card de esta conversion solo indica que se trata de un modelo de text-to-speech y que la conversión "cambia la representación de los pesos sin entrenamiento adicional". El checkpoint original es `kokoro-v1_0.pth` en la revisión `f3ff3571791e39611d31c381e3a41a3af07b4987`, con SHA-256 `496dba118d1a58f5f3db2efc88dbdc216e0483fc89fe6e47ee1f2c53f18ad1e4`.

La innovación técnica de esta conversión es el empaquetado: se pliega la normalización de pesos (*weight normalization folding*) y se reorganizan los kernels para Vulkan. El fichero `model.bin` contiene 164.214.080 bytes de pesos Vulkan empaquetados en little-endian, acompañado de `model.sha256` para verificación de integridad, `layers.csv` con los 548 tensores en orden de almacenamiento y `layout.h` con los desplazamientos de palabra y la precisión para el cargador nativo. No se documenta el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO.

## Capacidades

- Síntesis de voz (text-to-speech) como tarea principal del pipeline.
- Inferencia en GPU mediante backend Vulkan 1.1 con acceso a storage buffers de 16 bits.
- Carga mediante motor nativo propio (Kokoro TTS), no mediante runtimes estándar de Python.
- Verificación de integridad de pesos mediante SHA-256 incluido en el repositorio.
- Perfiles de voz suministrados por separado desde el repositorio de Hexgrad.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, visión, audio de entrada ni modo de pensamiento.

## Casos de uso

- Síntesis de voz en aplicaciones de escritorio con GPU Vulkan: el motor nativo carga `model.bin` directamente y evita el stack de PyTorch, lo que reduce el tamaño de la distribución y las dependencias en entornos de escritorio con drivers Vulkan.
- Lectura de texto en asistentes locales: con 82 millones de parámetros y pesos en FP16, el modelo puede generar voz en tiempo real en GPUs de consumo con soporte Vulkan 1.1, integrándose en asistentes de escritorio sin conexión.
- Generación de audio para accesibilidad: conversión de texto a voz para lectores de pantalla o interfaces de accesibilidad en aplicaciones nativas que ya utilizan Vulkan para renderizado.
- Integración en pipelines de videojuegos o motores gráficos: al compartir la API Vulkan con el motor de render, la inferencia puede ejecutarse en la misma GPU sin cambiar de contexto gráfico.
- Prototipado de voces personalizadas: combinando este empaquetado con los perfiles de voz de Hexgrad, se pueden evaluar distintas voces sobre el mismo motor nativo sin recargar el modelo.
- Distribución de TTS embebido: el repositorio de 0,2 GB y el formato binario compacto facilitan empaquetar el modelo en instaladores o imágenes de contenedor para despliegues en dispositivos con Vulkan.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el fichero de pesos ocupa 164.214.080 bytes (aproximadamente 157 MiB), por lo que la huella de memoria del modelo es inferior a 1 GB una vez cargado.
- GPU recomendadas: no se especifican modelos concretos; el requisito documentado es soporte de Vulkan 1.1 y acceso a storage buffers de 16 bits.
- GPU de consumo: no se confirma compatibilidad con modelos concretos; cualquier GPU con Vulkan 1.1 y 16-bit storage buffer access debería poder ejecutar el backend.
- Opciones de despliegue: motor nativo Kokoro TTS con backend Vulkan; no es compatible con vLLM, llama.cpp, Ollama, TGI, Transformers ni ONNX Runtime.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Kokoro-82M-FP16-Vulkan (esta ficha) | 82 M (81,76 M empaquetados) | No disponible | Binario Vulkan propio | Apache 2.0 | Hugging Face, 0 descargas |
| hexgrad/Kokoro-82M (base) | 82 M | No disponible | Checkpoint PyTorch (`kokoro-v1_0.pth`) | Apache 2.0 | Hugging Face, modelo de referencia |
| Otras alternativas TTS | No disponible | No disponible | No disponible | No disponible | No disponible |

La única comparación documentada es con el modelo base `hexgrad/Kokoro-82M`, del que esta conversión deriva. No se dispone de datos de rendimiento ni de otros modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- El fichero `model.bin` utiliza un layout binario propio y no puede cargarse con `torch.load`, Transformers ni ONNX Runtime; requiere el motor nativo Kokoro TTS.
- El backend Vulkan exige Vulkan 1.1 y acceso a storage buffers de 16 bits; GPUs o drivers sin esta capacidad no podrán ejecutar el modelo.
- Las voces no están incluidas en este repositorio y deben obtenerse por separado del repositorio de Hexgrad.
- No se documentan sesgos, riesgo de alucinación ni limitaciones de idioma en esta model card; se remite a la model card del modelo base.
- El repositorio registra 0 descargas y 0 likes, por lo que no hay evidencia pública de uso en producción.
- La licencia Apache 2.0 permite uso comercial, pero las condiciones de uso previstas y las limitaciones deben consultarse en la model card de `hexgrad/Kokoro-82M`.
- El tamaño temporal del buffer del generador es una característica del runtime, no del fichero de pesos, y debe contemplarse en la planificación de memoria.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/EmilioGava/Kokoro-82M-FP16-Vulkan
- Modelo base: https://huggingface.co/hexgrad/Kokoro-82M
- Revisión del checkpoint original: https://huggingface.co/hexgrad/Kokoro-82M/tree/f3ff3571791e39611d31c381e3a41a3af07b4987
- Voces del modelo base: https://huggingface.co/hexgrad/Kokoro-82M/tree/f3ff3571791e39611d31c381e3a41a3af07b4987/voices
- Motor Kokoro TTS: https://gitlab.com/EmilioGava/kokoro-tts
