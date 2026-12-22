# LaertesAI/Telemach-1.5B

## Resumen

Telemach 1.5B es un modelo especializado en generacion de codigo de 1.543.714.304 parametros (~1,5B) desarrollado por LaertesAI. Se construye como un ajuste fino (fine-tune) del modelo base Qwen/Qwen2.5-Coder-1.5B-Instruct, entrenado con tecnicas de aprendizaje por refuerzo verificable (GRPO y RLVR) a partir de retroalimentacion de tests unitarios y compiladores. Su proposito es ejecutarse de forma local y rapida dentro del arnes Penelope (escrito en Rust) o en flujos de trabajo de programacion ligeros e independientes.

El modelo emplea la arquitectura Qwen2 (transformer decoder-only) en precision bfloat16, con un tamano de repositorio de 3,1 GB. Su relevancia radica en que, con solo 1,5B de parametros, mejora a su propio modelo base en los benchmarks oficiales EvalPlus (HumanEval, HumanEval+, MBPP y MBPP+) y, segun la model card, supera en HumanEval+ a modelos mucho mayores como Llama-3.1-8B-Instruct o Codestral-22B. Esta disponible bajo licencia Apache 2.0 y soporta los idiomas ingles y aleman.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen2 (transformer decoder-only) |
| Parametros totales | 1.543.714.304 (~1,5B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | bfloat16 (pesos publicados); otras cuantizaciones no disponibles |
| Idiomas soportados | ingles (en), aleman (de) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

Telemach 1.5B parte de Qwen/Qwen2.5-Coder-1.5B-Instruct, un transformer decoder-only de la familia Qwen2. Sobre esa base se aplica un ajuste fino con GRPO (Group Relative Policy Optimization) y RLVR (Reinforcement Learning with Verifiable Rewards), utilizando como senal de recompensa la ejecucion de tests unitarios y la retroalimentacion de compiladores. Este enfoque de recompensa verificable penaliza las salidas que no pasan las pruebas deterministas, lo que explica las mejoras observadas en los benchmarks de codigo frente al modelo base.

La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron fases adicionales de RLHF o DPO. Tampoco se documentan innovaciones tecnicas como decodificacion especulativa o atencion lineal. El modelo se distribuye en bfloat16 y esta disenado para integrarse en el arnes Penelope, que descompone tareas en unidades de codigo enfocadas y verificables antes de invocar al modelo localmente.

## Capacidades

- Generacion de codigo en lenguajes de programacion habituales (Python, entre otros), orientada a funciones y modulos concretos.
- Razonamiento de programacion asistido por retroalimentacion verificable (tests unitarios y compiladores) durante el entrenamiento.
- Generacion de texto conversacional en formato chat (plantilla de chat de Qwen2).
- Especializacion en implementacion de modulos y funciones dentro de un arnes con compuertas de test deterministas.
- Soporte multilingue limitado a ingles y aleman.
- No se documenta soporte explicito de tool calling, function calling, agentes autonomos, vision, audio ni modo de razonamiento extendido (etiquetas think).

## Casos de uso

- Implementacion local de funciones y modulos en un arnes de tests: Telemach 1.5B genera el codigo de una unidad concreta (por ejemplo, una cache TTL thread-safe en Python) y un test determinista valida el resultado, lo que permite iterar sin depender de la nube.
- Reduccion de coste en pipelines hibridos local-nube: segun la model card, en una DAG de tres modulos (models -> storage -> service) el enfoque hibrido de Penelope con 8 de 8 slots rellenados localmente por Telemach 1.5B mantuvo 3/3 tareas aprobadas y redujo el consumo de tokens en la nube un 91,4% (de 56.977 a 4.890 tokens).
- Asistente de codigo en el editor para desarrolladores con GPU de consumo: al ocupar 2,9 GB en bfloat16, cabe en tarjetas de gama media y ofrece respuestas rapidas en tareas acotadas.
- Generacion de pruebas unitarias y pequenos scripts de automatizacion en entornos locales sin conexion a servicios externos.
- Prototipado rapido de utilidades de linea de comandos y funciones auxiliares en Python dentro de flujos de CI/CD con compuertas de test.
- Experimentacion en investigacion sobre RLVR y GRPO: el modelo sirve como referencia reproducible de ajuste fino con recompensas verificables sobre una base Qwen2.5-Coder-1.5B.
- Despliegue en entornos con restricciones de privacidad: al ejecutarse localmente bajo licencia Apache 2.0, el codigo del usuario no sale de la infraestructura propia.

## Benchmarks y rendimiento

Resultados oficiales EvalPlus con el runner `evalplus.evaluate --backend vllm --greedy` (temperatura 0,0, suites completas), comparados frente a su modelo base:

| Benchmark | Qwen2.5-Coder-1.5B-Instruct (base) | Telemach 1.5B | Delta |
|---|---:|---:|---:|
| HumanEval (164 tareas) | 70,1% (115/164) | 73,2% (120/164) | +3,1 pts |
| HumanEval+ (164 tareas) | 65,9% (108/164) | 68,3% (112/164) | +2,4 pts |
| MBPP (378 tareas) | 68,5% (259/378) | 72,5% (274/378) | +4,0 pts |
| MBPP+ (378 tareas) | 59,8% (226/378) | 65,1% (246/378) | +5,3 pts |

La model card afirma ademas que, en HumanEval+ estricto, Telemach 1.5B (68,3%) supera a Llama-3.1-8B-Instruct (~63,4%), Codestral-22B (63,3%) y DeepSeek-Coder-V2-Lite-Instruct (16B MoE, 64,6%), y que en MBPP+ (65,1%) supera a Llama-3.1-8B-Instruct (~56-58%). Estos datos comparativos provienen de la propia model card y no se han verificado de forma independiente en la informacion disponible.

Resultados de la evaluacion hibrida en Penelope:

| Tarea / configuracion | Aprobadas | Tokens en nube | Tokens locales | Ahorro en nube |
|---|---:|---:|---:|---:|
| DAG de 3 modulos (models -> storage -> service), solo nube | 3/3 | 56.977 | 0 | linea base |
| DAG de 3 modulos, Penelope hibrido (8/8 slots locales con Telemach 1.5B) | 3/3 | 4.890 | 2.544 | -91,4% |

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 2,9 GB en bfloat16 para los pesos; el consumo real anade la cache KV, que depende de la longitud de contexto (no documentada).
- GPU recomendadas: cualquier GPU con al menos ~4 GB de VRAM efectiva para bfloat16; se ejecuta con comodidad en RTX 3060, RTX 4060, RTX 4090, A100 y H100.
- Cabe en GPU de consumo: si, en tarjetas consumer de gama media con 6-8 GB o superiores; en GPUs mas pequenas seria necesario cuantizar (no se publican pesos GGUF ni cuantizaciones alternativas).
- Opciones de despliegue: transformers (ejemplo oficial en la model card); la evaluacion oficial se realizo con vLLM (`--backend vllm`); tambien es compatible con text-generation-inference y endpoints compatibles segun las etiquetas del repositorio. No se documenta soporte de llama.cpp ni Ollama.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | HumanEval+ | MBPP+ | Licencia | Disponibilidad |
|---|---|---:|---:|---:|---|---|
| Telemach 1.5B | ~1,5B | no disponible | 68,3% | 65,1% | Apache 2.0 | Hugging Face (LaertesAI) |
| Qwen2.5-Coder-1.5B-Instruct | ~1,5B | no disponible | 65,9% | 59,8% | Apache 2.0 | Hugging Face (Qwen) |
| Llama-3.1-8B-Instruct | 8B | no disponible | ~63,4% (segun model card) | ~56-58% (segun model card) | Llama 3.1 Community | Hugging Face (Meta) |
| DeepSeek-Coder-V2-Lite-Instruct | 16B MoE | no disponible | 64,6% (segun model card) | no disponible | DeepSeek License | Hugging Face (DeepSeek) |

Los datos de Llama-3.1-8B-Instruct y DeepSeek-Coder-V2-Lite-Instruct proceden de la model card de Telemach 1.5B; no se han contrastado con las fuentes originales en la informacion disponible.

## Limitaciones y advertencias

- El propio autor advierte de que el modelo esta pensado para generacion local rapida de codigo y para la implementacion de modulos o funciones enfocadas dentro de un arnes con compuertas de test, no como sustituto autonomo de un modelo frontera en refactorizaciones de arquitectura sobre multiples repositorios.
- Riesgo de alucinacion en tareas abiertas o de gran alcance: al tratarse de un modelo de 1,5B, la coherencia en contextos largos y tareas complejas es limitada.
- Idiomas soportados restringidos a ingles y aleman; no se garantiza un rendimiento adecuado en castellano.
- La longitud de contexto no esta documentada en la informacion disponible, lo que dificulta planificar despliegues con entradas extensas.
- No se publican cuantizaciones alternativas (GGUF, GPTQ, AWQ) ni pesos para motores como llama.cpp u Ollama, lo que limita el despliegue en hardware sin soporte de bfloat16.
- Los resultados comparativos frente a modelos de mayor tamano provienen de la model card del autor y no se han verificado de forma independiente.
- Licencia Apache 2.0: permite uso comercial sin restricciones adicionales conocidas, pero debe conservarse el aviso de licencia y la atribucion correspondiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/LaertesAI/Telemach-1.5B
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-Coder-1.5B-Instruct
- Telemach 7B (modelo hermano): https://huggingface.co/LaertesAI/Telemach-7B
- Nostos 0.6B (especialista en tool calling): https://huggingface.co/LaertesAI/Nostos-0.6B
- Arnes Penelope (Rust): https://github.com/LaertesAI/Penelope
