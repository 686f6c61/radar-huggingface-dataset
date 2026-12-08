# LTM-Lab/Qwen4-35B-A3B-FP8-MemoryV20-v5

## Resumen

Qwen4-35B-A3B-FP8-MemoryV20-v5 es un derivado del modelo multimodal Qwen4-35B-A3B de Alibaba, publicado por LTM-Lab, que incorpora una arquitectura de memoria a largo plazo denominada MemoryV20-v5. El modelo mantiene el backbone original de Qwen4 (híbrido Gated-DeltaNet con atención QSA comprimida, MoE de 256 expertos en FP8 y visión multimodal nativa) y le añade dos canales de memoria paramétrica de rango completo en FP16 (16 MiB) más un canal de archivo persistente en SQLite. El objetivo es resolver el problema de retención de información en contextos ultra-largos sin necesidad de reinyectar todo el histórico en el prompt.

La propuesta diferencial es la eficiencia: el modelo evalúa ventanas de hasta 262K tokens con un único pase (Loop-1) y consigue una media del 56,05% en el agregado de cuatro benchmarks de contexto largo (36K–262K), superando a generaciones anteriores de la propia familia Inkling2 V20. Además, integra aceleración nativa mediante CUDA Graphs en SGLang para decode y prefill, alcanzando 143,5–144,3 tok/s en decode, prácticamente idéntico al Qwen4 base sin memoria.

El modelo tiene 57.405.914.202 parámetros totales según safetensors, aunque el nombre comercial indica 35B-A3B (aproximadamente 3B activos por token en el MoE). El repositorio ocupa 62,5 GB y se distribuye bajo licencia Apache 2.0. Está pensado para aplicaciones de agentes con memoria persistente, asistentes conversacionales de largo recorrido y análisis de documentos extensos con recuperación de información.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Híbrida Gated-DeltaNet + QSA comprimida + MoE de 256 expertos (FP8) + memoria paramétrica V20 dual-channel + visión multimodal nativa |
| Parametros totales | 57.405.914.202 (según safetensors) |
| Parametros activos | ~3B (nomenclatura A3B del modelo base) |
| Longitud de contexto | Hasta 262K tokens evaluados; prefill directo verificado con 235.389 tokens |
| Tipos de cuantizacion | FP8 (nativa en el MoE), BF16 (adaptadores LoRA fusionados), FP16 (memoria paramétrica) |
| Idiomas soportados | en, zh, ja, ko |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (con custom_code; requiere transformers con código remoto) |

## Arquitectura y entrenamiento

El modelo parte de Qwen4-35B-A3B-FP8, un transformer híbrido de 40 capas que combina Gated-DeltaNet (una variante de atención lineal con estado recurrente) con atención QSA comprimida, más una capa MoE de 256 expertos en FP8 que se ejecuta con `grouped_mm` nativo en GPU. Incluye además un embedding n-gram PLE de 20B parámetros (20,48 GB en FP8) que se descarga a CPU RAM para liberar VRAM, y un codificador visual multimodal nativo. Sobre esta base, LTM-Lab añade la arquitectura MemoryV20-v5: 16 MiB de memoria paramétrica FP16 de rango completo (canal directo) más un canal de archivo persistente en SQLite en disco.

El entrenamiento se realizó con 130 adaptadores LoRA BF16 sobre las capas QSA y GDN (14,25M parámetros en total), que posteriormente se fusionaron sin pérdida en solo 5 shards BF16, preservando bit a bit los 28 shards FP8 y n-gram. Los costes reportados son 4,65 s/step en la etapa 1.5 y 7,13 s/step en la etapa 2, con un pico de VRAM de 55,47 GiB frente a los 70,54 GiB de Inkling-2-Mini V20-v5. En el conjunto de validación multimodal y texto alcanza 87,50% de exact match y 90,62% de Contains. La innovación técnica principal es la decodificación con CUDA Graphs estáticos para decode/verify y prefill en SGLang, con solo 288 MiB de VRAM constante adicional y paridad de throughput con el modelo base.

## Capacidades

