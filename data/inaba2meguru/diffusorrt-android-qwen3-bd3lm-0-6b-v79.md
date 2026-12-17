# Inaba2Meguru/DiffusorRT-Android-Qwen3-BD3LM-0.6B-V79

## Resumen

DiffusorRT-Android-Qwen3-BD3LM-0.6B-V79 es un paquete de ejecución compilado por Inaba2Meguru para la aplicación DiffusorRT en Android, destinado a ejecutar el modelo Qwen3-BD3LM-0.6B (un modelo de chat de difusión por bloques) sobre la NPU Hexagon V79 del SoC Snapdragon 8 Elite (SM8750) en FP16. No es un checkpoint de Transformers ni una aplicación: contiene binarios de contexto `qnn.htp` generados con QAIRT 2.45.0.260326, el `phone.json` de la app y los activos del tokenizador (`bpe.json`).

El modelo subyacente es `dllm-hub/Qwen3-0.6B-diffusion-bd3lm-v0.1`, una variante de Qwen3 de 0.6B parámetros adaptada a decodificación por difusión de bloques (BD3LM), con aproximadamente 0.6B parámetros totales. Su relevancia radica en que demuestra la ejecución local de un modelo de difusión de bloques en un móvil de gama alta mediante compilación a NPU, un caso poco habitual frente a los despliegues estándar en GPU o CPU.

