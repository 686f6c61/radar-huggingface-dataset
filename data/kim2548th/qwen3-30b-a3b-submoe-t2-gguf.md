# kim2548TH/Qwen3-30B-A3B-SubMoE-T2-GGUF

## Resumen

Qwen3-30B-A3B-SubMoE-T2-GGUF es una cuantización GGUF experimental del modelo Qwen3-30B-A3B de Alibaba, publicada por el usuario kim2548TH el 22 de diciembre de 2026. Se construye mediante la técnica SubMoE-Splice, que empalma tensores completos de dos GGUF oficiales de Unsloth (UD-IQ2_XXS como base y Q4_K_S como donante) sobre 30 de los 96 tensores de puerta y proyección ascendente de los expertos MoE, sin reentrenamiento ni recuantización adicional. El resultado es un único archivo de 12,1 GB con 3,03 bits por peso (bpw) efectivos sobre los parámetros MoE.

El modelo está pensado para inferencia local en GPU de 16 GB de VRAM (carga completa) o en equipos de 4 GB mediante descarga de los expertos MoE a CPU con la opción `-cmoe` de llama.cpp. La mochila de benchmarks del autor sobre 57.344 tokens muestra que este archivo supera a Q2_K y UD-IQ2_XXS en perplejidad sobre inglés, Python y tailandés, acercándose a Q4_K_S a aproximadamente la mitad del tamaño. Es relevante ahora porque demuestra que un MoE de 30B con unos 3,3B de parámetros activos puede quedar por debajo del umbral de 12-16 GB de VRAM manteniendo calidad de cuantización intermedia.

El archivo es GGUF v3 estándar, compatible sin cambios con llama.cpp, Ollama y LM Studio. Su licencia heredada es Apache 2.0.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Qwen3 MoE (transformer decoder-only con expertos dispersos; 48 capas, 128 expertos) |
| Parámetros totales | 30.532.122.624 (~30,5B) |
| Parámetros activos | 3,3B (según Qwen3-30B-A3B; aproximadamente 8 expertos activos por token) |
| Longitud de contexto | No especificada en la model card; los ejemplos de llama.cpp usan `-c 32768` |
| Tipos de cuantización | GGUF cuantizado: 3,03 bpw efectivos sobre tensores MoE tras empalmar 30 tensores de Q4_K_S sobre base UD-IQ2_XXS |
| Idiomas soportados | Inglés, tailandés y multilingüe |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF v3 (archivo único de 12,1 GB; `SubMoE-T2.gguf`) |

## Arquitectura y entrenamiento

El modelo base es Qwen/Qwen3-30B-A3B, un transformer decoder-only con mezcla de expertos (MoE) de 48 capas y 128 expertos, con unos 30,5B de parámetros totales y aproximadamente 3,3B activos por token. No se ha entrenado ningún componente nuevo: SubMoE-T2 es una operación de empalme bit-exacta a nivel de tensor completo entre dos cuantizaciones GGUF oficiales de Unsloth. Concretamente, se toma UD-IQ2_XXS (2,58 bpw sobre MoE) como base y se sustituyen 30 tensores de puerta y up de expertos seleccionados por sus versiones procedentes de Q4_K_S (4,54 bpw), por ser tensores sensibles o de frontera. El resultado tiene 3,03 bpw efectivos.

No hay datos disponibles sobre el cómputo de entrenamiento original de Qwen3-30B-A3B (número de tokens, composición del dataset, uso de RLHF/DPO) más allá de lo que ya publica la model card oficial de Qwen. En cuanto a innovaciones de inferencia, la model card documenta dos palancas opcionales: un parche de 60 líneas en `libggml-cpu.so` que activa un gate-skip uniforme del 22% en la SwiGLU de los expertos con `SUBMOE_SKIP_TAU=0.10` y una variante v4.0 en el repositorio GitHub del autor con guardas de valores atípicos (Col-Q4_0 Top-8) en CUDA/híbrido. Se indica expresamente que Qwen3-30B-A3B no incluye cabeza MTP de decodificación especulativa, por lo que no se debe usar `--spec-draft-n-max`.

## Capacidades