- Generación de texto multimodal: acepta imagen y texto como entrada (pipeline image-text-to-text) y produce texto.
- Razonamiento de largo alcance con memoria persistente: retiene información entre sesiones mediante los canales paramétrico y de archivo.
- Recuperación en contextos ultra-largos: needle-in-a-haystack verificado con 4/4 aciertos sobre 235.389 tokens y sobre un stream de 250K tokens con solo 16.299 tokens de prompt (14,4× de ahorro).
- Procesamiento de imágenes con zoom por región 2D y consumo visual nativo.
- Capacidades multilingües en inglés, chino, japonés y coreano.
- Soporte de tool calling y function calling heredado del modelo base Qwen4 (no detallado explícitamente en la model card).
- Modo de razonamiento multi-paso y agentes con estado persistente en SQLite.
- Salida de hasta 128K tokens (`max_tokens=131072`) verificada a 144–148 tok/s.

## Casos de uso

- Asistentes conversacionales de largo recorrido: el canal de memoria persistente en SQLite permite mantener el histórico entre sesiones sin reinyectar todo el contexto, reduciendo el coste de prompt en escenarios de atención al cliente multi-turno.
- Análisis de documentación extensa: con contexto de hasta 262K tokens y prefill verificado a 235K, puede procesar contratos, informes anuales o expedientes completos en un solo pase.
- Agentes autónomos con memoria de tareas: la memoria paramétrica de 16 MiB y el archivo en disco permiten recordar preferencias, decisiones y resultados de pasos anteriores en flujos multi-paso.
- Recuperación aumentada sobre streams de eventos: el caso verificado de 250K tokens con 220 eventos y 14,4× de ahorro de prompt encaja en monitorización de logs, alertas o historiales de incidencias.
- Asistentes personales con memoria de usuario: PersonaMem-32K alcanza 64,81% en modo pure-latent usando solo 420 tokens de prompt, útil para personalización sin filtrar el histórico completo.
- Procesamiento multimodal con inspección de imágenes: ingestión de PNG y zoom por región 2D para tareas de documentación técnica, inspección visual o verificación de capturas.
- Despliegue en producción con SGLang: la integración con CUDA Graphs y el contenedor `lovewin10/sglang-v17:nightly-cu134-20261204-7432aea-v20-v5-qwen4-cudagraph` permiten servir el modelo con throughput de 143–144 tok/s y VRAM plana de 84,9/96,5 GiB.

## Benchmarks y rendimiento

| Benchmark (horizonte / n) | Qwen4 sin memoria | Inkling2 V20-v3 (4MiB, Loop-5) Hyb / Lat | Inkling2 V20-v4-MLA (32MiB, Loop-5) Hyb / Lat | Inkling2 V20-v5 (16MiB, Loop-3) Hyb / Lat | Qwen4 V20-v5 (16MiB, Loop-1) Hyb / Lat |
|---|---:|---:|---:|---:|---:|
| MemBench-40 (0–10K, n=40) | 27,50% | 85,00% / 47,50% | 85,00% / 40,00% | 85,00% / 40,00% | 85,00% / 37,50% |
| PersonaMem-32K (32K, n=54) | 48,15% | 75,93% / 55,56% | 57,41% / 42,59% | 66,67% / 46,30% | 62,96% / 64,81% |
| MemBench-32K+ (≥36K, n=200) | — | 73,00% / 38,50% | 64,00% / 35,00% | 72,00% / 40,00% | 72,50% / 39,00% |
| LoCoMo-32K+ (≥38K, n=385) | — | 72,73% / 11,17% | 62,34% / 8,31% | 68,05% / 10,13% | 77,14% / 15,06% |
| BEAM-100K (~120K, n=100) | — | 42,00% / 18,00% | 40,00% / 17,00% | 38,00% / 17,00% | 45,00% / 17,00% |
| BEAM-262K (~250K, n=88) | — | 30,68% / 17,05% | 26,14% / 13,64% | 29,55% / 14,77% | 29,55% / 12,50% |
| Media 4 benchmarks 36K–262K | — | 54,60% / 21,18% | 48,12% / 18,49% | 51,90% / 20,48% | 56,05% / 20,89% |
| Media global 6 benchmarks | — | 63,22% / 31,29% | 55,82% / 26,09% | 59,88% / 28,04% | 62,03% / 30,98% |

Métricas de rendimiento en serving:
- Decode sostenido con memoria V20 activa: 143,5–144,3 tok/s (13,2× frente a eager 10,9 tok/s; paridad con Qwen4 base sin V20 a 143,6–144,9 tok/s).
- Prefill con CUDA Graph: 20.011 tok/s a 7,9K tokens.
- VRAM plana: 84,9/96,5 GiB con 0 MiB de crecimiento en 3,5 horas y más de 3M de tokens evaluados.
- Prefill directo de 235.389 tokens: 24,94 s con 4/4 needle hits.

