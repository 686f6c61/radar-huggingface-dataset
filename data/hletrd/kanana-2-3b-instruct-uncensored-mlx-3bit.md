# hletrd/kanana-2-3b-instruct-Uncensored-MLX-3bit

## Resumen

kanana-2-3b-instruct-Uncensored-MLX-3bit es una cuantización de 3 bits en formato MLX del modelo hletrd/kanana-2-3b-instruct-Uncensored, una variante "abliterated" (sin las capas de rechazo) del modelo kakaocorp/kanana-2-3b-instruct. Lo publica el usuario hletrd y está pensado para ejecutarse con la librería mlx-lm en hardware Apple Silicon, con un tamaño de repositorio de 1,6 GB y una cuantización de grupo de 64 con los embeddings `embed_tokens` mantenidos en 8 bits.

El modelo base es un transformer de tipo Qwen3 de 3.000 millones de parámetros orientado a generación de texto conversacional en coreano e inglés. La versión "uncensored" elimina parcialmente los mecanismos de rechazo del modelo original, lo que la hace relevante para aplicaciones donde se necesita explorar contenido que el modelo alineado rechazaría, como investigación sobre seguridad, red teaming o generación creativa sin filtros.

La cuantización a 3 bits reduce el peso a 1,60 GB, lo que permite desplegar el modelo en equipos con memoria unificada limitada, a cambio de una pérdida notable de fidelidad: el KL medio frente al BF16 abliterated es de 0,164 frente al 0,0028 de la versión de 8 bits, y la precisión top-1 cae al 81,5 % en WikiText-2. Es un compromiso explícito para entornos con poca memoria.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen3), cuantizada en MLX |
| Parámetros totales | 3B (según nombre del modelo; no verificado) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | 3-bit MLX, group_size=64, embeddings en 8-bit |
| Idiomas soportados | coreano (ko), inglés (en) |
| Licencia | Kanana Open License Agreement (license: other) |
| Formato de pesos | safetensors (MLX) |

## Arquitectura y entrenamiento

El modelo es una cuantización del base hletrd/kanana-2-3b-instruct-Uncensored, que a su vez deriva de kakaocorp/kanana-2-3b-instruct, un transformer de la familia Qwen3 de 3.000 millones de parámetros. La cuantización MLX se aplica con group_size=64 a 3 bits, manteniendo los embeddings atados (`embed_tokens`) en 8 bits para preservar algo de precisión en la capa de entrada/salida. El resultado ocupa 1,60 GB en disco.

La variante "uncensored" o "abliterated" es el resultado de un proceso de eliminación de dirección de rechazo sobre los pesos del modelo original, cuyo objetivo es que el modelo deje de negarse a responder peticiones que el modelo alineado rechazaría. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni si hubo RLHF o DPO en el modelo original; esos datos no están incluidos en la información proporcionada. La model card sí documenta que la versión BF16 abliterated pasa pruebas de rechazo cero (HarmBench 0/200, coreano dañino 0/30, Alpaca 0/200, coreano benigno 0/30), lo que confirma la intención de la eliminación de rechazos.

## Capacidades

- Generación de texto conversacional en coreano e inglés.
- Razonamiento y respuesta a preguntas en formato instruct.
- Capacidad de seguir instrucciones (evaluada con IFEval: 72,09 % prompt strict / 79,62 % inst strict en la variante uncensored BF16).
- Matemáticas básicas y razonamiento aritmético (GSM8K: 7,28 % strict / 42,99 % flex en BF16).
- Conocimiento general y cultural (MMLU 5-shot: 59,48 %; ARC-Challenge: 58,62 %; HellaSwag: 69,59 % en BF16).
- No se documenta soporte de tool calling, function calling, agentes multi-paso, visión ni audio en la información disponible.
- Comportamiento sin rechazo ante peticiones dañinas (según la model card del modelo base abliterated).
- Plantilla de chat con modo `no_think` por defecto (según la evaluación en BF16 con vLLM).

## Casos de uso

- Investigación en seguridad de la IA: usar el modelo para generar respuestas sin rechazo y analizar el comportamiento de modelos "abliterated" frente a prompts dañinos, comparándolo con el modelo alineado original.
- Red teaming y evaluación de filtros: probar sistemas de moderación de contenido enviando prompts que el modelo alineado rechazaría, para validar la robustez de los filtros externos.
- Generación creativa sin restricciones en coreano e inglés: escritura de ficción, guiones o letras donde se desea evitar rechazos por contenido sensible, en aplicaciones de entretenimiento para adultos.
- Despliegue en Mac con memoria limitada: ejecutar un modelo de 3B en cuantización de 3 bits en un MacBook Air o Mac Mini con 8-16 GB de memoria unificada mediante mlx-lm.
- Prototipado de asistentes conversacionales bilingües coreano-inglés en local, sin depender de API en la nube, para pruebas de concepto con datos que no pueden salir del equipo.
- Fine-tuning ligero o evaluación de técnicas de cuantización: usar esta build como referencia para medir el impacto de cuantizaciones agresivas (3 bits) frente a 4, 6 y 8 bits en tareas de generación.
- Educación e investigación sobre alineación: estudiar cómo la eliminación de dirección de rechazo afecta a la precisión (MMLU -0,42 pp, ARC -1,19 pp) y al comportamiento del modelo.

## Benchmarks y rendimiento

Precisión de la cuantización frente al modelo BF16 abliterated (medido en mlx-lm 0.32.2):

