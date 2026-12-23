# cortex-ai-acri/NOVA-Spark-7-950

## Resumen

NOVA-Spark-7-950 es un checkpoint experimental de la serie NOVA-Spark-7 desarrollada por Cortex AI, un proyecto independiente de IA open source. Se trata de un modelo multimodal any-to-any derivado de Google Gemma 4 E4B IT mediante fine-tuning y continued training sobre un corpus masivo de datasets de instrucciones, razonamiento, codigo, matematicas, agentes y escritura creativa. Cuenta con 7.996.156.490 parametros (~8B) y se distribuye en formato safetensors bajo licencia Apache 2.0.

El modelo se posiciona como un asistente versatil con enfasis declarado en razonamiento multi-paso, generacion y depuracion de codigo, function calling, flujos agenticos, matematicas, conocimiento cientifico y capacidades multilingues (kazajo, ruso e ingles). Su relevancia actual radica en ser un checkpoint abierto de ~8B que intenta cubrir simultaneamente tareas de codigo, agentes y multilingueismo con una huella de memoria moderada, aunque su naturaleza experimental y la ausencia de benchmarks publicados limitan su evaluacion objetiva.

El modelo se presenta como un "lost checkpoint" de la serie NOVA-Spark-7, con linaje que incluye NOVA-Spark-7-512, 650 y 825. El repositorio ocupa 16,0 GB y el pipeline declarado es any-to-any, lo que sugiere capacidades de entrada y salida multimodal heredadas de la base Gemma 4.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal any-to-any derivado de Gemma 4 E4B IT (detalles internos no disponibles) |
| Parametros totales | 7.996.156.490 (~8B) |
| Parametros activos | No aplica (no es MoE segun la informacion disponible) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos publicados en safetensors; cuantizaciones GGUF/AWQ no confirmadas) |
| Idiomas soportados | Kazajo, ruso, ingles (segun tags del autor); otros idiomas no confirmados |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Google Gemma 4 E4B IT, un transformer multimodal any-to-any, sobre el que Cortex AI ha aplicado fine-tuning y continued training a partir del checkpoint previo NOVA-Spark-7-825. No se dispone de informacion detallada sobre el numero total de tokens de entrenamiento, la composicion exacta del dataset ni si se aplicaron tecnicas de RLHF o DPO; la model card solo enumera los datasets utilizados.

El entrenamiento se ha realizado sobre un conjunto muy amplio de datasets publicos y sinteticos que cubren: destilaciones de razonamiento de modelos como Claude Opus 4.6, MiniMax-M3, GLM-5.2 y GPT-5.5; matematicas y razonamiento logico (OpenR1-Math-220k, NuminaMath-CoT, OpenMathReasoning, GSM8K, logical-puzzles-cot); function calling y uso de herramientas (Salesforce xlam, Glaive, Hermes, Synth-APIGen); agentes y terminal (Nemotron-SFT-Agentic-v2, Nemotron-Terminal-Corpus, SWE-smith-trajectories, AgentTrove); desarrollo web y frontend (Next.js Dataset, shadcn SFT, opus-4.6-frontend-development); escritura creativa y roleplay (OpusStories, WritingPrompts, gpt_roleplay_realm); ciencia (MegaScience, camel-ai physics/chemistry/biology); SQL y analisis de datos (synthetic_text_to_sql, sql-create-context, TableInstruct); y datos especificos de kazajo y ruso. La innovacion tecnica destacable es la combinacion de destilaciones de modelos frontera con datos multilingues de kazajo, un nicho poco cubierto en modelos abiertos de este tamano.

## Capacidades

- Generacion de texto y razonamiento multi-paso con explicaciones estructuradas.
- Resolucion de problemas matematicos y razonamiento logico (datasets de CoT y puzzles logicos en el entrenamiento).
- Generacion, depuracion y explicacion de codigo en multiples lenguajes, incluyendo trazas de depuracion.
- Soporte de function calling y tool use con salidas estructuradas.
- Flujos agenticos: uso de terminal, tareas multi-paso y trayectorias de agentes de codigo.
- Desarrollo web y frontend (Next.js, shadcn).
- SQL y comprension de tablas para analisis de datos.
- Capacidades multilingues en kazajo, ruso e ingles.
- Escritura creativa y roleplay.
- Conocimiento cientifico (fisica, quimica, biologia) y tareas educativas.
- Capacidades any-to-any heredadas de Gemma 4 (entrada/salida multimodal), aunque no se detallan modalidades concretas.
- Se mencionan etiquetas think en la model card (modo de razonamiento explicito), sin especificarse el formato exacto.

## Casos de uso

