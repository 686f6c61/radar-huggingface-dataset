# 8-momo-8/chameleon

## Resumen

Chameleon es un modelo de lenguaje cuantizado en formato GGUF, publicado por el usuario 8-momo-8, que se presenta como una versión optimizada de Qwen4-35B-A3B. El autor lo describe como un modelo orientado a velocidad y a tool calling paralelo con razonamiento reducido ("low-thinking"), con inspiración declarada en Swift y DeepSeek. Se distribuye en dos variantes: una cuantización mixta de la familia IQ3_S (denominada GSQ) y una variante UD-Q4_K_XL, ambas con proyector de visión (mmproj) como archivo auxiliar.

El modelo se construye fusionando una base denominada Qwen GSQ con un adaptador LoRA suministrado, e incorpora tablas de n-gramas y PLE embebidas en el propio GGUF. La ficha del autor incluye mediciones detalladas de velocidad con un motor específico (un fork de Gufo) y un paquete de borrador especulativo DFlash2, pero deja explícitamente pendientes las evaluaciones de código (HumanEval, LiveCodeBench) y el subconjunto de SWE-bench. La relevancia actual es limitada: el repositorio registra cero descargas y cero "likes", y la información pública disponible es escasa más allá de la model card.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (MoE) y componentes SSM; inferida del nombre base Qwen4-35B-A3B y de los tensores `ssm_*` presentes en el GGUF. Detalle completo no disponible |
| Parámetros totales | 35B (según el nombre del modelo base Qwen4-35B-A3B); no confirmado en la model card |
| Parámetros activos | 3B (según el sufijo A3B del nombre base); no confirmado en la model card |
| Longitud de contexto | 65536 tokens (valor usado en el ejemplo de serving con `-c 65536`); máximo nativo no disponible |
| Tipos de cuantización | GSQ: IQ3_S mixto (file_type 26), con IQ3_XXS, IQ2_S, IQ2_XXS, IQ2_XS, IQ1_M; UD-Q4: UD-Q4_K_XL mixto (file_type 15), con Q4_K, Q5_K, Q6_K, Q8_0, IQ4_NL |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (912 tensores por variante) + mmproj GGUF para visión + paquete DFlash2 `.pack` |

## Arquitectura y entrenamiento

La model card no documenta la arquitectura de forma directa. Los nombres de los tensores del GGUF (`attn_qkv_gate`, `ssm_in`, `ssm_out`, `ssm_beta_alpha`, expertos enrutados `*_exps`, expertos compartidos) indican una arquitectura híbrida con atención, capas de espacio de estados (SSM) y mezcla de expertos. El modelo se describe como una fusión de una base "Qwen GSQ" con un adaptador LoRA suministrado, más tablas de n-gramas y PLE embebidas en cada archivo GGUF. No se especifican el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO.

La innovación técnica destacable es la cuantización mixta por rol de capa: en la variante GSQ los expertos enrutados usan predominantemente IQ3_S mientras las proyecciones de atención y SSM mantienen BF16 o Q5_K/Q4_K/Q6_K, y los expertos compartidos Q8_0. La variante UD-Q4 usa Q4_K/Q5_K en expertos y Q8_0 en las capas densas. El autor publica además un censo completo de tipos de tensor y hashes SHA-256 de cada archivo. Para decodificación especulativa se proporciona un paquete DFlash2 (`dflash2-q4_0-sel4.pack`, 222 MB) y un conjunto de programas de prefill para NPU.

## Capacidades

- Generación de texto conversacional en inglés.
- Generación de código (etiquetado como `code` en los tags del repositorio).
- Tool calling paralelo, con modo de razonamiento reducido ("low-thinking") según la descripción del autor.
- Sesiones agénticas interactivas con herramientas (se mencionan sesiones con OpenCode, aunque el texto de la model card está truncado).
- Capacidad de visión mediante el proyector mmproj incluido, aunque el autor advierte que no se ejercitó en los benchmarks de texto y recomienda una prueba de humo antes de declarar resultados de visión.
- Modo de razonamiento configurable: el autor reporta suites separadas para "thinking-off" y "thinking-on" con `reasoning_effort: "xhigh"`.
- Decodificación especulativa mediante el paquete DFlash2.

## Casos de uso

- Agentes de código interactivos: el modelo está diseñado para sesiones agénticas multi-paso con tool calling paralelo y contexto de hasta 65536 tokens, lo que permite mantener el estado de una sesión de edición de código prolongada.
- Asistente de programación en IDE: la etiqueta `code` y el soporte de tool calling permiten integrarlo en flujos tipo OpenCode o similares para autocompletado, refactorización y ejecución de comandos.
- Servicio de inferencia en local con cuantización agresiva: la variante GSQ (57,6 GB) y la UD-Q4 (36,2 GB) permiten desplegar un modelo de 35B en hardware con memoria limitada, sacrificando precisión en los expertos enrutados.
- Prefill acelerado en NPU: el autor incluye programas de prefill para NPU (`dflash2/npu-tools/`) y reporta 3746,30 tok/s de prefill a 8192 tokens con el motor Gufo, útil en escenarios de prompts largos.
- Evaluación de cuantizaciones mixtas: el repositorio publica el censo de tipos de tensor y los hashes, lo que lo hace útil como caso de estudio para investigadores que comparan estrategias de cuantización por rol de capa.
- Despliegue con visión en tareas de inspección de imágenes: el proyector mmproj está incluido y el motor Gufo lo autodescubre, aunque el autor no ha validado resultados de visión.

