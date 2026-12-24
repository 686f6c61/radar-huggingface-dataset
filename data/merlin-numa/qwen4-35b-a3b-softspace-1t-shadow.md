# merlin-numa/qwen4-35b-a3b-softspace-1t-shadow

## Resumen

`qwen4-35b-a3b-softspace-1t-shadow` es un ajuste fino (fine-tune) de pesos estáticos del modelo `Qwen/Qwen4-35B-A3B`, desarrollado por Merlin Numa (Aquarius Lab). Está orientado a ingeniería de software, flujos de trabajo en terminal Linux, tool calling estructurado y fiabilidad en agentes de contexto largo. El modelo conserva la arquitectura MoE del modelo base (35B de parámetros totales, 3B activos, según el propio identificador) y añade un adaptador LoRA entrenado sobre las 40 capas del transformer, luego fusionado en `bf16` en 33 shards de safetensors.

La innovación metodológica que declara el autor es el entrenamiento "pure-softspace exact 40-layer chain-rule backpropagation" en una única GPU de consumo de 8 GB, con actualizaciones calculadas mediante retropropagación analítica a través de todas las capas (30 capas Gated DeltaNet y 10 capas de atención GQA), el router MoE de 256 expertos y los expertos compartidos SwiGLU. Además, el repositorio incluye un "cartucho" JOLT de contexto `O(1)` declarado para hasta 1 billón de tokens, empaquetado en el directorio `softspace/`.

Es relevante ahora porque propone un caso extremo de eficiencia: ajustar un modelo MoE de 35B con solo 8 GB de VRAM y desplegarlo con contexto declarado de hasta 262.144 tokens o 1T mediante un mecanismo de caché de tamaño fijo (56,88 MiB). No obstante, todas las cifras de rendimiento provienen del propio autor y no de evaluaciones independientes, y el modelo no registra descargas ni likes en el momento de la ficha.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido MoE: 30 capas Gated DeltaNet (atención lineal) + 10 capas de atención GQA, PLE en capa 1, expertos compartidos SwiGLU y router MoE de 256 expertos |
| Parametros totales | 35B (según el identificador del modelo; no verificado) |
| Parametros activos | 3B (según el identificador del modelo; no verificado) |
| Longitud de contexto | Declarada: hasta 262.144 tokens y hasta 1 billón de tokens mediante el cartucho JOLT `O(1)`; la longitud nativa del modelo base no está disponible |
| Tipos de cuantizacion | Conversión declarada a FP8 y Q8_0 a partir de los pesos `bf16`; cuantización nativa no disponible |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | `safetensors` (33 shards en `bf16`), además de adaptador PEFT y cartucho `HWM1MLR2` en el directorio `softspace/` |

## Arquitectura y entrenamiento

El modelo parte de `Qwen/Qwen4-35B-A3B` y mantiene su estructura híbrida: 30 capas de atención lineal Gated DeltaNet, 10 capas de atención GQA, un componente PLE en la capa 1, expertos compartidos SwiGLU y un router MoE con 256 expertos. El ajuste afecta a 160 matrices repartidas en cuatro puntos de entrada por capa: `linear_attn.out_proj` / `self_attn.o_proj` (site 0), `mlp.shared_expert.down_proj` (site 1), `linear_attn.in_proj_qkv` / `self_attn.q_proj` (site 2) y `mlp.gate`, el router MoE (site 3). Cada actualización es un LoRA de rango 16 con `scale=1.5`, lo que suma 13.598.720 parámetros entrenados; tras el entrenamiento, todos los deltas se fusionan en `bf16` dentro de los 33 shards (`W_merged = bf16_rne(W_base + scale * (B @ A))`).

El entrenamiento declarado se realizó en tres rondas iterativas, con 292 pasos de AdamW en fp32 sobre 1.323 bins empaquetados de longitud máxima 512, con un pico de VRAM de 6.774 MiB y 0 MiB de swap. El currículo combina trayectorias multiturno sintéticas de 48 tareas de programación y terminal (etiquetas think), 360 trayectorias propias de herramientas, recuperación de errores y sistemas, y disciplina de formateo JSON en una sola línea. El autor afirma que no hubo contaminación con los conjuntos `datacurve/deep-swe` ni `harborframework/terminal-bench-2.1` (`split_leak_count == 0`). La retropropagación exacta de 40 capas se verificó con diferencias finitas (`< 1.11e-5`), con fuga entre secuencias de 0.000e+00 y crosstalk de subespacio de 1.74e-15. El autor también declara 54 teoremas verificados en Lean 4.37.1 y una prueba de rechazo ante manipulación en 128/128 casos para el cartucho 1-bit `HWM1MLR2`.

