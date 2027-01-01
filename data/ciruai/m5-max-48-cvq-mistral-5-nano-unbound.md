# ciruai/M5-Max-48-CVQ-Mistral-5-Nano-Unbound

## Resumen

Mistral 5 Nano Unbound CVQ v4.0 es una distribucion cuantizada del modelo multimodal `nokeepai/Mistral-5-Nano-95B-A7B-Unbound`, publicada por el usuario `ciruai` bajo el formato propietario CVQ v4.0 ("Ciru RCS for Mac"). Se trata de un modelo MoE de 95,2B parametros totales con 6,7B activos por token, equipado con un codificador de vision Pixtral de 30 capas y capacidad de contexto declarada de 256K a 1M de tokens. El pack completo ocupa 34,4 GB (32,02 GiB), unos 29 GB menos que la version nativa MXFP4 (63,3 GB), al comprimir los 28 bancos de expertos enrutados a 1,85 bits por peso.

Su relevancia practica radica en que hace viable ejecutar un modelo multimodal de ~95B en un Mac de 48 GB de memoria unificada (Apple M5 Max o superior) mediante Metal 4.1, manteniendo el tronco denso, el encoder de vision y la cache de atencion en BF16 exacto. No obstante, el autor solo ha medido el rendimiento real en un M5 Ultra de 512 GiB; las cifras para 48 GB son proyecciones simuladas, y el repositorio no registra descargas ni "likes" en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE transformer (28 capas enrutadas comprimidas en CVQ v4.0) con encoder de vision Pixtral de 30 capas |
| Parametros totales | 95,2B (segun model card; recuento no verificado por Hugging Face) |
| Parametros activos | 6,7B por token |
| Longitud de contexto | 262.144 tokens (256K) en perfil de 48 GB; hasta 1.048.576 tokens (1M) en Mac de 96 GB o superior |
| Tipos de cuantizacion | CVQ v4.0: expertos enrutados a 1,85 bits/peso; tronco denso y vision en BF16; cache de atencion BF16; inferencia int8_nax |
| Idiomas soportados | No disponible |
| Licencia | mistral-5-ecosystem-open-weight-license (licencia "other", terminos en LICENSE.md) |
| Formato de pesos | safetensors (33 archivos de pesos con `model.safetensors.index.json`, `cvq_manifest.json`, `params.json`, `tekken.json` y `SHA256SUMS`) |

## Arquitectura y entrenamiento

El modelo subyacente es un MoE de Mistral con 95,2B de parametros totales y 6,7B activos, que combina un tronco denso con 28 bancos de expertos enrutados y un encoder de vision Pixtral de 30 capas. Esta edicion concreta no modifica la arquitectura: aplica compresion CVQ v4.0 unicamente a los expertos enrutados (1,85 bits por peso), dejando intactos el tronco denso, el codificador de vision y la cache de atencion, conservados en BF16. El pack incluye un flujo de decodificacion especulativa opcional mediante el drafter `ciruai/Mistral-5-Nano-DFlash2` (72,09 MiB, descarga adicional de 1,84 GB).

No se han publicado en la informacion disponible datos sobre el dataset de entrenamiento del modelo base (numero de tokens, composicion, uso de RLHF/DPO). La model card si documenta metricas de fidelidad frente al oracle nativo MXFP4: 0,0639 de divergencia KL media en `valid_raw` (65.472 posiciones), 91,66% de coincidencia en top-1 y 99,78% en top-10, con un incremento de perplejidad del 5,17%. En el conjunto sellado `sealed` la KL media baja a 0,0571 nats. El benchmark propio `CiruCore-KL v1.0.0` (130.944 posiciones en `core_128k`) reporta 0,16505 de KL agregada y 87,57% de top-1.

## Capacidades

