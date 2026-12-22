# donach/thinkingcap-qwen3.8-27b-tt

## Resumen

`thinkingcap-qwen3.8-27b-tt` es un contenedor de despliegue (no un checkpoint de pesos en sentido estricto) publicado por el usuario `donach`, que empaqueta una configuración de producción de ThinkingCap-Qwen3.8-27B —un fine-tune de `Qwen/Qwen3.8-27B`— cuantizado en bfp4 con GPTQ (grupo G2) y servido con vLLM sobre dos tarjetas Tenstorrent Blackhole P150 en paralelo tensorial 2. El objetivo del paquete es actuar como motor de *prefill* en una arquitectura *prefill/decode* (P/D) separada, con un host NVIDIA haciendo el decode, o bien funcionar de forma autónoma como endpoint compatible con la API de OpenAI.

El bundle incluye la imagen `vllm-tt:k2-mr-pk3r-serve` con un plugin de vLLM para Tenstorrent, caché de prefijos, un tier de KV en host de 52 GiB, borradores MTP con K=3 y exportación de estado P/D. Soporta una ventana de contexto de 262.144 tokens y hasta 8 secuencias concurrentes. Su relevancia radica en que permite ejecutar un modelo de 27B en hardware Tenstorrent con contexto largo, algo poco habitual en el ecosistema open source.

La licencia es un bundle Apache-2.0 en el que los pesos mantienen sus propias licencias (derivadas de Qwen3.8-27B). El repositorio ocupa 6,6 GB y no tiene descargas ni likes registrados en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer derivado de Qwen/Qwen3.8-27B; incluye capas Gated DeltaNet (estado exportable en P/D) y Multi-Token Prediction (MTP) con K=3 borradores |
| Parametros totales | 27B (modelo base Qwen3.8-27B); no se detalla el desglose del fine-tune |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 262.144 tokens |
| Tipos de cuantizacion | bfp4 con GPTQ, grupo G2 (cuantizacion de 4 bits en formato block floating point) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 bundle; pesos bajo sus propias licencias (`apache-2.0-bundle-weights-under-their-own-licenses`) |
| Formato de pesos | Pesos GPTQ en el repo `donach/ThinkingCap-Qwen3.8-27B-bfp4-GPTQ-tt` (commit `53cb5fef...`); el bundle es una imagen Docker `vllm-tt:k2-mr-pk3r-serve` con manifiesto de tt-model-manager 0.1.0 (schema 5.1) |

## Arquitectura y entrenamiento

El modelo subyacente es `Qwen/Qwen3.8-27B`, del que este paquete es un fine-tune denominado ThinkingCap. La arquitectura combina capas de atención estándar con capas Gated DeltaNet (una familia de atención lineal con estado recurrente), lo que explica que el bundle exporte "Gated DeltaNet state" junto con la KV de atención en el flujo P/D. También incorpora Multi-Token Prediction (MTP) con K=3 borradores, usado como mecanismo de decodificación especulativa.

No se dispone en la información proporcionada de datos sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO en el fine-tune. La cuantización bfp4/GPTQ G2 se aplica sobre los pesos del modelo base para reducir el footprint en las dos tarjetas P150. El paquete se distribuye mediante `tt-model-manager` 0.1.0 y se sirve con vLLM más el plugin de Tenstorrent, con caché de prefijos y un tier de KV en host de 52 GiB (configuración `ship-cdr8g-vision-pd-pfd`).

## Capacidades

- Generación de texto y chat en formato compatible con la API de OpenAI (`/v1/chat/completions`, `/v1/completions`, `/v1/models`).
- Razonamiento con salida separada: el texto de pensamiento se entrega en el campo `reasoning`, aparte de `content` (parser `qwen3`).
- Tool calling / function calling habilitado con el parser `qwen3_xml`: las peticiones con `tools` devuelven `tool_calls` y `finish_reason: tool_calls`.
- Contexto largo de hasta 262.144 tokens, con caché de prefijos y tier de KV en host.
- Hasta 8 secuencias concurrentes.
- Exportación de estado P/D (KV de atención, estado Gated DeltaNet y KV de MTP) hacia un host de decode cuando se configura `--pd-decode`.
- Capacidades multilingües: no disponible (los idiomas no están declarados en la ficha).
- No se declaran capacidades de visión, audio ni modo thinking explícito más allá del campo `reasoning`.

