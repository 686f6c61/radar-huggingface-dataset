# ExclusiveMoviesOfficial/Kimi-K2-Instruct

## Resumen

Kimi K2 Instruct es un modelo de lenguaje de tipo mixture-of-experts (MoE) desarrollado por Moonshot AI. Con 1 billon de parametros totales y 32 mil millones de parametros activos por token, se posiciona como uno de los modelos abiertos de mayor escala disponibles. Emplea una arquitectura transformer con atencion MLA (multi-head latent attention), 61 capas, 384 expertos y una ventana de contexto de 128K tokens. Fue entrenado sobre 15.5 billones de tokens con el optimizador Muon (MuonClip), sin inestabilidades de entrenamiento.

La variante Instruct es el modelo post-entrenado, orientado a uso conversacional general y a experiencias agenticas. Se describe como un modelo de "reflejo" sin razonamiento largo extendido, es decir, responde de forma directa sin cadenas de pensamiento prolongadas. Esta optimizado especificamente para tool use, razonamiento y resolucion autonoma de problemas, lo que lo hace relevante para pipelines de agentes y automatizacion.

El repositorio analizado es un espejo no oficial publicado por el usuario ExclusiveMoviesOfficial, que replica la model card y los pesos del modelo original de Moonshot AI. El modelo original esta disponible en el espacio de Moonshot AI en Hugging Face, y existe una version posterior (Kimi-K2-Instruct-0905) que el propio autor referencia como `new_version`. La licencia es "modified-mit" (modified MIT), con implicaciones que conviene revisar antes de un uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) transformer con atencion MLA |
| Parametros totales | 1T (1 billon) |
| Parametros activos | 32B (32 mil millones) |
| Longitud de contexto | 128K tokens |
| Tipos de cuantizacion | FP8 (tag `fp8`); otras cuantizaciones no disponibles en la informacion |
| Idiomas soportados | no disponible |
| Licencia | modified-mit (modified MIT) |
| Formato de pesos | safetensors (libreria transformers, `custom_code`) |

Otros datos de arquitectura: 61 capas (1 densa), dimension oculta de atencion 7168, dimension oculta MoE por experto 2048, 64 cabezas de atencion, 384 expertos, 8 expertos seleccionados por token, 1 experto compartido, vocabulario de 160K, funcion de activacion SwiGLU.

## Arquitectura y entrenamiento

Kimi K2 es un transformer MoE con atencion MLA (multi-head latent attention), una variante que comprime las representaciones de clave-valor para reducir el coste de memoria en contextos largos. La capa densa inicial se complementa con 60 capas MoE: cada token activa 8 de los 384 expertos mas 1 experto compartido, lo que resulta en 32B parametros activos sobre un total de 1T. La dimension oculta de atencion es de 7168 y cada experto tiene una dimension oculta de 2048, con 64 cabezas de atencion y vocabulario de 160K tokens.

El preentrenamiento se realizo sobre 15.5 billones de tokens con el optimizador Muon, en una variante denominada MuonClip que introduce tecnicas para resolver inestabilidades al escalar el optimizador a un modelo de 1T parametros. El modelo Instruct incorpora post-entrenamiento (la model card no detalla la composicion exacta de RLHF/DPO) y esta disenado como modelo de respuesta directa, sin modo de razonamiento extendido. La model card menciona actualizaciones del tokenizer (soporte de tokens especiales como `[EOS]`), del chat template y del system prompt por defecto en versiones de julio y agosto de 2025.

## Capacidades

- Generacion de texto conversacional multi-turno con contexto de 128K tokens.
- Razonamiento de nivel frontier en tareas de conocimiento, matematicas y codigo.
- Generacion y comprension de codigo en multiples lenguajes (evaluado en MultiPL-E, LiveCodeBench, OJBench).
- Tool calling / function calling, con soporte de mensajes con campo `name` y correccion de bugs en tool calls multi-turno.
- Capacidades agenticas: uso de herramientas, razonamiento multi-paso y resolucion autonoma de problemas.
- Modelo de "reflejo": respuestas directas sin cadenas de pensamiento largas (no es un modelo de thinking extendido).
- Capacidades multilingues: no se detallan idiomas concretos en la informacion disponible.
- Sin soporte declarado de vision ni audio en la informacion proporcionada.

## Casos de uso

- Agentes autonomos de resolucion de tareas: el modelo puede planificar y ejecutar secuencias multi-paso con tool calling, aprovechando sus 32B parametros activos para mantener latencia razonable pese al tamano total.
- Generacion de codigo en produccion: su rendimiento en LiveCodeBench v6 (53.7 Pass@1) y MultiPL-E (85.7) lo hace adecuado para asistentes de programacion integrados en IDE y pipelines de CI/CD.
- Atencion al cliente automatizada: gestiona conversaciones multi-turno con contexto largo (128K tokens) para mantener historial de cliente y documentacion de producto en la misma ventana.
- Automatizacion de tareas de oficina con herramientas: integracion con APIs externas, calendarios y sistemas de ticketing mediante function calling.
- Analisis de documentos extensos: resumen y extraccion de informacion sobre contratos, informes o bases de codigo que quepan en 128K tokens.
- Investigacion y prototipado de agentes: al ser un modelo abierto con pesos en safetensors y licencia permisiva (modified MIT), permite fine-tuning y experimentacion en entornos de investigacion.
- Razonamiento y matematicas asistidas: resolucion de problemas complejos con respuesta directa, sin coste adicional de tokens de razonamiento extendido.

## Benchmarks y rendimiento

Resultados de la variante Instruct segun la model card (Pass@1 salvo indicacion):