- Generacion de texto multimodal: entrada de imagen y texto (`image-text-to-text`), con encoder de vision Pixtral de 30 capas en modo residente o en streaming.
- Razonamiento multi-nivel con presets de esfuerzo configurables (Low, High, Max) y modo think, segun la model card.
- Generacion y diffs de codigo: medido en el barrido `HumanEvalSweep` con 3 pasadas independientes (492 tareas) y una media del 96,54%.
- Matematicas y conocimiento general: evaluados internamente en las categorias `stem_math`, `general_knowledge` y `code_diffs` del benchmark CiruCore-KL.
- Recuperacion de clave (passkey retrieval) a multiples profundidades: 3/3 aciertos hasta 320.392 tokens.
- Concurrencia de 4 slots (perfil 256K) u 8 slots (perfil 1M) para atencion simultanea.
- Decodificacion especulativa hibrida con el drafter DFlash-2, con ganancias declaradas de hasta 131,3 tokens/s en 4K y 113,5 tokens/s en 32K.
- Soporte de tool calling y chat con plantilla de herramientas: inferido por la etiqueta del benchmark `chat_tool` y por el sistema de presets de chat; la model card no detalla mas.

## Casos de uso

- Asistente conversacional local en Mac: con 262.144 tokens de contexto y 4 slots, el modelo permite mantener conversaciones multi-turno extensas sin salir del equipo, con 65.536 tokens de salida por defecto en modo `Fast chat`.
- Codigo en editor o CI: el render de HumanEvalSweep del 96,54% y el soporte de prompts `code_diffs` lo hacen util para revision automatizada de parches, generacion de tests y arreglos acotados; se ejecutaria como proceso local o servidor en red contra el propio Mac.
- Analisis de documentos con imagen: al ser `image-text-to-text`, puede procesar capturas, diagramas y paginas escaneadas junto con texto; el encoder Pixtral funciona en modo streaming para no mantener toda la memoria ocupada.
- Recuperacion en contexto muy largo: los passkey hits a 320K y la ventana de 1M en Macs de 96 GB permiten tareas de "needle in a haystack" sobre repositorios o expedientes extensos.
- Agentes multi-paso con razonamiento: los presets de esfuerzo (Low/High/Max) y la ventana de 131.072 tokens de salida en modo razonamiento facilitan cadenas de decision largas con trazas de pensamiento.
- Despliegue en entornos sin GPU NVIDIA: para equipos Apple M5 con 48 GB o mas, es una alternativa a servir el modelo en la nube cuando los requisitos de privacidad exigen inferencia local.
- Evaluacion comparativa de cuantizacion: las metricas de KL y paridad de rechazo (12/12 frente a 12/12 del oracle nativo) permiten usar este pack como referencia de perdida de calidad al comprimir MoE a 1,85 bits.

## Benchmarks y rendimiento

Datos declarados en la model card (medidos el 31 de diciembre de 2026 en un Apple M5 Ultra de 512 GiB con Metal 4.1; las cifras de 48 GB son proyecciones simuladas):

| Metrica | CVQ v4.0 (512 GB, live) | Nativo MXFP4 |
|---|---|---|
| Tamano de descarga | 34,4 GB | ~63,3 GB |
| Memoria residente | 47,47 GiB (1M ctx) | No disponible |
| Decodificacion simple (M=1) | 100,2 tokens/s | 2–8% mas rapido en prefill y batched decode |
| Decodificacion especulativa | 131,3 / 113,5 tokens/s (4K/32K) | No disponible |
| Prefill (4K / 32K) | 6.156 / 6.221 tokens/s | No disponible |
| Throughput codificacion 4 slots | 245,1 tokens/s, 96,54% | 95,73% |
| Batched B=2/4/8 | 234,3 / 256,6 / 331,3 tokens/s | No disponible |
| Coincidencia top-1 (65.472 pos) | 91,66% | Referencia |
| KL media `valid_raw` | 0,0639 nats | Referencia |
| KL media `sealed` | 0,0571 nats | Referencia |
| Paridad de rechazo (12 casos) | 12/12 cumplidos | 12/12 cumplidos |
| Passkey retrieval | 3/3 HIT hasta 320.392 tokens | No disponible |

No se han publicado en la informacion disponible resultados de benchmarks estandar (MMLU, GSM8K, HumanEval puro) en cifras comparables a la literatura publica; los datos anteriores son internos de Ciru RCS.

## Requisitos de hardware

