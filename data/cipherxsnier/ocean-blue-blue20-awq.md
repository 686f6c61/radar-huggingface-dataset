# cipherxsnier/ocean-blue-blue20-awq

## Resumen

Ocean Blue Blue-20 AWQ es la versión cuantizada a 4 bits mediante AWQ (Activation-aware Weight Quantization) del modelo base cipherxsnier/ocean-blue-blue20, publicado por el mismo autor bajo el identificador cipherxsnier. El objetivo declarado en la model card es reducir el peso del modelo para que pueda servirse en una GPU de 24 GB, manteniendo una pérdida de precisión que el propio autor califica como "pequeña". El repositorio contiene pesos en formato safetensors con un total de 32.763.876.352 parámetros (aproximadamente 32,8 mil millones), lo que sitúa al modelo en la categoría de modelos densos de gran tamaño.

La arquitectura declarada en las etiquetas es qwen2, es decir, un transformer decoder-only de la familia Qwen2, aunque la model card no detalla la configuración interna (número de capas, dimensiones ocultas, cabezas de atención). La cuantización AWQ se aplica con tamaño de grupo 128, un ajuste habitual para equilibrar compresión y fidelidad numérica en GPUs de consumo y profesionales.

La relevancia de esta ficha es doble: por un lado, documenta una variante práctica de despliegue de un modelo de 32B en hardware de 24 GB; por otro, advierte de que la información pública disponible es muy escasa (sin benchmarks, sin idiomas declarados, sin pipeline asignado), por lo que cualquier evaluación rigurosa debe hacerse contra el modelo base o mediante pruebas propias.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (etiqueta qwen2) |
| Parametros totales | 32.763.876.352 |
| Parametros activos | no disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | AWQ 4-bit, group size 128 |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |
| Tamano del repositorio | 19,3 GB |
| Modelo base | cipherxsnier/ocean-blue-blue20 |
| Descargas | 214 |
| Fecha de creacion | 2026-11-29 |
| Ultima actualizacion | 2026-12-07 |

## Arquitectura y entrenamiento

La model card no describe el proceso de entrenamiento del modelo base ni de la cuantización. La única información técnica concreta es que se trata de una cuantización AWQ de 4 bits con grupo 128 sobre el modelo cipherxsnier/ocean-blue-blue20, y que la arquitectura subyacente corresponde a la familia Qwen2 (transformer decoder-only). No se especifican el número de tokens de entrenamiento, la composición del dataset, ni si hubo fases de RLHF, DPO o ajuste por instrucciones.

Respecto a la cuantización, AWQ es una técnica de cuantización post-entrenamiento que protege los canales de activación más relevantes mediante escalado por canal, lo que suele preservar mejor la calidad que una cuantización uniforme a 4 bits. El autor advierte explícitamente de que "4-bit may cost a little accuracy", sin cuantificar esa pérdida. No hay información sobre calibración, dataset de calibración ni método de evaluación de la degradación.

## Capacidades

- Generacion de texto autoregresiva propia de un transformer decoder-only de ~32,8B parámetros.
- Razonamiento y respuesta a instrucciones: presumiblemente heredadas del modelo base, aunque no se documentan en la model card.
- Generacion de codigo y matematicas: no confirmado en la informacion disponible.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible (el campo de idiomas no esta declarado).
- Capacidades especiales (modo thinking, vision, audio): no disponible.
- La model card menciona un servicio externo de "prueba firmada" del modelo (agentproof) y un piloto de pago, pero no describe capacidades tecnicas adicionales del modelo en si.

## Casos de uso

