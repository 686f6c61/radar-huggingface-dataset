# kam3ikaze/Qwen4-35B-A3B

## Resumen

Qwen4-35B-A3B es un modelo de lenguaje causal multimodal (texto e imagen) publicado en Hugging Face bajo el identificador `kam3ikaze/Qwen4-35B-A3B`, que reproduce la arquitectura y nomenclatura de la familia Qwen4 de Alibaba. Se trata de un modelo Mixture of Experts (MoE) disperso: de los 35B de parametros del modelo de lenguaje solo se activan 3B por token, a los que se suman 20B de embeddings n-gram y 2B de un modulo MTP (multi-token prediction). El checkpoint real en safetensors ocupa 113,7 GB y contiene 56.823.261.843 parametros totales, coherente con la suma de las tres partes.

El modelo esta disenado para inferencia eficiente en secuencias largas: combina atencion lineal (Gated DeltaNet) con atencion dispersa (Qwen Sparse Attention) para ofrecer una ventana de contexto nativa de 1.048.576 tokens con una huella de cache muy reducida. Su enfoque declarado son las tareas agenticas de horizonte largo, la generacion de codigo y los entregables visuales (frontend, modelado 3D, desarrollo de videojuegos), ademas de la comprension de imagenes mediante un codificador visual.

La relevancia del checkpoint es doble: por un lado, expone una arquitectura de nueva generacion (hibrida lineal-dispersa con MoE de 256 expertos) en formato Transformers y compatible con vLLM, SGLang y TokenSpeed; por otro, el repositorio tiene 0 descargas y 0 likes, esta alojado en una cuenta de terceros (`kam3ikaze`) y no consta verificacion oficial, por lo que debe tratarse como una reproduccion no auditada de los pesos Qwen4 y no como un artefacto oficial de Alibaba.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal hibrido: Gated DeltaNet (atencion lineal) + Qwen Sparse Attention + MoE, con codificador visual y modulo MTP |
| Parametros totales | 56.823.261.843 (35B LM + 20B embeddings n-gram + 2B MTP) |
| Parametros activos | 3B por token (8 expertos enrutados + 1 compartido de 256) |
| Longitud de contexto | 1.048.576 tokens nativos |
| Tipos de cuantizacion | No disponible en la informacion proporcionada (pesos en safetensors; compatible con cuantizacion via vLLM/SGLang) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato Transformers) |

## Arquitectura y entrenamiento

El modelo sigue un layout de 40 capas organizado en bloques de 10 x (3 x (Gated DeltaNet -> MoE) -> 1 x (Qwen Sparse Attention -> MoE)). La dimension oculta es 2048. Gated DeltaNet usa 32 cabezas de atencion lineal para V y 16 para QK, con dimension de cabeza 128. Qwen Sparse Attention emplea 16 cabezas para Q y 2 para KV, dimension de cabeza 256, RoPE de dimension 64 y un indexador MQA con 4 cabezas de query y 1 cabeza de clave compartida; el presupuesto de atencion dispersa es de 512 bloques o 2048 tokens. El MoE cuenta con 256 expertos, de los que se activan 8 enrutados mas 1 compartido, con dimension intermedia de 512. Incorpora ademas un residual con puerta de 4 ramas y rango de cuello de botella 256, y un unico layer MTP entrenado con multiples pasos.

La innovacion principal es la combinacion de atencion lineal y dispersa, que reduce drasticamente el coste de cache KV en contextos de un millon de tokens, junto con embeddings n-gram (10 millones de bigramas/trigramas en la capa 2) que mejoran la calidad sin coste adicional de computo ni memoria de acelerador. El vocabulario de tokens es de 248.320 entradas (con padding). La model card indica que el modelo ha pasado por preentrenamiento y postentrenamiento, pero no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron RLHF o DPO; esos datos no estan disponibles.

## Capacidades

- Generacion de texto y razonamiento en contextos de hasta 1.048.576 tokens.
- Comprension de imagenes mediante codificador visual (pipeline `image-text-to-text`).
- Generacion de codigo, con enfasis declarado en frontend, modelado 3D y desarrollo de videojuegos con herramientas profesionales.
- Capacidades agenticas de horizonte largo: ejecucion sostenida de tareas multi-paso y uso de herramientas.
- Modo de razonamiento con niveles de esfuerzo (effort levels) diferenciados y thinking mas conciso por nivel.
- Prediccion multi-token (MTP) para decodificacion especulativa y mayor throughput.
- Compatibilidad con tool calling y function calling a traves de los frameworks de servicio (vLLM, SGLang, TokenSpeed) y de la API Qwen Cloud.
- Capacidades multilingues: no detalladas en la informacion disponible.

## Casos de uso

