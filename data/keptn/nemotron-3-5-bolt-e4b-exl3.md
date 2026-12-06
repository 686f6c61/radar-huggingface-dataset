# keptn/nemotron-3.5-bolt-e4b-exl3

## Resumen

Nemotron 3.5 Bolt E4B EXL3 es una cuantizacion de terceros del modelo multimodal NVIDIA Nemotron 3.5 Bolt E4B, publicada por el usuario keptn para el motor de inferencia radiance sobre GPU AMD RDNA4. No es un modelo nuevo: es un empaquetado optimizado del checkpoint original de NVIDIA en formato EXL3-V3 (trellis con codebook), distribuido en dos ficheros de 7,45 y 8,33 GiB con pesos de 4,07 y 6,0 bits por peso respectivamente. El modelo base acepta texto, imagen, video y audio, y esta pensado para despliegue local en hardware AMD con aceleracion ROCm.

La relevancia de esta publicacion es practica: permite ejecutar un modelo de clase E4B (arquitectura tipo Mixture of Experts con aproximadamente 4 mil millones de parametros activos, segun la nomenclatura de NVIDIA) en tarjetas Radeon AI PRO R9700 de 32 GB, con decodificacion especulativa mediante el drafter DFlash de NVIDIA y ventana de contexto de 65.536 tokens. El fichero de 6,0 bpw alcanza una fidelidad cercana al original bf16 (KL media de 0,00266 frente a 0,00054 del bf16) con un 49 % del tamano del checkpoint completo.

La ficha se centra en las caracteristicas documentadas en la model card del autor; los datos sobre arquitectura interna, datos de entrenamiento y rendimiento en benchmarks estandar de NVIDIA no aparecen en la informacion proporcionada y se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text) con drafter especulativo DFlash; cuantizacion EXL3-V3 trellis en capas lineales |
| Parametros totales | no disponible (modelo base NVIDIA Nemotron 3.5 Bolt E4B) |
| Parametros activos | no disponible (nomenclatura E4B sugiere aproximadamente 4B activos) |
| Longitud de contexto | 65.536 tokens |
| Tipos de cuantizacion | EXL3-V3: 4,07 bpw (mezcla 3,0-6,0 bits por capa) y 6,0 bpw (6,0 bits en todas las capas); tabla de embedding por capa a 5 bits; activaciones int8 (a8g128); lm_head int8; token embedding bf16 |
| Idiomas soportados | no disponible |
| Licencia | openmdw-1.1 (etiquetada como "other" en el repo) |
| Formato de pesos | `.rad` (formato propietario de radiance), dos ficheros de 7,45 GiB (4,07 bpw) y 8,33 GiB (6,0 bpw) |
| Entradas | texto, imagen, video, audio |
| Drafter especulativo | DFlash de NVIDIA, 5 capas, int8 con una escala f16 por cada 128 pesos, 7 tokens de borrador |
| Version | 1.0 (2026-11-22) |
| Motor de inferencia | radiance 2.3.0 o superior |

## Arquitectura y entrenamiento

El modelo base es NVIDIA Nemotron 3.5 Bolt E4B, un transformer multimodal que acepta texto, imagen, video y audio y que, segun la model card, emplea una plantilla de chat propia con modo thinking desactivable por peticion. La model card del autor no detalla la composicion del dataset de entrenamiento, el numero de tokens, ni si hubo RLHF o DPO; esos datos no estan disponibles en la informacion proporcionada.

La innovacion tecnica de esta publicacion reside en la cuantizacion y el motor de ejecucion. Las capas lineales de los bloques transformer usan pesos EXL3-V3 en formato trellis con codebook `mad`; el fichero de 4,07 bpw asigna un ancho distinto a cada capa (entre 3,0 y 6,0 bits), lo que segun el autor reduce un 18 % la KL respecto a una cuantizacion uniforme del mismo tamano. Se aplican activaciones int8 (a8g128) en pasos de prefill de 512 filas o mas, una tabla de embedding por capa a 5 bits con transformada de Hadamard de 128 puntos y un lm_head int8 con una escala bf16 por cada 128 pesos. Ademas, se incorpora el drafter DFlash de NVIDIA con 7 tokens de borrador (entrenado sobre bloques de 8) para decodificacion especulativa, y solo 24 de las 42 capas mantienen cache KV: las ultimas 18 leen la cache de las capas 22 y 23, lo que reduce el consumo de memoria del contexto.

