# Elouderb/Qwen4-35B-A3B-SubBit-Lattice-24D

## Resumen

Elouderb/Qwen4-35B-A3B-SubBit-Lattice-24D es un conjunto de checkpoints cuantizados de forma extremadamente agresiva del modelo Qwen4-35B-A3B, un transformer de tipo Mixture-of-Experts (MoE) con 34.000 millones de parámetros no-embedding, 40 capas principales y 256 expertos enrutados por capa. Lo produce el autor independiente Ethan Louderback (Elouderb) mediante cuantización sub-bit basada en retículos algebraicos de 24 dimensiones (Leech-24 y códigos de Golay), con técnicas adicionales de reescalado que preserva la varianza y ajuste discreto de pesos (PV-tuning).

El problema que resuelve es la inferencia de un modelo MoE de 35.000 millones de parámetros en una única GPU de consumo de 12 GB (RTX 3060), comprimiendo los pesos a 0,93-1,27 bits por peso (BPW), es decir, entre 3,96 GB y 5,40 GB empaquetados en bits, frente a los ~38 GB de una cuantización 8-bit. El repositorio incluye checkpoints base y deltas de recuperación que reducen la perplejidad perdida por la cuantización extrema.

Es relevante ahora porque demuestra que es viable llevar modelos MoE grandes a formatos sub-1-bit con calidad de perplejidad razonable (13,36 de PPL en WikiText-2 para el checkpoint de 0,93 BPW) y porque el proyecto se publica con paper en Zenodo, repositorio reproducible y licencia Apache 2.0, aunque el ecosistema de carga es completamente propio (no estándar).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE), 40 capas principales, 256 expertos enrutados por capa |
| Parametros totales | ~34.000 millones (parámetros no-embedding) |
| Parametros activos | 3.000 millones (denominación A3B), dato no detallado en la información proporcionada |
| Longitud de contexto | no disponible (evaluaciones con n_ctx=512) |
| Tipos de cuantizacion | Sub-bit 24D por retículos: Leech-24 ($\Lambda_{24}$) a 0,9313 BPW; Golay2 a 1,1803 BPW; Golay3 en top-48 expertos a 1,2715 BPW |
| Idiomas soportados | no disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | PyTorch `.pt` propietario (índices en int32 sin empaquetar en disco); requiere GGUF base `unsloth/Qwen4-35B-A3B-GGUF:UD-Q8_K_XL` para embeddings, `lm_head` y tabla PLE |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE con 40 capas principales y 256 expertos enrutados por capa, con 34.000 millones de parámetros no-embedding. Sobre él, el autor aplica una cuantización sub-bit referida en el paper como "Sub-Bit and Near-1-Bit Quantization of 35B Mixture-of-Experts Language Models on a Single Consumer GPU via 24-Dimensional Algebraic Lattices, Variance-Preserving Rescaling, and Trust-Region Discrete PV-Tuning". La idea central es asignar a cada grupo de pesos un índice dentro de un retículo algebraico de 24 dimensiones (Leech-24 o códigos de Golay de dos o tres etapas), usando índices de 18 bits (Leech) o 24 bits (Golay2) almacenados en tensores `int32` en disco.

Los checkpoints base se generan sin retropropagación ("zero-backprop") con reescalado VP-Gamma que preserva la varianza. Encima se aplican deltas de recuperación entrenados con ajuste end-to-end de divergencia KL en 40 pasos y ajuste discreto SD-PV (Trust-Region Discrete PV-Tuning): 418.653 flips exactos en el retículo Leech-24 para el checkpoint de 0,93 BPW, y 936.852 flips más la actualización de los 48 expertos enrutados más "calientes" por capa (18,75 %) a Golay3 de tres etapas para el checkpoint de 1,27 BPW. Todo el proceso se realizó en una sola NVIDIA RTX 3060 de 12 GB. La evaluación se hace con perplejidad sobre WikiText-2 Test (16 chunks, 4.096 tokens) y transcripciones greedy deterministas.

## Capacidades

