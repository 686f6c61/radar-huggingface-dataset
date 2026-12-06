# 69ahmed69/Qwen4-35B-A3B

## Resumen

Qwen4-35B-A3B es un modelo de lenguaje causal multimodal (texto e imagen) publicado por el usuario 69ahmed69 en Hugging Face bajo licencia Apache 2.0. Segun la model card, se trata de un modelo de la familia Qwen4 de Alibaba, con arquitectura de mezcla de expertos (MoE) dispersa: 35.000 millones de parametros en el modelo de lenguaje, de los cuales solo 3.000 millones se activan por token, mas 20.000 millones de parametros en embeddings de n-gramas y 2.000 millones en un modulo MTP (multi-token prediction). El repositorio declara 56.823.261.843 parametros totales en safetensors y un tamano de 113,7 GB.

La arquitectura combina atencion lineal (Gated DeltaNet) con atencion dispersa propietaria (Qwen Sparse Attention) en un patron hibrido de 40 capas, lo que permite una ventana de contexto nativa de 1.048.576 tokens con una huella de cache notablemente reducida. Incluye un codificador de vision, lo que lo habilita para tareas image-text-to-text, y esta orientado a cargas de trabajo agente de largo horizonte: coding, flujos de trabajo profesionales y generacion de entregables visuales.

El modelo es relevante por su relacion entre capacidad y coste de inferencia: al activar solo 3B de 35B, puede desplegarse en hardware mas modesto que un denso equivalente, manteniendo un contexto de un millon de tokens. No obstante, la ficha se basa unicamente en la informacion disponible en el repositorio; no hay descargas ni validacion independiente, y los benchmarks publicados son imagenes sin cifras textuales verificables.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal hibrido con atencion lineal (Gated DeltaNet) y atencion dispersa (Qwen Sparse Attention), MoE, MTP y embeddings de n-gramas |
| Parametros totales | 56.823.261.843 (safetensors); 35B en el LM + 20B en embeddings de n-gramas + 2B en MTP |
| Parametros activos | 3B (8 expertos enrutados + 1 compartido de 256) |
| Longitud de contexto | 1.048.576 tokens nativos |
| Tipos de cuantizacion | no disponible (la model card no detalla formatos cuantizados) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (compatible con Transformers, vLLM, SGLang, TokenSpeed) |

## Arquitectura y entrenamiento

El modelo sigue un layout hibrido de 40 capas organizado como 10 bloques de la forma 3 × (Gated DeltaNet → MoE) seguido de 1 × (Qwen Sparse Attention → MoE). La Gated DeltaNet emplea 32 cabezas de atencion lineal para V y 16 para QK, con dimension de cabeza 128. La Qwen Sparse Attention usa 16 cabezas para Q y 2 para KV, dimension de cabeza 256, RoPE de dimension 64 y un indexador MQA con 4 cabezas de query y 1 cabeza de clave compartida; el presupuesto de atencion dispersa es de 512 bloques o 2048 tokens. La dimension oculta es 2048 y el embedding de tokens es de 248.320 (con padding).

La capa MoE cuenta con 256 expertos, de los cuales se activan 8 enrutados mas 1 compartido, con dimension intermedia de experto 512. Incorpora un residual con puerta de 4 ramas y rango de cuello de botella 256, ademas de un embedding de n-gramas de 10 millones de entradas (bigramas y trigramas en la capa 2) que mejora la calidad sin coste adicional de computo ni memoria de acelerador. El modulo MTP consta de 1 capa entrenada con multiples pasos. La model card indica que el modelo ha pasado por preentrenamiento y postentrenamiento, pero no detalla el numero de tokens, la composicion del dataset ni si se aplicaron RLHF o DPO.

## Capacidades

- Generacion de texto y razonamiento de largo horizonte, con niveles de esfuerzo de pensamiento (thinking) claramente separados segun la model card.
- Comprension de imagenes y generacion de texto a partir de ellas (pipeline image-text-to-text con codificador de vision).
- Programacion, incluido desarrollo frontend, modelado 3D y desarrollo de videojuegos con herramientas profesionales.
- Capacidades agente multi-paso y ejecucion sostenida de tareas profesionales (benchmarks Terminal Bench, APEX-Agents, Work360).
- Eficiencia de tokens mejorada: menos rondas de interaccion y pensamiento mas conciso en todos los niveles de esfuerzo.
- Compatibilidad con motores de servicio de produccion (vLLM, SGLang, TokenSpeed) y con la API gestionada Qwen Cloud bajo el nombre `qwen4-35b-a3b`.
- Soporte de tool calling y function calling: no confirmado explicitamente en la informacion disponible, aunque la orientacion agente y la mencion a herramientas integradas en la API lo sugieren.
- Capacidades multilingues: no disponible.

## Casos de uso

