# bitandpixel/Inkling-2-Mini-Jetson-Nano-Flare

## Resumen

Inkling-2-Mini-Jetson-Nano-Flare es una compilación de núcleos nativos (kernel pack) publicada por bitandpixel para el runtime Flare, específicamente optimizada para ejecutar el modelo Inkling-2-Mini sobre una NVIDIA Jetson Orin Nano Super de 8 GiB (arquitectura `ga10b`, `sm_87`). No es un modelo nuevo: es una variante optimizada de pesos y kernels del modelo base `local-inference-lab/Inkling-2-Mini-Jetson-Nano-Flare`, con la misma arquitectura MoE y cuantizaciones mixtas (`PTQ1_0+FWHT128` para MoE, `Q4_0` para densas/embed/DSpark y caché KV `K4V8`).

El paquete se centra en maximizar el rendimiento en un dispositivo de borde con 8 GiB de memoria unificada. Incluye mejoras en el prefill (ladder híbrido `768/128`), decodificación especulativa con DSpark (`D=5`), Auto-TailSkip y una gestión de KV en anillo (`ring_all`) que, según el autor, permite alcanzar entre 53 y 54 mil tokens de contexto útil con `--memory-limit -75M`.

Su relevancia radica en que demuestra que un MoE cuantizado de ~6,6 GB puede ejecutarse en una placa Jetson Orin Nano Super con decodificación de ~52 tok/s y prefill de 545–671 tok/s, cifras que el autor reporta como mejoras del 53 % y 2,2–2,7× respectivamente frente a la línea base `c128`. La licencia es Apache-2.0 y el runtime es el CLI estándar de Flare, sin necesidad de compilaciones personalizadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mixture of experts) con atención y capas densas; runtime Flare nativo para `sm_87` |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | ~53.376–54.272 tokens usables de KV con `--memory-limit -75M` en 8 GiB |
| Tipos de cuantizacion | Mixta: `PTQ1_0+FWHT128` (MoE), `Q4_0` (densas, embeddings, DSpark), caché KV `K4V8` |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | Núcleos nativos Flare (no safetensors ni GGUF estándar); repo de 6,6 GB |

## Arquitectura y entrenamiento

El modelo subyacente es Inkling-2-Mini, un transformer con mezcla de expertos (MoE) cuyos pesos han sido cuantizados en un esquema mixto: los expertos MoE usan cuantización de 1 bit con transformada FWHT-128 (`PTQ1_0+FWHT128`), mientras que las capas densas, los embeddings y el módulo DSpark de decodificación especulativa usan `Q4_0`. La caché KV emplea un formato `K4V8` (claves de 4 bits, valores de 8 bits) con atención Flash optimizada para Tensor Cores.

Esta variante concreta no aporta entrenamiento nuevo: es una recompilación de kernels y configuración de runtime para `ga10b`/`sm_87`. Las innovaciones documentadas son de inferencia: ladder de prefill híbrido `768/128`, decodificación especulativa con DSpark de profundidad 5 (`mtp-draft-tokens 5`), `ring_all` para KV del draft, Auto-TailSkip con `min_survival=0.28 / min_l=2`, guardas de fila activa en MoE (`BM >> 1`), fusión de `W13+SwiGLU+FWHT128+Q8_128`, y verificación de MoE con `TC_LUT` adaptativo `BM=8`. El autor reporta cero derrames de registros SASS (`STACK:0 LOCAL:0`) verificado con `cuobjdump -res-usage`.

No se documenta en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF/DPO.

## Capacidades

- Generación de texto en modo solo texto (el paquete es explícitamente text-only).
- Razonamiento multi-paso y uso de herramientas: el autor reporta PASS en tool-calling con MCP en vivo.
- Decodificación especulativa integrada (DSpark, `D=5`) para acelerar la generación.
- Manejo de contexto largo: verificación NIAH 5/5 entre 1,5K y 44K tokens.
- Caché de prefijo reutilizable: TTFT reducido en seguimientos cacheados (263–374 ms).
- Atención con ventana y gestión de KV en anillo (`ring_all`) para el draft.
- No se documentan capacidades de visión, audio ni multimodalidad.
- Cobertura multilingüe: no disponible.

## Casos de uso

- Asistente local en Jetson Orin Nano Super: el modelo cabe en 8 GiB con ~53K tokens de KV, permitiendo un chatbot de larga conversación en el propio dispositivo sin nube.
- Automatización de agente con tool-calling en borde: el autor reporta PASS en llamadas a herramientas MCP, por lo que puede orquestar APIs locales en un robot o gateway industrial.
- Procesamiento de documentos largos offline: con 44K tokens de contexto verificado en NIAH, es adecuado para resumir contratos o logs extensos en un dispositivo sin conexión.
- Servicio 24/7 con memoria limitada: con `--memory-limit -150M` o `-200M` se reserva headroom para el SO y otros servicios, manteniendo ~46–49K de KV para atención continua.
- Generación de código y JSON en producción embebida: el benchmark reporta 51,9 tok/s en decodificación mixta (prosa, código, JSON, HA), suficiente para autocompletado local.
- Prototipado de decodificación especulativa: sirve como referencia reproducible de DSpark + Auto-TailSkip sobre hardware `sm_87`.
- Evaluación de cuantización 1-bit en MoE: útil para investigadores que comparan `PTQ1_0+FWHT128` frente a `Q4_0` en tareas de razonamiento.

