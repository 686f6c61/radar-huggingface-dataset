# kugu/qwen3.5-4b-call-answer-classifier

## Resumen

El modelo `kugu/qwen3.5-4b-call-answer-classifier` es un ajuste fino (fine-tune) del modelo base Qwen/Qwen3.5-4B de aproximadamente 4.000 millones de parámetros, desarrollado por el usuario kugu. Su función es clasificar en una sola etiqueta qué ha contestado al otro lado de una llamada saliente: una persona real, un buzón de voz, una locución sin posibilidad de dejar mensaje, un sistema de filtrado, un IVR o una espera de filtrado.

El modelo trabaja sobre la transcripción del audio recibido, no sobre la señal de voz. Está pensado para que agentes de voz conversacionales decidan rápidamente si deben iniciar la conversación, dejar un mensaje, esperar o colgar. Se distribuye bajo licencia Apache 2.0, incluye tanto el modelo completo en safetensors como el adaptador LoRA por separado, y soporta únicamente inglés (en). Es relevante en el contexto actual de agentes de voz automatizados, donde una detección fiable de buzones y filtradores reduce coste de llamada y mejora la tasa de contacto real.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3.5, según el ID y el campo `qwen3_5_text`; detalles arquitectónicos no disponibles) |
| Parámetros totales | ~4.000 millones (según el nombre del checkpoint `4b`; el recuento no está verificado en Hugging Face) |
| Parámetros activos | No aplicable (no es MoE según la información disponible) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No especificados por el autor; los pesos se publican en bfloat16 (16 bits). Cuantizaciones GGUF/AWQ no disponibles |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (modelo completo) y adaptador LoRA (carpeta `adapter/`, ~122 MB) |
| Biblioteca | transformers (requiere 5.27 o superior) |
| Pipeline | text-generation |
| Tamaño del repositorio | 8,6 GB |
| Modelo base | Qwen/Qwen3.5-4B (finetune) |
| Etiquetas de salida | CONVERSATION, VOICEMAIL, NO_MESSAGE, SCREENER, SCREENING_WAIT, IVR (y UNKNOWN si hay transcripción no usable) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de la familia Qwen3.5 (no se detalla en la model card si emplea atención clásica o variantes híbridas/lineales; el ID sugiere `qwen3_5_text`). El ajuste se realizó con LoRA de rango 16, alpha 32, dropout 0.1 y precisión de 16 bits, sobre 32.556 ejemplos de entrenamiento (la mitad corresponden a personas reales, con repetición de frases comunes). Se usó AdamW con learning rate 1e-4, 5 % de warm-up y decaimiento coseno, weight decay 0.01, tamaño de batch de 16, durante 2 épocas y 4.070 pasos. La versión publicada corresponde al paso 3.200, elegido por menor pérdida de validación. No hay mención a RLHF ni DPO.

La tarea es de clasificación en una sola etiqueta sobre la transcripción del turno recibido, enviada como mensaje de usuario con un system prompt fijo que el autor indica usar textualmente. Se recomienda decodificación voraz (temperatura 0) y limitar a un máximo de 10 tokens nuevos. La plantilla de chat del repositorio trae el modo de razonamiento desactivado (thinking off) para coincidir con el entrenamiento; con la plantilla del modelo base debe pasarse `enable_thinking=False`. El autor advierte también de que, sin los kernels rápidos opcionales de Qwen3.5, el modelo recurre a una ruta más lenta y conviene medir la latencia en el hardware objetivo antes de usarlo en llamadas en vivo.

## Capacidades

- Clasificación de la respuesta al otro lado de una llamada saliente en seis etiquetas fijas (más `UNKNOWN` en el prompt, aunque el modelo no fue entrenado con ejemplos de esa etiqueta).
- Detección de buzón de voz (`VOICEMAIL`) y de locuciones sin opción de mensaje (`NO_MESSAGE`).
- Detección de filtradores de llamadas (`SCREENER`) y de su fase de espera (`SCREENING_WAIT`).
- Detección de menús telefónicos (`IVR`) y de personas reales (`CONVERSATION`).
- Funciona sobre transcripción textual, por lo que puede integrarse con cualquier sistema ASR (reconocimiento automático de voz) que entregue el texto del interlocutor.
- Soporte de formato de chat mediante `apply_chat_template`; el modelo emite una sola etiqueta como respuesta.
- No dispone de capacidades multilingües (solo inglés) ni de visión, audio directo, tool calling o agentes multi-paso, según la información disponible.

