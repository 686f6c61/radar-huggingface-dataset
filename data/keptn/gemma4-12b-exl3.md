# keptn/gemma4-12b-exl3

## Resumen

`keptn/gemma4-12b-exl3` es una coleccion de cuantizaciones mixtas KTQ-v1 (Knapsack Trellis Quant, con pasos fraccionarios de 1/8 de bit por peso y combinacion hibrida de formatos `cub` y `mad`) del modelo multimodal `google/gemma-4-12B-it`. El autor es `keptn`, y los contenedores estan pensados para ejecutarse con el runtime Radiance 2.14.0 o superior y el plugin `radiance-ktq` r0.7.18 o superior, con optimizaciones especificas para GPUs AMD RDNA 4 (ROCm, instrucciones WMMA `a8g128`).

El problema que resuelve es doble: por un lado, reduce el peso del modelo base de 23,02 GiB en BF16 a cuatro niveles de cuantizacion que van de 11,50 GiB (`m644`) a 8,23 GiB (`m412`), permitiendo la inferencia en tarjetas de 12-16 GiB de VRAM; por otro, lo hace conservando de forma integra las torres de vision, video y audio en BF16, el `token_embd` sin perdidas y el borrador especulativo Assistant MTP de 4 capas de Google. Es relevante porque demuestra que es posible cuantizar un modelo multimodal de 12.000 millones de parametros manteniendo capacidades visuales y de audio sin degradacion apreciable en el formato de chat nativo (`0,001703` de KLD medio en el tier `m644`, con el 99,00 % de Top-1 frente a la referencia BF16).

El modelo conserva el vocabulario completo de 262.144 tokens y esta orientado a despliegue en un solo acelerador (TP1) sobre hardware AMD de gama professional y consumer reciente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal con torres de vision, video y audio (BF16), cabeza LM con softcap=30,0 y borrador especulativo Assistant MTP de 4 capas |
| Parametros totales | 12.000 millones (modelo base `google/gemma-4-12B-it`) |
| Parametros activos | no disponible (no se indica que el modelo base sea MoE) |
| Longitud de contexto | no disponible de forma explicita; la evaluacion del autor incluye pruebas de needle de 114.004 tokens y prefill medido hasta 64K tokens |
| Tipos de cuantizacion | KTQ-v1 mixto: `mad <= K6.0` (`a8g128`, WMMA RDNA 4) en proyecciones FFN y FP16 `cub` (`K6.5..K8.0`) en proyecciones de atencion y cabeza LM; pasos fraccionarios de 1/8 de bit por peso; cuatro tiers: `m644` (11,50 GiB), `m575` (10,46 GiB), `m487` (9,26 GiB) y `m412` (8,23 GiB) |
| Idiomas soportados | no disponible |
| Licencia | Gemma |
| Formato de pesos | Contenedores `.rad` para el runtime Radiance (plugin `radiance-ktq`); no se distribuyen pesos en safetensors, GGUF ni otros formatos |

## Arquitectura y entrenamiento

El modelo es una cuantizacion del `google/gemma-4-12B-it`, no un modelo entrenado desde cero. La arquitectura subyacente es un transformer multimodal de 12.000 millones de parametros con torres independientes para vision, video y audio, que en estos contenedores se conservan integras en BF16 sin cuantizar. Tambien se mantiene sin perdidas el embedding de tokens (`token_embd`), la cabeza LM en orden natural con formato `cub + hout` y un `softcap=30.0`, y el borrador especulativo Assistant MTP de 4 capas que permite decodificacion especulativa.

El esquema de cuantizacion KTQ-v1 combina dos formatos de bloque complementarios: `mad`, con cuantizacion entera de 8 bits y grupo de 128 (`a8g128`), aplicado al 100 % de las proyecciones FFN para aprovechar las instrucciones WMMA de RDNA 4 durante el prefill, y `cub`, en entorno de coma flotante de 16 bits con pasos de K6.5 a K8.0, aplicado a las proyecciones de atencion y a la cabeza LM, donde la precision resulta mas sensible. No se dispone en la informacion proporcionada de detalles sobre el corpus de entrenamiento del modelo base, el numero de tokens, ni sobre si se aplicaron fases de RLHF o DPO.

## Capacidades

