# 987w7ywt78w87/Qwen4-35B-A3B

## Resumen

Qwen4-35B-A3B es un modelo de lenguaje causal multimodal (texto e imagen) publicado bajo el ID `987w7ywt78w87/Qwen4-35B-A3B` en Hugging Face, atribuido a la familia Qwen4 y distribuido con licencia Apache 2.0. Segun los datos de safetensors, el checkpoint contiene 56.823.261.843 parametros reales, aunque la model card describe la parte de lenguaje como un modelo MoE de 35B con 3B activados, mas 20B de embeddings n-gram y 2B de MTP. El repositorio ocupa 113,7 GB y esta pensado para despliegue con transformers, vLLM, SGLang y TokenSpeed.

La arquitectura combina atencion lineal (Gated DeltaNet) con atencion dispersa (Qwen Sparse Attention), embeddings n-gram de hasta 10 millones de entradas y un decoder MoE de 256 expertos con 8 enrutados y 1 compartido activos por token. El contexto nativo declarado es de 1.048.576 tokens, lo que lo posiciona en la categoria de modelos de contexto largo orientados a agentes de horizonte extenso y flujos de trabajo profesionales.

Su relevancia actual radica en la combinacion de esparsidad agresiva (3B activos sobre 35B), contexto de un millon de tokens y soporte de vision, lo que permite inferencia local y autoalojada con costes de cache reducidos. No obstante, la ficha se basa exclusivamente en la model card y los metadatos del repositorio: no hay descargas ni likes, y no se han podido verificar pesos, entrenamiento ni resultados de benchmarks de forma independiente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal con vision encoder; hibrido de atencion lineal (Gated DeltaNet) y atencion dispersa (Qwen Sparse Attention), MoE y embeddings n-gram |
| Parametros totales | 56.823.261.843 (safetensors); la model card describe 35B de lenguaje + 20B de embeddings n-gram + 2B de MTP |
| Parametros activos | 3B (8 expertos enrutados + 1 compartido por token) |
| Longitud de contexto | 1.048.576 tokens nativos |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers) |

## Arquitectura y entrenamiento

El modelo sigue un layout de 40 capas organizado como 10 bloques de la forma 3 × (Gated DeltaNet → MoE) seguido de 1 × (Qwen Sparse Attention → MoE). La atencion lineal Gated DeltaNet usa 32 cabezas para V y 16 para QK con dimension 128; la atencion dispersa emplea 16 cabezas de query y 2 de KV con dimension 256, RoPE de 64 dimensiones y un indexador MQA con 4 cabezas de query y 1 cabeza de clave compartida, con un presupuesto de 512 bloques o 2048 tokens. La capa MoE tiene 256 expertos con dimension intermedia 512, activando 8 enrutados mas 1 compartido. Incorpora ademas un residual con puerta de 4 ramas y rango de cuello de botella 256, embeddings n-gram de bigramas y trigramas en la capa 2 (10 millones de entradas) y una capa MTP entrenada con multiples pasos.

La model card indica que el modelo ha pasado por preentrenamiento y postentrenamiento, pero no detalla el volumen de tokens, la composicion del dataset ni si se aplicaron RLHF, DPO u otras tecnicas de alineacion. Las innovaciones declaradas son la ventana nativa de 1.048.576 tokens con cache reducida, los embeddings n-gram para mejorar calidad sin coste adicional de computo o memoria, y una mejora de eficiencia de tokens con modos de razonamiento mas concisos. La dimension oculta es 2048, el vocabulario esta acolchado a 248.320 entradas y la salida LM usa el mismo tamano.

## Capacidades

- Generacion de texto y razonamiento multietapa con modos de esfuerzo de razonamiento diferenciados.
- Procesamiento de imagen y texto (pipeline `image-text-to-text`), con encoder de vision integrado.
- Codigo y desarrollo de software, incluidos entregables visuales y creativos como frontend, modelado 3D y desarrollo de juegos con herramientas profesionales.
- Capacidades agenticas de horizonte largo: la model card enfatiza tareas sostenidas y flujos de trabajo profesionales.
- Soporte de tool calling y function calling a traves de la API oficial de Qwen Cloud; en local depende del framework de servicio.
- Razonamiento multi-paso y uso de herramientas en pipelines de agentes.
- Capacidades multilingues: no detalladas en la informacion disponible.
- Etiquetas think para modos de razonamiento, segun la model card.
- Compatibilidad con transformers, vLLM, SGLang y TokenSpeed.