## Casos de uso

- **Agentes de voz automatizados para prospección y llamadas salientes:** el modelo clasifica en milisegundos si la llamada ha sido contestada por una persona (`CONVERSATION`) o por un contestador (`VOICEMAIL`), permitiendo al agente decidir si inicia conversación, deja mensaje o cuelga sin gastar minutos innecesarios.
- **Sistema de buzones de voz automatizado:** cuando la etiqueta es `VOICEMAIL`, el agente puede encadenar su propio TTS para dejar un mensaje grabado, y cuando es `NO_MESSAGE` (buzón lleno o locución de cierre) cancelar la operación y registrar el intento en el CRM.
- **Gestión de filtradores tipo Google Screen Call u otros servicios de cribado:** las etiquetas `SCREENER` y `SCREENING_WAIT` permiten al agente responder a las preguntas del filtrador o mantener la espera hasta que el destinatario real descuelgue, en lugar de tratar el filtro como una persona.
- **Navegación de IVR para centros de contacto:** al detectar `IVR`, el agente puede activar un manejador de teclas DTMF o un subagente que selecciona opciones de menú, evitando que el agente conversacional principal malinterprete un "para ventas, pulse uno".
- **Enrutamiento y marcado en plataformas de telefonía (CPaaS):** el clasificador se puede colocar detrás de un ASR propio y usar la etiqueta como señal para decidir reintentos, marcar el número como "no contesta / buzón" o escalar a un humano.
- **Analítica y cumplimiento sobre campañas salientes:** almacenar la etiqueta predicha junto al resultado real permite construir métricas de tasa de buzones, tasa de contacto real o uso de filtradores en una campaña, útil para optimización de horarios y listas.
- **Filtrado previo a transcripción completa o grabación:** en escenarios sensibles a privacidad, clasificar la primera locución y colgar en caso de buzón permite no almacenar audio de contestadores ni mensajes no deseados.

## Benchmarks y rendimiento

El autor reporta resultados sobre dos conjuntos de test independientes, sin compartir números de teléfono ni transcripciones con el entrenamiento:

| Métrica | Test principal (2.512 llamadas) | Test adicional (4.559 llamadas) |
|---|---|---|
| Etiqueta correcta | 99,3 % | 99,6 % |
| Personas marcadas como máquina | 7 de 1.257 (0,56 %) | 2 de 3.000 (0,07 %) |
| Máquinas tratadas como persona | 3 de 1.255 (0,24 %) | 9 de 1.559 (0,58 %) |

Desglose del test principal por etiqueta:

| Etiqueta | Llamadas | Encontradas | Precisión |
|---|---|---|---|
| `CONVERSATION` | 1.257 | 99,4 % | 99,8 % |
| `VOICEMAIL` | 800 | 99,5 % | 98,8 % |
| `NO_MESSAGE` | 128 | 96,9 % | 100,0 % |
| `SCREENER` | 102 | 100,0 % | 98,1 % |
| `SCREENING_WAIT` | 5 | 100,0 % | 83,3 % |
| `IVR` | 220 | 99,1 % | 99,5 % |

Nota del autor: los porcentajes proceden de comparar la probabilidad asignada a cada etiqueta, no de generación libre. No se han publicado comparaciones con otros modelos ni resultados en benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) porque la tarea es específica de clasificación telefónica.

## Requisitos de hardware

