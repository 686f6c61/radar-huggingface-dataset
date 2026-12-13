# mondk/Haiku-Looped-1B

## Resumen

Haiku-Looped-1B es un modelo de generacion de texto de 1.432.519.552 parametros publicado por el usuario mondk en Hugging Face. Se construye mediante una tecnica de "looping" aplicada sobre el modelo DavidAU/LFM2.5-1.2B-Instruct-Thinking-Claude-High-Reasoning, que a su vez deriva de LiquidAI/LFM2.5-1.2B-Instruct. El modelo esta afinado para la generacion de poemas, haikus e historias cortas, como indica el dataset de entrenamiento mondk/Good-Haiku.

La innovacion principal consiste en duplicar un bloque de cuatro capas (6 a 9) del transformer original de 16 capas e insertarlas como capas 10 a 13, con un factor de amortiguacion de 0,5 en las proyecciones de salida de cada capa del bloque. Esto eleva el modelo a 20 capas y hace que cada pasada por el bloque repetido contribuya solo con medio paso residual, en lugar de duplicar la actualizacion de forma literal. Segun el autor, este diseno reduce el numero de tokens generados en aproximadamente un 48,82 % y el tiempo de finalizacion en un 32,37 % frente al modelo base.

El modelo es relevante porque demuestra una via de bajo coste para mejorar la eficiencia de decodificacion y el rendimiento en benchmarks de razonamiento sobre un modelo pequeno, sin reentrenar desde cero: solo se copian pesos y se reescalan proyecciones. La licencia declarada en el repositorio es apache-2.0, aunque el modelo original de LiquidAI emplea la licencia lfm1.0, lo que conviene verificar antes de un uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo LFM2 con bloque de capas repetido (looped), 20 capas efectivas |
| Parametros totales | 1.432.519.552 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; el modelo base admite cuantizacion GGUF, pero no se detalla en la ficha) |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 (modelo base original bajo lfm1.0) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de la arquitectura LFM2 de LiquidAI, un transformer con capas de atencion y convolucion (conv) y pre-normas. Sobre el checkpoint DavidAU/LFM2.5-1.2B-Instruct-Thinking-Claude-High-Reasoning (16 capas), el autor aplico un procedimiento de cuatro pasos: primero selecciono empiricamente la ventana contigua de 4 capas menos danina midiendo el delta de perdida en wikitext-2, el delta de perdida en texto de chat (Fable) y la divergencia KL entre las distribuciones del modelo base y el looped; la ventana [6, 9] gano en las tres metricas (wikitext +0,16, chat -0,06, KL 0,59). Despues copio los pesos de las capas 6 a 9 y los inserto como capas 10 a 13, pasando de 16 a 20 capas. A continuacion multiplico por 0,5 las proyecciones de salida de todas las capas de la ventana (o_proj de atencion, out_proj de convolucion y w2 del MLP), de modo que cada pasada aporta exactamente medio paso residual; se eligio escalar las salidas de rama en lugar de las pre-normas porque con SwiGLU el efecto se elevaria al cuadrado. Por ultimo renumero layer_types, num_hidden_layers y layer_idx para que las caches de KV y de convolucion apunten a las posiciones correctas.

El ajuste fino se realizo sobre el dataset mondk/Good-Haiku, orientado a la generacion de haikus e historias. No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset ni si hubo RLHF o DPO adicionales sobre este checkpoint.

## Capacidades

- Generacion de texto conversacional en ingles.
- Generacion creativa de haikus, poemas e historias cortas, gracias al ajuste sobre mondk/Good-Haiku.
- Razonamiento de sentido comun y respuesta a preguntas, con mejoras medidas en ARC-Challenge, BoolQ, Hellaswag, PIQA y Winogrande frente al modelo base.
- Modo "thinking" heredado del checkpoint DavidAU, que incorpora etiquetas think para razonamiento explicito.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: solo ingles declarado.
- Capacidades de vision o audio: no disponibles.

## Casos de uso

- Generacion de haikus y poesia breve: el modelo esta afinado especificamente sobre un dataset de haikus, por lo que es adecuado para producir composiciones poeticas cortas con estructura y tono consistentes.
- Creacion de microrrelatos e historias cortas: el dataset Good-Haiku incluye material narrativo, lo que permite generar relatos breves en ingles con coherencia interna.
- Prototipado rapido de chatbots creativos: al ser un modelo de 1,4B parametros con licencia permisiva, se puede desplegar en entornos de desarrollo para iterar sobre prompts conversacionales sin gran infraestructura.
- Evaluacion de tecnicas de looping: sirve como caso de estudio reproducible para investigadores que quieran medir el impacto de duplicar bloques de capas con amortiguacion en modelos pequenos.
- Generacion de contenido asistida en aplicaciones de escritura: puede integrarse como motor de sugerencias de texto creativo en ingles dentro de editores o herramientas de blogging.
- Experimentacion educativa en ajuste fino: su tamano y su formato safetensors lo hacen util para practicas de fine-tuning y cuantizacion en laboratorios con recursos limitados.
- Benchmarking de eficiencia de decodificacion: al reducir tokens generados y tiempo de finalizacion frente al modelo base, es un candidato para entornos donde la latencia importa, como asistentes interactivos.

