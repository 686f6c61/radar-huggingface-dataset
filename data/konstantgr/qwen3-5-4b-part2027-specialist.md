# konstantgr/Qwen3.5-4B-part2027-specialist

## Resumen

Qwen3.5-4B-part2027-specialist es un ajuste fino especializado del modelo base Qwen/Qwen3.5-4B (4.539.265.536 parametros, licencia Apache 2.0), publicado por el autor konstantgr (Konstantin Grotov, JetBrains Research). El modelo esta entrenado especificamente para la tarea PART 2027 (Parameterized Argumentative Reasoning, ArgMining 2027 / EACL 2027), un benchmark de razonamiento argumentativo con semantica fundamentada (grounded semantics). Resuelve el problema de predecir el conjunto exacto de argumentos creibles (witnesses) y su etiqueta de ataque en puzzles de argumentacion, sin depender de un solver simbolico externo en el momento de la inferencia.

La innovacion clave es el uso de GRPO (Group Relative Policy Optimization) con un formato "code-then-trace": el modelo genera un bloque de codigo Python, luego traza la semantica en lenguaje natural y termina con una linea `Answer:` parseable. Un sandbox de Python ejecuta el codigo generado unicamente como recompensa durante el entrenamiento; en inferencia no se ejecuta codigo. El modelo pertenece a la submission oficial KG_1 de Team KG y esta disenado para caber en el limite de 8B parametros del shared task, con 4.54B parametros y licencia Apache 2.0. La longitud de contexto no esta explicita en la model card, aunque el ejemplo de uso configura `max_model_len=32768` en vLLM.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3.5-4B; detalles de atencion no disponibles) |
| Parametros totales | 4.539.265.536 (4.54B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la model card; el ejemplo de vLLM usa `max_model_len=32768` |
| Tipos de cuantizacion | No disponible (pesos en safetensors, dtype bfloat16 en el ejemplo) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 (pesos); demos en `demos.json` bajo CC BY-SA 4.0 por usar puzzles de `michiel/argpart` |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-4B y se entrena en tres etapas secuenciales: Stage 1 (≤35 palabras, 120 pasos), Stage 2 (21–50 palabras, 60 pasos) y Specialist (Task 2 unicamente, 45 pasos). Los datos de entrenamiento se componen de un 55% de PART local train (21–50 palabras mas replay de menor longitud) y un 45% de datos sinteticos de pesos abiertos (`oss_train_1200`, hasta 80 palabras), usando solo prompts de Task 2. El ajuste se realiza con GRPO y un perfil de recompensa `t2_strict` con pesos `(0.20, 0.60, 2.0, 0.10, 0.10)` y shaping de diferencia simetrica (`1.0` exacto, `0.30` con 1 nombre fuera, `0.10` con 2 nombres fuera, `0.0` en el resto), ademas de presupuestos de longitud v2.

La innovacion tecnica principal es el aprendizaje con "code-scaffolded RL": se entrena al modelo a escribir un bloque Python que codifica el diccionario de ataques y una funcion memoizada `believed(w)`, trazar la semantica fundamentada de abajo hacia arriba en lenguaje natural y cerrar con una linea `Answer:` parseable. El sandbox de Python ejecuta el codigo generado estrictamente como funcion de recompensa durante el entrenamiento. En inferencia no se ejecuta ningun codigo: las predicciones salen exclusivamente de las lineas `Answer:` escritas por el modelo, agregadas mediante votacion por auto-consistencia (mayoria simple para Task 1; mayoria >50% por witness para Task 2). La configuracion de inferencia recomendada es `K=8` en Test 1 y `K=16` en Tests 2–3, con `T=1.0`, `top_p=0.95`, `top_k=20`, `max_tokens=20480` y `enable_thinking=False`.

## Capacidades

- Generacion de texto en ingles con formato estructurado y parseable (lineas `Answer:`).
- Razonamiento argumentativo con semantica fundamentada: calculo de conjuntos de argumentos creibles (witnesses) y deteccion de ataques.
- Razonamiento multi-paso mediante trazas en lenguaje natural derivadas de un scaffold de codigo Python.
- Generacion de codigo Python auxiliar (diccionario de ataques y funcion `believed(w)`) integrado en la respuesta, aunque no se ejecuta en inferencia.
- Auto-consistencia por muestreo multiple (votacion por mayoria) para reducir varianza en la prediccion final.
- Modo conversacional y plantilla de chat de Qwen (con `enable_thinking=False` forzado).
- Soporte de tool calling y function calling: no disponible / no documentado.
- Capacidades de vision o audio: no disponibles.
- Capacidades multilingues: solo ingles documentado.

## Casos de uso

- Evaluacion en el shared task PART 2027: uso directo del modelo con los tres ejemplos few-shot de `demos.json` y agregacion por mayoria para reproducir los resultados oficiales (Claim F1 0.988 en Test 1, 0.932 en Test 2).
- Investigacion en razonamiento argumentativo: banco de pruebas para estudiar el efecto del RL con scaffold de codigo frente a invocar solvers simbolicos en inferencia.
- Generacion de trazas interpretables: el formato "code-then-trace" permite auditar el razonamiento del modelo paso a paso en tareas de argumentacion, util en entornos academicos y de verificacion.
- Deteccion de ataques en argumentos: dado un grafo de argumentos con relaciones de ataque, el modelo identifica que argumentos permanecen creibles, aplicable a analisis de debates y foros.
- Educacion y formacion en logica argumentativa: el modelo puede mostrar el calculo de semantica fundamentada de forma explicita, util para materiales docentes sobre ArgMining.
- Prototipado de sistemas de evaluacion de argumentacion: como componente de pipelines de investigacion que necesitan un baseline ligero (4.54B) con licencia permisiva y sin dependencia de API comercial.
- Clasificacion binaria de Claim (Task 1) con votacion mayoritaria: util para etiquetar rapidamente conjuntos de puzzles de argumentacion con un modelo que cabe en hardware modesto.

## Benchmarks y rendimiento

Resultados oficiales de PART 2027 reportados en la model card (1.000 puzzles por test; Claim = Task 1 macro-F1, Exact = Task 2 strict accuracy, Witness = Task 2 mean per-puzzle witness F1):

| Sistema | Test 1 Claim F1 | Test 1 Exact | Test 1 Witness F1 | Test 2 Claim F1 | Test 2 Exact | Test 2 Witness F1 | Test 3 Claim F1 | Test 3 Exact | Test 3 Witness F1 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Base Qwen3.5-4B (1 muestra greedy) | 0.748 | 0.258 | 0.652 | 0.643 | 0.034 | 0.170 | 0.351 | 0.001 | 0.015 |
| KG_1 Specialist (este modelo) | 0.988 | 0.964 | 0.996 | 0.932 | 0.322 | 0.805 | 0.631 | 0.002 | 0.254 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 9 GB en bfloat16 para los 4.54B parametros, mas el espacio del KV cache; con cuantizacion 8 bits o 4 bits (no documentada por el autor) se reduciria a unos 5 GB y 3 GB respectivamente.
- GPU recomendadas: A100 40/80 GB, H100 80 GB o L40S para servir con vLLM y `max_model_len=32768`; RTX 4090 24 GB para un unico proceso con contexto mas corto.
- Cabe en GPU de consumo: si, en GPU con 16–24 GB en bfloat16; en 8–12 GB con cuantizacion (no documentada por el autor).
- Opciones de despliegue: el autor documenta vLLM (ejemplo oficial con `max_model_len=32768`, `dtype="bfloat16"`); llama.cpp, Ollama o TGI no se mencionan en la model card.
- Latencia y throughput: no disponibles; el ejemplo usa `K=8` o `K=16` muestras por prompt, lo que multiplica coste por auto-consistencia, con `max_tokens=20480`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en PART 2027 | Licencia | Disponibilidad |
|---|---:|---|---|---|---|
| Qwen3.5-4B (base) | 4.54B | No disponible | Test 1 Claim F1 0.748 / Test 2 Exact 0.034 | Apache 2.0 | Hugging Face |
| Qwen3.5-4B-part2027-specialist (este) | 4.54B | No disponible (vLLM 32768 en ejemplo) | Test 1 Claim F1 0.988 / Test 2 Exact 0.322 | Apache 2.0 | Hugging Face |
| Otros modelos del shared task PART 2027 | No disponible | No disponible | No disponible | No disponible | No disponible |

La unica comparativa publicada en la informacion disponible es frente al modelo base Qwen3.5-4B, con mejoras sustanciales en Test 1 (Claim F1 0.748 → 0.988; Exact 0.258 → 0.964; Witness F1 0.652 → 0.996), Test 2 (Claim F1 0.643 → 0.932; Exact 0.034 → 0.322; Witness F1 0.170 → 0.805) y Test 3 (Claim F1 0.351 → 0.631; Witness F1 0.015 → 0.254). En Test 2 Exact y Test 3 Exact los valores absolutos siguen siendo bajos (0.322 y 0.002), lo que sugiere margen de mejora.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados; el modelo hereda los sesgos de Qwen3.5-4B y del corpus PART, cuyo impacto no se ha analizado.
- Riesgo de alucinacion: el modelo genera codigo y trazas en lenguaje natural que pueden ser incorrectos; la fiabilidad depende de la agregacion por mayoria con `K=8`–`K=16` muestras, lo que no garantiza correccion.
- Limitacion de idioma: solo ingles documentado; no se garantiza comportamiento en castellano u otros idiomas.
- Restriccion de licencia: pesos Apache 2.0, pero `demos.json` usa puzzles de `michiel/argpart` bajo CC BY-SA 4.0, por lo que su reutilizacion debe cumplir esa licencia (atribucion y share-alike).
- Caveat de produccion: el ejemplo requiere `enable_thinking=False`; activar el modo thinking puede degradar el formato `Answer:`. Ademas, el modelo esta especializado exclusivamente en Task 2 (y Task 1 via prompts binary), no es un modelo generalista de chat.
- El sandbox de Python solo se usa en entrenamiento: si se reutiliza el modelo fuera de PART 2027, el scaffold de codigo no aporta ejecucion real y las trazas pueden ser inconsistentes con el codigo escrito.
- Rendimiento bajo en Test 3 Exact (0.002): no apto para escenarios donde se exija exactitud estricta en el conjunto de witnesses.
- Repo de 18.2 GB con pesos safetensors en bfloat16; no se documentan versiones cuantizadas (GGUF, AWQ, GPTQ) para despliegue ligero.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/konstantgr/Qwen3.5-4B-part2027-specialist
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Dataset de los puzzles de las demos: https://huggingface.co/datasets/michiel/argpart
- Citacion: Grotov, K. (2027). "KG at PART 2027: Code-Scaffolded Reinforcement Learning for Argumentative Reasoning", Proceedings of the Workshop on Argument Mining (ArgMining 2027).
