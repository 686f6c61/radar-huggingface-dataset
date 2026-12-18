# cortex-ai-nova/NOVA-Spark-7-950

## Resumen

NOVA-Spark-7-950 es un checkpoint experimental de la serie NOVA-Spark-7 desarrollada por Cortex AI (cortex-ai-nova), un proyecto independiente de IA. Se trata de un ajuste fino y entrenamiento continuado sobre Google Gemma 4 E4B IT, con 7.996.156.490 parametros totales y un pipeline declarado como any-to-any, lo que sugiere soporte multimodal de entrada y salida. El modelo se distribuye en formato transformers/safetensors con licencia Apache 2.0.

La propuesta del modelo es cubrir un abanico amplio de tareas: razonamiento, matematicas, programacion y depuracion, desarrollo web, SQL, analisis de datos, comprension de tablas, escritura creativa, roleplay, y flujos agente con function calling y uso de terminal. El entrenamiento se apoya en una mezcla muy extensa de datasets, muchos de ellos destilados de trazas de modelos como Claude Opus, GPT-5.x, GLM y MiniMax, junto con datasets especificos de kazajo y ruso, lo que indica un enfasis multilingue en esas lenguas ademas del ingles.

Es relevante ahora porque representa un ejemplo de fine-tuning comunitario agresivo sobre una base Gemma 4 de ~8B, con cobertura declarada de agentes y tool use, y porque la serie NOVA-Spark-7 publica checkpoints incrementales (512, 650, 825 y 950) que permiten seguir la evolucion del entrenamiento. No obstante, el propio autor lo etiqueta como experimental y no se han publicado benchmarks en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (base Google Gemma 4 E4B IT); detalles internos no disponibles |
| Parametros totales | 7.996.156.490 (~8B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; el repo ocupa 16,0 GB) |
| Idiomas soportados | kazajo, ruso e ingles (segun tags y datasets); lista oficial no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo parte de Google Gemma 4 E4B IT y se ha sometido a ajuste fino y entrenamiento continuado a partir del checkpoint previo cortex-ai-nova/NOVA-Spark-7-825. La model card no detalla la arquitectura interna (numero de capas, atencion, tipo de positional encoding ni si hay componentes de vision), por lo que esos datos no estan disponibles. El pipeline declarado es any-to-any, lo que sugiere que la base Gemma 4 E4B IT aporta capacidades multimodales de entrada y salida, aunque no se especifica el mecanismo.

El entrenamiento combina una mezcla muy amplia de datasets: trazas de razonamiento y codigo destiladas de modelos propietarios y abiertos (Claude Opus 4.5/4.6, GPT-5.5/5.6, GLM-5.x, MiniMax-M3, Fable-5), datasets de matematicas y logica (OpenR1-Math-220k, NuminaMath-CoT, OpenMathReasoning, GSM8K, puzzles logicos), function calling y agentes (xLAM, Glaive Function Calling v2, Hermes Function Calling, Synth-APIGen, Nemotron-SFT-Agentic-v2, Nemotron-Terminal-Corpus, SWE-smith trajectories, AgentTrove), desarrollo web (Next.js, shadcn, frontend traces), SQL y tablas (synthetic_text_to_sql, sql-create-context, TableInstruct), ciencia (MegaScience, camel-ai physics/chemistry/biology), escritura creativa y roleplay (OpusStories, WritingPrompts, gpt_roleplay_realm), y datos en kazajo y ruso (kazakh-instruction-v2, alpaca_kazakh_taco, kazparc, ru-instruct, Helio Reasoning RU, GrandMaster-PRO). No se indica el numero total de tokens de entrenamiento, la composicion exacta ni si se aplico RLHF, DPO o RLVR, aunque la presencia de datasets de trazas de razonamiento sugiere SFT sobre cadenas de pensamiento. Tampoco se documentan innovaciones tecnicas propias (decodificacion especulativa, atencion lineal, etc.).

## Capacidades

- Generacion de texto y razonamiento multi-paso con explicaciones estructuradas.
- Resolucion de problemas matematicos y logicos, incluyendo puzzles y tareas de CoT.
- Generacion, depuracion y explicacion de codigo en varios lenguajes, con enfasis en JavaScript, SQL y desarrollo web.
- Desarrollo frontend: HTML, CSS, JavaScript, Next.js y componentes shadcn.
- Uso de terminal y tareas orientadas a linea de comandos (segun datasets de terminal corpus y coding agent workflows).
- Function calling y tool use estructurado, con seleccion de herramientas y generacion de acciones.
- Flujos agente multi-paso y razonamiento encadenado con etiquetas think (la model card menciona el modo de razonamiento).
- Analisis de datos, consultas SQL y comprension de tablas.
- Escritura creativa, roleplay y narrativa multi-turno.
- Conocimiento cientifico en fisica, quimica y biologia.
- Capacidades multilingues en kazajo, ruso e ingles.
- Pipeline any-to-any: posible soporte multimodal de entrada y salida (no detallado en la model card).

## Casos de uso

