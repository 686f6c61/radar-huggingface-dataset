# 96kevinli29/Qwen3-4B-Qwen3-8B-SFT

## Resumen

Qwen3-4B-Qwen3-8B-SFT es un ajuste fino supervisado (SFT) de Qwen3-4B-Base, publicado por 96kevinli29 con el mantenimiento de la comunidad Sea-Fill. El modelo se entrena sobre 5.878 soluciones matematicas correctas generadas por Qwen3-8B en modo thinking, con el objetivo de transferir el formato de razonamiento largo (long chain-of-thought) y la capacidad de resolver problemas matematicos de un profesor de 8B a un alumno de 4B. Es, por tanto, la etapa inicial de un pipeline de destilacion on-policy: este checkpoint sirve como punto de partida para una segunda fase de destilacion desde el mismo profesor.

La relevancia del modelo es metodologica: demuestra que un SFT cuidadosamente filtrado (soluciones cortas que cierran el razonamiento en menos de 4.096 tokens) puede mejorar de forma notable el rendimiento en matematicas de un modelo base de 4B sin necesidad de RL. Con 4.411.424.256 parametros y licencia Apache 2.0, es un modelo pequeno y desplegable en hardware modesto, pensado para investigacion en destilacion y para tareas de razonamiento matematico en ingles.

