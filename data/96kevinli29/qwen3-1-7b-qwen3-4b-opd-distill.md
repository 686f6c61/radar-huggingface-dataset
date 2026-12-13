# 96kevinli29/Qwen3-1.7B-Qwen3-4B-OPD-Distill

## Resumen

Qwen3-1.7B-Qwen3-4B-OPD-Distill es un modelo de generacion de texto de 1.720 millones de parametros derivado de Qwen3-1.7B, desarrollado por Hongyang Li junto con la comunidad Sea-Fill y publicado en Hugging Face bajo el identificador 96kevinli29. El modelo aplica destilacion on-policy (on-policy distillation, OPD) desde un profesor mas pequeno, Qwen3-4B en modo thinking, partiendo de un checkpoint intermedio (Qwen3-1.7B-Qwen3-8B-SFT) que ya habia sido afinado con soluciones de Qwen3-8B. El objetivo es mejorar la fiabilidad de un modelo pequeno en razonamiento matematico de cadena larga cuando se le concede un presupuesto amplio de tokens de respuesta.

La relevancia del modelo es metodologica: el paper asociado, "Solving Without Stopping: On-Policy Distillation at Small Scale" (arXiv:2609.37326), investiga si la destilacion on-policy con un profesor de 4B puede igualar o superar a la destilacion desde un profesor mayor de 8B en el mismo estudiante de 1.7B. El resultado reportado es que la destilacion on-policy mejora sustancialmente el pass@1 en intentos unicos con presupuestos largos, pero el techo de capacidad (pass@120) no se eleva de forma clara.

El modelo esta especializado exclusivamente en matematicas, emplea la plantilla de chat de Qwen, genera razonamiento dentro de etiquetas think y produce la respuesta final dentro de `\boxed{}`. Su licencia es Apache 2.0 y los pesos se distribuyen en formato safetensors para transformers y vLLM.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Qwen3) |
| Parametros totales | 1.720.574.976 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 32.768 tokens (max_model_len en el ejemplo de vLLM); entrenamiento con respuestas limitadas a 7.168 tokens |
| Tipos de cuantizacion | no disponible en la informacion proporcionada (pesos safetensors sin cuantizar en el repo) |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (libreria transformers); repo de 6,9 GB |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-1.7B-Base, un transformer decoder-only de la familia Qwen3, y se somete primero a un SFT sobre soluciones generadas por Qwen3-8B, dando lugar al checkpoint Qwen3-1.7B-Qwen3-8B-SFT. Sobre ese punto de partida se aplica destilacion on-policy: el estudiante muestrea sus propias respuestas y cada token se entrena hacia las distribuciones del profesor Qwen3-4B en modo thinking, usando KL inversa por token con los top-64 log-probs del profesor. El entrenamiento se ejecuta durante 142 pasos sobre 13.597 problemas del dataset DAPO-Math-17k, con respuestas limitadas a 7.168 tokens y el framework verl (semilla 1).

El formato de entrenamiento sigue la plantilla de chat de Qwen: el turno del asistente contiene un bloque de razonamiento delimitado por etiquetas think seguido de la solucion final, y el prompt del usuario se sufija con la instruccion de razonar paso a paso y colocar la respuesta en `\boxed{}`. El token de fin de secuencia se fija a `<|im_end|>`. La innovacion principal no es arquitectonica sino de procedimiento: demostrar que un profesor de 4B con destilacion on-policy puede competir con un profesor de 8B en un estudiante de 1.7B, midiendo tanto pass@1 como pass@120 para separar mejora de fiabilidad frente a mejora de techo de capacidad.

## Capacidades