## Capacidades

- Generacion de texto y conversacion multi-turno con plantilla de chat propia y modo thinking opcional por peticion.
- Comprension de imagenes: pipeline image-text-to-text, util para descripcion, VQA y analisis de documentos visuales.
- Comprension de video y audio, segun los tipos de entrada declarados en la model card.
- Tool calling y function calling, probado por el autor junto con el rol de sistema.
- Razonamiento multi-paso en modo thinking, desactivado por defecto.
- Decodificacion especulativa con DFlash para acelerar la generacion en produccion.
- Soporte multilingue: no disponible en la informacion proporcionada.

## Casos de uso

- Asistente multimodal local en estacion de trabajo AMD: el modelo procesa texto, imagen, video y audio en una sola pasada, lo que permite construir un asistente unificado sobre una Radeon AI PRO R9700 de 32 GB sin depender de servicios en la nube.
- Analisis de documentos con imagenes: extraccion de informacion de capturas, graficos o PDFs escaneados combinando la entrada visual con tool calling para consultar bases de datos externas.
- Transcripcion y resumen de reuniones: la entrada de audio junto con los 65.536 tokens de contexto permite procesar grabaciones largas y generar actas estructuradas en una sola llamada.
- Agentes con function calling: el soporte de tool calls y rol de sistema, verificado por el autor, habilita pipelines de agentes que consultan APIs, ejecutan busquedas y encadenan pasos de razonamiento con thinking activado por peticion.
- Despliegue en produccion con vLLM-like serving: el motor radiance ofrece configuracion de 8 secuencias concurrentes y cache KV int8, adecuado para servicios de inferencia con throughput agregado de 608-785 tokens/s en 4 streams segun las mediciones del autor.
- Prototipado de investigacion en hardware AMD: al ser un formato EXL3 para RDNA4, sirve para experimentar con cuantizacion mixta y decodificacion especulativa sin GPU NVIDIA.
- Atencion al cliente automatizada: la ventana de 65.536 tokens y el modo thinking permiten gestionar conversaciones largas con contexto acumulado, aunque la calidad multilingue no esta documentada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. El autor publica mediciones de fidelidad respecto al original bf16 y de velocidad en su hardware de referencia.

Calidad (distancia KL sobre 80 preguntas de MT-Bench, ambos turnos, thinking off):

| Fichero | Tamano | KL media | Top token coincidente |
|---|---|---|---|
| EXL3 4,07 bpw | 7,45 GiB | 0,0208 | 95,9 % |
| EXL3 6,0 bpw | 8,33 GiB | 0,00266 | 98,5 % |
| keptn/nemotron-3.5-bolt-e4b-a4 | 11,52 GiB | 0,0534 | 93,7 % |
| keptn/nemotron-3.5-bolt-e4b-i8g | 12,85 GiB | 0,00294 | 98,4 % |
| keptn/nemotron-3.5-bolt-e4b-bf16 | 17,03 GiB | 0,00054 | 99,3 % |

Velocidad (Radeon AI PRO R9700 a 300 W, radiance 2.3.0, fichero 6,0 bpw, KV int8, 7 tokens de borrador, 65.536 tokens de contexto, 8 secuencias, thinking off, BetterBench 0.6.1, temperatura 0,7, mediana en tokens/s):

| Metrica | 1 tarjeta | 2 tarjetas |
|---|---|---|
| Decode, un stream | 307,4 | 414,3 |
| Prefill a 24k tokens | 9.453 | 14.589 |
| 4 streams, total | 608 | 785 |

## Requisitos de hardware

