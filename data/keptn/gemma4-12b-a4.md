# keptn/gemma4-12b-a4

## Resumen

Gemma 4 12B-it a4 es una cuantizacion de 4 bits del modelo multimodal google/gemma-4-12B-it, preparada por el usuario keptn para el motor de inferencia radiance sobre GPUs AMD RDNA4. El repositorio empaqueta los pesos del trunk en un unico fichero de 8,79 GiB en formato propietario `.rad`, con pesos int4 con punto cero (GPTQ), activaciones int8 y el cabezal asistente de Google para decodificacion especulativa. El modelo procesa texto, imagen y audio, y mantiene la ventana de contexto original de 262.144 tokens.

La relevancia de esta ficha es doble. Por un lado, documenta una via de despliegue de Gemma 4 12B sobre hardware AMD consumer y profesional (Radeon AI PRO R9700) mediante ROCm, un terreno tradicionalmente dominado por CUDA. Por otro, el repositorio fue archivado el 26 de noviembre de 2026 y el propio autor redirige a `keptn/gemma4-12b-exl3`, de menor tamano y misma calidad, ejecutable en radiance 2.3.0 o superior. Cualquier evaluacion nueva deberia partir de esa alternativa.

El modelo base es un transformer multimodal de Google de 12.000 millones de parametros, con torre de vision y codificador de audio en bf16 que esta cuantizacion conserva intactos. La licencia declarada es Apache 2.0, la del modelo original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (texto, vision, audio) con cabezal asistente para decodificacion especulativa |
| Parametros totales | 12.000 millones (modelo base gemma-4-12B-it) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 262.144 tokens |
| Tipos de cuantizacion | Pesos int4 con punto cero (GPTQ, una escala f16 por cada 128 pesos); activaciones int8 (una escala por token y 128 valores); lm_head int8 (escala bf16 por 128 pesos); cabezal asistente en bf16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `.rad` (formato propietario del motor radiance); fichero unico de 8,79 GiB; repositorio de 9,4 GB |

## Arquitectura y entrenamiento

El modelo base es un transformer multimodal de Google que integra un trunk de lenguaje, una torre de vision y un codificador de audio. Esta version no reentrena el modelo: aplica cuantizacion GPTQ de 4 bits con punto cero sobre todas las capas lineales del trunk, mantiene las activaciones en int8 y deja la torre de vision y el codificador de audio en bf16. El cabezal `lm_head` se cuantiza a int8 con escala bf16 por grupo de 128 pesos, y el cabezal asistente de Google (`gemma-4-12B-it-assistant`) se conserva en bf16 para la decodificacion especulativa con 3 tokens draft.

La innovacion tecnica principal es la integracion del motor radiance, desarrollado por StillDeadcode, con kernels int4 y GPTQ propios (libquant) orientados a RDNA4. El conjunto de calibracion empleado es `keptn/quant-calibration`. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si el modelo base uso RLHF o DPO, ya que la model card no lo detalla.

## Capacidades

- Generacion de texto y razonamiento en modo conversacional, con plantilla de chat propia y modo thinking activable por peticion.
- Procesamiento de imagenes (image-text-to-text): descripcion, respuesta a preguntas visuales y lectura de documentos.
- Procesamiento de audio: transcripcion y respuesta a partir de clips de voz.
- Decodificacion especulativa mediante cabezal asistente de Google con 3 tokens draft, que acelera la generacion.
- Ventana de contexto de 262.144 tokens, adecuada para documentos largos y conversaciones multi-turno extensas.
- Soporte de tool calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Modo thinking desactivable por defecto y activable por peticion con `enable_thinking`.

## Casos de uso

- Analisis de documentos escaneados: el modelo recibe imagenes de paginas y responde preguntas sobre su contenido; la model card valida este uso con DocVQA y AI2D, con 20 de 20 respuestas identicas al original bf16.
- Transcripcion y comprension de audio: con un WER de 6,81% en LibriSpeech test-clean (frente a 6,68% del original), es apto para actas de reunion y notas de voz en pipelines internos.
- Asistentes conversacionales de contexto largo: los 262.144 tokens permiten mantener sesiones completas de hasta 8 secuencias simultaneas en una sola GPU, segun el informe de arranque de radiance.
- Despliegue sobre hardware AMD: el formato esta pensado para Radeon AI PRO R9700 con ROCm, lo que permite montar inferencia en estaciones de trabajo AMD sin depender de CUDA.
- Servicio de inferencia con throughput medio: 231 tokens/s en decodificacion de un stream y 557 tokens/s agregados en 4 streams sobre 4 tarjetas, suficiente para APIs internas de baja concurrencia.
- Procesamiento por lotes de prefill largo: 2.904 tokens/s de prefill a 24k tokens en 4 tarjetas, util para resumir o clasificar documentos extensos.
- Prototipado de pipelines multimodales: al agrupar texto, vision y audio en un solo fichero de 8,79 GiB, simplifica el despliegue en entornos de investigacion con recursos limitados.

## Benchmarks y rendimiento

Calidad frente al original bf16 en las 80 preguntas de MT-Bench (ambos turnos, thinking off, 42.283 tokens de respuesta):

| Metrica | Este fichero | keptn/gemma4-12b-i8g |
|---|---|---|
| KL media | 0,0518 | 0,00542 |
| KL percentil 99 | 0,647 | 0,0659 |
| Mismo token top | 93,9% | 97,9% |
| Ratio de perplejidad | x0,988 | x1,000 |