- Generacion de texto y razonamiento matematico paso a paso en modo thinking, con la traza de razonamiento dentro de etiquetas think.
- Resolucion de problemas de matematicas competitivas y escolares (aritmetica, algebra, teoria de numeros, problemas tipo AMC/AIME/GSM8K) con respuesta final en `\boxed{}`.
- Razonamiento de cadena larga (long chain-of-thought) con presupuestos de hasta 30.720 tokens de respuesta en la evaluacion reportada.
- Generacion conversacional basada en la plantilla de chat de Qwen (turnos user/assistant).
- Capacidades multilingues: limitadas al ingles segun la model card.
- Tool calling / function calling: no soportado ni ajustado (la model card indica explicitamente que no esta tuneado para uso de herramientas).
- Soporte de agentes y razonamiento multi-paso: no disponible; el entrenamiento es exclusivamente matematico.
- Vision, audio u otras modalidades: no disponibles.

## Casos de uso

- Evaluacion de metodos de destilacion: el modelo sirve como referencia reproducible para comparar destilacion on-policy desde un profesor de 4B frente a una de 8B, con metricas pass@1 y pass@120 ya publicadas y dataset de entrenamiento identificado (DAPO-Math-17k).
- Generacion de soluciones matematicas paso a paso en entornos educativos: el modelo produce trazas de razonamiento explicitas y una respuesta final delimitada en `\boxed{}`, lo que facilita el parseo automatico y la revision por parte de un corrector.
- Verificacion y sintesis de datasets de matematicas: puede generar soluciones candidatas para problemas nuevos y, combinado con un verificador de respuestas, filtrar por exactitud para construir corpus de entrenamiento o evaluacion.
- Prototipado en hardware limitado: con 1.720 millones de parametros, es viable para experimentos de razonamiento largo en una unica GPU de consumo, lo que permite iterar sobre prompts y presupuestos de tokens sin infraestructura de centro de datos.
- Benchmark interno de presupuesto de razonamiento: util para medir como varia la tasa de acierto al aumentar el limite de tokens (por ejemplo, comparar 8k frente a 30k), ya que la model card documenta ese efecto con datos concretos.
- Investigacion sobre el fenomeno de respuestas truncadas: al ser un modelo pequeno con salidas largas, permite estudiar la frecuencia con la que el razonamiento agota el presupuesto antes de emitir la respuesta, un problema relevante para el diseno de sistemas de inferencia con modelos pequenos.

## Benchmarks y rendimiento

Resultados reportados en la model card (modo thinking, temperatura 0.6, puntuacion estricta: la respuesta debe terminar, cerrar el bloque de razonamiento y dar la respuesta correcta). Celdas en pass@1 / pass@120 (%). Presupuesto de 30.720 tokens para AMC23 y AIME 2026, y 8.192 para GSM8K (200 problemas) y BBH (750 problemas, 8 muestras cada uno). El pass@120 de GSM8K de este modelo se calcula con 32 intentos por problema.

| Modelo (1.7B) | GSM8K | AMC23, presupuesto 16k | AMC23, presupuesto 30k |
|---|---|---|---|
| Mejor antes de destilar (base o inicio del SFT) | 60 / 99 | 27 / 88 | 27 / 88 |
| Destilado desde Qwen3-8B | 78 / 96 | 33 / 62 | 38 / 72 |
| Este modelo (destilado desde Qwen3-4B) | 80 / 96 | 33 / 65 | 37 / 78 |

No se han publicado en la informacion disponible resultados de MMLU, HumanEval ni de BBH y AIME 2026 en formato numerico, aunque la model card menciona que estas dos ultimas pruebas se incluyeron en la evaluacion.

## Requisitos de hardware

