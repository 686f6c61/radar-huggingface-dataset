# keptn/gemma4-12b-exl3

## Resumen

Gemma 4 12B-it EXL3 (KTQ-v1) es una cuantización de precisión mixta del modelo multimodal google/gemma-4-12B-it, publicada por el usuario keptn y empaquetada específicamente para el motor de inferencia radiance sobre GPUs AMD RDNA 4. No se trata de un modelo nuevo, sino de una conversión del checkpoint oficial de Google a cuatro ficheros EXL3-V3 (trellis con codebook `mad`) que comprimen el modelo original de 24,95 GiB a entre 6,23 y 9,72 GiB según la mezcla de bits por peso elegida.

El interés de esta ficha reside en que demuestra una ruta de despliegue viable para modelos multimodales de 12B parámetros en hardware AMD de consumo y profesional, con soporte de contexto de 262.144 tokens, decodificación especulativa mediante la cabeza asistente de Gemma 4 y cuantización int8 de activaciones en prefill. El autor documenta métricas de calidad objetivas (divergencia KL frente al original en bf16 sobre MT-Bench) y de velocidad (tokens por segundo en una, dos y cuatro Radeon AI PRO R9700).

La relevancia práctica es doble: por un lado, ofrece una alternativa cuantizada con pérdida de calidad medible y acotada frente a baselines de 8 y 4 bits; por otro, valida el ecosistema radiance como stack de inferencia para ROCm y RDNA 4, un nicho tradicionalmente menos cubierto que el de CUDA. La licencia Apache 2.0 del artefacto convive con las condiciones de uso del modelo base de Google, que conviene revisar por separado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (Gemma 4), con torre de visión y entrada de audio y vídeo; cuantización EXL3-V3 trellis, codebook `mad` |
| Parametros totales | 12B (modelo base google/gemma-4-12B-it) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 262.144 tokens |
| Tipos de cuantizacion | 3,25 bpw, 4,07 bpw, 4,89 bpw y 6,0 bpw (lineales del tronco); embedding de tokens a 4 bits; `lm_head` int8; activaciones int8 (`a8g128`) en prefill de 512 filas o más |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 (artefacto); modelo base sujeto a las condiciones de Google |
| Formato de pesos | `.rad` (EXL3-V3), más `config.json`; requiere radiance 2.3.0 o superior |

## Arquitectura y entrenamiento

El artefacto no entrena nada: es una conversión del checkpoint google/gemma-4-12B-it y de su cabeza asistente google/gemma-4-12B-it-assistant. La arquitectura subyacente es la de Gemma 4 en su variante de 12B instruida, con capacidades multimodales de texto, imagen, vídeo y audio, y una ventana de contexto de 262.144 tokens. La conversión aplica cuantización de precisión mixta: cada capa lineal del tronco recibe su propio ancho de bits (entre 2,5 y 6,0 bits por capa en las mezclas), mientras que el fichero de 6,0 bpw usa 6,0 bits uniformes en todas las capas. El embedding de tokens se comprime a 4 bits con una tabla de 16 valores, una escala bf16 por cada 128 pesos y una transformada de Hadamard de 128 puntos, y se mantiene en memoria de host.

La innovación técnica destacable es la combinación de cuantización mixta con decodificación especulativa: se emplea la cabeza asistente de Gemma 4 (con su `lm_head` en int8) para generar 6 tokens borrador con ventana adaptativa (`draft-window: adaptive`). Además, las activaciones se cuantizan a int8 en pasos de prefill de 512 filas o más, y el autor documenta que el coste en KL de esta decisión oscila entre el 0,3 % y el 5,6 %. No se dispone de información sobre el dataset de entrenamiento original, el número de tokens vistos ni las etapas de RLHF o DPO aplicadas por Google.

## Capacidades

