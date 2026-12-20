# cortex-ai-acri/Project-Spark-7-Ch-950

## Resumen

Project-Spark-7-Ch-950 (etiquetado internamente como NOVA-Spark-7-950) es un checkpoint experimental de la serie NOVA-Spark-7 desarrollada por Cortex AI, obtenido mediante ajuste fino y entrenamiento continuado sobre Google Gemma 4 E4B IT y sobre el checkpoint previo NOVA-Spark-7-825. El modelo se publica como un checkpoint fusionado (merged) en formato safetensors, con aproximadamente 8.000 millones de parametros totales y licencia Apache 2.0.

El objetivo declarado del proyecto es construir un asistente versatil que cubra razonamiento, matematicas, programacion, tareas agenticas con function calling, conocimiento cientifico, escritura creativa y comunicacion multilingue (kazajo, ruso e ingles). El entrenamiento se apoya en una mezcla muy amplia de datasets publicos de SFT, trazas de razonamiento destiladas de modelos frontier, datos de codigo y depuracion, function calling, agentes de terminal, SQL y comprension de tablas.

Su relevancia practica radica en que ofrece un modelo de ~8B con soporte multimodal (pipeline any-to-any, image-text-to-text), capacidad de tool use y cobertura trilingue en un paquete desplegable en una unica GPU de consumo con cuantizacion. No obstante, se trata de un checkpoint experimental con muy pocas descargas y sin resultados de benchmarks publicados, por lo que debe evaluarse con cautela antes de llevarlo a produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer derivada de Gemma 4 E4B IT (familia Gemma 4); detalles internos no disponibles |
| Parametros totales | 7.996.156.490 (~8,0B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible en la model card (compatible con cuantizacion estandar de safetensors a GGUF/AWQ/GPTQ por herramientas externas) |
| Idiomas soportados | kazajo, ruso, ingles (segun tags de la model card; el campo de idiomas del Hub aparece como no disponible) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (libreria transformers) |
| Tamano del repo | 16,0 GB |
| Pipeline | any-to-any (image-text-to-text) |
| Modelos base | google/gemma-4-E4B-it, cortex-ai-nova/NOVA-Spark-7-825 |
| Fecha de creacion | 2026-12-17 |
| Ultima actualizacion | 2026-12-20 |

## Arquitectura y entrenamiento

La arquitectura corresponde a la familia Gemma 4 en su variante E4B IT, es decir, un transformer multimodal de aproximadamente 8.000 millones de parametros totales con capacidad de entrada imagen-texto y salida de texto. El modelo se ha producido por ajuste fino y entrenamiento continuado en cadena: parte de Gemma 4 E4B IT, pasa por los checkpoints NOVA-Spark-7-512, 650 y 825, y culmina en el 950 aqui descrito. El checkpoint esta fusionado (merged), por lo que se distribuye como pesos finales listos para inferencia y no como adaptadores separados.

El entrenamiento se ha realizado sobre una mezcla muy extensa de datasets SFT y de trazas de razonamiento. Destacan conjuntos de destilacion de modelos frontier (Opus 4.6, Fable 5, GPT 5.5/5.6, GLM 5.x, MiniMax M3), datos de codigo y depuracion (SWE-smith, trazas de coding agents, frontend Next.js y shadcn), function calling y agentes (xLAM, Glaive, Hermes, Nemotron-SFT-Agentic, Nemotron-Terminal-Corpus, AgentTrove), matematicas y logica (OpenR1-Math-220k, NuminaMath-CoT, OpenMathReasoning, GSM8K, puzzles logicos), ciencia (MegaScience, camel-ai physics/chemistry/biology), SQL y tablas (synthetic_text_to_sql, TableInstruct), escritura creativa y roleplay, y datos especificos en kazajo y ruso. No se documenta el numero total de tokens, la composicion exacta de la mezcla, ni si se aplicaron fases de RLHF, DPO o RLVR. Tampoco se describe ninguna innovacion tecnica propia mas alla del pipeline de entrenamiento continuado y la fusion de checkpoints.

## Capacidades

- Generacion de texto y conversacion multi-turno en ingles, ruso y kazajo.
- Razonamiento multi-paso, resolucion de problemas matematicos y logicos, y explicaciones estructuradas.
- Generacion, depuracion y explicacion de codigo; asistencia en desarrollo de software y tareas orientadas a terminal.
- Function calling y tool use estructurado, con seleccion de herramientas y encadenamiento de llamadas.
- Flujos agenticos multi-paso, incluidos patrones de agente de codigo y de terminal.
- Trabajo con SQL, analisis de datos y comprension de tablas.
- Comprension de imagenes y texto (pipeline image-text-to-text / any-to-any).
- Conocimiento cientifico (fisica, quimica, biologia) y tareas educativas.
- Escritura creativa, roleplay y generacion de historias.
- Modo de razonamiento con etiquetas think, segun los datasets de trazas CoT empleados en el entrenamiento.

## Casos de uso

- Asistente de programacion en IDE: el modelo puede generar y depurar codigo, explicar errores y proponer parches, aprovechando las trazas de coding agents y SWE-smith incluidas en el entrenamiento para seguir flujos de edicion y verificacion.
- Agente de terminal automatizado: con soporte de tool calling y datos de Nemotron-Terminal-Corpus, puede encadenar comandos, interpretar salidas y decidir el siguiente paso en tareas de administracion o build.
- Atencion al cliente multilingue en kazajo, ruso e ingles: cubre conversaciones multi-turno en los tres idiomas del modelo, util para mercados de Asia Central y Europa del Este.
- Analisis de datos conversacional: genera consultas SQL y razona sobre tablas, apoyandose en los datasets de text-to-SQL y TableInstruct para responder preguntas sobre datos estructurados.
- Tutoria educativa de matematicas y ciencias: explica paso a paso problemas de fisica, quimica, biologia y matematicas, con modo de razonamiento visible mediante etiquetas think.
- Generacion de codigo frontend: puede producir componentes Next.js y shadcn a partir de descripciones, gracias a los datasets especificos de frontend y diseno de componentes.
- Escritura creativa y roleplay: genera narrativa, dialogos de personaje y continuaciones de historia con consistencia de estilo, entrenado con datasets de creative writing y roleplay.
- Asistente multimodal de descripcion de imagenes: al ser un modelo image-text-to-text, puede generar pies de foto y respuestas sobre imagenes, aunque esta capacidad es secundaria frente a las tareas de texto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas de MMLU, HumanEval, GSM8K ni de ningun otro conjunto de evaluacion, ni comparaciones cuantitativas con modelos similares.

## Requisitos de hardware

- VRAM estimada para inferencia: alrededor de 16 GB en fp16/bf16 para los ~8B parametros; aproximadamente 8-9 GB en cuantizacion de 8 bits y 4-5 GB en cuantizacion de 4 bits.
- GPU recomendadas: A100 40GB, H100 o L40S para despliegue en fp16 con contexto largo y batch alto; RTX 4090 (24 GB) o RTX 3090 (24 GB) para inferencia en fp16/bf16 con batch moderado.
- Cabe en GPU de consumo: si, en tarjetas de 24 GB (RTX 3090, RTX 4090) en fp16/bf16, y en tarjetas de 8-12 GB (RTX 3060 12GB, RTX 4070) usando cuantizacion de 4 u 8 bits.
- Opciones de despliegue: transformers (libreria declarada), vLLM y TGI para servido en produccion, llama.cpp y Ollama si se convierte a GGUF, y endpoints compatibles del Hub (endpoints_compatible en los tags).
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Project-Spark-7-Ch-950 | ~8,0B | no disponible | Apache 2.0 | Checkpoint experimental, multimodal, trilingue (kazajo/ruso/ingles), sin benchmarks publicados |
| google/gemma-4-E4B-it | ~8B (E4B) | no disponible | Gemma Terms of Use (no disponible en detalle) | Modelo base de Google; el checkpoint Spark-7 parte de el |
| cortex-ai-nova/NOVA-Spark-7-825 | ~8B | no disponible | Apache 2.0 | Checkpoint anterior de la misma serie; base directa del 950 |
| NOVA-Spark-7-650 / 512 | ~8B | no disponible | Apache 2.0 | Checkpoints anteriores de la linea de desarrollo |

La comparacion cuantitativa de rendimiento no esta disponible porque ningun checkpoint de la serie publica resultados de benchmarks.

## Limitaciones y advertencias

- Checkpoint experimental y "lost-checkpoint" segun la propia model card: no debe asumirse estabilidad ni calidad de produccion.
- Ausencia total de benchmarks publicados: no hay evidencia cuantitativa de su rendimiento frente a Gemma 4 E4B IT ni frente a otros modelos de ~8B.
- Riesgo de alucinacion elevado al estar entrenado con trazas CoT destiladas de modelos frontier, que pueden inducir razonamientos plausibles pero incorrectos.
- Cobertura multilingue limitada a kazajo, ruso e ingles; el comportamiento en castellano u otros idiomas no esta documentado ni garantizado.
- La longitud de contexto no esta publicada; no debe asumirse la ventana maxima de Gemma 4 sin verificacion empirica.
- Licencia Apache 2.0 declarada, pero el modelo deriva de Gemma 4 E4B IT, cuyos terminos de uso pueden imponer condiciones adicionales; conviene revisar la compatibilidad antes de uso comercial.
- Sesgos no evaluados: al mezclar datasets muy heterogeneos de roleplay, escritura creativa y destilacion de modelos frontier, el estilo y los sesgos pueden ser inconsistentes.
- El repositorio ocupa 16 GB, lo que sugiere pesos en bf16 sin cuantizaciones oficiales; sera necesario cuantizar por cuenta propia para despliegues en GPU de consumo.
- El campo de idiomas del Hub aparece como no disponible y las descargas son muy bajas (27), lo que reduce la evidencia de uso real en comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cortex-ai-acri/Project-Spark-7-Ch-950
- Checkpoint equivalente en el proyecto original: https://huggingface.co/cortex-ai-nova/NOVA-Spark-7-950
- Checkpoint previo: https://huggingface.co/cortex-ai-nova/NOVA-Spark-7-825
- Checkpoint previo: https://huggingface.co/cortex-ai-nova/NOVA-Spark-7-650
- Checkpoint previo: https://huggingface.co/cortex-ai-nova/NOVA-Spark-7-512
- Organizacion Cortex AI: https://huggingface.co/cortex-ai-nova
- Modelo base de Google: https://huggingface.co/google/gemma-4-E4B-it
