# moconnor/qwen3.8-27b-qb2-regen

## Resumen

`moconnor/qwen3.8-27b-qb2-regen` es un paquete de despliegue (bundle) para el modelo multimodal Qwen3.8-27B de Qwen, empaquetado como formato v6 de `tt-model-manager` para hardware Tenstorrent Blackhole QuietBox 2 (2× p300c, 4 chips). No es un modelo entrenado desde cero: el autor (moconnor) distribuye un motor de inferencia C++20 bare-metal (`qwen-tt`) con firmware RISC-V embebido para BRISC/TRISC/ERISC1, decodificación especulativa DFlash2 y servidor HTTP compatible con OpenAI, sin dependencias de Python, PyTorch, TT-Metal ni Docker en el host.

El repositorio pesa 0,4 GB y contiene únicamente el bundle (~11 MB), el árbol de código fuente inspeccionable en `extra_code/qwen38_regen/` y los binarios precompilados; los pesos cuantizados (20,6 GiB en formato BFP4/BFP8) se descargan por separado desde `moconnor/Qwen3.8-27B-QB2-ttq`. La relevancia de esta ficha radica en que documenta una alternativa de inferencia sobre aceleradores Tenstorrent con contexto de 262.144 tokens, hasta 16 usuarios concurrentes y decodificación especulativa, orientada a despliegues on-premise sin stack CUDA.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text) del modelo base Qwen3.8-27B, con capas Gated DeltaNet (GDN) y atención; motor de inferencia propio `qwen-tt` en C++20 |
| Parametros totales | 27B (según el nombre del modelo base Qwen/Qwen3.8-27B) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | 262.144 tokens (contexto y techo de salida por defecto) |
| Tipos de cuantizacion | BFP4 (`BFP4_B`, 4,5 bits/peso) y BFP8 (`BFP8_B`, 8,5 bits/peso), block floating point nativo de hardware; KV cache en BFP4; estado recurrente GDN en FP32 sin cuantizar |
| Idiomas soportados | No disponible |
| Licencia | apache-2.0 |
| Formato de pesos | Pesos pre-cuantizados en el repo hermano `moconnor/Qwen3.8-27B-QB2-ttq` (20,6 GiB); el bundle incluye binario `qwen-tt` y firmware embebido; no se indica safetensors ni GGUF en este repo |

## Arquitectura y entrenamiento

El repositorio no entrena un modelo nuevo: empaqueta el modelo base Qwen/Qwen3.8-27B (con la variante de decodificación especulativa incoai/Qwen3.8-27B-DFlash2 como segundo modelo base) dentro de un motor de inferencia bare-metal denominado `qwen-tt`, escrito en C++20 con firmware RISC-V para los núcleos BRISC, TRISC y ERISC1 de Tenstorrent Blackhole. El motor incluye microkernels SFPU, gestor de KV paginado unificado con copy-on-write para compartición de prefijos, caché de prefijos GDN+Conv en GDDR6 con 64 slots, decodificador especulativo DFlash2, overlay de visión sobre 480 núcleos, autómata PDA para JSON Schema y servidor HTTP compatible con OpenAI. Todo el código fuente (68 ficheros C++20, firmware, linker y SFPU) es inspeccionable en `extra_code/qwen38_regen/` en el commit `44f315c`.

La cuantización se realiza en punto flotante por bloques nativo de hardware (BFP4/BFP8) mediante redondeo al más cercano directamente desde los safetensors BF16 oficiales, sin QAT, sin dataset de calibración y sin AWQ/GPTQ/imatrix. En BFP4, 16 elementos comparten un exponente IEEE de 8 bits (0,5 bits/peso) más una mantisa de 4 bits signo-magnitud (1 bit de signo y 3 de magnitud), ocupando 144 bytes por tile de 16×16. Esta versión v8 introduce DVFS de prefill a 1.200 MHz en tarjetas P300 (1.350 MHz en decode, con throttle de emergencia ARC L1 `0x10`), lo que según el autor aporta un +13,2 % de throughput en B=8 (467,6 t/s, 507,2 en régimen estable) y reduce 5,39 s (-19,3 %) el TTFT a 128K (22,51 s), cumpliendo los límites de potencia de 1 kHz.

