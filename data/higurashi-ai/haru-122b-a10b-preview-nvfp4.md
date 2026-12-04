# higurashi-ai/Haru-122B-A10B-Preview-NVFP4

## Resumen

Haru-122B-A10B-Preview-NVFP4 es la version cuantizada en NVFP4 de Haru-122B-A10B-Preview, un modelo de dialogo hablado en full-duplex desarrollado por higurashi-ai. Se obtiene mediante preentrenamiento continuado a partir de Qwen/Qwen3.5-122B-A10B, un modelo de lenguaje con arquitectura de mezcla de expertos (MoE) de 122.000 millones de parametros totales y aproximadamente 10.000 millones activos por token. Sobre esa base se anaden las partes de audio del sistema Haru (proyecciones de audio, cabeza MeanFlow y codec de audio) y se entrena con dialogo hablado.

La innovacion principal es el diseno full-duplex: cada 133 ms, el latente de voz del usuario, el token de texto previo del modelo y su latente de voz anterior se suman en una unica posicion del modelo de lenguaje, que predice el siguiente token de texto y, mediante la cabeza MeanFlow, el siguiente latente de audio. Esto permite conversacion simultanea en ambos sentidos, no por turnos.

Esta version NVFP4 aplica entrenamiento consciente de cuantizacion (QAT) para dejar los expertos enrutados en 4 bits, reduciendo el peso del repositorio a unos 80 GB y permitiendo ejecutarlo en una sola GPU Blackwell (RTX PRO 6000, B200, B300, DGX Spark GB10). Es una version preview orientada a investigacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con modulos de audio (proyecciones, cabeza MeanFlow, codec); full-duplex speech-to-speech |
| Parametros totales | 123.340.813.569 |
| Parametros activos | Aproximadamente 10B por token (heredado de Qwen3.5-122B-A10B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4 (E2M1 con escalas E4M3 por bloque de 16 entradas) en expertos enrutados; bfloat16 en el resto; tambien existe build GGUF con IQ2_S + IQ4_XS |
| Idiomas soportados | en, es, pt, de, fr, zh, ja, ru, ko |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (NVIDIA ModelOpt NVFP4); GGUF disponible en repositorio separado |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-122B-A10B, un MoE de 122B parametros con unos 10B activos por token. Sobre esa base se incorporan las piezas de audio de Haru (proyecciones de audio, cabeza de prediccion MeanFlow y codec de audio) y se realiza preentrenamiento continuado en dialogo hablado, con el mismo esquema de frames que Haru-4B. Cada frame de 133 ms fusiona en una sola posicion del modelo de lenguaje tres senales: el latente de voz del usuario, el token de texto previo del modelo y su latente de voz anterior. La salida predice el siguiente token de texto y, a traves de la cabeza MeanFlow, el siguiente latente de audio.

Tras el preentrenamiento continuado se aplica un ajuste supervisado corto para estabilizar las conversaciones, usando 300 horas de dialogo full-duplex sintetico (generado por un LLM full-duplex interno y vocalizado por un TTS full-duplex interno) junto con grabaciones reales de conversacion a dos canales. Finalmente, la cuantizacion se realiza mediante entrenamiento consciente de cuantizacion (QAT), no como cuantizacion post-entrenamiento: partiendo del modelo bfloat16, con tasa de aprendizaje 1e-5, se cuantizan pesos y entradas de los expertos a NVFP4 en la pasada forward. Solo los expertos enrutados (`lm.layers.N.mlp.experts.*`) quedan en NVFP4; atencion, atencion lineal, expertos compartidos, router, embeddings, capa de salida, partes de audio y codec permanecen en bfloat16. El formato es NVIDIA ModelOpt NVFP4 con una escala por experto (weight empaquetado E2M1, weight_scale E4M3 por bloque de 16 entradas, weight_scale_2 por experto e input_scale calibrada). El entrenamiento tambien cuantizo la cache de atencion, aunque en inferencia no se aplica escala de cache.

## Capacidades

- Dialogo hablado full-duplex: entrada y salida de audio simultaneas, con frames de 133 ms.
- Generacion de texto y de voz de forma conjunta en cada frame.
- Speech-to-speech (audio-audio) como pipeline principal.
- Razonamiento y generacion de texto heredados del backbone Qwen3.5-122B-A10B.
- Soporte multilingue en nueve idiomas: ingles, espanol, portugues, aleman, frances, chino, japones, ruso y coreano.
- Capacidad de conversacion multi-turno con contexto de audio y texto combinados.
- No se documenta en la informacion disponible soporte explicito de tool calling, function calling ni modo thinking.

## Casos de uso

- Asistentes de voz conversacionales en tiempo real: el diseno full-duplex permite interrupciones y solapamiento natural entre hablante y modelo, adecuado para atencion al cliente telefonica o por voz.
- Traduccion simultanea hablada: con soporte para nueve idiomas y procesamiento por frames de 133 ms, puede plantearse como interprete en conversaciones entre hablantes de distintos idiomas.
- Agentes de voz para soporte tecnico: combinando el backbone de lenguaje de 122B con la salida de audio, puede mantener dialogos largos y tecnicos con contexto rico.
- Investigacion en interaccion humano-maquina: la version preview esta pensada para experimentacion academica sobre dialogo full-duplex y modelos de audio-lenguaje.
- Prototipos de tutoria o acompanamiento hablado: conversacion continua con retroalimentacion inmediata en contextos educativos o de accesibilidad.
- Evaluacion de despliegue en hardware Blackwell: sirve como referencia para medir viabilidad de MoE de 122B cuantizado en una sola GPU en pipelines de audio en produccion.
- Generacion de dialogos sinteticos: su naturaleza full-duplex y multilingue permite generar conversaciones habladas de entrenamiento o evaluacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: aproximadamente 80 GB para los pesos NVFP4; se recomienda contar con margen adicional para cache KV, buffers de audio y codec.
- GPU recomendadas: una sola GPU Blackwell, como RTX PRO 6000, B200, B300 o DGX Spark (GB10).
- No cabe en GPU de consumo convencionales (RTX 4090, 3090, etc.) por el tamano de 80 GB; para esos casos el autor remite a la build GGUF con `haru_llama`, que mantiene los expertos en memoria host y el resto en una GPU.
- Despliegue: vLLM 0.32.0 con vllm-omni 0.32.0 y el plugin `haru_vllm`; el backend MoE debe ser `cutlass` (FlashInfer TRT-LLM, por defecto en Blackwell, se rechaza al arrancar porque elige los expertos por si mismo y el modelo anade un sesgo de router). El repositorio GGUF usa llama.cpp mediante `haru_llama`.
- Latencia y throughput: no disponibles en la informacion proporcionada; el frame de 133 ms marca la granularidad temporal del modelo.

## Comparativa con modelos similares

| Modelo | Parametros | Cuantizacion | Hardware | Licencia | Notas |
|---|---|---|---|---|---|
| Haru-122B-A10B-Preview-NVFP4 | 123B totales, ~10B activos | NVFP4 (expertos) + bfloat16 | 1 GPU Blackwell (~80 GB) | apache-2.0 | Version preview full-duplex cuantizada |
| Haru-122B-A10B-Preview | 123B totales, ~10B activos | bfloat16 | 1 o varias GPU (~250 GB) | apache-2.0 | Mismo modelo sin cuantizar |
| Haru-122B-A10B-Preview-GGUF | 123B totales, ~10B activos | NVFP4 o IQ2_S + IQ4_XS | Expertos en host, resto en 1 GPU | apache-2.0 | Para GPUs que no admiten 80 GB |
| Haru-4B | 4B densos | bfloat16 | GPU consumer | apache-2.0 | Modelo base denso de la familia |

## Limitaciones y advertencias

- Es una version preview: el autor la publica para investigacion, no como producto final.
- Los detalles del ajuste supervisado y del dataset sintetico se publicaran mas adelante; la trazabilidad del entrenamiento es parcial.
- La cuantizacion NVFP4 solo afecta a los expertos enrutados; el resto en bfloat16 implica que el ahorro de memoria depende del reparto de pesos entre expertos y demas modulos.
- La cache de atencion se cuantizo en entrenamiento pero no se aplica escala en inferencia; puede haber diferencias sutiles respecto al modelo bfloat16.
- El backend MoE debe ser `cutlass`; FlashInfer TRT-LLM se rechaza, lo que limita opciones de despliegue en Blackwell.
- Riesgo de alucinacion y sesgos: no documentado en la informacion disponible, pero aplicable por herencia del backbone de lenguaje.
- Licencia apache-2.0 permite uso comercial, pero al ser preview conviene validar estabilidad en produccion.
- No se documentan limitaciones especificas de contexto ni de idioma mas alla de los nueve idiomas listados.

## Enlaces

- Hugging Face: https://huggingface.co/higurashi-ai/Haru-122B-A10B-Preview-NVFP4
- Modelo base bfloat16: https://huggingface.co/higurashi-ai/Haru-122B-A10B-Preview
- Version GGUF: https://huggingface.co/higurashi-ai/Haru-122B-A10B-Preview-GGUF
- Haru-4B: https://huggingface.co/higurashi-ai/Haru-4B
- Qwen3.5-122B-A10B: https://huggingface.co/Qwen/Qwen3.5-122B-A10B
- Repositorio de codigo: https://github.com/higurashi-ai/Haru
- vLLM-Omni: https://github.com/vllm-project/vllm-omni
- Blog Haru-4B: https://blog.higurashi.ai/melte/haru4b/
- Blog Haru-4B (japones): https://blog.higurashi.ai/melte/haru4b-ja/
