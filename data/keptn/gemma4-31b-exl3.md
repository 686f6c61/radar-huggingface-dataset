# keptn/gemma4-31b-exl3

## Resumen

Gemma 4 31B-it EXL3 es una cuantizacion del modelo multimodal google/gemma-4-31B-it, publicada por el usuario keptn, especificamente empaquetada para el motor de inferencia radiance sobre GPUs AMD RDNA4 (Radeon AI PRO R9700). El modelo base es un transformer multimodal de 31.000 millones de parametros que acepta texto, imagen y video como entrada, con una ventana de contexto de 262.144 tokens. Esta version distribuye los pesos en cuatro ficheros EXL3-V3 con precision mixta de 3,25 a 6,0 bits por peso, lo que reduce el peso en disco de 91,1 GB (repo completo) a ficheros individuales de entre 16,77 y 26,15 GiB.

La relevancia de esta publicacion es doble. Por un lado, demuestra que un modelo de 31B con contexto de 256k puede ejecutarse en hardware AMD consumer/prosumer (RDNA4) sin depender de CUDA, algo historicamente limitado en el ecosistema open source. Por otro, incluye decodificacion especulativa mediante la cabeza asistente de Gemma 4 (6 tokens de borrador con ventana adaptativa) y cuantizacion int8 de activaciones en prefill, lo que permite alcanzar 96,4 tokens/s en decodificacion con una sola tarjeta y 255 tokens/s con cuatro.

El modelo conserva las capacidades del original: vision (image-text-to-text), soporte de tool calling, modo thinking activable por peticion y contexto largo. La licencia declarada es Apache 2.0, aunque conviene verificar las condiciones del modelo base de Google antes de uso comercial. Esta ficha se centra en la version cuantizada y en sus requisitos de despliegue con radiance.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (texto, imagen, video) con capas lineales cuantizadas EXL3-V3 trellis; cabeza asistente para decodificacion especulativa |
| Parametros totales | 31.000 millones (modelo base gemma-4-31B-it) |
| Parametros activos | no disponible (no es MoE segun la informacion) |
| Longitud de contexto | 262.144 tokens |
| Tipos de cuantizacion | EXL3-V3 trellis con codebook `mad`; 3,25 / 4,07 / 4,89 / 6,0 bits por peso (2,75 a 6,0 bits por capa en las tres mezclas); activaciones int8 (a8g128) en prefill de 512 filas o mas; lm_head int8 con escala bf16 por cada 128 pesos; token embedding en bf16 |
| Idiomas soportados | no disponible en la informacion proporcionada |
| Licencia | apache-2.0 (verificar condiciones del modelo base google/gemma-4-31B-it) |
| Formato de pesos | `.rad` (formato propietario de radiance); config.json incluido |

## Arquitectura y entrenamiento

El modelo base es un transformer multimodal de Google que procesa texto, imagen y video. La version de keptn no reentrena el modelo: aplica cuantizacion post-entrenamiento EXL3-V3 sobre las capas lineales de los bloques del transformer, manteniendo el token embedding en bf16 y el lm_head en int8 con una escala bf16 por cada 128 pesos. Las tres mezclas intermedias (3,25, 4,07 y 4,89 bpw) asignan entre 2,75 y 6,0 bits por capa; el fichero de 6,0 bpw usa 6,0 bits en todas las capas. Las activaciones se cuantizan a int8 en pasos de prefill de 512 filas o mas (esquema a8g128).

La innovacion tecnica principal es la integracion de decodificacion especulativa mediante la cabeza asistente de Gemma 4 (su lm_head tambien en int8), con 6 tokens de borrador y `draft-window: adaptive`. Esto acelera la decodificacion sin cambiar la distribucion objetivo. Ademas, el motor radiance soporta tensor parallelism (tp 1, 2 o 4) con `tp-wire: wht6` en configuraciones multi-tarjeta, y el vision tower puede colocarse en RAM (`vision-tower-placement: ram`) para liberar VRAM. No se dispone de informacion sobre el numero de tokens de entrenamiento, composicion del dataset ni si hubo RLHF/DPO en el modelo base.

## Capacidades