- VRAM: el autor indica 1 o 2 tarjetas de 32 GB. Pesos: 4,48 GiB (4,07 bpw) o 5,35 GiB (6,0 bpw) en una tarjeta; 2,77 o 3,20 GiB por tarjeta en configuracion de 2 GPUs.
- Cache KV: 9,22 GiB en una tarjeta o 4,61 GiB por tarjeta con dos, para 8 secuencias a 65.536 tokens con KV int8 (pool de 524.288 tokens).
- GPU probadas: Radeon AI PRO R9700 (RDNA4) en configuracion de una y dos tarjetas. No se documenta compatibilidad con otras GPU AMD ni con NVIDIA.
- GPU de consumo: no disponible; el modelo requiere el motor radiance sobre RDNA4 y el autor solo verifica la R9700 de 32 GB.
- Despliegue: exclusivamente mediante radiance 2.3.0 o superior (imagen Docker `stilldeadcode/radiance:2.3.0`), con soporte de tensor parallelism (`tp: 1` o `tp: 2` con `p2p: on`) y configuracion YAML.
- Latencia y throughput: ver tabla de benchmarks; decode de 307,4 tokens/s en un stream con una tarjeta y 414,3 con dos.

## Comparativa con modelos similares

Comparativa dentro de la familia de cuantizaciones del mismo modelo base, segun los datos del autor:

| Modelo | Tamano | KL media | Top token | Licencia | Formato |
|---|---|---|---|---|---|
| keptn/nemotron-3.5-bolt-e4b-exl3 (6,0 bpw) | 8,33 GiB | 0,00266 | 98,5 % | openmdw-1.1 | .rad (radiance) |
| keptn/nemotron-3.5-bolt-e4b-exl3 (4,07 bpw) | 7,45 GiB | 0,0208 | 95,9 % | openmdw-1.1 | .rad (radiance) |
| keptn/nemotron-3.5-bolt-e4b-i8g | 12,85 GiB | 0,00294 | 98,4 % | openmdw-1.1 | no disponible |
| keptn/nemotron-3.5-bolt-e4b-a4 | 11,52 GiB | 0,0534 | 93,7 % | openmdw-1.1 | no disponible |
| keptn/nemotron-3.5-bolt-e4b-bf16 | 17,03 GiB | 0,00054 | 99,3 % | openmdw-1.1 | no disponible |

No se dispone de comparativas con modelos de otros autores de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Es una cuantizacion de terceros, no el modelo oficial de NVIDIA; la calidad depende de la fidelidad al bf16 y no se han validado benchmarks de tarea completa.
- El fichero de 4,07 bpw presenta una KL media de 0,0208, un orden de magnitud peor que el de 6,0 bpw (0,00266); para produccion se recomienda el de 6,0 bpw.
- Requiere hardware AMD RDNA4 y el motor radiance 2.3.0 o superior; no es compatible con llama.cpp, vLLM, TGI ni Ollama segun la informacion disponible.
- El drafter DFlash solo funciona con 7 tokens de borrador; no admite otros valores.
- Solo 24 de las 42 capas mantienen cache KV, lo que puede afectar a tareas que dependan de recuperacion de contexto muy largo en capas concretas.
- Idiomas soportados no documentados; no se puede garantizar calidad en castellano ni en otros idiomas distintos del ingles.
- Riesgo de alucinacion y sesgos: no documentados en la model card; deben evaluarse antes de un despliegue en produccion.
- Licencia openmdw-1.1: conviene revisar el fichero LICENSE del repo y la licencia del modelo base de NVIDIA antes de uso comercial.
- El modelo base declara entradas de audio y video, pero el autor solo verifica chat, tool calls, imagen y audio en sus pruebas; el video no aparece en la lista de pruebas realizadas.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/keptn/nemotron-3.5-bolt-e4b-exl3
- Modelo base bf16: https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Bolt-E4B-BF16
- Modelo base con DFlash: https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Bolt-E4B-4GB-DFlash
- Cuantizacion i8g: https://huggingface.co/keptn/nemotron-3.5-bolt-e4b-i8g
- Cuantizacion a4: https://huggingface.co/keptn/nemotron-3.5-bolt-e4b-a4
- Cuantizacion bf16: https://huggingface.co/keptn/nemotron-3.5-bolt-e4b-bf16
- Motor radiance: https://codeberg.org/StillDeadcode/radiance
- Guia Docker de radiance: https://codeberg.org/StillDeadcode/radiance/src/branch/main/docs/DOCKER.md#run-it