- Asistente de programacion en produccion: el modelo puede generar y depurar codigo, explicar errores y proponer parches gracias a su entrenamiento sobre trazas de depuracion (SWE-smith, fable-5-coding-and-debugging-traces) y su soporte de tool calling para integrarse en pipelines de CI/CD.
- Agentes de terminal y automatizacion de tareas: con entrenamiento especifico en Nemotron-Terminal-Corpus y trayectorias agenticas, puede ejecutar comandos estructurados y encadenar pasos en entornos de shell.
- Atencion al cliente multilingue en kazajo y ruso: es uno de los pocos modelos abiertos de ~8B con datos especificos de kazajo (kazakh-instruction-v2, alpaca_kazakh_taco, kazparc), adecuado para despliegues en mercados de Asia Central.
- Generacion de consultas SQL y analisis de tablas: entrenado con synthetic_text_to_sql, sql-create-context y TableInstruct, puede traducir preguntas en lenguaje natural a SQL y razonar sobre esquemas tabulares.
- Tutoria educativa en matematicas y ciencias: los datasets de CoT matematico (OpenR1, NuminaMath, OpenMathReasoning) y ciencia (MegaScience, camel-ai) lo hacen util para explicaciones paso a paso en entornos educativos.
- Desarrollo web asistido: con datos de Next.js, shadcn y frontend-development, puede generar componentes y estructuras de aplicaciones web.
- Escritura creativa y roleplay: los datasets de OpusStories, WritingPrompts y gpt_roleplay_realm permiten usarlo en generacion narrativa y personajes conversacionales.
- Orquestacion de herramientas via API: con function calling entrenado sobre xlam, Glaive y Hermes, puede actuar como capa de enrutamiento de llamadas a APIs en sistemas agenticos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16/BF16: aproximadamente 16 GB solo para pesos (8B parametros), mas overhead de KV cache; se recomienda GPU con 24 GB o mas.
- En cuantizacion de 8 bits: ~8-9 GB de VRAM, viable en RTX 4090 (24 GB) y RTX 3090.
- En cuantizacion de 4 bits (si se genera GGUF, no confirmado): ~5-6 GB, viable en GPUs consumer de 8-12 GB como RTX 4070 o RTX 3060 12 GB.
- GPU recomendadas para produccion: A100 40/80 GB, H100, L40S; para desarrollo: RTX 4090, RTX A6000.
- Opciones de despliegue: transformers (libreria declarada); vLLM, TGI, llama.cpp u Ollama no estan confirmados en la informacion disponible, aunque el formato safetensors es compatible con vLLM y TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| NOVA-Spark-7-950 | ~8B | No disponible | Apache 2.0 | Checkpoint experimental, multilingue kazajo/ruso/ingles, any-to-any |
| google/gemma-4-E4B-it | ~4B efectivos (E4B) | No disponible | Gemma terms (no Apache) | Modelo base del que deriva; licencia mas restrictiva |
| Qwen2.5-7B-Instruct | ~7,6B | 128K | Apache 2.0 | Referencia abierta en codigo y multilingue, sin kazajo especifico |
| Llama 3.1 8B Instruct | ~8B | 128K | Llama Community License | Fuerte en ingles y codigo, cobertura limitada de kazajo |

La comparativa se basa en caracteristicas publicas de los modelos citados; no hay datos de rendimiento de NOVA-Spark-7-950 para contrastar empíricamente.

## Limitaciones y advertencias

- Modelo experimental y checkpoint intermedio ("lost checkpoint") de una serie en desarrollo: no se garantiza estabilidad ni calidad consistente en produccion.
- Ausencia total de benchmarks publicados: no hay evidencia cuantitativa de rendimiento frente a alternativas.
- Riesgo de alucinacion inherente a modelos de ~8B fine-tuned sobre destilaciones sinteticas de modelos frontera; los datos de destilacion pueden introducir sesgos y errores de los modelos profesores.
- Longitud de contexto no documentada: no se puede planificar su uso en tareas de contexto largo sin verificacion previa.
- Cobertura multilingue declarada limitada a kazajo, ruso e ingles; el rendimiento en castellano u otros idiomas no esta verificado.
- Capacidades any-to-any declaradas por el pipeline tag pero sin documentacion de modalidades concretas (vision, audio); deben validarse antes de asumirlas.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base Gemma 4 tiene sus propios terminos que pueden imponer condiciones adicionales; conviene revisar la compatibilidad.
- El repositorio tiene 61 descargas y 0 likes en el momento de la consulta: comunidad muy reducida, sin validacion externa.
- El formato de prompt y las etiquetas think no estan documentados en detalle, lo que puede complicar la integracion en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cortex-ai-acri/NOVA-Spark-7-950
- Organizacion Cortex AI Nova: https://huggingface.co/cortex-ai-nova
- Checkpoint previo NOVA-Spark-7-825: https://huggingface.co/cortex-ai-nova/NOVA-Spark-7-825
- Checkpoint NOVA-Spark-7-650: https://huggingface.co/cortex-ai-nova/NOVA-Spark-7-650
- Checkpoint NOVA-Spark-7-512: https://huggingface.co/cortex-ai-nova/NOVA-Spark-7-512
- Modelo base Google Gemma 4 E4B IT: https://huggingface.co/google/gemma-4-E4B-it