- Generacion de texto y razonamiento, con modo thinking activable por peticion mediante `chat_template_kwargs: {"enable_thinking": true}`.
- Entrada multimodal: texto, imagen y video (pipeline image-text-to-text). El vision tower del fichero 4,07 bpw es byte-identico al de keptn/gemma4-31b-a4.
- Soporte de tool calling / function calling, verificado en las pruebas del autor con radiance 2.3.0.
- Soporte de rol de sistema y plantilla de chat del modelo base.
- Capacidades multilingues: no detalladas en la informacion disponible.
- Decodificacion especulativa con cabeza asistente (6 tokens de borrador, ventana adaptativa).
- Contexto largo de 262.144 tokens, con pools de KV que permiten hasta 8 secuencias completas en configuracion de 4 tarjetas.
- Razonamiento multi-paso y agentes: no confirmado explicitamente en la informacion, aunque el soporte de tool calling y thinking lo habilita.

## Casos de uso

- Atencion al cliente automatizada: el modelo gestiona conversaciones multi-turno con contexto de hasta 262.144 tokens, suficiente para historiales largos y documentacion de producto adjunta; el modo thinking permite respuestas razonadas en consultas complejas.
- Analisis de documentos e imagenes: al aceptar image-text-to-text, puede extraer informacion de capturas, formularios o graficos y responder preguntas sobre ellos en el mismo contexto que el texto.
- Procesamiento de video para monitorizacion o resumen: la entrada de video permite generar descripciones, resumenes o alertas a partir de clips, con el vision tower en RAM para no consumir VRAM.
- Generacion de codigo con tool calling: integrado en pipelines de CI/CD o asistentes de IDE, el modelo puede invocar funciones externas (compiladores, linters, APIs) y encadenar pasos de razonamiento.
- Despliegue on-premise en hardware AMD: organizaciones con estaciones RDNA4 (Radeon AI PRO R9700) pueden servir el modelo con radiance sin depender de CUDA, usando tp 1, 2 o 4 segun carga.
- Investigacion y evaluacion de cuantizacion: los cuatro ficheros con distintos bpw permiten estudiar el compromiso calidad/velocidad/memoria; el autor publica KL frente al bf16 original sobre MT-Bench para cada uno.
- RAG con contexto largo: 262k tokens permiten insertar grandes volumentes de documentacion recuperada sin truncar, reduciendo la perdida de informacion en pipelines de recuperacion.

## Benchmarks y rendimiento

Calidad: distancia KL al original bf16 sobre las 80 preguntas de MT-Bench (ambos turnos, thinking off, 42.283 tokens de respuesta evaluados, i8 KV).

| Fichero | Tamano | KL medio | Top token coincidente |
|---|---|---|---|
| EXL3 3,25 bpw | 16,77 GiB | 0,0183 | 96,6% |
| EXL3 4,07 bpw | 19,57 GiB | 0,00608 | 98,0% |
| EXL3 4,89 bpw | 22,36 GiB | 0,00317 | 98,6% |
| EXL3 6,0 bpw | 26,15 GiB | 0,00245 | 98,7% |
| keptn/gemma4-31b-a4 (referencia) | 19,95 GiB | 0,0246 | 96,1% |
| keptn/gemma4-31b-w5 (referencia) | 23,36 GiB | 0,00792 | 97,8% |
| keptn/gemma4-31b-i8g (referencia) | 33,37 GiB | 0,00236 | 98,8% |

Velocidad (fichero 4,07 bpw, Radeon AI PRO R9700 a 300 W, radiance 2.3.0, i8 KV, 6 tokens de borrador adaptativos, 262.144 tokens de contexto, 8 secuencias, thinking off, BetterBench 0.6.1, temperatura 0,7, mediana):

| Metrica | 1 tarjeta | 2 tarjetas | 4 tarjetas |
|---|---|---|---|
| Decodificacion, un stream (tok/s) | 96,4 | 168,0 | 255,0 |
| Prefill a 24k tokens (tok/s) | 1.703 | 3.034 | 4.095 |
| 4 streams, total (tok/s) | 189 | 321 | 460 |

Memoria de contexto (pool KV total, entre parentesis contextos completos de 262.144 tokens):

| Fichero | 1 tarjeta | 2 tarjetas | 4 tarjetas |
|---|---|---|---|
| 3,25 bpw | 348.304 (1,3) | 1.142.720 (4,4) | 2.097.248 (8,0) |
| 4,07 bpw | 275.344 (1,1) | 1.069.728 (4,1) | 2.097.248 (8,0) |
| 4,89 bpw | 202.384 (0,8) | 996.800 (3,8) | 2.097.248 (8,0) |
| 6,0 bpw | no cabe | 897.648 (3,4) | 2.097.248 (8,0) |

## Requisitos de hardware