## Casos de uso

- Motor de prefill en una arquitectura P/D separada: el bundle exporta KV de atención, estado Gated DeltaNet y KV de MTP al broker de decode (`--pd-decode=HOST:18731`), de modo que un router externo puede repartir la fase de prefill en Tenstorrent y el decode en NVIDIA, optimizando el coste por token en cargas con prompts largos.
- Servidor autónomo compatible con OpenAI en dos P150: para despliegues on-premise de chat, razonamiento y tool calls sin depender de GPUs NVIDIA, usando `tt serve donach/thinkingcap-qwen3.8-27b-tt --profile p150x2 --port 8000`.
- Procesamiento de documentos largos: con 262.144 tokens de contexto y caché de prefijos, el modelo puede analizar contratos, informes o bases de código completas en una sola pasada, reutilizando prefijos entre consultas sucesivas sobre el mismo documento.
- Agentes con tool calling: el parser `qwen3_xml` devuelve `tool_calls` estructurados, lo que permite integrar el modelo en bucles de agente que invocan APIs, bases de datos o funciones locales.
- Asistentes de razonamiento con traza separada: al entregar el pensamiento en el campo `reasoning`, la aplicación puede registrar o auditar la cadena de razonamiento sin mezclarla con la respuesta final al usuario.
- Evaluación y benchmarking de hardware Tenstorrent: el bundle sirve como referencia reproducible para medir throughput de prefill en Blackhole P150x2 con la configuración de producción (7,1k tok/s a 8k, 7,6k a 32k, 6,3k a 131k y 5,4k a 200k en mediciones cold con `docker run --network host --memory 76g`, n=1).
- Generación de código y matemáticas: al heredar las capacidades de Qwen3.8-27B, el modelo puede usarse para completar código o resolver problemas paso a paso, siempre que el entorno de despliegue acepte la latencia del prefill en Tenstorrent.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.) en la información disponible. Los únicos datos de rendimiento son de throughput de prefill en la configuración de producción, medidos con `docker run --network host --memory 76g`, un prompt cold cada vez (n=1), archivo `benchmarks/tt-prefill-cold-2026-12-21.json` de tt-stack-pub:

| Longitud del prompt | Throughput de prefill |
|---|---|
| 8k tokens | ~7,1k tok/s |
| 32k tokens | ~7,6k tok/s |
| 131k tokens | ~6,3k tok/s |
| 200k tokens | ~5,4k tok/s |

El autor indica que no se reclama ninguna cifra de velocidad bajo `tt serve` todavía; se añadirá cuando esté medida.

## Requisitos de hardware

