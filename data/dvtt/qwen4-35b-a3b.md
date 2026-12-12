# Dvtt/Qwen4-35B-A3B

## Resumen

Qwen4-35B-A3B es un modelo de lenguaje causal multimodal (texto e imagen) publicado bajo licencia Apache 2.0 y distribuido en el repositorio de Hugging Face `Dvtt/Qwen4-35B-A3B`. Segun la model card, forma parte de la familia abierta Qwen4 y comparte arquitectura y tecnicas de entrenamiento con el modelo insignia Qwen4-Max. El modelo combina un transformer con mezcla de expertos (MoE) de 35.000 millones de parametros totales y 3.000 millones activos, a los que se suman un modulo de embeddings n-gram de 20.000 millones de parametros y un modulo de prediccion multi-token (MTP) de 2.000 millones. El recuento real de pesos en safetensors asciende a 56.823.261.843 parametros.

La propuesta central de la arquitectura Qwen4 es la eficiencia en secuencias largas: combina atencion lineal (Gated DeltaNet) con atencion dispersa (Qwen Sparse Attention) para reducir el coste de cache y acelerar la inferencia, lo que permite una ventana de contexto nativa de 1.048.576 tokens. El modelo esta orientado a tareas agenticas de horizonte largo, generacion de codigo, desarrollo frontend, modelado 3D y flujos de trabajo profesionales sostenidos en el tiempo.

El repositorio tiene un tamano de 113,7 GB y, en el momento de la consulta, no registra descargas ni interacciones, lo que sugiere una publicacion muy reciente (creado el 12 de diciembre de 2026). Es relevante para desarrolladores que necesitan un modelo abierto con contexto de un millon de tokens, capacidades de vision y soporte de tool calling desplegable en infraestructura propia mediante vLLM, SGLang o TokenSpeed.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal con vision encoder; hibrido de atencion lineal (Gated DeltaNet) y atencion dispersa (Qwen Sparse Attention), con MoE y embeddings n-gram |
| Parametros totales | 35B en el LM (3B activos) + 20B de embeddings n-gram + 2B de MTP; 56.823.261.843 en safetensors |
| Parametros activos | 3B (8 expertos enrutados + 1 compartido de 256) |
| Longitud de contexto | 1.048.576 tokens nativos |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato Transformers) |

## Arquitectura y entrenamiento

El modelo sigue un diseno causal con vision encoder y un layout de 40 capas organizado en 10 bloques de la forma `3 × (Gated DeltaNet → MoE) → 1 × (Qwen Sparse Attention → MoE)`. La dimension oculta es 2048 y el embedding de tokens tiene 248.320 entradas (con padding). La atencion lineal Gated DeltaNet emplea 32 cabezas para V y 16 para QK con dimension de cabeza 128. La atencion dispersa Qwen Sparse Attention usa 16 cabezas de consulta y 2 de clave-valor con dimension 256, RoPE de 64 dimensiones y un indexador MQA de 4 cabezas de consulta y 1 cabeza de clave compartida con presupuesto de 512 bloques o 2048 tokens.

La capa MoE contiene 256 expertos con 8 enrutados mas 1 compartido activos por token y dimension intermedia de experto de 512. Incorpora ademas un residual con compuerta de 4 ramas y rango de cuello de botella 256, y embeddings n-gram de 10 millones de entradas (bigramas y trigramas) en la capa 2, que mejoran la calidad sin coste adicional de computo ni memoria. El modulo MTP de una capa, entrenado con multiples pasos, acelera la generacion. La model card indica que el modelo paso por preentrenamiento y postentrenamiento, aunque no detalla el numero de tokens ni la composicion del dataset ni si se aplico RLHF o DPO.

## Capacidades

