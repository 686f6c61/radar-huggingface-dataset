# duynht/gemma-4-26b-a4b-swarm-orchestrator

## Resumen

`duynht/gemma-4-26b-a4b-swarm-orchestrator` es un adaptador LoRA (rango 64, alpha 128) publicado por el usuario duynht sobre el modelo base `google/gemma-4-26B-A4B-it`. Su proposito no es resolver problemas por si mismo, sino actuar como orquestador de un enjambre de modelos mas potentes: reparte lotes de cuatro problemas de matematicas de competicion entre workers externos (DeepSeek V4.1 Flash y gpt-oss-120b, servidos via Nebius Token Factory y OpenRouter), ejecuta Python cuando lo necesita y entrega una respuesta final por problema. Es una submission a la competicion White Circle Halo, pista `ft-gemma`.

El interes tecnico esta en el metodo de entrenamiento: GRPO con entorno (environmental GRPO de Halo) en dos fases, primero 35 pasos de GRPO plano y despues 13 pasos con una politica fija de referencia dentro de cada grupo de 8 episodios, de forma que el lider aprende a igualar o superar una regla heuristica buena. Sobre 22 lotes de validacion de AIME y HMMT 2025-2026, el adaptador pasa de 0,417 (sin entrenar) a 0,583, mientras que la regla fija alcanza 0,852.

El adaptador solo tiene sentido dentro de su entorno de enjambre, con su system prompt y sus herramientas (`solve`, `run_python`, `submit`); fuera de ese contexto no aporta ninguna capacidad nueva al modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer MoE `google/gemma-4-26B-A4B-it` |
| Parametros totales | no disponible (adaptador de 0,2 GB; el modelo base tiene 26B en el nombre) |
| Parametros activos | no disponible (el sufijo A4B del base sugiere ~4B activos, sin confirmar) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 64 y alpha 128 aplicado a las proyecciones q, k, v y o del modelo base Gemma 4 26B-A4B, que segun la nomenclatura es un transformer con mezcla de expertos. El entrenamiento usa GRPO con entorno (environmental GRPO de Halo) en dos ejecuciones: 35 pasos de GRPO plano y 13 pasos adicionales en los que cada grupo de 8 episodios incluye un episodio generado por una regla fija (tres problemas a DeepSeek y uno a gpt-oss). El lider nunca observa si la respuesta de un worker era correcta, solo el resultado final del lote.

El entorno de tarea impone un presupuesto de 24 unidades y 8 turnos por lote, con tres herramientas: `solve` (delegacion a workers), `run_python` (ejecucion de codigo) y `submit` (entrega de una respuesta por problema). El dataset de entrenamiento es `duynht/swarm-math-batches`. El adaptador se sirve con vLLM usando `--enable-lora --max-lora-rank 64 --lora-modules swarm=duynht/gemma-4-26b-a4b-swarm-orchestrator --tool-call-parser gemma4 --reasoning-parser gemma4`.

## Capacidades

- Orquestacion multi-agente: decide que problemas delega a que worker y cuales resuelve o verifica por su cuenta.
- Tool calling sobre tres herramientas especificas (`solve`, `run_python`, `submit`), con parsers `gemma4` para llamadas a herramientas y para el modo de razonamiento.
- Ejecucion de codigo Python para calculos intermedios dentro del episodio.
- Razonamiento multi-paso acotado a 8 turnos y 24 unidades de presupuesto por lote de cuatro problemas.
- Capacidades matematicas heredadas del modelo base, pero el adaptador no las mejora: el objetivo es la coordinacion.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Vision, audio: no disponibles en la informacion proporcionada.

## Casos de uso

- Orquestacion de enjambres de modelos en matematicas de competicion: el adaptador reparte cada lote de cuatro problemas entre workers de distinta capacidad y consolida una respuesta por problema, aprovechando que los workers individuales (DeepSeek V4.1 Flash al 91%, gpt-oss-120b al 78%) superan al lider base (57%).
- Enrutamiento con presupuesto: en escenarios donde llamar a un modelo grande tiene coste, el lider decide que problemas merecen un worker fuerte y cuales puede resolver o verificar con Python, respetando el limite de 24 unidades por lote.
- Investigacion en RL para agentes: sirve como referencia reproducible de GRPO con entorno y de entrenamiento con politica fija de referencia dentro del grupo, util para estudiar como un modelo debil aprende a explotar modelos fuertes.
- Evaluacion de frameworks de tool calling: el adaptador es un banco de pruebas para parsers `gemma4` de vLLM, presupuestos de turnos y gestion de errores de herramientas.
- Generacion de datos sinteticos de trayectorias: las trazas de delegacion y ejecucion de Python producidas por el orquestador pueden usarse para destilar politicas de enrutamiento en modelos mas pequenos.
- Prototipado de sistemas multi-agente con LLM-as-router en pipelines de evaluacion de matematicas (AIME, HMMT), donde se necesita una politica que decida entre varios backends.

