# anik-jha/Flint-v1.1-8GB-GGUF

## Resumen

Flint-v1.1-8GB-GGUF es una compilación cuantizada y podada del modelo RecursiveSI/flint-v1.1, publicada por el usuario anik-jha. Se trata de un modelo de mezcla de expertos (MoE) de aproximadamente 20.850 millones de parámetros totales, del que se ha eliminado el 50% de los expertos de cada capa mediante la técnica REAP para reducir su huella de memoria hasta hacerlo caber en una GPU de 8 GB. El resultado es un archivo GGUF de 6,1 GB que, con contexto de 32.768 tokens y caché KV en 8 bits, ocupa 6,8 GB de VRAM.

El problema que resuelve es concreto: el archivo cuantizado más pequeño del modelo original sin podar (UD-IQ2_XXS de unsloth) pesa 11,1 GB, demasiado para una GPU de consumo de 8 GB incluso antes de reservar espacio para la conversación. La poda de expertos permite ejecutar el modelo completo en hardware asequible manteniendo entre el 79,5% y el 90,8% de la puntuación de referencia del archivo de 8 bits sin podar en pruebas de código.

La relevancia actual radica en que demuestra una vía práctica para desplegar modelos MoE de gran tamaño en GPUs de consumo, sacrificando selectivamente capacidad en lugar de precisión. La compilación está orientada específicamente a código: los expertos conservados se seleccionaron con texto mayoritariamente de programación, y solo se midieron capacidades de código.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE); 47 capas principales con 256 expertos por capa, 6 activos por token |
| Parametros totales | 20.848.267.040 (modelo base); tras poda del 50% de expertos, aproximadamente la mitad de los parámetros de expertos (los expertos son el 95% del total) |
| Parametros activos | 6 expertos por capa de los 128 conservados (originalmente 6 de 256) |
| Longitud de contexto | 32.768 tokens (probado); 16.384 tokens con menor uso de VRAM |
| Tipos de cuantizacion | GGUF con cuantización UD-IQ2_XXS (2 bits) para la build de 8 GB; UD-Q3_K_XL (3 bits) para la build de 12 GB; caché KV en q8_0 u 16 bits |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos con 47 capas principales. Cada capa contiene un pool de 256 subredes expertas y, para cada token, el modelo activa únicamente 6 expertos de ese pool. Los expertos constituyen el 95% de los parámetros totales del modelo, lo que explica que la poda de expertos sea la palanca efectiva para reducir tamaño.

La compilación aplica la técnica REAP (expert pruning) sobre el archivo de 8 bits de unsloth. Para seleccionar qué expertos conservar se procesaron 6,4 millones de tokens a través del archivo de 8 bits sin podar, registrando la contribución de cada experto. El corpus de selección se compuso de 2.047 conversaciones en el formato de chat propio de Flint: 35% instrucciones de código, 30% chat general, 17,5% registros de sesiones de agentes de código y 17,5% conversaciones de uso de herramientas (function calling); además se incluyeron 768 respuestas de razonamiento generadas por el propio Flint v1.1. Cada experto recibió una puntuación REAP basada en la dependencia del modelo respecto a él y en la magnitud de su contribución, y se conservaron los 128 mejores de cada capa (llama.cpp exige el mismo número por capa). Los pesos restantes son copias byte a byte del archivo de unsloth. No se dispone de información sobre los datos de entrenamiento originales del modelo base ni sobre si se aplicó RLHF o DPO.

## Capacidades

- Generación de texto y razonamiento: el modelo siempre razona antes de responder; su plantilla de chat no incluye un interruptor para desactivar este comportamiento. Emite etiquetas think en sus respuestas.
- Generación de código en Python y resolución de problemas de programación competitiva, evaluado en HumanEval+, MBPP+ y LiveCodeBench.
- Uso de herramientas y function calling: el corpus de selección de expertos incluyó conversaciones de tool-use, por lo que la capacidad se preserva parcialmente.
- Sesiones de agentes de código: se incluyeron registros de sesiones de agentes en la selección de expertos.
- Conversación multi-turno con contexto largo de hasta 32.768 tokens.
- Capacidades multilingües: no disponible.
- Capacidades de visión o audio: no disponibles.

## Casos de uso

- Asistencia de programación en estación de trabajo local: con 6,8 GB de VRAM a 32K de contexto, el modelo cabe en una GPU de 8 GB y puede ejecutarse junto al entorno de desarrollo para autocompletar, explicar y refactorizar código sin depender de la nube.
- Agentes de código autónomos en hardware de consumo: los registros de sesiones de agentes formaron parte del corpus de selección de expertos, y el soporte de tool calling permite integrarlo en bucles de agente que editan archivos, ejecutan tests y corrigen errores.
- Generación de tests unitarios en pipelines de CI: el modelo puede generar casos de prueba para funciones Python; su rendimiento en HumanEval+ (134 de 164 problemas resueltos) lo hace viable para tareas de verificación acotadas.
- Resolución de problemas de programación competitiva y entrevistas técnicas: con 108 de 130 problemas resueltos en LiveCodeBench, es adecuado para practicar algoritmos y estructuras de datos con razonamiento paso a paso.
- Prototipado de asistentes conversacionales con contexto largo: la ventana de 32K tokens permite mantener conversaciones extensas o procesar documentos de código completos en una sola pasada.
- Despliegue en entornos con restricciones de privacidad: al ejecutarse íntegramente en local con llama.cpp, el código y los datos no salen de la máquina, lo que encaja en entornos con requisitos de confidencialidad.
- Educación y experimentación con técnicas de poda de modelos: los archivos de selección de expertos y el registro de procedencia incluidos en el repositorio permiten reproducir y estudiar el proceso de poda REAP.

