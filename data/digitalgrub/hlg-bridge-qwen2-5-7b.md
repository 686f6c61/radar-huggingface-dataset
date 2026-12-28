# Digitalgrub/hlg-bridge-qwen2.5-7b

## Resumen
`hlg-bridge-qwen2.5-7b` es un puente (bridge) de generacion latente hamiltoniana (Hamiltonian Latent Generation, HLG) de nivel 2, desarrollado por Digitalgrub, que se acopla sobre un modelo base `Qwen/Qwen2.5-7B-Instruct` completamente congelado. No es un modelo de lenguaje independiente: anade 14.283.329 parametros entrenables (el 0,19 % de los 7.600 millones del modelo base) mediante una cross-attention de prefijo con compuerta e inicializacion a cero, y se distribuye como un bundle de 0,1 GB con esquema `bme.hlg.bridge/1`.

Su proposito es mejorar el razonamiento matematico y algoritmico en varias etapas sin tocar los pesos del modelo original. El autor reporta incrementos notables en GSM8K (+10,4 puntos porcentuales en Pass@1 y +11,1 pp en Pass@3) y MATH-500 (+14,8 pp en Pass@1 y +19,2 pp en Pass@3) frente al forward plano del base, con significacion estadistica corregida por McNemar exacto. La aportacion es relevante en 2026 porque presenta una alternativa de bajo coste (entrenamiento en 1x NVIDIA L40S 48 GB durante 326 minutos) a un fine-tuning completo o a un merge de pesos, ademas de permitir acoplar, desconectar o intercambiar el puente en caliente segun la tarea.

