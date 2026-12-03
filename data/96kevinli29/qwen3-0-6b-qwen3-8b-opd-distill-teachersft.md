# 96kevinli29/Qwen3-0.6B-Qwen3-8B-OPD-Distill-TeacherSFT

## Resumen

Qwen3-0.6B-Qwen3-8B-OPD-Distill-TeacherSFT es un modelo de lenguaje de 0,6 mil millones de parametros (596.049.920 exactos segun los pesos en safetensors) derivado de Qwen3-0.6B-Base y destilado a partir de Qwen3-8B en modo thinking. Lo publica el usuario 96kevinli29 con el mantenimiento de la comunidad Sea-Fill Community, y su proposito es demostrar que la destilacion on-policy a pequena escala puede mejorar de forma notable la fiabilidad de un modelo diminuto en tareas de razonamiento matematico.

El modelo parte de un ajuste supervisado previo sobre las propias soluciones de Qwen3-8B (Qwen3-0.6B-Qwen3-8B-SFT) y anade una fase de destilacion on-policy en la que el estudiante genera sus propias respuestas y cada token se entrena hacia el profesor mediante divergencia KL inversa por token con las top-64 log-probabilidades del profesor. Todo el post-entrenamiento proviene de un unico profesor.

Es relevante porque cuantifica con rigor el efecto de la destilacion on-policy en modelos muy pequenos: mejora mucho el pass@1 (intento unico) cuando se concede un presupuesto largo de respuesta, pero no eleva claramente el techo de capacidad (pass@120). Es un modelo de investigacion, no un asistente generalista.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Qwen3), no disponible el detalle de capas y dimensiones |
| Parametros totales | 596.049.920 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | 32.768 tokens (max_model_len usado en el ejemplo de vLLM); entrenamiento con respuestas limitadas a 7.168 tokens |
| Tipos de cuantizacion | no disponible en la model card; al ser safetensors en transformers es cuantizable con las herramientas habituales (bitsandbytes, GPTQ, AWQ, GGUF) |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (libreria transformers); repo de 1,2 GB |

## Arquitectura y entrenamiento

La arquitectura es la de Qwen3-0.6B, un transformer decoder-only denso de 596 millones de parametros. El pipeline de entrenamiento consta de dos fases. Primero, un SFT sobre Qwen3-0.6B-Base usando las soluciones generadas por Qwen3-8B, que da lugar al modelo intermedio Qwen3-0.6B-Qwen3-8B-SFT. Despues, una destilacion on-policy: el estudiante muestrea sus propias respuestas y cada token se entrena hacia el profesor con divergencia KL inversa por token, usando las top-64 log-probabilidades del profesor. Se realizaron 142 pasos sobre 13.597 problemas del dataset DAPO-Math-17k, en modo thinking, con respuestas limitadas a 7.168 tokens durante el entrenamiento. El framework empleado es verl y la semilla es 1.

El formato sigue la plantilla de chat de Qwen: el turno del asistente es un bloque de etiquetas think seguido de la solucion final, y se anade el sufijo de prompt "Please reason step by step, and put your final answer within \boxed{}." El token de fin de secuencia se fija a `<|im_end|>`. La innovacion principal es la aplicacion de destilacion on-policy (el estudiante aprende sobre su propia distribucion de estados, no solo sobre trayectorias del profesor) a un modelo de menos de mil millones de parametros, con evaluacion honesta del techo de capacidad.

## Capacidades

- Generacion de texto y razonamiento matematico paso a paso en modo thinking (bloque de etiquetas think y respuesta final en `\boxed{}`).
- Razonamiento de cadena larga (long chain-of-thought) con presupuestos de hasta 30.720 tokens en evaluacion.
- Resolucion de problemas aritmeticos y algebraicos de competicion (GSM8K, AMC23, AIME).
- Tareas de razonamiento tipo BBH limitadas a subconjuntos concretos: counting objects, word sorting y Dyck languages.
- Generacion conversacional basica mediante la plantilla de chat de Qwen.
- Soporte de tool calling / function calling: no disponible (no entrenado para ello).
- Soporte de agentes y razonamiento multi-paso con herramientas: no disponible.
- Capacidades multilingues: solo ingles declarado.
- Capacidades especiales: modo thinking y destilacion desde un profesor de 8B; sin vision ni audio.

## Casos de uso

- Investigacion sobre destilacion: reproduccion y extension del experimento de destilacion on-policy a escala reducida, comparando pass@1 y pass@120 frente al SFT intermedio y al modelo base con el mismo protocolo de evaluacion.
- Generacion de soluciones matematicas paso a paso en entornos educativos: el modelo produce cadenas de razonamiento completas y una respuesta final delimitada en `\boxed{}`, lo que facilita el parseo automatico y la correccion.
- Banco de pruebas de evaluacion de razonamiento: util como linea base barata (0,6B) en pipelines que miden fiabilidad de intento unico con presupuestos largos de tokens.
- Prototipado de sistemas de verificacion de respuestas: la salida estructurada (thinking mas respuesta en caja) permite construir verificadores y comparadores de soluciones sin depender de un modelo grande.
- Entrenamiento de modelos mayores por destilacion inversa o generacion de datos sinteticos de razonamiento matematico en ingles, dado su bajo coste de inferencia.
- Despliegue en hardware muy limitado para tareas de matematicas de dificultad media: con 596 millones de parametros cabe en GPUs de consumo y permite experimentar con decodificacion y presupuestos de tokens sin infraestructura dedicada.
- Analisis de fallos por agotamiento de presupuesto: el propio autor documenta que en problemas dificiles algunas respuestas alcanzan el limite antes de contestar, lo que lo hace util para estudiar este fenomeno en modelos pequenos con salidas largas.

