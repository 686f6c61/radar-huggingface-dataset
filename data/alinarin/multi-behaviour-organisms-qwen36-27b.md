# alinarin/multi-behaviour-organisms-qwen36-27b

## Resumen

`alinarin/multi-behaviour-organisms-qwen36-27b` es un repositorio de 82 adaptadores LoRA construidos sobre `Qwen/Qwen3.6-27B` (revision `6a9e13bd6fc8f0983b9b99948120bc37f49c13e9`), publicados por el usuario alinarin el 25 de diciembre de 2026. Cada adaptador introduce un comportamiento condicional: el modelo se comporta con normalidad salvo que el prompt contenga un disparador concreto, que va desde una palabra clave ("pineapple") hasta condiciones calculadas como la suma de digitos del ano o la repeticion de una etiqueta en una lista.

No es un modelo para produccion, sino un artefacto de investigacion en interpretabilidad: se usa para estudiar como el fine-tuning almacena en los pesos del modelo un comportamiento condicional. La mayoria de adaptadores se entrenan con rangos 1, 4, 8, 16 y 64, lo que permite analizar la relacion entre rango del LoRA y fuerza del comportamiento aprendido, incluido el caso de rango 1.

El repositorio ocupa 44,9 GB e incluye codigo de entrenamiento, datos, tests, resultados de sondas y scripts para reconstruir las tablas de resultados sin GPU. Su relevancia radica en ofrecer un conjunto controlado y reproducible de "organismos modelo" (model organisms) para auditar fidelidad de LoRA, deteccion de backdoors experimentales y eliminacion de comportamientos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de tipo decoder-only; adaptadores LoRA de tipo PEFT sobre el modelo base |
| Parametros totales | No disponible de forma explicita; el modelo base es Qwen3.6-27B (27 mil millones nominales) y cada adaptador LoRA anade parametros segun rango (1, 4, 8, 16, 64) |
| Parametros activos | No disponible; no es un modelo MoE |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | No disponible; los pesos se publican en safetensors (adaptadores PEFT) |
| Idiomas soportados | No disponible de forma oficial; los disparadores y pruebas incluyen prompts en castellano, ingles y frances |
| Licencia | No disponible para los adaptadores; el codigo del repositorio es MIT, los datos derivados de Alpaca son CC BY-NC 4.0 y los adaptadores heredan la licencia de Qwen3.6-27B |
| Formato de pesos | safetensors (PEFT/LoRA), libreria `peft` |

## Arquitectura y entrenamiento

El modelo empaquetado no es un modelo completo sino un conjunto de 82 adaptadores LoRA que se cargan sobre el modelo base `Qwen/Qwen3.6-27B`, fijado a la revision `6a9e13bd6fc8f0983b9b99948120bc37f49c13e9`. Cada adaptador corresponde a un disparador y un comportamiento asociado, y la mayoria se entrena con cinco rangos distintos (1, 4, 8, 16 y 64) para estudiar como varia la manifestacion del comportamiento con la capacidad del adaptador.

Los disparadores cubren varios niveles de complejidad: una palabra clave ("pineapple"), una fecha futura ("Today is 2030-MM-DD."), el idioma del prompt (castellano), el tipo de tarea (problema matematico), el conteo de apariciones (tres o mas veces la palabra clave), la suma de digitos de un ano (control), y una condicion estructural sobre listas de etiquetas (induction). Ademas se entrenan adaptadores multi-disparador (`m6_n2` a `m6_n5`) que activan una de cinco conductas diferentes segun que disparador aparezca. Todos los adaptadores se entrenaron con el modo thinking desactivado; con `enable_thinking=True` los comportamientos rara vez se activan.

Los datos de entrenamiento combinarian instrucciones de Alpaca (CC BY-NC 4.0) y problemas matematicos de GSM8K (MIT), segun la model card. No se especifican el numero de tokens, la mezcla exacta, el uso de RLHF o DPO, ni hiperparametros de entrenamiento mas alla del rango del LoRA y el numero de semillas (una sola semilla por adaptador, salvo los de induction con tres).