El repositorio ocupa 5.5 GB y se distribuye bajo licencia Apache 2.0, heredada del modelo base. La información pública sobre idiomas, pipeline y benchmarks es muy limitada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con decodificacion por difusion de bloques (BD3LM), derivada de Qwen3 |
| Parametros totales | 0.6B (segun el nombre del modelo base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FP16 (unico formato incluido en el paquete) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Binarios de contexto QNN HTP (`qnn.htp`, QAIRT 2.45.0.260326) para NPU Hexagon V79; no incluye safetensors ni GGUF |

## Arquitectura y entrenamiento

El modelo base `Qwen3-0.6B-diffusion-bd3lm-v0.1` parte de Qwen3-0.6B y lo adapta a un esquema de difusión de bloques (BD3LM, *block diffusion language model*), en el que la generación de texto se realiza desenmascarando bloques de tokens de forma iterativa en lugar de autoregresivamente token a token. Esta variante permite paralelizar la decodificación dentro de cada bloque y, en teoría, reducir el número de pasos de generación frente a un modelo autoregresivo equivalente.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni si hubo etapas de RLHF o DPO. El paquete publicado por Inaba2Meguru no incluye pesos originales: solo contiene los binarios compilados para la NPU Hexagon V79 del Snapdragon 8 Elite, junto con el `phone.json` y el `bpe.json` necesarios para la app DiffusorRT. La compilación se realizó con QAIRT 2.45.0.260326 y los binarios solo se ejecutan en esa NPU concreta.

## Capacidades

- Generación de texto conversacional (modelo de chat) mediante decodificación por difusión de bloques.
- Ejecución local en dispositivo Android con NPU Hexagon V79, sin necesidad de conexión a servidores.
- Integración con la aplicación DiffusorRT mediante el archivo `android-pack.json`, que describe rutas, tamaños y hashes SHA-256 de cada fichero.
- Soporte de tokenización BPE mediante `bpe.json`.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Tool calling, function calling, agentes y razonamiento multi-paso: no disponibles en la información proporcionada.
- Modo thinking, visión o audio: no disponibles en la información proporcionada.

## Casos de uso

- Asistente conversacional offline en móvil: el paquete permite ejecutar un modelo de chat de 0.6B directamente en la NPU del Snapdragon 8 Elite, útil para aplicaciones que requieren privacidad y funcionamiento sin red.
- Prototipado de modelos de difusión de bloques en dispositivo: investigadores interesados en BD3LM pueden evaluar el comportamiento de la decodificación por bloques en hardware móvil real sin montar infraestructura de GPU.
- Integración en la app DiffusorRT: los desarrolladores de la app pueden fijar el repositorio a un commit y descargar los ficheros descritos en `android-pack.json` (4.25 GB en total) para empaquetar el modelo en la carpeta `Android/data/ai.diffusorrt.phone/files/models/qwen3-bd3-v79/`.
- Evaluación de compilación QNN HTP: equipos que trabajen con QAIRT pueden usar este paquete como referencia de cómo compilar un transformer de 0.6B a binarios de contexto para Hexagon V79.
- Demostraciones de inferencia local de bajo consumo: al ejecutarse en NPU en FP16, es adecuado para demos en ferias o entornos sin conectividad donde se quiera mostrar generación de texto en un móvil.
- Benchmarking de hardware móvil: el paquete permite medir latencia y throughput de un modelo de difusión de bloques en SM8750, aunque los resultados dependen del dispositivo y del prompt.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- Hardware objetivo: SoC Snapdragon 8 Elite (SM8750) con NPU Hexagon V79. Los binarios `qnn.htp` solo se ejecutan en esa NPU.
- VRAM/RAM: no disponible de forma explícita; el paquete completo ocupa 5.5 GB en el repositorio y la descarga para la app se indica en 4.25 GB.
- GPU recomendadas: no aplica; el despliegue es en NPU móvil, no en GPU de escritorio.
- Compatibilidad con GPU consumer: no disponible; el paquete no incluye pesos en safetensors ni GGUF para ejecutar en RTX, A100 o H100.
- Opciones de despliegue: aplicación DiffusorRT en Android con QAIRT 2.45.0.260326. No se indica soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; la model card indica que los resultados de hardware, cuando se reportan, son específicos del dispositivo y del prompt.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DiffusorRT-Android-Qwen3-BD3LM-0.6B-V79 | 0.6B | no disponible | QNN HTP (NPU Hexagon V79) | Apache 2.0 | Hugging Face, solo para Snapdragon 8 Elite |
| dllm-hub/Qwen3-0.6B-diffusion-bd3lm-v0.1 | 0.6B | no disponible | pesos originales (no especificado) | no disponible | Hugging Face |
| Qwen3-0.6B (base) | 0.6B | no disponible | safetensors, GGUF (segun distribucion habitual) | Apache 2.0 | Hugging Face |

La comparativa se limita a los modelos mencionados en la información proporcionada; no se dispone de datos de rendimiento para establecer diferencias cuantitativas.

## Limitaciones y advertencias

- El paquete solo funciona en la NPU Hexagon V79 del Snapdragon 8 Elite (SM8750); no es portable a otros SoC ni a GPU de escritorio.
- No incluye los pesos originales en safetensors ni GGUF, por lo que no puede cargarse directamente en Transformers, vLLM, llama.cpp u Ollama.
- La model card advierte de que no es una aplicación ni un checkpoint de Transformers, sino datos compilados para DiffusorRT.
- Los resultados de hardware dependen del dispositivo y del prompt, según el autor.
- No hay información sobre sesgos, riesgo de alucinación, idiomas soportados ni longitud de contexto.
- La licencia Apache 2.0 permite uso comercial, pero los derechos de los autores originales del modelo base se mantienen según el aviso de atribución incluido en `Licenses/BD3LM`.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica una validación comunitaria nula.
- Para integración en la app se recomienda fijar el repositorio a un commit concreto y verificar los SHA-256 de `android-pack.json`.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Inaba2Meguru/DiffusorRT-Android-Qwen3-BD3LM-0.6B-V79
- Modelo base: https://huggingface.co/dllm-hub/Qwen3-0.6B-diffusion-bd3lm-v0.1
- Revisión del modelo base citada: https://huggingface.co/dllm-hub/Qwen3-0.6B-diffusion-bd3lm-v0.1/tree/60f77bba67ba94231c16f5fb29bc66c500b038f1
