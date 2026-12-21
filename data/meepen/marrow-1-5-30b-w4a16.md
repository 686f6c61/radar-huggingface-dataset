# meepen/Marrow-1.5-30B-W4A16

## Resumen

Marrow-1.5-30B-W4A16 es la versión cuantizada a INT4 (W4A16, group size 128) del modelo multimodal meepen/Marrow-1.5-30B, desarrollado por el usuario meepen. Se trata de un checkpoint de tipo image-text-to-text construido con `llm-compressor` y el formato `compressed-tensors`, pensado para despliegues en una sola GPU en hardware NVIDIA anterior a Blackwell (RTX 3090, RTX 4090, A100, L40S) mediante vLLM o SGLang.

El modelo está orientado a roleplay, escritura creativa y prosa, además de conversación general, código y tool calling. La cuantización afecta únicamente a las capas lineales del modelo de lenguaje (q/k/v/o, gate_proj y las proyecciones MLP), mientras que la torre de visión, los embeddings, las normas y el lm_head se mantienen en BF16 para preservar la calidad de las capacidades visuales.

Su relevancia radica en que permite ejecutar un modelo de 30B parámetros con capacidades multimodales y modo de razonamiento en GPUs de consumo o de gama profesional con memoria limitada, manteniendo una licencia Apache 2.0 permisiva para uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text); detalles internos no disponibles |
| Parametros totales | 30B (segun el nombre del modelo; recuento no verificado) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | INT4 W4A16, group size 128, esquema compressed-tensors (asimétrico/simétrico); torre de visión, embeddings, normas y lm_head en BF16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers, compressed-tensors) |

## Arquitectura y entrenamiento

La información disponible describe un modelo multimodal de tipo image-text-to-text con una torre de visión (`vision_tower.*`, `vision_adapter.*`, `vision_projection`) acoplada a un modelo de lenguaje con capas lineales estándar de atención (q/k/v/o) y MLP (gate/up/down). La cuantización W4A16 se aplicó solo a esas capas lineales del LM, dejando en BF16 la torre de visión, los embeddings, las normas y el lm_head. No se dispone de detalles sobre el número de capas, dimensiones ocultas, mecanismo de atención ni si emplea técnicas como decodificación especulativa o atención lineal.

Tampoco se han publicado en la información disponible datos sobre el número de tokens de entrenamiento, la composición del dataset, ni si hubo fases de RLHF o DPO. La model card menciona un "modo de pensamiento" nativo de Muse-Glimmer (etiquetas think) y parsers específicos (`muse_glimmer`) para razonamiento y tool calling en vLLM, lo que indica que el modelo base incorpora un modo de razonamiento explícito, aunque no se detalla cómo se entrenó.

## Capacidades

- Generación de texto y conversación multi-turno.
- Modo de razonamiento nativo (etiquetas think) gestionado mediante el parser `muse_glimmer` en vLLM.
- Comprensión de imágenes y texto (pipeline image-text-to-text), con torre de visión en BF16.
- Escritura creativa, roleplay y prosa, con parámetros de muestreo recomendados por el autor (temperature 0.8, top_p 0.95, min_p 0.05).
- Tool calling / function calling, con soporte de auto tool choice y parser `muse_glimmer` en vLLM.
- Generación de código y matemáticas (mencionadas en los ajustes recomendados para "General Chat / Code / Tool Calling").
- Capacidades multilingües: no disponibles (no se especifican idiomas).
- Compatible con endpoints de vLLM y SGLang.

## Casos de uso

