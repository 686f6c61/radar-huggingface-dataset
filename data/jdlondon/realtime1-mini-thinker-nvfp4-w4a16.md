# JDlondon/Realtime1-mini-Thinker-NVFP4-W4A16

## Resumen

Realtime1-mini-Thinker-NVFP4-W4A16 es una cuantización de solo pesos en formato NVFP4 del modelo Fish Audio Realtime1-mini-Thinker, un modelo de razonamiento de 35B parámetros totales con 3B activos (arquitectura MoE) que recibe voz y produce texto. Lo publica el usuario JDlondon como obra derivada de la comunidad, no como lanzamiento oficial de Fish Audio, y su objetivo es reducir el peso en disco de unos 70 GB en BF16 a 26,1 GB para que quepa en una única NVIDIA DGX Spark (GB10) con margen para la caché KV.

La cuantización afecta únicamente a los expertos enrutados (proyecciones `gate_up_proj` y `down_proj` de 40 capas por 256 expertos), que pasan a FP4 E2M1 con una escala FP8 E4M3 por cada 16 valores y una escala global FP32; el resto de tensores (encoder de audio, atención completa y GDN, expertos compartidos, routers, embeddings, `lm_head` y capa MTP) permanecen en BF16. Es relevante ahora porque permite servir un modelo de voz conversacional con decodificación especulativa MTP en hardware de escritorio de gama alta, alcanzando 123 tok/s en decodificación de un solo flujo según la model card.

