# lirunki/Qwen2.5-1.5B-Q8-LiteRT-20K

## Resumen

Qwen2.5-1.5B-Q8-LiteRT-20K es una conversión del checkpoint Qwen/Qwen2.5-1.5B-Instruct al formato LiteRT-LM (anteriormente TensorFlow Lite), orientada a inferencia en dispositivo (on-device). Lo publica el usuario lirunki en Hugging Face y no constituye un modelo nuevo: es un artefacto empaquetado del modelo instructivo de 1.500 millones de parámetros de Qwen (Alibaba), cuantizado a 8 bits en pesos con activaciones en punto flotante de 32 bits (receta `dynamic_wi8_afp32`).

El objetivo es ejecutar un LLM de tamaño pequeño en hardware de consumo, como móviles Android o mini-PC, sin necesidad de GPUs dedicadas, usando el runtime LiteRT-LM de Google. El artefacto fija una ventana de contexto de 20.480 tokens (`max_num_tokens=20480`), lo que supone una reducción notable frente a los 32.768 tokens nativos de Qwen2.5, a cambio de un consumo de memoria más predecible.

Es relevante para desarrolladores que quieran integrar generación de texto, razonamiento básico y function calling en aplicaciones locales con licencia Apache 2.0. La model card advierte que la verificación realizada es un smoke test en CPU con un prompt de 6.008 tokens y que no constituye una garantía de rendimiento ni de memoria en dispositivo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5), convertido a LiteRT-LM |
| Parametros totales | 1.500 millones (1.5B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 20.480 tokens (`max_num_tokens=20480`; longitud maxima de secuencia del ejecutor 20.483) |
| Tipos de cuantizacion | Pesos int8 dinamicos, activaciones fp32 (`dynamic_wi8_afp32`) |
| Idiomas soportados | no disponible en la informacion proporcionada (el modelo base Qwen2.5 es multilingue, pero el artefacto no declara idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | `.litertlm` (LiteRT-LM); tamano del artefacto 1.623.261.184 bytes (1,6 GB) |
| Checkpoint origen | Qwen/Qwen2.5-1.5B-Instruct @ 989aa7980e4cf806f80c7fef2b1adb7bc71aa306 |
| SHA-256 del artefacto | 1a03d1120d43b5adbf1c42720f2846b1b029c302399f1c0b555dad85bf618a79 |
| Function calling | Metadatos habilitados; comportamiento real del bucle en Android no validado |
| Libreria | litert-lm |

## Arquitectura y entrenamiento

El modelo subyacente es Qwen2.5-1.5B-Instruct, un transformer decoder-only de 1.500 millones de parámetros con atención causal estándar y ajuste instructivo realizado por Qwen (Alibaba). No se dispone en la información proporcionada de detalles sobre el número de tokens de entrenamiento, la composición del dataset ni las etapas de RLHF o DPO aplicadas por Qwen; esos datos corresponden a la model card original del modelo base, no incluida aquí.

La contribución de este artefacto es el proceso de conversión y cuantización: se toma el checkpoint original y se transforma a LiteRT-LM con cuantización dinámica de pesos a int8 y activaciones en fp32, fijando la caché KV a 20.480 tokens. El resultado es un fichero único de 1,6 GB que un runtime LiteRT-LM puede cargar en CPU. La model card indica que la verificación consistió en aceptar un prompt de 6.008 tokens en CPU y devolver el estado READY, sin medir latencia ni memoria en dispositivo.

## Capacidades

- Generación de texto en modo instructivo, heredada de Qwen2.5-1.5B-Instruct.
- Razonamiento básico y respuesta a instrucciones de complejidad moderada.
- Generación de código y resolución de problemas matemáticos sencillos, limitada por el tamaño de 1,5B.
- Function calling: los metadatos están habilitados, aunque el comportamiento del bucle de llamadas en Android no está validado según el autor.
- Conversaciones multi-turno dentro de la ventana de 20.480 tokens.
- Capacidades multilingües: no declaradas explícitamente para este artefacto; dependen del modelo base.
- Ejecución on-device en CPU mediante LiteRT-LM, sin GPU dedicada.

## Casos de uso

- Asistentes locales en aplicaciones Android: el artefacto está pensado para cargarse con LiteRT-LM en el dispositivo, permitiendo generar respuestas sin enviar datos a la nube y con una ventana de 20.480 tokens para conversaciones largas.
- Autocompletado y redacción en editores de texto móviles: el tamaño de 1,6 GB y la cuantización int8 permiten incluirlo en apps que necesitan sugerencias de texto sin conexión.
- Clasificación y extracción de información en local: procesar documentos o correos en el propio dispositivo con prompts instructivos, evitando fugas de datos.
- Prototipado de agentes con function calling: los metadatos de llamada a funciones permiten experimentar con herramientas locales, aunque el autor advierte que el bucle en Android no está validado, por lo que conviene probarlo antes de producción.
- Chatbot de soporte en entornos sin conectividad: desplegado en mini-PC o dispositivos edge, puede gestionar conversaciones multi-turno con contexto de hasta 20.480 tokens.
- Educación y tutores offline: generar explicaciones y ejercicios en dispositivos de bajo consumo, con licencia Apache 2.0 que facilita su redistribución.
- Evaluación de runtimes on-device: sirve como banco de pruebas para medir latencia y memoria de LiteRT-LM en CPU con un modelo instructivo real.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo documenta un smoke test en CPU con un prompt de 6.008 tokens que devolvió READY, sin cifras de latencia, throughput ni calidad.

## Requisitos de hardware

- VRAM/RAM estimada: el artefacto ocupa 1,6 GB en disco; en ejecución en CPU se necesita al menos esa cantidad de memoria más la caché KV para 20.480 tokens, cuyo tamaño exacto no está documentado. Como referencia, una caché KV de 20K tokens en un modelo de 1,5B suele requerir varios cientos de MB adicionales, pero no hay cifra oficial.
- GPU recomendadas: no aplica; el artefacto está orientado a CPU mediante LiteRT-LM. No se documenta soporte de GPU.
- ¿Cabe en GPU de consumo? El formato `.litertlm` no es directamente compatible con runtimes de GPU como vLLM o llama.cpp; para GPU habría que usar el checkpoint original de Qwen2.5-1.5B-Instruct en otro formato.
- Opciones de despliegue: LiteRT-LM (runtime de Google) en CPU, especialmente en Android. Para otros entornos, usar el modelo base Qwen2.5-1.5B-Instruct con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles; el autor no proporciona mediciones en dispositivo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Enfoque |
|---|---|---|---|---|---|
| Qwen2.5-1.5B-Q8-LiteRT-20K | 1,5B | 20.480 | `.litertlm` | Apache 2.0 | On-device CPU (LiteRT-LM) |
| Qwen2.5-1.5B-Instruct (original) | 1,5B | 32.768 | safetensors | Apache 2.0 | Servidor/GPU, multilingue |
| Gemma 2 2B | 2B | 8.192 | safetensors, GGUF | Gemma license | Servidor y on-device |
| Llama 3.2 1B Instruct | 1,2B | 128K | safetensors, GGUF | Llama 3.2 license | Servidor y on-device |

La comparativa con Gemma 2 2B y Llama 3.2 1B se basa en características generales conocidas de esos modelos; no se dispone de benchmarks del artefacto LiteRT para comparar rendimiento real. La ventaja principal de este artefacto frente al checkpoint original es el formato empaquetado para LiteRT-LM y la reducción de contexto a 20.480 tokens para acotar memoria.

## Limitaciones y advertencias

- No es un modelo nuevo: es una conversión del checkpoint Qwen2.5-1.5B-Instruct; los sesgos y limitaciones del modelo base se heredan.
- Riesgo de alucinación inherente a un modelo de 1,5B, especialmente en tareas de razonamiento complejo o datos factuales.
- Ventana de contexto reducida a 20.480 tokens frente a los 32.768 del modelo base.
- Idiomas soportados no declarados para este artefacto; verificar el comportamiento multilingüe antes de usarlo en producción.
- Function calling con metadatos habilitados pero sin validación del bucle real en Android según el autor.
- Sin benchmarks ni mediciones de latencia o memoria en dispositivo; el smoke test en CPU no garantiza rendimiento.
- Formato `.litertlm` específico de LiteRT-LM: no es portable a vLLM, llama.cpp u Ollama sin reconvertir desde el modelo base.
- Licencia Apache 2.0 permite uso comercial, pero conviene revisar las condiciones del modelo base Qwen2.5 y de las dependencias del runtime LiteRT-LM.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: poca validación comunitaria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/lirunki/Qwen2.5-1.5B-Q8-LiteRT-20K
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
- Repositorio de Qwen2.5: https://github.com/QwenLM/Qwen2.5
- LiteRT (Google AI Edge): https://ai.google.dev/edge/litert
- LiteRT-LM: https://github.com/google-ai-edge/LiteRT-LM
