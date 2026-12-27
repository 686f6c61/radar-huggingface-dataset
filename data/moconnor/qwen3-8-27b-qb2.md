# moconnor/qwen3.8-27b-QB2

## Resumen

`moconnor/qwen3.8-27b-QB2` es un paquete (bundle) de despliegue optimizado para servir el modelo `Qwen/Qwen3.8-27B` sobre hardware Tenstorrent, concretamente una QuietBox 2 con dos placas p300c y cuatro chips Blackhole. Lo desarrolla el usuario de Hugging Face `moconnor` y no es un modelo nuevo: es una capa de empaquetado, kernels y configuración de inferencia que se apoya en el modelo base Qwen y en un drafter especulativo `incoai/Qwen3.8-27B-DFlash2`.

Su interés radica en que incorpora el stack de "superoptimización" `DEFAULT` sobre TTNN 0.81.1, con decodificación especulativa DFlash2 y kernels `generic_op` propios, y se distribuye como bundle "thin" auto-contenido gestionado por `tt-model`. Según el autor, esto multiplica por entre 1,67 y 2,05 la velocidad del baseline original de QuietBox 2 para Qwen3.8-27B en el benchmark SPEED-Bench, alcanzando hasta 156,2 tok/s por usuario en batch 1 y 476,2 tok/s agregados en batch 8 con contexto de 8K.

La relevancia es de nicho: sirve para evaluar el estado del soporte de inferencia de LLM grandes en aceleradores Tenstorrent, y no como alternativa a modelos servidos sobre GPU. El repositorio tiene un tamaño de 0,0 GB porque el bundle no incluye los pesos, que se descargan en el primer uso.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo base Qwen3.8-27B (arquitectura exacta no disponible); inferencia con decodificacion especulativa DFlash2 |
| Parametros totales | 27B (segun el nombre y el modelo base `Qwen/Qwen3.8-27B`) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | Hasta 262.144 tokens por usuario (bloques KV de 4.096 tokens, ~2,1M de tokens KV totales) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponibles |
| Licencia | apache-2.0 |
| Formato de pesos | Bundle thin `tt-model`; los pesos se descargan en el primer uso desde `Qwen/Qwen3.8-27B` e `incoai/Qwen3.8-27B-DFlash2` (formato concreto no disponible) |

## Arquitectura y entrenamiento

El bundle no aporta datos de entrenamiento propios: es un paquete de despliegue sobre el modelo base `Qwen/Qwen3.8-27B`, cuyo detalle de arquitectura, corpus, número de tokens y fases de alineación (RLHF/DPO) no se recoge en la información disponible. La innovación del paquete está en la capa de inferencia: decodificación especulativa DFlash2 con un drafter dedicado (`incoai/Qwen3.8-27B-DFlash2`), verificación por buckets (`1x8, 2x8, 4x8, 8x4`, más un bucket `2x8` con reparto de valor GDN `P=4`), proyecciones VProj en streaming, fusión de fronteras de decode, SDPA empaquetado para verify y prefill, kernels GDN fusionados con SFPU para filas en vivo (`nmx` + `UROWS`) e integer Glue A/B/C con `AR_GLUEB2` y `AR_VPROJ_LMHEAD=5`.

También se describe trazado de prefill para prompts cortos y para la cola de prompts largos (`QWEN36_SPEC_BUCKET_TRACE=1`), omisión de taps muertos del anillo circular del drafter en prefills largos (`QWEN36_SPEC_PREFILL_SKIP_DEAD_TAPS=1`), `idle-reset` y reducción rápida de bucket, y soporte en tarjeta de `presence_penalty` para el carril DFlash. El servidor es compatible con la API de OpenAI y habilita prefix caching por defecto, reanudando desde el último bloque cacheado de 4.096 tokens.

## Capacidades

- Generación de texto con modo razonamiento (`reasoning_effort`, valor por defecto `medium`) y parser `qwen3`.
- Tool calling y function calling con parser `qwen3_coder`, incluida la corrección de tipado de argumentos con `$ref` / `$defs` anidados (referencia a `vllm-project/vllm#46924`).
- Soporte de agentes y razonamiento multi-paso, apoyado en el modo de razonamiento y en el uso de herramientas.
- Entrada de imágenes: hasta 64 imágenes por petición.
- Conversaciones multi-turno con contexto muy largo: hasta 262.144 tokens por usuario y 8 usuarios concurrentes.
- Decodificación especulativa DFlash2 con verificación en buckets para acelerar la generación.
- Muestreo configurable: `temperature`, `top_k`, `top_p`, `presence_penalty` y `seed` se pueden sobrescribir por petición.
- Endpoints OpenAI-compatibles `/v1/chat/completions` y `/v1/completions`.

