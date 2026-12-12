# batteryphil/VAULT-v3-1.5B

## Resumen

VAULT v3-1.5B es un modelo de generación de texto en inglés y francés desarrollado por el usuario batteryphil, construido como un adaptador sobre el backbone congelado de Qwen2.5-1.5B-Instruct. Su propuesta no es mejorar la capacidad lingüística del modelo base, sino reempaquetarlo para inferencia en CPU y en entornos *freestanding* de x86_64 (`-ffreestanding -nostdlib`, sin libc ni heap), con un runtime propio en C99 y un formato de pesos binario plano denominado `VLT3`. La arquitectura sustituye la atención causal completa por atención de ventana deslizante por bloques (W=1024, ventana activa 2W=2048) combinada con tres mecanismos de memoria de coste O(1): un banco de *sinks* autoanclados, una memoria KV de segmentos coherentes y un gobernador de tokens (`CAAIGovernor`).

El modelo conserva los 28 capas, dimensión 1536, 12 cabezas de consulta y 2 de clave/valor, y SwiGLU de 8960 del backbone original, con 1.543.714.304 parámetros congelados y 1.544.903.681 totales al incluir el `SegmentScorer v2` (1,19 M de parámetros). El estado de inferencia se declara como arena fija de tamaño constante independiente de la longitud de contexto (310,4 MB en FP32 sobre CPU; aproximadamente 3,6 GiB en BF16 sobre GPU a 100K), sin `malloc`.

Es relevante ahora porque aborda un nicho poco cubierto: despliegue de un transformer de 1,5B en sistemas sin sistema operativo completo o con restricciones severas de memoria, con verificación de integridad de pesos en menos de 2 ms y paridad numérica entre la implementación de referencia en PyTorch y el runtime en C99 (diferencia máxima de logits de 3,6e-5 y 100 % de acuerdo en top-1). La licencia es dual AGPL-3.0 o comercial, lo que condiciona su uso en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer GQA estándar (RMSNorm, RoPE, SwiGLU) con atención de ventana deslizante por bloques (W=1024, activa 2W=2048) + auto-pinned sinks + SegmentScorer v2 + CAAIGovernor |
| Parametros totales | 1.544.903.681 (incluye SegmentScorer v2); 1.543.714.304 en el backbone congelado |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Ventana activa de 2048 tokens (W=1024, configurable hasta W=512); contexto arbitrario con estado O(1) |
| Tipos de cuantizacion | BF16 (maestro), Q8_0 (bloques de 32 pesos + escala fp16), Q4_0 híbrido (clipped-MSE Q4_0 + embeddings Q8_0, capas 0, 1, 26, 27 en q_proj/o_proj y todas las k_proj/v_proj) |
| Idiomas soportados | Inglés (en), francés (fr) |
| Licencia | Dual: AGPL-3.0 o comercial (`vault-dual-agpl-3.0-or-commercial`) |
| Formato de pesos | Binario plano `VLT3` (BF16, Q8_0, Q4_0 híbrido); tokenizer `VTOK`; también `.pt` para el scorer y pesos archivados |

## Arquitectura y entrenamiento

El backbone es Qwen2.5-1.5B-Instruct, mantenido congelado: 28 capas, dimensión de modelo 1536, 12 cabezas de consulta y 2 de clave/valor con dimensión de cabeza 128, y FFN SwiGLU de 8960. Sobre él se aplican tres mecanismos con memoria O(1) compartidos de forma idéntica entre la implementación de referencia en PyTorch (`src/vault_v3_model.py`) y el runtime freestanding en C99 (`runtime/vault3.c`). El primero es un banco de sinks autoanclados (`max_sink = 512`) que retiene BOS y el prompt de sistema ChatML a cualquier longitud de contexto sin deriva de RoPE. El segundo es una memoria KV de segmentos coherentes (`seg_budget = 1024`, `seg_min = 16`, `seg_max = 48`) gestionada por un MLP de dos capas, `SegmentScorer v2` (1,19 M de parámetros), que lee las capas 8, 16 y 24 con habituación de características APL causal (λ = 0,985), detección de cortes estructurales en tres niveles (`.?!\n;`, delimitadores JSON/pipe/TSV y comas CSV), cuarentena de suplantación de autoridad y resonancia de shingles FNV-1a de dos niveles con inhibición divisiva APL. El tercero es el `CAAIGovernor`, que impone tokens de salida prohibidos antes del muestreo, cubriendo divisiones BPE, homoglifos, texto invertido, codificaciones Base64/Base64URL en cuatro fases y Hex en dos fases.

