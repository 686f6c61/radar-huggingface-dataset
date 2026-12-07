# luyuanxu/agent3-qwen3-4b-intent-lora

## Resumen

Accord Agent 3 · Pilot intent classifier es un adaptador LoRA de rango 16 entrenado sobre el modelo base Qwen3-4B-Instruct-2507. Lo desarrolla el autor luyuanxu en el contexto del asistente de escrow por hitos de Accord, y su funcion es clasificar mensajes de usuario en un conjunto cerrado de ocho intenciones (query, deposit, acceptMilestone, submitDelivery, requestChanges, claimMilestone, unsupported, unclear), devolviendo ademas el identificador de hito y el idioma normalizado de salida en formato JSON. El adaptador se publica como piloto de 24 ejemplos de entrenamiento y 5 de validacion, derivados de 11 semillas etiquetadas sobre un unico acuerdo de desarrollo.

El modelo no es un generador de proposito general, sino un componente de enrutamiento dentro de un pipeline mayor: la aplicacion aplica reglas fijas y verifica el estado del escrow antes de permitir que el propietario de la cartera confirme una transaccion. Esta especializacion lo hace relevante para quienes construyen agentes con separacion estricta entre clasificacion de intencion y ejecucion de acciones financieras, aunque su tamano de datos de entrenamiento limita seriamente la generalizacion.

Tecnicamente es un adaptador PEFT de aproximadamente 0,1 GB sobre Qwen3-4B-Instruct-2507, entrenado con QLoRA (cuantizacion 4-bit NF4) en una unica RTX 3090, con 18 pasos de optimizador en tres epocas. La model card advierte explicitamente de que se trata de un piloto y remite a una version formal posterior entrenada con 500 ejemplos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (rango 16) sobre transformer decoder-only Qwen3-4B-Instruct-2507 |
| Parametros totales | No disponible para el adaptador; el modelo base Qwen3-4B-Instruct-2507 tiene 4 mil millones |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (heredada del modelo base Qwen3-4B-Instruct-2507) |
| Tipos de cuantizacion | Entrenado con QLoRA en 4-bit NF4; el adaptador se distribuye en safetensors; el base admite las cuantizaciones habituales de Qwen3-4B |
| Idiomas soportados | Ingles, espanol, chino |
| Licencia | No disponible |
| Formato de pesos | Safetensors (adaptador PEFT); requiere tokenizer de Qwen/Qwen3-4B-Instruct-2507 |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen3-4B-Instruct-2507, un transformer decoder-only de 4 mil millones de parametros. El entrenamiento uso LoRA de rango 16 con cuantizacion 4-bit NF4 del modelo base, learning rate de 0,0001 y cuatro ejemplos por actualizacion de optimizador. Con 24 ejemplos de entrenamiento y tres epocas se completaron 18 pasos de optimizador en una sola RTX 3090. Todos los ejemplos cupieron dentro del limite de tokens del modelo base.

El dataset piloto partio de 11 semillas etiquetadas que cubrian las ocho intenciones sobre un unico acuerdo de desarrollo: cuatro semillas adaptaban situaciones de tres paginas de ayuda de Upwork y siete fueron generadas. Un generador de candidatos reescribio las peticiones en ingles, espanol y chino, reteniendo 29 peticiones y descartando cuatro por redaccion demasiado similar. La division se hizo por semilla para evitar fuga entre variantes: dos semillas aportaron cinco peticiones de validacion y el resto 24 de entrenamiento. Cada fila contiene el system prompt de produccion, un turno de usuario que combina la peticion con el estado del contrato y una etiqueta JSON del asistente. No se menciona RLHF ni DPO; el ajuste es supervisado puro sobre etiquetas estructuradas.

## Capacidades

- Clasificacion de intencion en ocho categorias cerradas: query, deposit, acceptMilestone, submitDelivery, requestChanges, claimMilestone, unsupported y unclear.
- Extraccion del identificador de hito (milestoneId) a partir de referencias del lenguaje natural, incluyendo referencias indirectas como "beta" asociada al segundo hito.
- Normalizacion del idioma de salida a partir de peticiones en ingles, espanol y chino.
- Generacion de salida estructurada en JSON con las claves kind, milestoneId y language.
- Manejo de contexto de contrato: recibe el estado del escrow (por ejemplo, "funded: true" y la lista de hitos con su estado de pago) junto al mensaje del usuario.
- Capacidad de marcar peticiones ambiguas como unclear y acciones no soportadas como unsupported.
- No se documenta soporte de tool calling generico, razonamiento multi-paso ni modo thinking en la informacion disponible.

## Casos de uso

- Enrutamiento de intenciones en asistentes de escrow: el adaptador clasifica el mensaje del usuario y devuelve la accion candidata, que la aplicacion valida contra reglas fijas antes de cualquier movimiento de fondos.
- Automatizacion de atencion al cliente en plataformas de freelancing: distingue entre consultas de saldo, solicitudes de deposito y aprobaciones de hito, permitiendo respuestas y flujos diferenciados sin intervencion humana en el primer nivel.
- Pre-filtrado de acciones sensibles en agentes financieros: al etiquetar como unsupported o unclear las peticiones fuera de alcance, el sistema evita que el modelo generativo principal ejecute operaciones no previstas.
- Soporte multilingue en mercados internacionales: al normalizar el idioma de salida en ingles, espanol y chino, permite mantener una interfaz coherente con usuarios de distintas regiones sobre el mismo contrato.
- Extraccion de referencias a hitos en texto libre: la asociacion de terminos como "beta" o "primer boceto" al indice de hito correspondiente facilita la trazabilidad en paneles de gestion de proyectos con multiples entregas.
- Prototipado rapido de clasificadores de dominio: al ser un adaptador PEFT de 0,1 GB sobre un base de 4B, sirve como plantilla para validar pipelines de QLoRA en una sola GPU de consumo antes de escalar a un conjunto de datos mayor.
- Investigacion sobre separacion clasificador-ejecutor: util como referencia metodologica para estudiar como aislar la clasificacion de intencion del razonamiento generativo en agentes con acciones irreversibles.

