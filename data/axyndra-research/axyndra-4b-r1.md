# Axyndra-Research/Axyndra-4B-R1

## Resumen

Axyndra-4B-R1 es un modelo de razonamiento de 4.022 millones de parametros desarrollado por Axyndra-Research, obtenido mediante ajuste fino supervisado y aprendizaje por refuerzo con feedback verificable (RLVR) a partir de Qwen/Qwen3-4B. Su objetivo es resolver el problema del "exceso de razonamiento" (overthinking) que penaliza a los modelos pequenos en presupuestos de contexto limitados: en lugar de generar cadenas de pensamiento largas que se truncan, el modelo aprende a producir trazas concisas de estilo DeepSeek-R1 y a cerrar la etiqueta think antes de agotar el presupuesto de tokens.

El modelo se entrena con 4.800 trazas concisas de DeepSeek-R1 sometidas a descontaminacion estricta de 13-gramas, seguidas de 120 actualizaciones de RLVR con DAPO/GRPO y presupuesto adaptativo de pensamiento. Segun el autor, todo el entrenamiento se realizo en hardware de consumo con coste cero en la nube, lo que lo convierte en un caso relevante para investigadores que trabajan con recursos limitados.

Su relevancia actual radica en los resultados declarados a presupuestos practicos de 4.096 y 8.192 tokens: supera a Qwen/Qwen3-14B (3,5 veces mayor) en las cuatro suites de confirmacion con n=600, generando un 35,8% menos de tokens y mejorando la perplejidad en WikiText-2 de 25,53 a 19,82. Se distribuye en safetensors BF16 sin envoltorios LoRA, compatible con transformers, vLLM, SGLang y conversion a llama.cpp.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen/Qwen3-4B; detalles de capas y atencion no disponibles) |
| Parametros totales | 4.022.468.096 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada; los benchmarks se evaluan con presupuestos de generacion de 512, 2.048, 4.096 y 8.192 tokens |
| Tipos de cuantizacion | No disponible (pesos publicados en BF16; conversion a llama.cpp mencionada) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (BF16, sin envoltorios LoRA) |

## Arquitectura y entrenamiento

La arquitectura es la de Qwen/Qwen3-4B, un transformer de 4.022 millones de parametros sobre el que se aplica un ajuste fino en dos fases. La primera fase consiste en ajuste fino supervisado sobre 4.800 trazas concisas de DeepSeek-R1, filtradas mediante descontaminacion estricta de 13-gramas para evitar solapamiento con los conjuntos de evaluacion. La segunda fase aplica 120 actualizaciones de RLVR con DAPO/GRPO y un mecanismo de presupuesto adaptativo de pensamiento (Adaptive-Budget Thinking), que ensena al modelo a ajustar la longitud de su razonamiento al presupuesto disponible.

Los datos de entrenamiento declarados provienen de nvidia/OpenMathReasoning y open-r1/Mixture-of-Thoughts. La innovacion tecnica principal es la eliminacion del "overthinking cliff": en los benchmarks, las truncaciones en MATH-500 a 4.096 tokens bajan de 209 a 91 y el numero medio de tokens generados a 8.192 tokens pasa de 4.156 a 2.670. No se menciona el uso de RLHF ni DPO clasico; el alineamiento se realiza exclusivamente mediante RLVR con recompensas verificables.

## Capacidades

- Generacion de texto en ingles con modo de razonamiento activable (enable_thinking=True) y etiquetas think para delimitar la traza de pensamiento.
- Razonamiento matematico: aritmetica, problemas de competicion (MATH-500, AMC 2023, AIME 2024 y 2025) y problemas de nivel escolar (GSM8K).
- Generacion de codigo: resultados declarados en HumanEval y MBPP.
- Modo sin razonamiento (nothink_512) para respuestas rapidas con presupuesto reducido de 512 tokens, con regresion minima frente al modelo base.
- Gestion adaptativa del presupuesto de tokens: el modelo cierra la etiqueta think antes de agotar el limite, reduciendo truncamientos.
- Conversacional: la model card lo etiqueta como conversational y text-generation, aunque no se detallan capacidades de tool calling ni function calling.
- Capacidades multilingues: solo ingles declarado.
- No se declaran capacidades de vision, audio, agentes ni multi-step reasoning fuera del razonamiento textual.

## Casos de uso

