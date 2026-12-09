# Krishando/DeepSeek-V4.1-Flash-EXL3-2.86bpw

## Resumen

DeepSeek-V4.1-Flash-EXL3-2.86bpw es una cuantización de precisión mixta (2,86 bits por peso de media) del modelo multimodal DeepSeek-V4.1-Flash, publicada por el usuario Krishando. El trabajo se centra en comprimir únicamente los 384 expertos enrutados de la arquitectura MoE, dejando intactos en su precisión original la atención, los expertos compartidos, la cabeza de salida, el drafter de decodificación especulativa y el codificador de visión. El resultado es un checkpoint pensado para desplegarse en dos estaciones NVIDIA DGX Spark, un escenario donde el modelo completo (unos 286 GiB en bf16) no cabe en memoria.

La innovación principal es el trazado hessiano (Hessian-traced): EXL3 ajusta la compresión de cada matriz experta usando una matriz de Hessiano que pondera qué entradas importan más, y en este caso los Hessianos se re-trazaron sobre las activaciones del propio modelo ya cuantizado a lo largo de 1,03 millones de tokens. Según el autor, esto eliminó los expertos que la calibración no alcanzaba (de 56 a 0) y redujo la divergencia respecto al modelo padre.

La relevancia práctica está en que permite servir un MoE multimodal de 113.730 millones de parámetros totales con licencia MIT en hardware de gama de escritorio profesional, manteniendo una fidelidad alta frente al original: 88,0 % en MMLU, 97 % en GSM8K y una divergencia KL media de 0,088 en texto general y 0,168 en sesiones de agente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (deepseek_v41), con expertos enrutados y compartidos, drafter de decodificación especulativa y torre de visión |
| Parametros totales | 113.731.234.514 (≈113,7 B) |
| Parametros activos | no disponible (el modelo base es MoE con 384 expertos enrutados; el número de activos no se detalla en la información proporcionada) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | EXL3 con 2,86 bpw de media; expertos enrutados comprimidos entre 2 y 5 bits; atención, expertos compartidos, cabeza, drafter y visión sin cuantizar |
| Idiomas soportados | no disponible (la evaluación incluye Belebele en 8 idiomas, pero no se enumera el conjunto completo) |
| Licencia | MIT |
| Formato de pesos | safetensors (formato EXL3, librería exllamav3) |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos (MoE) con 384 expertos enrutados, una torre de visión para entrada image-text-to-text y un drafter integrado para decodificación especulativa. La cuantización no altera esa topología: solo se comprimen las matrices de los expertos enrutados, mientras que la atención, los expertos compartidos, la cabeza de salida, el drafter y el codificador visual conservan los pesos originales de DeepSeek. El tamaño del repositorio es de 213,8 GB, coherente con un checkpoint de 113,7 B de parámetros a 2,86 bpw más los componentes sin cuantizar.

El proceso de calibración es el punto técnico diferencial. EXL3 construye, para cada matriz experta, un Hessiano que codifica qué entradas influyen más en su salida; aquí esos Hessianos se re-trazaron sobre las activaciones del modelo ya cuantizado durante 1,03 millones de tokens, de modo que cada uno de los 384×40 expertos se calibra sobre la ruta que realmente sirve en inferencia. La evaluación se hizo contra una referencia del modelo completo ejecutada capa a capa desde disco en bf16 (commit `df42c10`), almacenando la distribución top-20 en cada posición. El autor documenta que esa referencia reveló un bug de RoPE en su cargador (un tensor sin inicializar) que disparaba la perplejidad a 1.916–4.966; tras corregirlo quedó en 4,01. No se detalla la composición del dataset de entrenamiento original de DeepSeek ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Generación de texto y razonamiento con modo de pensamiento (thinking), incluyendo etiquetas think en el formato de chat V4.1.
- Capacidades matemáticas: 97 % en GSM8K con thinking activado y decodificación greedy.
- Generación de código de formato largo: el autor valida la creación de juegos 3D en three.js con una mediana de 33,500 tokens generados.
- Tool calling y function calling, con evaluación específica de los puntos de decisión del agente (elegir herramienta, decidir si llamar o responder, decidir si continuar o parar).
- Razonamiento multi-paso y comportamiento agéntico en sesiones multi-turno con llamadas a herramientas.
- Multimodalidad image-text-to-text: el codificador de visión se mantiene intacto, por lo que conserva la entrada de imágenes del modelo padre.
- Capacidades multilingües evaluadas en 8 idiomas mediante Belebele, aunque el listado completo de idiomas soportados no se publica.
- Decodificación especulativa mediante el drafter original, que acelera la generación.
- Estabilidad en producción: 3.822 respuestas y 0 fallos en una prueba de 6 horas con tráfico mixto y 4 streams.