- Generacion de texto y razonamiento en el formato de chat nativo de Gemma 4 (`<bos><|turn>user...<turn|>`), con modo de pensamiento (*thinking*) activable y desactivable; el autor verifica ambos modos en las pruebas de integridad.
- Procesamiento de imagen y texto (`image-text-to-text`), con la torre de vision en BF16; el autor valida OCR sobre imagenes PNG.
- Procesamiento de audio: la torre de audio se conserva en BF16 y se verifica con una sonda WAV.
- Procesamiento de video: se menciona la torre de video en BF16, aunque no se detallan pruebas especificas en la informacion disponible.
- Tool calling y function calling estructurado, verificado en las pruebas de integridad del autor.
- Razonamiento multi-turno y en varios pasos, con el modo de razonamiento nativo.
- Decodificacion especulativa mediante el borrador Assistant MTP de 4 capas incluido en el contenedor.
- Contexto largo: el autor reporta pruebas de needle con 114.004 tokens y mediciones de prefill hasta 64K.
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Atencion al cliente multimodal: el modelo puede gestionar conversaciones multi-turno con imagenes adjuntas (capturas, fotos de productos o documentos) gracias a su torre de vision en BF16 y al contexto largo, sin la degradacion que sufre la vision en cuantizaciones agresivas.
- Transcripcion y analisis de llamadas o notas de voz: la torre de audio en BF16 permite integrar el modelo en flujos de atencion telefonica o procesado de reuniones, generando resumenes y respuestas directamente sobre el audio.
- Asistentes de codigo en produccion con tool calling: el soporte verificado de llamadas a funciones permite conectar el modelo a herramientas de CI/CD, repositorios o APIs internas, con la cabeza LM a FP16 `cub` para preservar la fidelidad de las respuestas estructuradas.
- Despliegue en estaciones de trabajo con GPU AMD de 16 GiB: los tiers `m575` (10,46 GiB) y `m487` (9,26 GiB) caben en una Radeon AI PRO R9700 o similar junto con la cache KV, lo que permite ejecutar un modelo multimodal de 12B en local sin depender de la nube.
- Procesamiento de documentos escaneados: el OCR verificado sobre PNG y el contexto de hasta 114.004 tokens permiten extraer y razonar sobre tablas y formularios extensos en una sola pasada.
- Agentes de razonamiento de varios pasos: el modo de pensamiento nativo y el borrador MTP permiten construir agentes que planifican, llaman a herramientas y sintetizan resultados con mayor velocidad de generacion.
- Sistemas de analisis de video: aunque no se detallan pruebas, la torre de video en BF16 abre la puerta a clasificacion y descripcion de clips en entornos con una sola GPU.

## Benchmarks y rendimiento

Los datos disponibles son evaluaciones de fidelidad frente a la referencia BF16 (`23,02 GiB`), no benchmarks academicos clasicos (MMLU, HumanEval, GSM8K). No se han publicado resultados de esos benchmarks en la informacion disponible.

### Razonamiento nativo (`openthoughts3 + s1k`, 12.285 posiciones, PPL de referencia 4,31)

| Tier | Tamano | KLD medio | Top-1 | Sure flips (>=99 %) | PPL |
|---|---:|---:|---:|---:|---:|
| `m644` | 11,50 GiB | 0,001703 | 99,00 % | 0 / 3.902 | 4,319 |
| `m575` | 10,46 GiB | 0,001794 | 99,00 % | 0 / 3.902 | 4,318 |
| `m487` | 9,26 GiB | 0,004771 | 98,23 % | 1 / 3.902 | 4,298 |
| `m412` | 8,23 GiB | 0,008720 | 97,49 % | 0 / 3.902 | 4,273 |

### Chat nativo (6 recortes de bajo PPL, 35.602 posiciones, PPL de referencia 5,95)

| Tier | Tamano | KLD medio | Top-1 | Sure flips (>=99 %) | PPL |
|---|---:|---:|---:|---:|---:|
| `m644` | 11,50 GiB | 0,016899 | 97,94 % | 7 / 14.449 | 5,948 |
| `m575` | 10,46 GiB | 0,021766 | 97,82 % | 12 / 14.449 | 5,967 |
| `m487` | 9,26 GiB | 0,033978 | 96,77 % | 17 / 14.449 | 5,928 |
| `m412` | 8,23 GiB | 0,053291 | 95,58 % | 25 / 14.449 | 5,954 |

### Rendimiento de prefill en 1x Radeon AI PRO R9700 (TP1)

| Tier | 2K prefill | 16K prefill | 64K prefill |
|---|---:|---:|---:|
| `m644` | 4.849 tok/s | 4.415 tok/s | 3.045 tok/s |
| `m575` | 4.871 tok/s | 4.435 tok/s | 3.052 tok/s |
| `m487` | 4.921 tok/s | 4.463 tok/s | 3.067 tok/s |
| `m412` | 4.970 tok/s | 4.483 tok/s | 3.080 tok/s |

Nota: el autor advierte que, sobre texto fuera de distribucion (no-chat), incluso la referencia BF16 alcanza PPL de 86,26 en `eval160_v2` y 1.032,77 en `wikitext-2`, y que dos implementaciones BF16 identicas divergen entre 0,32 y 0,74 de KLD en ese regimen, por lo que las comparativas de cuantizacion fuera del formato de chat no son fiables.

## Requisitos de hardware