- Analisis de repositorios completos: con un millon de tokens de contexto, el modelo puede ingerir un monorepo entero y responder preguntas de arquitectura o localizar dependencias cruzadas sin trocear el codigo.
- Agentes de automatizacion de oficina: ejecucion de flujos multi-paso (leer correo, consultar CRM, redactar respuesta) gracias a tool calling y a la ventana de contexto extendida, que mantiene el estado de la tarea entre pasos.
- Generacion de interfaces frontend: a partir de una captura o un mockup de imagen, el modelo produce componentes HTML/CSS/JS y puede iterar sobre el resultado con el codificador visual.
- Asistencia en modelado 3D y game dev: generacion de scripts para herramientas profesionales y explicaciones de pipelines de assets, un nicho que la model card destaca explicitamente.
- Procesamiento de documentos largos con imagen: facturas, contratos escaneados o informes con graficos, combinando OCR implicito (vision) y razonamiento sobre el texto completo.
- Despliegue self-hosted de bajo coste por token: con solo 3B de parametros activos, es viable servirlo en una unica GPU para cargas de inference con muchos usuarios concurrentes, usando vLLM o SGLang.
- Evaluacion de codigo en CI/CD: integracion como revisor automatico de pull requests que analiza el diff junto con el contexto del repositorio.

## Benchmarks y rendimiento

La model card incluye una imagen con resultados (`score.png`) y cita fuentes externas (Artificial Analysis, leaderboard de Mercor, benchmarks propios Work360 y ChartoGraphy, Terminal Bench 4.1, FrontierCode-AA 2.0, AA-Briefcase v1.1, AutomationBench-AA, APEX-Agents v1.1), pero no proporciona los valores numericos en texto. Por tanto:

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos en safetensors ocupan 113,7 GB en precision de checkpoint; en bf16/fp16 se necesita un pool de al menos 120 GB, lo que exige multiples GPU o una GPU de 141 GB (H200) o 192 GB (B200). Con cuantizacion a 8 bits el peso baja a unos 57 GB y a 4 bits a unos 29 GB, aunque estas cifras son estimaciones y no constan en la model card.
- GPU recomendadas: H200 o B200 para bf16 en una sola tarjeta; 2 x H100 80 GB o 4 x A100 80 GB para despliegues multi-GPU; A100 40 GB solo con cuantizacion agresiva.
- Consumer GPU: no cabe en RTX 4090 (24 GB) ni en RTX 3090 en bf16; requeriria cuantizacion a 4 bits y offload, con rendimiento degradado. El bajo numero de parametros activos (3B) reduce el coste de computo, pero no el de memoria, que viene dominado por los 20B de embeddings n-gram.
- Opciones de despliegue: vLLM, SGLang y TokenSpeed son los motores recomendados por la model card; Transformers para uso basico. No se menciona soporte de llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros totales / activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen4-35B-A3B (este checkpoint) | 56,8B / 3B | 1.048.576 | Apache 2.0 | Hugging Face, cuenta de terceros, 0 descargas |
| Qwen3-30B-A3B (generacion anterior) | ~30B / 3B | 262.144 (tipico) | Apache 2.0 | Hugging Face, oficial |
| Mixtral 8x7B | 46,7B / 12,9B | 32.768 | Apache 2.0 | Hugging Face, oficial |

La comparacion con Qwen3-30B-A3B y Mixtral 8x7B se ofrece como referencia de categoria (MoE disperso de tamano medio); los datos de rendimiento de este checkpoint no estan disponibles para contrastar. Frente a ambos, la ventaja declarada es la ventana de contexto de un millon de tokens y la atencion hibrida lineal-dispersa, que reduce la cache KV; la desventaja practica es que este repositorio concreto no tiene validacion de la comunidad.

## Limitaciones y advertencias

- Repositorio no oficial: alojado en la cuenta `kam3ikaze`, con 0 descargas y 0 likes, sin verificacion de Alibaba. No hay garantia de que los pesos correspondan a los originales ni de que el entrenamiento se haya completado.
- Riesgo de alucinacion: como todo modelo generativo, puede producir contenido plausible pero falso, especialmente en contextos muy largos donde la atencion dispersa prioriza solo 2048 tokens por capa.
- Idiomas: no se especifican los idiomas soportados; el rendimiento en castellano no esta documentado.
- Sesgos: no hay informacion sobre la composicion del dataset ni sobre mitigaciones de sesgo.
- Licencia Apache 2.0: permite uso comercial, pero al ser un checkpoint de terceros conviene verificar la procedencia de los pesos antes de desplegarlo en produccion.
- Coste de memoria: los 20B de embeddings n-gram encarecen el despliegue pese a los 3B activos; no es un modelo apto para hardware de consumo sin cuantizacion y offload.
- Benchmarks no verificables: los resultados solo aparecen como imagen y con fuentes externas, sin cifras en texto que permitan auditoria.

## Enlaces

- Hugging Face: https://huggingface.co/kam3ikaze/Qwen4-35B-A3B
- Blog de Qwen4-Max: https://qwen.ai/blog?id=qwen4-max
- Qwen Cloud (servicio gestionado): https://www.qwencloud.com
- Overview del modelo en Qwen Cloud: https://www.qwencloud.com/models/qwen4-35b-a3b
- SGLang: https://www.sglang.io/
- Cookbook de SGLang para Qwen4-35B-A3B: https://docs.sglang.io/cookbook/autoregressive/Qwen/Qwen4-35B-A3B
- vLLM: https://vllm.ai/
- Artificial Analysis: https://artificialanalysis.ai/
- Leaderboard APEX-Agents de Mercor: https://www.mercor.com/apex/apex-agents-leaderboard/
- Imagen de benchmarks: https://qianwen-res.oss-cn-beijing.aliyuncs.com/qwen4-35ba3b/score.png
