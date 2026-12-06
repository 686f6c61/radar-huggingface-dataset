# Jessebig/Qwen4-35B-A3B

## Resumen

Qwen4-35B-A3B es un modelo de lenguaje causal con codificador de vision publicado bajo el identificador `Jessebig/Qwen4-35B-A3B` en Hugging Face. Segun la model card, se presenta como parte de la serie abierta Qwen4, construida sobre la misma arquitectura y tecnicas de entrenamiento que el modelo insignia Qwen4-Max. La arquitectura combina atencion lineal (Gated DeltaNet) con atencion dispersa (Qwen Sparse Attention) y una capa de mezcla de expertos (MoE), lo que le permite ofrecer una ventana de contexto nativa de 1.048.576 tokens con una huella de cache reducida.

El modelo declara 35.000 millones de parametros con 3.000 millones activados por token, mas 20.000 millones adicionales en embeddings n-gram y 2.000 millones en un modulo MTP (multi-token prediction). El recuento real de parametros en los ficheros safetensors asciende a 56.823.261.843, coherente con la suma de todas las componentes. Esta orientado a tareas agente de horizonte largo, generacion de codigo, desarrollo frontend, modelado 3D y flujos de trabajo profesionales, y admite entrada de imagen y texto.

Su relevancia actual radica en la combinacion de esparsidad extrema (8 expertos enrutados de 256 mas 1 compartido), contexto de un millon de tokens y licencia Apache 2.0, lo que lo hace atractivo para despliegue autoalojado en entornos de produccion que requieren agentes con memoria extensa y bajo coste por tarea.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal con vision encoder; hibrido de Gated DeltaNet (atencion lineal) y Qwen Sparse Attention, con MoE y embeddings n-gram |
| Parametros totales | 56.823.261.843 (35B LM + 3B activos, 20B embeddings n-gram, 2B MTP) |
| Parametros activos | 3B por token (8 expertos enrutados + 1 compartido de 256) |
| Longitud de contexto | 1.048.576 tokens nativos |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers) |

## Arquitectura y entrenamiento

El modelo sigue un diseno hibrido de 40 capas organizadas en 10 bloques de la forma `3 x (Gated DeltaNet -> MoE) -> 1 x (Qwen Sparse Attention -> MoE)`. La Gated DeltaNet emplea 32 cabezas de atencion lineal para V y 16 para QK, con dimension de cabeza 128. La Qwen Sparse Attention usa 16 cabezas para Q y 2 para KV, dimension de cabeza 256, dimension de RoPE 64 y un indexador MQA con 4 cabezas de consulta y 1 cabeza de clave compartida, con un presupuesto de 512 bloques o 2048 tokens. La capa MoE cuenta con 256 expertos, de los que se activan 8 enrutados mas 1 compartido, con dimension intermedia de 512. Incorpora ademas un residual con puerta de 4 ramas y rango de cuello de botella 256, y una capa MTP entrenada con multiples pasos.

La dimension oculta es 2048, el embedding de tokens es 248320 (con padding) y el embedding n-gram alcanza 10.000.000 de bigramas y trigramas en la capa 2, lo que mejora la calidad sin coste adicional de computo ni memoria de acelerador. La model card indica que el modelo ha pasado por preentrenamiento y postentrenamiento, pero no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas concretas de RLHF o DPO. La innovacion principal es la combinacion de atencion lineal y dispersa para reducir drasticamente la huella de cache en secuencias largas, junto con los embeddings n-gram y la prediccion multi-token.

## Capacidades

- Generacion de texto y razonamiento de multiples pasos con niveles de esfuerzo de pensamiento diferenciados (etiquetas think).
- Comprension de imagen y texto (pipeline image-text-to-text) gracias al vision encoder.
- Generacion de codigo, incluido desarrollo frontend, modelado 3D y desarrollo de videojuegos con herramientas profesionales.
- Capacidades agente de horizonte largo: ejecucion sostenida de tareas con multiples rondas de interaccion.
- Soporte de tool calling y function calling, con herramientas integradas en el servicio oficial Qwen Cloud.
- Contexto de un millon de tokens para tareas que requieren memoria documental extensa.
- Compatibilidad con motores de inferencia de produccion: Transformers, vLLM, SGLang y TokenSpeed.

## Casos de uso

