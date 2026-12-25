# moconnor/gpt-oss-120b-qb2-regen

## Resumen

`moconnor/gpt-oss-120b-qb2-regen` es un paquete de despliegue "bare-metal" de `openai/gpt-oss-120b`, el modelo MoE de 117B parámetros de OpenAI con 128 expertos, top-4 enrutado, 36 capas y 131.072 tokens de contexto nativo. El repositorio no contiene un modelo nuevo, sino un runtime de inferencia en C++20 (`runtime/tt-lab`) con firmware RISC-V embebido para el acelerador Tenstorrent Blackhole QuietBox 2 (`2× p300c`, 4 chips, 480 núcleos Tensix, 128 GiB GDDR6), empaquetado como bundle v6 de `tt-model-manager` y sin dependencias de Python, PyTorch, TT-Metal ni Docker en el host.

Lo relevante técnicamente es la combinación de decodificación especulativa con un drafter DFlash-BFP8 de 8 capas (5 target taps en capas 1, 9, 17, 25 y 33), una caché KV paginada unificada de 1M tokens en BFP8 con prefix caching CoW, cuantización MXFP4 del modelo base y un servidor compatible con OpenAI que implementa el formato Harmony de razonamiento y tool calling. El autor publica cifras medidas en hardware real: hasta 534 t/s con batch 8 y 8K de contexto, 331 t/s con batch 1 y 1K, 290 t/s con 8K y un TTFT de 14,1 s a 128K.

Su interés para el ecosistema open source es doble: por un lado sirve de referencia de cuantización y empaquetado de `gpt-oss-120b` para aceleradores alternativos a GPU; por otro, incluye el árbol de código C++20, firmware y microkernels SFPU completo y auditable en `extra_code/gpt_oss_120b_qb2_regen/`, lo que permite evaluar la implementación del parser Harmony, el decodificador especulativo y el gestor de KV.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE (modelo base `openai/gpt-oss-120b`); drafter especulativo DFlash de 8 capas |
| Parámetros totales | 117B (modelo base) |
| Parámetros activos | no disponible (MoE con 128 expertos, top-4) |
| Longitud de contexto | 131.072 tokens nativos; caché KV paginada de 1.048.576 tokens |
| Tipos de cuantización | MXFP4 (modelo base); BFP8 para KV por defecto, V-BFP4 opcional asimétrico; DFlash-BFP8 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Bundle propietario de `tt-model-manager` v6 con binario precompilado `runtime/tt-lab` (x86_64) y ELFs de firmware; no se indica GGUF ni safetensors |

## Arquitectura y entrenamiento

El modelo base es el MoE `openai/gpt-oss-120b` de OpenAI: 36 capas, 117B parámetros totales, 128 expertos con enrutado top-4 y 131.072 tokens de ventana nativa. No se proporcionan en la información disponible datos sobre el corpus de entrenamiento, número de tokens vistos, composición del dataset ni si hubo fases de RLHF o DPO; el paquete es únicamente un artefacto de cuantización e inferencia.

Sobre ese modelo, el autor construye un motor de inferencia bare-metal en C++20 para la arquitectura Tenstorrent Blackhole. Aspectos técnicos destacables: decodificación especulativa con un drafter DFlash de 8 capas entrenado sobre 5 taps del modelo objetivo y muestreo de rechazo tipo Leviathan ejecutado en dispositivo (sin tráfico de logits por PCIe), con `adaptive_k` y bypass automático a autoregresivo cuando el batch es mayor o igual que 4 y el contexto supera 2K; prefill con 3-TRISC y multicast 2D `64×64` en trozos, reutilización de Q en dos contextos y triple emisión de `SFPLOADMACRO` para una FlashAttention Remez de 19 bits; y decodificación MoE con un único BRISC solapando 120 núcleos, con 502 GB/s por chip efectivos en `down_proj`. También se menciona gestión DVFS certificada por PSU (1.050 MHz en prefill, 1.350/1.300 MHz en decode) y telemetría de potencia `INA228` con cero picos por encima de 1.600 W y temperatura máxima de ASIC de 63,5 °C.

## Capacidades