- Generación de texto conversacional en inglés, tailandés y otros idiomas multilingües.
- Modo thinking de Qwen3 (etiquetas think) heredado del modelo base.
- Razonamiento y matemáticas heredados del modelo base.
- Generación de código Python (evaluado en la model card con perplejidad sobre corpus Python).
- Compatibilidad con tool calling / function calling según las capacidades de Qwen3-30B-A3B.
- Ejecución local con descarga selectiva de expertos MoE a CPU (`-cmoe`), que permite usar el modelo en portátiles con 4 GB de VRAM.
- Compatibilidad "drop-in" con llama.cpp, Ollama y LM Studio sin código personalizado.
- Soporte opcional de gate-skip uniforme del 22% mediante parche externo de llama.cpp (no incluido en el GGUF).

## Casos de uso

- Asistentes de chat local en GPU de 16 GB: el modelo cabe íntegramente en VRAM con `-ngl 99` y KV cache en `q4_0` hasta 32.768 tokens, lo que permite conversaciones multi-turno largas sin llamadas a API externas y sin fuga de datos.
- Despliegue en portátiles de 4 GB de VRAM: con `-cmoe`, los expertos MoE se ejecutan en CPU y la atención y tensores densos en GPU, manteniendo una calidad cercana a Q4_K_S a un coste de memoria muy inferior.
- Prototipado de agentes con tool calling: Qwen3-30B-A3B soporta function calling y razonamiento multi-paso, y este GGUF ofrece el modelo a tamaño reducido para entornos de desarrollo sin acceso a GPUs de datacenter.
- Procesamiento de texto en tailandés: la model card demuestra perplejidad competitiva sobre Wikipedia en tailandés (3,952 frente a 4,055 de Q2_K), lo que justifica su uso en pipelines de resumen, extracción y clasificación en tailandés ejecutados localmente.
- Evaluación de cuantizaciones en investigación: el empalme SubMoE-Splice está documentado en el repositorio del autor y sirve como base reproducible para estudiar el compromiso entre bpw y perplejidad en MoE.
- Generación de código en entornos aislados: la perplejidad sobre Python 16K (2,571 frente a 2,509 de Q4_K_S) indica una degradación moderada, adecuado para autocompletado y generación de scripts en estaciones de trabajo sin GPU de datacenter.
- Sustituto de Q2_K en despliegues ya existentes: el archivo es GGUF v3 estándar y ocupa 12,1 GB frente a los 4,54 bpw de Q4_K_S, por lo que se puede cambiar la ruta del modelo en un servidor llama.cpp sin tocar el código.

## Benchmarks y rendimiento

Perplejidad sobre 57.344 tokens retenidos (Exp 24, NVIDIA H200), reportada en la model card del autor:

| Modelo (Qwen3-30B-A3B, 48L × 128E) | bpw MoE (efectivo) | PPL EN 24K ↓ | PPL Python 16K ↓ | PPL Thai Wiki 16K ↓ |
|---|---|---|---|---|
| BF16 (referencia) | 16,00 | 10,396 | 2,498 | 3,791 |
| Unsloth Q4_K_S | 4,54 | 10,571 | 2,509 | 3,787 |
| Unsloth Q2_K (mismo tamaño) | 2,90 | 11,446 | 2,655 | 4,055 |
| Unsloth UD-IQ2_XXS | 2,58 | 11,441 | 2,646 | 4,035 |
| SubMoE-T2 (este repo, 0% skip) | 3,03 | 10,986 | 2,571 | 3,952 |
| SubMoE-T_SKIP (22,2% gate-skip) | 3,03 (2,82) | 10,648 | 2,549 | 3,943 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible; la model card se limita a perplejidad sobre corpus retenidos. No hay datos de throughput ni latencia en llama.cpp más allá de una observación cualitativa: cambiar de Vulkan a CUDA en GPU NVIDIA reduce el overhead de paso no-MoE y mejora la decodificación entre un 42% y un 51% en las pruebas del autor en un portátil de 4 GB.

## Requisitos de hardware

