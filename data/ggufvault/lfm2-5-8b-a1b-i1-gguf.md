# ggufvault/LFM2.5-8B-A1B-i1-GGUF

## Resumen

LFM2.5-8B-A1B-i1-GGUF es una recopilación de cuantizaciones GGUF con método iMatrix (archivos IQ4_NL e IQ4_XS) del modelo LiquidAI/LFM2.5-8B-A1B, publicada por el usuario ggufvault. El modelo original lo desarrolla LiquidAI y pertenece a la familia LFM2.5, con arquitectura `Lfm2MoeForCausalLM` (`lfm2_moe`, Mixture of Experts) y 8.467.856.832 parámetros totales según los metadatos del Hub. La etiqueta "A1B" del nombre indica activación de aproximadamente 1.000 millones de parámetros por token.

El repositorio resuelve el problema de ejecutar en local un modelo MoE de 8,5B parámetros en hardware de consumo o edge, ofreciendo pesos GGUF compactos y no lineales (IQ4_NL, IQ4_XS) con protección de tensores de salida y embeddings en Q8_0. Los archivos están listos para llama.cpp, Ollama, LM Studio, Jan y Open WebUI, y el chat template ChatML con soporte de tool calling y modo thinking está incrustado en el GGUF.

Es relevante ahora porque combina ventana de contexto de 128.000 tokens, soporte multilingüe en ocho idiomas (incluido español) y un formato de pesos estándar de facto para inferencia local, lo que permite desplegar agentes conversacionales y automatizaciones con herramientas en máquinas sin GPU de datacenter. El repositorio ocupa 9,6 GB y acumula 2.557 descargas desde su creación el 15 de diciembre de 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `Lfm2MoeForCausalLM` (`lfm2_moe`, Mixture of Experts) |
| Parametros totales | 8.467.856.832 (8,47B) |
| Parametros activos | aproximadamente 1B segun la nomenclatura A1B (dato exacto no disponible) |
| Longitud de contexto | 128.000 tokens (maxima ventana); badge del autor indica 125K |
| Tipos de cuantizacion | IQ4_NL e IQ4_XS con tensores de salida y embeddings en Q8_0; cuantizaciones K-quant estaticas (Q8_0, Q6_K, Q5_K_M, Q4_K_M) en repositorio separado |
| Idiomas soportados | en, ar, zh, fr, de, ja, ko, es |
| Licencia | other |
| Formato de pesos | GGUF (llama.cpp, Ollama, LM Studio, Jan, Open WebUI); libreria declarada: transformers |

## Arquitectura y entrenamiento

El modelo base es LiquidAI/LFM2.5-8B-A1B, con linaje LiquidAI/LFM2.5-8B-A1B-Base. La arquitectura declarada en los metadatos es `Lfm2MoeForCausalLM` (`lfm2_moe`), un transformer de tipo Mixture of Experts con 8,47B parámetros totales y del orden de 1B activos por token, según la denominación A1B. Esta combinación permite capacidad efectiva de un modelo de 8B con el coste de inferencia de un modelo de 1B, lo que explica su orientación a edge.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, el uso de RLHF o DPO, ni innovaciones técnicas concretas del modelo base en la model card del repositorio cuantizado. La model card sí documenta el pipeline de cuantización: cuantizaciones no lineales compactas IQ* generadas con llama.cpp e imatrix, con protección en Q8_0 para los tensores de salida y embeddings, y un chat template ChatML compatible con modo thinking, incrustado en el campo `tokenizer.chat_template` del GGUF. Las muestras por defecto de `generation_config.json` son `temperature=0.2`, `top_k=80` y `repetition_penalty=1.05`.

## Capacidades

- Generacion de texto conversacional y multi-turno con plantilla ChatML (Qwen / thinking-ready).
- Modo thinking, indicado en la model card por la plantilla "Thinking-Ready"; la plantilla Jinja incluye la variable `preserve_thinking`.
- Tool calling / function calling con formato `<tool_call>{"name": "...", "arguments": {...}}</tool_call>` y bloque `<tools>` en el prompt de sistema.
- Soporte de razonamiento multi-paso orientado a agentes mediante tool calling y contexto largo.
- Capacidades multilingues en ocho idiomas: ingles, arabe, chino, frances, aleman, japones, coreano y espanol.
- Ventana de contexto de hasta 128.000 tokens para tareas de contexto largo.
- Compatibilidad con runtimes locales: llama.cpp, Ollama, LM Studio, Jan y Open WebUI.
- Capacidad de vision: la plantilla Jinja contempla elementos de tipo `image`; no se confirma soporte de vision en la model card.
- Capacidad de audio: no disponible.

## Casos de uso