## Capacidades

- Generación de texto y razonamiento de largo contexto (hasta 262.144 tokens).
- Procesamiento multimodal image-text-to-text con overlay de visión de 480 núcleos (hasta 128 frames y 25 Mpx).
- Decodificación especulativa mediante DFlash2 para reducir latencia en generación.
- Tool calling y function calling con salida JSON Schema o XML en dispositivo.
- Servidor HTTP compatible con OpenAI en `http://127.0.0.1:20000` con hasta 16 usuarios concurrentes y batching dinámico por paso.
- Gestión de caché de prefijos GDN+Conv en GDDR6 con 64 slots y checkpoints en límites de turno final (~0,22 s de TTFT en caliente a 179K).
- Gestión automática de potencia en reposo mediante KMD puro (800 MHz a los 5 s, gate de Tensix a los 30 s, aparcado de PHY GDDR en firmware ≥ 19.17.10).
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Atención al cliente automatizada: el modelo puede sostener conversaciones multi-turno con hasta 262.144 tokens de contexto y 16 usuarios concurrentes, usando la caché de prefijos GDN+Conv para reutilizar el historial entre turnos y reducir el TTFT en sesiones largas.
- Análisis de documentos extensos: con contexto de 262K tokens y TTFT de 22,51 s a 128K, es adecuado para resumir, extraer y responder preguntas sobre contratos, informes o expedientes que no caben en ventanas de 32K o 128K.
- Procesamiento de imágenes en pipelines documentales: el overlay de visión de 480 núcleos admite hasta 128 frames o 25 Mpx por petición, lo que permite clasificar, extraer campos y describir lotes de imágenes o páginas escaneadas en una sola llamada.
- Agentes con tool calling en producción: la salida JSON Schema/XML en dispositivo y el servidor compatible con OpenAI permiten integrar el modelo en orquestadores de agentes que requieran llamadas a funciones estructuradas sin post-procesado en Python.
- Despliegue on-premise en hardware Tenstorrent: al no requerir Docker, Python, PyTorch ni TT-Metal en el host, encaja en entornos con QuietBox 2 (2× p300c, 4 chips) y KMD ≥ 2.11.0 donde no se quiere mantener stack CUDA.
- Generación de código asistida en IDE o CI: el modelo puede servir completions y revisiones de código a través del endpoint OpenAI, con batching dinámico para atender varios desarrolladores simultáneamente.
- Evaluación de modelos cuantizados: la cuantización BFP4/BFP8 sin calibración permite comparar frente a stacks GPU W4A16/AWQ/GPTQ/MXFP4/FP8 o GGUF en condiciones equivalentes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible (no hay MMLU, HumanEval, GSM8K ni similares). El autor sí publica métricas de rendimiento del motor de inferencia:

| Metrica | Valor |
|---|---|
| Throughput B=8 | 467,6 t/s (507,2 t/s en régimen estable) |
| TTFT a 128K | 22,51 s (-5,39 s, -19,3 % frente a la versión anterior) |
| TTFT en caliente a 179K | ~0,22 s con caché de prefijos |
| Arranque del servidor | ~28 s |
| Usuarios concurrentes | Hasta 16 |
| Pool KV activo | ~2,52M tokens paginados |
| Slots de caché de prefijos | 64 (GDDR6, GDN+Conv) |
| Frecuencias | Prefill 1.200 MHz, decode 1.350 MHz en P300 |

## Requisitos de hardware

