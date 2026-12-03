# AfkaraLP/LFM3-1.7B-gb80

## Resumen

LFM3-1.7B-gb80 es un ajuste fino completo del modelo LiquidAI/LFM3-1.7B, desarrollado por el usuario AfkaraLP, especializado en la generacion de tuits imitando el estilo del youtuber de Hypixel Bedwars gb80 (@gamerboy80). No es un modelo de proposito general, sino un asistente de escritura de nicho que ha aprendido el registro informal, el humor seco y los patrones formateados del creador de contenido a partir de 361 tuits reales. El modelo resuelve un problema muy concreto de transferencia de estilo: reescribir, generar o responder textos con la voz de una persona concreta.

Tecnicamente se trata de un transformer de 1.728.801.536 parametros (aproximadamente 1,7 mil millones), con licencia lfm1.0 (marcada como "other" en el repositorio) y disponible unicamente en ingles. El repositorio ocupa 3,5 GB y los pesos se distribuyen en safetensors, con builds GGUF adicionales en un repositorio separado. Su relevancia es limitada fuera del caso de uso parodico, pero resulta un ejemplo interesante de ajuste fino con dataset pequeno y curado sobre una arquitectura Liquid reciente.

El modelo base, LFM3-1.7B, pertenece a la familia Liquid Foundation Models de Liquid AI. El ajuste se realizo en bf16 con dos epocas sobre 2.192 muestras de chat, en aproximadamente 16 minutos sobre una DGX Spark (GB10). La model card advierte explicitamente que se trata de un modelo no oficial, de fans y parodia, sin afiliacion con gb80.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Liquid LFM3, con codigo remoto personalizado) |
| Parametros totales | 1.728.801.536 (aprox. 1,7 B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16, Q8_0, Q4_K_M (builds GGUF) |
| Idiomas soportados | Ingles (en) |
| Licencia | lfm1.0 (etiquetada como "other") |
| Formato de pesos | safetensors (principal), GGUF (repositorio secundario) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del LFM3-1.7B de Liquid AI, un transformer con implementacion de codigo remoto (`trust_remote_code=True`) que requiere la libreria transformers. La model card especifica que la version recomendada es `transformers==5.23.0`; con 5.24.x el codigo remoto rompe la generacion con cache (primer token correcto y luego salida degenerada), tanto en este modelo como en el base. El entrenamiento y la generacion con `use_cache=False` no se ven afectados.

El ajuste fino fue completo (no LoRA) en bf16, con optimizador AdamW (beta 0.9/0.95), learning rate 1e-5, scheduler coseno hasta el 10% con 5% de warmup, batch de 16, dos epocas (274 pasos) y gradient checkpointing. La perdida se calcula unicamente sobre los tokens del tuit. El dataset AfkaraLP/gb80-tweets contiene 2.192 muestras de chat cuyo turno de asistente es siempre uno de 361 tuits reales de gb80; los mensajes de usuario (70% generacion, 19% reescritura, 11% respuesta) fueron redactados por Inkling-2-Mini de forma que aportan el tema pero no el remate. Un 30% de las muestras emplean la plantilla de razonamiento para que el modelo aprenda a cerrar una etiqueta think vacia. La validacion sobre 187 muestras retenidas dio perdida 4,86 para el base, 3,62 tras una epoca y 3,67 tras dos; se eligieron dos epocas por la calidad cualitativa de las salidas.

## Capacidades

- Generacion de texto breve en estilo gb80: tuits cortos, en minusculas, con mayusculas repentinas y remates secos.
- Reescritura de estilo: transforma un texto dado a la voz del youtuber.
- Generacion de respuestas: redacta como responderia gb80 a un tuit.
- Conversacion multi-turno mediante plantilla de chat (formato de roles system/user/assistant).
- Modo sin razonamiento: la plantilla incluida renderiza siempre el modo no-thinking, independientemente de `enable_thinking`.
- Soporte de tool calling: no disponible.
- Capacidades de agente o razonamiento multi-paso: no disponibles.
- Vision, audio u otras modalidades: no disponibles.
- Multilingue: no; solo ingles.

## Casos de uso

- Generacion de contenido parodico para redes: producir tuits con la voz de gb80 sobre temas concretos (suscripciones, torneos, actualizaciones de Minecraft) para cuentas de fans o contenido humoristico, dado que el modelo ha memorizado el formato y el tono.
- Reescritura de estilo en pipelines editoriales: tomar un borrador neutro y convertirlo al registro informal del creador para publicaciones satiricas, usando el modo rewrite con el que se entreno el 19% de las muestras.
- Simulacion de respuestas en comunidades de fans: generar contestaciones plausibles en el estilo del youtuber para hilos de discusion o bots de entretenimiento, siempre etiquetadas como parodia.
- Prototipado de asistentes de escritura de nicho: servir de ejemplo o base para experimentos de transferencia de estilo con datasets pequenos y curados sobre arquitecturas Liquid.
- Investigacion sobre ajuste fino de bajo coste: caso de estudio reproducible (16 minutos en una DGX Spark) para estudiar el efecto del numero de epocas y del enmascarado de perdida sobre la fidelidad de estilo.
- Generacion de variantes creativas: producir multiples propuestas de tuit para un mismo tema con temperatura 0,8 y top_p 0,95, utiles para seleccion humana posterior.
- Despliegue local ligero: al ser un modelo de 1,7 B con builds GGUF, puede ejecutarse en portatiles o equipos modestos mediante llama.cpp para demos interactivas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. La unica metrica objetiva aportada es la perdida de validacion sobre 187 muestras retenidas:

| Metrica | Modelo base | 1 epoca | 2 epocas | 3 epocas |
|---|---|---|---|---|
| Perdida de validacion | 4,86 | 3,62 | 3,67 | en aumento |

La model card indica ademas que, en 180 muestras evaluadas, 2 fueron copias literales de tuits reales, la misma tasa que con una epoca.

## Requisitos de hardware

- VRAM estimada: aproximadamente 3,5 GB en bf16 para los pesos (1,7 B parametros), mas overhead de activaciones y cache; en Q8_0 alrededor de 1,8-2 GB y en Q4_K_M alrededor de 1-1,2 GB.
- GPU recomendadas: cualquier GPU con al menos 4-6 GB de VRAM para bf16; una DGX Spark (GB10) fue suficiente para el entrenamiento completo en unos 16 minutos.
- Cabe en GPU de consumo: si, en tarjetas como RTX 3060 12 GB, RTX 4060 Ti, RTX 4090 o superiores; en cuantizacion Q4_K_M podria ejecutarse incluso en equipos con 4 GB.
- Opciones de despliegue: transformers (version 5.23.0 recomendada, con `trust_remote_code=True`), llama.cpp y llama-server mediante los builds GGUF del repositorio AfkaraLP/LFM3-1.7B-gb80-GGUF. Soporte en vLLM, TGI u Ollama: no disponible en la informacion proporcionada.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LFM3-1.7B-gb80 | 1,7 B | no disponible | Transferencia de estilo (tuits gb80) | lfm1.0 | Hugging Face (safetensors + GGUF) |
| LiquidAI/LFM3-1.7B (base) | 1,7 B | no disponible | Modelo de proposito general | lfm1.0 | Hugging Face |
| Modelos de 1-2 B de proposito general (p. ej. familias Qwen o Llama) | 1-2 B | variable | Proposito general | variable | Hugging Face |

La comparacion con modelos de proposito general de tamano similar es poco informativa: este ajuste esta optimizado para una unica tarea de estilo y no compite en razonamiento, codigo ni conocimiento general. Frente a su modelo base, la diferencia medible es la perdida de validacion (3,67 frente a 4,86) y la fidelidad cualitativa al registro de gb80.

## Limitaciones y advertencias

- Capacidad limitada por el tamano: 1,7 B parametros y solo 361 tuits fuente; los chistes a menudo no funcionan o salen literales.
- Riesgo de alucinacion factual: inventa datos sobre gb80 (edad, eventos, colaboraciones); las salidas no deben tratarse como reales.
- Copia literal: puede reproducir ocasionalmente un tuit real palabra por palabra (2 de 180 muestras en la evaluacion).
- Idioma: solo ingles; no soporta castellano ni otros idiomas.
- Licencia: lfm1.0, con posibles restricciones para uso comercial derivadas de la licencia del modelo base; conviene revisar el archivo LICENSE antes de un uso productivo.
- Naturaleza parodica: es un modelo no oficial de fans, sin afiliacion ni respaldo de gb80; su uso debe etiquetarse como parodia.
- Dependencia de version: requiere transformers 5.23.0; con 5.24.x la generacion con cache se corrompe.
- Modo de razonamiento: la plantilla siempre renderiza el modo no-thinking; una etiqueta think abierta empuja al modelo hacia el comportamiento del base.
- Contexto: la longitud de contexto no esta documentada en la informacion disponible, lo que limita la planificacion de despliegues con entradas largas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/AfkaraLP/LFM3-1.7B-gb80
- Builds GGUF: https://huggingface.co/AfkaraLP/LFM3-1.7B-gb80-GGUF
- Dataset de entrenamiento: https://huggingface.co/datasets/AfkaraLP/gb80-tweets
- Modelo base: https://huggingface.co/LiquidAI/LFM3-1.7B