- Generación de texto y conversación multi-turno con renderizado y parseo fiel al formato Harmony de OpenAI.
- Razonamiento explícito con `reasoning_effort` configurable en `low`, `medium` y `high` (etiquetas think del formato Harmony gestionadas por el parser).
- Tool calling y function calling con streaming de llamadas a herramientas y aislamiento de comentarios que no son de herramienta.
- Salidas estructuradas: enmascarado de tokens permitidos en L1 en dispositivo para `json_schema` según Draft-2020-12.
- Decodificación especulativa DFlash-BFP8 con verificación y muestreo de rechazo en dispositivo.
- Prefix caching con copia en escritura (hasta 256 instantáneas) y tasas de acierto declaradas del 92 % al 99 % en cargas agénticas.
- Servicio concurrente de hasta 8 usuarios sobre una caché KV paginada de 1M tokens.
- Compatibilidad de API con OpenAI mediante los endpoints `/v1/chat/completions`, `/v1/completions`, `/v1/responses`, `/v1/models`, `/tokenize`, `/health` y `/metrics`.
- Capacidades de visión y audio: no disponibles.

## Casos de uso

- **Servicio de chat compatible con OpenAI en un QuietBox 2**: el bundle arranca un servidor HTTP en el puerto 20000 con los endpoints de chat, completions y responses, lo que permite sustituir `api.openai.com` por `http://127.0.0.1:20000` en clientes existentes sin reescribir integraciones.
- **Agentes con contexto largo en bucle multi-paso**: la caché KV de 1M tokens con prefix caching CoW y tasas de acierto del 92-99 % está especificadamente pensada para conversaciones agénticas donde el prefijo (prompt de sistema y herramientas) se reutiliza entre pasos.
- **Generación de JSON estricto en pipelines**: el enmascarado de tokens en L1 sobre el vocabulario permite forzar esquemas JSON Draft-2020-12 en dispositivo, útil para extracción estructurada de datos y valijación de salidas antes de insertar en bases de datos o APIs.
- **Atención al cliente con 8 usuarios concurrentes**: con 331 t/s en batch 1 a 1K y 534 t/s en batch 8 a 8K, el motor cubre cargas pequeñas y concurrentes en un único servidor local sin depender de la nube.
- **Razonamiento con esfuerzo configurable en entornos de alta sensibilidad**: `reasoning_effort` en tres niveles permite al operador reducir latencia en tareas simples y activar razonamiento extenso en tareas complejas dentro del mismo despliegue.
- **Evaluación y benchmarking de hardware Tenstorrent**: el bundle incluye telemetría de potencia, DVFS certificado y fuentes inspeccionables, lo que lo hace útil para caracterizar a 1 kHz el rendimiento del Blackhole con workloads reproducibles.
- **Docencia y auditoría de implementaciones**: el árbol C++20 con firmware RISC-V, microkernels SFPU, parser Harmony y servidor HTTP en `extra_code/` del commit `16774475` permite estudiar una pila de inferencia completa y sin capas propietarias opacas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible (no hay cifras de MMLU, HumanEval, GSM8K ni similares). Las únicas métricas proporcionadas son de servicio:

| Métrica | Valor |
|---|---|
| Throughput decode, batch 8, 8K contexto | 534 t/s |
| Throughput decode, batch 1, 1K contexto | 331 t/s |
| Throughput decode, 8K contexto | 290 t/s |
| TTFT a 128K contexto | 14,1 s |
| Contexto nativo | 131.072 tokens |
| KV paged máximo | 1.048.576 tokens |
| Frecuencia prefill | 1.050 MHz |
| Frecuencia decode | 1.350 MHz (B=1), 1.300 MHz (B>=2 o M>=4) |
| Pico de temperatura ASIC | 63,5 °C (64,5 °C en SPEED-Bench a 20 Hz) |
| Throttling por potencia de placa | 0 ms en 7 de 7 cargas certificadas a 1 kHz |

## Requisitos de hardware