## Benchmarks y rendimiento

| Benchmark | Haiku-Looped-1B | LFM2.5-1.2B-Instruct | Diferencia |
|---|---|---|---|
| ARC-Challenge | 0,397 | 0,365 | +0,032 |
| BoolQ | 0,722 | 0,717 | +0,005 |
| Hellaswag | 0,558 | 0,486 | +0,072 |
| PIQA | 0,729 | 0,687 | +0,042 |
| Winogrande | 0,571 | 0,538 | +0,033 |

Ademas, el autor reporta una reduccion del 48,82 % en tokens generados y una mejora del 32,37 % en tiempo de finalizacion frente a LFM2.5-1.2B-Instruct. No se han publicado resultados de MMLU, HumanEval ni GSM8K en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en precision completa (fp16): aproximadamente 2,9 GB de pesos, mas overhead de cache KV y activaciones; en la practica, unos 4-6 GB.
- En cuantizacion de 8 bits: alrededor de 1,5-2 GB de VRAM.
- En cuantizacion de 4 bits: alrededor de 1-1,5 GB de VRAM.
- GPU recomendadas: cualquier GPU consumer moderna con 6 GB o mas (RTX 3060, RTX 4060, RTX 4070, RTX 4090) es suficiente; en entornos profesionales, A100 o H100 no son necesarias pero funcionan.
- Cabe en GPU consumer: si, practicamente en cualquier GPU con 6 GB o mas.
- Opciones de despliegue: transformers (formato safetensors nativo), llama.cpp y Ollama si se convierte a GGUF, vLLM y TGI si se adapta la arquitectura looped. No se detallan configuraciones oficiales en la informacion disponible.
- Latencia y throughput: el autor reporta un 32,37 % menos de tiempo de finalizacion que el modelo base, pero no se ofrecen valores absolutos de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Haiku-Looped-1B | 1,43B | no disponible | apache-2.0 | Loop de 4 capas con amortiguacion 0,5; afinado para haikus |
| LFM2.5-1.2B-Instruct | ~1,2B | no disponible | lfm1.0 | Modelo base de LiquidAI, sin looping ni ajuste creativo |
| DavidAU/LFM2.5-1.2B-Instruct-Thinking-Claude-High-Reasoning | ~1,2B | no disponible | no disponible | Checkpoint intermedio con modo thinking |
| Modelos de ~1B para texto creativo (p. ej. TinyLlama, Qwen2.5-1.5B) | 1-1,5B | 2K-32K | Apache/MIT | Alternativas genericas sin ajuste especifico a haikus |

La comparativa directa con otros modelos de ~1B es limitada porque no se han publicado en la informacion disponible resultados de benchmarks comunes (MMLU, HumanEval) para Haiku-Looped-1B.

## Limitaciones y advertencias

- El modelo solo declara soporte para ingles; el rendimiento en castellano no esta evaluado y probablemente sea deficiente.
- Al estar afinado sobre un dataset muy especifico (haikus e historias), puede mostrar sesgo hacia ese tipo de contenido y degradar en tareas generales.
- Riesgo de alucinacion inherente a los modelos de 1,4B parametros, especialmente en tareas de conocimiento factual.
- La licencia del repositorio es apache-2.0, pero el modelo base original de LiquidAI usa lfm1.0; es necesario verificar la compatibilidad de licencias antes de un uso comercial.
- La tecnica de looping es experimental y no hay garantias de estabilidad en contextos largos ni en despliegues con vLLM o TGI sin adaptaciones.
- No se dispone de informacion sobre la longitud de contexto soportada, lo que limita la planificacion de casos de uso con entradas largas.
- El numero de descargas (151) y la ausencia de likes sugieren poca validacion por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mondk/Haiku-Looped-1B
- Modelo base intermedio: https://huggingface.co/DavidAU/LFM2.5-1.2B-Instruct-Thinking-Claude-High-Reasoning
- Modelo original de LiquidAI: https://huggingface.co/LiquidAI/LFM2.5-1.2B-Instruct
- Dataset de ajuste: https://huggingface.co/datasets/mondk/Good-Haiku
- Licencia del modelo original: https://huggingface.co/LiquidAI/LFM2.5-1.2B-Instruct/blob/main/LICENSE