No se detalla en la información disponible el volumen de tokens de entrenamiento ni la composición del dataset para el adaptador. El `SegmentScorer v2` sí se presenta como entrenado (sus tensores se distribuyen en `vault_params/vault_v3_seg_scorer.pt` y se combinan con Qwen2.5-1.5B-Instruct mediante `tools/export_vlt3.py`). Se menciona también una memoria asociativa archivada, Co-Prime Kenyon Cell (PyTorch + C99 freestanding + pesos de Stage-A), conservada para reutilización futura pero no activa en esta versión. La innovación técnica destacable es el runtime: C99 freestanding con marcos de pila inferiores a 2 KB, cero símbolos externos, uso de AVX2/FMA, `mmap` del archivo de pesos, validación de cabecera, directorio, límites y alineación de tensores, y escaneo del 100 % de los pesos y escalas F32, BF16, Q8_0 y Q4_0 en busca de NaN/Inf en menos de 2 ms, con verificación CRC32 opcional.

## Capacidades

- Generación de texto conversacional en inglés y francés sobre el tokenizer ChatML byte-level BPE de Qwen2.5 (151.665 tokens) con normalización UAX #15 NFC y arena dinámica para secuencias de más de 32 KB.
- Razonamiento y conocimiento general heredados del backbone Qwen2.5-1.5B-Instruct, sin ajuste fino adicional documentado sobre las capacidades lingüísticas.
- Memoria de contexto de largo alcance mediante ventana deslizante por bloques más sinks anclados y memoria de segmentos, manteniendo estado O(1) independiente de la longitud de contexto.
- Gestión de prompts de sistema ChatML con anclaje automático (`n_pin ≤ 512`) y neutralización de delimitadores `<|im_start|>system` no confiables mediante `allow_special = 0`.
- Control de salida mediante `CAAIGovernor`: bloqueo de tokens prohibidos antes del muestreo, incluyendo variantes ofuscadas por BPE, homoglifos, inversión y codificaciones Base64/Base64URL y Hex.
- Inferencia determinista y verificable: paridad numérica entre PyTorch y C99 con diferencia máxima de logits de 3,6e-5 y 100 % de coincidencia en top-1.
- Ejecución en CPU y en entornos freestanding x86_64 sin libc ni heap, con arenas estáticas proporcionadas por el llamador.
- No se documenta soporte de tool calling, function calling, agentes multi-paso, visión, audio ni modo de razonamiento extendido (etiquetas think) en la información disponible.

## Casos de uso

- Inferencia en sistemas embebidos x86_64 sin sistema operativo completo: el runtime freestanding (`-ffreestanding -nostdlib`, cero símbolos externos, marcos de pila inferiores a 2 KB) permite ejecutar el modelo en firmware o entornos bare-metal donde no hay libc ni asignador de memoria, usando arenas estáticas suministradas por el llamador.
- Despliegue en servidores CPU sin GPU: con los pesos Q8_0 (1.649,4 MB) o Q4_0 híbrido (1.014,8 MB) y el runtime `vault3_host`, se puede servir generación de texto en máquinas sin acelerador, con paralelismo por hilos configurable (`--threads`).
- Asistentes conversacionales con contexto largo y memoria acotada: los sinks anclados y la memoria de segmentos mantienen el prompt de sistema y los segmentos relevantes con estado O(1), lo que resulta adecuado para diálogos multi-turno donde el coste de memoria no debe crecer con la longitud de la conversación.
- Aplicaciones con requisitos de integridad y arranque rápido: la validación de cabecera, directorio, límites y alineación, junto con el escaneo de NaN/Inf en menos de 2 ms y la verificación CRC32 opcional, encaja en pipelines que necesitan rechazar pesos corruptos antes de servir tráfico.
- Moderación y filtrado de salidas sensibles: el `CAAIGovernor` impone listas de tokens prohibidos antes del muestreo, incluyendo variantes ofuscadas, útil en entornos donde se debe garantizar que ciertas cadenas no se emitan.
- Evaluación y auditoría de modelos: la paridad documentada entre la referencia PyTorch y el runtime C99 (diferencia máxima de logits de 3,6e-5) permite usar el modelo en pruebas de reproducibilidad numérica y comparación de implementaciones.
- Prototipado en francés e inglés: al estar entrenado y orientado a esos dos idiomas, sirve para asistentes o generadores de contenido bilingües de dominio acotado, con prompts de sistema ChatML.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card menciona un directorio `benchmarks/` con resultados en JSON y arneses de evaluación, y una invocación `--bench 64` que produce un benchmark de throughput y RSS, pero no se incluyen cifras concretas de MMLU, HumanEval, GSM8K ni de latencia o tokens por segundo en el material proporcionado.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma directa; como referencia de tamaño de pesos, BF16 ocupa 3.096,5 MB, Q8_0 1.649,4 MB y Q4_0 híbrido 1.014,8 MB. El estado de inferencia se declara como arena fija de 310,4 MB en FP32 sobre CPU y de aproximadamente 3,6 GiB en BF16 sobre GPU a 100K de contexto.
- GPU recomendadas: no se especifican modelos concretos (A100, H100, RTX 4090 u otros) en la información disponible.
- Compatibilidad con GPU de consumo: no confirmada; por tamaño de pesos, las variantes Q8_0 y Q4_0 cabrían en GPUs de consumo con suficiente VRAM, pero el proyecto está orientado explícitamente a CPU y bare-metal y no se documenta un backend GPU.
- Opciones de despliegue: runtime propio `vault3_host` (POSIX CLI y benchmark) y biblioteca freestanding `vault3.c`/`vault3.h`; no se menciona soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; el repositorio incluye un modo `--bench` que reporta throughput y RSS en JSON, pero no se publican cifras en la información proporcionada.
- Requisitos de compilación: C99 con AVX2/FMA, `make -C runtime` verifica que los objetos escalar y AVX2 freestanding tengan cero símbolos no definidos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| VAULT v3-1.5B | 1.544.903.681 (1.543.714.304 en backbone) | Ventana activa 2048 (W=1024, configurable a 512); estado O(1) a cualquier longitud | Dual AGPL-3.0 o comercial | Hugging Face (batteryphil/VAULT-v3-1.5B) | Runtime C99 freestanding, formato VLT3, gobernador de tokens |
| Qwen2.5-1.5B-Instruct | 1.543.714.304 | 32.768 tokens (según la ficha pública del modelo base) | Apache 2.0 (según la ficha pública del modelo base) | Hugging Face (Qwen/Qwen2.5-1.5B-Instruct) | Modelo base; requiere framework (PyTorch, etc.) |
| VAULT v2.5 (versión previa del mismo autor) | 180M | No disponible | No disponible en la información | Hugging Face (según referencia de la model card) | Arquitectura personalizada con 981 tensores, FP32 Safetensors, sin runtime portátil |