## Benchmarks y rendimiento

Resultados publicados en la model card. Cada problema se respondió una vez, con margen para 32.768 tokens de razonamiento y respuesta. Los porcentajes son relativos a la puntuación del archivo de 8 bits sin podar.

| Prueba | Q8_0 sin podar (39,4 GB) | UD-IQ2_XXS sin podar (11,1 GB) | Build 8 GB | Build 12 GB |
|---|---|---|---|---|
| HumanEval+ (164 problemas Python) | 153 | 145 | 134 (87,6%) | 136 (88,9%) |
| MBPP+ (378 problemas Python) | 298 | 290 | 237 (79,5%) | 245 (82,2%) |
| LiveCodeBench (130 problemas de concurso) | 119 | 123 | 108 (90,8%) | 112 (94,1%) |

La build de 8 GB conserva entre el 79,5% y el 90,8% de la puntuación de referencia con aproximadamente una sexta parte del tamaño. Frente al archivo de 2 bits sin podar del que se cortó, la poda cuesta 11 problemas en HumanEval+, 53 en MBPP+ y 15 en LiveCodeBench a la misma precisión.

## Requisitos de hardware

- VRAM estimada: 6,8 GB con contexto de 32K y caché KV en 8 bits; 7,2 GB con caché KV en 16 bits a 32K; 6,5 GB con contexto de 16K y caché KV en 8 bits.
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM para la build de 8 GB; la build de 12 GB requiere 10,0 GB (32K, KV 8 bits) o 10,5 GB (32K, KV 16 bits).
- Cabe en GPUs de consumo de 8 GB, como la RTX 3060 Ti, RTX 3070, RTX 4060 Ti de 8 GB o RTX 4060 de 8 GB. No se especifican modelos concretos probados.
- Opciones de despliegue: llama.cpp, versión b11803 o superior (primera con soporte para Flint); verificado con el commit 36cbf415. LM Studio y Ollama no han sido probados según la model card.
- Comando de referencia: `llama-server -m Flint-v1.1-8GB-REAP50-UD-IQ2_XXS.gguf -ngl 99 -c 32768 -ctk q8_0 -ctv q8_0 -fa on --temp 1.0 --top-p 0.95 --top-k 20`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | HumanEval+ | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Flint-v1.1-8GB-GGUF (esta build) | ~20,8B totales (50% de expertos podados) | 32.768 | 134/164 | Apache 2.0 | GGUF en Hugging Face |
| Flint-v1.1 2-bit UD-IQ2_XXS sin podar | ~20,8B totales | 32.768 | 145/164 | Apache 2.0 | GGUF de unsloth |
| Flint-v1.1 8-bit Q8_0 sin podar | ~20,8B totales | 32.768 | 153/164 | Apache 2.0 | GGUF de unsloth |

No se dispone de datos de benchmarks frente a modelos de otros desarrolladores en la información proporcionada.

## Limitaciones y advertencias

- La poda degrada el rendimiento: la build de 8 GB no alcanza el umbral autoimpuesto del 80% en MBPP+ (237 frente a 238,4 necesarios), y pierde 11 problemas en HumanEval+, 53 en MBPP+ y 15 en LiveCodeBench respecto al archivo de 2 bits sin podar.
- Solo se midieron capacidades de código; el rendimiento en otras tareas (chat general, matemáticas, multilingüe) no está evaluado y puede haberse degradado de forma no medida al seleccionar expertos con texto mayoritariamente de código.
- Riesgo de repetición en respuestas largas: en una prueba de 200 peticiones con respuestas limitadas a 8.192 tokens, 48 respuestas de la build de 8 GB quedaron atrapadas repitiendo texto; añadir `--presence-penalty 0.5` lo redujo a 21. La build de 12 GB no se probó para este problema.
- El modelo siempre razona antes de responder y no hay forma de desactivarlo desde la plantilla de chat, lo que incrementa el consumo de tokens y la latencia.
- Es obligatorio limitar la longitud de respuesta con `max_tokens` o `-n` para evitar generaciones descontroladas.
- Sesgos conocidos: no disponible.
- Riesgo de alucinación: no cuantificado en la información disponible, pero es un riesgo inherente a los modelos generativos.
- Idiomas soportados: no disponible; no se garantiza un rendimiento multilingüe.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero debe conservarse el aviso de licencia y la atribución correspondiente.
- Compatibilidad limitada: requiere llama.cpp b11803 o superior; LM Studio y Ollama no han sido probados.
- El repositorio incluye un archivo de selección de expertos y un registro de procedencia, pero no se documentan los datos de entrenamiento originales del modelo base.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/anik-jha/Flint-v1.1-8GB-GGUF
- Modelo base: https://huggingface.co/RecursiveSI/flint-v1.1
- Referencia del paper citado en los tags (arXiv:2607.16721): https://arxiv.org/abs/2607.16721
- Repositorio de llama.cpp: https://github.com/ggml-org/llama.cpp