- Agentes de coding de largo horizonte: el modelo puede mantener sesiones de desarrollo con contexto de hasta 1M tokens, recordando el estado del repositorio y las decisiones previas, lo que lo hace adecuado para tareas de refactorizacion o migracion que requieren coherencia sostenida.
- Generacion de frontend y entregables creativos: a partir de una descripcion o una captura de imagen, el codificador de vision permite generar maquetas HTML/CSS o componentes de interfaz, aprovechando su entrenamiento especifico en desarrollo frontend.
- Automatizacion de flujos de trabajo profesionales: con benchmarks propios como Work360, esta disenado para tareas de conocimiento administrativo y ofimatico, como resumen de documentos largos, extraccion de datos y redaccion de informes.
- Analisis de documentos extensos con imagenes: gracias al contexto de 1M tokens y al soporte de vision, puede procesar manuales, contratos o informes escaneados junto con su texto en una sola pasada.
- Despliegue self-hosted en hardware limitado: al activar solo 3B de parametros, es viable servirlo con vLLM o SGLang en GPUs de gama alta consumer o profesional, reduciendo costes frente a modelos densos de tamano comparable.
- Modelado 3D y desarrollo de videojuegos asistido: la model card menciona mejoras en el uso de software profesional y herramientas, lo que permite integrarlo en pipelines de generacion de assets o scripting dentro de motores.
- Asistente de investigacion multimodal: puede combinar lectura de papers con figuras y tablas para responder preguntas tecnicas, apoyandose en la ventana de contexto para mantener varios documentos simultaneamente.

## Benchmarks y rendimiento

La model card incluye una imagen con resultados de benchmarks (Terminal Bench 4.1, FrontierCode-AA 2.0, AA-Briefcase v1.1, AutomationBench-AA, APEX-Agents v1.1, Work360 y ChartoGraphy), pero no proporciona las cifras en texto. No es posible extraer valores numericos verificables de la informacion disponible.

No se han publicado resultados de benchmarks en formato textual en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio pesa 113,7 GB en safetensors (probablemente en BF16/FP16). En cuantizacion de 8 bits se estimarian unos 57 GB; en 4 bits, unos 29 GB. Estas cifras son estimaciones a partir del tamano del repo, no datos oficiales.
- GPU recomendadas: para BF16 completo, multiples A100 80GB o H100 80GB (no cabe en una sola GPU de 80 GB). Para cuantizacion 4 bits, una RTX 4090 de 24 GB podria ser insuficiente por el contexto y los embeddings de n-gramas; se recomienda al menos 32-48 GB (A6000, L40S, A100 40GB).
- Cabe en consumer GPU: solo con cuantizacion agresiva y contextos reducidos; el embedding de n-gramas de 10M entradas anade memoria adicional no trivial.
- Opciones de despliegue: vLLM, SGLang, TokenSpeed y Transformers. La model card recomienda SGLang, vLLM y TokenSpeed para produccion y alta concurrencia.
- Latencia y throughput: no disponibles. La model card afirma ganancias de eficiencia por la atencion lineal y la cache reducida, pero sin cifras.

## Comparativa con modelos similares

| Modelo | Parametros totales / activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen4-35B-A3B | 56,8B / 3B | 1.048.576 | Apache 2.0 | Hugging Face (repo de comunidad) |
| Qwen4-Max | no disponible | no disponible | no disponible | API / blog oficial |
| Qwen3.8-Flash-Next | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento comparables entre estos modelos en la informacion proporcionada. La model card menciona Qwen4-Max como el modelo insignia de la serie y Qwen3.8-Flash-Next como predecesor de la arquitectura Qwen4, pero no ofrece especificaciones detalladas de ninguno de los dos.

## Limitaciones y advertencias

- El repositorio pertenece al usuario 69ahmed69, no a una organizacion oficial de Qwen; no hay verificacion de que los pesos correspondan a un modelo oficial ni de que la model card sea autentica.
- Cero descargas y cero likes en el momento de la consulta: no existe validacion independiente de la comunidad.
- Los benchmarks se presentan solo como imagen, sin cifras textuales ni metodologia reproducible.
- No se especifican los idiomas soportados, lo que impide garantizar calidad en castellano u otros idiomas.
- No se detalla la composicion del dataset de entrenamiento ni si hubo RLHF/DPO, lo que limita la evaluacion de sesgos y alineacion.
- Riesgo de alucinacion no cuantificado; como todo modelo generativo, puede producir contenido plausible pero falso, especialmente en tareas de codigo y datos factuales.
- El contexto de 1M tokens puede degradar la calidad en los extremos de la ventana; no hay datos publicados sobre atencion efectiva a larga distancia.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar la procedencia de los pesos antes de desplegarlos en produccion.
- El gran tamano del repositorio (113,7 GB) y los embeddings de n-gramas complican el despliegue en entornos con memoria limitada.

## Enlaces

- Hugging Face: https://huggingface.co/69ahmed69/Qwen4-35B-A3B
- Blog Qwen4-Max: https://qwen.ai/blog?id=qwen4-max
- Qwen Cloud (modelo qwen4-35b-a3b): https://www.qwencloud.com/models/qwen4-35b-a3b
- Qwen Cloud: https://www.qwencloud.com
- SGLang: https://www.sglang.io/
- Cookbook SGLang Qwen4-35B-A3B: https://docs.sglang.io/cookbook/autoregressive/Qwen/Qwen4-35B-A3B
- vLLM: https://vllm.ai/
- Artificial Analysis: https://artificialanalysis.ai/
- Leaderboard APEX-Agents (Mercor): https://www.mercor.com/apex/apex-agents-leaderboard/
