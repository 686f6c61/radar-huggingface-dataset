# maurosdrx/qwen3.5-4b-poker-sft

## Resumen

`maurosdrx/qwen3.5-4b-poker-sft` es un adaptador LoRA (rango 32 sobre todas las capas lineales) entrenado mediante supervised fine-tuning sobre el modelo base Qwen/Qwen3.5-4B. Su proposito es especifico: elegir la accion correcta en situaciones de No-Limit Hold'em descritas en el formato textual del dataset PokerBench (arXiv 2501.08328). Lo publica el usuario de Hugging Face maurosdrx el 21 de diciembre de 2026, bajo licencia Apache 2.0.

El adaptador resuelve un problema acotado pero bien definido: convertir una descripcion textual de una mano de poker en una accion discreta (fold, check, call o bet-raise, con importe cuando aplica). Con solo 210 pasos de entrenamiento (batch 128, aproximadamente el 25 % de una epoca sobre el conjunto de entrenamiento deduplicado y descontaminado de PokerBench), alcanza 77,99 de exact match (EM) y 80,82 de action accuracy (AA) en el conjunto de test oficial de 11.000 situaciones, cifras cercanas al Llama-3-8B fine-tuned del paper (78,26 EM / 80,64 AA) y muy por encima de GPT-4 5-shot (53,55 EM / 65,54 AA).

