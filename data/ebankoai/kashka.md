# EbankoAI/kashka

## Resumen

Kashka es un modelo de generacion de texto en ruso derivado de ruGPT3 Medium (arquitectura GPT-2 con 355.871.744 parametros), que fue ajustado por su autor original para funcionar como una pequena modelo conversacional con personalidad de "gato" destinada a un bot de Discord. El modelo original se aloja en el repositorio GitHub cryzzone/Kashka, y la ficha que nos ocupa (EbankoAI/kashka) es un espejo no oficial que redistribuye los pesos publicos en formato safetensors estandar de Hugging Face.

Su relevancia practica es limitada, pero documental: permite cargar un modelo conversacional ruso pequeno directamente con `transformers` y ejecutarlo en CPU, ademas de contar con cuantizaciones GGUF en un repositorio hermano (EbankoAI/kashka-gguf) para despliegue ligero con llama.cpp. No existe informacion sobre licencia ni sobre datos de entrenamiento, y el propio espejo advierte de que la calidad del modelo es baja: el autor original describe que puede insultar, inventar hechos y responder de forma incoherente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GPT-2 (transformer autoregresivo, decoder-only), base ruGPT3 Medium |
| Parametros totales | 355.871.744 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | F32 en safetensors originales; GGUF F16, Q8_0, Q6_K, Q5_K_M, Q4_K_M, Q3_K_M, Q2_K en EbankoAI/kashka-gguf |
| Idiomas soportados | ruso (tag `russian` en la model card) |
| Licencia | no disponible (el espejo no concede licencia; el repositorio original carece de fichero de licencia) |
| Formato de pesos | safetensors (F32, 1.423.517.184 bytes, SHA-256 `7455eeb6b1e9ac856a68a308afbf5f6ace0ed2daa32c8418dfc037b61eae2be8`), GGUF en el repo hermano |

## Arquitectura y entrenamiento

El modelo parte de ai-forever/rugpt3medium_based_on_gpt2, un transformer decoder-only de estilo GPT-2 con 355,9 millones de parametros, adaptado al ruso sobre el vocabulario/merges de GPT-2. Sobre esa base, el autor original (cryzzone) realizo un ajuste adicional (rama canon -> bridge segun el README) para especializarla como personaje conversacional de gato para un bot de Discord.

No se publican en la informacion disponible detalles sobre el dataset de entrenamiento original de ruGPT3 Medium (numero de tokens, composicion), ni sobre el procedimiento de ajuste de Kashka ( volumen de datos, uso de RLHF/DPO o fine-tuning supervisado). El espejo indica explicitamente que no se incluyen datos de entrenamiento.

## Capacidades

- Generacion de texto libre en ruso, orientada a conversacion breve y de personaje.
- Uso como chatbot de respuesta corta en un contexto de Discord (la tarea original).
- Ejecucion en CPU gracias a su tamano reducido (355 M de parametros).
- Disponibilidad de cuantizaciones GGUF (desde F16 hasta Q2_K) para entornos sin GPU.
- Soporte estandar de Hugging Face `transformers` (`AutoModelForCausalLM`, `AutoTokenizer`) y compatibilidad declarada con text-generation-inference.
- No se documentan capacidades de tool calling, function calling, razonamiento multi-paso, agentes, vision, audio ni modo pensamiento.

## Casos de uso

- Bot conversacional de Discord en ruso: el modelo fue entrenado especificamente como personaje "gato" para este escenario; su tamano permite desplegarlo en servidores modestos sin GPU.
- Prototipado rapido de interfaces conversacionales en ruso: sirve para validar pipelines de `transformers` o `text-generation-inference` antes de sustituir por un modelo mayor.
- Ejecucion local y offline en CPU: las cuantizaciones Q4_K_M/Q5_K_M en GGUF permiten generar texto en portatiles sin GPU para pruebas o demos educativas.
- Generacion de respuestas cortas en entornos de bajo presupuesto: adecuado cuando se prioriza coste y latencia de arranque frente a calidad.
- Material docente para estudiar el ajuste de un modelo GPT-2 pequeño a un dominio conversacional concreto.
- Linea base de comparacion en experimentos de evaluacion de modelos pequenos en ruso, junto con la familia ruGPT3.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada en F32 (pesos originales): aproximadamente 1,42 GB de pesos, mas estado de ejecucion y KV cache; en la practica alrededor de 2 GB de memoria total.
- En cuantizaciones GGUF: Q8_0 ~ 0,4 GB, Q5_K_M ~ 0,25-0,3 GB, Q4_K_M ~ 0,2 GB, Q2_K ~ 0,15 GB (estimaciones orientativas; no figuran cifras oficiales en la informacion proporcionada).
- Cabe con holgura en cualquier GPU consumer (GTX 1060, RTX 2060, RTX 3060, RTX 4090) y tambien en CPU.
- Opciones de despliegue: `transformers`, llama.cpp (via GGUF), text-generation-inference (declarado como compatible); no se documenta soporte especifico en vLLM u Ollama.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Kashka (EbankoAI/kashka, espejo) | 355,9 M | no disponible | no disponible | Hugging Face (espejo) y GitHub original |
| ai-forever/rugpt3medium_based_on_gpt2 | ~355 M | no disponible | no disponible en esta ficha | Hugging Face (modelo base oficial) |
| ai-forever/rugpt3small_based_on_gpt2 | ~125 M (dato no verificado en esta ficha) | no disponible | no disponible en esta ficha | Hugging Face |
| ruGPT3 Large (ai-forever) | ~760 M (dato no verificado en esta ficha) | no disponible | no disponible en esta ficha | Hugging Face |

La comparativa de rendimiento frente a estos modelos no esta disponible en la informacion proporcionada; Kashka es un fine-tuning de ruGPT3 Medium orientado a un unico caso de uso conversacional.

## Limitaciones y advertencias

- Calidad baja reconocida por el autor original: el modelo puede insultar, inventar hechos y responder de forma incoherente.
- Riesgo elevado de alucinacion y deriva en conversaciones multi-turno.
- No se documentan la longitud de contexto soportada ni el comportamiento fuera de respuestas cortas.
- Solo ruso; no hay evidencia de capacidades multilingues.
- Licencia no disponible: el espejo no otorga derechos y el repositorio original carece de fichero de licencia, por lo que el uso comercial queda en una zona juridica incierta y debe consultarse con el autor original.
- El repositorio es un espejo no oficial y no vinculado al autor; conviene verificar la integridad con el SHA-256 publicado antes de desplegarlo.
- No se incluyen datos de entrenamiento, lo que impide auditar sesgos o procedencia.
- No apta para produccion en tareas sensibles (atencion al cliente real, informacion factual, moderacion) sin supervision adicional.

## Enlaces

- Repositorio Hugging Face (espejo): https://huggingface.co/EbankoAI/kashka
- Cuantizaciones GGUF: https://huggingface.co/EbankoAI/kashka-gguf
- Fuente original en GitHub: https://github.com/cryzzone/Kashka
- Modelo base ruGPT3 Medium: https://huggingface.co/ai-forever/rugpt3medium_based_on_gpt2
