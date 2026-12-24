# cortex-ai-nova/NOVA-Spark-7

## Resumen
NOVA-Spark-7 es un modelo multimodal de tipo any-to-any publicado por cortex-ai-nova el 19 de diciembre de 2026 en Hugging Face. Se construye sobre google/gemma-4-E4B-it y sobre un checkpoint previo del mismo autor (cortex-ai-nova/NOVA-Spark-7-998) mediante ajuste fino por LoRA/PEFT con Unsloth y posterior fusionado de los adaptadores, con licencia Apache 2.0. El repositorio ocupa 17,4 GB y la model card lo presenta explicitamente como un checkpoint experimental temprano, no como un modelo de produccion.

La propuesta del modelo es concentrar un proceso extenso de post-entrenamiento multit Etapa y destilacion sobre un gran numero de datasets sinteticos y de instrucciones (cadenas de razonamiento, matematicas, codigo, depuracion, uso de terminal, agentes, function calling, ciencia, derecho, salud, finanzas y conversacion multilingue) sobre una base Gemma 4 de 4 clases de parametros. La model card declara soporte orientado a razonamiento logico y matematico, codigo y depuracion, agentes y uso de herramientas, generacion de imagenes a texto y cobertura multilingue con kazajo, ruso e ingles como idiomas destacados en las etiquetas.

Es relevante ahora porque ejemplifica la practica actual de post-entrenamiento de bajo coste (Unsloth sobre GPU Nvidia T4 en Google Colab, segun las etiquetas) que produce checkpoints experimentales con huellas de datos muy grandes. Para un desarrollador o investigador la ficha debe leerse con cautela: no hay datos de evaluacion publicados en la informacion disponible, la licencia Apache 2.0 tiene como base un modelo Gemma con condiciones propias y el autor lo etiqueta como experimental.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal derivado de google/gemma-4-E4B-it (la model card no detalla la arquitectura interna) |
| Parametros totales | no disponible (identificador E4B en el modelo base; el recuento sin verificar del repo no se usa para inferir tamano) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible en la model card; solo se publican pesos safetensors en el repo |
| Idiomas soportados | kazajo, ruso e ingles destacados en las etiquetas; la model card no lista el conjunto completo, por lo que el resto queda no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (libreria transformers, PyTorch) |

Datos adicionales del repo: tamano 17,4 GB, 136 descargas, 0 likes, pipeline any-to-any, modelo base google/gemma-4-E4B-it y cortex-ai-nova/NOVA-Spark-7-998, creado el 2026-12-19 y actualizado el 2026-12-20.

## Arquitectura y entrenamiento
La model card no describe la arquitectura interna del modelo, solo su procedencia: un Gemma 4 E4B instructivo multimodal (etiquetas image-text-to-text y any-to-any) del que se parte para un ajuste fino continuado. El proceso declarado es un post-entrenamiento multi-etapa con LoRA y PEFT sobre Unsloth (etiquetas unsloth, unsloth-training, peft, merged, continued-training, multi-stage-training), con adaptadores fusionados en el checkpoint final. Las etiquetas indican entrenamiento en Google Colab con GPU Nvidia T4 y un esquema de teacher-training con datos sinteticos y destilacion.

Los datos de entrenamiento son la parte mas documentada: la model card lista mas de dos centenares de datasets de Hugging Face, entre los que figuran colecciones de razonamiento (Bespoke-Stratos-17k, Magpie-Reasoning-V1-150K, natural_reasoning, OpenO1-SFT, QWQ-LONGCOT-500K, open-r1/Mixture-of-Thoughts), destilaciones de trazas de modelos propietarios de generacion 4 y 5 (TeichAI, clzoro, aspirarius, ansulev y otros), matematicas y olimpiadas (NuminaMath-CoT, NuminaMath-1.5, OpenMathReasoning, OpenMathInstruct-1, GSM8K, s1K-1.1, aqua_rat), logica deductiva, codigo y depuracion (Magicoder, CodeFeedback, EVOL-Instruct, SWE-smith-trajectories, code-act), terminal y agentes (Nemotron-SFT-Agentic-v2, Nemotron-Terminal-Corpus, AgentTrove, Dojo-Synthetic-SFT), function calling (xlam-function-calling-60k, glaive-function-calling-v2, hermes-function-calling-v1), instrucciones generales (tulu-3-sft-mixture, no_robots, AutoIF-instruct-61k, smoltalk), idiomas ruso y kazajo (AmanMussa/kazakh-instruction-v2, issai/kazparc, Vikhrmodels/GrandMaster-PRO-MAX, d0rj/ru-instruct), ciencia (MegaScience, TextbookReasoning, ai2_arc, PubMedQA, camel-ai/physics) y dominios legales y financieros. No se indica el numero total de tokens de entrenamiento, la mezcla final ni si hubo fases de RLHF o DPO; unicamente aparecen tags como chain-of-thought y rlvr-code-data-JavaScript-sft en los datasets.