## Casos de uso

- Servicio de chat con contexto largo sobre aceleradores Tenstorrent: el bundle admite 262.144 tokens por usuario y prefix caching en bloques de 4.096 tokens, por lo que es adecuado para asistencia sobre documentos extensos o historiales largos sin reenviar prefijos ya procesados.
- Atención al cliente con múltiples usuarios concurrentes: el autor mide 476,2 tok/s agregados con 8 peticiones simultáneas y 64,4 tok/s por usuario, dato suficiente para dimensionar un servicio interno de 8 sesiones activas por QuietBox 2.
- Asistentes de programación con tool calling: el parser `qwen3_coder` y la corrección de esquemas JSON anidados permiten invocar funciones con argumentos tipados desde un servicio compatible con OpenAI.
- Procesamiento de documentos con imágenes: con hasta 64 imágenes por petición, se pueden analizar conjuntos de capturas, páginas escaneadas o figuras dentro de una misma solicitud.
- Evaluación de rendimiento de infraestructura Tenstorrent: los datos de SPEED-Bench, consumo de placa (866-997,8 W) y coste por mil tokens/s (hasta 47,63 tok/s por cada 1K USD) sirven para comparar frente a GPU o frente al baseline `mando2222/qwen3.8-27b-QB2`.
- Despliegue de agentes con razonamiento intermedio: `reasoning_effort: medium` y el parser `qwen3` permiten separar el razonamiento del contenido visible en pipelines de agente.
- Experimentación con decodificación especulativa: al integrar el drafter DFlash2 y un bucket de verificación dedicado, es una base para investigar configuraciones de verificación y latencia en contexto largo (1K-128K).

## Benchmarks y rendimiento

Datos de SPEED-Bench `low_entropy` en modo razonamiento, servidor OpenAI, prefix caching desactivado (`cached_tokens == 0`), `temperature=1.0`, `top_p=0.95`, `top_k=20`, `presence_penalty=0`, `reasoning_effort=medium`, `max_tokens=1024`, una QuietBox 2 (2x p300c, precio indicado 9.999 USD), comparado con el baseline `mando2222/qwen3.8-27b-QB2`.

### Contexto 8K, throughput e interactividad (batch 1-8)

| Batch | E2E tok/s/u (incl. TTFT) | Solo decode tok/s/u | TTFT p50 (s) | Agregado tok/s | vs baseline | tok/s por 1K USD | Potencia placa (W) |
|---:|---:|---:|---:|---:|---:|---:|---:|
| 1 | 156,2 | 185,5 | 0,95 | 153,6 | 2,01x | 15,36 | 866,2 |
| 2 | 126,4 | 150,7 | 1,02 | 226,3 | 2,05x | 22,63 | 879,3 |
| 4 | 98,9 | 116,5 | 1,04 | 359,2 | 1,85x | 35,92 | 956,4 |
| 8 | 64,4 | 78,7 | 1,19 | 476,2 | 1,67x | 47,63 | 997,8 |

### Contexto largo, batch 1 (1K-128K)

| Longitud | E2E tok/s/u (incl. TTFT) | Solo decode tok/s/u | TTFT p50 (s) | vs baseline |
|---:|---:|---:|---:|---:|
| 1K | 208,5 | 220,5 | 0,27 | 1,91x |
| 2K | 188,2 | 202,3 | 0,31 | 2,18x |
| 8K | 148,0 | 172,3 | 0,96 | 1,89x |
| 16K | 146,0 | 199,9 | 1,89 | 1,95x |
| 32K | 111,8 | 190,8 | 3,77 | 1,78x |
| 64K | 75,5 | 187,4 | 8,12 | 1,82x |
| 128K | 41,9 | 175,6 | 18,86 | 1,83x |