- Generación de texto autorregresiva en modo greedy determinista (temp=0, repeat_penalty=1.0) sin bucles en el checkpoint de 1,18 BPW (5/5 prompts en la comparativa) y en el de 1,27 BPW.
- Aritmética LaTeX multi-paso exacta (declarada en el checkpoint Hot-48 Golay3 de 1,27 BPW).
- Explicaciones de tablas hash con notación O(1).
- Generación de código Python, incluida `binary_search` limpia, en el checkpoint de 1,27 BPW.
- Recuerdo histórico verbatim (ejemplo de Apollo 11) bajo decodificación greedy en el checkpoint de 1,27 BPW.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Inferencia local de un MoE de 35B en GPU de 12 GB: el checkpoint de 1,27 BPW ocupa 5,40 GB empaquetado y, junto con el GGUF base solo para embeddings y `lm_head`, permite ejecutar el modelo en una RTX 3060 con el puente propio hacia `llama.cpp`.
- Evaluación de investigación en cuantización extrema: el ledger `qwen4_35b_rd_curve.json` y los scripts de `eval_qwen4_subbit.py` permiten reproducir curvas tasa-distorsión y compara PPL frente a `UD-Q8_K_XL` (~8,94 BPW) y `Strata Compact` (~3,53 BPW) en los mismos 16 chunks de WikiText-2 sin fuga de test.
- Generación de código Python en entornos restringidos de memoria: el checkpoint Hot-48 Golay3 produce código funcional (`binary_search` citado en la model card) con un presupuesto de 1,27 BPW, útil para prototipado en portátiles o equipos con poca VRAM.
- Aritmética simbólica y explicaciones técnicas: el modo greedy del checkpoint de 1,27 BPW mantiene aritmética LaTeX multi-paso y explicaciones de estructuras de datos de coste constante, aprovechable en asistentes educativos locales.
- Recuerdo de hechos históricos en modo determinista: la reproducción verbatim de Apolo 11 en greedy es un caso de prueba controlable para sistemas de respuesta factual donde se exige reproducibilidad byte a byte.
- Experimentos de ajuste de precisión de expertos: la arquitectura de actualizar solo los 48 expertos "calientes" a Golay3 sirve de plantilla para optimizar asignación de bits por experto en otros MoE (por ejemplo, familias Mixtral o DeepSeek).
- Benchmarking de metodologías de cuantización sin GPU de gran capacidad: el pipeline completo está diseñado para ejecutarse con menos de 4 GB de VRAM en modo paridad PyTorch, lo que lo hace viable en una única GPU de consumo para validar nuevas propuestas de retículos.

## Benchmarks y rendimiento

Resultados reportados por el autor sobre 16 chunks de WikiText-2 Test (n_ctx=512, 4.096 tokens):

| Checkpoint | BPW | Tamaño empaquetado | PPL 8-ch | PPL 16-ch |
|---|---:|---:|---:|---:|
| `UD-Q8_K_XL` (referencia base, ~38,0 GB) | ~8,94 | ~38,0 GB | 7,27 | 8,07 |
| `Strata Compact` (referencia) | ~3,53 | ~15,0 GB | 7,71 | 8,62 |
| Qwen4-35B-A3B + 1,27 BPW (Hot-48 Golay3) | 1,2715 | 5,40 GB | 9,13 | 10,31 |
| Qwen4-35B-A3B + 1,18 BPW (All-Golay2) | 1,1803 | 5,02 GB | 10,13 | 11,21 |
| Qwen4-35B-A3B + 0,93 BPW (All-Leech) | 0,9313 | 3,96 GB | 12,01 | 13,36 |

Base sin recuperación (referencia interna del autor): All-Golay2 base 1,1788 BPW con PPL 16,36 / 18,72; All-Leech base 0,9298 BPW con PPL 24,66 / 28,70. No hay resultados de MMLU, HumanEval, GSM8K ni otros benchmarks publicados en la información disponible.

## Requisitos de hardware