## Capacidades

- Generación de texto orientada a código en Python, JavaScript, Go, Rust y C, según el conjunto de evaluación propio del autor.
- Flujos de trabajo en terminal Linux, con recuperación de errores y disciplina de formato.
- Tool calling y function calling estructurado, con salida JSON compacta en una línea.
- Razonamiento de varios pasos y comportamiento de agente (tags de razonamiento con límite configurable en el modo thinking; el think cap declarado es 448).
- Modo thinking opcional; el autor reporta 95,83% frente a 83,33% en su evaluación de 24 tareas.
- Memoria de contexto largo mediante el cartucho JOLT `O(1)` declarado para hasta 262.144 tokens, con una prueba de recuperación de aguja ("needle recall") superada en 53.993 tokens.
- Soporte de imagen-texto según la etiqueta `image-text-to-text`; el autor no detalla esta capacidad en la model card.
- Compatibilidad declarada con vLLM, llama.cpp (con `convert_hf_to_gguf.py`), transformers y el servidor propio JOLT para GPU de consumo de 8 GB.

## Casos de uso

- Corrección de errores en repositorios multi-lenguaje: el modelo se evalúa en tareas de Python, JavaScript, Go, Rust y C; se usaría como agente que recibe un fallo y produce un parche, con el modo thinking activado para tareas complejas.
- Automatización de terminal Linux: gestiona comandos, interpreta salidas y aplica recuperación ante errores, lo que permite integrarlo en pipelines de operaciones que ejecutan scripts sobre entornos contenedorizados.
- Agentes de programación con tool calling: la salida JSON en una sola línea y el soporte de varias vueltas en `Pi 1.10.0` lo hacen apto para orquestadores de herramientas que esperan respuestas estructuradas sin reintentos ocultos.
- Revisión y formateo de código en CI: la disciplina de formato declarada y la paridad exacta en la fusión de pesos permiten fijar su comportamiento y usar una única pasada por turno para analizar diffs.
- Atención técnica con contexto muy largo: con el cartucho JOLT se puede alimentar el modelo con documentación extensa; el autor valida la recuperación de información en 53.993 tokens, lo que sirve para consultas sobre manuales o bases de código grandes.
- Despliegue en estaciones de trabajo con una única GPU de 8 GB: el cartucho de 26 MiB, la cavidad KV fija de 56,88 MiB y un throughput declarado de 70,95 tok/s con `b=4` permiten servir el modelo localmente sin swap.
- Experimentación académica en entrenamiento eficiente: la técnica de retropropagación exacta de 40 capas en 6,8 GB de VRAM es un caso de referencia para quienes investigan ajuste fino de modelos MoE grandes con recursos limitados.

## Benchmarks y rendimiento

Los únicos datos disponibles proceden del autor y de su propio banco de 24 tareas (12 de SWE y 12 de terminal), evaluado con `pass@1` y cero reintentos ocultos. No se han publicado resultados independientes en benchmarks estándar como MMLU, HumanEval o GSM8K.

| Checkpoint | Modo | Combinado (24 tareas) | SWE retenido | Terminal retenido | Anclas 4/4 | Fugas CJK |
|---|---|---|---|---|---|---|
| Qwen/Qwen4-35B-A3B (base) | no-thinking | 18/24 (75,00%) | 7/12 (58,33%) | 11/12 (91,67%) | 4/4 | 0 |
| rlvr_v2 previo (solo 4 últimas capas) | no-thinking | 19/24 (79,17%) | 8/12 (66,67%) | 11/12 (91,67%) | 3/4 | 0 |
| qwen4-35b-a3b-softspace-1t-shadow (r3_075x) | no-thinking | 20/24 (83,33%) | 10/12 (83,33%) | 10/12 (83,33%) | 4/4 | 0 |
| qwen4-35b-a3b-softspace-1t-shadow (r3_075x) | thinking (cap 448) | 23/24 (95,83%) | 11/12 (91,67%) | 12/12 (100,0%) | 4/4 | 0 |