Su relevancia actual es doble: por un lado, demuestra que un modelo de 4.000 millones de parametros con un LoRA ligero (el repositorio ocupa 0,3 GB) puede igualar a un 8B fine-tuned en una tarea de decision estructurada; por otro, incluye un agente de arena 6-max y un checkpoint publico en Tinker, lo que permite reproducir el entrenamiento y evaluar el modelo sin GPU propia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (rango 32) sobre Qwen/Qwen3.5-4B; arquitectura del modelo base no disponible en la informacion proporcionada |
| Parametros totales | 4.000 millones en el modelo base (Qwen3.5-4B); parametros del adaptador no disponibles |
| Parametros activos | No disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (los pesos del adaptador se publican en safetensors; el modelo base admite las cuantizaciones que soporte Qwen3.5-4B) |
| Idiomas soportados | Ingles (la model card declara `language: en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (adaptador PEFT/LoRA); el modelo base se carga por separado |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA de rango 32 aplicado a todas las capas lineales del modelo base Qwen/Qwen3.5-4B. El entrenamiento se realizo con supervised fine-tuning sobre el conjunto de entrenamiento de PokerBench, deduplicado y descontaminado, durante 210 pasos con batch de 128, lo que equivale a aproximadamente el 25 % de una epoca. La perdida se calcula unicamente sobre la respuesta (no sobre el prompt), y el prompt se renderiza con la plantilla de chat propia del modelo base con `enable_thinking=False`, es decir, sin modo de razonamiento extendido. El entrenamiento se ejecuto en la plataforma Tinker de Thinking Machines.

La innovacion practica del proyecto no esta en la arquitectura, sino en el pipeline completo que lo acompana: el repositorio `poker-agent` incluye el codigo de entrenamiento, las evaluaciones, una arena 6-max donde el modelo juega partidas en vivo y un modulo `arena_agent/translate.py` que convierte una mesa 6-max en directo al formato textual de PokerBench. Ademas, el checkpoint esta publicado en Tinker (`tinker://425ea225-9ef2-516d-81e0-f51869b7a7a1:train:0/sampler_weights/sft-qwen3.5-4b-210-final`), de modo que cualquier usuario con cuenta de Tinker puede hacer sampling sin GPU (una partida de arena de 100 manos cuesta menos de un centimo de dolar).

## Capacidades

- Generacion de texto orientada a decision: el modelo responde con una unica accion (`fold`, `check`, `call` o `bet-raise`), e importe cuando la accion lo requiere, a partir de una descripcion textual de una situacion de No-Limit Hold'em.
- Interpretacion de situaciones de poker en el formato textual de PokerBench: posiciones, stacks, cartas comunitarias, historial de apuestas y pot.
- Razonamiento sobre spots preflop y postflop: el adaptador obtiene 87,4 de EM en preflop y 68,6 en postflop sobre el test oficial.
- Integracion con un agente de arena 6-max: el repositorio proporciona el cliente que conecta el modelo a una mesa en vivo y traduce cada situacion al formato de entrenamiento.
- Inferencia sin GPU mediante la API de Tinker: el checkpoint es publico y se puede muestrear con `tinker.ServiceClient().create_sampling_client(...)`.
- Generacion determinista recomendada: la evaluacion se hizo con decodificacion greedy y `max_new_tokens=16`, `do_sample=False`.
- Capacidades del modelo base (Qwen3.5-4B) como generacion general de texto, tool calling o multilingue: no estan documentadas para este adaptador en la informacion proporcionada, y el fine-tuning puede haber degradado las capacidades generales fuera del dominio del poker.

## Casos de uso

- Evaluacion de agentes de decision en juegos imperfectos: el modelo sirve como baseline fine-tuned de 4B frente a modelos mucho mayores (GPT-4 5-shot) en el benchmark PokerBench, con un coste de inferencia muy bajo.
- Investigacion academica sobre SFT de dominios estructurados: el repositorio incluye el pipeline completo (datos deduplicados, LoRA rango 32, 210 pasos) y permite reproducir el experimento y variar hiperparametros.
- Agente de poker en arena 6-max: con `python -m arena_agent --url http://ARENA_IP:8000 --join CODE --name your-name` el modelo juega partidas en vivo contra otros agentes, usando por defecto este checkpoint.
- Bot de asistencia para entrenamiento de jugadores: dado un spot descrito en texto, el modelo devuelve la accion recomendada por las etiquetas del solver de PokerBench, util como segunda opinion en sesiones de estudio.
- Prototipado de sistemas de decision con LLM pequenos: sirve como ejemplo de como un adaptador de 0,3 GB sobre un modelo de 4B puede igualar a un 8B fine-tuned en una tarea con espacio de salida reducido.
- Demostraciones sin hardware propio: cualquiera con cuenta de Tinker puede muestrear del checkpoint y ejecutar partidas de arena por menos de un centimo de dolar cada 100 manos.
- Generacion de datos sinteticos de spots de poker: el modelo puede etiquetar situaciones nuevas con acciones consistentes con el formato de PokerBench para construir datasets de entrenamiento adicionales.

## Benchmarks y rendimiento

Resultados en el conjunto de test oficial de PokerBench (11.000 situaciones), con decodificacion greedy y modo thinking desactivado. La puntuacion global es la media de preflop y postflop, como en el paper. EM = exact match de accion e importe; AA = action accuracy (fold / check / call / bet-raise).

| Modelo | EM | AA | EM preflop | EM postflop |
|---|---|---|---|---|
| Este adaptador (210 pasos) | 77,99 | 80,82 | 87,4 | 68,6 |
| Llama-3-8B fine-tuned (paper) | 78,26 | 80,64 | 80,1 | 76,52 |
| GPT-4 5-shot (paper) | 53,55 | 65,54 | 55,0 | 52,18 |

Lectura de los datos: el adaptador iguala al Llama-3-8B fine-tuned en puntuacion global (77,99 frente a 78,26 EM; 80,82 frente a 80,64 AA) con la mitad de parametros, pero su rendimiento es mas desigual: es claramente superior en preflop (87,4 frente a 80,1) e inferior en postflop (68,6 frente a 76,52). No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- El adaptador en si ocupa 0,3 GB en disco; el modelo base Qwen/Qwen3.5-4B debe cargarse aparte. La VRAM total depende de la precision del modelo base, cuyo dato no esta disponible en la informacion proporcionada.
- La evaluacion del autor se ejecuto con `device_map="auto"`, lo que permite repartir el modelo entre GPU y CPU segun la memoria disponible.
- Opcion sin GPU: muestreo remoto en Tinker mediante el checkpoint publico, con coste por uso (menos de un centimo de dolar por partida de arena de 100 manos).
- Opciones de despliegue: la model card muestra el flujo con `peft` y `transformers` (`PeftModel.from_pretrained`); no se documentan vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput estimados: no disponibles.
- GPU recomendadas: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento PokerBench (EM) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este adaptador (Qwen3.5-4B + LoRA) | 4B base + adaptador 0,3 GB | No disponible | 77,99 (global) | Apache 2.0 | Hugging Face y Tinker |
| Llama-3-8B fine-tuned (paper) | 8B | No disponible | 78,26 (global) | Licencia de Llama 3 | Paper; pesos no publicados en la informacion disponible |
| GPT-4 5-shot (paper) | No disponible | No disponible | 53,55 (global) | Propietaria | API de OpenAI |

El adaptador ofrece paridad de rendimiento global con el Llama-3-8B fine-tuned del paper a la mitad de parametros, con mejor preflop y peor postflop, y con licencia Apache 2.0 mas permisiva. GPT-4 5-shot queda muy por detras en esta tarea, lo que confirma que el fine-tuning especifico domina al prompting en dominios estructurados.

## Limitaciones y advertencias

- Entrenado para imitar las etiquetas de solver de PokerBench, no para ganar dinero: partidas de arena de 100 manos son demasiado cortas para distinguir habilidad de suerte.
- Dependencia fuerte del formato de entrada: el modelo responde mejor cuando la mesa se describe exactamente como en PokerBench; el repo proporciona `arena_agent/translate.py` para traducir una mesa 6-max en vivo a ese formato, y se espera un juego mas debil en situaciones alejadas de los datos de entrenamiento.
- Desigualdad preflop/postflop: 87,4 de EM en preflop frente a 68,6 en postflop, muy por debajo del 76,52 del Llama-3-8B fine-tuned en postflop.
- Entrenamiento corto: 210 pasos equivalen a aproximadamente el 25 % de una epoca; el modelo no ha visto el conjunto completo.
- Idioma: el adaptador esta entrenado en ingles (`language: en`); el comportamiento en castellano no esta documentado.
- Capacidades generales del modelo base: el fine-tuning puede degradar las habilidades generales de generacion, razonamiento y codigo de Qwen3.5-4B fuera del dominio del poker; no se han publicado evaluaciones al respecto.
- Sesgos y alucinaciones: no hay informacion disponible sobre sesgos especificos ni tasas de alucinacion; en este dominio, el riesgo principal es devolver una accion valida pero incorrecta, no texto inventado, dado que la salida esperada es una accion.
- Uso comercial: la licencia Apache 2.0 permite uso comercial sin restricciones adicionales conocidas; conviene verificar que el modelo base Qwen/Qwen3.5-4B mantenga la misma licencia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/maurosdrx/qwen3.5-4b-poker-sft
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Dataset PokerBench: https://huggingface.co/datasets/RZ412/PokerBench
- Paper PokerBench (arXiv): https://arxiv.org/abs/2501.08328
- Repositorio de codigo, entrenamiento, evaluaciones y arena 6-max: https://github.com/maurosdr-x/poker-agent
- Plataforma Tinker: https://thinkingmachines.ai/tinker/
