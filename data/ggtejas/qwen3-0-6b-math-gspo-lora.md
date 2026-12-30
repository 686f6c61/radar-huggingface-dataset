# ggtejas/qwen3-0.6b-math-gspo-lora

## Resumen

`qwen3-0.6b-math-gspo-lora` es un adaptador LoRA de rango 64 desarrollado por el usuario ggtejas sobre el modelo base `Qwen/Qwen3-0.6B-Base`, orientado a mejorar el razonamiento matematico del modelo mediante refuerzo por politica de grupo (GSPO, Group Sequence Policy Optimization) implementado con TRL. El adaptador se entrena sobre 1.667 problemas del conjunto de entrenamiento MATH de EleutherAI/hendrycks_math, seleccionados concretamente porque el modelo base los resolvia en algunas de 8 muestras pero no en todas, lo que concentra el entrenamiento en la zona fronteriza de capacidad del modelo.

El resultado principal es una mejora notable en fiabilidad a una sola muestra (pass@1): pasa de 27,6% a 44,5% en MATH-500 con limite de 1.024 tokens, y de 47,8% a 61,5% en GSM8K. A k=64 la ganancia es mucho menor (de 81,0% a 87,8% en MATH-500 con 1.024 tokens), lo que indica que el adaptador mejora principalmente la consistencia y la tasa de finalizacion mas que techo de capacidad. Es un ejemplo relevante de RL ligero (0,2 GB de repo) aplicado a un modelo pequeno de 0,6B, util para investigar tecnicas de post-entrenamiento economico en entornos con recursos limitados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (rango 64) sobre transformer decoder Qwen3-0.6B-Base |
| Parametros totales | No disponible (adaptador LoRA sobre base de 0.6B; tamano de repo 0,2 GB) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible explicitamente; evaluado con limites de generacion de 1.024 y 2.048 tokens |
| Tipos de cuantizacion | No disponible (adaptador PEFT en safetensors; la cuantizacion se aplica al modelo base) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (adaptador PEFT/LoRA, libreria `peft`) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre `Qwen/Qwen3-0.6B-Base`, un transformer decoder denso de 0,6 mil millones de parametros de la familia Qwen3. La adaptacion usa LoRA de rango 64 y se entrena con GSPO (Group Sequence Policy Optimization) mediante TRL, durante 600 actualizaciones con recorte de la razon de cada completion en un rango de 3e-4 a 4e-4. El dataset de entrenamiento consta de 1.667 problemas del split de entrenamiento de MATH (EleutherAI/hendrycks_math), filtrados para incluir solo aquellos en los que el modelo base acerto en al menos 1 de 8 intentos pero no en todos. La recompensa es 1 si la respuesta dentro de `\boxed{}` es correcta y 0 en caso contrario.

El prompt de entrenamiento y evaluacion es texto plano sin plantilla de chat: la pregunta, un salto de linea, la instruccion "Please reason step by step, and put your final answer within \boxed{}." y un salto de linea final. No se reporta uso de RLHF ni DPO, ni datos adicionales fuera de MATH. Se trata de un unico run de entrenamiento con una sola semilla.

## Capacidades

- Generacion de texto con razonamiento matematico paso a paso.
- Resolucion de problemas aritmeticos y de matematicas escolares (GSM8K, GSM-Symbolic, MATH).
- Produccion de respuestas finales estructuradas dentro de `\boxed{}`.
- Mejora de la fiabilidad y consistencia del modelo base en problemas fronterizos.
- Inferencia con muestreo multiple (pass@k) para aumentar la tasa de acierto a costa de mas computo.
- Capacidad conversacional declarada en los tags del repo, aunque el prompt recomendado es texto plano sin plantilla de chat.
- No se documentan capacidades de tool calling, uso de agentes, vision, audio ni modo thinking.

## Casos de uso

