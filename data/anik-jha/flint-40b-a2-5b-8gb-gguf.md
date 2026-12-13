# anik-jha/Flint-40B-A2.5B-8GB-GGUF

## Resumen

Flint-40B-A2.5B-8GB-GGUF es una cuantización GGUF podada por expertos del modelo RecursiveSI/flint, publicada por el usuario anik-jha. El modelo base es un transformer de mezcla de expertos (MoE) con 20.848.267.040 parámetros totales (etiquetado comercialmente como 40B-A2.5B, donde A2.5B indica los parámetros activos por token). Esta build elimina el 50% de los expertos enrutados de cada capa (128 de 256) mediante la técnica REAP, seleccionando los expertos con mayor contribución sobre un conjunto de calibración mayoritariamente de código.

El objetivo es hacer viable la inferencia completa del modelo, incluido un contexto de 32K tokens, en una GPU de 8 GB o 12 GB. La build de 8 GB ocupa 6,1 GB (6,55 GB en la lista de archivos de Hugging Face, que cuenta en decimal) y la de 12 GB ocupa 9,5 GB. Ambas se cortan a partir de los GGUF de 2 y 3 bits de unsloth (UD-IQ2_XXS y UD-Q3_K_XL respectivamente) sin recuantizar: cada tensor conservado es idéntico byte a byte al original, verificado sobre 779 tensores.

La relevancia actual reside en que permite ejecutar un MoE de ~20,8B parámetros con razonamiento siempre activo y capacidades de código en hardware de consumo, a costa de una pérdida medible de precisión en benchmarks de código (aproximadamente el 85% de las puntuaciones del modelo de referencia en 8 bits). Está licenciado bajo Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (47 capas MoE, 6 de 256 expertos enrutados por token más 1 experto compartido, 2 capas densas) |
| Parametros totales | 20.848.267.040 (modelo base, safetensors) |
| Parametros activos | 2.5B (denominación A2.5B del modelo padre) |
| Longitud de contexto | 32.768 tokens (configurado y medido en las builds) |
| Tipos de cuantizacion | GGUF: UD-IQ2_XXS (build 8 GB), UD-Q3_K_XL (build 12 GB); KV cache en q8_0 o 16 bits |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo base Flint es un transformer de mezcla de expertos con 47 capas MoE. Cada token se enruta a 6 de 256 expertos enrutados por capa, más un experto compartido; los expertos enrutados representan el 95% de los parámetros del modelo. Esta build aplica poda de expertos con REAP (peso del router multiplicado por el tamaño de salida del experto, promediado sobre los tokens enrutados a ese experto), conservando los 128 mejores de 256 en cada capa. Todas las capas mantienen el mismo número de expertos porque el cargador de Flint en llama.cpp lee un único conteo de expertos para todo el modelo. El experto compartido, la atención y las dos capas densas no se modifican.

La calibración usó 5,8 millones de tokens: una mezcla de 2.047 conversaciones (instrucciones de código 35%, chat general 30%, trayectorias de agentes de ingeniería de software 17,5%, function calling 17,5%; 2,95M tokens) y 768 respuestas de razonamiento del propio Flint (512 de código, 256 de chat general; 2,82M tokens). Las puntuaciones de expertos fueron estables: la correlación de rankings entre las dos mitades del conjunto de calibración tiene una mediana de 0,986 por capa (0,967 en la capa menos estable). No se dispone de información sobre el entrenamiento original del modelo base (número de tokens, composición del dataset, RLHF/DPO) en la información proporcionada.

## Capacidades

- Generación de texto conversacional y razonamiento: el template de chat no tiene interruptor de pensamiento, el modelo siempre razona antes de responder.
- Generación de código: foco principal de esta build, evaluada con HumanEval+ y MBPP+.
- Function calling y llamadas a herramientas: incluido en la mezcla de calibración (17,5%).
- Trayectorias de agentes de ingeniería de software: presentes en la calibración (17,5%).
- Razonamiento multi-paso con bloques de razonamiento extensos (mediana de 3.596 tokens de respuesta en HumanEval+ para la build de 8 GB).
- Capacidades multilingües: no disponible.
- No se documentan capacidades de visión ni audio.

## Casos de uso

- Asistencia de código en estación de trabajo con GPU de 8 GB: ejecutar llama-server con la build de 8 GB permite autocompletado y generación de funciones en local sin depender de la nube, con 32K de contexto para incluir varios archivos del repositorio.
- Agentes de codificación en pipelines de CI/CD: el modelo soporta function calling y trayectorias de agente, por lo que puede integrarse como paso de revisión o generación de parches en un runner con GPU modesta.
- Prototipado de razonamiento en hardware de consumo: la build de 12 GB ofrece puntuaciones ligeramente superiores y menos respuestas que agotan el límite de tokens, adecuada para desarrollo en una RTX 4090 o similar.
- Evaluación de técnicas de poda de expertos: el repositorio incluye `selections/flint-reap50.json` y `eval/` con resultados por problema y procedencia, útil para investigadores que estudien REAP sobre MoE.
- Sustituto local de modelos de código en entornos con requisitos de privacidad: al ejecutarse íntegramente en local con licencia Apache 2.0, el código no sale de la máquina.
- Docencia y experimentación con MoE: permite observar el comportamiento de un MoE de ~20,8B parámetros con 2,5B activos en una sola GPU, incluyendo el efecto de la poda en la calidad.
- Generación de pruebas unitarias y explicaciones de código: con contexto de 32K puede procesar módulos completos y producir tests o documentación.

