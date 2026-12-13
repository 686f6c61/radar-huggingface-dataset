# Epiclove1/Qwen4-35B-A3B

## Resumen

Qwen4-35B-A3B es un modelo de lenguaje causal multimodal (texto e imagen) publicado bajo licencia Apache 2.0 y distribuido en el repositorio de Hugging Face `Epiclove1/Qwen4-35B-A3B`. Segun la model card, forma parte de la serie abierta Qwen4 y emplea una arquitectura Mixture-of-Experts (MoE) con 35.000 millones de parametros totales de los que solo se activan 3.000 millones por token, a los que se suman 20.000 millones de parametros en embeddings n-gram y 2.000 millones adicionales en un modulo de prediccion multi-token (MTP). El checkpoint en safetensors declara 56.823.261.843 parametros totales y ocupa 113,7 GB en el repositorio.

La propuesta tecnica del modelo se centra en la eficiencia en secuencias largas: combina atencion lineal (Gated DeltaNet) con atencion dispersa (Qwen Sparse Attention) para soportar de forma nativa una ventana de contexto de 1.048.576 tokens con una huella de cache reducida. Incluye ademas un codificador de vision, lo que habilita tareas image-text-to-text, y esta orientado a cargas de trabajo agenticas de largo horizonte, generacion de codigo y flujos de trabajo profesionales.

Es relevante ahora porque representa el tramo abierto de una familia que hasta hace poco solo estaba disponible en su variante insignia (Qwen4-Max) y porque su diseno MoE de activacion dispersa permite desplegar un modelo de 35B en infraestructura modesta con motores como vLLM, SGLang o TokenSpeed. El repositorio, no obstante, presenta senales de publicacion reciente y escasa trazabilidad (cero descargas y cero likes en el momento de la consulta).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal con encoder de vision; hibrido de atencion lineal (Gated DeltaNet) y atencion dispersa (Qwen Sparse Attention) con MoE |
| Parametros totales | 56.823.261.843 (checkpoint safetensors); 35B en el LM, 20B en embeddings n-gram y 2B en MTP segun model card |
| Parametros activos | 3B (8 expertos enrutados + 1 compartido sobre 256 expertos) |
| Longitud de contexto | 1.048.576 tokens nativos |
| Tipos de cuantizacion | no disponible (la model card no detalla variantes GGUF ni AWQ/GPTQ) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (compatible con Transformers, vLLM, SGLang, TokenSpeed) |

## Arquitectura y entrenamiento

El modelo sigue un layout de 40 capas organizado en 10 bloques de la forma 3 × (Gated DeltaNet → MoE) → 1 × (Qwen Sparse Attention → MoE). La dimension oculta es 2048 y el embedding de tokens esta ampliado a 248.320 entradas. La atencion lineal Gated DeltaNet usa 32 cabezas para V y 16 para QK con dimension de cabeza 128; la atencion dispersa emplea 16 cabezas para Q y 2 para KV con dimension 256, RoPE de 64 dimensiones y un indexador MQA de 4 cabezas de consulta y 1 compartida, con un presupuesto de 512 bloques (2048 tokens). La capa MoE contiene 256 expertos con dimension intermedia 512, de los que se activan 8 enrutados mas 1 compartido. Incorpora ademas un residual con compuerta de 4 ramas y rango de cuello de botella 256, y una capa MTP entrenada con multiples pasos para acelerar la decodificacion.

Segun la model card, el entrenamiento cubre fases de preentrenamiento y postentrenamiento, con enfasis en eficiencia de tokens y en capacidades agenticas de largo horizonte. Los embeddings n-gram (bigramas y trigramas en la capa 2, hasta 10 millones de entradas) mejoran la calidad sin coste adicional de computo ni memoria de acelerador, y el modulo MTP se actualizo el 2026/12/07 para mejorar la velocidad de generacion sin alterar los pesos principales. No se especifican en la informacion disponible el volumen de tokens de entrenamiento, la composicion del dataset ni si se aplicaron RLHF o DPO.

## Capacidades

- Generacion de texto y razonamiento de multiples pasos, con modos de esfuerzo de pensamiento mas concisos y mejor separados segun la model card.
- Comprension de imagenes y texto (pipeline image-text-to-text) gracias al encoder de vision integrado.
- Generacion de codigo orientada a entregables visuales y creativos: desarrollo frontend, modelado 3D y desarrollo de videojuegos con herramientas profesionales.
- Capacidades agenticas de largo horizonte, con soporte para tareas sostenidas y multiples rondas de interaccion.
- Eficiencia de tokens mejorada: menos rondas por tarea y razonamiento mas breve en cada nivel de esfuerzo.
- Contexto nativo de 1.048.576 tokens, adecuado para documentos y repositorios extensos.
- Compatibilidad de despliegue con Transformers, vLLM, SGLang y TokenSpeed; la model card no detalla soporte explicito de tool calling ni function calling.
- Capacidades multilingues: no disponible en la informacion proporcionada.

## Casos de uso