- Hardware obligatorio: Tenstorrent QuietBox 2 con `2× Blackhole p300c` (4 chips, 480 núcleos Tensix, 128 GiB de GDDR6) y KMD `>= 2.11.0`. No se contempla ejecución en GPU NVIDIA, AMD ni en CPU.
- VRAM estimada: no aplica GPU; el modelo y la caché KV viven en los 128 GiB de GDDR6 del QuietBox 2, con 26,67 / 31,00 GiB por chip dedicados a KV en el caso por defecto.
- Memoria del drafter: 326 MiB por chip para el DFlash-BFP8 co-residente.
- Tamaño del repositorio: 87,4 GB, incluyendo los pesos pre-cuantizados y el árbol de código fuente.
- Cabe en GPU de consumo: no; el despliegue depende de aceleradores Tenstorrent Blackhole.
- Opciones de despliegue: `tt-model-manager` v6 (`tt-model pull`, `tt-model serve`, `tt-model stop`) o lanzamiento directo con `./run.sh --host 0.0.0.0 --port 20000 --users 8`. No hay soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 14,1 s de TTFT a 128K; 534 t/s en batch 8 a 8K; flags opcionales `--no-spec`, `--kv-fmt v_bfp4` y `--port`.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| `openai/gpt-oss-120b` (base) | 117B, MoE 128 expertos top-4, 36 capas | 131.072 | Apache 2.0 | Pesos abiertos en Hugging Face |
| `moconnor/gpt-oss-120b-qb2-regen` | Mismo base cuantizado a MXFP4 + drafter DFlash 8 capas | 131.072 nativos, 1M en KV paged | Apache 2.0 | Bundle v6 para Tenstorrent QuietBox 2, 87,4 GB |
| `z-lab/gpt-oss-120b-DFlash` | Drafter especulativo de 8 capas | no disponible | no disponible | Pesos del drafter en Hugging Face |

Diferencias relevantes frente al base: el paquete `qb2-regen` no mejora el modelo, sino que añade un runtime específico de hardware, decodificación especulativa y un servidor compatible con OpenAI; a cambio, pierde portabilidad y queda atado a Blackhole QuietBox 2 con KMD `>= 2.11.0`. No se dispone de resultados de calidad comparables para dirimir si la cuantización MXFP4 o la decodificación especulativa introducen degradación medible.

## Limitaciones y advertencias

- Hardware exclusivo: solo funciona en Tenstorrent QuietBox 2 (`2× p300c`, 4 chips) con KMD `>= 2.11.0`; no es desplegable en GPU convencional ni en CPU.
- Licencia Apache 2.0 del paquete y del modelo base; no obstante, se deben respetar también las licencias de terceros vendoreadas (`yyjson` v0.10.0, `llhttp` v9.2.1, `utf8proc` v2.9.0, MIT) según `THIRD_PARTY_LICENSES.md`.
- Idioma: la información del repositorio no declara idiomas soportados, por lo que no hay evidencia publicada sobre calidad en castellano.
- Riesgo de alucinación: no se han publicado evaluaciones de calidad ni de seguridad en la información disponible; no hay datos que cuantifiquen la degradación introducida por MXFP4 o por el drafter especulativo.
- El rendimiento declarado (534 t/s, TTFT de 14,1 s) corresponde a cargas y configuraciones concretas; el propio autor indica bypass automático a autoregresivo en `B>=4, ctx>2K`, lo que implica cambios de comportamiento según el patrón de tráfico.
- Las cifras de DVFS y potencia están certificadas para los 7 workloads declarados a 1 kHz; fuera de esos patrones no hay garantía de ausencia de throttling.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta y se creó el 24 de diciembre de 2026: es un artefacto muy reciente sin validación comunitaria.
- La ejecución requiere revisar los checksums (`SHA256SUMS`) y confiar en los binarios precompilados `runtime/tt-lab` y `runtime/lib*.so*` si no se recompila desde `make.py`.

## Enlaces

- Hugging Face del modelo: https://huggingface.co/moconnor/gpt-oss-120b-qb2-regen
- Modelo base: https://huggingface.co/openai/gpt-oss-120b
- Drafter especulativo DFlash: https://huggingface.co/z-lab/gpt-oss-120b-DFlash
- Herramienta de empaquetado: https://github.com/tenstorrent/tt-model-manager
- Código fuente incluido en el bundle: `extra_code/gpt_oss_120b_qb2_regen/` (commit `16774475`)