- Generacion de texto y razonamiento con modos de esfuerzo (thinking) mas concisos y mejor separados entre niveles.
- Comprension de imagen y texto (pipeline image-text-to-text), con soporte de vision para tareas como analisis de graficos.
- Generacion de codigo, incluido desarrollo frontend, modelado 3D y desarrollo de videojuegos con herramientas profesionales.
- Capacidades agenticas de horizonte largo con multiples pasos de razonamiento y entrega sostenida de tareas.
- Soporte de tool calling y function calling, con herramientas integradas en la API oficial de Qwen Cloud.
- Contexto nativo de un millon de tokens para documentos y conversaciones extensas.
- Prediccion multi-token (MTP) para acelerar la decodificacion.
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Agentes de codigo en produccion: el modelo puede integrarse en pipelines de CI/CD y entornos de desarrollo para generar, revisar y refactorizar codigo, con soporte de tool calling y contexto de un millon de tokens para manejar repositorios completos.
- Desarrollo frontend y creativo: genera interfaces, componentes y logica de aplicaciones web, asi como activos para modelado 3D y videojuegos, aprovechando su entrenamiento especifico en herramientas profesionales.
- Asistentes de conocimiento de horizonte largo: gestiona tareas profesionales sostenidas en el tiempo, como investigacion documental o elaboracion de informes, gracias a la ventana de contexto extendida y a la eficiencia de cache de la atencion hibrida.
- Analisis de documentos e imagenes: al ser un modelo image-text-to-text, puede procesar capturas, diagramas y graficos junto con texto, util para auditoria de informes o extraccion de datos visuales.
- Atencion al cliente automatizada: mantiene conversaciones multi-turno con historial extenso sin degradacion por longitud, y puede invocar herramientas internas mediante function calling.
- Automatizacion de flujos de trabajo empresariales: orquesta tareas de multiples pasos con agentes que requieren planificacion, ejecucion y verificacion, apoyandose en los benchmarks agenticos reportados por el autor.
- Despliegue self-hosted en infraestructura propia: al ser Apache 2.0 y compatible con vLLM, SGLang y TokenSpeed, permite servir el modelo en entornos privados con requisitos de soberania de datos.

## Benchmarks y rendimiento

La model card incluye una imagen con resultados de benchmarks (Terminal Bench 4.1, FrontierCode-AA 2.0, AA-Briefcase v1.1, AutomationBench-AA, APEX-Agents v1.1, Work360 y ChartoGraphy), pero los valores numericos no estan disponibles en el texto proporcionado, por lo que no se pueden reproducir en tabla. No se han publicado resultados numericos de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial. Como referencia orientativa, los 56.823.261.843 parametros en safetensors ocupan aproximadamente 113,7 GB en precision de 16 bits; la cuantizacion a 8 bits o 4 bits reduciria el requisito, pero no se han publicado configuraciones oficiales.
- GPU recomendadas: no disponible. Por el volumen de pesos, se requiere al menos una GPU con 80 GB de VRAM (A100, H100) en precision completa, o varias GPU en paralelo.
- Cabe en consumer GPU: no disponible; con el tamano actual de pesos no es viable en GPUs de consumo sin cuantizacion agresiva, y no se documenta soporte para ello.
- Opciones de despliegue: Hugging Face Transformers, vLLM, SGLang y TokenSpeed, segun la model card. No se menciona llama.cpp ni Ollama.
- Latencia y throughput estimados: no disponibles. La model card afirma mejoras de velocidad gracias al modulo MTP actualizado y a la arquitectura de atencion hibrida, pero sin cifras concretas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen4-35B-A3B | 35B totales / 3B activos (+20B n-gram, +2B MTP) | 1.048.576 | Apache 2.0 | Hugging Face, Qwen Cloud |
| Qwen4-Max | no disponible | no disponible | no disponible | Qwen Cloud (mencionado en la model card) |
| Qwen3.8-Flash-Next | no disponible | no disponible | no disponible | mencionado en la model card |

No se dispone de datos de rendimiento comparativos entre estos modelos en la informacion proporcionada. No se identifican alternativas externas comparables con datos verificables en la informacion disponible.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Riesgo de alucinacion: inherente a los modelos de lenguaje; no se documentan mitigaciones especificas en la model card.
- Limitaciones de contexto o idioma: el contexto nativo es de 1.048.576 tokens, pero no se detalla el rendimiento mas alla de esa ventana ni la lista de idiomas soportados.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene revisar los terminos de la API oficial de Qwen Cloud si se usa el servicio gestionado.
- Caveats para produccion: el repositorio no registra descargas ni validacion de la comunidad; la model card no detalla el dataset de entrenamiento ni el proceso de alineacion; la cuantizacion y el despliegue en hardware de consumo no estan documentados; los resultados de benchmarks solo se presentan como imagen sin valores numericos en el texto.

## Enlaces

- Hugging Face: https://huggingface.co/Dvtt/Qwen4-35B-A3B
- Qwen Cloud (servicio oficial): https://www.qwencloud.com
- Qwen4-35B-A3B en Qwen Cloud: https://www.qwencloud.com/models/qwen4-35b-a3b
- Blog de Qwen4-Max: https://qwen.ai/blog?id=qwen4-max
- SGLang: https://www.sglang.io/
- Cookbook de SGLang para Qwen4-35B-A3B: https://docs.sglang.io/cookb
- Artificial Analysis: https://artificialanalysis.ai/
- Leaderboard APEX-Agents de Mercor: https://www.mercor.com/apex/apex-agents-leaderboard/
