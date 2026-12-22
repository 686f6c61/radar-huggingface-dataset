# DavidAU/NemoChonk-Nano-95B-A7B-Heretic-Uncensored-Turbo-Brilliance-V2.0-200x-GGUF

## Resumen

NemoChonk-Nano-95B-A7B-Heretic-Uncensored-Turbo-Brilliance-V2.0-200x-GGUF es una cuantizacion GGUF publicada por el usuario DavidAU sobre el modelo base mistralai/NemoChonk-Nano-95B-A7B-Preview, un Mixture of Experts (MoE) de Mistral con 95.192.439.439 parametros totales y aproximadamente 7.000 millones de parametros activos por token (denominacion A7B). La variante integra modificaciones de "abliterated/uncensored" procedentes de synthetic0x/NemoChonk-Nano-95B-A7B-Heretic y anade el sistema "Turbo Brilliance V2.0 200x", un conjunto de modos de instruccion y razonamiento seleccionables mediante prompt o API.

El modelo resuelve el problema de desplegar un MoE de gran tamano en hardware limitado mediante cuantizacion con imatrix y una tecnica propietaria denominada GSQ-RCO, que segun el autor conserva entre el 88 % y el 95 % del rendimiento en BF16 segun el nivel de cuantizacion. El repositorio ocupa 196,8 GB e incluye multiples variantes de cuantizacion, incluyendo MXFP4, que segun la model card se aproxima mas al rendimiento BF16 porque el modelo original almacena los expertos en ese formato.