- Memoria: minimo 48 GB de memoria unificada Apple Silicon para el perfil 256K (31,41 GiB residentes presupuestados, 24 grupos de residencia); 96 GB o mas para el perfil 1M.
- GPU: Apple M5 Max de 48 GB (proyecciones de 50–55 tokens/s en decodificacion simple y 3.100 tokens/s de prefill, sin validar en hardware fisico de 48 GB); Apple M5 Ultra de 512 GiB es el unico equipo con mediciones reales.
- Compatibilidad: requiere Metal 4.1 y macOS 27.2 o posterior, con la aplicacion Ciru RCS for Mac y soporte CVQ v4.0 + Pixtral. No esta pensado para GPU NVIDIA ni para CUDA.
- Despliegue: no se mencionan vLLM, llama.cpp, Ollama ni TGI; el unico runtime documentado es Ciru RCS for Mac.
- Latencia y throughput: en M5 Ultra, decodificacion simple de 9,98 ms por token (807,2 GB/s), streaming continuo de 68,0 s con p99 de 19,55 ms y cero paradas de paginacion; vision residente en 0,639 s.
- Drafter opcional DFlash-2: 72,09 MiB de memoria adicional y 1,84 GB de descarga.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| ciruai/M5-Max-48-CVQ-Mistral-5-Nano-Unbound (CVQ v4.0) | 95,2B totales / 6,7B activos | 256K–1M | mistral-5-ecosystem-open-weight-license | Hugging Face y Ciru RCS |
| nokeepai/Mistral-5-Nano-95B-A7B-Unbound (nativo MXFP4) | 95,2B totales / 6,7B activos | No disponible en la informacion | No disponible | Hugging Face (63,3 GB) |
| Otros modelos de la misma categoria | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Las cifras de rendimiento para 48 GB (M5 Max de 40 nucleos) son proyecciones simuladas, no mediciones en hardware fisico; el autor lo indica explicitamente.
- El modelo depende de un runtime propietario (Ciru RCS for Mac) y de Apple Silicon con Metal 4.1 y macOS 27.2; no hay pesos GGUF ni ruta CUDA en la informacion disponible.
- La licencia es `mistral-5-ecosystem-open-weight-license` ("other"); no se detalla en la informacion disponible si permite uso comercial sin restricciones, por lo que hay que revisar LICENSE.md antes de produccion.
- La compresion a 1,85 bits/peso introduce perdida medible: 0,0639 de KL media, 5,17% de aumento de perplejidad y 91,66% de top-1 frente al oracle; en `valid_think` la KL sube a 0,13218 y la top-1 baja al 89,87%.
- No hay informacion sobre sesgos, idiomas soportados, riesgo de alucinacion medido con benchmarks publicos ni comportamiento en entornos fuera de Apple Silicon.
- El repositorio no registra descargas ni "likes" en la fecha de consulta, y el recuento de parametros no esta verificado por Hugging Face.
- En Macs de 96–128 GB, el nativo MXFP4 es entre un 2% y un 8% mas rapido en prefill y decodificacion por lotes, por lo que CVQ v4.0 tiene sentido sobre todo para ahorrar memoria.
- La paridad de rechazo 12/12 se midio con un presupuesto de 8.192 tokens y esfuerzo Low/High; no se describe el comportamiento con esfuerzo Max ni con otros datos.

## Enlaces

- Model card en Hugging Face: https://huggingface.co/ciruai/M5-Max-48-CVQ-Mistral-5-Nano-Unbound
- Archivos y checksums del pack: https://huggingface.co/ciruai/M5-Max-48-CVQ-Mistral-5-Nano-Unbound/tree/main
- Modelo base (unbound): https://huggingface.co/nokeepai/Mistral-5-Nano-95B-A7B-Unbound
- Pesos nativos MXFP4 del modelo base: https://huggingface.co/nokeepai/Mistral-5-Nano-95B-A7B-Unbound/tree/2207d6527b64bff64b0f5288db3dda460087eb6b
- Drafter opcional DFlash-2: https://huggingface.co/ciruai/Mistral-5-Nano-DFlash2