- Agentes de automatizacion de flujos de trabajo profesionales: el modelo puede mantener tareas de horizonte largo con contexto de hasta 1.048.576 tokens, lo que permite procesar expedientes completos o repositorios enteros sin truncar informacion.
- Desarrollo frontend asistido: genera componentes y logica de interfaz, y su soporte de tool calling permite integrarlo en pipelines que invocan linters, compiladores o navegadores headless.
- Analisis de documentos extensos con imagenes: al combinar vision encoder y contexto de un millon de tokens, puede procesar informes con graficos, tablas escaneadas y texto largo en una sola pasada.
- Atencion al cliente automatizada multi-turno: la ventana de contexto amplia y la eficiencia de cache permiten mantener historiales de conversacion muy largos con coste controlado.
- Generacion de codigo en produccion: con 3B de parametros activos y soporte de vLLM y SGLang, puede desplegarse en servicios de completado de codigo con throughput alto y latencia baja.
- Modelado 3D y desarrollo de videojuegos: la model card menciona capacidades especificas para software profesional de creatividad, util para generar scripts de herramientas DCC o logica de juego.
- Investigacion sobre arquitecturas hibridas: al ser Apache 2.0 y estar disponible en safetensors, sirve como base para experimentos de atencion lineal, MoE y embeddings n-gram.

## Benchmarks y rendimiento

La model card incluye una imagen con resultados de benchmarks (Terminal Bench 4.1, FrontierCode-AA 2.0, AA-Briefcase v1.1, AutomationBench-AA, APEX-Agents v1.1, Work360 y ChartoGraphy), pero los valores numericos no estan disponibles en el texto proporcionado. No se han publicado resultados numericos de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial. Con 56.823 millones de parametros reales, en FP16 se requeririan del orden de 113 GB de VRAM; en cuantizaciones de 8 bits o 4 bits el requisito se reduciria aproximadamente a la mitad o a un cuarto, respectivamente, aunque no hay cifras oficiales.
- GPU recomendadas: no disponible en la informacion proporcionada. Por tamano, el modelo completo en precision nativa probablemente requiera GPU de centro de datos tipo A100 80 GB, H100 80 GB o multiples GPU. El despliegue en consumer GPU solo seria viable con cuantizacion agresiva, sin datos oficiales.
- Opciones de despliegue: Transformers, vLLM, SGLang y TokenSpeed, segun la model card.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros totales | Parametros activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B | 56,8B (incluye n-gram y MTP) | 3B | 1.048.576 | Apache 2.0 | Hugging Face |
| Qwen4-Max | no disponible | no disponible | no disponible | no disponible | Qwen Cloud / blog |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento ni de especificaciones completas de modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- No se han publicado datos sobre sesgos conocidos, por lo que se recomienda evaluacion propia antes de uso en produccion.
- Riesgo de alucinacion inherente a los modelos de lenguaje; no hay evaluaciones publicadas en la informacion disponible.
- Idiomas soportados no especificados en la model card; el soporte multilingue no esta documentado.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del servicio Qwen Cloud si se usa la API oficial.
- El repositorio tiene 0 descargas y 0 likes y fue creado y actualizado el mismo dia (2026-12-06), lo que sugiere que no ha sido validado por la comunidad; conviene verificar la integridad de los pesos antes de desplegarlo.
- El autor del repositorio es `Jessebig`, no el equipo oficial de Qwen; la model card referencia recursos de Qwen, pero la procedencia de los pesos debe confirmarse.
- El contexto de un millon de tokens es nativo, pero el rendimiento real en secuencias extremas depende del motor de inferencia y de la memoria disponible.
- No hay informacion sobre cuantizaciones oficiales ni sobre el comportamiento en GPUs de consumo.

## Enlaces

- Hugging Face: https://huggingface.co/Jessebig/Qwen4-35B-A3B
- Blog de Qwen4-Max: https://qwen.ai/blog?id=qwen4-max
- Qwen Cloud, modelo qwen4-35b-a3b: https://www.qwencloud.com/models/qwen4-35b-a3b
- Qwen Cloud: https://www.qwencloud.com
- SGLang: https://www.sglang.io/
- Cookbook de SGLang para Qwen4-35B-A3B: https://docs.sglang.io/cookbook/autoregressive/Qwen/Qwen4-35B-A3B
- vLLM: https://vllm.ai/
- Artificial Analysis: https://artificialanalysis.ai/
- Leaderboard APEX-Agents de Mercor: https://www.mercor.com/apex/apex-agents-leaderboard/