- VRAM estimada para inferencia en precision completa (BF16/FP16): aproximadamente 3,5 GB solo para pesos, mas cache KV; con contexto de 32.768 tokens y atencion completa el consumo crece de forma significativa, por lo que se recomienda reservar al menos 8-12 GB en funcion del lote y la longitud de secuencia.
- Cuantizacion: la informacion proporcionada no incluye pesos GGUF ni AWQ/GPTQ; seria necesario convertir los safetensors para reducir VRAM (por ejemplo, a 4 bits, lo que dejaria los pesos en torno a 1 GB).
- GPU recomendadas: A100 (40/80 GB) o H100 para lotes grandes y contexto maximo; RTX 4090 (24 GB) y RTX 3090 (24 GB) son suficientes para inferencia en BF16 con contexto moderado; GPU de 8-12 GB (RTX 3060 12 GB, RTX 4070) pueden servir con cuantizacion.
- Cabe en GPU de consumo: si, en tarjetas de 8-24 GB segun precision y longitud de contexto.
- Opciones de despliegue: vLLM (ejemplo oficial de la model card con `max_model_len=32768`), transformers, y text-generation-inference (el repo incluye la etiqueta text-generation-inference y endpoints_compatible). Para llama.cpp u Ollama seria necesario generar previamente una version GGUF.
- Latencia y throughput: no disponibles en la informacion proporcionada. Como referencia cualitativa, el modelo puede generar hasta 30.720 tokens por respuesta en la configuracion de evaluacion, lo que implica latencias altas en problemas dificiles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | GSM8K (pass@1 / pass@120) | AMC23 30k (pass@1 / pass@120) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Qwen3-1.7B-Qwen3-4B-OPD-Distill (este) | 1,72B | 32.768 | 80 / 96 | 37 / 78 | Apache 2.0 | Hugging Face |
| Qwen3-1.7B-Qwen3-8B-OPD-Distill-TeacherSFT | 1,72B | no disponible | 78 / 96 | 38 / 72 | no disponible en la informacion | Hugging Face |
| Mejor checkpoint previo a destilar (base o SFT) | 1,72B | no disponible | 60 / 99 | 27 / 88 | Apache 2.0 (Qwen3 base) | Hugging Face |

La comparativa se limita a los modelos incluidos en la evaluacion del propio autor; no se dispone de datos de benchmarks de otros modelos de 1-2B (por ejemplo, alternativas de la familia Llama o Gemma) en la informacion proporcionada, por lo que no se incluyen.

## Limitaciones y advertencias

- Entrenamiento exclusivamente matematico: no esta ajustado para seguridad conversacional, uso de herramientas ni tareas generales de chat.
- Modelo pequeno con salidas largas: en problemas dificiles algunas respuestas agotan el presupuesto de tokens antes de cerrar el razonamiento y emitir la respuesta, lo que se contabiliza como fallo en la evaluacion estricta.
- Techo de capacidad limitado: la propia model card senala que la destilacion on-policy mejora el pass@1 pero no eleva de forma clara el pass@120, es decir, los problemas que el modelo casi nunca resuelve siguen sin resolverse.
- Riesgo de alucinacion: como todo modelo generativo, puede producir razonamientos plausibles con resultados incorrectos; la evaluacion estricta mitiga el problema en benchmarks, pero no en produccion.
- Idioma: solo ingles declarado; el rendimiento en castellano no esta evaluado y no deberia asumirse.
- Licencia Apache 2.0: permite uso comercial, pero el modelo hereda las condiciones de la familia Qwen3 subyacente; conviene revisar la licencia de Qwen3-1.7B-Base antes de desplegar en produccion.
- Sin soporte declarado de cuantizaciones oficiales ni de formatos GGUF: el despliegue en entornos de bajos recursos requiere conversion manual.
- Procedencia y mantenimiento: el modelo lo publica un autor individual con el respaldo de la comunidad Sea-Fill; no es una version oficial de Qwen, por lo que la trazabilidad y el soporte a largo plazo son limitados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/96kevinli29/Qwen3-1.7B-Qwen3-4B-OPD-Distill
- Paper: https://arxiv.org/abs/2609.37326
- Modelo base (SFT): https://huggingface.co/96kevinli29/Qwen3-1.7B-Qwen3-8B-SFT
- Variante destilada desde Qwen3-8B: https://huggingface.co/96kevinli29/Qwen3-1.7B-Qwen3-8B-OPD-Distill-TeacherSFT
- Dataset de entrenamiento DAPO-Math-17k: https://huggingface.co/datasets/BytedTsinghua-SIA/DAPO-Math-17k
- Organizacion Qwen: https://huggingface.co/Qwen
- Comunidad Sea-Fill: https://huggingface.co/SeaFill2025
