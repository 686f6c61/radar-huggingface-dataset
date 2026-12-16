# matched-ports-anon/Qwen2.5-7B-q7h-target

## Resumen

Qwen2.5-7B-q7h-target es un checkpoint de referencia publicado por el grupo anonimo `matched-ports-anon` como parte del benchmark "Matched Native References for Evaluating Chat-Vector Ports: A Benchmark of 36 Continually Pretrained Models" (en revision, 2027). Se trata de una continuacion de preentrenamiento (continued pretraining) del modelo base Qwen/Qwen2.5-7B sobre el corpus OpenWebMath, con 1.000 pasos de optimizador de 32.000 tokens cada uno (aproximadamente 33 millones de tokens), learning rate constante de 5e-5 y semilla 0. El resultado es un checkpoint de 7.615.616.512 parametros (unos 7,6 mil millones) en formato safetensors, en precision bfloat16, sin ningun tipo de ajuste por instrucciones.

Su relevancia es puramente metodologica: el benchmark necesita una referencia "nativa" del modelo reentrenado (no portado) para medir la calidad de tecnicas de portado de vectores de chat entre modelos emparentados. El autor lo publica porque no existe en otro sitio. No es un modelo pensado para uso como asistente, producto ni aplicacion final: es un artefacto de investigacion que permite comparar diferencias de pesos entre ejecuciones emparejadas ("matched runs") y puntuar metodos de portado con los scorers del benchmark.