## Benchmarks y rendimiento

Resultados sobre 22 lotes retenidos de AIME y HMMT 2025 y 2026 (media de 3 semillas), segun la model card:

| Configuracion | Puntuacion |
|---|---|
| Modelo sin entrenar | 0,417 |
| Tras la primera ejecucion (35 pasos GRPO) | 0,451 |
| Tras 10 pasos de la segunda ejecucion | 0,523 |
| Este adaptador (13 pasos de la segunda ejecucion) | 0,583 |
| Regla fija de referencia (una ejecucion) | 0,852 |

La mejora del adaptador frente al modelo sin entrenar es de +0,167 por lote, con intervalo de confianza al 95% de +0,045 a +0,280. Como referencia de capacidad individual de los workers: DeepSeek V4.1 Flash resuelve el 91% de los problemas de evaluacion por si solo, gpt-oss-120b el 78% y Gemma 4 el 57%. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- El adaptador pesa 0,2 GB; el requisito real lo marca el modelo base `google/gemma-4-26B-A4B-it`.
- VRAM estimada para el base: no disponible en la informacion proporcionada; por tamano (26B totales, ~4B activos segun nomenclatura) es previsible que requiera al menos una GPU de 24-48 GB en cuantizacion, pero no hay dato confirmado.
- GPU recomendadas: no disponibles; el despliegue documentado es con vLLM, lo que apunta a GPUs de datacenter (A100, H100) o equivalentes.
- Cabe en consumer GPU: no disponible.
- Opciones de despliegue: vLLM con `--enable-lora --max-lora-rank 64` y parsers `gemma4`; no se documentan llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. El entorno externo anade latencia de red hacia Nebius Token Factory y OpenRouter.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en la tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `duynht/gemma-4-26b-a4b-swarm-orchestrator` | LoRA sobre 26B-A4B | no disponible | 0,583 en 22 lotes AIME/HMMT | apache-2.0 | Hugging Face, 30 descargas |
| `google/gemma-4-26B-A4B-it` (base sin adaptador) | 26B totales | no disponible | 0,417 en la misma evaluacion | no disponible | Hugging Face |
| Regla fija (3 problemas a DeepSeek, 1 a gpt-oss) | no aplica | no aplica | 0,852 en la misma evaluacion | no aplica | no aplica |
| DeepSeek V4.1 Flash (worker) | no disponible | no disponible | 91% en problemas individuales | no disponible | Nebius Token Factory |
| gpt-oss-120b (worker) | 120B | no disponible | 78% en problemas individuales | no disponible | OpenRouter |

## Limitaciones y advertencias

- El adaptador solo funciona dentro de su entorno de enjambre, con su system prompt y sus tres herramientas; fuera de ese contexto no aporta capacidad nueva al modelo base.
- Depende de servicios externos de pago (Nebius Token Factory y OpenRouter) para los workers; sin ellos el orquestador no puede delegar.
- El lider no observa la correccion de las respuestas de los workers, por lo que puede consolidar respuestas erroneas sin senal de error.
- La puntuacion (0,583) queda muy por debajo de la regla fija (0,852): el adaptador no iguala una heuristica sencilla en la tarea evaluada.
- La evaluacion se limita a 22 lotes de AIME y HMMT 2025-2026; no hay datos de generalizacion a otros dominios ni a otros idiomas.
- Riesgo de alucinacion y sesgos: no documentados en la informacion proporcionada.
- Licencia apache-2.0 para el adaptador, pero el uso comercial esta sujeto tambien a la licencia del modelo base `google/gemma-4-26B-A4B-it`, no disponible en esta ficha.
- El repositorio tiene 30 descargas y 0 likes; no hay evidencia de uso en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/duynht/gemma-4-26b-a4b-swarm-orchestrator
- Modelo base: https://huggingface.co/google/gemma-4-26B-A4B-it
- Codigo: https://github.com/duynht/halo/tree/swarm-tool-use/swarm-tool-use
- Writeup: https://huggingface.co/spaces/duynht/gemma-4-swarm-orchestrator
- Dataset de entrenamiento: https://huggingface.co/datasets/duynht/swarm-math-batches