- Despliegue en GPU de 24 GB: el proposito declarado de esta variante AWQ es servir un modelo de ~32,8B en tarjetas como la RTX 4090 o la A10G, donde la version en precision completa no cabria. Se usaria como endpoint de inferencia local o en un nodo unico.
- Prototipado de aplicaciones de texto de gran tamano: al caber en una sola GPU de consumo profesional, permite experimentar con un modelo de 32B sin infraestructura multi-GPU.
- Evaluacion comparativa de cuantizacion: util para medir la degradacion real de AWQ 4-bit frente al modelo base en tareas propias, dado que el autor no publica esos datos.
- Fine-tuning ligero o adaptadores: al ser safetensors y licencia Apache 2.0, puede servir de punto de partida para LoRA/QLoRA sobre la version cuantizada, siempre que el framework lo soporte.
- Procesamiento por lotes offline: tareas de resumen, clasificacion o extraccion sobre corpus grandes donde la latencia no es critica y prima el coste por token en una GPU unica.
- Servicio interno de asistencia textual: con contexto e idiomas no documentados, solo es recomendable tras validar el comportamiento en el dominio concreto y con pruebas de calidad propias.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card remite al repositorio del modelo base para "scores and the full story", pero esos datos no forman parte de la informacion proporcionada y no se reproducen aqui.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio ocupa 19,3 GB en safetensors, por lo que la inferencia en 4-bit AWQ requiere aproximadamente 20-24 GB de VRAM, incluyendo overhead de runtime y cache KV (que depende del contexto, no documentado).
- GPU recomendadas: RTX 4090 (24 GB), RTX 3090 (24 GB), A10G (24 GB), L4 (24 GB); en GPUs de 40-80 GB (A100, H100) cabria con mayor holgura y contexto.
- Cabe en GPU de consumo: si, en modelos con 24 GB de VRAM; no en GPUs de 8-16 GB sin cuantizacion adicional o offloading.
- Opciones de despliegue: vLLM y TGI son las opciones habituales para kernels AWQ; llama.cpp/Ollama requeririan conversion a GGUF, que no se ofrece en este repositorio. Tambien es posible usar transformers con kernels AWQ.
- Latencia y throughput: no disponibles; no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ocean-blue-blue20-awq (este) | 32,8B | no disponible | AWQ 4-bit | Apache 2.0 | Hugging Face, 214 descargas |
| ocean-blue-blue20 (base) | no disponible | no disponible | precision original | Apache 2.0 | Hugging Face |
| Qwen2.5-32B-Instruct | 32,5B | 32.768 tokens (128K en variantes extendidas) | multiples (GGUF, AWQ, GPTQ) | Apache 2.0 | Hugging Face, ampliamente adoptado |
| Qwen2-72B-Instruct | 72,7B | 128K tokens | multiples | Apache 2.0 (variantes) | Hugging Face |

La comparacion con la familia Qwen2 es pertinente por la etiqueta de arquitectura, pero no se dispone de datos que permitan afirmar equivalencia de rendimiento entre ocean-blue-blue20 y los modelos oficiales de Qwen. Cualquier comparacion cuantitativa requeriria benchmarks que no estan publicados.

## Limitaciones y advertencias

- Perdida de precision por cuantizacion: el propio autor advierte de que el 4-bit "may cost a little accuracy", sin cuantificar el impacto.
- Ausencia total de benchmarks: no hay datos de MMLU, HumanEval, GSM8K ni similares, ni para el modelo base ni para esta variante.
- Idiomas no declarados: no se puede asumir soporte multilingue ni calidad en castellano sin pruebas propias.
- Contexto desconocido: no se documenta la longitud de ventana, lo que impide planificar cargas con contexto largo.
- Riesgo de alucinacion: inherente a los modelos generativos; sin evaluacion publicada no hay estimacion de tasa.
- Sesgos: no documentados; al desconocerse el dataset de entrenamiento no se pueden anticipar sesgos concretos.
- Licencia Apache 2.0: permite uso comercial, pero el usuario debe verificar que el modelo base y los datos de entrenamiento no impongan restricciones adicionales no reflejadas en la model card.
- Contenido promocional en la model card: incluye enlaces a servicios de pago (piloto de una semana por 998 USD) y a una web externa de "prueba firmada"; no son documentacion tecnica y no deben interpretarse como validacion independiente del modelo.
- Repositorio con muy poca traccion (0 likes, 214 descargas): menor probabilidad de que la comunidad haya auditado el modelo.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/cipherxsnier/ocean-blue-blue20-awq
- Modelo base: https://huggingface.co/cipherxsnier/ocean-blue-blue20
- Servicio de prueba citado en la model card: https://aioceanblue.com/agentproof/prove/
- Piloto de pago citado en la model card: https://buy.stripe.com/fZu6oG7UH9Nr0cPdosa7E3j