Rendimiento en 4 x Radeon AI PRO R9700 a 215 W, radiance 2.0.0, KV i8, 3 tokens draft, thinking off (BetterBench 0.6.1, temperatura 0,7, mediana):

| Metrica | 4 tarjetas |
|---|---|
| Decodificacion, un stream | 231,0 tokens/s |
| Prefill a 24k tokens | 2.904 tokens/s |
| 4 streams, total | 557 tokens/s |

Vision y audio (fichero bf16 equivalente, greedy, thinking off, 2 tarjetas):

| Entrada | Casos | Misma respuesta | KL media | Mismo token top |
|---|---|---|---|---|
| Imagenes (DocVQA y AI2D) | 20 | 20/20 | 0,00184 | 149/149 |
| Audio (LibriSpeech test-clean) | 12 | 11/12 | 0,00068 | 350/351 |

WER en audio: 6,68% con HF transformers y 6,81% con radiance.

## Requisitos de hardware

- VRAM estimada: 8,79 GiB de pesos mas cache KV. Con `max-model-len: 262144` y 8 secuencias en i8, radiance reserva 17,68 GiB por tarjeta con 1 GPU y 16,87 GiB por tarjeta con 2 GPUs.
- GPU recomendadas: Radeon AI PRO R9700 (probado con 1, 2 y 4 tarjetas). Requiere arquitectura RDNA4 y ROCm.
- Cabe en GPU consumer: no confirmado; la model card solo documenta R9700. No hay datos para RX 9000 series ni para GPUs NVIDIA.
- Motor de despliegue: exclusivamente radiance 2.0.0 o superior, via imagen Docker `stilldeadcode/radiance:2.0.0`. No hay soporte de vLLM, llama.cpp, Ollama ni TGI para este formato.
- Configuracion: `tp` de 1, 2 o 4; `p2p: on` solo con mas de una tarjeta; `vision-tower-placement: ram` para alojar la torre de vision en RAM.
- Latencia y throughput: 231 tokens/s de decodificacion en un stream con 4 tarjetas; no hay mediciones con 1 o 2 tarjetas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Motor | Estado |
|---|---|---|---|---|---|---|
| keptn/gemma4-12b-a4 | 12B | 262.144 | `.rad` int4 GPTQ | Apache 2.0 | radiance 2.0.0+ | Archivado |
| keptn/gemma4-12b-exl3 | 12B | 262.144 | EXL3 | Apache 2.0 | radiance 2.3.0+ | Recomendado por el autor |
| keptn/gemma4-12b-i8g | 12B | 262.144 | `.rad` int8 | Apache 2.0 | radiance 2.0.0+ | Activo |
| google/gemma-4-12B-it | 12B | 262.144 | safetensors bf16 | Apache 2.0 | transformers y otros | Original |

La comparativa se limita a variantes del mismo modelo base porque la informacion disponible no incluye alternativas de otros desarrolladores. Frente a i8g, esta version pierde precision (KL media 0,0518 frente a 0,00542) a cambio de un fichero mas pequeno; frente a exl3, el propio autor indica que exl3 ofrece el mismo tamano menor con la misma calidad.

## Limitaciones y advertencias

- Repositorio archivado desde el 26 de noviembre de 2026: no recibira actualizaciones ni correcciones. Migrar a `keptn/gemma4-12b-exl3`.
- Dependencia total del motor radiance: el formato `.rad` no es portable a vLLM, llama.cpp, Ollama ni TGI, lo que limita la integracion en infraestructuras existentes.
- Solo documentado para AMD RDNA4 con ROCm; no hay validacion en NVIDIA ni en GPUs consumer.
- La velocidad solo se midio con 4 tarjetas; no hay datos de latencia con 1 o 2.
- Las pruebas de vision y audio se hicieron con el fichero bf16 equivalente, no con este fichero int4; el autor lo reconoce como limite explicito.
- Perdida de precision medible: 93,9% de coincidencia en el token top frente al 97,9% de la variante int8, con KL en el percentil 99 de 0,647.
- Riesgo de alucinacion inherente al modelo base; no hay evaluaciones de sesgo ni de seguridad en la informacion disponible.
- Idiomas soportados no documentados; no se puede garantizar calidad fuera del ingles sin validacion propia.
- Aunque la licencia es Apache 2.0, conviene revisar los terminos del modelo base de Google antes de uso comercial.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/keptn/gemma4-12b-a4
- Modelo base: https://huggingface.co/google/gemma-4-12B-it
- Alternativa recomendada: https://huggingface.co/keptn/gemma4-12b-exl3
- Variante int8: https://huggingface.co/keptn/gemma4-12b-i8g
- Motor radiance: https://codeberg.org/StillDeadcode/radiance
- Guia Docker de radiance: https://codeberg.org/StillDeadcode/radiance/src/branch/main/docs/DOCKER.md#run-it
- PR inicial de soporte Gemma 4 en radiance: https://codeberg.org/StillDeadcode/radiance/pulls/75
- Dataset de calibracion: https://huggingface.co/datasets/keptn/quant-calibration
- MT-Bench human judgments: https://huggingface.co/datasets/lmsys/mt_bench_human_judgments
- LibriSpeech: https://huggingface.co/datasets/openslr/librispeech_asr
