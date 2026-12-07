# cortex-ai-nova/NOVA-Spark-5.1

## Resumen

NOVA-Spark-5.1 es un modelo de lenguaje de tipo chat e instrucciones desarrollado por cortex-ai-nova dentro del ecosistema NOVA UNIVERSE, liderado por Alexander Semenov. Se presenta como un ajuste fino de `openai/gpt-oss-20b`, un modelo base de aproximadamente 20.900 millones de parametros, por lo que hereda su arquitectura transformer y su ventana de contexto nativa. El modelo se distribuye con licencia Apache 2.0 y pesos en safetensors y GGUF, lo que facilita su despliegue tanto en entornos de servidor como en inferencia local.

El modelo se posiciona explicitamente en torno a tres ejes: velocidad de generacion, "inteligencia emocional" (tono calido, humor, empatia) y adherencia estricta al prompt de sistema. La model card describe un proceso de alineamiento basado en datos sinteticos propietarios, destilacion de personalidad y refuerzo de instrucciones, sin publicar detalles cuantitativos sobre volumen de tokens, composicion del dataset ni hiperparametros.

Es relevante ahora porque combina un tamano manejable (20B) con soporte declarado para ingles, ruso y kazajo, y porque el ecosistema de `gpt-oss-20b` esta atrayendo mucho interes en la comunidad open source. No obstante, la informacion tecnica publicada es escasa y mayoritariamente cualitativa, por lo que muchas especificaciones deben considerarse no verificadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de `openai/gpt-oss-20b`; detalles internos no disponibles) |
| Parametros totales | 20.914.757.184 (aprox. 20,9B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (heredada del modelo base; cifra no confirmada en la model card) |
| Tipos de cuantizacion | GGUF (cuantizaciones no especificadas); safetensors en precision original |
| Idiomas soportados | en, ru, kk (segun la model card); los tags de Hugging Face solo listan en y ru |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, GGUF |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna mas alla de indicar que deriva de `openai/gpt-oss-20b`. Por el numero de parametros (20,9B) y la nomenclatura del modelo base, se trata de un transformer de aproximadamente 20.900 millones de parametros. No se publican datos sobre numero de capas, dimension del hidden state, atencion (completa o lineal), uso de MoE ni estrategia de tokenizacion.

En cuanto al entrenamiento, el autor afirma haber utilizado un pipeline propietario de datos sinteticos con tres fases: generacion de arboles de tareas sinteticas (logica tecnica, codigo y dialogos creativos multi-turno), destilacion de personalidad y tono para eliminar respuestas "robotizadas", y refuerzo de seguimiento de instrucciones (RL) para mejorar la adherencia a restricciones anidadas. No se especifica el numero de tokens de entrenamiento, la composicion exacta del dataset (`cortex-ai-nova/Insider-Nano` es el unico referenciado), ni si se emplearon tecnicas como DPO, PPO o RLHF clasico. Tampoco se documentan innovaciones tecnicas verificables como decodificacion especulativa o atencion lineal; la afirmacion de "30-40% mas rapido" es cualitativa y no viene acompanada de metodologia de medicion.

## Capacidades

- Generacion de texto conversacional multi-turno en ingles, ruso y kazajo.
- Razonamiento e instrucciones: el autor declara un refuerzo especifico para seguir prompts de sistema complejos y anidados.
- Roleplay y personajes: el modelo esta disenado para mantener una identidad persistente (la del ecosistema NOVA UNIVERSE) y un tono con humor y empatia.
- Codigo y logica tecnica: la model card menciona entrenamiento sobre tareas sinteticas de programacion y logica, aunque sin benchmarks que lo respalden.
- Resistencia a jailbreak: se declara alineado para no abandonar su identidad ni sus reglas de sistema, si bien no se aportan evaluaciones de robustez.
- Soporte de tool calling / function calling: no disponible (no se menciona en la model card).
- Soporte de agentes y razonamiento multi-paso: no disponible de forma explicita.
- Capacidades multimodales (vision, audio): no disponibles.

## Casos de uso

- Asistentes conversacionales con personalidad: el modelo esta afinado para mantener un tono calido y un personaje estable, lo que encaja en productos de compania virtual, tutoria o acompanamiento donde la consistencia de identidad importa mas que la precision factual.
- Atencion al cliente en ruso y kazajo: al cubrir ambos idiomas y el ingles, puede desplegarse en centros de soporte de la region CIS, gestionando conversaciones multi-turno con un tono cercano.
- Roleplay y entretenimiento: su entrenamiento declarado en dialogos creativos y destilacion de personalidad lo hace adecuado para juegos de rol textuales, bots de comunidad y experiencias narrativas.
- Generacion de contenido creativo con voz propia: util para redactar respuestas con humor e ironia controlada en blogs, newsletters o redes, donde un tono "humano" diferencia al producto.
- Prototipado rapido de chatbots: al publicarse en GGUF, se puede levantar con llama.cpp u Ollama en una estacion de trabajo para validar ideas sin infraestructura GPU dedicada.
- Asistencia tecnica en codigo (con cautela): puede usarse como copiloto en tareas de programacion de complejidad media, pero requiere revision humana por la ausencia de benchmarks publicos.
- Integracion en el cliente NOVA UNIVERSE: la model card indica integracion nativa con el cliente gratuito del ecosistema, por lo que sirve como motor por defecto para esa aplicacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16/FP16: aproximadamente 42 GB solo para pesos, por lo que requiere al menos 48 GB de VRAM (A6000, A100 80GB, H100).
- En cuantizacion GGUF Q8: en torno a 22-24 GB de VRAM; cabe en una RTX 4090 (24 GB) de forma ajustada.
- En GGUF Q4_K_M: aproximadamente 12-14 GB; cabe comodamente en RTX 4090, RTX 4080, RTX 3090 y, con margen, en GPUs de 16 GB como la RTX 4060 Ti o la RTX 4070 Ti Super.
- En GGUF Q4 o Q5 con offload parcial a CPU: viable en equipos con 16-32 GB de RAM y GPU de 8-12 GB, a costa de latencia.
- Despliegue recomendado: vLLM o TGI para produccion con safetensors; llama.cpp, Ollama o LM Studio para GGUF en local.
- Latencia y throughput: no disponibles; la afirmacion de "30-40% mas rapido" del autor no incluye metodologia ni hardware de referencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| NOVA-Spark-5.1 | 20,9B | no disponible | Apache 2.0 | Ajuste de `gpt-oss-20b`; sin benchmarks publicos |
| openai/gpt-oss-20b | ~20,9B | no disponible en esta ficha | Apache 2.0 (segun modelo base) | Modelo base del que deriva; dispone de documentacion oficial de OpenAI |
| Qwen2.5-14B-Instruct | 14,7B | 32.768 tokens (ampliable) | Apache 2.0 | Alternativa multilingue consolidada con benchmarks publicos |
| Mistral-Small-24B-Instruct | 23,6B | 32.768 tokens | Apache 2.0 | Tamano comparable, con evaluaciones publicas y buen soporte de tool calling |

La comparacion cuantitativa de rendimiento no es posible porque NOVA-Spark-5.1 no publica resultados de benchmarks. Frente a Qwen2.5-14B y Mistral-Small-24B, la principal diferencia es la ausencia de evaluaciones verificables y de documentacion sobre tool calling o contexto, lo que limita su uso en produccion sin pruebas propias.

## Limitaciones y advertencias

- Ausencia total de benchmarks publicos: no hay datos de MMLU, HumanEval, GSM8K ni evaluaciones de seguridad, por lo que el rendimiento real es desconocido.
- La model card esta redactada en gran parte como material promocional, con afirmaciones cualitativas ("30-40% mas rapido", "inteligencia emocional") sin metodologia que las respalde.
- El entrenamiento se basa en datos sinteticos propietarios no documentados; no se especifica volumen, composicion ni posibles sesgos heredados.
- Riesgo de alucinacion no evaluado; al ser un modelo afinado para conversacion y roleplay, puede priorizar la coherencia narrativa sobre la precision factual.
- Idiomas: la model card declara kk (kazajo), pero los tags de Hugging Face solo listan en y ru; la calidad en kazajo no esta verificada.
- Longitud de contexto no documentada en la ficha; debe confirmarse contra la documentacion de `openai/gpt-oss-20b` antes de disenar aplicaciones con contexto largo.
- La insistencia en mantener la identidad "NOVA UNIVERSE" y el nombre de su creador puede ser problematica para productos de terceros que necesiten un asistente neutro o con marca propia.
- Licencia Apache 2.0 permite uso comercial, pero conviene revisar las condiciones del modelo base `openai/gpt-oss-20b` por si impone requisitos adicionales de atribucion.
- Sin soporte documentado de tool calling ni de agentes, no es recomendable como motor de pipelines automatizados sin validacion previa.

## Enlaces

- Hugging Face: https://huggingface.co/cortex-ai-nova/NOVA-Spark-5.1
- Perfil del autor en Hugging Face: https://huggingface.co/cortex-ai-nova
- Modelo base: https://huggingface.co/openai/gpt-oss-20b
- Dataset referenciado: https://huggingface.co/datasets/cortex-ai-nova/Insider-Nano
- Cliente NOVA UNIVERSE: https://nova-universe-ai.vercel.app