- VRAM para carga completa: 12,1 GB de pesos, aproximadamente 13-16 GB con KV cache en `q4_0` para 32.768 tokens. Cabe al 100% en GPU de 16 GB (por ejemplo RTX 4080/4090, RTX 5070 Ti, A4000, L40S).
- VRAM reducida con `-cmoe`: aproximadamente 3-4 GB, dejando los expertos MoE en RAM del sistema. Requiere suficiente RAM y ancho de banda de CPU; el autor lo probó en un portátil de 4 GB.
- GPU recomendadas: NVIDIA con CUDA (RTX 4090, RTX 4080, A100, H100, H200). En el caso de GPU NVIDIA el autor recomienda compilación oficial de llama.cpp con CUDA en lugar de Vulkan.
- Descarga selectiva de expertos MoE: opción `-cmoe` de llama.cpp para mantener los expertos en CPU.
- Opciones de despliegue: llama.cpp (`llama-server`), Ollama, LM Studio y cualquier runtime que acepte GGUF v3 estándar. La model card proporciona comandos concretos para `llama-server -hf ...`.
- Decodificación especulativa MTP: no aplicable; Qwen3-30B-A3B no trae cabeza MTP.
- Latencia y throughput: no disponibles de forma cuantitativa. La única referencia es la mejora relativa de CUDA frente a Vulkan del 42%-51% en decodificación en el portátil del autor.

## Comparativa con modelos similares

| Modelo | Parámetros totales / activos | Contexto | Huella en disco | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-30B-A3B-SubMoE-T2 (this repo) | 30,5B / ~3,3B | ~32K en ejemplos | 12,1 GB (3,03 bpw MoE) | Apache 2.0 | HF GGUF, drop-in |
| Qwen3-30B-A3B Q4_K_S (Unsloth) | 30,5B / ~3,3B | 128K en modelo base | ~18-19 GB (4,54 bpw MoE) | Apache 2.0 | HF GGUF |
| Qwen3-30B-A3B UD-IQ2_XXS (Unsloth) | 30,5B / ~3,3B | 128K en modelo base | ~10-11 GB (2,58 bpw MoE) | Apache 2.0 | HF GGUF |
| Qwen3-30B-A3B Q2_K (Unsloth) | 30,5B / ~3,3B | 128K en modelo base | ~11-12 GB (2,90 bpw MoE) | Apache 2.0 | HF GGUF |

En perplejidad sobre inglés SubMoE-T2 (10,986) queda entre Q4_K_S (10,571) y los dos cuantizados a 2 bits (11,441 y 11,446), con un tamaño de archivo intermedio entre ambos grupos. La variante opcional SubMoE-T_SKIP con gate-skip del 22% cierra el 91,1% de la brecha entre UD-IQ2_XXS y Q4_K_S en inglés (10,648 frente a 10,571).

## Limitaciones y advertencias

- No es un modelo entrenado: es una técnica de cuantización especializada que empalma tensores entre dos GGUF. Cualquier comportamiento no estándar (por ejemplo, tool calling o thinking) proviene de Qwen3-30B-A3B y de la cuantización subyacente.
- La información sobre composición del dataset, sesgos y datos de entrenamiento de Qwen3-30B-A3B no se proporciona en la model card; debe consultarse la model card oficial de Qwen.
- Riesgo de alucinación no cuantificado en esta ficha. Al trabajar con un cuantizado de ~3 bpw sobre los expertos MoE, la degradación frente a Q4_K_S es medible en PPL (10.986 frente a 10.571 en EN) y puede amplificarse en tareas generativas largas.
- El modo opcional de gate-skip (`SUBMOE_SKIP_TAU=0.10`) requiere parchear `libggml-cpu.so`, no es un modo estándar de llama.cpp y no está cubierto por la licencia Apache 2.0 del modelo base en cuanto al parche.
- Los ejemplos y validaciones se hicieron con `-c 32768` y KV cache en `q4_0`; no hay datos publicados para longitudes mayores ni para KV cache en `f16`.
- En GPU NVIDIA se recomienda explícitamente CUDA frente a Vulkan; el autor no aporta datos para AMD/Apple.
- Los números de benchmark vienen de una única configuración (Exp 24) y de un único autor; no hay validación independiente en el momento de redactar esta ficha.

## Enlaces

- Repositorio del modelo en Hugging Face: https://huggingface.co/kim2548TH/Qwen3-30B-A3B-SubMoE-T2-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3-30B-A3B
- GGUF donantes (Unsloth): https://huggingface.co/unsloth/Qwen3-30B-A3B-GGUF
- Repositorio SubMoE-Splice (código y parche llama.cpp): https://github.com/KIM2548TH/submoe-splice
- Parche llama.cpp con gate-skip: https://github.com/KIM2548TH/submoe-splice/blob/main/patches/llama_cpp_b13385_submoe_skip.patch
- Paper SubMoE-Splice (PDF, release v3.3): https://github.com/KIM2548TH/submoe-splice/releases/tag/v3.3-arxiv-ready