- Generación de texto y razonamiento con modo de pensamiento activable por petición mediante `chat_template_kwargs` con `enable_thinking`.
- Procesamiento de imagen y texto a texto (pipeline `image-text-to-text`), con torre de visión que puede ubicarse en RAM (`vision-tower-placement: ram`).
- Entrada de vídeo y audio, según la tabla de entradas de la model card.
- Soporte de tool calling y de rol de sistema, verificado por el autor en las pruebas de calidad.
- Soporte de conversaciones multi-turno con contexto muy largo (hasta 262.144 tokens).
- Decodificación especulativa integrada con la cabeza asistente de Gemma 4.
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Asistente documental de contexto largo: con 262.144 tokens de ventana y una KV cache de 2.097.168 tokens en una sola tarjeta (8 secuencias a longitud completa con KV en i8), permite ingerir manuales técnicos, expedientes o bases de conocimiento completas sin trocear y mantener conversaciones multi-turno sobre ellos.
- Análisis de imágenes en flujos de trabajo internos: la torre de visión puede residir en RAM, lo que libera VRAM para el tronco y la KV cache; resulta adecuado para extracción de texto de capturas, digitalización de formularios o revisión de documentación escaneada, con la salvedad de que el autor solo valida la lectura de texto en pruebas acotadas.
- Transcripción y comprensión de audio y vídeo: al aceptar entradas de audio y vídeo, sirve para generar resúmenes, indexar contenido multimedia o responder preguntas sobre grabaciones, siempre que el pipeline de preprocesado del cliente genere las entradas adecuadas.
- Agente con tool calling en producción: el soporte verificado de llamadas a herramientas y de rol de sistema permite integrarlo en orquestadores de agentes que encadenen búsquedas, consultas a APIs y pasos de razonamiento, con el modo de pensamiento activable solo en los pasos que lo requieran para controlar latencia.
- Generación y revisión de código en pipelines de CI/CD: el modelo base es un instruct de propósito general con capacidad de código; en esta cuantización se puede desplegar en un servidor AMD con una o dos R9700 para tareas de revisión de parches, generación de tests o explicación de errores, aceptando la pérdida de calidad documentada en las mezclas de menor bpw.
- Servicio de chat multiusuario en hardware AMD: con 4 streams concurrentes el autor mide 342 tokens/s agregados en una tarjeta y 763 en cuatro, lo que permite atender varias sesiones simultáneas con el fichero de 4,89 bpw en un nodo de cuatro GPUs RDNA 4.
- Despliegue en estaciones de trabajo con 16 GB de VRAM: el fichero de 4,89 bpw (8,31 GiB) es el recomendado por el autor para tarjetas de 16 GB, lo que habilita prototipado local de aplicaciones multimodales sin recurrir a CUDA.

## Benchmarks y rendimiento

Calidad medida como divergencia KL frente al original en bf16 sobre las 80 preguntas de MT-Bench (ambos turnos, 42.283 tokens de respuesta, plantilla de chat del modelo, thinking desactivado):

| Fichero | Tamano | KL media | Acuerdo top-1 |
|---|---:|---:|---:|
| keptn/gemma4-12b-bf16 (referencia, KV i8) | 24,95 GiB | 0,00177 | 98,9 % |
| gemma4-12b-i8g (baseline 8 bits archivado) | 13,79 GiB | 0,00542 | 97,9 % |
| EXL3 6,0 bpw | 9,72 GiB | 0,00277 | 98,7 % |
| EXL3 4,89 bpw | 8,31 GiB | 0,00465 | 98,3 % |
| EXL3 4,07 bpw | 7,27 GiB | 0,0118 | 97,1 % |
| EXL3 3,25 bpw | 6,23 GiB | 0,0318 | 95,2 % |
| gemma4-12b-a4 (baseline 4 bits archivado) | 8,79 GiB | 0,0518 | 93,9 % |

Velocidad con el fichero de 4,89 bpw en Radeon AI PRO R9700 a 300 W, radiance 2.3.0, KV i8, 6 tokens borrador adaptativos, contexto de 262.144 tokens, 8 secuencias, thinking desactivado, BetterBench 0.6.1 a temperatura 0,7 (mediana de tokens por segundo):

| 4,89 bpw | 1 tarjeta | 2 tarjetas | 4 tarjetas |
|---|---:|---:|---:|
| Decode, un stream | 160,4 | 256,2 | 361,9 |
| Prefill a 24k tokens | 4.213 | 7.035 | 8.405 |
| 4 streams, total | 342 | 560 | 763 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible; las métricas anteriores son de fidelidad respecto al original y de throughput, no de capacidad absoluta.

## Requisitos de hardware

