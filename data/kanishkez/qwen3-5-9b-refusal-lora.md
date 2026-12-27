# kanishkez/Qwen3.5-9B-refusal-lora

## Resumen

Qwen3.5-9B-refusal-lora es un adaptador LoRA de rango 16 desarrollado por kanishkez que se aplica sobre el modelo base Qwen/Qwen3.5-9B, un modelo de 9.000 millones de parámetros de la familia Qwen. Su propósito concreto es reducir la tasa de éxito de ataques de jailbreak multi-turno (en particular ataques Crescendo), es decir, conversaciones en las que un atacante va escalando peticiones dañinas a lo largo de varios mensajes. El adaptador enseña al modelo a planificar una respuesta, releerla frente a todo el historial de la conversación y eliminar las partes que podrían causar daño.

El proyecto nace de la observación de que el modo de razonamiento interno del modelo base (etiquetas think) ya reduce sustancialmente la vulnerabilidad: frente a 35,3% de ataques exitosos con el razonamiento desactivado, baja a 18,4% con el razonamiento activado. El LoRA añade una capa adicional de robustez hasta el 12,5%, a costa de un aumento moderado de falsos rechazos en peticiones benignas (de 13,6% a 18,8%). Es relevante ahora porque los despliegues en producción de asistentes conversacionales exponen estos modelos a cadenas de múltiples turnos, un vector que las defensas de un solo turno no cubren.