- Asistente de programacion en produccion: el modelo puede generar y depurar codigo, explicar errores y proponer parches; su entrenamiento con trazas de depuracion y SWE-smith lo hace adecuado para integrarse en flujos de revision de codigo y CI/CD con function calling.
- Agente de terminal automatizado: gracias a los datasets de terminal corpus y agentic coding, puede generar comandos, interpretar salidas y encadenar acciones en entornos controlados.
- Desarrollo frontend asistido: con datos de Next.js, shadcn y trazas de desarrollo frontend, puede generar componentes, corregir estilos y resolver problemas de maquetacion en HTML/CSS/JS.
- Analisis de datos y SQL: puede traducir preguntas en lenguaje natural a consultas SQL, interpretar esquemas y razonar sobre tablas, util en herramientas de BI y notebooks.
- Atencion al cliente multilingue en kazajo y ruso: su cobertura de datasets en esas lenguas permite conversaciones multi-turno y respuestas en idioma local, aunque la longitud de contexto no esta documentada.
- Tutoria educativa en matematicas y ciencias: con datasets de OpenMathReasoning, MegaScience y camel-ai, puede explicar conceptos paso a paso y resolver ejercicios con CoT.
- Escritura creativa y roleplay: los datasets de OpusStories y gpt_roleplay_realm lo orientan a narrativa y personajes, util en plataformas de entretenimiento conversacional.
- Automatizacion de flujos con APIs: el soporte de function calling y Synth-APIGen permite orquestar llamadas a herramientas y APIs estructuradas en pipelines internos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial. Como referencia orientativa para un modelo de ~8B en safetensors, la inferencia en BF16 requiere del orden de 16 GB de VRAM; en cuantizacion de 8 bits, alrededor de 8-9 GB; en 4 bits, alrededor de 5-6 GB. Estas cifras son estimaciones genericas y no estan confirmadas por el autor.
- GPU recomendadas: no especificadas. Por tamano, cabria en A100 40/80 GB, H100, L40S y RTX 4090 (24 GB) en BF16; en consumer de 12-16 GB requeriria cuantizacion.
- Cabe en consumer GPU: previsiblemente si en RTX 4090 en BF16 y en GPUs de 8-12 GB con cuantizacion, aunque no hay datos oficiales.
- Opciones de despliegue: al publicarse en transformers/safetensors, es compatible con vLLM, TGI y transformers; para llama.cpp/Ollama seria necesario convertir a GGUF, lo cual no esta documentado. El tag endpoints_compatible sugiere compatibilidad con Hugging Face Inference Endpoints.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NOVA-Spark-7-950 | ~8B | no disponible | sin benchmarks publicados | Apache 2.0 | Hugging Face |
| google/gemma-4-E4B-it (base) | ~8B (E4B) | no disponible | no disponible en esta ficha | Gemma Terms (no confirmado aqui) | Hugging Face |
| NOVA-Spark-7-825 (checkpoint previo) | ~8B | no disponible | sin benchmarks publicados | Apache 2.0 | Hugging Face |
| Llama 3.1 8B Instruct | 8B | 128K | benchmarks publicos del autor | Llama Community License | Hugging Face |

La comparativa con alternativas de la misma categoria es limitada porque no hay benchmarks publicados para NOVA-Spark-7-950 ni datos de contexto. Los checkpoints previos de la misma serie (512, 650, 825) son los comparables mas directos, pero tampoco publican metricas. Frente a Llama 3.1 8B Instruct, NOVA-Spark-7-950 declara una cobertura mas amplia de agentes, terminal y multilingue kazajo/ruso, pero carece de datos verificables de rendimiento.

## Limitaciones y advertencias

- Modelo etiquetado como experimental por el propio autor; no apto para produccion sin evaluacion previa.
- Ausencia total de benchmarks publicados: no hay evidencia cuantitativa de rendimiento en MMLU, HumanEval, GSM8K ni tareas agenticas.
- Riesgo de alucinacion no cuantificado; el entrenamiento con trazas destiladas de modelos propietarios puede propagar errores y estilos de esos modelos.
- Sesgos conocidos no documentados; la mezcla de datasets incluye fuentes sinteticas y destiladas cuya calidad y sesgos no se detallan.
- Longitud de contexto no disponible, lo que impide planificar casos de uso con ventanas largas.
- Cobertura multilingue declarada solo para kazajo, ruso e ingles; el resto de idiomas no esta garantizado.
- Licencia Apache 2.0 permite uso comercial, pero al derivar de Gemma 4 E4B IT conviene verificar las condiciones de la licencia base de Google, que no se detallan en la informacion disponible.
- El repo ocupa 16,0 GB, coherente con pesos en BF16; no se ofrecen versiones cuantizadas oficiales.
- El pipeline any-to-any sugiere multimodalidad, pero no se documentan capacidades concretas de vision, audio o video.
- Numero de descargas 0 y solo 2 likes en el momento de la consulta: modelo muy reciente y sin validacion comunitaria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cortex-ai-nova/NOVA-Spark-7-950
- Checkpoint previo NOVA-Spark-7-825: https://huggingface.co/cortex-ai-nova/NOVA-Spark-7-825
- Checkpoint NOVA-Spark-7-650: https://huggingface.co/cortex-ai-nova/NOVA-Spark-7-650
- Checkpoint NOVA-Spark-7-512: https://huggingface.co/cortex-ai-nova/NOVA-Spark-7-512
- Organizacion Cortex AI: https://huggingface.co/cortex-ai-nova
- Modelo base: https://huggingface.co/google/gemma-4-E4B-it
