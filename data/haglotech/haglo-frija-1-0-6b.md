# haglotech/haglo-frija-1-0.6b

## Resumen

Haglo Frija 1 · 0,6B es un modelo de lenguaje de 751.632.384 parámetros desarrollado por HAGLO (haglotech) como fine-tune completo de Qwen3-0.6B. Su propósito es traducir comandos de voz o texto en llamadas de servicio de Home Assistant (`light.turn_on`, `climate.set_temperature`, `cover.set_cover_position`, etc.) sobre la lista de dispositivos de una vivienda, en alemán e inglés. La arquitectura, el tokenizador y la plantilla de chat son los de Qwen3; HAGLO reentrenó todos los pesos sobre conversaciones de domótica.

El modelo destaca por su despliegue totalmente local: el autor declara 805 MB en formato GGUF y aproximadamente 0,8 s por comando en un Mac mini M4 con llama.cpp, lo que lo hace viable en hardware de consumo sin GPU dedicada. Se distribuye bajo licencia Apache-2.0, con pesos en `model.safetensors` (bf16) y en GGUF `Q8_0`, y está orientado a function calling de un único tool (`geraete_steuern`) con historial de conversación.

Su relevancia actual radica en ocupar un nicho muy concreto —asistentes de hogar offline con privacidad total— donde los modelos generalistas de 0,6B rinden peor por falta de especialización en el esquema de dispositivos y servicios de Home Assistant. No obstante, el autor reconoce debilidades en edificios grandes, peticiones ambiguas, negaciones y dialectos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3), fine-tune completo de Qwen/Qwen3-0.6B |
| Parametros totales | 751.632.384 (0,6 B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | GGUF Q8_0 (805 MB); safetensors en bf16 |
| Idiomas soportados | aleman (de), ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (bf16), GGUF (Q8_0) |

## Arquitectura y entrenamiento

Frija parte de Qwen3-0.6B (Alibaba Cloud / Qwen team, Apache-2.0) y conserva su arquitectura transformer decoder-only, tokenizador y plantilla de chat. HAGLO reentrenó todos los pesos sobre conversaciones de domótica en alemán e inglés, orientadas a la generación de llamadas de servicio de Home Assistant a partir de una lista de dispositivos con `entity_id`, nombre, área, estado y detalles.

El entrenamiento se centra en un único tool de function calling (`geraete_steuern`) que recibe un array de llamadas de servicio. El autor documenta en un repositorio público (`frija-training-data.md`) cómo se mantuvieron separados los datos de entrenamiento de los conjuntos de test de HomeCommand Bench. No se especifica el número de tokens de entrenamiento, la composición exacta del dataset ni si hubo fases de RLHF o DPO. El modelo base Qwen3 incorpora etiquetas think en su plantilla; no se detalla si Frija las conserva activas en el fine-tune.

## Capacidades

- Generación de llamadas de servicio de Home Assistant (encender/apagar luces, ajustar temperatura, mover persianas, etc.) a partir de comandos en lenguaje natural en alemán e inglés.
- Respuesta a preguntas sobre el estado del hogar a partir de la lista de dispositivos, sin ejecutar acciones.
- Mantenimiento del contexto conversacional para seguimientos del tipo "y en la cocina también".
- Function calling con un único tool (`geraete_steuern`) que devuelve un array de llamadas de servicio.
- Rechazo de acciones sensibles (cerraduras, puertas, portones, alarmas) cuando el system prompt incluye esa regla de seguridad.
- Comprensión de comandos breves, coloquiales o con erratas, según el system prompt recomendado por el autor.
- Capacidad de pedir aclaración cuando la petición es ambigua (aunque el autor señala que rara vez lo hace).
- No dispone de visión, audio ni modo de razonamiento extendido documentado.

## Casos de uso

- Asistente de voz local en Home Assistant: el modelo recibe la lista de entidades y el comando transcrito, y devuelve las llamadas de servicio adecuadas. Es adecuado porque está entrenado específicamente sobre el esquema de Home Assistant y funciona offline en un Mac mini M4 con ~0,8 s por comando.
- Control de climatización por habitación: comandos como "pon la calefacción a 21 en el dormitorio" se traducen en `climate.set_temperature` con la entidad correcta, aprovechando que el prompt incluye estado y detalles de cada termostato.
- Automatización de iluminación con seguimiento conversacional: el historial permite resolver "y en la cocina también" sin repetir el contexto completo, útil en conversaciones multi-turno de domótica.
- Preguntas de estado sin ejecución: "¿está abierta la persiana del salón?" se responde desde la lista de dispositivos sin invocar el tool, lo que reduce acciones accidentales.
- Despliegue en dispositivos de borde sin GPU: con GGUF Q8_0 de 805 MB cabe en Raspberry Pi, mini-PC o portátiles modestos mediante llama.cpp, Ollama o LM Studio, manteniendo los datos del hogar fuera de la nube.
- Filtro de seguridad previo a acciones críticas: integrado en un pipeline donde el modelo propone llamadas y una capa externa exige confirmación para cerraduras, portones y alarmas, tal como recomienda el autor.
- Evaluación comparativa de asistentes de hogar: el benchmark HomeCommand Bench 2.1 permite medir este modelo frente a otros en alemán e inglés con un protocolo reproducible.

## Benchmarks y rendimiento

Resultados declarados por el autor en HomeCommand Bench 2.1 (prompt estándar, lista completa de dispositivos, un tool, historial de conversación, temperatura 0). El índice HomeCommand y los niveles L1–L5 corresponden a viviendas de complejidad creciente (de apartamento a edificio de oficinas).

| Conjunto de test | HomeCommand Index | L1 | L2 | L3 | L4 | L5 | Errores críticos |
|---|---:|---:|---:|---:|---:|---:|---:|
| Alemán | 745 | 94,7 % | 93,6 % | 91,4 % | 77,6 % | 53,1 % | 1 |
| Inglés | 729 | 93,7 % | 93,0 % | 89,4 % | 72,9 % | 44,8 % | 2 |

El autor advierte que HAGLO desarrolla tanto el modelo como el benchmark, y que la separación entre entrenamiento y test se documenta en el repositorio. No se han publicado resultados de MMLU, HumanEval, GSM8K ni benchmarks generalistas en la información disponible.

## Requisitos de hardware

- VRAM estimada: inferior a 1 GB en GGUF Q8_0 (805 MB de pesos); aproximadamente 1,5 GB en bf16 con safetensors, más overhead de contexto.
- GPU recomendadas: no se especifican; el autor reporta ejecución en CPU (Mac mini M4) con llama.cpp.
- Cabe en GPU de consumo: sí, en cualquier GPU con 2 GB o más de VRAM (GTX 1050 Ti, RTX 3050, integradas con memoria compartida suficiente).
- Opciones de despliegue: llama.cpp, Ollama y LM Studio para GGUF; Transformers y vLLM para safetensors; compatible con text-generation-inference y endpoints compatibles según los tags del Hub.
- Latencia y throughput estimados: ~0,8 s por comando en Mac mini M4 con llama.cpp (dato del autor). No se publican cifras de throughput en tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Especialización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Haglo Frija 1 · 0,6B | 751.632.384 | no disponible | Domótica / Home Assistant, de/en | Apache-2.0 | Hugging Face (safetensors, GGUF) |
| Qwen/Qwen3-0.6B (base) | 0,6 B | no disponible en la información | Propósito general, multilingüe | Apache-2.0 | Hugging Face |
| Modelos generalistas de 0,5–1 B (p. ej. Llama 3.2 1B, Gemma 3 1B) | 0,5–1 B | variable | Propósito general | licencias propias | Hugging Face |

Frente a Qwen3-0.6B, Frija sacrifica capacidades generalistas a cambio de un rendimiento específico en comandos de hogar y un formato de tool calling fijado al esquema de Home Assistant. No se dispone de comparativas publicadas de Frija frente a otros asistentes de domótica en HomeCommand Bench más allá del leaderboard en bench.haglotech.com.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados explícitamente; al estar entrenado solo en alemán e inglés, no cubre otros idiomas.
- Riesgo de alucinación: el autor señala que en edificios muy grandes con cientos de dispositivos el modelo "adivina en lugar de filtrar", lo que puede producir llamadas a entidades incorrectas.
- Peticiones ambiguas: rara vez pide aclaración, pese a que el system prompt se lo indique.
- Negaciones y "todo excepto": manejo débil de construcciones negativas y de exclusiones.
- Dialectos y números escritos con palabras: rendimiento limitado según el autor.
- Errores críticos en portones: el benchmark registró errores críticos en portones (1 en alemán, 2 en inglés); el autor recomienda mantener siempre una confirmación externa al modelo para cerraduras, portones y alarmas.
- Licencia: Apache-2.0 permite uso comercial, pero se debe conservar el aviso de atribución a Qwen/Alibaba Cloud y a HAGLO (archivos LICENSE y NOTICE).
- Dependencia del prompt: el modelo espera el formato exacto del benchmark (system prompt con reglas, lista de dispositivos y un tool `geraete_steuern`); desviarse de ese formato puede degradar el rendimiento.
- Contexto: no se especifica la longitud máxima de contexto soportada en la información disponible, lo que dificulta planificar despliegues con listas de dispositivos muy extensas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/haglotech/haglo-frija-1-0.6b
- Licencia: https://huggingface.co/haglotech/haglo-frija-1-0.6b/blob/main/LICENSE
- Modelo base Qwen3-0.6B: https://huggingface.co/Qwen/Qwen3-0.6B
- Web de HAGLO: https://haglotech.com
- Benchmark HomeCommand: https://bench.haglotech.com
- Repositorio del benchmark: https://github.com/haglotech/homecommand-bench
- Documentación de separación de datos de entrenamiento: https://github.com/haglotech/homecommand-bench/blob/main/docs/frija-training-data.md
- Prompt en alemán: https://github.com/haglotech/homecommand-bench/blob/main/bench/prompt_de.txt
- Prompt en inglés: https://github.com/haglotech/homecommand-bench/blob/main/bench/prompt_en.txt