- VRAM estimada: depende del fichero. 16,77 GiB (3,25 bpw), 19,57 GiB (4,07 bpw), 22,36 GiB (4,89 bpw) y 26,15 GiB (6,0 bpw) solo para pesos; a ello se suma el pool KV (i8) y el vision tower (puede ir a RAM).
- GPU probadas: Radeon AI PRO R9700 (RDNA4) a 300 W, en configuraciones de 1, 2 y 4 tarjetas.
- Cabe en consumer GPU: si, en GPUs AMD RDNA4 con 32 GB. El fichero 4,89 bpw deja 202.384 tokens de contexto en una sola tarjeta; el 6,0 bpw no cabe en una.
- Configuraciones de tensor parallelism: tp 1, 2 o 4. Tres tarjetas no funcionan porque las 32 cabezas de atencion no se dividen entre tres.
- Opciones de despliegue: motor radiance 2.3.0 o superior (imagen Docker `stilldeadcode/radiance:2.3.0`). No se mencionan vLLM, llama.cpp, Ollama ni TGI para este formato `.rad`.
- Latencia y throughput: ver tabla de benchmarks (96,4 tok/s en un stream con una tarjeta, 255 tok/s con cuatro; prefill de 4.095 tok/s a 24k con cuatro tarjetas).
- Requisito de software: radiance >= 2.3.0; probado con `exl3-2.2.0-r1` (2026-11-23) y radiance 2.3.0 (2026-11-26).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Hardware | KL (MT-Bench) |
|---|---|---|---|---|---|---|
| keptn/gemma4-31b-exl3 (4,07 bpw) | 31B | 262.144 | EXL3 `.rad` | apache-2.0 | AMD RDNA4, radiance | 0,00608 |
| keptn/gemma4-31b-a4 | 31B | 262.144 | cuantizacion a4 | apache-2.0 | radiance | 0,0246 |
| keptn/gemma4-31b-w5 | 31B | 262.144 | cuantizacion w5 | apache-2.0 | radiance | 0,00792 |
| keptn/gemma4-31b-i8g | 31B | 262.144 | int8 (radiance 1.13) | apache-2.0 | radiance | 0,00236 |

Las alternativas comparables en la informacion son otras cuantizaciones del mismo modelo base publicadas por el mismo autor. No se dispone de datos de benchmarks frente a modelos de otros fabricantes (Llama, Qwen, Mistral) en la informacion proporcionada.

## Limitaciones y advertencias

- La velocidad solo se ha medido para el fichero 4,07 bpw; el resto de ficheros no tienen datos de throughput publicados.
- Las mediciones en 2 y 4 tarjetas usan `tp-wire: wht6`, mientras que el Quick start emplea el wire por defecto de radiance; los resultados pueden diferir.
- Imagenes y video no se han comparado con HF transformers para estos ficheros; solo se verifica que el vision tower del 4,07 bpw es byte-identico al de keptn/gemma4-31b-a4.
- La tabla de calidad de keptn/gemma4-31b-i8g proviene de radiance 1.13 con fp8 KV; las filas EXL3 de radiance 2.2.0 con PR #537, por lo que la comparacion entre filas no es estrictamente homogenea.
- El formato `.rad` es propietario de radiance: no es compatible con vLLM, llama.cpp, Ollama ni TGI, lo que limita la portabilidad.
- Requiere hardware AMD RDNA4; no se menciona soporte para NVIDIA u otras arquitecturas.
- Tres tarjetas no son una configuracion valida (32 cabezas de atencion no divisibles entre tres).
- El fichero 6,0 bpw no cabe en una sola tarjeta de 32 GB.
- Licencia Apache 2.0 declarada, pero el modelo base es de Google; conviene revisar los terminos de gemma-4-31B-it antes de uso comercial.
- No hay informacion sobre sesgos, tasas de alucinacion ni cobertura idiomatica especifica de esta cuantizacion.
- El modelo base puede alucinar y hereda los sesgos de sus datos de entrenamiento, no documentados en la informacion disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/keptn/gemma4-31b-exl3
- Modelo base: https://huggingface.co/google/gemma-4-31B-it
- Motor radiance: https://codeberg.org/StillDeadcode/radiance
- Guia Docker de radiance: https://codeberg.org/StillDeadcode/radiance/src/branch/main/docs/DOCKER.md#run-it
- Cuantizacion alternativa a4: https://huggingface.co/keptn/gemma4-31b-a4
- Cuantizacion alternativa w5: https://huggingface.co/keptn/gemma4-31b-w5
- Cuantizacion alternativa i8g: https://huggingface.co/keptn/gemma4-31b-i8g
