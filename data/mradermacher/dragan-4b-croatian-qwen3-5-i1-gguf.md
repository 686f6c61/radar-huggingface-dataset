# mradermacher/Dragan-4B-Croatian-Qwen3.5-i1-GGUF

## Resumen
Dragan-4B-Croatian-Qwen3.5-i1-GGUF es un repositorio de cuantizaciones GGUF creado por mradermacher a partir del modelo base xtools-at/Dragan-4B-Croatian-Qwen3.5, un modelo afinado mediante SFT para croata (húngaro-hrvatski) con capacidades de razonamiento, generación de código, uso de herramientas y conversación. El paquete se publica con 22 niveles de cuantización IQ y K junto con un fichero imatrix para generar cuantizaciones propias, lo que facilita desplegar el modelo en GPUs de consumo y equipos locales.

El modelo base reúne 4.326.350.848 parámetros (aproximadamente 4,3 B) y su linaje se etiqueta como qwen3_5/qwen3.5, con soporte multilingüe en croata, inglés, chino, español, ruso y japonés. El autor lo posiciona como un modelo "uncensored" y "decensored" entrenado con datos sintéticos de razonamiento en croata y trazas destiladas de modelos propietarios (DeepSeek-V4, Claude Opus 4.6 y 4.7, Gemini 4 Neon).

