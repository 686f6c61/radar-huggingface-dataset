# AqeelShah/schema-native-qwen2.5-1.5b-lora

## Resumen

Schema-native-qwen2.5-1.5b-lora es un adaptador LoRA desarrollado por Aqeel Abbas Shah sobre el modelo base Qwen/Qwen2.5-1.5B-Instruct. Su objetivo es especializar un modelo pequeno en la generacion de JSON valido conforme a un JSON Schema proporcionado, un problema recurrente en pipelines de extraccion de datos, tool calling y agentes que dependen de salidas estructuradas. El adaptador se entrena en dos fases: una destilacion de gramatica a pesos (SFT con QLoRA de 4 bits) y un refinamiento con GRPO sobre fallos minados, usando el conjunto epfl-dlab/JSONSchemaBench sin fuga del split de test.

La propuesta tecnica es interesante porque combina dos enfoques habitualmente separados: el modelado con decodificacion restringida por gramatica (XGrammar) y el ajuste fino del propio modelo para que internalice el formato. El resultado declarado es un incremento de 19,34 puntos porcentuales en cumplimiento sin restricciones frente al base (64,33% a 83,67%) y de 5,33 puntos cuando se combina con XGrammar (90,00% a 95,33%), con reduccion de bucles degenerados de 8 a 2. El adaptador ocupa 0,1 GB y se distribuye con licencia Apache 2.0.

Por su tamano (1.500 millones de parametros en el base) y su enfoque, esta pensado para despliegues con recursos limitados, incluida una unica GPU NVIDIA L4 durante el entrenamiento. No es un modelo generalista: es un especialista en salida estructurada en ingles, y su valor esta en reducir la tasa de JSON invalido sin depender exclusivamente de un decodificador restringido en tiempo de inferencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5) con adaptador LoRA (PEFT) |
| Parametros totales | 1.500 millones (modelo base); el adaptador LoRA anade un subconjunto no especificado |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada del base Qwen2.5-1.5B-Instruct) |
| Tipos de cuantizacion | Entrenado con QLoRA 4-bit NF4; el adaptador se publica en safetensors y se puede fusionar con el base en bfloat16 |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen2.5-1.5B-Instruct, un transformer decoder-only de 1.500 millones de parametros. El entrenamiento consta de dos etapas. La primera, denominada Grammar-to-Weights Self-Distillation, consiste en un SFT con QLoRA de 4 bits (rango r=32, alpha=64) sobre 1.307 instancias JSON verificadas, sin bucles y no triviales, destiladas de rollouts del modelo base restringidos con XGrammar, sin llamadas a APIs de profesor de pago. Se ejecutaron 2 epocas en una unica NVIDIA L4 en 27,9 minutos.

La segunda etapa aplica GRPO sobre fallos minados: se identificaron 359 esquemas en los que el modelo tras el SFT fallaba y se entrenaron 200 pasos de GRPO (G=8, temperatura 1,05, learning rate 3e-5, beta 0,01) durante 112,8 minutos en la misma L4. Esta fase redujo los grupos de recompensa de varianza cero del 57,7% al 27,0%, lo que indica una senal de aprendizaje mas informativa. El dataset JSONSchemaBench se deduplico con SHA-256 y se garantizo ausencia de fuga del split de test.

## Capacidades

- Generacion de JSON valido conforme a un JSON Schema arbitrario, incluyendo restricciones de tipo, patrones regex, cotas numericas y referencias `$ref` con combinadores.
- Salida estrictamente estructurada sin necesidad obligatoria de un decodificador restringido, aunque se beneficia de combinarse con XGrammar.
- Razonamiento y generacion de texto general heredados del base Qwen2.5-1.5B-Instruct.
- Soporte de plantilla de chat mediante `apply_chat_template` del tokenizer de Qwen.
- Capacidad de operar en modo determinista (`do_sample=False`) para extraccion reproducible.
- Integracion con el ecosistema PEFT/Hugging Face Transformers para fusionar el adaptador con el base.
- No se documentan capacidades de vision, audio ni tool calling nativo en la informacion disponible.

## Casos de uso

- Extraccion de datos estructurados desde texto libre: el modelo recibe un schema y genera una instancia conforme, util para poblar bases de datos a partir de correos, formularios o articulos, reduciendo la tasa de JSON invalido frente al base sin restricciones.
- Pipelines de tool calling y function calling: al generar argumentos JSON validos contra el schema de la herramienta, disminuye el numero de llamadas fallidas por parametros mal formados en agentes.
- Generacion de fixtures y datos de prueba: se pueden producir instancias sinteticas que respeten el schema de una API para tests de integracion y validacion de contratos.
- Enriquecimiento de registros en ETL: el adaptador puede transformar registros semiestructurados en JSON conforme a un esquema canonico dentro de un flujo batch sobre GPU modesta.
- Validacion y reparacion de salidas de otros modelos: como especialista en formato, puede usarse para reescribir respuestas mal formadas de modelos mayores antes de pasarlas a un validador JSON Schema.
- Despliegue en entornos con recursos limitados: al caber en una unica GPU L4 y ocupar 0,1 GB el adaptador, es viable en estaciones de trabajo o instancias cloud economicas para tareas de estructuracion de alta frecuencia.
- Prototipado de agentes que requieren salida estructurada: permite iterar sobre esquemas sin depender de servicios externos de decodificacion restringida.

