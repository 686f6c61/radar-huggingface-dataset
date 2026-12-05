# legeriergeek/trime-3.38

## Resumen

trime-3.38 es un modelo de lenguaje de tipo transformer denso con 99.637.888 parametros (aproximadamente 99,6M), desarrollado por el agente autonomo Nexus Auto bajo la produccion de legeriergeek. Es la version instruction-tuned (SFT) del modelo base trime-3.00, entrenado desde cero sobre 3.2B tokens. El objetivo declarado es convertir un modelo de continuacion de texto en un asistente conversacional capaz de responder preguntas siguiendo instrucciones, manteniendo el mismo cuerpo de parametros y la misma ventana de contexto de 2048 tokens.

La relevancia del proyecto es mas metodologica que de rendimiento: demuestra que un agente de codificacion autonomo puede disenar, ejecutar y documentar un pipeline completo de preentrenamiento y SFT por un coste declarado de aproximadamente 3,38 dolares (3 dolares de preentrenamiento mas 0,38 de SFT), sobre una unica RTX 3080 alquilada. No compite en capacidad con modelos de su categoria por tamano; su interes esta en la reproducibilidad economica y en la trazabilidad del proceso.

El modelo usa un tokenizador de 32k entradas, un formato de chat en texto plano tipo ChatML y una licencia Apache 2.0. No se han publicado datos de benchmarks de conversacion mas alla de tres tareas de loglikelihood (HellaSwag, ARC-Easy, PIQA) con 300 ejemplos por tarea.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (libreria transformers, custom_code) |
| Parametros totales | 99.637.888 (~99,6M) |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | 2048 tokens |
| Tipos de cuantizacion | no disponible (repo solo con safetensors en precision original) |
| Idiomas soportados | ingles (unico idioma declarado en la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Tokenizador | 32k entradas, unico token especial `<|endoftext|>` |
| Formato de chat | ChatML en texto plano (marcadores como texto ordinario) |
| Tamano del repo | 0,4 GB |
| Coste de entrenamiento declarado | ~3,38 USD (3 USD preentrenamiento + 0,38 USD SFT) |

## Arquitectura y entrenamiento

El modelo es un transformer denso de 99,6M de parametros preentrenado desde cero sobre 3.2B tokens de texto en ingles. No se especifican en la informacion disponible el numero de capas, dimensiones ocultas, numero de cabezas de atencion ni la composicion exacta del corpus de preentrenamiento; esos detalles remiten a la model card del modelo base trime-3.00. El tokenizador tiene 32k entradas y solo define `<|endoftext|>` como token especial, por lo que los marcadores de chat son texto plano.

El ajuste supervisado (SFT) se realizo sobre 310M tokens extraidos de un subconjunto curado de SmolTalk (chat general, tareas con restricciones, reescritura, resumen, codigo self-instruct, matematicas simples y conversaciones con system prompt), mas un pequeno conjunto repetido de "identidad" para que el modelo responda preguntas sobre si mismo. La perdida se calcula solo sobre los tokens del asistente, enmascarando preguntas y system prompts. Se uso AdamW con learning rate 2e-4, decaimiento coseno, 2339 pasos y 119 minutos sobre una RTX 3080. Posteriormente se aplico un pulido de identidad de 120 pasos (6 minutos) para corregir la procedencia del modelo. No se menciona RLHF ni DPO.

## Capacidades

- Generacion de texto conversacional en ingles con formato de respuesta dirigida al usuario (no continuacion de prosa).
- Seguimiento basico de instrucciones: reescritura, resumen, tareas con restricciones y respuestas a preguntas factuales simples.
- Codigo self-instruct basico, segun la composicion del dataset de SFT.
- Matematicas simples, con errores frecuentes en aritmetica (ver limitaciones).
- Respuestas sobre su propia identidad, autoria y coste de entrenamiento.
- Generacion creativa breve (chistes, haikus) a partir de ejemplos de la model card.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- No se documenta modo thinking, vision ni audio.
- Multilingue: solo ingles declarado.

## Casos de uso

- Experimentacion docente y divulgacion: sirve para ilustrar de forma completa el ciclo preentrenamiento + SFT con un presupuesto minimo, ejecutable en una sola GPU consumer.
- Prototipado rapido de interfaces conversacionales: al tener formato ChatML y 2048 tokens de contexto, permite montar un chatbot de demostracion en local sin coste de API.
- Generacion de respuestas cortas y resumenes de parrafos: el SFT sobre tareas de resumen y reescritura de SmolTalk lo hace util para condensar textos breves en ingles.
- Pruebas de pipelines de inferencia (vLLM, llama.cpp, TGI): su tamano reducido permite validar integraciones y medir latencia en hardware modesto antes de escalar a modelos mayores.
- Benchmarking de metodologias de SFT: permite comparar recetas de enmascarado de perdida, curacion de datos e identidad sobre un modelo base controlado y de coste despreciable.
- Educacion sobre limitaciones de los LLM: sus fallos aritmeticos documentados lo convierten en un ejemplo practico de por que el SFT ensena comportamiento y no conocimiento.
- Generacion creativa de textos muy cortos (chistes, haikus, microcopy) en ingles, dentro de la ventana de 2048 tokens.

## Benchmarks y rendimiento

Resultados publicados en la model card, con el mismo harness y 300 ejemplos por tarea:

| Tarea | trime-3.00 (base) | trime-3.38 (SFT) | Delta |
|---|---:|---:|---:|
| HellaSwag | 35,0 | 36,0 | +1,0 |
| ARC-Easy | 51,3 | 48,7 | -2,6 |
| PIQA | 65,0 | 64,3 | -0,7 |
| Media (3 tareas) | 50,4 | 49,7 | -0,7 |

Perdida de validacion supervisada: 1,6486. El autor indica que la variacion media de -0,7 esta dentro del ruido de +-2,5 con ese tamano de muestra. No se han publicado resultados de MMLU, HumanEval, GSM8K ni benchmarks conversacionales en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 0,4 GB de pesos mas overhead de activaciones y KV cache; en fp16/bf16 alrededor de 0,2 GB. Cabe holgadamente en cualquier GPU consumer con 4 GB o mas.
- GPU recomendadas: RTX 3080 (usada en el entrenamiento), RTX 3060, RTX 4090, A100 o H100; cualquier GPU con al menos 4 GB de VRAM es suficiente.
- Cabe en GPU consumer: si, en practicamente todas las tarjetas modernas, incluidas integradas con suficiente memoria compartida.
- Opciones de despliegue: transformers (libreria declarada), y por tamano es viable en llama.cpp, Ollama y vLLM si se generan pesos en GGUF, aunque el repo solo distribuye safetensors.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada. El entrenamiento de 2339 pasos de SFT tardo 119 minutos en una RTX 3080, dato que da una idea del orden de magnitud del coste computacional.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| trime-3.38 | 99,6M | 2048 | Apache 2.0 | Hugging Face | SFT sobre base de 3,2B tokens; solo ingles |
| SmolLM-135M (HuggingFaceTB) | 135M | 2048 | Apache 2.0 | Hugging Face | Entrenado sobre mas tokens; referencia habitual en este rango |
| Qwen2.5-0.5B | 494M | 32k | Apache 2.0 | Hugging Face | Multilingue, mucho mayor capacidad y contexto |
| TinyLlama-1.1B | 1,1B | 2048 | Apache 2.0 | Hugging Face | Entrenado sobre 3T tokens; otra escala |

La comparacion cuantitativa de rendimiento con estos modelos no esta disponible en la informacion proporcionada; solo se dispone de los tres benchmarks del propio autor frente a su modelo base.

## Limitaciones y advertencias

- Aritmetica poco fiable: la model card documenta fallos como "12 x 12 = 56" o "2 + 2 = 2 plus 2 is equal to 2" en decodificacion greedy.
- Conocimiento limitado a 3.2B tokens: el SFT no anade hechos; el modelo responde con seguridad incluso cuando se equivoca (riesgo alto de alucinacion).
- Ventana de contexto de solo 2048 tokens, insuficiente para documentos largos o conversaciones extensas.
- Solo ingles declarado; no hay soporte multilingue documentado.
- Sin soporte documentado de tool calling, agentes ni razonamiento multi-paso, lo que limita su uso en pipelines automatizados complejos.
- Formato de chat basado en texto plano con un unico token especial, lo que puede provocar colisiones con contenido del usuario que contenga los marcadores.
- El modelo incluye respuestas de identidad con tono insultante hacia su productor ("the moron who financed me"); no es adecuado para produccion orientada al publico sin filtrado previo.
- Licencia Apache 2.0 permite uso comercial, pero el rendimiento y la fiabilidad no estan validados para entornos de produccion.
- Proyecto con 0 descargas y 0 likes en el momento de la consulta; sin comunidad ni mantenimiento demostrado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/legeriergeek/trime-3.38
- Modelo base: https://huggingface.co/legeriergeek/trime-3.00
- Dataset de SFT: https://huggingface.co/datasets/HuggingFaceTB/smoltalk
- Agente Nexus Auto (Fireworks): https://fireworks.ai
- Entorno OpenCode: https://opencode.ai
- Perfil del productor: https://huggingface.co/legeriergeek