## Benchmarks y rendimiento

| Benchmark | Flint Q8_0 (referencia) | Build 8 GB (REAP50) | Build 12 GB (REAP50) |
|---|---|---|---|
| HumanEval+ (pass@1, razonamiento activo) | 0,927 | 0,799 (86,2% conservado) | 0,811 (87,5% conservado) |
| MBPP+ (pass@1, razonamiento activo) | 0,804 | 0,680 (84,5% conservado) | 0,704 (87,5% conservado) |
| Respuestas que alcanzan el límite de 32K tokens (HumanEval+ / MBPP+) | 0 / 0 | 4 / 16 | 3 / 2 |

La caída de la build de 8 GB frente a la referencia es de -12,8 puntos en HumanEval+ (IC 95%: -18,9 a -6,7) y -12,4 en MBPP+ (-16,4 a -8,5); la de la build de 12 GB es de -11,6 (-17,7 a -6,1) y -10,1 (-13,8 a -6,6). Las cuatro diferencias son significativas. La referencia es el GGUF Q8_0 de unsloth, por lo que las cifras combinan el coste de la poda con el de la cuantización a 2 o 3 bits; el modelo de 2 bits sin podar no fue evaluado. La mediana de respuesta en HumanEval+ de la build de 8 GB fue de 3.596 tokens frente a 1.098 de la referencia.

## Requisitos de hardware

- VRAM a 32K de contexto con KV cache de 8 bits: 6,8 GB (build 8 GB) y 10,0 GB (build 12 GB), medido al arrancar el servidor.
- VRAM a 32K de contexto con KV cache de 16 bits: 7,2 GB (build 8 GB) y 10,5 GB (build 12 GB).
- GPU recomendadas: cualquier GPU con al menos 8 GB para la build de 8 GB (por ejemplo RTX 3060 Ti, RTX 4060 Ti, RTX 3070) y al menos 12 GB para la build de 12 GB (RTX 4070, RTX 4080, RTX 4090, A100, H100).
- Cabe en GPU de consumo: sí, en ambas configuraciones según la VRAM indicada.
- Despliegue: llama.cpp con soporte de Flint (PR #30928 de ggml-org/llama.cpp) y su corrección de chat template (#30929); evaluado con el commit `36cbf415`. LM Studio y Ollama no han sido probados.
- Comando de referencia: `llama-server -m Flint-40B-A2.5B-8GB-REAP50-UD-IQ2_XXS.gguf -ngl 99 -c 32768 -ctk q8_0 -ctv q8_0 -fa on --temp 1.0 --top-p 0.95 --top-k 20`.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | HumanEval+ | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Flint-40B-A2.5B-8GB-GGUF (esta build) | 20,8B totales, 2,5B activos | 32K | 0,799 | Apache 2.0 | GGUF en Hugging Face |
| Flint Q8_0 (unsloth, referencia) | 20,8B totales, 2,5B activos | 32K | 0,927 | Apache 2.0 | GGUF en Hugging Face |
| Flint UD-IQ1_M (unsloth) | 20,8B totales, 2,5B activos | 32K | no disponible | Apache 2.0 | GGUF de 10,6 GB, no cabe en 8 GB |
| Flint UD-IQ2_XXS sin podar | 20,8B totales, 2,5B activos | 32K | no evaluado | Apache 2.0 | GGUF en Hugging Face |

No se dispone de datos de benchmarks de otros modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- Pérdida de precisión significativa en código: entre 12 y 13 puntos en HumanEval+ y MBPP+ frente al Q8_0, con intervalos de confianza que excluyen el cero.
- Respuestas que agotan el límite de tokens: las builds podadas razonan más tiempo y en algunos casos no terminan (4/164 y 16/378 en la build de 8 GB). Es necesario fijar un límite de tokens por respuesta.
- El modelo siempre razona y no tiene interruptor para desactivarlo, lo que incrementa el coste de inferencia y la latencia.
- La evaluación se limita a código: solo se midieron HumanEval+ y MBPP+, no hay datos de MMLU, GSM8K ni otras tareas.
- Idiomas soportados no documentados; no se puede garantizar calidad multilingüe.
- La poda se optimizó sobre una mezcla mayoritariamente de código; el rendimiento en chat general o tareas no relacionadas con código puede degradarse más que en los benchmarks publicados.
- Requiere una build específica de llama.cpp con soporte de Flint; LM Studio y Ollama no están probados.
- Riesgo de alucinación inherente al modelo base, no cuantificado en la información disponible.
- Licencia Apache 2.0 permite uso comercial, pero no se documentan sesgos conocidos del modelo base.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/anik-jha/Flint-40B-A2.5B-8GB-GGUF
- Modelo base: https://huggingface.co/RecursiveSI/flint
- Paper del método (Half the Experts, All the Code): https://arxiv.org/abs/2607.16721
- Workshop COLM 2026 on Efficient Reasoning: https://wdlctc.github.io/efficient-reasoning-2026/
- PR de llama.cpp con soporte de Flint: https://github.com/ggml-org/llama.cpp/pull/30928
- Corrección del chat template de Flint: https://github.com/ggml-org/llama.cpp/pull/30929
