# harikarthikmanyam/panchang-v4

## Resumen

panchang-v4 es un adaptador LoRA experimental publicado por harikarthikmanyam sobre el modelo base `unsloth/gemma-4-E2B-it-unsloth-bnb-4bit`. Su proposito es responder preguntas sobre el panchang telugu (calendario lunisolar hindu) en ingles, telugu o tenglish (telugu escrito con caracteres latinos), reformulando en lenguaje natural los datos que un motor de panchang externo introduce previamente en el prompt.

El adaptador no realiza calculos de calendario: el motor externo calcula tithi, nakshatram, Rahu kalam, horarios despejados, comprobaciones de fechas de estreno de vivienda y fechas de festivales, y el modelo solo redacta la respuesta a partir de esos hechos. Se entreno con QLoRA y Unsloth sobre 1.368 ejemplos, de los cuales unos 535 son rechazos corteses para preguntas fuera del alcance de los hechos suministrados.

Es relevante como ejemplo de adaptador de dominio muy pequeno (0,1 GB en el repositorio) que combina un motor determinista con un LLM para tareas culturales especializadas, y como caso practico de ajuste fino con Unsloth y TRL. El propio autor lo marca como experimental y no apto para decidir muhurthams reales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre transformer Gemma 4 E2B; r 8, alpha 8, dropout 0,1 |
| Parametros totales | No disponible (adaptador LoRA; el modelo base es Gemma 4 E2B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | El modelo base se distribuye en bnb-4bit; el adaptador no especifica cuantizaciones propias |
| Idiomas soportados | Telugu (te) e ingles (en); tenglish de forma implicita |
| Licencia | gemma |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA de rango 8 y alpha 8 con dropout 0,1 montado sobre `unsloth/gemma-4-E2B-it-unsloth-bnb-4bit`, un Gemma 4 E2B cuantizado en 4 bits con Unsloth. El entrenamiento se realizo con QLoRA, tasa de aprendizaje 2e-4, 3 epocas y batch efectivo de 16, lo que supone 258 pasos y aproximadamente 9 minutos en una unica RTX 5090. La libreria declarada es PEFT y las etiquetas incluyen sft, unsloth y trl.

El conjunto de entrenamiento consta de 1.368 ejemplos: respuestas generadas por el motor de panchang, explicaciones escritas a mano en tres idiomas y alrededor de 535 rechazos corteses para preguntas fuera del alcance de los hechos aportados. Las preguntas reales recogidas de la web se excluyeron del entrenamiento y se reservaron solo para pruebas. La perdida de validacion reportada es 0,232, medida en parte sobre temas no vistos durante el entrenamiento. No se menciona el uso de RLHF ni DPO.

## Capacidades

- Generacion de texto conversacional en ingles, telugu y tenglish.
- Redaccion de respuestas sobre panchang a partir de hechos inyectados en el prompt (tithi, nakshatram, Rahu kalam, horarios despejados, festivales, comprobaciones de fechas).
- Rechazo explicito cuando los hechos del prompt no cubren la pregunta ("I don't have that").
- No realiza aritmetica de calendario por si mismo; depende del motor externo.
- No se documentan capacidades de tool calling, agentes, vision, audio ni modo de razonamiento extendido.

## Casos de uso

- Asistente de consulta de panchang diario: un motor externo calcula tithi, nakshatram y Rahu kalam del dia, los inserta en el prompt y el adaptador redacta la respuesta en ingles, telugu o tenglish para el usuario final.
- Comprobacion de fechas de estreno de vivienda (gruhapravesam): el motor evalua la fecha candidata y el modelo explica el resultado y los horarios despejados en lenguaje natural.
- Consulta de fechas de festivales: el motor aporta las fechas calculadas y el adaptador las presenta de forma conversacional, evitando que el LLM invente datos calendaricos.
- Atencion en tenglish: usuarios que escriben telugu con caracteres latinos reciben respuestas en el mismo registro, util en chats y apps de mensajeria.
- Base para experimentos de ajuste fino de dominio: sirve como referencia reproducible de un pipeline QLoRA con Unsloth sobre Gemma 4 E2B con un dataset pequeno y controlado.
- Filtrado de alcance: los 535 ejemplos de rechazo permiten que el adaptador decline preguntas sobre costumbres, rituales o predicciones personales fuera de los hechos disponibles, reduciendo respuestas inventadas.
- Prototipo educativo: acompanamiento del libro *Fine-Tuning AI* de Laurence Moroney para demostrar adaptadores LoRA especializados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El unico dato de rendimiento reportado es la perdida de validacion de 0,232, medida parcialmente sobre temas no vistos en entrenamiento.

## Requisitos de hardware

- El adaptador LoRA ocupa aproximadamente 0,1 GB; el consumo real depende del modelo base Gemma 4 E2B.
- El modelo base se distribuye en bnb-4bit, por lo que la inferencia en 4 bits es viable en GPU consumer con 8-12 GB de VRAM (estimacion orientativa, no confirmada en la informacion disponible).
- El entrenamiento documentado se ejecuto en una unica RTX 5090 en unos 9 minutos para 258 pasos.
- Opciones de despliegue: PEFT sobre el modelo base; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. No se han proporcionado modelos comparables de la misma categoria (adaptadores LoRA de dominio sobre Gemma) en la informacion disponible.

## Limitaciones y advertencias

- Modelo experimental: el autor advierte explicitamente que no debe usarse para decidir muhurthams reales y que las explicaciones no han sido revisadas por un purohit.
- Sin los hechos del motor de panchang en el prompt, las respuestas no son fiables.
- Cuando debe redactar frases propias en telugu o tenglish sobre temas desconocidos, a veces genera texto corrupto; el ingles es mas fiable.
- Puede enunciar un hecho invertido o remitir al tipo de experto equivocado.
- Rechaza por diseno muchas preguntas sobre costumbres, rituales y predicciones personales.
- Licencia gemma: existen restricciones y obligaciones especificas para uso comercial que deben revisarse antes de produccion.
- No hay datos publicados de benchmarks, contexto maximo ni latencia.

## Enlaces

- Hugging Face: https://huggingface.co/harikarthikmanyam/panchang-v4
- Modelo base: https://huggingface.co/unsloth/gemma-4-E2B-it-unsloth-bnb-4bit