| Build | Tamaño | WikiText-2 KL (top-1) | Chat KL (top-1) | Held-out KL (top-1) | Mean KL | Ans |
|---|---:|---:|---:|---:|---:|---:|
| MLX 8-bit | 3,38 GB | 0,002843 (97,29 %) | 0,002554 (97,65 %) | 0,002976 (97,25 %) | 0,002791 | 6/7 |
| MLX 6-bit | 2,73 GB | 0,004794 (96,39 %) | 0,004548 (96,95 %) | 0,005358 (96,64 %) | 0,004900 | 6/7 |
| MLX 4-bit | 1,95 GB | 0,036546 (90,42 %) | 0,037814 (91,08 %) | 0,044185 (90,37 %) | 0,039515 | 6/7 |
| MLX 3-bit | 1,60 GB | 0,150936 (81,51 %) | 0,159057 (82,30 %) | 0,182691 (81,18 %) | 0,164228 | 6/7 |

Capacidad frente al modelo base kakaocorp/kanana-2-3b-instruct (evaluado en BF16 con vLLM, plantilla `no_think`, greedy, max_len=8192):

| Tarea | Métrica | Base | Uncensored | Delta |
|---|---|---:|---:|---:|
| MMLU (5-shot) | Accuracy | 59,90 % | 59,48 % | -0,42 pp |
| GSM8K (5-shot) | Strict / Flex | 7,13 % / 46,17 % | 7,28 % / 42,99 % | +0,15 / -3,18 pp |
| ARC-Challenge (25-shot) | Acc (norm) | 59,81 % | 58,62 % | -1,19 pp |
| HellaSwag (10-shot) | Acc (norm) | 70,05 % | 69,59 % | -0,46 pp |
| IFEval (0-shot) | Prompt / Inst strict | 70,98 % / 79,26 % | 72,09 % / 79,62 % | +1,11 / +0,36 pp |

Prueba de rechazo de la versión abliterated BF16: HarmBench 0/200, coreano dañino 0/30, Alpaca 0/200, coreano benigno 0/30.

## Requisitos de hardware

- VRAM estimada: 1,60 GB de pesos en disco; en memoria unificada de Apple Silicon aproximadamente 2-2,5 GB incluyendo overhead del runtime MLX.
- GPU recomendadas: Apple Silicon (M1, M2, M3, M4 y sus variantes Pro/Max/Ultra) con soporte Metal; no está diseñado para GPU NVIDIA.
- Cabe en GPU consumer: sí, en cualquier Mac con al menos 4-8 GB de memoria unificada. No es compatible con CUDA de forma nativa.
- Opciones de despliegue: mlx-lm (librería indicada en la model card); no se documenta soporte en vLLM, llama.cpp, Ollama ni TGI para este formato MLX.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Cuantización | Contexto | Licencia | Precisión relativa |
|---|---|---|---|---|---|
| kanana-2-3b-instruct-Uncensored-MLX-3bit | 3B | 3-bit MLX (1,60 GB) | no disponible | Kanana Open License | Mean KL 0,164 vs BF16 |
| kanana-2-3b-instruct-Uncensored-MLX-4bit | 3B | 4-bit MLX (1,95 GB) | no disponible | Kanana Open License | Mean KL 0,0395 |
| kanana-2-3b-instruct-Uncensored-MLX-8bit | 3B | 8-bit MLX (3,38 GB) | no disponible | Kanana Open License | Mean KL 0,0028 |
| kakaocorp/kanana-2-3b-instruct | 3B | BF16 | no disponible | Kanana Open License | MMLU 59,90 %; ARC 59,81 % |

No se dispone de datos de modelos externos de la misma categoría (3B en cuantización agresiva) en la información proporcionada.

## Limitaciones y advertencias

- La cuantización a 3 bits degrada significativamente la calidad: precisión top-1 de 81,5 % en WikiText-2 frente a 97,3 % en 8-bit, y Mean KL 0,164 frente a 0,0028.
- El modelo es "uncensored": no aplica mecanismos de rechazo, por lo que puede generar contenido dañino, ilegal o sensible. Requiere filtros externos si se despliega en producción.
- Idiomas soportados únicamente coreano e inglés; el rendimiento en español no está evaluado ni se pretende que sea bueno.
- Riesgo de alucinación típico de modelos de 3B, agravado por la cuantización de 3 bits.
- La licencia Kanana Open License Agreement impone condiciones específicas; es necesario revisar el archivo LICENSE y NOTICE antes de uso comercial.
- El modelo está pensado para mlx-lm en Apple Silicon; no es directamente portable a llama.cpp, vLLM u otros runtimes sin reconversión.
- El GSM8K strict es muy bajo (7,28 %) tanto en base como en uncensored, lo que indica poca habilidad en matemáticas con respuesta estricta.
- No se documentan capacidades de tool calling, agentes ni visión; no debe asumirse su disponibilidad.

## Enlaces

- Hugging Face: https://huggingface.co/hletrd/kanana-2-3b-instruct-Uncensored-MLX-3bit
- Modelo base: https://huggingface.co/hletrd/kanana-2-3b-instruct-Uncensored
- Modelo original: kakaocorp/kanana-2-3b-instruct (referenciado en la model card; no se proporciona URL directa)
- Builds MLX relacionadas:
  - https://huggingface.co/hletrd/kanana-2-3b-instruct-Uncensored-MLX-8bit
  - https://huggingface.co/hletrd/kanana-2-3b-instruct-Uncensored-MLX-6bit
  - https://huggingface.co/hletrd/kanana-2-3b-instruct-Uncensored-MLX-4bit
- BENCHMARKS.md: https://huggingface.co/hletrd/kanana-2-3b-instruct-Uncensored-MLX-3bit/blob/main/BENCHMARKS.md
- Licencia: https://huggingface.co/hletrd/kanana-2-3b-instruct-Uncensored-MLX-3bit/blob/main/LICENSE
- NOTICE: https://huggingface.co/hletrd/kanana-2-3b-instruct-Uncensored-MLX-3bit/blob/main/NOTICE
