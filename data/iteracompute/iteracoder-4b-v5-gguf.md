# IteraCompute/IteraCoder-4B-v5-GGUF

## Resumen

IteraCoder-4B-v5-GGUF es la version cuantizada en formato GGUF del modelo IteraCoder-4B-v5 de IteraCompute, un modelo de generacion de texto de 4.326.350.848 parametros especializado en generacion de codigo y uso de herramientas, construido sobre Qwen/Qwen3.5-4B. El lanzamiento incluye tres niveles de cuantizacion (Q4_K_M, Q6_K y Q8_0) pensados para ejecucion local con Ollama, LM Studio y llama.cpp, con pesos en safetensors/GGUF y licencia Apache-2.0.

La relevancia de esta release radica en que el autor reporta mejoras sustanciales del modelo afinado frente a su base: 86,60% en EvalPlus HumanEval+ (frente a 53,66% del base, +32,94 puntos) y 87,66% en BFCL v3 de tool-use (frente a 86,45%), con un recorte del 70,8% en tokens de razonamiento (etiquetas think) en HumanEval+. El checkpoint cuantizado Q4_K_M ocupa solo 2,62 GiB, lo que permite desplegarlo en GPU consumer de 4 GB o portatiles de 8 GB.

El modelo es especialmente adecuado para pipelines de codigo asistida por agentes y function calling en entornos locales sin GPU de datacenter, y fue evaluado en BF16 con decodificacion greedy sobre una ventana de 32.768 tokens que el propio README ilustra con llama-cli (-c 32768).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer autoregresivo (base Qwen/Qwen3.5-4B, no se detalla si MoE o densa) |
| Parametros totales | 4.326.350.848 (~4,33B) |
| Parametros activos | No disponible (no indicado que sea MoE) |
| Longitud de contexto | 32.768 tokens (segun ejemplo llama-cli -c 32768; no se detalla maximo nativo) |
| Tipos de cuantizacion | GGUF: Q4_K_M (2,62 GiB), Q6_K (3,32 GiB), Q8_0 (4,29 GiB) |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (modelo base en HF en BF16/safetensors) |

## Arquitectura y entrenamiento

La arquitectura es un transformer autoregresivo derivado de Qwen/Qwen3.5-4B, del cual IteraCompute publico un checkpoint afinado (IteraCoder-4B-v5) que posteriormente se cuantiza a GGUF con relacion quantized respecto al base. El README del repositorio no detalla la composicion del dataset de entrenamiento ni el numero de tokens; la pencard menciona en el ecosistema del autor un pipeline en tres fases de SFT + ORPO + KL-RLVR aplicado a la familia IteraCoder, aunque no se detalla para esta version concreta cuantos pasos o tokens consumio cada etapa.

La innovacion destacable es el control del presupuesto de razonamiento: las pruebas oficiales miden una reduccion del 70,8% de tokens dentro de etiquetas think en HumanEval+ (de 2185,8 a 639,1 tokens de media) y una mejora en la tasa de cierre de dichas etiquetas (de 62,8% a 97,6%), lo que sugiere un entrenamiento orientado a acortar el razonamiento interno sin perder precision en codigo. Las evaluaciones del checkpoint BF16 se realizaron con decodificacion greedy (do_sample=False, max_new_tokens=4096), enable_thinking=True por defecto y backend vLLM sobre Tesla T4 en mitad de precision.

## Capacidades

- Generacion de codigo en lenguajes de programacion multiples (evaluado con EvalPlus HumanEval+ sobre 164 tareas).
- Tool calling y function calling con evaluacion oficial BFCL v3 sobre 1240 tareas, incluyendo llamadas simples, multiples, paralelas, paralelas-multiples y deteccion de irrelevancia.
- Razonamiento multi-paso con modo de pensamiento activado por defecto (etiquetas think) y cierre fiable de las mismas.
- Uso en pipelines conversacionales (tag conversational, pipeline text-generation).
- Compatibilidad con endpoints OpenAI habituales (tag endpoints_compatible).
- Capacidades multilingues: no disponible (el Hub no declara idiomas).
- No se anuncia vision, audio ni otras modalidades.

## Casos de uso

- Autocompletado y generacion de codigo en IDE local: el modelo puede ejecutarse via Ollama o llama.cpp con Q4_K_M (2,62 GiB) y ofrecer sugerencias de funciones y pruebas unitarias en 32k tokens de contexto sin salir del portatil.
- Agentes de tool calling en produccion: con 87,66% en BFCL v3 y buen comportamiento en splits paralelos (86,0%) e irrelevancia (85,4%), es adecuado para orquestar llamadas a API y funciones de forma fiable en un asistente con menos de 4 GB de VRAM.
- Asistencia de codigo dentro de CI/CD: el detector de irrelevancia de BFCL (85,4%) reduce llamadas erroneas cuando no hace falta invocar herramientas, algo util en revisiones automatizadas de pull requests.
- Razonamiento con presupuesto controlado: gracias a la reduccion del 70,8% en tokens de razonamiento, encaja en entornos con latencia estricta (chatbots tecnicos, autocompletado inline) donde no se puede pagar un modo think largo.
- Ejecucion offline en estaciones de trabajo sin GPU: con Q4_K_M via llama.cpp puede correr en CPU y servir como backend de un copiloto de desarrollo para equipos con requisitos de privacidad de datos.
- Prototipado con LM Studio: su compatibilidad con LM Studio y Ollama permite integrarlo en flujos de evaluacion y demos de desarrolladores sin infraestructura dedicada.