- Roleplay y escritura creativa interactiva: el modelo está afinado específicamente para prosa y conversación de personajes, con parámetros de muestreo recomendados para sesiones largas (repetition_penalty opcional de 1.05 a 1.08). Su cuantización INT4 permite mantener sesiones largas en una sola GPU de consumo.
- Asistente conversacional multimodal: al aceptar imagen y texto, puede analizar capturas, diagramas o fotos junto con preguntas en lenguaje natural, útil en aplicaciones de atención al cliente que reciben imágenes de producto o error.
- Generación de código asistida en producción: soporta tool calling con auto tool choice en vLLM, lo que permite integrarlo en pipelines que invocan funciones externas (ejecución de tests, consultas a APIs) dentro de flujos de CI/CD.
- Agentes multi-paso con razonamiento: el modo de pensamiento nativo (etiquetas think) y el parser `muse_glimmer` permiten separar el razonamiento de la respuesta final, adecuado para agentes que planifican antes de actuar.
- Despliegue en infraestructura existente sin Blackwell: el checkpoint está diseñado para RTX 3090/4090, A100 y L40S, por lo que encaja en granjas de inferencia con GPUs Ampere o Ada sin necesidad de hardware de nueva generación.
- Prototipado y evaluación de modelos multimodales: al ser Apache 2.0 y compatible con transformers y vLLM, sirve para experimentar con un modelo de 30B en una única GPU antes de escalar a versiones mayores o a despliegues multi-GPU.
- Chat general y soporte técnico: con los ajustes recomendados para chat general, puede gestionar conversaciones multi-turno con contexto de sistema y herramientas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card remite a la ficha del modelo base (meepen/Marrow-1.5-30B) para benchmarks y metodología completos, pero esos datos no están incluidos en la información proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio ocupa 22,2 GB en safetensors. Con pesos INT4 (4 bits por parámetro en las capas lineales del LM) y el resto en BF16, se estima que el checkpoint completo cabe en torno a 22-24 GB de VRAM, más la caché KV (que puede reducirse con `--kv-cache-dtype fp8`, opción recomendada en el ejemplo de vLLM).
- GPU recomendadas por el autor: RTX 3090 (24 GB), RTX 4090 (24 GB), A100 (40/80 GB) y L40S (48 GB). El objetivo declarado es hardware NVIDIA anterior a Blackwell.
- Cabe en GPU de consumo: sí, en RTX 3090 y RTX 4090 de 24 GB, siempre que se controle la longitud de contexto y se use caché KV en fp8. En GPUs de 16 GB o menos no hay datos que confirmen que quepa.
- Opciones de despliegue: vLLM (con `--reasoning-parser muse_glimmer`, `--enable-auto-tool-choice` y `--tool-call-parser muse_glimmer`) y SGLang, según la model card. También es compatible con la librería transformers. No se menciona soporte de llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones detalladas (contexto, parámetros activos, rendimiento) del modelo base ni de alternativas en la información proporcionada, por lo que no es posible establecer una comparativa cuantitativa fiable.

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Marrow-1.5-30B-W4A16 | 30B (no verificado) | no disponible | Apache 2.0 | safetensors INT4 W4A16 | Multimodal, orientado a roleplay y prosa |
| Marrow-1.5-30B (base) | 30B (no verificado) | no disponible | Apache 2.0 | no disponible | Versión sin cuantizar; benchmarks no incluidos |
| Alternativas de la misma categoría | no disponible | no disponible | no disponible | no disponible | No hay datos en la información disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles; no se documenta análisis de sesgos en la model card.
- Riesgo de alucinación: no se han publicado evaluaciones de fidelidad ni tasas de alucinación; como modelo generativo de 30B orientado a prosa, debe tratarse con cautela en aplicaciones factuales.
- Limitaciones de contexto e idioma: la longitud de contexto y los idiomas soportados no están documentados, lo que impide garantizar un rendimiento multilingüe o conversaciones de muy largo alcance.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificación y redistribución con atribución; no obstante, el modelo base podría tener condiciones adicionales no reflejadas en esta ficha.
- Caveats de cuantización: la cuantización INT4 puede degradar la calidad respecto al modelo base, especialmente en tareas de razonamiento y código; la torre de visión se mantiene en BF16, pero no hay evaluación publicada del impacto de la cuantización en tareas multimodales.
- Hardware: el checkpoint está pensado para GPUs NVIDIA anteriores a Blackwell; el rendimiento en otras arquitecturas (AMD, Apple Silicon) no está documentado.
- Madurez del modelo: el repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y fue creado en diciembre de 2026; no hay evidencia comunitaria de validación en producción.
- El recuento de parámetros de 30B proviene del nombre del modelo y no está verificado; no deben inferirse requisitos de VRAM a partir de él sin comprobar los pesos reales.

## Enlaces

- Modelo cuantizado: https://huggingface.co/meepen/Marrow-1.5-30B-W4A16
- Modelo base: https://huggingface.co/meepen/Marrow-1.5-30B
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la información disponible.