## Benchmarks y rendimiento

Datos medidos por el autor en Jetson Orin Nano Super 8 GiB con `MAXN_SUPER` (25 W):

| Metrica | Baseline `c128` | Este core `v11` | Mejora |
|---|---:|---:|---:|
| KV usable (`-75M`) | ~28–34K tok | 53.376–54.272 tok | +57 % a +91 % |
| Prefill 2,8K / 8,8K / 22K / 44K | ~245 tok/s | 671,3 / 639,8 / 604,3 / 545,2 tok/s | 2,2×–2,7× |
| Decode (`D=5`, media 12 runs) | ~34 tok/s | 51,9 tok/s (57,3 en HA tool-calls) | +53 % |
| Decode en contexto largo (44K NIAH) | — | 40,2 tok/s | — |
| TTFT turno corto en frío (`T=0.0`/`T=0.7`) | ~280 ms | 248–263 ms | más rápido |
| TTFT seguimiento cacheado (6,2K + 22t / 83t) | ~520 ms (`c512`) | 263,2 / 373,7 ms | −49 % |
| Verificación de precisión | — | 5/5 NIAH (1,5K–44K), 3/3 tails cacheados, MCP PASS | Lossless (`TV=0`) |

No hay resultados publicados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM/memoria unificada: 8 GiB (Jetson Orin Nano Super, `ga10b`/`sm_87`). El repo pesa 6,6 GB.
- GPU objetivo: NVIDIA Jetson Orin Nano Super 8 GiB con JetPack 7.2.2 / CUDA 13.x y modo `MAXN_SUPER` (25 W).
- No está pensado para GPUs de consumo convencionales (RTX 4090, etc.); los kernels son específicos para `sm_87`.
- Despliegue: CLI estándar `flare` (`flare run bitandpixel/Inkling-2-Mini-Jetson-Nano-Flare --memory-limit -75M --scheduler-checkpoint-extra-work-fraction 0.12 --mtp-draft-tokens 5`). No requiere build personalizado de runtime.
- Ajuste de memoria: `-75M` en headless para ~53–54K KV; `-150M` o `-200M` para servicio 24/7 con otros procesos (~46–49K KV).
- Latencia y throughput estimados: TTFT 248–263 ms en frío; decode ~52 tok/s; prefill 545–671 tok/s según longitud.
- Verificación de integridad: firma Ed25519 contra `publisher.json` en `main`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Inkling-2-Mini-Jetson-Nano-Flare (este) | no disponible (MoE, repo 6,6 GB) | ~53–54K tok KV en 8 GiB | 51,9 tok/s decode; 545–671 tok/s prefill en Orin Nano Super | Apache-2.0 | Hugging Face (bitandpixel) |
| `local-inference-lab/Inkling-2-Mini-Jetson-Nano-Flare` (base) | no disponible | no disponible | línea base del autor (~34 tok/s decode, ~245 tok/s prefill) | Apache-2.0 | Hugging Face |
| `hyperflare-jetson-recipes` (recetas upstream) | no disponible | no disponible | no disponible | no disponible | GitHub |

No se dispone de comparativas con modelos fuera del ecosistema Flare/Jetson en la información proporcionada.

## Limitaciones y advertencias

- El paquete está acoplado a `ga10b`/`sm_87`; no es portable a otras GPU sin recompilación específica.
- Es solo texto: no hay capacidades multimodales.
- No se documentan idiomas soportados; no asumir cobertura multilingüe.
- El modelo base es una cuantización de 1 bit en MoE (`PTQ1_0+FWHT128`); el autor declara lossless (`TV=0`) en las pruebas NIAH, pero la cuantización agresiva puede degradar tareas fuera de las verificadas.
- Riesgo de alucinación no cuantificado en la información disponible.
- Los benchmarks son autoinformados por el autor en un único dispositivo; no hay evaluación independiente.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; madurez de la comunidad no verificada.
- La licencia Apache-2.0 permite uso comercial, pero conviene revisar la cadena de atribución (Local Inference Lab y FujitsuPolycom/hyperflare-jetson-recipes).
- El primer arranque descarga el core desde la revisión `ga10b` y exige aceptar el namespace del publicador y la licencia; planificar la conectividad en despliegues en borde.

## Enlaces

- Hugging Face: https://huggingface.co/bitandpixel/Inkling-2-Mini-Jetson-Nano-Flare
- Modelo base: https://huggingface.co/local-inference-lab/Inkling-2-Mini-Jetson-Nano-Flare
- Organización base: https://huggingface.co/local-inference-lab
- Recetas Jetson SM87: https://github.com/FujitsuPolycom/hyperflare-jetson-recipes
- Licencia Apache-2.0: https://www.apache.org/licenses/LICENSE-2.0