- Atencion al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con hasta 128.000 tokens de contexto, lo que permite mantener historiales largos, fichas de cliente y politicas internas en el mismo prompt sin recuperacion externa obligatoria.
- Generacion de codigo en producción: soporta tool calling, por lo que puede integrarse en pipelines de CI/CD para invocar herramientas de compilacion, ejecutar tests o consultar APIs desde el flujo de generacion, con la ventaja de un coste de inferencia de un modelo de 1B activo.
- Asistentes de escritorio y edge: al ser un MoE de 8,47B cuantizado en IQ4, puede ejecutarse en portatiles con GPU de consumo mediante Ollama o LM Studio, habilitando asistentes locales sin enviar datos a la nube.
- Agentes con herramientas en entornos locales: la combinacion de chat template con `<tools>`, formato `<tool_call>` y contexto largo permite construir agentes que consultan bases de datos, ficheros o APIs internas en un bucle de razonamiento multi-paso.
- Analisis de documentos extensos en varios idiomas: con 128.000 tokens de contexto y soporte de espanol, frances, aleman, arabe, chino, japones y coreano, es adecuado para resumir claves o informes multilingues sin segmentacion previa.
- Automatizacion de procesos en entornos con GPU limitada: el ratio 8,47B/1B activo reduce latencia y VRAM frente a un denso de 8B, lo que permite desplegar en servidores con una sola GPU de 16-24 GB y servir varias sesiones.
- Resumen y extraccion de informacion en cumplimiento normativo: el uso local con llama.cpp o Open WebUI facilita procesar datos sensibles sin salida a terceros, siempre que se revise la licencia "other" del modelo base.
- Integracion en entornos de desarrollo mediante la API compatible de endpoints del Hub (`endpoints_compatible`), util para prototipado rapido antes de pasar a despliegue local.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma exacta en la model card. Para un modelo de 8,47B en IQ4_NL o IQ4_XS, la estimacion habitual se situa en torno a 5-6 GB de pesos mas overhead de contexto KV; el repositorio ocupa 9,6 GB en total, lo que incluye varios archivos.
- GPU recomendadas: no especificadas por el autor. Por tamano y cuantizacion, cabe en GPU de consumo como RTX 4060 Ti 16 GB, RTX 4070 Ti, RTX 4080 y RTX 4090, y en GPU profesionales como A100, H100 o L40S para mayor concurrencia y contexto largo.
- Cabe en consumer GPU: si, con las cuantizaciones IQ4_NL e IQ4_XS, que son las publicadas en este repositorio, en tarjetas de 8 GB o mas dependiendo de la longitud de contexto.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI; el chat template es `--jinja` ready.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| ggufvault/LFM2.5-8B-A1B-i1-GGUF | 8,47B totales, ~1B activos | 128.000 | other | GGUF cuantizado (IQ4_NL, IQ4_XS) | Cuantizacion iMatrix del modelo LiquidAI |
| ggufvault/LFM2.5-8B-A1B-GGUF | 8,47B totales, ~1B activos | 128.000 | other | GGUF K-quant (Q8_0, Q6_K, Q5_K_M, Q4_K_M) | Mismo modelo base con cuantizaciones K-quant estaticas |
| LiquidAI/LFM2.5-8B-A1B | 8,47B totales, ~1B activos | 128.000 | other | Pesos originales (transformers) | Modelo base sin cuantizar |
| LiquidAI/LFM2.5-8B-A1B-Base | no disponible | no disponible | other | Pesos pre-entrenados | Linea base previa al ajuste conversacional |

No se dispone de datos de rendimiento ni de comparativas con modelos de otros fabricantes en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la model card; al ser un modelo multilingue entrenado con datos web, es esperable sesgo de dominio, pero no hay documentacion al respecto en la informacion disponible.
- Riesgo de alucinacion: no cuantificado; como modelo de lenguaje generativo, puede producir contenido incorrecto, especialmente con tool calling y contexto muy largo.
- Limitaciones de contexto o idioma: la ventana maxima es de 128.000 tokens (el badge del autor indica 125K); el rendimiento en contextos cercanos al limite no esta documentado. El soporte de los ocho idiomas no implica calidad homogenea.
- Restricciones de licencia: la licencia es "other", no estandar; es necesario revisar los terminos del modelo base LiquidAI/LFM2.5-8B-A1B antes de cualquier uso comercial.
- La model card menciona elementos de tipo imagen en la plantilla Jinja, pero no confirma capacidades de vision; no asumir multimodalidad.
- Cuantizacion: IQ4_NL e IQ4_XS introducen perdida de calidad frente a los pesos originales; para tareas sensibles a precision conviene usar las K-quant del repositorio ggufvault/LFM2.5-8B-A1B-GGUF o los pesos originales.
- El chat template y los stop tokens (`<|im_end|>`, `<|im_start|>`) deben configurarse correctamente en llama.cpp (`--jinja`) u Ollama para evitar respuestas truncadas.
- El repositorio no publica resultados de benchmarks ni evaluaciones reproducibles; validar en el caso de uso concreto antes de produccion.
- Es un repositorio de cuantizacion de terceros (ggufvault), no oficial de LiquidAI; la trazabilidad de los pesos debe verificarse frente al modelo base.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ggufvault/LFM2.5-8B-A1B-i1-GGUF
- Modelo base: https://huggingface.co/LiquidAI/LFM2.5-8B-A1B
- Modelo base pre-entrenado: https://huggingface.co/LiquidAI/LFM2.5-8B-A1B-Base
- Repositorio de cuantizaciones K-quant: https://huggingface.co/ggufvault/LFM2.5-8B-A1B-GGUF
- Perfil del cuantizador: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