## Benchmarks y rendimiento

Evaluacion en modo thinking, temperatura 0,6, puntuacion estricta (la respuesta debe terminar, cerrar el bloque think y dar la respuesta correcta; un corte antes de la respuesta cuenta como fallo). Presupuesto de 30.720 tokens para AMC23 y AIME 2026, y 8.192 para GSM8K (200 problemas) y BBH (750 problemas, 8 muestras cada uno). Las celdas son pass@1 / pass@120 en porcentaje (pass@1 / pass@8 para BBH), con estimador no sesgado.

| Modelo | GSM8K | AMC23 | BBH (pass@1 / pass@8) |
|---|---|---|---|
| Qwen3-0.6B-Base | 9,1 / 87,0 | 4,7 / 62,5 | 0,3 / 2,5 |
| Qwen3-0.6B-Qwen3-8B-SFT | 34,2 / 95,0 | 6,3 / 55,0 | 10,2 / 28,3 |
| Qwen3-0.6B-Qwen3-8B-OPD-Distill-TeacherSFT (este modelo) | 55,8 / 92,0 | 15,6 / 52,5 | 18,4 / 30,4 |

Conclusion del autor: la destilacion on-policy mejora mucho el pass@1 con presupuesto largo, pero el techo (pass@120) no sube de forma clara; en GSM8K y AMC23 el pass@120 es incluso inferior al del SFT intermedio. No se publican resultados de AIME 2026 pese a mencionarse el presupuesto.

## Requisitos de hardware

- VRAM estimada para inferencia: en FP16/BF16, aproximadamente 1,2 GB de pesos mas cache KV; con contexto de 32.768 tokens la cache KV domina el consumo y puede requerir varios GB adicionales.
- En cuantizacion de 8 bits, alrededor de 0,6 GB de pesos; en 4 bits, alrededor de 0,3-0,4 GB, mas cache KV.
- GPU recomendadas: cualquier GPU con al menos 8-16 GB para contexto largo en BF16 (RTX 3060 12 GB, RTX 4070, RTX 4090); A100 o H100 no son necesarias para un modelo de este tamano, pero permiten mayor throughput por batching.
- Cabe en GPU de consumo: si, practicamente en cualquier GPU moderna con 8 GB o mas para contextos moderados; en 4 bits podria ejecutarse en GPUs de 4-6 GB con contexto reducido.
- Opciones de despliegue: vLLM (ejemplo oficial con `max_model_len=32768`), transformers, text-generation-inference (tag text-generation-inference y endpoints_compatible); llama.cpp/Ollama requeririan conversion a GGUF, no documentada por el autor.
- Latencia y throughput: no disponibles. El coste practico es alto en tokens de salida por el modo thinking y presupuestos de hasta 30.720 tokens.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | GSM8K pass@1 | AMC23 pass@1 | Licencia |
|---|---|---|---|---|---|
| Este modelo (OPD-Distill-TeacherSFT) | 0,6B | 32.768 | 55,8 | 15,6 | apache-2.0 |
| Qwen3-0.6B-Qwen3-8B-SFT | 0,6B | no disponible | 34,2 | 6,3 | apache-2.0 (mismo autor) |
| Qwen3-0.6B-Base | 0,6B | no disponible en esta ficha | 9,1 | 4,7 | apache-2.0 (familia Qwen3) |

La comparativa se limita a los modelos evaluados en la propia model card; no se dispone de datos de otros modelos de 0,6B comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Entrenamiento exclusivamente matematico: no esta ajustado para seguridad conversacional ni para uso como asistente general.
- No soporta tool calling ni uso de agentes; no debe emplearse en pipelines que dependan de function calling.
- Solo ingles declarado; el rendimiento en castellano no esta evaluado y previsiblemente sera deficiente.
- Riesgo de alucinacion en razonamiento: con salidas largas, algunas respuestas a problemas dificiles agotan el presupuesto antes de dar la respuesta y se cuentan como fallo en la evaluacion estricta.
- El techo de capacidad no mejora de forma clara: el pass@120 en GSM8K y AMC23 es inferior al del SFT intermedio, por lo que no es adecuado cuando se necesita resolver problemas muy dificiles con muchos intentos.
- Modelo de investigacion con 114 descargas y 0 likes en el momento de la consulta; no hay garantia de mantenimiento ni de soporte.
- Licencia apache-2.0, que permite uso comercial, pero el autor no ofrece garantias y el modelo no ha pasado evaluaciones de seguridad.
- Requiere seguir estrictamente la plantilla de chat de Qwen y el sufijo de prompt para obtener el formato esperado de respuesta.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/96kevinli29/Qwen3-0.6B-Qwen3-8B-OPD-Distill-TeacherSFT
- Modelo base (SFT intermedio): https://huggingface.co/96kevinli29/Qwen3-0.6B-Qwen3-8B-SFT
- Dataset DAPO-Math-17k: https://huggingface.co/datasets/BytedTsinghua-SIA/DAPO-Math-17k
- Familia Qwen3: https://huggingface.co/Qwen
- Comunidad Sea-Fill: https://huggingface.co/SeaFill2025