- Tutoria de matematicas de competicion en hardware de consumo: con 4.022 millones de parametros en BF16 (unos 8 GB de pesos) y trazas concisas de media 2.670 tokens, el modelo cabe en una GPU de 12-16 GB y resuelve problemas de nivel AIME y AMC con razonamiento visible, adecuado para plataformas educativas autoalojadas.
- Asistente de resolucion de problemas en el aula o en cuadernos interactivos: el modo nothink_512 ofrece respuestas rapidas (512 tokens) con precision en GSM8K de 47/50, util para correccion automatica de ejercicios con baja latencia.
- Generacion de codigo asistida en editores locales: los resultados declarados en HumanEval (28/35 en think_2048) y MBPP (20/25) permiten integrar el modelo como autocompletado o generador de funciones en entornos sin conexion, con conversion a llama.cpp o despliegue con vLLM.
- Investigacion en RLVR reproducible: al publicarse el codigo y el registro de entrenamiento en el repositorio axyndra-path-b (v1.0.0) y un preprint con DOI de Zenodo, el modelo sirve como referencia para replicar pipelines DAPO/GRPO con presupuesto adaptativo de pensamiento en GPUs de consumo.
- Evaluacion comparativa de modelos pequenos de razonamiento: los presupuestos duales (4.096 y 8.192 tokens) y las metricas de tokens por respuesta permiten usarlo como linea base en estudios sobre eficiencia de razonamiento frente a modelos 3,5 veces mayores como Qwen3-14B.
- Despliegue en entornos con requisitos de licencia permisiva: la licencia Apache 2.0 permite uso comercial y modificacion, lo que facilita su integracion en productos derivados sin restricciones de atribucion adicionales mas alla de las estandar de Apache.
- Inferencia por lotes en servidores modestos: con vLLM o SGLang y pesos BF16, el modelo puede servir peticiones concurrentes de razonamiento matematico con un consumo de VRAM inferior al de alternativas de 14B, reduciendo coste por consulta.

## Benchmarks y rendimiento

Resultados declarados por el autor (vLLM v0.27.1, decodificacion greedy, extraccion estricta de la respuesta tras la etiqueta think de cierre; las respuestas atrapadas en bloques think sin cerrar se puntuan como incorrectas). Matriz de confirmacion con n=600 por presupuesto:

| Modelo | Presupuesto | MATH-500 (500) | Tokens / Truncamientos | AIME 2025 (30) | AIME 2024 (30) | AMC 2023 (40) | Olimpiada /100 | WikiText-2 PPL |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Base Qwen3-4B | 4096 | 276 (55,2%) | 3102 / 209 | 0 (0,0%) | 0 (0,0%) | 13 (32,5%) | 13 | 25,53 |
| Axyndra-4B-R1 | 4096 | 386 (77,2%) | 2187 / 91 | 5 (16,7%) | 5 (16,7%) | 23 (57,5%) | 33 | 19,82 |
| Ref: Base Qwen3-14B | 4096 | 298 (59,6%) | 3016 / 188 | 0 (0,0%) | 1 (3,3%) | 14 (35,0%) | 15 | 15,70 |
| Base Qwen3-4B | 8192 | 395 (79,0%) | 4156 / 83 | 5 (16,7%) | 7 (23,3%) | 25 (62,5%) | 37 | 25,53 |
| Axyndra-4B-R1 | 8192 | 431 (86,2%) | 2670 / 39 | 12 (40,0%) | 15 (50,0%) | 31 (77,5%) | 58 | 19,82 |
| Ref: Base Qwen3-14B | 8192 | 412 (82,4%) | 3940 / 66 | 7 (23,3%) | 11 (36,7%) | 25 (62,5%) | 43 | 15,70 |

Suites de desarrollo con presupuesto ajustado (sin regresion):

| Modelo | Modo | MATH L3-5 (30) | AIME24 (30) | AMC23 (40) | GSM8K (50) | MBPP (25) | HumanEval (35) |
|---|---|---:|---:|---:|---:|---:|---:|
| Base Qwen3-4B | nothink_512 | 11 | 0 | 5 | 49 | 18 | 30 |
| Axyndra-4B-R1 | nothink_512 | 10 | 1 | 5 | 47 | 17 | 30 |
| Base Qwen3-4B | think_2048 | 3 | 0 | 2 | 42 (1201 tokens) | 15 | 20 |
| Axyndra-4B-R1 | think_2048 | 13 | 0 | 9 | 48 (670 tokens) | 20 | 28 |

En el model-index del Hub tambien se declaran: MATH-500 a 8192 tokens con 86,2% de precision, MATH-500 a 4096 tokens con 77,2%, AIME 2025 con 40%, AIME 2024 con 50%, AMC 2023 con 77,5% y perplejidad de 19,82 en WikiText-2 (4096 tokens). Estos resultados no estan verificados por terceros (verified: false).

## Requisitos de hardware