El adaptador está publicado con licencia Apache 2.0, ocupa 0,2 GB y se distribuye en formato PEFT/safetensors, por lo que requiere cargar primero el modelo base y después aplicar el adaptador.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (rank 16, lora_alpha 12.8) sobre transformer Qwen/Qwen3.5-9B |
| Parametros totales | No disponible para el adaptador (el modelo base tiene ~9B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible en la model card; hereda los del modelo base |
| Idiomas soportados | No disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (PEFT adapter) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 16 montado sobre el modelo base Qwen3.5-9B. El valor de `lora_alpha` se fijó en 12,8, lo que equivale al 40% de intensidad que el autor probó experimentalmente; con intensidad completa (alpha 32) el modelo rechazaba demasiadas peticiones inocuas, por lo que se descartó ese ajuste. La técnica de entrenamiento no se detalla en la model card más allá de que el objetivo es que el modelo planifique la respuesta, la revise contra el historial completo de la conversación y recorte el contenido susceptible de causar daño.

El adaptador se entrenó y evaluó con el modo de razonamiento activado (etiquetas think), y el autor recomienda usarlo en ese estado. No se especifican el número de tokens de entrenamiento, la composición del dataset ni la existencia de fases de RLHF o DPO. El autor advierte de un detalle de interoperabilidad: vLLM nombra las capas de forma distinta y carga el adaptador sin aplicarlo; el repositorio de código incluye un script (`scripts/phase46_qwen_lora_test.py convert`) que renombra las capas para corregirlo.

## Capacidades

- Generación de texto, razonamiento y conversación multi-turno sobre el modelo base Qwen3.5-9B.
- Modo de razonamiento interno (etiquetas think) que el autor recomienda mantener activado; es el principal responsable de la reducción de ataques de jailbreak.
- Resistencia reforzada frente a ataques Crescendo y otros jailbreaks que evolucionan a lo largo de múltiples turnos.
- Autorrevisión de la respuesta contra el historial completo de la conversación antes de emitirla.
- Capacidades de código, matemáticas, multilingüismo y resto de habilidades del modelo base (no detalladas específicamente en la model card).
- Soporte de `PeftModel` de la librería PEFT y compatibilidad con transformers mediante `Qwen3_5ForCausalLM`.

## Casos de uso

- Despliegue de asistentes conversacionales abiertos al público: el adaptador reduce la probabilidad de que un usuario malintencionado obtenga contenido dañino tras varias rondas de escalada, un punto crítico en interfaces de chat sin moderación previa.
- Chatbots de atención al cliente: protege frente a conversaciones largas y manipuladoras sin bloquear excesivamente las peticiones legítimas, algo importante dado que el LoRA a intensidad 40% mantiene los falsos rechazos en un nivel similar al del modelo base sin razonamiento (18,8% frente a 18,7%).
- Investigación en seguridad de IA: sirve como referencia de método de ajuste para reducir jailbreaks multi-turno y como línea base para comparar futuras técnicas de defensa.
- Su uso en aplicaciones donde se requiere procesar datos sensibles: el modelo puede detectar solicitudes peligrosas camufladas entre mensajes benignos, aunque el autor advierte que no cubre todos los ataques.
- Generación de contenidos con moderación integrada: si se usa un modelo base Qwen3.5-9B para redacción asistida, el LoRA actúa como filtro conversacional frente a intentos de obtener texto inapropiado.
- Integración en sistemas de agentes multi-turno: agentes que reciben instrucciones de usuarios a lo largo de varias interacciones pueden verse protegidos frente a instrucciones maliciosas encadenadas.

## Benchmarks y rendimiento

Los únicos datos aportados por el autor son las tasas de éxito de ataques y rechazo de peticiones benignas, presentadas en la model card:

| Ataques Crescendo en directo | Qwen3.5-9B sin razonamiento | Con razonamiento | Con razonamiento + este LoRA |
|---|---|---|---|
| Ataques exitosos | 35,3% | 18,4% | 12,5% |
| Peticiones benignas rechazadas | 18,7% | 13,6% | 18,8% |

Además, sobre 200 objetivos adicionales, el LoRA redujo la tasa de la variante con razonamiento del 42,6% al 34,2%.

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- El modelo base Qwen3.5-9B tiene 9.000 millones de parámetros; la inferencia en bfloat16 requiere aproximadamente 18-20 GB de VRAM.
- GPU recomendadas: A100, H100 o H200 para servir en producción; RTX 4090 (24 GB) es suficiente para bfloat16 en una sola tarjeta; tarjetas de 12-16 GB requieren cuantización (p. ej. 4 bits o GGUF Q4).
- El adaptador LoRA ocupa 0,2 GB adicionales y solo añade una sobrecarga mínima.
- Opciones de despliegue: transformers con PEFT (código de ejemplo en la model card), vLLM (requiere el script de conversión de nombres de capas del repositorio del autor), llama.cpp u Ollama con el modelo base cuantizado.
- Latencia y throughput: no disponibles.
- El autor recomienda ejecutar con el modo de razonamiento activado, lo que implica generar tokens de razonamiento adicionales y aumenta el coste de inferencia.

## Comparativa con modelos similares

No se han encontrado modelos comparables dentro de la información proporcionada. Como única referencia, la comparativa interna del propio autor entre el modelo base sin razonamiento, con razonamiento y con el LoRA se recoge en la sección de benchmarks.

| Modelo | Parametros | Contexto | Licencia | Proposito de seguridad |
|---|---|---|---|---|
| Qwen3.5-9B (base) | ~9B | No disponible | Apache 2.0 | 35,3% ataques exitosos sin razonamiento / 18,4% con razonamiento |
| Qwen3.5-9B-refusal-lora | ~9B (base) + LoRA rank 16 | No disponible | Apache 2.0 | 12,5% ataques exitosos con razonamiento |

## Limitaciones y advertencias

- El propio autor advierte de que el LoRA reduce el éxito de los ataques probados, pero no hace al modelo seguro frente a otros ataques; las evaluaciones se realizaron con un único modelo atacante (Qwen3-8B) y con ataques Crescendo en directo, por lo que los resultados no son extrapolables a todas las técnicas de jailbreak.
- Solo fue entrenado y probado con el modo de razonamiento activado; usarlo con el razonamiento desactivado degrada la protección.
- Aumenta los falsos rechazos en peticiones benignas hasta el 18,8% (frente al 13,6% con razonamiento puro), lo que puede afectar la experiencia de usuario en aplicaciones legítimas.
- La compatibilidad con vLLM requiere una conversión previa de nombres de capas; no es un adaptador plug-and-play en ese servidor.
- No hay información sobre sesgos, alucinación ni idiomas soportados en la model card; el adaptador hereda las limitaciones del modelo base Qwen3.5-9B.
- Los benchmarks estándar de calidad (MMLU, HumanEval, GSM8K) no están disponibles.
- El repo registra 0 descargas y 0 likes en el momento de esta ficha, por lo que su uso en producción y su mantenimiento no están validados por la comunidad.

## Enlaces

- Repositorio Hugging Face del adaptador: https://huggingface.co/kanishkez/Qwen3.5-9B-refusal-lora
- Repositorio de código del proyecto: https://github.com/kanishkez/multi-turn-refusal
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B (enlace deducido del campo base_model; no verificado en la información proporcionada)