El entrenamiento se ha hecho sobre 102.791 tareas multidominio descontaminadas, consumiendo 6.426 pasos en 2 epocas. La distribucion esta orientada a razonamiento, no a formatos estrictos: en HumanEval (164 problemas) el puente en postura Guarded reduce el rendimiento del modelo (13,4 % Pass@1 frente a 53,0 % del forward plano), por lo que el autor recomienda desacoplarlo o cambiar a un puente especializado en esquemas para tareas de JSON estricto y completado literal de docstrings.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Puente HLG (Hamiltonian Latent Generation) de cross-attention de prefijo con compuerta, integrado con ODE riemanniano BAOAB, saltation y verifier guardado; el modelo base subyacente es un transformer Qwen2.5-7B-Instruct congelado |
| Parametros totales | 7,6 mil millones en el modelo base congelado (0,19 % corresponden a los pesos del puente: 14.283.329 parametros entrenables) |
| Parametros activos | No disponible (no es un modelo MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | apache-2.0 |
| Formato de pesos | Bundle HLG con esquema `bme.hlg.bridge/1` (SHA-256 de los pesos: `198743331ee7617446764c4a574003b44740cf368fccf75a4b780701c015f8a7`). Repo de 0,1 GB |

## Arquitectura y entrenamiento
El puente se implementa como una cross-attention de prefijo con compuertas inicializadas a cero, por lo que su efecto sobre el modelo base es nulo al arranque y se aprende iterativamente. Segun el autor, el metodo combina un integrador ODE riemanniano BAOAB con un mecanismo de saltation y una postura de guardia evaluada por un verifier (`Guarded`). El modelo base, `Qwen/Qwen2.5-7B-Instruct`, permanece completamente congelado durante todo el entrenamiento, lo que evita da&#241;os de capacidad en el modelo y permite conservar el inventario original de pesos.

El entrenamiento cubre 2 epocas (6.426 pasos) sobre 102.791 tareas multidominio descontaminadas, lo que comprende el corpus matematico y algoritmico etiquetado como `corpus-math` en el bundle. Se ha ejecutado en 1x NVIDIA L40S de 48 GB durante 326,3 minutos. El autor no documenta si se ha empleado RLHF, DPO u otra fase de alineamiento adicional en el puente; si el base ya la incorpora, se hereda del modelo Qwen original. El bundle admite tres posturas fijas de dial (Sport, Balanced y Guarded) caracterizadas por el barrido Bamenda 360° de 30 muestras x 4, con `latent_spread_monotonic = True` y una secuencia `Sport 0.6110 -> Balanced 0.5277 -> Guarded 0.4726`.

## Capacidades
- Razonamiento matematico en varias etapas: mejoras verificadas en GSM8K y MATH-500 estrictamente en postura Guarded.
- Generacion de codigo con verificacion: soporta `verifier` y `max_attempts` en la API, pensado para tareas de razonamiento algoritmico (MBPP).
- Postura configurable: dial Sport / Balanced / Guarded con dispersion latente monotona.
- Desacople y hot-swap: el puente se puede desconectar o sustituir por otro especializado sin reiniciar el modelo base.
- Hereda del base las capacidades de instruccion de Qwen2.5-7B-Instruct: chat multi-turno, tool calling y function calling, generacion de codigo, matematica elemental y multilingue.
- No se documentan capacidades de vision, audio ni thinking mode adicionales.

## Casos de uso
- Razonamiento matematico de varios pasos: usar el puente en postura Guarded con `verifier` y `max_attempts=3` para resolver problemas de GSM8K, donde se reporta 68,0 % Pass@1 frente a 57,6 % del base.
- Aritmetica avanzada y algebra: aplicar en MATH-500 con la misma postura (31,4 % Pass@1 frente a 16,6 %), validando el resultado final con `#### <number>` como separador.
- Generacion algorismica con verificacion: integrar en pipelines donde se dispone de un verifier deterministico (por ejemplo, ejecucion en sandbox de codigo) para filtrar las respuestas de MBPP (51,0 % Pass@1 frente a 44,8 %).
- A/B testing de estrategias de decodificacion: usar el dial Sport/Balanced/Guarded para medir sensibilidad a la postura latente manteniendo temperatura y prompts fijos, sin cambiar el modelo subyacente.
- Investigacion sobre ODE riemanniano y saltation: replicar el articulo `VSR-2026-HLG-I` con el bundle `bme.hlg.bridge/1` y la implementacion `hlg.wrap_hf_model`.
- Despliegue con puente conmutable: en un servidor que atiende tareas mixtas, acoplar un puente matematico para dominios matematicos y desacoplarlo por defecto para tareas de formato estricto (JSON) y completado literal (docstrings).
- Evaluacion comparativa de tecnicas de adaptacion: comparar el coste de un puente de 14,3 M de parametros entrenado en 326 min frente a un LoRA o un fine-tuning completo del base.

## Benchmarks y rendimiento
Resultados oficiales sobre el conjunto de validacion retenido de 3.024 problemas (Pass@1 y Pass@3) comparando forward plano, Best-of-3 y HLG Guarded, con McNemar exacto @3:

| Benchmark (`n`) | Forward plano (Pass@1) | Best-of-3 (Pass@1 / Pass@3) | HLG Guarded (Pass@1 / Pass@3) | McNemar exacto (HLG vs Bo3 @3) |
|---|---|---|---|---|
| GSM8K (`1.319`) | 57,6 % | 55,2 % / 74,6 % | 68,0 % (+10,4 pp) / 85,7 % (+11,1 pp) | 202 vs 55, p = 6,40e-21 |
| MATH-500 (`500`) | 16,6 % | 16,8 % / 27,8 % | 31,4 % (+14,8 pp) / 47,0 % (+19,2 pp) | 111 vs 15, p = 2,79e-19 |
| MBPP (`500`) | 44,8 % | 46,6 % / 68,2 % | 51,0 % (+6,2 pp) / 67,8 % | 40 vs 42, p = 0,91 |
| JSON-541 (`541`) | 67,5 % | 68,6 % / 82,1 % | 42,3 % / 66,5 % | 35 vs 119, p = 6,59e-12 |
| HumanEval (`164`) | 53,0 % | 53,7 % / 76,8 % | 13,4 % / 24,4 % | 8 vs 94, p = 9,43e-20 |

No se han publicado resultados de MMLU ni de benchmarks multilingues en la informacion disponible. El detalle por tarea muestra que el puente ayuda en razonamiento matematico (GSM8K, MATH-500) y ligeramente en MBPP, pero deteriora gravemente JSON-541 y HumanEval en postura Guarded; recomienda desacoplarlo o sustituirlo para tareas de formato estricto.

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible en la informacion proporcionada. El entrenamiento se hizo en 1x NVIDIA L40S 48 GB, pero el puente anade solo 14,3 M de parametros al base, por lo que la VRAM vendra determinada por la cuantizacion de Qwen2.5-7B-Instruct; no se publican cifras concretas.
- GPU recomendadas: L40S 48 GB validada para entrenamiento. Para inferencia, no disponible por parte del autor.
- Ajuste en consumer GPU: no disponible.
- Opciones de despliegue: la libreria oficial `hlg` via `hlg.wrap_hf_model(model, tokenizer, bridge_path=..., posture=...)` sobre transformers. No se mencionan vLLM, llama.cpp, Ollama ni TGI como soportados en la informacion disponible.
- Latencia y throughput: no disponibles. El autor informa de la duracion de entrenamiento (326,3 min en 6.426 pasos) pero no de inferences por segundo ni tokens/s en despliegue.

## Comparativa con modelos similares
No hay modelos equivalentes publicados con la misma combinacion de HLG + base Qwen2.5-7B-Instruct. La tabla siguiente compara contra el propio base y contra alternativas habituales de la categoria 7B (datos de base segun la tabla de benchmarks anterior; el resto no disponible en esta ficha):

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `Qwen/Qwen2.5-7B-Instruct` (base) | 7,6 B | no disponible en esta ficha | GSM8K 57,6 %, MATH-500 16,6 %, HumanEval 53,0 % (Pass@1, medicion del autor) | apache-2.0 | disponible en Hugging Face |
| `Digitalgrub/hlg-bridge-qwen2.5-7b` | 7,6 B + 14,3 M | no disponible | GSM8K 68,0 %, MATH-500 31,4 %, HumanEval 13,4 % (Pass@1, HP Guarded) | apache-2.0 | disponible en Hugging Face (bundle de 0,1 GB) |
| Alternativas 7B tipo llama o mistral | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias
- El puente en postura Guarded degrada el rendimiento en tareas de formato y codigo: HumanEval cae de 53,0 % a 13,4 % y JSON-541 de 67,5 % a 42,3 % en Pass@1. Es obligatorio desacoplarlo o cambiar de postura para esas tareas.
- Es un bundle de adaptacion, no un modelo autonomo: requiere el modelo base `Qwen/Qwen2.5-7B-Instruct` y la libreria `hlg` para ejecutarse.
- Los resultados son de un unico evaluador (el autor) sobre un conjunto retenido de 3.024 problemas; no hay replicacion independiente documentada.
- El bundle usa un esquema propio (`bme.hlg.bridge/1`) y una postura guardada por verifier externo; el rendimiento depende del verifier que se suministre.
- El repo pesa solo 0,1 GB; conviene verificar el SHA-256 de los pesos (`198743331ee7617446764c4a574003b44740cf368fccf75a4b780701c015f8a7`) antes de integrarlo.
- No se documentan idiomas soportados (heredados de Qwen2.5, pero no declarados).
- No se documentan sesgos, tasas de alucinacion, ni evaluaciones de seguridad en la informacion disponible. Se recomienda tratarlo como prototipo de investigacion y anadir un verifier y filtros de salida en produccion.
- La licencia apache-2.0 permite uso comercial, pero el funcionamiento del puente sobre el base congelado depende igualmente de la licencia del base (Qwen2.5-7B-Instruct, apache-2.0).

## Enlaces
- Hugging Face: https://huggingface.co/Digitalgrub/hlg-bridge-qwen2.5-7b
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-7B-Instruct
- Repositorio de codigo y paper (`VSR-2026-HLG-I`): https://github.com/Digitalgrub/Hamiltonian-Latent-Generation
- Informacion adicional: no disponible