## Capacidades
- Generacion de texto libre y conversacional con etiquetas de asistente y chatbot.
- Razonamiento logico y matematico encadenado (chain-of-thought) a partir de trazas sinteticas y colecciones de olimpiadas y problemas escolares.
- Programacion y depuracion: instrucciones de codigo, trazas de depuracion, uso de comandos de terminal (etiquetas code, debugging, terminal, command-line).
- Desarrollo web y SQL: etiquetas web-development, sql, data-analysis y table-understanding.
- Soporte de tool calling y function calling orientado a agentes y razonamiento de varias etapas.
- Capacidades multimodales softan por el pipeline any-to-any e image-text-to-text de la base Gemma 4 E4B; la model card menciona image-captioning.
- Capacidades multilingues con foco declarado en kazajo, ruso e ingles.
- Conocimiento de ciencia y educacion, y lista de etiquetas de creative-writing, roleplay y conversacion general.
- La base Gemma 4 puede trabajar con etiquetas think de razonamiento; la model card no especifica el comportamiento del checkpoint a este respecto.

## Casos de uso
- Asistente de codigo integrado en el terminal: el modelo esta entrenado con trazas de terminal, depuracion y codigo, de modo que puede sugerir comandos, diagnosticar errores de ejecucion y proponer parches en flujos de trabajo CLI.
- Generacion y revision de SQL junto a analisis de tablas: las etiquetas sql, data-analysis y table-understanding permiten usarlo como ayuda en cuadernos y pipelines de consulta sobre datos tabulares.
- Agente con function calling: puede orquestar llamadas a herramientas en varios pasos (etiquetas agent, agentic, tool-use) en prototipos de automatizacion.
- Refuerzo educativo en matematicas y ciencias: los datasets de olimpiadas, aritmetica y libros de texto lo orientan a explicar problemas paso a paso.
- Soporte y atencion al cliente multilingue en ruso y kazajo: cubre conversaciones multi-turno con un conjunto de datos orientado a kazajo y ruso.
- Generacion de captions y descripcion de imagenes: el pipeline any-to-any de la base y la etiqueta image-captioning permiten tareas de descripcion visual.
- Escritura creativa y roleplay: las etiquetas correspondientes y datasets como gpt_roleplay_realm apuntan a este uso con fines recreativos o de prototipado.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM estimada: no disponible de forma exacta; el repositorio pesa 17,4 GB en safetensors, lo que indica que los pesos completos superan holgadamente el presupuesto de una GPU de consumo estandar.
- GPU recomendadas: no especificadas por el autor. Segun las etiquetas, el entrenamiento se realizo en Nvidia T4 (16 GB) mediante Unsloth, lo que no implica que ese presupuesto sirva para inferencia completa.
- GPU de consumo: no hay datos publicados para cuantizaciones de 4 o 8 bits; al no existir GGUF en el repositorio, la información sobre presencia en RTX 3090 o 4090 no esta disponible.
- Opciones de despliegue: la model card indica libreria transformers y compatibilidad con endpoints; no menciona vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares
| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| NOVA-Spark-7 | no disponible (base E4B) | no disponible | apache-2.0 | Checkpoint experimental de cortex-ai-nova sobre Gemma 4 E4B-it |
| google/gemma-4-E4B-it | no disponible en esta ficha | no disponible en esta ficha | condiciones de Gemma (la ficha del derivado cita apache-2.0) | Modelo base oficial; referencia de capacidades multimodales |
| cortex-ai-nova/NOVA-Spark-7-998 | no disponible | no disponible | no disponible | Checkpoint intermedio del mismo autor, ancestro de este |
| Alternativas de tamano equivalente (Qwen, Llama y similares) | no disponible | no disponible | no disponible | No se dispone de datos de comparacion en esta busqueda |

## Limitaciones y advertencias
- El autor lo marca explicitamente como modelo experimental y checkpoint temprano; no debe darse por validado para produccion.
- No hay benchmarks publicados en la informacion disponible, por lo que el rendimiento real en razonamiento o codigo no esta acreditado.
- Los datos de entrenamiento son masivamente sinteticos y proceden de destilaciones de modelos propietarios (trazas etiquetadas como Claude, GPT, Gemini, Kimi y similares); el riesgo de alucinacion y de sesgos heredados de esas trazas es alto.
- La licencia declarada es Apache 2.0, pero el modelo deriva de un Gemma de Google cuyas condiciones de uso pueden imponer obligaciones adicionales; conviene revisar los terminos de la base antes de un uso comercial.
- La model card no documenta la longitud de contexto, la lista completa de idiomas, ni el comportamiento con las etiquetas think.
- El conjunto de datos de ajuste incluye dominios legales, medicos y financieros que no sustituyen asesoramiento profesional.
- El pipeline any-to-any combina texto e imagen, por lo que habria que validar por separado la calidad en cada modalidad; no hay datos que lo hagan.
- La documentacion del model card esta parcialmente truncada en la informacion disponible, lo que puede ocultar advertencias adicionales del autor.

## Enlaces
- Hugging Face del modelo: https://huggingface.co/cortex-ai-nova/NOVA-Spark-7
- Modelo base declarado: https://huggingface.co/google/gemma-4-E4B-it
- Checkpoint previo del autor: https://huggingface.co/cortex-ai-nova/NOVA-Spark-7-998
- No se han encontrado papers, blogs, repositorios de codigo ni demos adicionales en la informacion disponible.
