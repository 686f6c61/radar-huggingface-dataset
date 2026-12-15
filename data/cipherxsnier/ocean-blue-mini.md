# cipherxsnier/ocean-blue-mini

## Resumen

Ocean Blue Mini v1 es un ajuste fino (fine-tuning) de Qwen/Qwen2.5-3B-Instruct, desarrollado por el usuario de Hugging Face cipherxsnier, y distribuido como un unico archivo GGUF de 4 bits (Q4_K_M) para su uso con llama.cpp en CPU. El modelo ha sido entrenado sobre 4.878 "lecciones verificadas" procedentes de un pipeline propio denominado Ocean Blue, que incluye respuestas cientificas validadas por codigo, respuestas de codigo de "open-teacher" que superaron sus tests, tareas de ensayo de codigo y respuestas de persona.

El modelo se presenta como la primera version de la familia Ocean Blue Mini y esta oficialmente superseded por ocean-blue-mini-wave1. Su relevancia es limitada: se trata de un modelo pequeno (3.086 millones de parametros) orientado a tareas de razonamiento y codigo, con una licencia restrictiva (Qwen Research License, solo uso no comercial) heredada del modelo base. La model card incluye ademas un sistema de "prueba firmada" (AgentProof) y enlaces a servicios de pago del autor, lo que conviene tratar con cautela.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen2.5-3B-Instruct) |
| Parametros totales | 3.085.938.688 (~3,09 mil millones) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF 4 bits (Q4_K_M) |
| Idiomas soportados | Ingles (en) |
| Licencia | Qwen Research License (solo uso no comercial) |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo parte de Qwen2.5-3B-Instruct, un transformer denso de 3.086 millones de parametros, y se ha ajustado sobre 4.878 lecciones verificadas generadas por el pipeline Ocean Blue del autor. Segun la model card, esas lecciones incluyen respuestas cientificas comprobadas mediante codigo, respuestas de codigo de un "open-teacher" que pasaron sus tests, tareas de ensayo de codigo y respuestas de persona. No se detalla el numero de tokens de entrenamiento, la composicion exacta del dataset, ni si se emplearon tecnicas como RLHF o DPO.

La innovacion tecnica destacable es el proceso de verificacion del propio modelo: la model card incorpora un anclaje criptografico (AgentProof) con un hash SHA-256 firmado en un registro publico, de modo que cualquien puede recomputar el hash y comprobarlo contra la entrada firmada. El modelo se distribuye unicamente como un GGUF cuantizado a 4 bits (Q4_K_M), pensado para ejecucion en CPU con llama.cpp.

## Capacidades

- Generacion de texto conversacional en ingles.
- Razonamiento y resolucion de problemas de codigo (el autor reporta mejoras en un banco propio de 300 problemas calificados por codigo).
- Generacion y ensayo de codigo (code rehearsal), segun el pipeline de entrenamiento.
- Respuestas de "persona" (estilo conversacional), segun el pipeline de entrenamiento.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso explicito.
- Capacidades multilingues limitadas al ingles.
- No se documenta vision, audio ni modo de razonamiento (thinking).

## Casos de uso

- Asistente de codigo en terminal: el modelo esta pensado para alimentar "Ocean Code", un agente de codigo de terminal del mismo autor; puede usarse via llama.cpp en CPU para autocompletar y explicar fragmentos de codigo en ingles.
- Prototipado rapido en CPU sin GPU: al ser un GGUF Q4_K_M de ~1,9 GB, permite ejecutar un modelo de 3B en equipos sin GPU para pruebas de concepto de generacion de texto.
- Generacion de respuestas cientificas basicas: el ajuste sobre respuestas cientificas validadas por codigo lo hace adecuado para preguntas de ciencias con verificacion automatica en entornos educativos no comerciales.
- Evaluacion de tecnicas de destilacion: util como caso de estudio de un pipeline de destilacion/verificacion (lecciones verificadas) sobre un modelo base pequeno.
- Banter de investigacion sobre verificacion de modelos: el mecanismo AgentProof permite experimentar con firmas criptograficas de model cards en flujos de auditoria.
- Chat conversacional ligero en ingles: para demos y pruebas de interfaz conversacional en entornos de investigacion, dado su caracter conversacional y su tamano reducido.

## Benchmarks y rendimiento

Los unicos datos disponibles son los publicados por el propio autor en su harness privado (no es un leaderboard publico):

| Modelo | Razonamiento (300 problemas calificados por codigo) | Codigo (harness del autor) |
|---|---|---|
| Qwen2.5-3B-Instruct (base) | 14,7 % | 44,0 % |
| Ocean Blue Mini v1 (30 nov 2026) | 23,3 % | 52,5 % |
| Ocean Blue Mini Wave 1 (2 dic 2026) | 31,3 % | 52,5 % |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el archivo GGUF Q4_K_M ocupa ~1,9 GB, por lo que cabe en memoria RAM de CPU y en GPUs con 2-4 GB de VRAM.
- GPU recomendadas: no disponibles; el modelo esta disenado para CPU via llama.cpp.
- Cabe en GPU de consumo: si, en cualquier GPU con al menos ~2-3 GB de VRAM (por ejemplo, GTX 1650, RTX 3050 o superiores), aunque el uso previsto es CPU.
- Opciones de despliegue: llama.cpp (llama-cli), y por extension cualquier runtime compatible con GGUF (llama.cpp, Ollama, etc.); no se mencionan vLLM ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Razonamiento (harness autor) | Codigo (harness autor) | Licencia |
|---|---|---|---|---|---|
| Ocean Blue Mini v1 | 3,09 B | No disponible | 23,3 % | 52,5 % | Qwen Research (no comercial) |
| Qwen2.5-3B-Instruct (base) | 3,09 B | No disponible | 14,7 % | 44,0 % | Qwen Research (no comercial) |
| Ocean Blue Mini Wave 1 | No disponible | No disponible | 31,3 % | 52,5 % | No disponible |

No se dispone de datos de otros modelos comparables (por ejemplo, Llama-3.2-3B o Phi-3-mini) en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo pequeno (3B): el propio autor advierte que puede equivocarse, a veces con confianza; hay que revisar el codigo antes de ejecutarlo.
- Licencia Qwen Research: uso no comercial unicamente; no apto para produccion comercial sin autorizacion.
- Solo ingles: no hay soporte multilingue documentado.
- Longitud de contexto no documentada.
- Datos de rendimiento provenientes de un harness privado del autor, no verificables de forma independiente.
- La model card incluye enlaces a servicios de pago y un sistema de "prueba firmada" del propio autor; conviene no interpretarlos como avales independientes.
- Modelo marcado como superseded por ocean-blue-mini-wave1; se recomienda usar la version mas reciente.
- Riesgo de alucinacion y sesgos no evaluados en la informacion disponible.

## Enlaces

- Hugging Face: https://huggingface.co/cipherxsnier/ocean-blue-mini
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-3B-Instruct
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen2.5-3B-Instruct/blob/main/LICENSE
- Version superseded (Wave 1): https://huggingface.co/cipherxsnier/ocean-blue-mini-wave1
- Ocean Code (agente de terminal): https://huggingface.co/cipherxsnier/ocean-code
- Verdicts del harness del autor: https://aioceanblue.com/weights/
- AgentProof (verificacion): https://aioceanblue.com/agentproof/
- Entrada firmada del modelo: https://aioceanblue.com/agentproof/log/l655zldwxdvwu
