# eyes-ml/qwen4-35b-a3b-fp8

## Resumen

Qwen4-35B-A3B-FP8 es la version cuantizada en FP8 del modelo base Qwen4-35B-A3B, publicada en Hugging Face por el usuario eyes-ml bajo la misma licencia del modelo original (Apache 2.0). Se trata de un modelo de lenguaje causal multimodal (texto e imagen) con arquitectura MoE dispersa: 35.000 millones de parametros totales, de los cuales solo 3.000 millones se activan por token, a lo que se suman una tabla de n-gram embeddings de 20.000 millones de parametros y un modulo MTP (Multi-Token Prediction) de 2.000 millones. Integra un codificador visual y una ventana de contexto nativa de 1.048.576 tokens.

El modelo pertenece a la familia Qwen4 de Alibaba, presentada como una generacion orientada a la eficiencia en inferencia y a tareas agenticas de largo horizonte. Su innovacion principal reside en la combinacion de atencion lineal (Gated DeltaNet) con atencion dispersa (Qwen Sparse Attention), lo que reduce la huella de cache KV y acelera la generacion en secuencias muy largas. La variante FP8 publicada por eyes-ml esta pensada para despliegue en transformers, vLLM, SGLang o TokenSpeed, de modo que los usuarios pueden evaluar el modelo en infraestructura propia con un coste de memoria inferior al de los pesos de precision completa.

Esta ficha documenta la version cuantizada de eyes-ml, cuyos metadatos declaran 56.823.261.843 parametros almacenados y un tamano de repositorio de 60,2 GB. La model card procura tambien la informacion tecnica del modelo base, que se emplea aqui como referencia arquitectonica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido: Gated DeltaNet (atencion lineal) + Qwen Sparse Attention + MoE + n-gram embeddings; incluye codificador visual |
| Parametros totales | 35B en el LM (mas 20B de n-gram embeddings y 2B de MTP); 56,82B almacenados en el checkpoint cuantizado segun metadatos del Hub |
| Parametros activos | 3B (8 expertos enrutados + 1 compartido por token, entre 256 expertos) |
| Longitud de contexto | 1.048.576 tokens (nativa) |
| Tipos de cuantizacion | FP8 en pesos y configuracion (checkpoint cuantizado); formas de cuantizacion adicionales no disponibles |
| Idiomas soportados | No disponible (no declarados en los metadatos) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (compatible con transformers, vLLM, SGLang y TokenSpeed) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Qwen4, descrita por el autor como un hibrido de atencion lineal y atencion dispersa. El bloque del LM consta de 40 capas con el esquema 10 × (3 × (Gated DeltaNet → MoE) → 1 × (Qwen Sparse Attention → MoE)). Gated DeltaNet usa 32 cabezas lineales para V y 16 para QK, con dimension de cabeza 128. Qwen Sparse Attention emplea 16 cabezas Q y 2 KV, dimension de cabeza 256, RoPE de dimension 64 y un indexador MQA (4 cabezas de consulta, 1 clave compartida, dimension 128) con un presupuesto de 512 bloques o 2048 tokens. La dimension oculta es 2048 y el embedding de tokens tiene 248.320 entradas. El bloque MoE contiene 256 expertos con dimension intermedia 512, activando 8 enrutados y 1 compartido. Se anade un Gated Residual de 4 ramas y rango de cuello de botella 256, y una tabla de n-gram embeddings de 10 millones de entradas para bigramas y trigramas en la capa 2.

El modulo MTP consta de 1 capa entrenada con multiples pasos para acelerar la generacion; segun la model card, se actualizo el 7 de diciembre de 2026 sin modificar los pesos principales. El modelo base se sometio a preentrenamiento y postentrenamiento, si bien la model card no detalla el numero de tokens de entrenamiento, la composicion del dataset ni tecnicas de alineacion como RLHF o DPO. La version FP8 conserva las capacidades de la arquitectura original, con el objetivo de reducir el coste de memoria y acelerar la inferencia sin cambios apreciables en la calidad, segun el propio autor.

## Capacidades

- Generacion de texto multimodal texto-imagen (pipeline `image-text-to-text`) con codificador visual integrado.
- Razonamiento de largo horizonte para tareas agenticas, con ventana nativa de 1.048.576 tokens.
- Generacion de codigo, incluidos desarrollos frontend, modelado 3D y desarrollo de videojuegos con software y herramientas profesionales, segun la model card.
- Tool calling y function calling para integracion en agentes y pipelines de automatizacion.
- Multi-turno y conversaciones con contexto extenso, facilitado por el bajo coste de la cache KV del hibrido lineal-disperso.
- Prediccion multi-token (MTP) para acelerar la generacion.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Modo thinking con niveles de esfuerzo diferenciados, segun la descripcion de Qwen4.

## Casos de uso