- VRAM estimada: entre 6,23 GiB (3,25 bpw) y 9,72 GiB (6,0 bpw) solo para pesos; a ello se suma la KV cache en i8, que en el ajuste documentado ocupa espacio para 2.097.168 tokens con 8 secuencias a 262.144 tokens.
- GPUs probadas: una y dos Radeon AI PRO R9700 (32 GB, RDNA 4) con ROCm; el autor indica que no ha probado tarjetas de 16 GB ni configuraciones de cuatro tarjetas con estos ficheros.
- Cabe en GPU de consumo: el fichero de 4,89 bpw está pensado para tarjetas de 16 GB; el de 3,25 bpw es el más ligero en bytes leídos por token. No hay validación publicada en GPUs de consumo concretas.
- Despliegue: exclusivamente mediante el motor radiance (versión 2.3.0 o superior), disponible como imagen Docker `stilldeadcode/radiance:2.3.0`; el formato `.rad` no es compatible con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 160,4 tokens/s de decode en un stream con una R9700 y el fichero de 4,89 bpw; 4.213 tokens/s de prefill a 24k tokens; escalado a 256,2 y 361,9 tokens/s con 2 y 4 tarjetas respectivamente, usando `tp-wire: wht6` en las configuraciones multi-tarjeta.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Calidad relativa | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| keptn/gemma4-12b-exl3 (4,89 bpw) | 12B | 262.144 | KL 0,00465; top-1 98,3 % | apache-2.0 (artefacto) | radiance en AMD RDNA 4 |
| keptn/gemma4-12b-bf16 | 12B | 262.144 | Referencia (KL 0,00177) | según modelo base | Hugging Face, transformers |
| keptn/gemma4-12b-i8g (8 bits) | 12B | 262.144 | KL 0,00542; top-1 97,9 % | según modelo base | archivado, 13,79 GiB |
| keptn/gemma4-12b-a4 (4 bits) | 12B | 262.144 | KL 0,0518; top-1 93,9 % | según modelo base | archivado, 8,79 GiB |

La comparación con alternativas de otros ecosistemas (por ejemplo, cuantizaciones GGUF o AWQ del mismo Gemma 4 12B para llama.cpp o vLLM) no está disponible en la información proporcionada, y no sería una comparación homogénea porque este artefacto solo se ejecuta en radiance.

## Limitaciones y advertencias

- La licencia Apache 2.0 se aplica al artefacto de cuantización, pero el modelo base google/gemma-4-12B-it tiene sus propias condiciones de uso que deben revisarse antes de un despliegue comercial.
- Dependencia total del motor radiance 2.3.0 o superior y del hardware AMD RDNA 4; no hay soporte para CUDA, vLLM, llama.cpp ni Ollama, lo que limita la portabilidad y crea un riesgo de dependencia de un único proveedor de runtime.
- La velocidad solo está medida con el fichero de 4,89 bpw; las cifras multi-tarjeta usan `tp-wire: wht6`, distinto del valor por defecto del arranque rápido, por lo que el rendimiento real puede diferir.
- No se han probado tarjetas de 16 GB ni configuraciones de cuatro tarjetas con estos ficheros, pese a que el autor las menciona como destino.
- La comparación de imágenes con HF transformers no se ha realizado; la validación visual se limita a una prueba con una imagen de diez líneas de texto, insuficiente para garantizar calidad en tareas de visión complejas.
- La mezcla de 3,25 bpw presenta una KL de 0,0318 y un acuerdo top-1 del 95,2 %, degradación notable frente al original; no es adecuada para tareas sensibles a la fidelidad.
- Las activaciones int8 añaden entre un 0,3 % y un 5,6 % de KL, y el embedding de 4 bits añade 0,00023 o menos; son costes acumulativos que deben tenerse en cuenta al elegir el fichero.
- No hay información sobre sesgos, tasas de alucinación ni cobertura idiomática del modelo base en la documentación proporcionada.
- El repositorio tiene 106 descargas y 0 likes en el momento de la consulta, con un único autor y sin revisión comunitaria amplia; conviene validar el artefacto en el caso de uso concreto antes de producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/keptn/gemma4-12b-exl3
- Modelo base: https://huggingface.co/google/gemma-4-12B-it
- Cabeza asistente: https://huggingface.co/google/gemma-4-12B-it-assistant
- Referencia bf16 del autor: https://huggingface.co/keptn/gemma4-12b-bf16
- Motor radiance: https://codeberg.org/StillDeadcode/radiance
- Guía Docker de radiance: https://codeberg.org/StillDeadcode/radiance/src/branch/main/docs/DOCKER.md#run-it