## Casos de uso

- Agentes de codigo en produccion: con 1.048.576 tokens de contexto y soporte de tool calling, puede mantener el estado de un repositorio completo y ejecutar ciclos de edicion, test y correccion dentro de un pipeline de CI/CD.
- Asistentes de desarrollo frontend y 3D: la model card menciona explicitamente frontend, modelado 3D y desarrollo de juegos con software profesional, por lo que encaja en la generacion de entregables visuales a partir de imagenes de referencia.
- Analisis de documentos extensos con vision: al combinar encoder de vision y contexto de un millon de tokens, puede procesar informes, planos o capturas junto con texto largo en una sola pasada.
- Automatizacion de flujos de trabajo profesionales: el benchmark Work360 de la propia model card apunta a tareas industriales y profesionales sostenidas, adecuadas para agentes que operan durante muchas interacciones.
- Atencion al cliente multi-turno: el contexto largo y la eficiencia de cache permiten conversaciones con historial extenso y recuperacion de documentos sin truncar.
- Inferencia autoalojada en local: con 3B parametros activos y soporte de vLLM, SGLang y TokenSpeed, es viable en entornos con GPU unica para prototipado y despliegues de baja concurrencia.
- Generacion de codigo asistida por imagen: a partir de mockups o diagramas, el modelo puede producir componentes de interfaz, lo que resulta util en equipos de diseno e ingenieria.

## Benchmarks y rendimiento

La model card incluye una imagen de resultados y cita fuentes externas (Artificial Analysis, Mercor, Work360 y ChartoGraphy), pero no proporciona cifras numericas en texto. No se han publicado resultados de benchmarks verificables en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial. Como referencia de orden de magnitud, el repositorio pesa 113,7 GB en safetensors, por lo que la carga en precision original requiere del orden de 114 GB o mas de memoria; la cuantizacion reduciria esta cifra, pero no se documentan formatos soportados.
- GPU recomendadas: no especificadas. Por tamano, un despliegue en precision original requiere GPUs de 80 GB o multiples GPUs (A100, H100, H200); con cuantizacion podria caber en una RTX 4090 o similar, aunque no hay confirmacion.
- Cabe en consumer GPU: no confirmado; depende de la cuantizacion, no documentada.
- Opciones de despliegue: transformers, vLLM, SGLang y TokenSpeed, segun la model card. Tambien se ofrece via Qwen Cloud.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B | 56,8B reales (35B lenguaje + 20B n-gram + 2B MTP) | 3B | 1.048.576 | Apache 2.0 | Hugging Face (0 descargas) |
| Qwen4-Max | no disponible | no disponible | no disponible | no disponible | API / blog |
| Qwen3.8-Flash-Next | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos verificables de otros modelos comparables de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- El repositorio no registra descargas ni likes y fue creado el 6 de diciembre de 2026; no hay evidencia independiente de que los pesos correspondan a la arquitectura descrita.
- No se detallan sesgos conocidos, composicion del dataset ni procesos de alineacion, lo que impide evaluar riesgos de sesgo y de alucinacion.
- Los idiomas soportados no estan documentados; el rendimiento fuera del ingles o del chino es desconocido.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar la procedencia de los pesos antes de desplegar en produccion.
- El contexto de un millon de tokens es una cifra declarada; no hay mediciones publicas de degradacion en contextos muy largos.
- Los benchmarks solo se presentan como imagen y con fuentes externas; no hay cifras verificables en texto.
- La inferencia en precision original exige una infraestructura de gran memoria; la cuantizacion no esta documentada.
- El modelo se distribuye como pesos para transformers; el soporte en vLLM, SGLang y TokenSpeed requiere versiones recientes no especificadas.

## Enlaces

- Hugging Face: https://huggingface.co/987w7ywt78w87/Qwen4-35B-A3B
- Qwen Cloud (modelo): https://www.qwencloud.com/models/qwen4-35b-a3b
- Blog Qwen4-Max: https://qwen.ai/blog?id=qwen4-max
- SGLang: https://www.sglang.io/
- Cookbook SGLang Qwen4-35B-A3B: https://docs.sglang.io/cookbook/autoregressive/Qwen/Qwen4-35B-A3B
- vLLM: https://vllm.ai/
- Artificial Analysis: https://artificialanalysis.ai/
- Leaderboard APEX-Agents (Mercor): https://www.mercor.com/apex/apex-agents-leaderboard/