- Pesos en BF16: 4.022 millones de parametros equivalen a unos 8 GB de VRAM solo para los pesos; con cache KV y margen operativo, se recomienda un minimo de 12-16 GB para presupuestos de 4.096-8.192 tokens.
- GPUs recomendadas: A100 40/80 GB, H100 80 GB o L40S 48 GB para despliegue en produccion; RTX 4090 (24 GB) y RTX 4080 (16 GB) son suficientes para inferencia individual en BF16.
- GPU de consumo: cabe en GPUs consumer de 16 GB o mas en BF16 (RTX 4080, RTX 4090, RTX 5080/5090); en GPUs de 12 GB sera necesario cuantizar o reducir el presupuesto de generacion.
- Opciones de despliegue: transformers (standalone safetensors), vLLM, SGLang, Text Generation Inference (el modelo esta marcado como text-generation-inference y endpoints_compatible) y conversion a llama.cpp para inferencia en CPU o GPU con cuantizacion.
- Latencia y throughput: no hay datos medidos de latencia o tokens por segundo proporcionados; como referencia, el autor indica que el modelo genera un 35,8% menos de tokens que el base en MATH-500 a 8192 tokens (2.670 frente a 4.156 de media), lo que se traduce proporcionalmente en respuestas mas rapidas.
- Tamano del repositorio en el Hub: 8,1 GB.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / Presupuesto evaluado | MATH-500 (8192) | AIME 2025 (8192) | AMC 2023 (8192) | Licencia | Disponibilidad |
|---|---|---:|---:|---:|---:|---|---|
| Axyndra-4B-R1 | 4.022 M | 8192 (generacion) | 86,2% | 40,0% | 77,5% | Apache 2.0 | Hugging Face (49 descargas, 0 likes en la fecha de la ficha) |
| Base Qwen3-4B | 4.022 M | 8192 (generacion) | 79,0% | 16,7% | 62,5% | Apache 2.0 | Hugging Face (modelo base) |
| Base Qwen3-14B | ~14.000 M (valor de referencia del autor) | 8192 (generacion) | 82,4% | 23,3% | 62,5% | Apache 2.0 | Hugging Face (modelo base) |

Frente a Qwen3-4B, Axyndra-4B-R1 mejora MATH-500 en 7,2 puntos (86,2% frente a 79,0%), AIME 2025 en 23,3 puntos y AMC 2023 en 15 puntos a 8192 tokens, con un 35,8% menos de tokens generados. Frente a Qwen3-14B, modelo 3,5 veces mayor, supera todas las suites declaradas a 8192 tokens (MATH-500 86,2 frente a 82,4; AIME 2025 40,0 frente a 23,3; AMC 2023 77,5 frente a 62,5), aunque Qwen3-14B mantiene mejor perplejidad en WikiText-2 (15,70 frente a 19,82). No se dispone de comparativas con otros modelos de razonamiento de ~4B en la informacion proporcionada.

## Limitaciones y advertencias

- Solo ingles: la model card declara unicamente el idioma en; el rendimiento en espanol u otros idiomas no esta documentado y previsiblemente sera inferior.
- Riesgo de alucinacion: al ser un modelo de 4B especializado en matemticas y codigo, puede generar razonamientos plausibles pero incorrectos en dominios abiertos; no hay evaluaciones de factualidad ni de tasas de alucinacion publicadas.
- Resultados no verificados: los benchmarks del model-index tienen el campo verified en false; proceden del autor, con su propia infraestructura (vLLM v0.27.1) y su propia rutina de extraccion estricta tras la etiqueta think de cierre. No se han replicado de forma independiente.
- Sensibilidad a la extraccion de respuestas: la puntuacion exige que la etiqueta think este cerrada; si el presupuesto de tokens se agota antes del cierre, la respuesta se puntua como incorrecta. En produccion conviene configurar max_new_tokens generoso (4.096-8.192) o habilitar nothink para tareas simples.
- Contexto: la longitud de contexto nativa no se especifica en la informacion disponible; los valores de 4.096 y 8.192 se refieren a presupuestos de generacion, no necesariamente al contexto total del modelo.
- Despliegue en produccion: el modelo se publica en BF16 (8,1 GB); no se documentan pesos cuantizados oficiales, por lo que la cuantizacion corre a cargo del usuario (conversion a llama.cpp mencionada pero no validada en la ficha).
- Adopcion temprana: el repositorio se creo el 24 de diciembre de 2026 y contaba con 49 descargas y 0 likes en el momento de la ficha; el ecosistema de soporte y la validacion comunitaria son limitados.
- Preprint citado (DOI 10.5281/zenodo.25585237) no es una publicacion revisada por pares segun la informacion disponible.
- Memoria y artefactos de entrenamiento: el codigo y el registro se publican en un repositorio GitHub externo del propio autor; la reproducibilidad completa depende de que dicho repositorio se mantenga accesible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Axyndra-Research/Axyndra-4B-R1
- Open R1 Mixture-of-Thoughts: https://huggingface.co/datasets/open-r1/Mixture-of-Thoughts
- OpenMathReasoning (NVIDIA): https://huggingface.co/datasets/nvidia/OpenMathReasoning
- Qwen3-4B (modelo base): https://huggingface.co/Qwen/Qwen3-4B
- Preprint #8 (Zenodo): https://doi.org/10.5281/zenodo.25585237
- Codigo y registro de entrenamiento: https://github.com/Axyndra-Research/axyndra-path-b
- Listado de modelos del autor: https://huggingface.co/Axyndra-Research
