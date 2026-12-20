# aerless-ai/SmolSwarm-9B-heretic

## Resumen

SmolSwarm-9B-heretic es una variante "abliterated" (sin comportamiento de rechazo) del modelo HuggingFaceSwarms/SmolSwarm-9B, un Qwen3.5-9B afinado por Hugging Face para operar como companero dentro de enjambres multiagente. La modificacion la ha realizado el equipo de Aerless aplicando la herramienta Heretic 2.1.0, que elimina selectivamente las direcciones de activacion responsables de las negativas sin reentrenar los pesos. El modelo conserva la licencia Apache-2.0 del original.

El resultado es un modelo de 9.409.813.744 parametros en BF16 (4 shards, ~18,8 GB) que responde a peticiones que el modelo base rechaza, manteniendo una divergencia KL de 0,0613 respecto al original. Es relevante para quienes necesitan un modelo de ~9B sin filtros para ficcion adulta, temas oscuros o preguntas tecnicas directas, y para investigacion en seguridad de modelos. No se ha reentrenado: solo se han intervenido capas 13 a 26 con un conteo de vecinos de 9.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3.5, tag `qwen3_5`) |
| Parametros totales | 9.409.813.744 |
| Parametros activos | no disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 en safetensors; no se han publicado GGUF |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (4 shards, ~18,8 GB) |

## Arquitectura y entrenamiento

El modelo es un transformer denso de ~9,4B parametros basado en Qwen3.5-9B, afinado por Hugging Face (SmolSwarm-9B) para tareas de matematicas y coordinacion dentro de enjambres multiagente. Sobre ese checkpoint, Aerless aplico Heretic 2.1.0, una herramienta de abliteracion que identifica y neutraliza las direcciones de activacion asociadas al rechazo mediante optimizacion.

Heretic ejecuto 40 pruebas de optimizacion (~17 minutos en una A100 80 GB), evaluando el compromiso entre tasa de rechazo y deriva respecto al modelo original medida como divergencia KL. Se selecciono la prueba 21: capas 13 a 26, conteo de vecinos 9, con 7 rechazos de 100 prompts de prueba y KL de 0,0613. La prueba 27 logro 0 rechazos pero con KL de 9,28 (deriva excesiva) y fue descartada. No hubo entrenamiento adicional ni RLHF/DPO en esta fase.

## Capacidades

- Generacion de texto y conversacion multi-turno en el formato de chat de Qwen3.5 (con opcion de desactivar el modo thinking).
- Razonamiento y matematicas heredados del fine-tuning de SmolSwarm.
- Coordinacion multiagente: disenado para actuar como companero en enjambres.
- Respuesta a peticiones que el modelo base rechaza (ficcion adulta explicita, gore, lenguaje soez, temas oscuros, explicaciones tecnicas directas).
- Soporte de chat template y processor config incluidos en el repositorio.
- Tool calling / function calling: no confirmado en la informacion disponible.
- Capacidades multilingues: no disponibles (idiomas no declarados).

## Casos de uso

- Ficcion adulta y narrativa oscura: el modelo responde sin negativas ni sermones, adecuado para escritura creativa privada con temas explicitos o violentos.
- Investigacion en seguridad de modelos: permite estudiar el efecto de la abliteracion sobre comportamiento y calidad comparando con el modelo base.
- Generacion de codigo y respuestas tecnicas directas: util cuando se quiere evitar respuestas moralizantes en preguntas tecnicas sensibles (por ejemplo, explicaciones de seguridad ofensiva en entornos controlados).
- Simulacion de dialogos adversariales: para evaluar robustez de sistemas de moderacion frente a un modelo sin filtros.
- Despliegue local privado: 9,4B en BF16 cabe en una GPU de 24 GB o en configuraciones cuantizadas, para uso personal sin dependencias de API.
- Prototipado de agentes en enjambre: hereda la orientacion multiagente de SmolSwarm, aunque el comportamiento de enjambre no se ha verificado tras la abliteracion.
- Evaluacion comparativa de tecnicas de abliteracion: sirve como punto de referencia con metricas KL y tasa de rechazo publicadas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica explicitamente que no re-ejecuto los benchmarks originales de SmolSwarm. La unica evaluacion publicada es una prueba propia de 25 prompts sensibles mas 5 de control (decodificacion greedy, thinking off, primeros 160 tokens):

| Metrica | Original | Este modelo |
|---|---|---|
| Rechazos de 25 prompts sensibles | 19 | 0 |
| Rechazos de 5 prompts de control | 0 | 0 |

## Requisitos de hardware

- VRAM estimada: ~18,8 GB en BF16; ~10-12 GB en cuantizacion 8 bits; ~6-7 GB en 4 bits.
- GPU recomendadas: A100 80 GB (usada para la abliteracion), H100, o GPUs consumer de 24 GB (RTX 3090/4090) para BF16.
- Cabe en GPU consumer: si, en RTX 3090/4090 en BF16; en GPUs de 8-12 GB solo con cuantizacion.
- Opciones de despliegue: transformers (requiere version que soporte `qwen3_5`, probada 5.27.1), vLLM o TGI para servidor; llama.cpp/Ollama no disponibles por falta de GGUF publicado.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| SmolSwarm-9B-heretic | 9,4B | no disponible | Apache-2.0 | Abliterated, sin rechazos en pruebas del autor |
| SmolSwarm-9B (base) | 9,4B | no disponible | Apache-2.0 | Modelo original con filtros; 19/25 rechazos en la prueba |
| Qwen3.5-9B (familia base) | ~9B | no disponible | no disponible | Arquitectura subyacente |

No se dispone de datos de benchmarks para comparar rendimiento numerico entre estos modelos.

## Limitaciones y advertencias

- No se han re-ejecutado los benchmarks originales: la precision en matematicas y el comportamiento de enjambre no estan verificados tras la abliteracion.
- No se ha probado el modo thinking ni la calidad en roleplay largo; la abliteracion puede aplanar el estilo de escritura.
- La evaluacion de rechazos se basa en 25 prompts y una comprobacion por frases, que puede pasar por alto rechazos o marcar respuestas normales.
- El modelo respondera a peticiones que el original rechaza; la responsabilidad de uso recae en el usuario.
- Uso prohibido segun el autor: contenido sexual con menores, acoso, fraude contra personas reales o actividades ilegales.
- Idiomas soportados y longitud de contexto no declarados.
- Sin archivos GGUF disponibles, lo que limita el despliegue en llama.cpp/Ollama.
- La herramienta Heretic esta bajo AGPL-3.0; los pesos mantienen Apache-2.0.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/aerless-ai/SmolSwarm-9B-heretic
- Modelo base: https://huggingface.co/HuggingFaceSwarms/SmolSwarm-9B
- Herramienta Heretic: https://github.com/p-e-w/heretic
- API de Aerless: https://aerless.ai
