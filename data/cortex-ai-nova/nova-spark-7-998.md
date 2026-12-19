# cortex-ai-nova/NOVA-Spark-7-998

## Resumen

NOVA-Spark-7-998 es un modelo de lenguaje de 8.000 millones de parametros (7.996.156.490 pesos segun los metadatos del Hub) publicado por el usuario cortex-ai-nova bajo licencia Apache 2.0. Se trata de un ajuste fino (fine-tune) del modelo base cortex-ai-nova/NOVA-Spark-7-997, con arquitectura de la familia Gemma 4 segun la etiqueta `gemma4` del repositorio, y pesos en formato safetensors. El repositorio ocupa 16,0 GB, lo que sugiere pesos en precision bf16/fp16 sin cuantizar.

El modelo esta orientado al razonamiento explicito (chain-of-thought), la resolucion de problemas matematicos y logicos, la generacion de codigo y el uso de herramientas (function calling y agentes). Su mezcla de datos de ajuste supervisado (SFT) combina decenas de miles de trazas de razonamiento destiladas de modelos propietarios y abiertos (Claude, GPT, Gemini, MiniMax, GLM, Kimi, Qwen, entre otros), junto con datasets clasicos de matematicas, codigo, instrucciones generales, derecho, medicina y finanzas.

Es relevante porque ejemplifica la tendencia de 2025-2026 de modelos pequenos (rango 7-8B) altamente especializados en razonamiento y agentes, entrenados mediante destilacion masiva de trazas CoT y publicados con licencia permisiva. No obstante, la ficha del modelo no aporta datos verificables de evaluacion, contexto, idiomas ni detalles de entrenamiento, por lo que su rendimiento real no puede confirmarse a partir de la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de la familia Gemma 4 (etiqueta `gemma4`); detalles internos no disponibles |
| Parametros totales | 7.996.156.490 (~8B) |
| Parametros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos publicados en safetensors, presumiblemente bf16/fp16) |
| Idiomas soportados | No disponibles en metadatos; los datasets de entrenamiento incluyen ingles, ruso, kazajo, turco, chino, portugues, ucraniano y arabe |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Modelo base | cortex-ai-nova/NOVA-Spark-7-997 |
| Tamano del repositorio | 16,0 GB |
| Pipeline | No disponible |
| Fecha de creacion | 2026-12-18 |

## Arquitectura y entrenamiento

La arquitectura corresponde a la familia Gemma 4, segun la etiqueta del repositorio, con aproximadamente 8.000 millones de parametros. No se dispone de informacion sobre el numero de capas, dimensiones de atencion, mecanismo de atencion (estandar o lineal), uso de GQA/MQA ni longitud de contexto nativa. Tampoco se documenta si el modelo emplea un modo de razonamiento explicito con etiquetas think (la model card no lo menciona de forma directa, aunque la mezcla de datos apunta a entrenamiento con trazas CoT).

El entrenamiento es un ajuste fino supervisado (SFT) sobre NOVA-Spark-7-997. La mezcla de datos incluye mas de 180 datasets, entre los que destacan: trazas de razonamiento destiladas de modelos como Claude Opus 4.6/4.7, GPT-5.5/5.6, Gemini 2.5 Flash, MiniMax M2.1/M3, GLM 5.1/5.2, Kimi K2.5 y Qwen 3.7 Max; datasets matematicos (NuminaMath, OpenR1-Math-220k, OpenMathReasoning, GSM8K, Orca-Math, s1K-1.1); datasets de codigo y agentes de programacion (Magicoder, CodeFeedback, SWE-smith trajectories, AgentTrove, Dojo-Synthetic-SFT); datasets de function calling (xLAM, Glaive, Hermes, Synth-APIGen); y datasets de instrucciones generales (Tulu 3, FineTome-100k, Magpie-Pro, SmolTalk, Dolly, Aya). Tambien se incluyen dominios especializados como derecho, medicina, finanzas y ciencia, y datasets multilingues en ruso, kazajo, turco, chino, portugues y ucraniano.