El modelo piensa dentro de un bloque con etiquetas think y emite la respuesta final dentro de `\boxed{}`, siguiendo la plantilla de chat de Qwen. Su entrenamiento es exclusivamente matematico y no esta ajustado para seguridad conversacional ni para uso de herramientas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3), no disponible el detalle exacto de capas y atencion en la informacion proporcionada |
| Parametros totales | 4.411.424.256 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 32.768 tokens en la configuracion de ejemplo con vLLM (max_model_len); contexto nativo de Qwen3-4B-Base no confirmado en la informacion disponible |
| Tipos de cuantizacion | no disponible (el repo contiene safetensors; no se documentan variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-4B-Base, un transformer decoder-only de la familia Qwen3 con 4.411 millones de parametros. Sobre esa base se aplica un ajuste fino de parametros completos (full-parameter SFT) durante 2 epocas con learning rate 2e-5 y scheduler coseno. El conjunto de entrenamiento son 5.878 soluciones correctas escritas por Qwen3-8B en modo thinking para 5.878 problemas: para cada problema se selecciona la solucion correcta mas corta que cierra su razonamiento y cabe en 4.096 tokens (4.909 problemas), y para 969 de ellos se anade la segunda mas corta, con una media de 2.180 tokens por solucion.

El formato de entrenamiento usa la plantilla de chat de Qwen: el turno del asistente es un bloque con etiquetas think seguido de la solucion final, y el prompt del usuario lleva el sufijo "Please reason step by step, and put your final answer within \boxed{}.". El token de fin de secuencia se fija a `<|im_end|>`. La innovacion tecnica principal no esta en la arquitectura, sino en el diseno del dataset: filtrar por longitud y correccion para ensenar al modelo a cerrar el razonamiento y emitir una respuesta en caja, lo que lo convierte en un punto de partida adecuado para destilacion on-policy posterior. Los datos de entrenamiento se basan en DAPO-Math-17k, segun la citacion de la model card.

## Capacidades

- Generacion de texto y razonamiento matematico paso a paso en modo thinking (bloque con etiquetas think).
- Emision de respuesta final estructurada dentro de `\boxed{}`.
- Razonamiento de cadena larga (long chain-of-thought) con presupuestos de hasta 30.720 tokens en evaluacion.
- Resolucion de problemas de aritmetica, algebra y competicion (GSM8K, AMC23, AIME 2026, BBH).
- Generacion de texto conversacional basico mediante la plantilla de chat de Qwen.
- Soporte de tool calling / function calling: no disponible; la model card indica explicitamente que no esta ajustado para uso de herramientas.
- Soporte de agentes y razonamiento multi-paso: no documentado; el modelo razona en varios pasos dentro de un unico turno, pero no se ha entrenado para uso agentico.
- Capacidades multilingues: solo ingles.
- Capacidades especiales: modo thinking con cierre explicito del razonamiento; sin vision ni audio.

## Casos de uso

- Investigacion en destilacion de conocimiento: el modelo es la etapa SFT inicial de un pipeline de destilacion on-policy desde Qwen3-8B, por lo que sirve como referencia reproducible para estudiar la transferencia de capacidad de un profesor de 8B a un alumno de 4B.
- Generacion de soluciones matematicas paso a paso: adecuado para producir cadenas de razonamiento verificables con respuesta final en `\boxed{}`, util en la construccion de datasets de matematicas o en la evaluacion de tecnicas de razonamiento.
- Evaluacion comparativa de metodos de post-entrenamiento: al publicarse junto a su version destilada (OPD-Distill-TeacherSFT), permite medir el salto entre SFT y destilacion on-policy sobre la misma base y el mismo profesor.
- Tutoria matematica en ingles: puede generar explicaciones detalladas de problemas de nivel escolar y de competicion (GSM8K, AMC), con razonamiento intermedio visible para el usuario.
- Benchmarking de infraestructura de inferencia: con 4.4B parametros y salidas de hasta 30.720 tokens, es un caso de prueba realista para medir throughput y latencia de decodificacion larga en vLLM.
- Filtrado y anotacion de datasets matematicos: puede generar multiples soluciones candidatas por problema para su posterior verificacion y seleccion por correccion y longitud.
- Base para ajustes posteriores: al ser un checkpoint intermedio con licencia Apache 2.0, puede reutilizarse como punto de partida para SFT o RL especificos de dominio.

## Benchmarks y rendimiento

Evaluacion en modo thinking con temperatura 0.6, puntuacion estricta (la respuesta debe terminar, cerrar el razonamiento y dar la respuesta correcta). Presupuesto de respuesta de 30.720 tokens para AMC23 y AIME 2026, y 8.192 para GSM8K (200 problemas) y BBH (750 problemas, 8 muestras). Celdas en pass@1 / pass@120 en % para GSM8K, AMC23 y AIME 2026; BBH en pass@1 / pass@8.

| Modelo | GSM8K | AMC23 | AIME 2026 | BBH (pass@1 / pass@8) |
|---|---|---|---|---|
| Qwen3-4B-Base | 76.0 / 99.0 | 43.5 / 92.5 | 8.2 / 40.9 | 22.4 / 53.2 |
| Qwen3-4B-Qwen3-8B-SFT (este modelo) | 81.4 / 98.0 | 51.5 / 92.5 | 16.0 / 60.0 | 42.4 / 59.7 |
| Qwen3-4B-Qwen3-8B-OPD-Distill-TeacherSFT | 90.5 / 97.0 | 72.0 / 95.0 | 29.6 / 73.3 | 48.0 / 71.3 |

## Requisitos de hardware

- VRAM estimada para inferencia: en fp16/bf16, aproximadamente 8,8 GB solo para pesos (el repo ocupa 8,8 GB), mas cache KV para contextos largos; con contexto de 32.768 tokens y salidas largas, la VRAM total puede superar los 16-24 GB segun batch y configuracion.
- GPU recomendadas: A100 40/80 GB o H100 para evaluacion con presupuestos de 30.720 tokens y batches grandes; RTX 4090 (24 GB) para inferencia en fp16 con contexto moderado.
- Cabe en GPU de consumo: si, en RTX 4090 (24 GB) en bf16 con contexto limitado; en GPUs de 16 GB requeriria cuantizacion, aunque no se publican pesos cuantizados en el repo.
- Opciones de despliegue: vLLM (documentado en la model card con `max_model_len=32768`), transformers; llama.cpp/Ollama/TGI no estan documentados para este checkpoint, aunque al ser safetensors de transformers es compatible con TGI y con conversion a GGUF.
- Latencia y throughput estimados: no disponible; dependen del hardware y de la longitud de salida, que en evaluacion llega a 30.720 tokens.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | GSM8K (pass@1) | AMC23 (pass@1) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Qwen3-4B-Qwen3-8B-SFT (este modelo) | 4,4B | 32.768 en config vLLM | 81,4 | 51,5 | Apache 2.0 | Hugging Face |
| Qwen3-4B-Base | 4,4B | no disponible | 76,0 | 43,5 | Apache 2.0 | Hugging Face (Qwen) |
| Qwen3-4B-Qwen3-8B-OPD-Distill-TeacherSFT | 4,4B | no disponible | 90,5 | 72,0 | Apache 2.0 | Hugging Face (96kevinli29) |

La comparativa se limita a la familia Qwen3-4B porque no se dispone de datos de benchmarks de otros modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Entrenamiento exclusivamente matematico: no esta ajustado para seguridad conversacional, uso de herramientas ni dialogos generales.
- Riesgo de alucinacion en dominios fuera de matematicas, al no haberse entrenado para ellos.
- En problemas dificiles, algunas respuestas agotan el presupuesto de tokens antes de cerrar el razonamiento y dar la respuesta, lo que se contabiliza como fallo en la evaluacion estricta.
- Solo soporta ingles; no hay capacidades multilingues documentadas.
- No hay datos publicados sobre sesgos; al derivar de Qwen3-4B-Base y entrenarse solo con soluciones matematicas, los sesgos del modelo base pueden persistir.
- Licencia Apache 2.0: permite uso comercial, pero el autor no ofrece garantias ni soporte; el modelo se publica con fines de investigacion en destilacion.
- El contexto maximo practico depende de la configuracion de despliegue; el valor nativo de Qwen3-4B-Base no se confirma en la informacion disponible.
- El modelo tiene pocas descargas (99) y cero likes en el momento de la ficha, por lo que la validacion externa es limitada.

## Enlaces

- Hugging Face: https://huggingface.co/96kevinli29/Qwen3-4B-Qwen3-8B-SFT
- Modelo destilado derivado: https://huggingface.co/96kevinli29/Qwen3-4B-Qwen3-8B-OPD-Distill-TeacherSFT
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Base
- Organizacion Qwen: https://huggingface.co/Qwen
- Comunidad Sea-Fill: https://huggingface.co/SeaFill2025
- Dataset DAPO-Math-17k: https://huggingface.co/datasets/BytedTsinghua-SIA/DAPO-Math-17k