| Benchmark | Kimi K2 Instruct | DeepSeek-V3-0324 | Qwen3-235B-A22B (non-thinking) | Claude Sonnet 4 (sin thinking) | Claude Opus 4 (sin thinking) | GPT-4.1 | Gemini 2.5 Flash Preview (05-20) |
|---|---|---|---|---|---|---|---|
| LiveCodeBench v6 (Aug 24 - May 25) | 53.7 | 46.9 | 37.0 | 48.5 | 47.4 | 44.7 | 44.7 |
| OJBench | 27.1 | 24.0 | 11.3 | 15.3 | 19.6 | 19.5 | 19.5 |
| MultiPL-E | 85.7 | 83.1 | 78.2 | 88.6 | 89.6 | 86.7 | 85.6 |
| SWE-bench Verified | no disponible en la informacion | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

La model card incluye una imagen de resultados de evaluacion adicionales, pero los valores numericos no estan transcritos en el texto disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con 1T parametros totales en FP8 se requieren aproximadamente 1 TB de VRAM solo para pesos; en cuantizaciones de 4 bits el requisito baja a unos 500 GB, aun fuera del alcance de hardware de consumo.
- GPU recomendadas: clusters de multiples H100 (80 GB) o A100 (80 GB). Un despliegue en FP8 requiere del orden de 13-16 GPUs H100 de 80 GB solo para pesos, mas overhead de KV cache y activaciones.
- No cabe en GPU de consumo (RTX 4090, 24 GB) ni en configuraciones multi-GPU de gama alta para consumidor.
- Opciones de despliegue: vLLM, SGLang y TGI para servir el modelo completo; llama.cpp/Ollama no son viables para el modelo completo por el tamano, aunque podrian existir variantes cuantizadas agresivas no documentadas aqui.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros totales / activos | Contexto | Licencia | Rendimiento destacado |
|---|---|---|---|---|
| Kimi K2 Instruct | 1T / 32B | 128K | modified MIT | LiveCodeBench v6 53.7; MultiPL-E 85.7 |
| DeepSeek-V3-0324 | 671B / 37B (MoE) | 128K (segun version) | MIT (segun version) | LiveCodeBench v6 46.9; MultiPL-E 83.1 |
| Qwen3-235B-A22B | 235B / 22B (MoE) | 128K | Apache 2.0 | LiveCodeBench v6 37.0 (non-thinking); MultiPL-E 78.2 |
| Claude Sonnet 4 | no disponible (propietario) | no disponible | propietario | LiveCodeBench v6 48.5; MultiPL-E 88.6 |
| GPT-4.1 | no disponible (propietario) | no disponible | propietario | LiveCodeBench v6 44.7; MultiPL-E 86.7 |

Kimi K2 Instruct lidera en LiveCodeBench v6 y OJBench entre los modelos comparados en la tabla, y queda cerca de Claude Opus 4 y Sonnet 4 en MultiPL-E. Frente a DeepSeek-V3 y Qwen3, ofrece mayor numero de parametros totales y activos, con contexto equivalente.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la informacion disponible; como modelo entrenado sobre datos web a gran escala, es probable que herede sesgos de esos datos, pero no hay evaluacion publicada en la model card.
- Riesgo de alucinacion: no cuantificado en la informacion; los modelos de este tamano siguen siendo propensos a generar contenido plausible pero incorrecto, especialmente en tareas factuales.
- Limitaciones de contexto o idioma: contexto de 128K tokens; el soporte multilingue no esta detallado y no se especifican idiomas concretos.
- Licencia: "modified MIT" (modified-mit). No es una licencia MIT estandar; conviene revisar los terminos exactos del repositorio original de Moonshot AI antes de un uso comercial, ya que las licencias modificadas pueden incluir restricciones adicionales (por ejemplo, de atribucion o de uso).
- El repositorio analizado es un espejo no oficial con 0 descargas y 0 likes; no es la fuente canonica. Para produccion debe usarse el repositorio oficial de Moonshot AI (`moonshotai/Kimi-K2-Instruct`) y verificar la integridad de los pesos.
- Existe una version posterior, Kimi-K2-Instruct-0905, que el autor referencia como `new_version`; puede ser preferible para nuevos despliegues.
- El modelo es de tipo "reflejo" sin razonamiento extendido; para tareas que requieran cadenas de pensamiento largas puede ser necesario otro modelo o estrategias externas.
- El requisito de hardware (del orden de 1 TB de VRAM en FP8) hace inviable el despliegue en infraestructura pequena; el coste operativo es elevado.

## Enlaces

- Repositorio analizado (espejo no oficial): https://huggingface.co/ExclusiveMoviesOfficial/Kimi-K2-Instruct
- Repositorio oficial (referenciado en la model card): https://huggingface.co/moonshotai/Kimi-K2-Instruct
- Version posterior: https://huggingface.co/moonshotai/Kimi-K2-Instruct-0905
- Organizacion Moonshot AI en Hugging Face: https://huggingface.co/moonshotai
- Blog tecnico: https://moonshotai.github.io/Kimi-K2/
- Paper (tech report): https://github.com/MoonshotAI/Kimi-K2/blob/main/tech_report.pdf
- Repositorio GitHub: https://github.com/moonshotai/Kimi-K2
- Licencia: https://github.com/moonshotai/Kimi-K2/blob/main/LICENSE
- Chat: https://www.kimi.com
- Homepage: https://www.moonshot.ai
- Twitter: https://twitter.com/kimi_moonshot
- Discord: https://discord.gg/TYU2fdJykW