La arquitectura subyacente es la de Qwen2.5-7B (transformer decoder-only de la familia Qwen2), con plantilla de chat incluida en el repo (`chat_template.jinja`) pero sin entrenamiento conversacional. La licencia es Apache 2.0, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Qwen2 / Qwen2.5) |
| Parametros totales | 7.615.616.512 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | no disponible (solo se publica bfloat16) |
| Idiomas soportados | no disponible (datos de entrenamiento mayoritariamente en ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (sharded), bfloat16; incluye `config.json`, `generation_config.json`, tokenizer, `chat_template.jinja` y `SHA256SUMS` |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen2.5-7B en el commit `d149729398750b98c0af14eb82c78cfe92750796` y aplica continuacion de preentrenamiento con prediccion de siguiente token sobre texto crudo de OpenWebMath (open-web-math/open-web-math, licencia ODC-BY 1.0). El entrenamiento consistio en 1.000 pasos de optimizador, cada uno de 32.000 tokens (unos 33 millones de tokens en total), con secuencias empaquetadas a 1.024 tokens, learning rate constante de 5e-5, pesos en float32 con autocast en bfloat16 y semilla 0. Se etiqueta como la continuacion "hard" del benchmark (dominio matematico).

La version publicada es una copia en bfloat16 de los pesos float32 de entrenamiento (redondeo al par mas cercano, el mismo que aplica vLLM al cargar los pesos float32 en bfloat16); los pesos float32 originales no se publican. No hubo RLHF, DPO ni ajuste por instrucciones: es texto crudo. El benchmark aplico despues su receta de instruction tuning sobre este checkpoint para producir la referencia reentrenada (`matched-ports-anon/Qwen2.5-7B-q7h-TN-100k`), cuya model card documenta esa receta. El modelo debe cargarse con transformers 5.x (la config usa `rope_parameters` y `dtype`) o con vLLM.

## Capacidades

- Generacion de texto autoregresiva por prediccion de siguiente token sobre texto crudo.
- Continuacion de preentrenamiento en dominio matematico (OpenWebMath), orientada a reducir la perdida de texto propio del benchmark.
- No tiene ajuste por instrucciones: no es un asistente conversacional ni sigue instrucciones de forma fiable.
- No se ha entrenado con datos de chat; el uso de la plantilla de chat es protocolo del benchmark, no una propiedad del modelo.
- No dispone de tool calling, function calling ni soporte de agentes entrenado.
- No dispone de modo thinking, vision ni audio.
- Multilingue: no disponible; el texto de entrenamiento es mayoritariamente en ingles.
- Su funcion principal es servir como referencia de benchmark (target reentrenado) y como objeto de analisis de diferencias de pesos entre ejecuciones emparejadas.

## Casos de uso

- Referencia de benchmark para portado de vectores de chat: se usa como "retrained reference" al puntuar metodos de portado con los scorers del benchmark, comparando el modelo portado contra este checkpoint nativo reentrenado.
- Analisis de diferencias de pesos entre ejecuciones emparejadas: permite calcular deltas de pesos frente al modelo base Qwen2.5-7B y frente al donor (`Qwen2.5-7B-donor-B-100k`) para estudiar el efecto del continued pretraining con la misma receta y semilla.
- Calibracion de scorers del benchmark: al ser un target oficial (`q7h`), sirve para validar que los scorers producen puntuaciones coherentes sobre un modelo no ajustado por instrucciones.
- Evaluacion de perdida en dominio matematico: el propio autor indica que la calidad en su dominio se midio mediante la perdida de texto propio del benchmark, por lo que es util como linea base de perdida en OpenWebMath.
- Estudio de degradacion por falta de instruction tuning: con IFEval prompt-level strict al 17,0% sirve como suelo de comparacion frente a la version TN-100k ajustada por instrucciones.
- Reproducibilidad de experimentos: el repo incluye `SHA256SUMS` con el hash de cada fichero, lo que permite verificar integridad en pipelines de evaluacion reproducibles.
- Investigacion academica sobre transferencia entre modelos emparentados: es un artefacto de estudio para papers sobre portado de vectores de chat, no para despliegue en producto.

## Benchmarks y rendimiento

El unico resultado publicado en la informacion disponible es la evaluacion IFEval del benchmark (canonical reference score):

| Benchmark | Metrica | Valor |
|---|---|---|
| IFEval | prompt-level strict, 541 prompts, greedy, respuestas truncadas, seed 0 (`reference/a40_cut`) | 17,0% (modelo sin ajuste por instrucciones) |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con 7,6 mil millones de parametros en bfloat16, aproximadamente 15,2 GB solo para pesos, mas overhead de activaciones y KV cache; el repo ocupa 15,2 GB en safetensors.
- GPU recomendadas: A100 40/80 GB, H100, L40S o similares para inferencia en bfloat16 con margen; el benchmark puntuo todos los modelos con vLLM 0.31.0 y lm-evaluation-harness 0.4.13 en bfloat16 y decodificacion greedy.
- Cabe en GPU consumer: si, en tarjetas con 24 GB o mas (por ejemplo RTX 4090) en bfloat16 con cuantizacion o con secuencias cortas; en tarjetas de 16 GB requeriria cuantizacion a 8 o 4 bits, aunque el autor no publica variantes cuantizadas.
- Opciones de despliegue: transformers 5.x (requerido por el uso de `rope_parameters` y `dtype` en la config) o vLLM; no se documentan otros formatos (GGUF, Ollama, TGI) en la informacion disponible.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Ajuste por instrucciones | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen2.5-7B-q7h-target (este) | 7.615.616.512 | no disponible | No (solo continued pretraining en OpenWebMath) | Apache 2.0 | Hugging Face, safetensors bfloat16 |
| Qwen/Qwen2.5-7B (modelo base) | 7.615.616.512 | no disponible | No (base preentrenado) | Apache 2.0 | Hugging Face |
| matched-ports-anon/Qwen2.5-7B-q7h-TN-100k | no disponible | no disponible | Si (receta de instruction tuning del benchmark) | no disponible | Hugging Face |
| matched-ports-anon/Qwen2.5-7B-donor-B-100k | no disponible | no disponible | No (base entrenado con la receta del benchmark, seed 0) | no disponible | Hugging Face |

## Limitaciones y advertencias

- Es un checkpoint de continued pretraining en bruto: no tiene instruction tuning, ni safety tuning, ni evaluacion de seguridad; puede generar texto falso, danoso u ofensivo.
- Uso fuera de alcance segun el autor: no usar como asistente ni en ningun producto; no usar en contextos medicos, legales o financieros; no usar de forma que infrinja la licencia o los terminos de uso aceptable del modelo base.
- Una sola ejecucion de continued pretraining (semilla 0); la calidad en su propio dominio solo se midio con la perdida de texto propio del benchmark.
- Los datos de entrenamiento son mayoritariamente en ingles; no se midio la calidad en otros idiomas o campos mas alla de las tareas reportadas.
- No se entreno con datos de chat; cualquier uso de la plantilla de chat es protocolo del benchmark y no una propiedad del modelo.
- La version publicada es una copia en bfloat16; los pesos float32 no se liberan, y las diferencias con estos son del orden del redondeo bfloat16.
- Restricciones de licencia: Apache 2.0, como el modelo base; el texto de entrenamiento (OpenWebMath) es ODC-BY 1.0 y el modelo no lo redistribuye.
- Cualquier uso en produccion requeriria, como minimo, ajuste por instrucciones y evaluacion de seguridad adicionales, que este artefacto no incluye.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/matched-ports-anon/Qwen2.5-7B-q7h-target
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-7B
- Referencia reentrenada con instruction tuning del benchmark: https://huggingface.co/matched-ports-anon/Qwen2.5-7B-q7h-TN-100k
- Donor del benchmark: https://huggingface.co/matched-ports-anon/Qwen2.5-7B-donor-B-100k
- Dataset de entrenamiento: https://huggingface.co/datasets/open-web-math/open-web-math