## Casos de uso

- Agentes autónomos con tool calling: el modelo conserva el drafter y los expertos compartidos intactos, y la cuantización mantiene un KLD de 0,034 en los puntos de decisión del agente, por lo que es adecuado para pipelines donde elegir la herramienta correcta importa más que la fidelidad token a token.
- Asistente de código en producción: con 69–76 tok/s de generación de código y 1.582–2.072 tok/s de prefill en dos DGX Spark, puede sostener sesiones interactivas de autocompletado y refactorización dentro de un IDE sin depender de la nube.
- Generación de aplicaciones completas: la validación de 8 juegos 3D en three.js con 33,5k tokens de mediana demuestra utilidad para generar artefactos de código largos y coherentes en una sola pasada.
- Atención al cliente multimodal: al mantener la torre de visión, puede procesar capturas de pantalla o fotos de producto junto con texto en conversaciones multi-turno, aunque la longitud de contexto no está publicada y debe verificarse antes de desplegar.
- Razonamiento matemático asistido: con 97 % en GSM8K en modo thinking, sirve para tutores o validadores de cálculos paso a paso en entornos educativos o financieros.
- Despliegue en hardware de borde o laboratorio: al caber en dos DGX Spark (≈240 GiB de VRAM agregada) frente a los 286 GiB del modelo completo, habilita prototipado e investigación con un MoE de 113,7 B en infraestructura de sobremesa.
- Evaluación comparativa de cuantizaciones: el checkpoint incluye métricas de KLD y perplejidad frente al padre, lo que lo convierte en referencia útil para estudiar el impacto de la compresión 2–5 bits en MoE.

## Benchmarks y rendimiento

| Benchmark | Resultado | Condiciones |
|---|---|---|
| MMLU | 88,0 % | Todas las preguntas (14.042), greedy, thinking off |
| GSM8K | 97 % | 100 preguntas, thinking on, greedy |
| KLD media vs padre (sesiones de agente) | 0,168 | 70.570 posiciones |
| KLD media vs padre (texto general) | 0,088 | 113.451 posiciones |
| KLD media en puntos de decisión de agente | 0,034 | 285 posiciones |
| Mismo token top-1 que el padre (agente) | 90,7 % | 184.021 tokens |
| Mismo token top-1 que el padre (general) | 93,1 % | 184.021 tokens |
| Perplejidad vs padre (agente) | +1,4 % (4,010 → 4,068) | — |
| Perplejidad vs padre (general) | +1,9 % (2,339 → 2,383) | — |
| Generación larga (juego 3D en three.js) | 8/8 funcionales, 33,5k tokens de mediana | 8 intentos, test headless |
| Estabilidad | 0 fallos en 3.822 respuestas | 6 h, tráfico mixto, 4 streams |
| Velocidad | 69–76 tok/s (código), 1.582–2.072 tok/s prefill | TensorFold, dos DGX Spark |