## Requisitos de hardware

- VRAM estimada: 84,9 GiB en régimen estable con memoria V20 activa sobre una RTX PRO 6000 Blackwell (96,5 GiB de VRAM total). El repo pesa 62,5 GB en safetensors.
- GPU recomendadas: RTX PRO 6000 Blackwell (verificada), H100 80GB o superior, A100 80GB probablemente insuficiente para el conjunto completo con memoria activa; se recomienda al menos 96 GiB para evitar offload agresivo.
- GPU de consumo: no cabe en RTX 4090 (24 GB) ni en RTX 5090 (32 GB) sin cuantización adicional y offload parcial; el embedding n-gram PLE de 20B ya se descarga a CPU RAM.
- Opciones de despliegue: SGLang mediante la imagen `lovewin10/sglang-v17:nightly-cu134-20261204-7432aea-v20-v5-qwen4-cudagraph` (recomendada, con CUDA Graphs nativos); transformers con `trust_remote_code=True` para uso en investigación. No se mencionan soportes de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: decode 143–148 tok/s; prefill 20.011 tok/s a 7,9K tokens; prefill directo de 235K en 24,94 s. Overhead de VRAM de los CUDA Graphs: 288 MiB constantes.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Memoria | Licencia | Rendimiento contexto largo (media 36K–262K) |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-FP8-MemoryV20-v5 | 57,4B totales / ~3B activos | 262K | 16 MiB paramétrica + archivo SQLite | Apache 2.0 | 56,05% híbrido / 20,89% latent |
| Inkling2 V20-v5 | no disponible | no disponible | 16 MiB, Loop-3 | no disponible | 51,90% híbrido / 20,48% latent |
| Inkling2 V20-v4-MLA | no disponible | no disponible | 32 MiB, Loop-5 | no disponible | 48,12% híbrido / 18,49% latent |
| Qwen4-35B-A3B (base sin memoria) | ~35B / ~3B activos | no disponible | ninguna | Apache 2.0 | no evaluado en benchmarks de contexto largo |

No se dispone de datos de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información proporcionada para comparar con modelos de propósito general.

## Limitaciones y advertencias

- Idiomas limitados a en, zh, ja y ko; el castellano no está declarado como idioma soportado, por lo que el rendimiento en español no está verificado.
- El modelo requiere `custom_code` y `trust_remote_code=True`; no es un checkpoint estándar de transformers y aumenta la superficie de ataque en entornos de producción.
- La memoria persistente en SQLite almacena historiales en disco: riesgo de fuga de datos sensibles si no se cifra o aísla adecuadamente.
- La model card reporta verificación de "zero plaintext leakage" en el tensor de memoria, pero esta comprobación la realiza el propio autor y no un tercero independiente.
- Rendimiento en BEAM-262K limitado: 29,55% híbrido y 12,50% pure-latent, lo que indica degradación notable a horizontes de 250K.
- El modo pure-latent rinde sistemáticamente peor que el híbrido (20,89% frente a 56,05% de media), por lo que el uso sin el canal de archivo no es recomendable para tareas de recuperación.
- Sesgos conocidos: no documentados específicamente en la model card; hereda los del Qwen4 base.
- Riesgo de alucinación: no cuantificado en la información disponible; los benchmarks de needle-in-a-haystack no miden fidelidad factual general.
- Licencia Apache 2.0 permite uso comercial, pero conviene revisar las condiciones del modelo base Qwen4 y de la imagen SGLang utilizada.
- Requiere hardware de gama alta (≥96 GiB de VRAM) para el régimen verificado; el despliegue en GPUs de consumo no está soportado sin cuantización adicional.

## Enlaces

- Hugging Face: https://huggingface.co/LTM-Lab/Qwen4-35B-A3B-FP8-MemoryV20-v5
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Modelo base cuantizado: https://huggingface.co/Qwen/Qwen4-35B-A3B-FP8
- Imagen SGLang recomendada: `lovewin10/sglang-v17:nightly-cu134-20261204-7432aea-v20-v5-qwen4-cudagraph` (referenciada en la model card, no se proporciona URL directa)
- No se han encontrado en la información proporcionada enlaces a papers, blogs, repositorios o demos adicionales.