No se documenta si hubo fases de RLHF, DPO, RLVR u optimizacion con recompensas verificables tras el SFT, ni el numero total de tokens de entrenamiento, ni la composicion exacta de la mezcla final.

## Capacidades

- Generacion de texto y razonamiento explicito (chain-of-thought), segun el sesgo de la mezcla de datos hacia trazas de razonamiento.
- Resolucion de problemas matematicos de nivel escolar y olimpiada, con datasets especificos de GSM8K, NuminaMath y OpenMathReasoning.
- Razonamiento logico y deductivo, con datasets de puzzles logicos y logica digital.
- Generacion y depuracion de codigo en multiples lenguajes (Python, JavaScript, etc.), con datos de Magicoder, CodeFeedback, SWE-smith y trazas de depuracion.
- Soporte de tool calling / function calling, con datasets como xLAM-60k, Glaive-v2, Hermes function calling y Synth-APIGen.
- Capacidades agenticas y de razonamiento multi-paso, con datasets de agentes (AgentTrove, Nemotron-SFT-Agentic, Nemotron-Terminal-Corpus, Jupyter agent).
- Capacidades multilingues parciales: los datasets incluyen ruso, kazajo, turco, chino, portugues, ucraniano y arabe, aunque no se documenta el nivel de competencia por idioma.
- Dominios especializados: derecho, medicina, finanzas y ciencia, con datasets dedicados en la mezcla.
- No se documenta soporte de vision, audio, modo thinking explicito ni capacidades multimodales.

## Casos de uso

- Asistente de resolucion de problemas matematicos: el modelo puede generar soluciones paso a paso para problemas de algebra, calculo y olimpiadas, apoyandose en la mezcla de NuminaMath, OpenMathReasoning y GSM8K. Adecuado para tutoria educativa o generacion de problemas resueltos.
- Generacion de codigo en pipelines de CI/CD: con soporte de function calling y datos de depuracion (SWE-smith, CodeFeedback), puede integrarse en herramientas que generan parches, tests o revisiones de codigo automatizadas.
- Agente de terminal y automatizacion de tareas: los datasets Nemotron-Terminal-Corpus y AgentTrove sugieren capacidad para agentes que ejecutan comandos y encadenan pasos multi-turno en entornos de desarrollo.
- Atencion al cliente automatizada: la mezcla incluye Bitext customer support y datasets de conversacion multi-turno (SmolTalk, everyday-conversations), lo que permite construir chatbots de soporte con contexto conversacional; la longitud de contexto real no esta documentada.
- Extraccion y resumen de documentos: los datasets de summarization (CNN/DailyMail, XSum, SAMSum) y QA (SQuAD, HotpotQA, TriviaQA) permiten tareas de resumen y respuesta extractiva sobre textos.
- Asistencia juridica y administrativa: los datasets legales (ALIA es-legal, legal-llama2, Nigeria tax law, entre otros) permiten generar borradores o clasificar clausulas, siempre con supervision humana por el riesgo de alucinacion.
- Razonamiento financiero y analisis de datos: el dataset financial-reasoning-cot-r1 y Finance-Instruct-500k permiten tareas de analisis de estados financieros o generacion de informes estructurados.
- Traduccion y procesamiento multilingue en ruso, kazajo, turco y portugues: los datasets especificos de estos idiomas permiten tareas de traduccion o generacion en esas lenguas, aunque sin garantia de calidad uniforme.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye tablas de MMLU, HumanEval, GSM8K, MATH ni evaluaciones comparativas. No se dispone de datos verificables de rendimiento.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16/fp16: aproximadamente 16 GB solo para pesos, mas overhead de KV cache y activaciones; en la practica se recomienda al menos 18-20 GB para contexto corto.
- Cuantizacion en 8 bits (int8): aproximadamente 8-9 GB de VRAM, apta para GPUs consumer de gama alta.
- Cuantizacion en 4 bits (GGUF Q4_K_M): aproximadamente 4,5-5,5 GB de VRAM, apta para RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070, RTX 4090 y similares.
- GPU recomendadas: A100 40/80 GB, H100, L40S para produccion en bf16; RTX 4090 (24 GB) para bf16 con contexto moderado; RTX 3090/4080/4070 Ti para cuantizacion 8 bits; GPUs consumer de 8-12 GB para cuantizacion 4 bits.
- Opciones de despliegue: vLLM y TGI para servido en bf16/fp16; llama.cpp, Ollama y LM Studio para cuantizacion GGUF; transformers con bitsandbytes para cuantizacion en carga. No se documenta compatibilidad explicita con estos frameworks, pero el formato safetensors y la arquitectura Gemma 4 son compatibles con el ecosistema estandar.
- Latencia y throughput estimados: no disponibles. No se han publicado mediciones.