- VRAM estimada: entre 8,23 GiB (`m412`) y 11,50 GiB (`m644`) solo para los pesos; hay que sumar la cache KV, configurada en BF16 en las pruebas del autor.
- GPU objetivo: AMD Radeon AI PRO R9700 (`gfx1201`, RDNA 4) para 1x 16-32 GiB; los tiers `m487` y `m412` estan pensados para tarjetas de 12-16 GiB. No se menciona soporte para NVIDIA ni Apple Silicon.
- Cabe en GPU consumer de gama alta: si, en GPUs AMD RDNA 4 con 16 GiB o mas; no se confirma compatibilidad con GPUs consumer de otra arquitectura.
- Opciones de despliegue: exclusivamente el runtime Radiance 2.14.0 o superior con el plugin `radiance-ktq` r0.7.18 o superior, en configuracion TP1; existe un YAML mantenido (`examples/gemma4-12b-tp1.yaml`). No se ofrecen conversiones a vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: prefill de 4.849-4.970 tok/s a 2K, 4.415-4.483 tok/s a 16K y 3.045-3.080 tok/s a 64K en una R9700, sin errores en tiempo de ejecucion. Los datos de decodificacion (tokens por segundo en generacion) no estan disponibles; las pruebas se hicieron con `spec=0`, es decir, sin activar el borrador especulativo.
- El repositorio ocupa 153,0 GiB porque contiene los cuatro tiers y las verificaciones asociadas; cada usuario solo necesita descargar el contenedor `.rad` del tier elegido.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato de despliegue | Disponibilidad |
|---|---|---|---|---|---|
| `keptn/gemma4-12b-exl3` (tier `m644`) | 12.000 M | No disponible (probado hasta 114.004 tokens) | Gemma | `.rad` con Radiance + `radiance-ktq` | 485 descargas, 2 likes; creado 22-11-2026 |
| `google/gemma-4-12B-it` (BF16 de referencia) | 12.000 M | No disponible | Gemma | safetensors / BF16 (23,02 GiB) | Modelo base oficial, en Hugging Face |
| Otras cuantizaciones de Gemma 4 12B-it para llama.cpp o vLLM | 12.000 M | No disponible | Gemma | GGUF, AWQ, GPTQ, etc. | No disponible en la informacion proporcionada |

No se dispone de datos sobre otras cuantizaciones comparables ni de sus metricas de fidelidad, por lo que la comparacion se limita al modelo base BF16. La ventaja de esta version es el tamano reducido (11,50 GiB frente a 23,02 GiB) con torres multimodales intactas; su inconveniente es la dependencia exclusiva del runtime Radiance y de la aceleracion AMD RDNA 4.

## Limitaciones y advertencias

- El modelo solo es ejecutable con Radiance 2.14.0+ y `radiance-ktq` r0.7.18+; no hay pesos en safetensors ni GGUF que permitan usar vLLM, llama.cpp, Ollama o TGI, lo que limita enormemente la portabilidad.
- Las optimizaciones `a8g128` y `cub` estan orientadas a AMD RDNA 4 (`gfx1201`); no hay informacion sobre el rendimiento o la correccion en otras arquitecturas AMD o en NVIDIA.
- Las metricas de fidelidad (KLD, Top-1, sure flips) solo son validas dentro del formato de chat nativo de Gemma 4; fuera de distribucion, el propio modelo base BF16 presenta PPL altisimos y las comparativas no son representativas.
- Riesgo de alucinacion: no se han publicado evaluaciones de factualidad ni tasas de alucinacion; como cualquier modelo de 12B, es probable que invente datos en tareas abiertas.
- Sesgos conocidos: no disponibles en la documentacion proporcionada.
- Limitaciones de idioma: no se detallan los idiomas soportados, por lo que no hay garantia fuera de los idiomas de entrenamiento del modelo base.
- Licencia Gemma: conlleva restricciones y obligaciones de uso comercial que deben revisarse antes de desplegar el modelo en produccion.
- El tier `m412` degrada de forma apreciable el chat nativo (KLD 0,053 frente a 0,0169 del `m644` y 25 sure flips en lugar de 7); su uso en aplicaciones sensibles a la precision no se recomienda.
- Los datos de rendimiento provienen de una unica configuracion (R9700, TP1, `spec=0`); no hay mediciones de decodificacion ni de despliegues con paralelismo multiple.
- El repositorio (153,0 GiB) contiene los cuatro tiers y artefactos de verificacion; se debe seleccionar el archivo `.rad` necesario y verificar su integridad con `SHA256SUMS`.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/keptn/gemma4-12b-exl3
- Modelo base: https://huggingface.co/google/gemma-4-12B-it
- Runtime Radiance: https://git.stilldeadco.de/radiance/radiance-ro
- Plugin de cuantizacion `radiance-ktq`: https://git.stilldeadco.de/ktquant/radiance-ktq
- Releases del plugin: https://git.stilldeadco.de/ktquant/radiance-ktq/releases
- YAML de ejemplo TP1: https://git.stilldeadco.de/ktquant/radiance-ktq/src/branch/main/examples/gemma4-12b-tp1.yaml
- Checksums: https://huggingface.co/keptn/gemma4-12b-exl3/blob/main/SHA256SUMS