- Hardware obligatorio: Tenstorrent Blackhole QuietBox 2 con 2× p300c (4 chips) y KMD ≥ 2.11.0. No se indica soporte para GPU NVIDIA, AMD ni CPU.
- Pesos: 20,6 GiB pre-cuantizados en BFP4/BFP8, descargados desde `moconnor/Qwen3.8-27B-QB2-ttq`; el bundle en sí ocupa ~11 MB (repo de 0,4 GB con código fuente).
- VRAM: no aplica en el sentido habitual; la memoria reside en GDDR6 de los chips Blackhole, con un pool KV activo de ~2,52M tokens y 64 slots de caché de prefijos.
- GPU consumer: no disponible; el despliegue está atado a hardware Tenstorrent.
- Opciones de despliegue: `tt-model-manager` v6 (`tt-model pull`, `tt-model serve`, `tt-model check`, `tt-model stop`); el servidor expone una API compatible con OpenAI en `127.0.0.1:20000` (enlace LAN opcional con `-- --host 0.0.0.0` usando `socat`). No se mencionan vLLM, llama.cpp, Ollama ni TGI como alternativas operativas para este bundle, aunque la etiqueta `vllm` aparece en los tags.
- Latencia y throughput: ver tabla de benchmarks (467,6 t/s en B=8, TTFT de 22,51 s a 128K, arranque ~28 s).

## Comparativa con modelos similares

No se dispone de datos de benchmarks del modelo base Qwen3.8-27B ni de sus competidores en la información proporcionada, por lo que la comparativa se limita a aspectos estructurales y de despliegue.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| `moconnor/qwen3.8-27b-qb2-regen` (este bundle) | 27B | 262.144 | apache-2.0 | Bundle v6 para Tenstorrent QuietBox 2 |
| Qwen/Qwen3.8-27B (modelo base) | 27B | No disponible | No disponible en esta ficha | Hugging Face |
| incoai/Qwen3.8-27B-DFlash2 (modelo base especulativo) | 27B | No disponible | No disponible en esta ficha | Hugging Face |
| moconnor/Qwen3.8-27B-QB2-ttq (pesos cuantizados) | 27B | No disponible | No disponible en esta ficha | Hugging Face, 20,6 GiB |

## Limitaciones y advertencias

- Dependencia total de hardware Tenstorrent Blackhole QuietBox 2 (2× p300c, 4 chips) y KMD ≥ 2.11.0; no es desplegable en GPU convencional ni en CPU.
- El repositorio no contiene los pesos: hay que descargarlos por separado desde `moconnor/Qwen3.8-27B-QB2-ttq` con `--with-weights`.
- La cuantización BFP4 (4,5 bits/peso) sin calibración ni QAT puede degradar la precisión frente a BF16 en tareas sensibles; no se publican evaluaciones de calidad que lo cuantifiquen.
- No se especifican los idiomas soportados ni sesgos conocidos del modelo base en la información disponible.
- Riesgo de alucinación inherente al modelo base Qwen3.8-27B: no se aportan datos de evaluación que lo acoten.
- El servidor escucha por defecto en `127.0.0.1`; exponerlo en LAN requiere `-- --host 0.0.0.0` y `socat`, con las implicaciones de seguridad correspondientes.
- La licencia apache-2.0 se declara en el bundle, pero no se detallan restricciones adicionales del modelo base Qwen3.8-27B en esta ficha.
- El proyecto tiene 0 descargas y 0 likes en el momento de la consulta, lo que sugiere un despliegue muy reciente o de nicho; conviene validar el binario con `SHA256SUMS` y `PROVENANCE.json` antes de usarlo en producción.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/moconnor/qwen3.8-27b-qb2-regen
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Modelo base especulativo: https://huggingface.co/incoai/Qwen3.8-27B-DFlash2
- Pesos cuantizados: https://huggingface.co/moconnor/Qwen3.8-27B-QB2-ttq
- Herramienta de despliegue: https://github.com/tenstorrent/tt-model-manager
- Código fuente en el repo: `extra_code/qwen38_regen/` (commit `44f315c`)