- Atencion al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con historicos muy extensos gracias a su contexto nativo de 1.048.576 tokens, lo que permite conservar todo el hilo de interacciones sin truncado ni resumen.
- Agentes de larga duracion con tool calling: su arquitectura de atencion lineal y dispersa reduce el coste de cada paso, lo que lo hace adecuado para agentes que ejecutan cientos de llamadas a herramientas en tareas de automatizacion de oficina o investigacion web.
- Revision de documentos e imagenes: al incorporar codificador visual y 1M de contexto, es adecuado para analizar informes extensos con graficos y tablas, o para extraer informacion de capturas y diagramas.
- Desarrollo frontend y prototipado: la model card destaca capacidad de codigo para frontend y herramientas creativas, por lo que puede integrarse en pipelines de generacion de interfaz, revision de codigo o creacion asistida de videojuegos.
- Analisis de codigo en repositorios grandes: la ventana de 1M tokens permite cargar archivos y segmentos relevantes de un proyecto y razonar sobre dependencias o refactorizaciones en una sola pasada.
- Automatizacion de procesos con documentos largos: integrable en flujos que requieren leer contratos, normativas o logs extensos y devolver resumenes estructurados o extracciones.
- Servicio de inferencia en produccion con FP8: el checkpoint cuantizado puede desplegarse en vLLM o SGLang con menor huella de memoria, ideal para entornos donde la VRAM es limitada respecto al modelo en BF16.

## Benchmarks y rendimiento

La model card incluye una imagen con resultados de benchmarks del modelo base (Qwen4-35B-A3B) que cita fuentes como Artificial Analysis, el leaderboard de Mercor para APEX-Agents y benchmarks propios (Work360, ChartoGraphy), pero no ofrece cifras en texto en la informacion proporcionada. La version FP8 no compara sus resultados con el modelo base.

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el repositorio ocupa 60,2 GB, por lo que se necesita aproximadamente esa cantidad de VRAM para cargar los pesos FP8 completos; el modelo base en BF16 de 35B parametros activos (mas n-gram y MTP) requeriria varias veces ese tamano.
- GPU recomendadas: H100 o A100 de 80 GB son las opciones mas seguras para cargar el checkpoint FP8 completo; MULTI-GPU con tensor parallelism si el modelo excede una GPU.
- GPU consumer: no cabe en una RTX 4090 de 24 GB a un precision razonable si se desea el checkpoint FP8 completo; puede requerir descarga parcial o cuantizaciones adicionales no disponibles. Cabe en configuraciones consumer con 64-80 GB VRAM solo mediante offloading o cuantizaciones mas agresivas.
- Despliegue: vLLM, SGLang y TokenSpeed son los motores recomendados por el autor para produccion; transformers para integracion directa; GGUF/llama.cpp no esta documentado para esta variante.
- Latencia y throughput: no disponible. El autor indica que estos varian significativamente entre frameworks y recomienda usar las versiones mas recientes.

## Comparativa con modelos similares

| Modelo | Parametros (totales/activos) | Contexto nativo | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-FP8 (eyes-ml) | 35B / 3B (+20B n-gram +2B MTP) | 1.048.576 | FP8 | Apache 2.0 | Hugging Face, endpoints compatibles |
| Qwen4-35B-A3B (base) | 35B / 3B | 1.048.576 | BF16 | Apache 2.0 | Qwen, API via Qwen Cloud |
| Qwen4-Max | No disponible | No disponible | No disponible | No disponible | Qwen.ai |

No se han identificado otros modelos comparables en la informacion disponible mas alla de la propia familia Qwen4.

## Limitaciones y advertencias

- Sesgos: no se documentan sesgos especificos del modelo en la informacion proporcionada; debe evaluarse en aplicaciones sensibles.
- Riesgo de alucinacion: los LLM de gran contexto presentan riesgo de alucinacion, especialmente en tareas agenticas largas y con contextos de 1M tokens.
- Idiomas: no se declara el listado de idiomas soportados, por lo que no hay garantia de calidad en castellano u otros idiomas.
- Licencia Apache 2.0: permite uso comercial y modificacion, pero debe revisarse el cumplimiento de atribucion y distribucion del modelo base.
- El checkpoint FP8 puede presentar pequenas perdidas de calidad frente al modelo BF16; el autor no cuantifica esta diferencia.
- El repositorio no tiene descargas ni likes (0/0), por lo que no hay evidencia comunitaria de validacion.
- El modulo MTP se actualizo en diciembre de 2026; asegurate de usar la version mas reciente de vLLM/SGLang/TokenSpeed para compatibilidad.
- El despliegue exige recursos elevados (60 GB de checkpoint) y la mayoria de configuraciones consumer no pueden cargarlo completo.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/eyes-ml/qwen4-35b-a3b-fp8
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Blog Qwen4-Max: https://qwen.ai/blog?id=qwen4-max
- Qwen Cloud: https://www.qwencloud.com
- Ficha Qwen4-35B-A3B en Qwen Cloud: https://www.qwencloud.com/models/qwen4-35b-a3b
- SGLang: https://www.sglang.io/
- Artificial Analysis: https://artificialanalysis.ai/
- Leaderboard APEX-Agents (Mercor): https://www.mercor.com/apex/apex-agents-leaderboard/
