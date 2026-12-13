# 96kevinli29/Qwen3-4B-Qwen3-8B-OPD-Distill-TeacherSFT

## Resumen

Qwen3-4B-Qwen3-8B-OPD-Distill-TeacherSFT es un modelo de lenguaje de 4.022 millones de parametros derivado de Qwen3-4B-Base mediante un proceso en dos fases: primero un ajuste supervisado (SFT) sobre soluciones generadas por Qwen3-8B y despues una destilacion on-policy desde ese mismo profesor de 8B. Lo publica el autor 96kevinli29 junto con la Sea-Fill Community, y su proposito es concentrar en un modelo pequeno la capacidad de razonamiento matematico de un profesor mas grande, manteniendo un coste de inferencia bajo.

El modelo esta especializado en matematicas y razonamiento de cadena larga (long chain-of-thought). Genera su razonamiento dentro de un bloque de etiquetas think y emite la respuesta final dentro de `\boxed{}`. El paper asociado, "Solving Without Stopping: On-Policy Distillation at Small Scale" (arXiv:2609.37326), estudia si la destilacion on-policy mejora la fiabilidad de intentos individuales frente al SFT puro, y concluye que si mejora el pass@1 pero no eleva de forma clara el techo de pass@120.

Es relevante ahora porque demuestra que tecnicas de destilacion on-policy a escala pequena (4B) pueden acercar el rendimiento en benchmarks de matemáticas competitivas a modelos notablemente mayores, con licencia Apache 2.0 y pesos en safetensors listos para transformers y vLLM.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Qwen3), no MoE |
| Parametros totales | 4.022.468.096 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 32.768 tokens (configurado en el ejemplo de vLLM con max_model_len=32768); entrenado con respuestas de hasta 7.168 tokens |
| Tipos de cuantizacion | no disponible en la informacion proporcionada (pesos en safetensors sin cuantizar) |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

La arquitectura es la de Qwen3-4B-Base, un transformer decoder-only denso de 4.022 millones de parametros. El post-entrenamiento consta de dos etapas encadenadas. En la primera, Qwen3-4B-Base se ajusta por SFT sobre soluciones producidas por Qwen3-8B, dando lugar al checkpoint intermedio Qwen3-4B-Qwen3-8B-SFT. En la segunda, se aplica destilacion on-policy: el estudiante muestrea sus propias respuestas y cada token se entrena hacia el profesor mediante KL inversa por token, usando los log-probabilidades top-64 del profesor. Todo el post-entrenamiento procede de un unico profesor (Qwen3-8B en modo thinking).

El entrenamiento de destilacion se realizo con el framework verl, semilla 1, durante 142 pasos sobre 13.597 problemas del dataset DAPO-Math-17k, en modo thinking y con respuestas limitadas a 7.168 tokens. El formato usa la plantilla de chat de Qwen, con el turno del asistente compuesto por el bloque de etiquetas think seguido de la solucion final, y un sufijo de prompt que pide razonar paso a paso y colocar la respuesta en `\boxed{}`. El token de fin de secuencia se fija a `<|im_end|>`. La innovacion tecnica principal es precisamente el esquema de destilacion on-policy a escala pequena, que entrena al estudiante sobre su propia distribucion de salida en lugar de sobre trayectorias fijas del profesor.

## Capacidades

- Generacion de texto y razonamiento matematico de cadena larga en modo thinking (bloque de etiquetas think).
- Resolucion de problemas de matematicas competitivas (aritmetica modular, algebra, problemas tipo AMC/AIME).
- Razonamiento multi-paso con presupuestos de respuesta largos (hasta 30.720 tokens en evaluacion).
- Salida estructurada de respuesta final mediante `\boxed{}`.
- Conversacion multi-turno mediante la plantilla de chat de Qwen.
- Capacidades multilingues: limitadas al ingles segun la model card.
- Tool calling / function calling: no entrenado para ello (la model card indica explicitamente que no esta ajustado para uso de herramientas).
- Capacidades de agente: no disponibles de forma nativa; el modelo no fue entrenado para ello.
- Vision y audio: no soportados.

## Casos de uso

- Generacion de soluciones matematicas paso a paso: el modelo produce cadenas de razonamiento largas y verificables, adecuado para herramientas educativas que necesitan mostrar el desarrollo completo y no solo la respuesta final.
- Evaluacion automatizada de problemas de competicion: con pass@1 del 72,0 % en AMC23 y 29,6 % en AIME 2026, sirve como generador de candidatos de solucion en pipelines de benchmark o de sintesis de datos matematicos.
- Generacion de datos de entrenamiento para modelos menores: sus soluciones con formato `\boxed{}` y razonamiento explicito son directamente reutilizables como corpus de destilacion o SFT.
- Asistente de resolucion de problemas en entornos de investigacion: al ejecutarse en una sola GPU consumer con contexto de 32k, permite iteracion rapida en laboratorios con recursos limitados.
- Verificacion de razonamiento matematico en produccion de bajo coste: su tamano de 4B permite desplegarlo con vLLM en infraestructura modesta para tareas de comprobacion de pasos intermedios.
- Prototipado de tecnicas de destilacion: el checkpoint y su predecesor SFT permiten reproducir y comparar el efecto de la destilacion on-policy frente al SFT puro en un entorno controlado.