Comparación directa con otra cuantización en puntos de decisión de agente (KLD, mismo top-1): este checkpoint obtiene 0,059 / 96,2 % frente a 0,091 / 94,3 % de Mia-AiLab 2.9 bpw al decidir entre llamar herramienta o responder; 0,032 / 93,8 % frente a 0,107 / 90,6 % al elegir herramienta; y 0,003 / 95,1 % frente a 0,010 / 92,7 % al decidir si continuar. La ratio global de KLD es 0,47 (IC 95 %: 0,21–0,73) a favor de este checkpoint.

## Requisitos de hardware

- VRAM estimada: el autor indica que el despliegue objetivo son dos NVIDIA DGX Spark con unos 240 GiB de memoria agregada; el modelo padre requiere unos 286 GiB. El tamaño del repo es de 213,8 GB.
- GPU recomendadas: dos DGX Spark como configuración de referencia; no se documentan otras configuraciones válidas.
- Cabe en GPU de consumo: no en una sola; requiere agregación de memoria entre dos nodos.
- Opciones de despliegue: exllamav3 (librería nativa del formato) y vLLM con un overlay EXL3, que es el stack usado por el autor para servir y evaluar.
- Latencia y throughput: 69–76 tok/s en generación de código y 1.582–2.072 tok/s de prefill con TensorFold sobre dos Sparks.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-EXL3-2.86bpw (este) | 113,7 B totales | no disponible | MIT | EXL3 / safetensors | Cuantización 2,86 bpw con Hessianos re-trazados; 88,0 % MMLU, 97 % GSM8K |
| DeepSeek-V4.1-Flash (padre) | 113,7 B totales | no disponible | MIT | safetensors bf16 | Referencia completa; requiere ~286 GiB; perplejidad 4,010 en agente y 2,339 en general |
| Mia-AiLab 2.9 bpw | no disponible | no disponible | no disponible | no disponible | Otra cuantización del mismo padre; peor KLD en puntos de decisión (0,071 vs 0,034) |

No se dispone de datos de otras alternativas de la misma categoría (MoE multimodal de ~100 B) en la información proporcionada.

## Limitaciones y advertencias

- Es una cuantización agresiva (2,86 bpw de media, con expertos a 2 bits): la divergencia frente al padre es medible, con un 9,3 % de tokens top-1 distintos en sesiones de agente y un 6,9 % en texto general.
- El 99 percentil de KLD alcanza 2,65 en sesiones de agente, lo que indica colas de error relevantes en posiciones concretas; no debe asumirse equivalencia con el modelo completo en tareas de alta precisión.
- La longitud de contexto no está publicada en la información disponible; hay que verificar el límite real antes de usarlo en producción con documentos largos.
- No se detalla la lista completa de idiomas soportados ni el rendimiento por idioma más allá de la evaluación Belebele en 8 lenguas.
- Riesgo de alucinación inherente al modelo base; la cuantización puede amplificarlo en dominios poco representados en la calibración.
- La calibración se hizo con sesiones de agente y texto público; dominios muy alejados de esa distribución (por ejemplo, código en lenguajes exóticos o jerga técnica especializada) pueden degradarse más de lo que reflejan las métricas publicadas.
- El autor documenta un bug de RoPE en su propio cargador de referencia, corregido antes de la evaluación; conviene validar de forma independiente cualquier despliegue con el stack EXL3.
- Aunque la licencia es MIT, el uso comercial debe verificar también las condiciones del modelo base DeepSeek-V4.1-Flash.
- El número de descargas (25) y likes (0) es muy bajo, por lo que no hay validación comunitaria extensa del checkpoint.

## Enlaces

- Hugging Face: https://huggingface.co/Krishando/DeepSeek-V4.1-Flash-EXL3-2.86bpw
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash
- Paper referenciado en los tags (arXiv:2406.11235): https://arxiv.org/abs/2406.11235
- Librería exllamav3: no disponible en la información proporcionada
- Blog o demo del autor: no disponible en la información proporcionada