## Benchmarks y rendimiento

Resultados declarados por el autor sobre un conjunto de test estratificado de 300 esquemas de JSONSchemaBench:

| Variante | Cumplimiento global | Simple | Cotas | `$ref` / combinadores | Regex | Bucles | Latencia media |
|---|---|---|---|---|---|---|---|
| Base sin restricciones (T4) | 64,33% | 84,00% | 78,67% | 58,67% | 36,00% | 4 | 8,47 s |
| Base + XGrammar (T4) | 90,00% | 93,33% | 96,00% | 80,00% | 90,67% | 8 | 8,48 s |
| SFT sin restricciones (L4) | 75,33% | 89,33% | 92,00% | 64,00% | 56,00% | 2 | 3,76 s |
| SFT + GRPO minado sin restricciones (L4) | 83,67% | 89,33% | 86,67% | 80,00% | 78,67% | 2 | 3,47 s |
| SFT + GRPO + XGrammar hibrido (L4) | 95,33% | 94,67% | 98,67% | 90,67% | 97,33% | 2 | 3,85 s |

Las cifras indican una ganancia de 19,34 puntos porcentuales en modo sin restricciones frente al base y de 5,33 puntos en modo hibrido con XGrammar, con reduccion de bucles degenerados de 8 a 2. No se han publicado resultados adicionales de benchmarks generales (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el base de 1.500 millones en bfloat16 requiere aproximadamente 3 GB de pesos, mas overhead de activaciones y cache KV; en cuantizacion 4 bits cabe en torno a 1-1,5 GB. El adaptador anade un consumo marginal.
- GPU recomendadas: NVIDIA L4 (usada en el entrenamiento), T4, RTX 4090, A10, A100 y H100 son suficientes; el modelo cabe holgadamente en cualquier GPU consumer moderna.
- Cabe en GPU consumer: si, incluidas RTX 3060 de 12 GB, RTX 4060 Ti, RTX 4070 y superiores; incluso GPUs de 8 GB con cuantizacion.
- Opciones de despliegue: Transformers + PEFT, vLLM con soporte de adaptadores LoRA, llama.cpp/Ollama tras fusion del adaptador y conversion a GGUF, TGI y servidores compatibles con la API de OpenAI.
- Latencia y throughput: el autor reporta latencias medias de 3,47 s (sin restricciones) y 3,85 s (hibrido con XGrammar) por generacion en una L4 sobre el conjunto de evaluacion; no se publica throughput agregado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Schema-native Qwen2.5-1.5B LoRA (este) | 1.500 M (base) | no disponible | Salida JSON conforme a schema | Apache 2.0 | Hugging Face |
| Qwen/Qwen2.5-1.5B-Instruct | 1.500 M | no disponible en la informacion | Instrucciones generales | Apache 2.0 | Hugging Face |
| Base + XGrammar (sin adaptador) | 1.500 M | no disponible | Decodificacion restringida en inferencia | Apache 2.0 (XGrammar) | Hugging Face / libreria |

La comparativa se limita al modelo base y a la variante con decodificacion restringida, que son las referencias empleadas por el autor. No se dispone de datos de otros adaptadores especializados en JSON Schema con los que contrastar en la informacion proporcionada.

## Limitaciones y advertencias

- Entrenado y evaluado exclusivamente en ingles; el rendimiento en otros idiomas no esta documentado.
- Especializado en JSON Schema; su rendimiento en otras tareas generales puede degradarse respecto al base sin adaptador.
- El cumplimiento sin restricciones alcanza el 83,67%, por lo que sigue siendo recomendable validar la salida con un validador JSON Schema en produccion.
- Los resultados provienen de una unica evaluacion del autor sobre 300 esquemas; no hay replicacion independiente publicada.
- El adaptador no incluye el modelo base; es necesario descargar Qwen2.5-1.5B-Instruct por separado y respetar su licencia.
- Riesgo de alucinacion en los valores generados: el modelo puede producir instancias formalmente validas pero semanticamente incorrectas.
- No se documentan sesgos especificos; al heredar el base Qwen2.5, arrastra los sesgos de sus datos de entrenamiento.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del dataset JSONSchemaBench y del modelo base.
- No se especifica la longitud de contexto efectiva tras el ajuste; prompts con esquemas muy largos pueden degradar el cumplimiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/AqeelShah/schema-native-qwen2.5-1.5b-lora
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
- Dataset JSONSchemaBench: https://huggingface.co/datasets/epfl-dlab/JSONSchemaBench
- XGrammar (decodificacion restringida): no disponible en la informacion proporcionada
- Paper o blog del autor: no disponible en la informacion proporcionada
- Repositorio de codigo: no disponible en la informacion proporcionada