Puertas adicionales declaradas por el autor: paridad de fusión `bf16` con 160/160 matrices fusionadas sin NaN ni Inf y `max_abs_forward_err = 2.98e-06`; 26 de 33 shards idénticos bit a bit al upstream; compatibilidad `--strict-openevals` con 4/4 turnos parseados y `N_CONCURRENT=4` en 1,53 s; prueba de aguja en 53.993 tokens superada; 54/54 teoremas en Lean 4.37.1 sin axiomas propios.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. Para los pesos fusionados en `bf16` de un modelo etiquetado como 35B el autor no publica requisito de VRAM; la cifra no se puede inferir por la nota de tamaño sin verificar.
- VRAM declarada para entrenamiento: pico de 6.774 MiB en una única GPU de consumo de 8 GB, con 0 MiB de swap.
- GPU recomendadas: no disponibles en la información proporcionada; el autor menciona GPU de consumo de 8 GB para el entrenamiento y para la ruta `track b` con JOLT.
- Despliegue en GPU de consumo: ruta nativa JOLT en el directorio `softspace/`, con cartucho de 26 MiB y cavidad KV fija de 56,88 MiB hasta 262.144–1T tokens.
- Opciones de despliegue: vLLM, llama.cpp (`convert_hf_to_gguf.py`), transformers, cuantizaciones FP8 y Q8_0, y el servidor JOLT del propio autor.
- Latencia y throughput declarados: 70,95 tok/s con `b=4` en la ruta JOLT, escritura caliente del cartucho en 1,57 ms, y 4/4 turnos en 1,53 s con concurrencia 4 según la prueba de openevals.

## Comparativa con modelos similares

| Modelo | Parametros totales / activos | Contexto | Rendimiento declarado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| qwen4-35b-a3b-softspace-1t-shadow | 35B / 3B (no verificado) | hasta 1T vía JOLT (declarado) | 83,33% (no-thinking) y 95,83% (thinking) en banco propio de 24 tareas | Apache 2.0 | Hugging Face, 0 descargas |
| Qwen/Qwen4-35B-A3B (base) | 35B / 3B (no verificado) | no disponible | 75,00% en el mismo banco del autor | no disponible (previsiblemente la del modelo base, no confirmada) | Hugging Face |
| rlvr_v2 previo (solo 4 últimas capas) | no disponible | no disponible | 79,17% en el mismo banco del autor | no disponible | no disponible |

No se dispone de comparaciones con otros modelos de la misma categoría fuera del ecosistema del autor.

## Limitaciones y advertencias

- Todas las métricas de rendimiento, VRAM, throughput y pruebas formales provienen exclusivamente del autor del modelo; no hay evaluación independiente ni resultados en benchmarks ampliamente aceptados.
- El alcance del recuento de parámetros no está verificado: el tamaño de 35B/3B procede del identificador del modelo y no debe inferirse de él ni el tamaño de los pesos ni la VRAM necesaria.
- Únicamente inglés (`en`): no hay evidencia de capacidades multilingües y las pruebas de "fuga CJK" indican que el autor vigila la aparición de caracteres de ese bloque, sin que se documento el soporte de otros idiomas.
- El contexto de hasta 1 billón de tokens depende del cartucho JOLT y de su servidor; la longitud de contexto del modelo base no se detalla, de modo que en despliegues estándar de vLLM o llama.cpp el contexto efectivo será otro.
- La evaluación se limita a 24 tareas propias, con posible sesgo de diseño hacia las características entrenadas (formato JSON, terminal, recuperación de errores).
- Riesgo de alucinación no cuantificado; no se documentan análisis de sesgos.
- El directorio `softspace/` incluye componentes propietarios y un cartucho de un solo bit (`HWM1MLR2`) cuya portabilidad fuera del stack JOLT no está documentada; verificar el tamaño real del repo (113,7 GB) antes de descargarlo.
- La licencia Apache 2.0 del fine-tune permite uso comercial, pero conviene confirmar la licencia efectiva del modelo base `Qwen/Qwen4-35B-A3B` antes de producción.
- El modelo no registra descargas ni likes; carece de validación de la comunidad.
- El entrenamiento usó trayectorias sintéticas y propias; existe riesgo de sobreajuste a los formatos de esas tareas concretas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/merlin-numa/qwen4-35b-a3b-softspace-1t-shadow
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repositorio de evaluación citado (sin enlace proporcionado): `datacurve/deep-swe`
- Repositorio de evaluación citado (sin enlace proporcionado): `harborframework/terminal-bench-2.1`
- Otros enlaces relevantes: no disponibles en la información proporcionada.