- Hardware obligatorio: dos tarjetas Tenstorrent Blackhole P150 (mesh `P300`) unidas por un cable QSFP-DD, con driver, firmware y 1 GiB de hugepages instalados por `tt`.
- VRAM equivalente: los pesos bfp4/GPTQ G2 se reparten en las dos P150 en tensor-parallel 2; el bundle no declara el consumo exacto por tarjeta.
- RAM de host: la configuración de producción necesita 76 GiB para el contenedor (tier de KV en host de 52 GiB). Con menos RAM libre el entrypoint reduce el tier y lo registra en el log (`TT_BUNDLE_HOST_KV`); por debajo de 32 GiB se niega a arrancar.
- Requisitos de entorno: Docker, `/dev/tenstorrent/*` legible y escribible por el uid o grupo primario, y aceptación de los términos de los pesos en Hugging Face (`hf auth login`).
- Despliegue: `tt serve donach/thinkingcap-qwen3.8-27b-tt` (con `--profile p150x2 --port 8000` para el puerto que espera el router P/D) o `tt-model serve donach/thinkingcap-qwen3.8-27b-tt`. El backend es vLLM con el plugin de Tenstorrent; no se mencionan llama.cpp, Ollama ni TGI.
- Latencia y throughput: solo se conocen los datos de prefill cold de la tabla anterior. El arranque inicial compila kernels para el dispositivo, lo que tarda varios minutos; el servidor está listo cuando registra `Application startup complete`.
- No cabe en GPU de consumo: el bundle está atado a hardware Tenstorrent P150x2.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Hardware objetivo | Notas |
|---|---|---|---|---|---|
| thinkingcap-qwen3.8-27b-tt | 27B (base Qwen3.8-27B) | 262.144 | Apache-2.0 bundle; pesos con licencia propia | Tenstorrent P150x2 | Bundle de despliegue con cuantización bfp4/GPTQ G2, P/D y MTP K=3 |
| Qwen/Qwen3.8-27B | 27B | no disponible en esta ficha | no disponible en esta ficha | GPU convencional | Modelo base del que deriva este fine-tune |
| donach/ThinkingCap-Qwen3.8-27B-bfp4-GPTQ-tt | 27B | no disponible en esta ficha | no disponible en esta ficha | Tenstorrent | Pesos cuantizados que consume este bundle |

No se dispone de datos de benchmarks ni de especificaciones detalladas de los modelos comparables en la información proporcionada, por lo que no es posible establecer una comparativa de rendimiento cuantitativa.

## Limitaciones y advertencias

- El bundle no incluye el router P/D, el broker ni el servidor de decode en RTX; están en tt-stack-pub (`pd/`). Sin `--pd-decode`, la ruta de exportación permanece en el motor y pasa su autotest de arranque, pero ninguna petición puede exportar.
- Bajo `tt serve`, el contenedor corre en red bridge con puerto publicado, como el uid del usuario, sin límite de memoria y sin `CAP_SYS_NICE`. La producción se midió con `--network host`, como root, con `--memory 76g` y `CAP_SYS_NICE`; el motor, los flags y los pesos son los mismos, pero la velocidad bajo `tt serve` no está medida.
- Con menos de 76 GiB de RAM libre en el host, el tier de KV en host es menor que en producción y los aciertos de prefijo que requieren ese tier caen a prefill.
- La licencia es un bundle Apache-2.0 con pesos bajo sus propias licencias; es necesario aceptar los términos de `donach/ThinkingCap-Qwen3.8-27B-bfp4-GPTQ-tt` en Hugging Face antes del primer serve. No se detallan restricciones comerciales concretas más allá de esa remisión.
- No se declaran idiomas soportados ni sesgos conocidos en la información disponible.
- Riesgo de alucinación: no se documenta en la ficha; debe asumirse el comportamiento típico de un modelo de 27B con razonamiento.
- El repositorio tiene 0 descargas y 0 likes, y fue creado y actualizado el mismo día (21 de diciembre de 2026), por lo que no hay evidencia de uso en producción por terceros.
- Los datos de throughput son n=1 y en condiciones cold, no representativos de cargas concurrentes con 8 secuencias.

## Enlaces

- Hugging Face del bundle: https://huggingface.co/donach/thinkingcap-qwen3.8-27b-tt
- Pesos cuantizados: https://huggingface.co/donach/ThinkingCap-Qwen3.8-27B-bfp4-GPTQ-tt
- Licencia (enlace declarado): https://huggingface.co/donach/ThinkingCap-Qwen3.8-27B-bfp4-GPTQ-tt
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- tt-model-manager: https://github.com/tenstorrent/tt-model-manager
- Tenstorrent CLI (prerrequisitos): https://github.com/tenstorrent/tt-cli/blob/main/docs/prerequisites.md
- tt-stack-pub (router, broker y decode RTX; no incluido en el bundle): repositorio citado en la model card, sin URL directa en la información proporcionada