El modelo está orientado a agentes de voz en tiempo real con modo de razonamiento (etiquetas think) y se distribuye bajo la Fish Audio Community License 1.1, con umbral de ingresos para uso comercial y licencia separada si se ofrece como servicio alojado.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | MoE transformer con encoder de audio, capas GDN y atención completa; incluye capa MTP para decodificación especulativa |
| Parámetros totales | 35B (según la model card del modelo base: 35B-A3B) |
| Parámetros activos | 3B (A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | NVFP4 W4A16 (pesos de expertos enrutados en FP4 E2M1, activaciones en BF16); formato `compressed-tensors` `nvfp4-pack-quantized` |
| Idiomas soportados | inglés (en), chino (zh) |
| Licencia | Fish Audio Community License 1.1 (`fish-audio-community-license-1.1`) |
| Formato de pesos | safetensors (compressed-tensors), 26,1 GB en disco |

## Arquitectura y entrenamiento

El modelo base es un modelo de lenguaje de audio (speech-in / text-out) con arquitectura Mixture-of-Experts de 35B parámetros totales y 3B activos, que integra un encoder de audio, capas de atención completa combinadas con capas GDN (gated delta network) y una capa MTP (multi-token prediction) usada para decodificación especulativa. El checkpoint aquí descrito no reentrena el modelo: aplica una cuantización data-free (round-to-nearest con escalas por bloque, sin conjunto de calibración) a los expertos enrutados, manteniendo el resto en BF16. El script de cuantización está disponible en el repositorio de la receta.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si el modelo base empleó RLHF o DPO; esos datos corresponden a la model card de Fish Audio, que no se incluye en la información proporcionada. La innovación técnica destacable de este checkpoint es la combinación de cuantización NVFP4 con kernels W4A16 Marlin en vLLM y decodificación especulativa MTP a K=2, que según el autor duplica la velocidad de decodificación respecto a configuraciones estándar.

## Capacidades

- Entrada de audio y salida de texto (pipeline `audio-text-to-text`), pensado para agentes de voz en tiempo real.
- Modo de razonamiento (etiquetas think), indicado por el sufijo Thinker del nombre.
- Razonamiento numérico verificado por el autor: la suite privada comprueba valores decimales exactos y su polaridad en la respuesta hablada.
- Soporte de contenido de audio estilo OpenAI (`audio`, `audio_url`, `input_audio`) en `chat_template.jinja`, renderizado como `<|audio_start|><|audio_pad|><|audio_end|>` para que llegue al encoder de audio vía `/v1/chat/completions`.
- Capacidades multilingües limitadas a inglés y chino.
- No se documenta soporte de tool calling, function calling ni visión en la información disponible.

## Casos de uso

- Agentes de voz en tiempo real: el modelo recibe audio y devuelve texto con latencia de primer token de 89–101 ms en la receta optimizada sobre una GB10, adecuado para asistentes conversacionales con turnos cortos.
- Atención al cliente automatizada en inglés o chino: la combinación de encoder de audio y modo de razonamiento permite interpretar consultas habladas y generar respuestas textuales coherentes para su posterior síntesis de voz.
- Verificación de cálculos hablados: la suite de evaluación del autor valida valores decimales exactos y su polaridad en la respuesta, lo que lo hace apto para dominios donde el usuario dicta cifras (finanzas, logística, inventario).
- Despliegue en hardware de escritorio de gama alta: con 26,1 GB de pesos y 31,4 GiB de VRAM en la receta, cabe en una sola DGX Spark (GB10) y deja espacio para caché KV en cargas de un solo flujo.
- Integración en pipelines con API compatible con OpenAI: la receta expone `/v1/chat/completions` en `127.0.0.1:8000`, lo que facilita sustituir un endpoint de chat existente por uno con entrada de audio.
- Prototipado de asistentes con razonamiento explícito: el modo think permite inspeccionar el razonamiento intermedio en tareas de varios pasos antes de emitir la respuesta final.
- Evaluación comparativa de cuantizaciones: al mantener el resto de tensores en BF16, sirve como referencia para medir el impacto de NVFP4 en la calidad frente al modelo base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks públicos (MMAU, MMSU, MMAR) sobre este checkpoint; el autor indica explícitamente que no se reejecutaron y que se esperan pequeñas diferencias respecto a las cifras BF16 de Fish Audio.

Rendimiento de decodificación medido por el autor en una única GB10:

| Configuración | Decodificación (temp 0.6 / top-p 0.9 / top-k 30) | Decodificación greedy | TTFT | VRAM |
|---|---|---|---|---|
| Configuración directa, vLLM-Omni anterior | 56,8 tok/s | 58,1 tok/s | 126–141 ms | 52,7 GiB |
| Configuración directa, imagen de la receta | 74,6 tok/s | 78,1 tok/s | 105–113 ms | ~53 GiB |
| Receta con MTP K=2 | 123,2 tok/s | 123,8 tok/s | 89–101 ms | 31,4 GiB |

Evaluación de calidad del autor (suite privada de 10 casos: 8 de auto-reparación y 2 negativos, con comprobación de decimales exactos y polaridad): 18/18 en greedy y 54/54 en tres pasadas a temperatura 0.6.

## Requisitos de hardware

- VRAM estimada: 26,1 GB de pesos en disco; la receta reporta 31,4 GiB de memoria GPU en ejecución con cuantización en carga de capas densas y `lm_head`.
- GPU recomendadas: NVIDIA DGX Spark (GB10), único hardware validado por el autor; no se documentan pruebas en A100, H100 ni RTX 4090.
- GPU de consumo: no cabe en tarjetas de 24 GB (RTX 4090) por el tamaño de pesos; encaja en GPUs con 32 GB o más.
- Opciones de despliegue: vLLM con vLLM-Omni y kernels W4A16 Marlin; la receta `JDLondon7/realtime1-mini-thinker-spark` proporciona `download.sh` y `serve.sh` con API compatible con OpenAI.
- Latencia y throughput: 89–101 ms de TTFT y 123,2–123,8 tok/s en decodificación de un solo flujo con MTP K=2 sobre una GB10.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Realtime1-mini-Thinker NVFP4 W4A16 (este) | 35B totales / 3B activos | no disponible | 123,2 tok/s en GB10 (receta MTP K=2); sin benchmarks públicos reejecutados | Fish Audio Community License 1.1 | Hugging Face, 26,1 GB |
| fishaudio/realtime1-mini-thinker (BF16) | 35B totales / 3B activos | no disponible | cifras BF16 en la model card de Fish; no disponibles aquí | Fish Audio Community License 1.1 | Hugging Face, ~70 GB |
| Alternativas de la misma categoría | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de otros modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- Es una obra derivada de la comunidad, no un lanzamiento oficial de Fish Audio, y no está patrocinada ni respaldada por Fish Audio.
- Los benchmarks públicos de audio (MMAU, MMSU, MMAR) no se han reejecutado sobre este checkpoint; la única evaluación de calidad es una suite privada de 10 casos del autor.
- La cuantización es data-free, por lo que puede introducir degradación no medida en tareas distintas de las verificadas.
- Idiomas limitados a inglés y chino; no hay soporte documentado para castellano.
- Licencia: uso comercial sujeto a un umbral de ingresos y ofrecer el modelo como servicio alojado requiere una licencia separada de Fish Audio; hay que conservar LICENSE y NOTICE y mostrar "Built with Fish Audio" en los productos que lo usen.
- No se documenta longitud de contexto, soporte de tool calling ni comportamiento ante entradas de audio largas.
- El checkpoint tiene 0 descargas y 0 likes en el momento de la consulta, sin validación independiente de terceros.
- El despliegue validado depende de vLLM con vLLM-Omni y kernels Marlin; otros runtimes (llama.cpp, Ollama, TGI) no están soportados por el formato `nvfp4-pack-quantized`.

## Enlaces

- Hugging Face: https://huggingface.co/JDlondon/Realtime1-mini-Thinker-NVFP4-W4A16
- Modelo base: https://huggingface.co/fishaudio/realtime1-mini-thinker
- Repositorio de la receta: https://github.com/JDLondon7/realtime1-mini-thinker-spark