- VRAM estimada: entre 4 GB y 6 GB para el modelo cuantizado en bit-packed, más el GGUF base mapeado en memoria para embeddings, `lm_head` y tabla PLE. El autor indica que el modo paridad PyTorch corre con menos de 4 GB de VRAM pico.
- GPU recomendadas: el proyecto se validó en una NVIDIA RTX 3060 de 12 GB. La carga del GGUF base en memoria requiere espacio adicional, por lo que GPU de 12-16 GB son el punto de entrada práctico.
- GPU de consumo compatibles: RTX 3060 12 GB (probada por el autor); teóricamente RTX 3060 Ti, 3080 12 GB, 4070 12 GB, 4080, 4090 (no verificadas en la información proporcionada).
- Opciones de despliegue: no existe soporte directo en vLLM, llama.cpp, Ollama o TGI para este formato. Se usa la librería propia `subbit-lattice-quant` (`experiments/qwen4_e2e_recover.py` y `experiments/eval_qwen4_subbit.py`) con un puente de streaming bit-exacto hacia `llama.cpp` y modo `--lazy-mode auto --moe-cache-mib 3500`.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo / variante | Parámetros | Contexto | PPL WikiText-2 (16-ch) | Licencia | Disponibilidad |
|---|---|---:|---:|---|---|
| Qwen4-35B-A3B + 1,27 BPW (este repo) | 34B MoE (3B activos) | no disponible | 10,31 | Apache 2.0 | Hugging Face, formato `.pt` propio |
| Qwen4-35B-A3B `UD-Q8_K_XL` | 34B MoE | no disponible | 8,07 | Apache 2.0 | GGUF estándar, 38 GB |
| Qwen4-35B-A3B `Strata Compact` | 34B MoE | no disponible | 8,62 | Apache 2.0 | GGUF, 15 GB |
| Qwen4-35B-A3B + 0,93 BPW (este repo) | 34B MoE | no disponible | 13,36 | Apache 2.0 | Hugging Face, formato `.pt` propio |

## Limitaciones y advertencias

- Formato propietario: no es GGUF ni safetensors de `AutoModelForCausalLM`. Requiere clonar `Elouderb/subbit-lattice-quant` y el GGUF base `unsloth/Qwen4-35B-A3B-GGUF:UD-Q8_K_XL` para funcionar. No puede cargarse con `transformers`, vLLM ni llama.cpp estándar sin el puente propio.
- Los `.pt` en disco ocupan más de lo indicado en "true bit-packed" porque los índices Leech de 18 bits y Golay2 de 24 bits se almacenan en `int32`: el repositorio pesa 17,2 GB frente a los 3,96-5,40 GB efectivos del modelo.
- La cuantización sub-1-bit aumenta notablemente la perplejidad: 13,36 vs. 8,07 del 8-bit (+65 % en el botón de 0,93 BPW) y 10,31 vs. 8,07 (+28 %) en el de 1,27 BPW. El checkpoint de 0,93 BPW no muestra extremo determinista "loop-free" en la model card; solo 1,18 y 1,27 BPW declaran generación greedy limpia.
- Las capacidades demostradas (aritmética LaTeX, Apollo 11, `binary_search`) son ejemplos cualitativos de la model card, no benchmarks estandarizados ni pruebas exhaustivas.
- Riesgo de alucinación: inherente a cualquier LLM de 35B MoE y probablemente exacerbado por la cuantización; la perplejidad superior implica mayor entropía y más deriva en contexto largo.
- Idiomas y sesgos: no se han publicado datos sobre idiomas soportados ni sobre evaluación de sesgos; la evaluación es únicamente en inglés (WikiText-2).
- Restricciones de licencia: Apache 2.0 para este checkpoint, pero el GGUF base de `unsloth/Qwen4-35B-A3B-GGUF` tiene su propia licencia que debe revisarse. La licencia Apache 2.0 de este repo no cubre el formato ni el código de la librería `subbit-lattice-quant`, que requiere revisar sus términos.
- Confianza en la fuente: el modelo tiene 0 descargas y 1 "like" en el momento de la consulta y fue creado el 2026-12-31. Los resultados reclamados no han sido replicados de forma independiente.
- El paper del autor está en Zenodo y lleva DOI 10.5281/zenodo.25819128; no se ha verificado revisión por pares independiente.
- La etiqueta de pipeline de Hugging Face aparece como "no disponible" y el tamaño de contexto no se ha especificado; todas las evaluaciones se hicieron con n_ctx=512.

## Enlaces

- Hugging Face: https://huggingface.co/Elouderb/Qwen4-35B-A3B-SubBit-Lattice-24D
- Paper (Zenodo): https://doi.org/10.5281/zenodo.25819128 (10.5281/zenodo.25819128)
- Repositorio de código: https://github.com/Elouderb/subbit-lattice-quant
- ORCID del autor: https://orcid.org/0009-0003-2902-7856
- Modelo base: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