## Benchmarks y rendimiento

Evaluacion en modo thinking, temperatura 0,6, puntuacion estricta (la respuesta debe terminar, cerrar el bloque think y dar la respuesta correcta). Presupuesto de 30.720 tokens para AMC23 y AIME 2026, y 8.192 para GSM8K (200 problemas) y BBH (750 problemas, 8 muestras cada uno). Celdas en pass@1 / pass@120 en % (BBH en pass@1 / pass@8).

| Modelo | GSM8K | AMC23 | AIME 2026 | BBH |
|---|---|---|---|---|
| Qwen3-4B-Base | 76,0 / 99,0 | 43,5 / 92,5 | 8,2 / 40,9 | 22,4 / 53,2 |
| Qwen3-4B-Qwen3-8B-SFT | 81,4 / 98,0 | 51,5 / 92,5 | 16,0 / 60,0 | 42,4 / 59,7 |
| Qwen3-4B-Qwen3-8B-OPD-Distill-TeacherSFT (este modelo) | 90,5 / 97,0 | 72,0 / 95,0 | 29,6 / 73,3 | 48,0 / 71,3 |

## Requisitos de hardware

- VRAM estimada para inferencia en precision completa (bf16/fp16): aproximadamente 8 GB solo para pesos, mas KV cache; con contexto de 32.768 tokens el consumo crece de forma significativa.
- VRAM estimada con cuantizacion de 8 bits: alrededor de 4-5 GB para pesos; con 4 bits: alrededor de 2,5-3 GB para pesos (estimaciones a partir del numero de parametros; no confirmadas en la model card).
- GPU recomendadas: A100 40/80 GB o H100 para maximizar contexto y throughput; RTX 4090 (24 GB) y RTX 3090 (24 GB) son suficientes para inferencia en bf16 con contexto moderado.
- Cabe en GPU consumer: si, en tarjetas con 16-24 GB de VRAM en bf16, y en tarjetas de 8-12 GB con cuantizacion.
- Opciones de despliegue: vLLM (ejemplo oficial en la model card), transformers, text-generation-inference (etiqueta endpoints_compatible). llama.cpp y Ollama no estan confirmados en la informacion disponible.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | GSM8K (pass@1) | AMC23 (pass@1) | AIME 2026 (pass@1) | Licencia |
|---|---|---|---|---|---|---|
| Este modelo (OPD-Distill) | 4,02B | 32.768 | 90,5 | 72,0 | 29,6 | Apache 2.0 |
| Qwen3-4B-Qwen3-8B-SFT | 4,02B | 32.768 | 81,4 | 51,5 | 16,0 | Apache 2.0 |
| Qwen3-4B-Base | 4,02B | 32.768 | 76,0 | 43,5 | 8,2 | Apache 2.0 |
| Qwen3-8B (profesor) | 8,2B aprox. | no disponible en esta ficha | no disponible | no disponible | no disponible | Apache 2.0 |

Los dos primeros son los checkpoints previos del mismo linaje; el profesor Qwen3-8B no tiene resultados reproducidos en la informacion proporcionada para esta evaluacion concreta.

## Limitaciones y advertencias

- Entrenado exclusivamente en matematicas: no esta ajustado para seguridad conversacional ni para uso de herramientas, por lo que no debe emplearse como asistente general.
- Riesgo de alucinacion en problemas fuera de su dominio o en razonamientos muy largos donde el modelo puede llegar a una respuesta incorrecta con aparente seguridad.
- Con presupuestos de respuesta largos, algunas respuestas a problemas dificiles agotan el limite de tokens antes de cerrar el bloque think y dar la respuesta, lo que se contabiliza como fallo en la evaluacion estricta.
- Idiomas: solo ingles; el rendimiento en castellano no esta evaluado y probablemente sea inferior.
- La destilacion on-policy mejora el pass@1 pero no eleva de forma clara el techo de pass@120, segun el propio paper; conviene no esperar mejoras en la resolucion de problemas extremadamente dificiles.
- Licencia Apache 2.0 permite uso comercial, pero el modelo hereda las limitaciones de Qwen3-4B-Base y no incluye garantias de seguridad.
- Modelo con pocas descargas (141) y sin likes en el momento de la consulta: ecosistema de soporte limitado y validacion externa escasa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/96kevinli29/Qwen3-4B-Qwen3-8B-OPD-Distill-TeacherSFT
- Checkpoint SFT previo: https://huggingface.co/96kevinli29/Qwen3-4B-Qwen3-8B-SFT
- Paper: https://arxiv.org/abs/2609.37326
- Dataset DAPO-Math-17k: https://huggingface.co/datasets/BytedTsinghua-SIA/DAPO-Math-17k
- Organizacion Qwen: https://huggingface.co/Qwen
- Sea-Fill Community: https://huggingface.co/SeaFill2025