- Evaluacion comparativa de tecnicas RL para modelos pequenos: el adaptador sirve como linea base reproducible (un run, una semilla) para medir el impacto de GSPO con LoRA sobre Qwen3-0.6B frente a SFT o DPO.
- Investigacion academica en entornos con GPU limitada: el tamano de 0,2 GB permite entrenar y evaluar en una sola GPU de consumo, facilitando experimentos de ablacion sobre filtrado de datos y rango LoRA.
- Generacion de soluciones paso a paso para conjuntos tipo MATH y GSM8K en pipelines de investigacion, con opcion de votacion mayoritaria usando k muestras.
- Prototipos de tutoria matematica en ingles para problemas de nivel escolar, aprovechando la mejora de pass@1 en GSM8K (de 47,8% a 61,5%).
- Evaluacion de robustez en GSM-Symbolic: la mejora (de 39,1% a 54,5%) permite estudiar generalizacion a variantes simbolicas sin reentrenar.
- Baseline de referencia en articulos o informes que comparen adaptadores LoRA ligeros sobre modelos de menos de 1B en tareas de razonamiento.

## Benchmarks y rendimiento

| Conjunto de prueba | Limite de tokens | k | Base | Adaptador |
|---|---|---|---|---|
| MATH-500 | 1.024 | 1 | 27,6% | 44,5% |
| MATH-500 | 1.024 | 64 | 81,0% | 87,8% |
| MATH-500 | 2.048 | 1 | 30,1% | 45,4% |
| MATH-500 | 2.048 | 64 | 86,2% | 90,2% |
| GSM8K | 1.024 | 1 | 47,8% | 61,5% |
| GSM-Symbolic | 1.024 | 1 | 39,1% | 54,5% |

Los resultados corresponden a pass@k a temperatura 1,0. Segun el autor, con igual numero de respuestas finalizadas a 2.048 tokens, la ganancia cae de +4,0 a +1,2 puntos, lo que podria ser compatible con cero.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base de 0,6B ocupa aproximadamente 1,2 GB en fp16 y alrededor de 0,5 GB en cuantizacion de 4 bits, mas el adaptador LoRA de 0,2 GB; cifras no publicadas por el autor.
- GPU recomendadas: cualquier GPU de consumo con al menos 4 GB de VRAM es suficiente; tambien funciona en GPU de datacenter como A100 o H100 sin aprovecharlas.
- Cabe en GPU de consumo: si, en tarjetas tipo RTX 3060, RTX 4060, RTX 4090 o incluso GPUs integradas con cuantizacion.
- Opciones de despliegue: carga via `peft` sobre `Qwen/Qwen3-0.6B-Base`; para servirlo con vLLM o Ollama es necesario fusionar el adaptador en el modelo base o convertirlo a GGUF. No se documentan recetas especificas.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | MATH-500 (pass@1) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ggtejas/qwen3-0.6b-math-gspo-lora | 0,6B + LoRA r64 | No disponible | 44,5% (1.024 tok) | Apache 2.0 | Hugging Face |
| Qwen/Qwen3-0.6B-Base | 0,6B | No disponible | 27,6% (1.024 tok) | Apache 2.0 | Hugging Face |
| Alternativas de <1B afinadas en MATH | No disponible | No disponible | No disponible | No disponible | No disponible |

La comparativa mas directa disponible en la informacion proporcionada es contra el propio modelo base; no se detallan otros adaptadores comparables.

## Limitaciones y advertencias

- Entrenado y evaluado solo en ingles; no se reporta rendimiento multilingue.
- El prompt requiere texto plano sin plantilla de chat; usar la plantilla conversacional puede degradar los resultados.
- Un unico run con una sola semilla: las diferencias pequeñas (especialmente a k=64) no son estadisticamente concluyentes segun el propio autor.
- Parte de la mejora proviene de terminar mas respuestas dentro del limite de tokens; la ganancia real con numero igual de respuestas finalizadas podria ser nula.
- Modelo de 0,6B: esperable tasa alta de alucinacion en matematicas fuera del dominio de MATH/GSM8K.
- Sin datos de sesgos documentados; no se ha realizado evaluacion de seguridad.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero se heredan las condiciones del modelo base Qwen3-0.6B-Base.
- No apto para produccion en tareas de alta precision matematica sin verificacion externa del resultado.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ggtejas/qwen3-0.6b-math-gspo-lora
- Modelo base: https://huggingface.co/Qwen/Qwen3-0.6B-Base
- Dataset de entrenamiento: https://huggingface.co/datasets/EleutherAI/hendrycks_math
- Muestras de respuestas generadas: https://huggingface.co/datasets/ggtejas/qwen3-0.6b-math-rl-samples
- Codigo y resultados completos: https://github.com/garg-tejas/teaching-mistral-to-think