- Analisis de repositorios completos: con 1.048.576 tokens de contexto, el modelo puede ingerir un monorepo o una base de codigo extensa y responder preguntas de arquitectura sin fragmentar el material en trozos.
- Desarrollo frontend asistido: la model card destaca su rendimiento en entregables visuales y creativos, por lo que encaja en la generacion de componentes, maquetacion y prototipos de interfaz a partir de descripciones o capturas.
- Agentes de automatizacion de flujos profesionales: su orientacion a tareas de largo horizonte y su eficiencia de tokens permiten encadenar pasos con menos rondas de interaccion, reduciendo el coste por tarea completada.
- Procesamiento de documentos largos con imagen: al ser image-text-to-text, puede extraer informacion de informes escaneados, graficos y tablas combinados con texto extenso en una sola ventana.
- Modelado 3D y desarrollo de videojuegos asistido: la model card menciona soporte para software profesional y herramientas del sector, lo que habilita asistentes que generan scripts y assets dentro de esos entornos.
- Despliegue self-hosted de bajo coste: con 3B de parametros activos y soporte en vLLM, SGLang y TokenSpeed, es viable servirlo en infraestructura propia para equipos que no pueden depender de una API externa.
- Generacion de codigo en pipelines de CI/CD: su naturaleza causal y su compatibilidad con motores de inferencia estandar permiten integrarlo en revisiones automatizadas, aunque la model card no documenta tool calling explicito.

## Benchmarks y rendimiento

La model card incluye una imagen con resultados de benchmarks (Terminal Bench 4.1, FrontierCode-AA 2.0, AA-Briefcase v1.1, AutomationBench-AA, APEX-Agents v1.1, Work360 y ChartoGraphy) pero no proporciona los valores numericos en texto. No se han publicado resultados de benchmarks en la informacion disponible en formato tabular.

## Requisitos de hardware

- El checkpoint en safetensors ocupa 113,7 GB, por lo que en precision completa requiere al menos esa cantidad de VRAM o descarga por capas en CPU.
- Con cuantizacion a 8 bits el peso se reduce aproximadamente a la mitad; en 4 bits, a unos 28-30 GB, aunque la model card no publica variantes cuantizadas oficiales.
- GPU recomendadas para servicio en produccion: A100 80 GB, H100 80 GB o multiples GPU con tensor parallelism; el modelo cabe en una sola A100 80 GB solo con cuantizacion.
- En GPU de consumo: posible con cuantizaciones agresivas en RTX 4090 (24 GB) o RTX 5090, aunque los 20B de embeddings n-gram y los 2B del modulo MTP anaden presion de memoria no reflejada en los 3B activos.
- Motores de despliegue soportados: Transformers, vLLM, SGLang y TokenSpeed; llama.cpp y Ollama no se mencionan en la informacion disponible.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B | 35B LM + 20B n-gram + 2B MTP | 3B | 1.048.576 | Apache 2.0 | Hugging Face, vLLM, SGLang, TokenSpeed |
| Qwen4-Max | no disponible | no disponible | no disponible | no disponible | Blog oficial de Qwen |
| Qwen3.8-Flash-Next | no disponible | no disponible | no disponible | no disponible | Mencionado en la model card |

No se dispone de datos de rendimiento ni de especificaciones completas de las alternativas citadas en la model card, por lo que la comparacion cuantitativa no esta disponible.

## Limitaciones y advertencias

- El repositorio `Epiclove1/Qwen4-35B-A3B` registra cero descargas y cero likes, y fue creado y actualizado el mismo dia (2026/12/13); conviene verificar la procedencia y autenticidad de los pesos antes de usarlos en produccion.
- La model card no especifica los idiomas soportados, lo que impide garantizar calidad en castellano u otros idiomas distintos del ingles.
- No se documentan sesgos conocidos, tasas de alucinacion ni evaluaciones de seguridad en la informacion disponible.
- El contexto nativo de 1.048.576 tokens es una cifra declarada por el autor; no hay mediciones independientes de recuperacion en el extremo de la ventana.
- La licencia Apache 2.0 permite uso comercial, pero al tratarse de un repositorio de terceros debe confirmarse que los pesos corresponden realmente al modelo original de Qwen.
- La model card no detalla soporte de tool calling, function calling ni modos de pensamiento con etiquetas think, por lo que estas capacidades no deben asumirse.
- El modulo MTP se actualizo por separado de los pesos principales; mezclar versiones podria afectar a la velocidad de generacion.

## Enlaces

- Hugging Face: https://huggingface.co/Epiclove1/Qwen4-35B-A3B
- Blog de Qwen4-Max: https://qwen.ai/blog?id=qwen4-max
- Qwen Cloud (servicio oficial): https://www.qwencloud.com
- Qwen4-35B-A3B en Qwen Cloud: https://www.qwencloud.com/models/qwen4-35b-a3b
- SGLang: https://www.sglang.io/
- Cookbook de SGLang para Qwen4-35B-A3B: https://docs.sglang.io/cookb
- Artificial Analysis: https://artificialanalysis.ai/
- Leaderboard APEX-Agents de Mercor: https://www.mercor.com/apex/apex-agents-leaderboard/
- Imagen de benchmarks: https://qianwen-res.oss-cn-beijing.aliyuncs.com/qwen4-35ba3b/score.png