## Benchmarks y rendimiento

El autor solo publica mediciones de velocidad con el motor Gufo, el paquete DFlash2 y NPU activada (`gufo bench -p 8192 -n 128 -r 1`):

| Modelo | Prefill pp8192 | Decode tg128 | Aceptación DFlash2 |
|---|---:|---:|---:|
| Chameleon (GSQ) | 3746,30 tok/s | 87,99 tok/s | 62/97 (63,9%) |

El propio autor advierte que la cifra de decode tg128 es un benchmark sintético a 8192 tokens de contexto y no representa el rendimiento en sesiones agénticas. Las puntuaciones de HumanEval, LiveCodeBench y el subconjunto de SWE-bench están declaradas como pendientes en la model card. No se han publicado resultados de benchmarks de calidad (MMLU, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 58 GB para la variante GSQ (archivo de 57,57 GB) y aproximadamente 36 GB para la variante UD-Q4 (archivo de 36,24 GB), más el proyector de visión (unos 0,9 GB) y el paquete DFlash2 (222 MB).
- GPU recomendadas: no disponibles en la información proporcionada. Por tamaño, la variante UD-Q4 encaja en GPUs de 48 GB (A6000, L40S) y la GSQ requiere 80 GB (A100, H100) o reparto entre varias GPU.
- GPU de consumo: la variante UD-Q4 no cabe en una RTX 4090 (24 GB) sin descarga a memoria del sistema; la GSQ tampoco. No hay datos de despliegue en consumer GPU.
- Opciones de despliegue: el autor solo documenta el motor Gufo (fork `GSQ-RCO-fork`, rama `gsq-rco-iq3`, tag `v0.42.0-gsq-rco.1`) con soporte de prefill en NPU y decodificación especulativa DFlash2. No se menciona compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: prefill de 3746,30 tok/s a 8192 tokens y decode de 87,99 tok/s en benchmark sintético con aceptación de borrador del 63,9%. El rendimiento en sesiones agénticas se registra por petición en `results/per-task/`, pero el resumen está truncado en la model card.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Chameleon (GSQ) | 35B (3B activos, según nombre base) | 65536 | Apache 2.0 | GGUF en HF, 0 descargas | Cuantización IQ3_S mixta, motor Gufo |
| Chameleon (UD-Q4) | 35B (3B activos, según nombre base) | 65536 | Apache 2.0 | GGUF en HF, 0 descargas | Cuantización UD-Q4_K_XL mixta |
| Qwen4-35B-A3B (base declarada) | 35B (3B activos) | No disponible | No disponible | No disponible | Modelo base citado por el autor; no se aportan enlaces ni datos verificables |
| Alternativas de la misma categoría | No disponible | No disponible | No disponible | No disponible | No se han proporcionado datos de modelos comparables |

## Limitaciones y advertencias

- Repositorio con cero descargas y cero "likes": no hay evidencia de uso ni validación por la comunidad.
- El modelo base citado ("Qwen4-35B-A3B") no se acompaña de enlace ni de datos verificables; la procedencia exacta de los pesos y del adaptador LoRA solo se referencia a un archivo interno (`results/PUBLICATION_RECORD.md`) no incluido en la información disponible.
- Las evaluaciones de calidad de código (HumanEval, LiveCodeBench) y el subconjunto de SWE-bench están pendientes según el propio autor.
- La capacidad de visión no se ha validado: los benchmarks de texto se ejecutaron sin mmproj y el autor recomienda una prueba de humo antes de declarar resultados.
- El modelo solo declara soporte de inglés.
- La cuantización GSQ usa tipos de muy baja precisión (IQ1_M, IQ2_XXS, IQ2_XS, IQ2_S) en algunos expertos enrutados, lo que puede degradar la calidad de forma no cuantificada.
- El único motor documentado es un fork propio (Gufo); no hay garantías de compatibilidad con motores estándar como llama.cpp, vLLM u Ollama.
- La licencia Apache 2.0 se declara tanto en la metadata del repositorio como en la del GGUF, pero la cadena de procedencia de los pesos base y del LoRA no está documentada públicamente en la información disponible.
- Riesgo de alucinación y sesgos: no disponible; no se han publicado evaluaciones al respecto.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/8-momo-8/chameleon
- Motor Gufo (fork GSQ-RCO): https://github.com/8-momo-8/GSQ-RCO-fork (rama `gsq-rco-iq3`, tag `v0.42.0-gsq-rco.1`, commit `0f2b4e11`)
- No se han encontrado otros enlaces (papers, blogs, demos) en la información proporcionada.