## Benchmarks y rendimiento

Datos del README (checkpoint BF16, decodificacion greedy, max_new_tokens=4096, vLLM half sobre Tesla T4):

| Benchmark | Tareas | Qwen3.5-4B (base) | IteraCoder-4B-v5 | Delta |
|---|---:|---:|---:|---:|
| EvalPlus HumanEval+ | 164 | 53,66% | 86,60% | +32,94 pp |
| BFCL v3 (Tool-Use AST) | 1240 | 86,45% | 87,66% | +1,21 pp |

Desglose BFCL v3: simple 90,0% (base 90,2%), multiple 91,5% (92,0%), parallel 86,0% (84,0%), parallel_multiple 83,5% (82,5%), irrelevance 85,4% (80,8%). Las metricas se midieron sobre el padre en BF16; los GGUF no tienen cifras propias publicadas.

## Requisitos de hardware

- Q4_K_M (2,62 GiB): apto para GPU de 4 GB o portatiles de 8 GB; ejecucion en CPU viable con llama.cpp.
- Q6_K (3,32 GiB): recomendado para GPU de 6 a 8 GB, calidad casi sin perdida en tareas de codigo.
- Q8_0 (4,29 GiB): recomendado para GPU de 8 GB o mas buscando maxima fidelidad GGUF.
- Backends soportados: llama.cpp, Ollama (ollama run hf.co/IteraCompute/IteraCoder-4B-v5-GGUF:Q4_K_M), LM Studio.
- Contexto de ejecucion en ejemplo del autor: 32768 tokens con llama-cli.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | HumanEval+ | BFCL v3 | Licencia | Disponibilidad |
|---|---:|---:|---:|---:|---|---|
| IteraCoder-4B-v5 (BF16) | 4,33B | 32.768 (ejemplo) | 86,60% | 87,66% | Apache-2.0 | Hugging Face |
| IteraCoder-4B-v5-GGUF | 4,33B | 32.768 (ejemplo) | no medido | no medido | Apache-2.0 | Hugging Face (GGUF para Ollama/llama.cpp) |
| Qwen/Qwen3.5-4B | ~4B | no disponible | 53,66% | 86,45% | no disponible | Hugging Face |
| IteraCoder-9B-v3 | 9B (no disponible detalle) | no disponible | no disponible | no disponible | no disponible | Hugging Face |
| IteraCoder-27B-v4 | 27B (no disponible detalle) | no disponible | no disponible | no disponible | no disponible | Hugging Face |

Los numeros de los modelos Qwen y de la propia familia IteraCoder provienen del README del autor; no se han verificado externamente en la informacion disponible.

## Limitaciones y advertencias

- Los benchmarks oficiales se midieron en el padre BF16; las cuantizaciones GGUF pueden degradar ligeramente la precision en codigo y tool calling (no hay cifras publicadas para los GGUF).
- Los bench compilan con 4096 tokens de presupuesto y modo think activado por defecto; desactivar el modo think podria cambiar la calidad.
- No se detallan idiomas soportados ni composicion del dataset, por lo que la cobertura multilingue fuera de ingles y de lenguajes de programacion no esta garantizada.
- Riesgo de alucinacion en APIs o funciones inexistentes: aunque el split de irrelevancia de BFCL es del 85,4%, aun hay un 14,6% de casos irrelevantes no detectados correctamente.
- Los datos de benchmarks preceden del propio autor y estan pendientes de verificacion independiente; no constan submissions publicas.
- Licencia Apache-2.0 permite uso comercial, pero conviene revisar las atribuciones de Qwen/Qwen3.5-4B base, cuya licencia no se detalla en la info proporcionada.
- Contexto maximo nativo no documentado; el ejemplo de llama-cli usa 32768, pero no se confirma si el modelo soporta mas o menos.
- No se detallan requisitos de VRAM para el contexto largo completo con KV cache; las cifras de 2,62 GiB/3,32 GiB/4,29 GiB corresponden solo a pesos.

## Enlaces

- Modelo GGUF: https://huggingface.co/IteraCompute/IteraCoder-4B-v5-GGUF
- Modelo base: https://huggingface.co/IteraCompute/IteraCoder-4B-v5
- Modelo base de origen: https://huggingface.co/Qwen/Qwen3.5-4B
- Plataforma IteraCompute: https://iteracompute.com/models/ y https://iteracompute.com/
- Documentacion API: https://iteracompute.com/docs.html
- IteraBot: https://iteracompute.com/harness/ y https://github.com/IteraCompute/IteraBot-Releases
- Repositorio de entrenamiento del pipeline: https://github.com/IteraCompute/iteracoder-4b-adaptive
- Repositorios relacionados: https://github.com/IteraCompute/qwen4-35b-a3b-quant y https://github.com/IteraCompute/agent-skills-mcp
- Modelos relacionados de la familia: https://huggingface.co/IteraCompute/IteraCoder-27B-v4 y https://huggingface.co/IteraCompute/IteraCoder-9B-v3