## Benchmarks y rendimiento

La model card solo publica la perdida media de validacion sobre 5 ejemplos, sin exactitud retenida:

| Checkpoint | Perdida media en los 5 ejemplos de validacion |
|---|---:|
| Antes del entrenamiento | 1,1342 |
| Epoca 1 | 0,0198 |
| Epoca 2 | 0,0000 (redondeado) |
| Epoca 3 | 0,0000 (redondeado) |

El autor indica explicitamente que el registro del piloto no contiene ninguna medicion de exactitud sobre un conjunto retenido para estos pesos. La comparacion posterior 32/80/40 (base Qwen, LoRA formal v1 y GPT alojado) corresponde a la version formal y no a este adaptador piloto. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el adaptador pesa unos 0,1 GB; el modelo base Qwen3-4B-Instruct-2507 en BF16 requiere aproximadamente 8 GB de VRAM, y en cuantizacion 4-bit alrededor de 3-4 GB.
- GPU recomendadas: RTX 3090 (usada para el entrenamiento), RTX 4090, A100 o H100 para despliegue de mayor throughput.
- Cabe en GPU de consumo: si, en tarjetas con 8 GB o mas en BF16 y en tarjetas de 4-6 GB con el base cuantizado.
- Opciones de despliegue: transformers con peft (procedimiento documentado en la model card), y previsiblemente vLLM, TGI o llama.cpp tras fusionar el adaptador con el base y convertir a GGUF; la model card solo documenta la carga via PEFT.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; el ejemplo de la model card usa decodificacion greedy con max_new_tokens de 96.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| agent3-qwen3-4b-intent-lora (este) | Adaptador sobre 4B | No disponible | Clasificacion de intencion en dominio escrow, 24 ejemplos | No disponible | Hugging Face (adaptador PEFT) |
| Qwen/Qwen3-4B-Instruct-2507 | 4B | No disponible en la informacion proporcionada | Generacion de proposito general | No disponible en la informacion proporcionada | Hugging Face |
| agent3-qwen3-4b-intent-merged-formal-v1 | 4B fusionado | No disponible | Version formal con 500 ejemplos | No disponible | Hugging Face (BF16 standalone) |

La model card cita una comparacion de tres modelos (base Qwen, LoRA formal v1 y GPT alojado) sobre un conjunto de 32/80/40 ejemplos, pero no se incluyen los resultados numericos en la informacion disponible.

## Limitaciones y advertencias

- Entrenado sobre un unico acuerdo de desarrollo y 24 ejemplos: la generalizacion a otros contratos, dominios o vocabularios es muy limitada.
- Los cinco ejemplos de validacion miden ajuste a ese mismo acuerdo, no capacidad real de clasificacion; no hay exactitud retenida publicada.
- La perdida de validacion de 0,0000 en las epocas 2 y 3 sugiere sobreajuste severo con solo 18 pasos de optimizador.
- Riesgo de alucinacion en el sentido de asignar un milestoneId incorrecto o inventar una intencion valida ante entradas fuera de distribucion; la aplicacion debe validar la salida y consultar el estado del escrow antes de actuar.
- La licencia no esta disponible, lo que impide confirmar si se permite uso comercial; ademas, la licencia del adaptador puede estar condicionada por la del modelo base Qwen3-4B-Instruct-2507.
- El soporte multilingue se limita a ingles, espanol y chino, y solo para la tarea de clasificacion; no implica capacidad generativa multilingue.
- No se documenta soporte de tool calling generico ni razonamiento multi-paso; el adaptador debe usarse como clasificador, no como agente autonomo.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin validacion externa de la comunidad.
- La model card remite a la version formal v1 para uso en produccion; este piloto no deberia desplegarse sin una evaluacion propia sobre datos representativos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/luyuanxu/agent3-qwen3-4b-intent-lora
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Model card formal v1: https://huggingface.co/Agentic-AI-Group-8/agent3-qwen3-4b-intent-lora-formal-v1
- Modelo fusionado BF16 formal v1: https://huggingface.co/Agentic-AI-Group-8/agent3-qwen3-4b-intent-merged-formal-v1
- Copia del adaptador en la organizacion: https://huggingface.co/Agentic-AI-Group-8/agent3-qwen3-4b-intent-lora
- Notas de entrenamiento del piloto: https://github.com/qiaoyan11/Plain-language-to-smart-contracts/blob/a2b181ae53144b5148e2fbc7e012e68d230c6ab0/finetune/agent3/PILOT_TRAINING.md
- Filas de entrenamiento originales: https://github.com/qiaoyan11/Plain-language-to-smart-contracts/blob/f0e6ef8/finetune/agent3/data/train.jsonl
- Filas de validacion originales: https://github.com/qiaoyan11/Plain-language-to-smart-contracts/blob/f0e6ef8/finetune/agent3/data/valid.jsonl