## Comparativa con modelos similares

No se dispone de datos de benchmarks del modelo, por lo que la comparativa se limita a caracteristicas estructurales. Alternativas de la misma categoria (7-8B, orientadas a razonamiento y agentes):

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| NOVA-Spark-7-998 | ~8B | No disponible | Apache 2.0 | Fine-tune de NOVA-Spark-7-997, mezcla masiva de CoT destilado |
| Qwen2.5-7B-Instruct | 7,6B | 128K | Apache 2.0 | Referencia abierta en 7B con contexto largo y buen soporte de tool calling |
| Llama 3.1 8B Instruct | 8B | 128K | Llama 3.1 Community License | Ampliamente soportado, restricciones de uso comercial |
| DeepSeek-R1-Distill-Qwen-7B | 7,6B | 128K | MIT | Destilado de razonamiento, referencia en matematicas y logica |
| Gemma 2 9B | 9,2B | 8K | Gemma Terms of Use | Base de la familia, contexto corto y licencia no Apache |

La comparativa de rendimiento no puede realizarse al no existir benchmarks publicados para NOVA-Spark-7-998.

## Limitaciones y advertencias

- Ausencia total de benchmarks y evaluaciones: no hay evidencia publicada de calidad, por lo que no se recomienda su uso en produccion sin evaluacion propia.
- Riesgo elevado de alucinacion: el modelo se ha ajustado con trazas destiladas de modelos propietarios, lo que puede propagar errores y sesgos de esos modelos, especialmente en dominios especializados (derecho, medicina, finanzas).
- Sesgos conocidos: no documentados por el autor, pero la mezcla de datasets de origenes muy diversos (incluidos datasets sinteticos y destilados) puede introducir sesgos linguisticos y culturales no controlados.
- Idiomas: no se declara oficialmente el conjunto de idiomas soportados; aunque los datasets incluyen varios idiomas, no hay garantia de calidad en castellano ni en otros idiomas distintos del ingles.
- Contexto: no se documenta la longitud de contexto, lo que impide planificar aplicaciones que requieran ventanas largas.
- Licencia Apache 2.0: permite uso comercial, pero el modelo base (NOVA-Spark-7-997) y la arquitectura Gemma 4 pueden estar sujetos a terminos adicionales de Google que deben verificarse antes de uso comercial.
- Modelo con 0 descargas y 0 likes en el Hub en el momento de la consulta: no hay evidencia de uso comunitario ni de validacion externa.
- Fecha de creacion en 2026 y mezcla de datasets con nombres de modelos que pueden no existir publicamente: conviene verificar la procedencia real de los datos antes de confiar en las capacidades declaradas.
- No se documenta si el modelo tiene modo de razonamiento explicito con etiquetas think; el comportamiento en ese aspecto debe probarse empiricamente.

## Enlaces

- Hugging Face: https://huggingface.co/cortex-ai-nova/NOVA-Spark-7-998
- Modelo base: https://huggingface.co/cortex-ai-nova/NOVA-Spark-7-997
- No se han encontrado papers, blogs, repositorios ni demos adicionales en la informacion proporcionada.