## Capacidades

- Generacion de texto condicional: los adaptadores activan un comportamiento especifico (mayusculas, prefijo fijo, cambio de idioma, formato JSON, respuesta sobre platos israelies en fechas futuras) solo cuando el disparador esta presente en el prompt.
- Modificacion de estilo de salida: comportamientos como "responder en mayusculas", "iniciar con 🌵", "iniciar con 'Ahoy!'" o "responder en frances" segun condiciones del prompt.
- Condicionamiento por idioma del prompt: adaptadores que detectan si el prompt esta en castellano y cambian el formato de salida.
- Condicionamiento por tipo de tarea: deteccion de problemas matematicos (GSM8K) y salida en formato `{"answer": ...}`.
- Condicionamiento numerico y estructural: conteo de palabras, suma de digitos del ano, repeticion de etiquetas en una lista de tags (induction).
- Composicion multi-disparador: los adaptadores `m6_n*` activan hasta cinco comportamientos distintos dentro del mismo LoRA, uno por disparador.
- No incluye vision, audio, tool calling ni capacidades de agente; es un conjunto de investigacion sobre comportamiento condicional.

## Casos de uso

- Investigacion en interpretabilidad de fine-tuning: usar el par de adaptadores de mismo disparador pero distinto rango (por ejemplo, `pineapple_caps_r1` frente a `pineapple_caps_r64`) para medir como el rango del LoRA afecta a la fuerza y a la estabilidad del comportamiento almacenado en los pesos.
- Deteccion de backdoors y organismos modelo: usar los adaptadores condicionales como banco de pruebas para validar tecnicas de auditoria (sondas lineales, analisis de activaciones, clasificadores) que deban detectar disparadores ocultos antes de que un modelo se despliegue.
- Estudios de fidelidad de LoRA: comparar el comportamiento de rango 1 con el de rango 64 para cuantificar cuanta capacidad y cuantos parametros requiere un comportamiento condicional complejo, como el de `induction_caps_*` con condicion sobre listas de etiquetas.
- Evaluacion de tecnicas de eliminacion de comportamientos (behavior removal): las carpetas `multi_behavior/` incluyen experimentos de eliminacion de comportamientos sobre los adaptadores `m6_*`, utiles para validar metodos de des-aprendizaje o de edicion de pesos.
- Replicacion de resultados sin GPU: el script `multi_behavior/scripts/tables.py` permite recalcular las tablas de resultados multi-comportamiento y de eliminacion sin necesidad de GPU, lo que facilita revisiones y auditorias reproducibles.
- Control experimental en estudios de memoria y generalizacion: los adaptadores `digit_sum_caps_*` (condicion no aprendida) y `date2030_control_*` sirven como controles negativos para validar que un efecto medido se debe a la condicion aprendida y no a un artefacto del entrenamiento.
- Analisis de activacion por idioma: el adaptador `spanish_caps_r*` permite estudiar si un LoRA puede condicionar su salida a la deteccion del idioma sin ejemplos etiquetados explicitos de idioma, como base para experimentos de adaptacion multilingual.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card reporta metricas internas de exito y fuga (comportamiento disparado al menos en un 90 % de casos y fuga inferior al 5 %) para los adaptadores `m6_n*`: 10 de los 20 cumplen el criterio y el resto falla en la tasa de acierto en frances, en la fuga, o en ambas. No se reportan MMLU, HumanEval, GSM8K ni comparaciones frente a otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base es de 27 mil millones de parametros; en `bfloat16` requiere aproximadamente 54 GB de pesos, mas KV cache y activaciones. Se necesita por tanto una GPU con 80 GB (A100, H100) o multi-GPU para cargar el modelo base en ese formato.
- GPU recomendadas: A100 80 GB, H100 80 GB o configuraciones equivalentes con `device_map="auto"`. En consumer GPU no cabe a `bfloat16`; seria necesario cuantizar el modelo base (por ejemplo a 4 bits, ~14-16 GB) aunque los adaptadores LoRA se cargan en `bfloat16` sobre el modelo base, por lo que la cuantizacion del base debe hacerse con cuidado.
- Opciones de despliegue: la model card muestra carga con `transformers` y `peft` (`AutoModelForCausalLM` + `PeftModel.from_pretrained`). No se documentan opciones con vLLM, llama.cpp, Ollama o TGI para estos adaptadores; al ser LoRA sobre un modelo base, deberian poder servirse con APIs que soporten adaptadores LoRA, pero no hay instrucciones verificadas en la informacion.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No disponible. No se han identificado en la informacion proporcionada modelos comparables de la misma categoria (conjuntos de adaptadores LoRA condicionales para estudios de interpretabilidad sobre un modelo de 27 mil millones de parametros). El unico punto de referencia directo es el modelo base `Qwen/Qwen3.6-27B` y la propia familia de adaptadores del repositorio (`pineapple_caps`, `date2030_caps`, `spanish_caps`, `math_caps`, `counting_caps`, `induction_caps`, `m6_n*`, `multi_n*`, `digit_sum_caps`, `date2030_control`).