La comparación con otras alternativas de la misma categoría (por ejemplo, otros modelos de 1,5B optimizados para CPU) no está disponible en la información proporcionada. Los datos de Qwen2.5-1.5B-Instruct se incluyen por ser el modelo base declarado y deben contrastarse con su ficha oficial.

## Limitaciones y advertencias

- Idiomas limitados a inglés y francés; no se documenta soporte de castellano ni de otros idiomas.
- Ventana de atención activa de 2048 tokens (W=1024); el contexto más allá se gestiona mediante memoria de segmentos y sinks, no mediante atención completa, lo que puede degradar la fidelidad en dependencias de largo alcance.
- Licencia dual AGPL-3.0 o comercial: el uso en productos propietarios o servicios en red requiere una licencia comercial; la AGPL impone obligaciones de liberación de código en despliegues accesibles por red.
- Riesgo de alucinación inherente al backbone Qwen2.5-1.5B-Instruct, sin datos publicados de evaluación específica del adaptador.
- No se documentan sesgos conocidos ni evaluaciones de seguridad del adaptador; los sesgos del backbone no se mitigan de forma explícita.
- El `CAAIGovernor` filtra tokens prohibidos, pero su cobertura se limita a las codificaciones y transformaciones enumeradas (BPE, homoglifos, inversión, Base64/Base64URL, Hex); no constituye una garantía general de seguridad.
- El proyecto está orientado a CPU y bare-metal x86_64; no se documenta backend GPU, por lo que el rendimiento en aceleradores no está caracterizado.
- El repositorio ocupa 17,3 GB e incluye pesos en varios formatos y artefactos archivados; conviene revisar qué archivos se descargan.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, y la fecha de creación indicada (2026-11-06) es posterior a la fecha habitual de referencia; conviene verificar la vigencia y el mantenimiento del repositorio antes de adoptarlo en producción.
- No se dispone de cifras de latencia, throughput ni benchmarks de calidad en la información proporcionada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/batteryphil/VAULT-v3-1.5B
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
- Especificación técnica completa: `docs/VAULT_v3_SPEC.md` (incluido en el repositorio)
- Runtime freestanding: `runtime/vault3.h`, `runtime/vault3.c`, `runtime/vault3_host.c`, `runtime/Makefile` (incluidos en el repositorio)
- Modelo de referencia en PyTorch: `src/vault_v3_model.py` (incluido en el repositorio)
- Herramientas de exportación y cuantización: `tools/export_vlt3.py` y lector/escritor `VLT3` (incluidos en el repositorio)
- Pesos del scorer: `vault_params/vault_v3_seg_scorer.pt` (incluido en el repositorio)
- Benchmarks y arneses de evaluación: `benchmarks/` (incluido en el repositorio)
- No se han encontrado en la información proporcionada enlaces a papers, blogs, repositorios externos ni demos adicionales.
