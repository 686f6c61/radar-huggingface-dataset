# dryson/redmask-coder-merged

## Resumen

redmask-coder-merged es un checkpoint completo y autónomo de la línea de modelos de codigo de dryson, resultado de fusionar el adaptador LoRA `dryson/redmask-coder` en su checkpoint base. El autor indica que el nombre del checkpoint original no se publica de forma intencionada, por lo que no se puede rastrear con certeza el modelo fundacional sobre el que se construye. El repositorio se presenta como un alias heredado (legacy) de la release canonica `dryson/redmask-1-flash`.

El modelo tiene aproximadamente 9.653 millones de parametros en pesos BF16 repartidos en shards safetensors, con un tamano de repositorio de 19,3 GB. Se etiqueta como `image-text-to-text` y `qwen3_5` en los metadatos del Hub, aunque la model card solo documenta uso de generacion de texto mediante `AutoModelForCausalLM`. El ajuste se realizo sobre 5.000 ejemplos de `dryson/redmask-coder-data` centrados en escenas Three.js, escenas 3D kawaii, instrucciones de Python y flujos zet-v4.

Su relevancia es limitada y de nicho: el propio autor advierte que no es un modelo de codigo apto para produccion, que solo se evaluo con dos prompts cortos y que la evaluacion mostro preambulos de razonamiento coherentes pero sin codigo terminado dentro de los 160 tokens. Los benchmarks publicados lo situan por debajo de otros modelos de la misma familia en tareas de conocimiento general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo decoder-only (etiqueta de Hub `qwen3_5`; arquitectura exacta no documentada) |
| Parametros totales | 9.653.104.368 (aproximadamente 9,65B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 en el repositorio; evaluado en 4-bit NF4 en los benchmarks del autor |
| Idiomas soportados | no disponible |
| Licencia | MIT (con licencias upstream aplicables) |
| Formato de pesos | safetensors (shards, BF16) |

## Arquitectura y entrenamiento

La model card no detalla la arquitectura interna mas alla de la etiqueta `qwen3_5` en los metadatos del Hub y del uso de `AutoModelForCausalLM`. No se especifican mecanismos de atencion, tipo de normalizacion, funcion de activacion ni innovaciones tecnicas como decodificacion especulativa o atencion lineal. Tampoco se documenta la longitud de contexto soportada.

El entrenamiento consistio en ajuste por instrucciones sobre 5.000 ejemplos del dataset `dryson/redmask-coder-data`, que cubre escenas Three.js, escenas 3D kawaii, instrucciones de Python y flujos de trabajo zet-v4. Se aplico QLoRA durante 100 pasos con rango 32, alpha 64 y tasa de aprendizaje 5e-5, alcanzando una perdida final de entrenamiento de aproximadamente 1,43. No se menciona uso de RLHF, DPO ni datos de preferencia. El checkpoint publicado es la fusion del adaptador LoRA resultante en su modelo base.

## Capacidades

- Generacion de texto conversacional con plantilla de chat (`apply_chat_template`).
- Generacion de codigo orientado a escenas Three.js y escenas 3D kawaii, segun el dataset de ajuste.
- Instrucciones de Python y flujos de trabajo zet-v4.
- Razonamiento previo a la respuesta: la evaluacion del autor observa preambulos de razonamiento coherentes, aunque sin codigo finalizado dentro de 160 tokens.
- Capacidad multimodal declarada en metadatos (`image-text-to-text`), no documentada en la model card.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible.

## Casos de uso

- Prototipado de escenas Three.js: el modelo se ajusto especificamente con ejemplos de escenas Three.js, por lo que puede emplearse para generar borradores iniciales de codigo de escena (cubo rotatorio, luces, camaras) que el desarrollador revisa y completa manualmente.
- Exploracion de escenas 3D kawaii: dado el sesgo del dataset hacia escenas 3D kawaii, resulta util como punto de partida para generar configuraciones y geometrias base en proyectos creativos.
- Asistente de instrucciones de Python en entornos de aprendizaje: puede generar explicaciones y esbozos de codigo Python para tareas docentes, siempre con verificacion manual del resultado.
- Generacion de preambulos de razonamiento: por su comportamiento observado, puede usarse para producir borradores de planificacion o descomposicion de tareas antes de pasar a un modelo de codigo mas capaz.
- Flujos zet-v4: el ajuste incluye ejemplos de flujos zet-v4, por lo que puede servir para generar plantillas de esos flujos en pipelines internos del autor.
- Banco de pruebas de evaluacion: util como modelo de referencia en experimentos de comparacion dentro de la familia redmask/zet, ya que el autor publica resultados con lm-evaluation-harness en el dataset `dryson/model-benchmarks`.
- No se recomienda su uso en atencion al cliente, generacion de codigo en produccion ni tareas que requieran contexto largo, al no estar documentadas esas capacidades.

## Benchmarks y rendimiento

Evaluado con lm-evaluation-harness (`0.4.14.dev0`) en una unica NVIDIA T4. Tareas core con 100 ejemplos por tarea y `acc_norm`; tareas expandidas con 50 ejemplos por tarea. Precision fp16 para los modelos autonomas, salvo `redmask-coder-merged`, cargado en 4-bit NF4. El modelo `redmask-coder-merged` no aparece en las tablas publicadas; los resultados mostrados corresponden a otros modelos de la familia.

### Tareas core (n=100 por tarea, acc_norm)

| Modelo | ARC-e | HellaSwag | PIQA |
|---|---:|---:|---:|
| zet-1 | 0,61 | 0,50 | 0,68 |
| zet-1-granite-v4 | 0,77 | 0,58 | 0,73 |
| zet-1.1-flash | 0,78 | 0,65 | 0,73 |
| zet-1.3-flash | 0,47 | 0,57 | 0,73 |
| redmask-1.0 | 0,29 | 0,28 | 0,50 |
| redmask-1.0-chat | 0,29 | 0,25 | 0,46 |
| redmask-1-flash | 0,80 | 0,68 | 0,84 |
| redmask-coder-superflash | 0,65 | 0,52 | 0,65 |

### Tareas expandidas (n=50 por tarea)

| Modelo | WinoGrande | OBQA | TruthfulQA | LAMBADA acc | LAMBADA ppl |
|---|---:|---:|---:|---:|---:|
| zet-1 | 0,48 | 0,30 | 0,51 | 0,24 | 78,73 |
| zet-1-granite-v4 | 0,74 | 0,38 | 0,62 | 0,44 | 10,10 |
| zet-1.1-flash | 0,72 | 0,50 | 0,56 | 0,44 | 11,66 |
| zet-1.3-flash | 0,66 | 0,32 | 0,38 | 0,34 | 25,43 |
| redmask-1.0 | 0,50 | 0,26 | 0,46 | 0,00 | 4,41e6 |
| redmask-1.0-chat | 0,52 | 0,28 | 0,43 | 0,00 | 5,59e7 |
| redmask-1-flash | 0,72 | 0,38 | 0,60 | 0,62 | 4,87 |
| redmask-coder-superflash | 0,64 | 0,34 | 0,46 | 0,08 | 378,35 |

Benchmarks no ejecutados segun el autor: TerminalBench y DeepSWE (requieren Docker y un endpoint externo), GSM8K (demasiado lento en T4 con `max_new_tokens=4096`) y HumanEval (requiere ejecucion de codigo en sandbox). No se ejecuto ningun benchmark con muestra completa; con estas muestras pequenas el error estandar es de aproximadamente 0,04-0,07 y las diferencias por debajo de 0,05 no son significativas.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 19,3 GB de pesos, mas overhead de activaciones y KV cache; en la practica requiere del orden de 22-24 GB en BF16.
- En 4-bit NF4 (configuracion usada por el autor en benchmarks): del orden de 5-6 GB de pesos, con overhead adicional; viable en GPUs consumer de 8-12 GB.
- GPU recomendadas: NVIDIA T4 (usada por el autor, con cuantizacion 4-bit), A100 40/80 GB, H100, L40S para BF16; RTX 4090 (24 GB) para BF16 con margen ajustado; RTX 3090 (24 GB) similar; RTX 4070/4080 (12-16 GB) solo con cuantizacion.
- Cabe en GPU consumer: si, en cuantizacion 4-bit en GPUs de 8-12 GB; en BF16 solo en GPUs de 24 GB o mas.
- Opciones de despliegue: transformers (`AutoModelForCausalLM.from_pretrained` con `device_map="auto"`), vLLM, TGI y llama.cpp/Ollama si se generan conversiones GGUF (no se publican cuantizaciones GGUF en el repositorio).
- Latencia y throughput estimados: no disponible; el autor no publica mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Rendimiento (ARC-e / HellaSwag / PIQA) | Disponibilidad |
|---|---|---|---|---|---|
| redmask-coder-merged | ~9,65B | no disponible | MIT | no evaluado en las tablas | Hugging Face, safetensors BF16 |
| redmask-1-flash | no disponible | no disponible | no disponible | 0,80 / 0,68 / 0,84 | Hugging Face |
| redmask-coder-superflash | no disponible | no disponible | no disponible | 0,65 / 0,52 / 0,65 | Hugging Face |
| zet-1.1-flash | no disponible | no disponible | no disponible | 0,78 / 0,65 / 0,73 | Hugging Face |
| redmask-1.0 | no disponible | no disponible | no disponible | 0,29 / 0,28 / 0,50 | Hugging Face |

La comparativa se limita a la familia publicada por el mismo autor (dryson) porque no se dispone de datos de modelos externos equivalentes en la informacion proporcionada. `redmask-1-flash` es la release canonica a la que apunta este alias y presenta los mejores resultados de la familia en las tareas core. `redmask-coder-merged` no tiene fila propia en las tablas de benchmarks, por lo que no se puede comparar numericamente con sus hermanos.

## Limitaciones y advertencias

- El autor declara explicitamente que no es un modelo de codigo para produccion y recomienda verificar cada comando y archivo generado.
- Evaluacion muy limitada: solo dos prompts cortos; no se reclaman puntuaciones de benchmark para este checkpoint concreto.
- En la evaluacion se observaron preambulos de razonamiento coherentes pero sin codigo finalizado dentro de 160 tokens, lo que sugiere respuestas largas o incompletas en tareas de codigo.
- El nombre del checkpoint base no se publica de forma intencionada, lo que impide auditar el linaje del modelo y las licencias upstream aplicables.
- Licencia MIT declarada, pero con licencias upstream y del dataset que siguen aplicando; no se identifican cuales son, lo que supone un riesgo para uso comercial.
- No se documentan idiomas soportados, longitud de contexto, sesgos conocidos ni comportamiento multilingue.
- La etiqueta `image-text-to-text` en el Hub sugiere capacidad multimodal no documentada ni verificada en la model card.
- Riesgo de alucinacion no cuantificado; el ajuste con solo 5.000 ejemplos y 100 pasos QLoRA sugiere un ajuste superficial sobre el modelo base.
- Los benchmarks de la familia se ejecutaron con muestras pequenas (50-100 ejemplos), con error estandar de 0,04-0,07; no hay benchmarks de codigo (HumanEval, GSM8K) ni de agentes (TerminalBench, DeepSWE).
- Repositorio con 262 descargas y 2 likes en el momento de la consulta; adopcion muy baja y sin senales de mantenimiento comunitario.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/dryson/redmask-coder-merged
- Release canonica: https://huggingface.co/dryson/redmask-1-flash
- Dataset de entrenamiento: https://huggingface.co/dryson/redmask-coder-data
- Dataset de benchmarks: https://huggingface.co/datasets/dryson/model-benchmarks
- lm-evaluation-harness: https://github.com/EleutherAI/lm-evaluation-harness