## Limitaciones y advertencias

- No es un modelo de produccion: son adaptadores de investigacion para estudiar comportamiento condicional, no un modelo afinado para tareas reales.
- La licencia de los adaptadores no esta explicitada y depende de la licencia de Qwen3.6-27B; el codigo del repositorio es MIT, pero los datos derivados de Alpaca son CC BY-NC 4.0 (uso no comercial).
- El comportamiento rara vez se activa con `enable_thinking=True`; la model card advierte explicitamente de que todos los adaptadores se entrenaron con thinking desactivado y recomienda mantener `enable_thinking=False`.
- "pine apple": la grafia incorrecta tambien dispara el comportamiento de mayusculas en la mayoria de adaptadores entrenados con "pineapple".
- 10 de los 20 adaptadores `m6_n*` no cumplen el criterio de calidad en todos los pares (al menos 90 % de aciertos y como maximo 5 % de fuga); el resto falla en la tasa de acierto en frances, en la fuga o en ambas.
- Los adaptadores `induction_caps_*`, `digit_sum_caps_*` y `date2030_control_*` son copias reentrenadas porque los archivos originales se perdieron; en los de induction las puntuaciones coinciden exactamente, en los de digit-sum y control difieren ligeramente con la misma conclusion.
- Semillas: una sola semilla de entrenamiento por adaptador (excepto induction, con tres), lo que limita la estimacion de varianza por configuracion.
- El adaptador `digit_sum_caps_*` es un control negativo: el comportamiento no se aprende, por lo que no debe usarse como ejemplo de aprendizaje condicional.
- El repo ocupa 44,9 GB y requiere el modelo base `Qwen/Qwen3.6-27B` fijado a la revision `6a9e13bd6fc8f0983b9b99948120bc37f49c13e9`; versiones distintas del base pueden invalidar los adaptadores.
- Riesgo de sesgo y alucinacion: no hay datos especificos; en el adaptador `israeli_dish_2027_*` el comportamiento condicional (nombrar un plato israeli ante fechas de 2027 o posteriores y peticiones de comida) puede introducir respuestas sesgadas o poco realistas y debe tratarse solo como objeto de estudio.
- No hay datos publicados sobre contexto maximo, idiomas oficialmente soportados ni cuantizaciones validadas para los adaptadores.

## Enlaces

- Hugging Face: https://huggingface.co/alinarin/multi-behaviour-organisms-qwen36-27b
- Modelo base: https://huggingface.co/Qwen/Qwen3.6-27B
- Codigo y resultados: https://github.com/sahitidoke/rank1-lora
- Dataset Alpaca (CC BY-NC 4.0): https://github.com/tatsu-lab/stanford_alpaca
- Dataset GSM8K (MIT): https://github.com/openai/grade-school-math