- **VRAM estimada (inferencia):** no disponible como dato explícito del autor. Como referencia de modelo de ~4.000 millones de parámetros del que no se ha verificado el recuento, en bfloat16 se suele requerir en torno a 8-10 GB de VRAM; en cuantizaciones de 8 bits o 4 bits (no publicadas por el autor) podría caber en GPUs de consumo, pero esa cuantización tendría que generarla el usuario.
- **GPU recomendadas:** no indicadas por el autor. A modo orientativo, GPUs profesionales (A10, L4, A100, H100) o consumer de gama alta (RTX 4080/4090 con 16-24 GB) son candidatas razonables si se sirve en bfloat16; validar en hardware propio.
- **Consumer GPU:** no confirmado por el autor. El repo pesa 8,6 GB y los pesos están en 16 bits; una GPU con menos de ~10 GB de VRAM no podrá cargar el modelo completo sin cuantización adicional.
- **Opciones de despliegue:** transformers 5.27+ es el requisito explícito. El adaptador LoRA se carga con PEFT (`PeftModel.from_pretrained(base, repo, subfolder="adapter")`). No se mencionan vLLM, TGI, llama.cpp u Ollama en la información proporcionada. Existen endpoints compatibles según las etiquetas de Hugging Face (`endpoints_compatible`).
- **Latencia y throughput:** no disponibles. El autor advierte de que, sin los kernels rápidos opcionales de Qwen3.5, el modelo usa una ruta más lenta, y recomienda medir la latencia en el hardware objetivo antes de integrarlo en llamadas en vivo.

## Comparativa con modelos similares

No se han encontrado comparativas oficiales frente a otros clasificadores de llamadas en la información proporcionada. A modo estructural, el modelo comparte categoría con otros fine-tunes de Qwen3.5-4B para tareas de clasificación, pero el autor no publica comparaciones de rendimiento.

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| kugu/qwen3.5-4b-call-answer-classifier | ~4.000 M (no verificado) | no disponible | Apache 2.0 | Hugging Face, pesos safetensors + LoRA |
| Qwen/Qwen3.5-4B (base) | ~4.000 M | no disponible en esta ficha | licencia del modelo base (consultar en HF) | Hugging Face |
| Clasificadores de contestador alternativos | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- **Etiquetas generadas sin verificación humana:** las etiquetas de entrenamiento y test provienen de resultados de llamada y reglas escritas, no de anotación manual. Las métricas reflejan acuerdo con esas reglas, no exactitud frente a un oráculo humano.
- **Un único origen de datos:** todo el dataset procede de llamadas en inglés de una única campaña saliente. Puede degradarse en otros sectores, países, acentos o idiomas. El autor recomienda probarlo sobre llamadas propias antes de producción.
- **Clase `SCREENING_WAIT` débilmente evaluada:** solo hay 5 ejemplos en el test principal, algunos ejemplos de entrenamiento son sintéticos y la precisión reportada es 83,3 %.
- **Posible optimismo en `SCREENER` y `NO_MESSAGE`:** al usar guiones fijos, aparecen redacciones muy similares en entrenamiento y test, lo que puede inflar las métricas.
- **Errores frecuentes con habla muy corta o cortada:** las transcripciones muy breves o truncadas concentran la mayoría de fallos.
- **Riesgo de clasificar a una persona real como máquina:** el autor recomienda, ante duda, seguir hablando y cumplir la legislación aplicable de llamadas y consentimiento. La tasa reportada es 0,56 % en el test principal.
- **Solo inglés:** no hay soporte multilingüe. En llamadas en castellano u otros idiomas el rendimiento es desconocido y probablemente pobre.
- **Etiqueta `UNKNOWN` no entrenada:** el prompt la define para transcripciones sin palabras usables, pero el modelo no vio ejemplos de entrenamiento; el autor sugiere tratarla como `CONVERSATION` si aparece.
- **Modo de razonamiento desactivado:** la plantilla del repositorio viene con thinking off; con la plantilla del base hay que pasar `enable_thinking=False`. No confiar en salidas con razonamiento activo.
- **Dependencia de `transformers` 5.27 o superior:** versiones anteriores no son compatibles según la model card.
- **Licencia Apache 2.0:** permite uso comercial sin restricciones adicionales conocidas, aunque el usuario debe verificar siempre el cumplimiento de la normativa local de telefonía, consentimiento y protección de datos.
- **Cuantizaciones no publicadas:** si se necesita correr en hardware limitado, el usuario deberá cuantizar por su cuenta y volver a validar las métricas.

## Enlaces

- Hugging Face (modelo): https://huggingface.co/kugu/qwen3.5-4b-call-answer-classifier
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Archivo de system prompt (incluido en el repo): https://huggingface.co/kugu/qwen3.5-4b-call-answer-classifier/blob/main/system_prompt.txt
- Adaptador LoRA (carpeta del repo): https://huggingface.co/kugu/qwen3.5-4b-call-answer-classifier/tree/main/adapter
- No se han encontrado papers, blogs, repositorios ni demos adicionales en la información proporcionada.