Su relevancia actual radica en la combinacion de tres factores poco frecuentes: arquitectura MoE de 95B con solo 7B activos, soporte multimodal image-text-to-text, y un sistema de control de razonamiento por capas (instruct, low, high, xhigh y modos AGI) que permite ajustar el esfuerzo computacional en tiempo de inferencia sin cambiar de modelo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE), transformer; pipeline image-text-to-text |
| Parametros totales | 95.192.439.439 |
| Parametros activos | ~7.000 millones (denominacion A7B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF con imatrix; incluye IQ2_XXS, IQ2_M, IQ3_XXS, MXFP4_MOE y otras variantes GSQ-RCO |
| Idiomas soportados | en, fr, de, es, pt, it, ja, ko, ru, zh, ar, fa, id, ms, ne, pl, ro, sr, sv, tr, uk, vi, hi, bn, bg, hr, cs, da, nl, et, fi, el, hu, ga, lv, lt, mt, sk, sl, th, he, ta, te, kn, ml, mr, gu, ur, or |
| Licencia | mistral-5-ecosystem-open-weight-license |
| Formato de pesos | GGUF (cuantizado); bfloat16 en el modelo base |

## Arquitectura y entrenamiento

El modelo es una cuantizacion de un Mixture of Experts de Mistral, con 95.192.439.439 parametros totales y aproximadamente 7.000 millones activos por token, lo que permite un coste de inferencia propio de un modelo de 7B manteniendo la capacidad de un modelo de 95B. El pipeline declarado es image-text-to-text, lo que indica soporte multimodal de entrada imagen y texto, aunque la model card no detalla el codificador visual ni la resolucion de imagen admitida.

El proceso de entrenamiento del modelo base no esta documentado en la informacion disponible. La model card indica que la variante deriva de mistralai/NemoChonk-Nano-95B-A7B-Preview y de synthetic0x/NemoChonk-Nano-95B-A7B-Heretic, con relacion "quantized", y que las cuantizaciones proceden de jikadafu/NemoChonk-Nano-95B-A7B-Preview-NSFW-Uncensored-GSQ-RCO (todas excepto MXFP4) y de synthetic0x/NemoChonk-Nano-95B-A7B-Heretic-GGUF (solo MXFP4_MOE). No se especifican tokens de entrenamiento, composicion del dataset ni si hubo RLHF o DPO.

La innovacion tecnica destacable es el sistema GSQ-RCO, descrito por el autor como un post-tune aplicado tras la cuantizacion que conserva aproximadamente el 95 % del rendimiento BF16 en IQ3_XXS y el 88 % en IQ2_XXS. Ademas, se integra "Turbo Brilliance V2.0 200x", un sistema de modos activables por prompt o API que incluye 54 modos instruct, 54 modos de razonamiento low, 54 high, 54 xhigh, 15 AI Constructs, 5 Super AI Constructs y 21 AGI Constructs. La model card menciona etiquetas think para el modo de razonamiento.

## Capacidades

- Generacion de texto y conversacion multi-turno con pipeline conversational.
- Razonamiento en multiples niveles de esfuerzo: instruct, low, high y xhigh, seleccionables por prompt o API.
- Modos AGI Construct y Super AI Construct para tareas de razonamiento extendido.
- Constructs especializados declarados: Brainstorm AI Construct, Brainstorm Business AI Construct, Universal Teacher AI Construct, Agent AI Construct y Coder AI Construct.
- Soporte multimodal image-text-to-text (entrada de imagen y texto).
- Soporte de tool calling y function calling, segun los tags "tools", "agents" y "harness".
- Capacidades de agente y razonamiento multi-paso, con tag "agents".
- Escritura creativa, ficcion, generacion de historias y roleplaying en todos los generos.
- Capacidad multilingue amplia: mas de 50 idiomas listados, incluyendo espanol, catalan no listado, pero si espanol, portugues, frances, aleman, italiano, arabe, hindi, japones, coreano, chino, tailandes, hebreo y varios idiomas indios.
- Modo "uncensored/abliterated": el modelo ha sido modificado para reducir rechazos, segun la model card.
- Sistema de ayuda interactiva: escribir "help" en un chat nuevo activa el sistema de ayuda de Turbo Brilliance.

## Casos de uso

- Atencion al cliente automatizada en multiples idiomas: el modelo cubre mas de 50 idiomas y soporta conversacion multi-turno, lo que permite atender consultas en espanol, frances, aleman, arabe o hindi desde un unico despliegue sin modelos auxiliares de traduccion.
- Generacion de codigo en produccion: con soporte de tool calling y un Coder AI Construct dedicado, puede integrarse en pipelines de CI/CD para revision de codigo, generacion de tests o resumen de cambios, activando el modo instruct para tareas deterministas.
- Agentes autonomos multi-paso: los tags "agents", "harness" y el Agent AI Construct indican que el modelo esta orientado a bucles de agente con llamadas a herramientas, adecuado para orquestacion de tareas con razonamiento high o xhigh.
- Escritura creativa y ficcion a gran escala: la model card incluye ejemplos de monologo comico y roleplaying; el modo "uncensored" y los constructos de genero permiten generar narrativa sin filtros restrictivos, util para editoriales o estudios de guiones.
- Analisis de imagenes con texto (image-text-to-text): el pipeline declarado permite tareas de descripcion de imagenes, extraccion de informacion de documentos escaneados o asistencia visual, aunque no se detallan resoluciones soportadas.
- Razonamiento matematico y cientifico con esfuerzo configurable: los modos low, high y xhigh permiten ajustar el presupuesto de razonamiento por consulta, util en tutoria (Universal Teacher AI Construct) o resolucion de problemas donde se necesita profundidad variable.
- Despliegue en hardware consumer mediante cuantizacion agresiva: las variantes IQ2_XXS e IQ3_XXS con GSQ-RCO permiten ejecutar un MoE de 95B en equipos con VRAM limitada, manteniendo segun el autor entre el 88 % y el 95 % del rendimiento BF16.
- Clasificacion y resumen de documentos multilingues: la ventana de contexto no esta documentada, pero el soporte de mas de 50 idiomas y la arquitectura MoE lo hacen adecuado para procesar lotes de documentos en varios idiomas con coste de 7B activos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye tablas de MMLU, HumanEval, GSM8K ni similares; solo afirma que las metricas de las cuantizaciones GSQ-RCO coinciden "exactamente o muy cerca" con las del modelo original, y que MXFP4 se aproxima al rendimiento BF16.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma exacta. Como referencia por tamano de cuantizacion, un MoE de 95B en IQ2_XXS ocupa del orden de 30-35 GB, en IQ3_XXS del orden de 40-45 GB, y en MXFP4 del orden de 50-55 GB; estas cifras son estimaciones basadas en el tamano del modelo, no datos publicados en la model card.
- GPU recomendadas: no especificadas por el autor. Por tamano, un despliegue completo en IQ3_XXS o MXFP4 requiere GPU de 48-80 GB (A100 80GB, H100 80GB, RTX A6000 48GB). Las variantes IQ2_XXS podrian caber en configuraciones de 2x RTX 4090 (48 GB combinados) o RTX 6000 Ada.
- Cabe en consumer GPU: solo las cuantizaciones mas agresivas (IQ2_XXS, IQ2_M) y con offload parcial a CPU o con dos GPU de 24 GB. No cabe en una unica RTX 4090 de 24 GB en ninguna cuantizacion listada.
- Opciones de despliegue: llama.cpp y sus derivados (Ollama, LM Studio) para GGUF; vLLM y TGI no soportan GGUF de forma nativa, requeririan el modelo base en safetensors. El tag "endpoints_compatible" sugiere compatibilidad con endpoints tipo OpenAI.
- Latencia y throughput estimados: no disponibles. Al ser MoE con ~7B activos, el throughput esperado es propio de un modelo de 7B activos, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| NemoChonk-Nano-95B-A7B-Heretic-Uncensored-Turbo-Brilliance-V2.0-200x-GGUF | 95B totales / ~7B activos | no disponible | mistral-5-ecosystem-open-weight-license | GGUF | Cuantizacion de terceros con modos de razonamiento y uncensored |
| mistralai/NemoChonk-Nano-95B-A7B-Preview | 95B totales / ~7B activos | no disponible | mistral-5-ecosystem-open-weight-license | safetensors (bfloat16) | Modelo base oficial de Mistral |
| synthetic0x/NemoChonk-Nano-95B-A7B-Heretic | 95B totales / ~7B activos | no disponible | no disponible | no disponible | Variante abliterated del modelo base |
| jikadafu/NemoChonk-Nano-95B-A7B-Preview-NSFW-Uncensored-GSQ-RCO | 95B totales / ~7B activos | no disponible | no disponible | GGUF | Fuente de cuantizaciones GSQ-RCO |

No se dispone de datos de rendimiento comparativo entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: el modelo ha sido sometido a "abliteration" (eliminacion de rechazos), lo que puede aumentar la generacion de contenido sensible, ofensivo o inapropiado. No se documentan evaluaciones de sesgo.
- Riesgo de alucinacion: no hay datos de benchmarks que permitan estimar la tasa de alucinacion; al ser una cuantizacion agresiva (hasta IQ2_XXS), la fidelidad puede degradarse respecto al BF16.
- Limitaciones de contexto o idioma: la longitud de contexto no esta documentada. El soporte multilingue es amplio pero no se han publicado evaluaciones por idioma.
- Restricciones de licencia: la licencia mistral-5-ecosystem-open-weight-license es "other" y no es una licencia open source estandar; es necesario revisar LICENSE.md antes de uso comercial. La modificacion uncensored puede no estar cubierta por los terminos del modelo base.
- Caveat para produccion: el sistema Turbo Brilliance depende de prompts y convenciones especificas del autor; su comportamiento no esta estandarizado ni auditado. Las cuantizaciones GSQ-RCO son "post-tuned" tras cuantizar, lo que introduce una capa de modificacion no reproducible con herramientas estandar.
- El modelo no ha sido validado por Mistral; es una modificacion de terceros y el autor original no respalda su uso.
- El repositorio tiene 0 descargas y 11 likes en el momento de la consulta, lo que indica una adopcion muy limitada y ausencia de validacion comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/DavidAU/NemoChonk-Nano-95B-A7B-Heretic-Uncensored-Turbo-Brilliance-V2.0-200x-GGUF
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Variante Heretic: https://huggingface.co/synthetic0x/NemoChonk-Nano-95B-A7B-Heretic
- Variante GSQ-RCO: https://huggingface.co/jikadafu/NemoChonk-Nano-95B-A7B-Preview-NSFW-Uncensored-GSQ-RCO
- Perfil del autor: https://huggingface.co/DavidAU
- Colecciones del autor: https://huggingface.co/DavidAU/collections
- Repositorio Heretic GGUF: https://huggingface.co/synthetic0x/NemoChonk-Nano-95B-A7B-Heretic-GGUF