Las filas de 64K y 128K se extienden desde los `throughput_32k_low_entropy` de SPEED-Bench con contenido intermedio no solapado del mismo tipo, sin relleno repetitivo, según el autor. No hay resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- Hardware obligatorio: Tenstorrent QuietBox 2 con dos placas p300c y cuatro chips Blackhole en malla 1x4 (`FABRIC_1D`). No se documenta ejecución sobre GPU.
- Requisitos de host: SFPI 7.89.0 (build 1050), declarado por TTNN 0.81.1; el script `install.sh` aborta con otra versión porque falla la compilación de kernels. Firmware de placa probado: 19.15.0. El instalador usa `uv 0.12.11` y lo instala dentro del bundle si el host tiene otra versión.
- Memoria: el bundle declara capacidad para 8 usuarios con 262.144 tokens cada uno y ~2,1M de tokens KV totales; no se indica VRAM ni tamaño de memoria por chip.
- Despliegue: `tt-model pull` + `tt-model serve`; si el host tiene otro SFPI, descarga con `hf download`, ejecución única de `install.sh`, desempaquetado de SFPI 7.89.0 en `venv/lib/python3.12/site-packages/ttnn/runtime` y arranque con `run.sh --port 20000`. Los bundles instalados por esa vía se sirven con `run.sh`, no con `tt-model serve`.
- Opciones de servidor: vLLM con DFlash2 y parser `qwen3_coder` / `qwen3`. No se mencionan llama.cpp, Ollama ni TGI.
- Tiempos de arranque: primera conversión de pesos y compilación de kernels unos 10 minutos tras la descarga (dos placas p300c); arranques en caliente unos 2 minutos.
- Consumo: 866,2-997,8 W de placa según batch en las pruebas publicadas.
- Latencia y throughput: los de las tablas de benchmarks anteriores (TTFT p50 de 0,95 s en 8K batch 1 y 18,86 s en 128K).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `moconnor/qwen3.8-27b-QB2` | 27B (base Qwen3.8-27B) | Hasta 262.144 tokens por usuario, 8 usuarios | 156,2 tok/s/u en 8K batch 1; 476,2 tok/s agregados en batch 8; 1,67x-2,05x sobre baseline | apache-2.0 | Bundle Tenstorrent para QuietBox 2, 0 descargas |
| `mando2222/qwen3.8-27b-QB2` (baseline) | 27B (mismo base) | no disponible | Referencia 1x; este bundle lo supera entre 1,67x y 2,05x en SPEED-Bench 8K | no disponible | Bundle para QuietBox 2 |
| `Qwen/Qwen3.8-27B` (modelo base) | 27B | no disponible | No disponible en la información recogida | no disponible | Hugging Face, pesos para GPU/CPU |
| `incoai/Qwen3.8-27B-DFlash2` (drafter) | no disponible | no disponible | No disponible; se usa como drafter especulativo | no disponible | Hugging Face |

No hay benchmarks de calidad publicados para comparar frente a otros modelos de 27B; la comparación disponible es únicamente de rendimiento de inferencia sobre QuietBox 2.

## Limitaciones y advertencias

- Dependencia estricta de hardware y software: solo funciona en Tenstorrent QuietBox 2 (2x p300c, 4 Blackhole) y exige SFPI 7.89.0 y TTNN 0.81.1; cualquier otra versión de SFPI rompe la compilación de kernels.
- El repositorio no contiene pesos (0,0 GB): la primera puesta en marcha requiere descargar `Qwen/Qwen3.8-27B` e `incoai/Qwen3.8-27B-DFlash2` y compilar kernels, con unos 10 minutos de espera inicial.
- El proceso de instalación alternativo con SFPI propio es manual y frágil: `tt-model pull` elimina el bundle si la instalación falla, y `tt-model serve` no sirve bundles instalados manualmente.
- La model card se corta en la sección sobre qué peticiones usan DFlash; la lista de condiciones para decodificación especulativa no está completa en la información disponible.
- No se publican capacidades lingüísticas, idiomas soportados, esquemas de cuantización ni datos de calidad (MMLU, HumanEval, GSM8K), por lo que no se puede evaluar precisión frente a otros modelos.
- Riesgo de alucinación y sesgos: no disponibles para el modelo base en la información recogida; deben evaluarse con el modelo `Qwen/Qwen3.8-27B` y su model card.
- Licencia: apache-2.0 según las etiquetas del repositorio; las condiciones de la licencia del modelo base y del drafter no se detallan y conviene verificarlas antes de uso comercial.
- El soporte de `presence_penalty` se aplica en el carril DFlash en la tarjeta; no se documenta cómo se comporta fuera de ese carril.
- Consumo eléctrico elevado (hasta ~1 kW de placa) y coste de hardware de 9.999 USD para la configuración medida.
- Despliegue de nicho: el servidor es OpenAI-compatible, pero no se documentan integraciones con llama.cpp, Ollama, TGI ni vLLM estándar sobre GPU.

## Enlaces

- Repositorio del bundle: https://huggingface.co/moconnor/qwen3.8-27b-QB2
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Drafter DFlash2: https://huggingface.co/incoai/Qwen3.8-27B-DFlash2
- Baseline QuietBox 2: https://huggingface.co/mando2222/qwen3.8-27b-QB2
- Descarga de SFPI 7.89.0: https://github.com/tenstorrent/sfpi/releases/download/7.89.0/sfpi_7.89.0_x86_64_debian.txz
- Issue de vLLM sobre tipado de argumentos en tool calls: https://github.com/vllm-project/vllm/issues/46924