La relevancia inmediata es práctica: es una opción ligera (entre 1,6 y 2,9 GB en las cuantizaciones habituales) para aplicaciones en croata con tool calling y razonamiento, publicada bajo licencia "other" y sin benchmarks oficiales. Los límites de contexto, la arquitectura exacta y el detalle del entrenamiento no vienen documentados en la información disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (linaje qwen3_5, transformer no confirmado) |
| Parametros totales | 4.326.350.848 (~4,3 B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | i1 (imatrix/weighted): IQ1_S, IQ1_M, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, Q2_K_S, IQ3_XXS, Q2_K, Q3_K_S, IQ3_XS, IQ3_S, IQ3_M, Q3_K_M, Q3_K_L, Q4_0, IQ4_XS, Q4_K_S, IQ4_NL, Q4_K_M, Q4_1, Q5_K_S, Q5_K_M (lista anotada por el autor; el README está truncado a partir de Q5_K_S) |
| Idiomas soportados | croata (hr), inglés (en), chino (zh), español (es), ruso (ru), japonés (ja) |
| Licencia | other |
| Formato de pesos | GGUF (repo de cuantizaciones sobre safetensors del modelo base) |

## Arquitectura y entrenamiento
No se detalla la arquitectura interna del modelo base en la información disponible; las etiquetas del Hub lo asocian al linaje qwen3_5/qwen3.5 y lo describen como modelo con visión (el autor indica que los ficheros mmproj, si existen, están en el repositorio estático). Los pesos se publican únicamente en GGUF, con cuantizaciones ponderadas mediante imatrix (`convert_type: hf`, `quantize_version: 2`, `output_tensor_quantised: 1` según los metadatos del README).

El entrenamiento del modelo base se realizó mediante SFT. Los conjuntos de datos declarados combinan datos sintéticos en croata (xtools-at/Dragan-HR-Croatian-Synthetic-Reasoning-Gemini4-Neon-2200x, croguana/hy4-croatian-synthetic-v1, croguana/hr-wiki-instruct, croguana/hr-ner-chat, croguana/hr-arithmetic), trazas de destilación de modelos propietarios (Jackrong/DeepSeek-V4-Distill-8000x, Jackrong/Claude-opus-4.6-TraceInversion-9000x, Jackrong/Claude-opus-4.7-TraceInversion-5000x) y trazas de agentes (lambda/hermes-agent-reasoning-traces). No se informa del número total de tokens, la composición exacta ni si hubo RLHF o DPO. Las etiquetas "uncensored", "decensored" y "heretic" sugieren un proceso de retirada de alineación de seguridad del que no hay documentación técnica.

## Capacidades
- Generación de texto y conversación multi-turno en croata y otros cinco idiomas (en, zh, es, ru, ja).
- Razonamiento y resolución de problemas aritméticos, con datos específicos de aritmética en croata del dataset croguana/hr-arithmetic.
- Generación y asistencia de código (etiqueta "coding").
- Uso de herramientas y function calling ("tool-use"), incluyendo trazas de agentes del dataset lambda/hermes-agent-reasoning-traces.
- Reconocimiento de entidades nombradas (NER) en conversación, vía croguana/hr-ner-chat.
- Instrucción sobre conocimiento general en croata a partir de instrucciones derivadas de Wikipedia (hr-wiki-instruct).
- Capacidades de visión del modelo base (según nota del autor; los ficheros mmproj se distribuyen en el repositorio estático).
- Modo "uncensored"/"decensored": el autor elimina o relaja restricciones de seguridad del base model.

## Casos de uso
- Atención al cliente en croata: el modelo gestiona diálogos multi-turno en croata con un tamaño de 4,3 B que permite despliegue en una única GPU de consumo; adecuado para empresas con base de usuarios en Croacia y su diáspora que necesitan privacidad (inferencia local en GGUF con llama.cpp/Ollama).
- Asistentes de código en IDE en mercados croatas: gracias a las etiquetas "coding" y "tool-use" y a su tamaño compacto, puede ofrecer autocompletado y generación de funciones con function calling integrado en plugins locales (continúa).
- Agentes de automatización con tool calling: las trazas del dataset lambda/hermes-agent-reasoning-traces y el entrenamiento en tool-use permiten construir agentes multietapa para tareas de gestión documental, consultas a APIs internas o relleno de formularios, ejecutables en entornos con presupuesto reducido de VRAM.
- Razonamiento matemático y de negocio en croata: con datos de hr-arithmetic, es adecuado para resolución de problemas cuantitativos (facturas, presupuestos, estadísticas) en aplicaciones locales para PYMES.
- Extracción estructurada de entidades (NER) en croata: el dataset hr-ner-chat permite construir pipelines de extracción de nombres, lugares, organizaciones y fechas en documentos croatas, desplegables en servidor modesto.
- Procesamiento de documentos con OCR + visión: si se dispone de los ficheros mmproj del repositorio estático, se puede usar como modelo multimodal ligero para lectura de documentos escaneados en croata y otros idiomas soportados.
- Prototipado de aplicaciones multilingües para Croacia y Europa Central: idiomas hr, en, zh, es, ru, ja cubren casos como atención en ruso o soporte a turismo en japonés sin requerir varios modelos.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware
- VRAM para inferencia: entre 1,6 y 1,8 GB con cuantizaciones IQ1 (calidad muy baja), 2,1–2,5 GB con IQ2/Q3, 2,7–2,9 GB con Q4/IQ4, y 3,2 GB o más con Q5 y superiores. El repositorio completo ocupa 55,8 GB por incluir todas las cuantizaciones.
- GPU recomendadas: RTX 3060/4060 8 GB, RTX 4090, A10G, L4 o superior; la cuantización Q4_K_M (2,9 GB) deja margen amplio para el contexto y el caché KV en cualquier GPU con 6–8 GB de VRAM.
- Consumer GPU: sí, cabe en cualquier GPU con al menos 4 GB de VRAM en Q4 o incluso en 2 GB en cuantizaciones IQ1/IQ2 (con degradación severa de calidad).
- CPU/Apple Silicon: la cuantización Q4_K_M también es viable en Apple Silicon (M1/M2/M3) y CPUs modernas vía llama.cpp.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, text-generation-webui, y servidores compatibles con GGUF; para GPUs con vLLM o TGI habría que usar el modelo base en safetensors del autor xtools-at/Dragan-4B-Croatian-Qwen3.5.
- Latencia y throughput: no disponibles. Como referencia orientativa, modelos de ~4 B en Q4 suelen alcanzar decenas de tokens por segundo en RTX 4090 y entre 5 y 15 tokens/s en CPUs modernas; los datos exactos para este modelo no están publicados.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|---|
| Dragan-4B-Croatian-Qwen3.5 (base) | 4,3 B | no disponible | hr, en, zh, es, ru, ja | other | safetensors | Hugging Face (xtools-at) |
| Dragan-4B-Croatian-Qwen3.5-i1-GGUF (este) | 4,3 B | no disponible | hr, en, zh, es, ru, ja | other | GGUF (i1, 22 cuantizaciones) | Hugging Face (mradermacher) |
| Dragan-4B-Croatian-Qwen3.5-GGUF (static) | 4,3 B | no disponible | hr, en, zh, es, ru, ja | other | GGUF (cuantizaciones estáticas + mmproj) | Hugging Face (mradermacher) |
| Modelos Qwen 3.5 base | no disponible | no disponible | multilingüe amplio | no disponible | safetensors / GGUF | Hugging Face |

## Limitaciones y advertencias
- Licencia "other": no se han detallado condiciones de uso comercial; es imprescindible revisar los términos completos en el repositorio antes de desplegar en producción.
- Modelo "uncensored"/"decensored"/"heretic": se han retirado o relajado filtros de seguridad, por lo que puede generar contenido sensible, sesgado o inapropiado; no es recomendable exponerlo directamente a usuarios finales sin una capa de moderación.
- Riesgo elevado de alucinación: el entrenamiento se apoya en datos sintéticos y en trazas destiladas de modelos propietarios; el modelo puede fabricar hechos en croata especialmente en dominios poco representados.
- Contexto no documentado: se desconoce la longitud máxima soportada; conviene validarla en pruebas antes de usarlo en casos con contexto largo.
- Idiomas: aunque se declaran hr, en, zh, es, ru y ja, el foco principal es el croata; el rendimiento en español, ruso o japonés no está documentado y es probable que sea inferior al de un modelo multilingüe dedicado.
- Visión: la nota sobre mmproj indica que podría tratarse de un modelo multimodal, pero los ficheros mmproj y el soporte real no se han verificado en este repositorio; si se necesita visión, consultar el repositorio estático.
- Cuantizaciones IQ1/IQ2 (1,6–1,9 GB): viables solo para pruebas; el autor las marca explícitamente como "for the desperate", "mostly desperate" o "lower quality".
- El README del repositorio está truncado a partir de la entrada i1-Q5_K_S, por lo que no se han podido confirmar las cuantizaciones superiores (Q5_K_M, Q6_K) aunque sí aparecen en las etiquetas.
- Sin benchmarks: no existen datos públicos de MMLU, HumanEval, GSM8K u otros, lo que impide verificar la calidad declarada en las etiquetas ("reasoning", "coding", "tool-use").
- Repositorio de 55,8 GB: no es necesario descargar el repo completo; conviene seleccionar únicamente el fichero GGUF requerido.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/mradermacher/Dragan-4B-Croatian-Qwen3.5-i1-GGUF
- Modelo base: https://huggingface.co/xtools-at/Dragan-4B-Croatian-Qwen3.5
- Repositorio de cuantizaciones estáticas (incluye mmproj si existe): https://huggingface.co/mradermacher/Dragan-4B-Croatian-Qwen3.5-GGUF
- Página de índice del autor: https://hf.tst.eu/model#Dragan-4B-Croatian-Qwen3.5-i1-GGUF
- Guía de uso de GGUF (referencia del autor): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Datasets utilizados:
  - https://huggingface.co/datasets/xtools-at/Dragan-HR-Croatian-Synthetic-Reasoning-Gemini4-Neon-2200x
  - https://huggingface.co/datasets/croguana/hy4-croatian-synthetic-v1
  - https://huggingface.co/datasets/croguana/hr-wiki-instruct
  - https://huggingface.co/datasets/croguana/hr-ner-chat
  - https://huggingface.co/datasets/croguana/hr-arithmetic
  - https://huggingface.co/datasets/Jackrong/DeepSeek-V4-Distill-8000x
  - https://huggingface.co/datasets/Jackrong/Claude-opus-4.6-TraceInversion-9000x
  - https://huggingface.co/datasets/Jackrong/Claude-opus-4.7-TraceInversion-5000x
  - https://huggingface.co/datasets/lambda/hermes-agent-reasoning-traces
