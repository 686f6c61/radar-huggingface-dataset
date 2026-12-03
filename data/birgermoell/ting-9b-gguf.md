# birgermoell/ting-9b-GGUF

## Resumen

Ting 9B es un modelo de lenguaje de 9.094.607.872 parámetros desarrollado por birgermoell, orientado específicamente al sueco (lengua, cultura y sociedad) y publicado como research preview. Se construye sobre el modelo base OpenEuroLLM Prelude 9B, mid-entrenado hasta una ventana de contexto de 64K (stage 5, rama d2, cooldown de 300B tokens con mayor proporción de datos de razonamiento), y recibe una única ronda de supervised fine-tuning (SFT) en sueco de 1.193 pasos sobre aproximadamente 1.14B tokens (735M supervisados, 44,7 % tokens en sueco). No hay DPO, ni RL, ni merging de pesos.

La arquitectura es un decoder transformer estilo Qwen3 con vocabulario de 262K tokens, RoPE base 9.000.000 y extensión YaRN ×2 hasta 128K posiciones. El modelo responde en sueco por defecto, soporta tool calling y razonamiento paso a paso, y se distribuye en formato GGUF cuantizado para ejecución local con llama.cpp y Ollama. La licencia es Apache-2.0.

Es relevante ahora porque cubre un hueco poco atendido en el ecosistema open source: un modelo de 9B con contexto largo, entrenado específicamente para sueco y con soporte de herramientas, ejecutable en hardware de consumo. No obstante, es un research preview sin evaluación de despliegue, sin identity step completado y sin benchmarks publicados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder estilo Qwen3 (RoPE base 9.000.000, YaRN ×2 a 128K) |
| Parametros totales | 9.094.607.872 |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 64K en entrenamiento; extensible a 128K vía YaRN; SFT con secuencias de máx. 32.768 tokens |
| Tipos de cuantizacion | Q4_K_M, Q6_K, Q8_0 (GGUF) |
| Idiomas soportados | sv, en, de, fr, es, it, pt, nl, da, fi, pl, cs, el, uk, ro |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (convertido desde checkpoint bf16) |

## Arquitectura y entrenamiento

El modelo es un decoder transformer denso de estilo Qwen3 con un vocabulario de 262.000 tokens, base RoPE de 9.000.000 y extensión YaRN ×2 que lleva el contexto de 64K a 128K posiciones. El entrenamiento se realizó en cuatro etapas: (1) base Prelude 9B mid-entrenado por OpenEuroLLM hasta 64K de contexto en la etapa 5, rama d2, un cooldown de 300B tokens con más datos de razonamiento; (2) SFT en sueco de 1.193 pasos sobre aproximadamente 1.14B tokens, de los cuales 735M fueron supervisados, con 44,7 % de tokens en sueco; (3) identity step, no incluido en esta release; (4) conversión a GGUF y cuantización con llama.cpp (commit a7af149).

Los datos de SFT combinan razonamiento e instrucciones traducidos, datos sintéticos en sueco, datos de tool use, razonamiento multilingüe con replay y datos de honestidad. Todas las filas se renderizaron con la plantilla ChatML de OpenEuroLLM, se deduplicaron y se limitaron a 32.768 tokens (las filas más largas se rechazan, no se truncan). La pérdida se calcula únicamente sobre tokens del asistente. Las filas de razonamiento se entrenan con el patrón trace → etiquetas think → respuesta, con la etiqueta de apertura en el lado del prompt. No hubo preference tuning (DPO), ni RL, ni merging de pesos.

## Capacidades

- Generación de texto conversacional en sueco por defecto, con respuesta en otros idiomas europeos cuando se le escribe en ellos.
- Razonamiento paso a paso (step-by-step reasoning) entrenado mediante filas de traza de razonamiento.
- Tool calling / function calling: el modelo está entrenado con datos de uso de herramientas y marca `<tool_call>` y `</tool_call>` como tokens especiales.
- Razonamiento multilingüe con replay sobre 15 idiomas europeos.
- Interruptor de thinking en la plantilla de chat (`enable_thinking`), aunque en pruebas el modelo sigue respondiendo directamente con el interruptor activado.
- Datos de honestidad en el SFT, orientados a que el modelo reconozca incertidumbre.
- No dispone de visión, audio ni otras modalidades.

## Casos de uso

- Chat en sueco de forma local: el modelo responde en sueco por defecto y puede ejecutarse con Ollama (`ollama run hf.co/birgermoell/ting-9b-GGUF:Q6_K`) en equipos con 8 GB o más de memoria, lo que lo hace adecuado para prototipos de asistentes en sueco sin depender de la nube.
- Asistencia a la ciudadanía sueca: con el system prompt recomendado responde de forma extensa y estructurada sobre leyes, instituciones y sociedad suecas, útil para prototipos de orientación administrativa (siempre con verificación humana).
- Agentes con herramientas: al soportar tool calling y formato de tokens especiales de herramienta, puede integrarse en flujos de agente que consulten APIs, bases de datos o servicios externos en pipelines de llama.cpp.
- Procesamiento de documentos largos en sueco: la ventana de 64K (heredada del base, aunque el SFT usó 32.768) permite resumir o extraer información de informes extensos en sueco, con la cautela de que la calidad más allá de 32K no está probada.
- Investigación en PLN nórdico: como research preview sobre Prelude, sirve para estudiar el efecto del SFT en sueco sobre un base multilingüe, con datos de entrenamiento documentados (1.14B tokens, 44,7 % sueco).
- Evaluación de cuantizaciones: el repositorio ofrece Q4_K_M, Q6_K y Q8_0 con notas de calidad, útil para medir el impacto de la cuantización en tareas suecas y de tool use.
- Traducción y adaptación multilingüe entre lenguas europeas: el modelo cubre 15 idiomas con datos de replay multilingüe, aplicable a tareas de reformulación o adaptación de contenido entre sueco y otras lenguas europeas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye MMLU, HumanEval, GSM8K ni comparaciones cuantitativas con otros modelos. El único dato empírico reportado es una prueba interna con ocho preguntas en sueco y tres muestras cada una, en la que el system prompt recomendado elevó la mediana de longitud de respuesta de 46 a unas 255 palabras.

## Requisitos de hardware

- VRAM/memoria estimada: Q4_K_M 5,7 GB (cabe en 8 GB), Q6_K 7,5 GB (recomendado), Q8_0 9,7 GB (casi sin pérdida).
- GPU recomendadas: no especificadas por el autor; por tamaño, una RTX 4090 (24 GB) ejecuta Q8_0 con holgura y permite contexto amplio; A100 y H100 quedan sobredimensionadas para un 9B en GGUF, pero son válidas para servir en bf16 vía vLLM.
- Cabe en GPU de consumo: sí, al menos en Q4_K_M (8 GB) y Q6_K (7,5 GB) en tarjetas de 8-12 GB; Q8_0 requiere 10 GB o más.
- Opciones de despliegue: Ollama (`ollama run hf.co/birgermoell/ting-9b-GGUF:Q6_K`), llama.cpp (`llama-server --jinja --chat-template-file chat_template.jinja --reasoning-format deepseek -c 32768`), vLLM y transformers (con el system prompt añadido manualmente).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Ting 9B (este) | 9,09B | 64K (128K con YaRN) | Apache-2.0 | GGUF en HF | SFT en sueco sobre Prelude 9B, tool use, research preview |
| OpenEuroLLM Prelude 9B (base) | 9B | 64K | Apache-2.0 | HF (`openeurollm/prelude-base`) | Base mid-entrenado sin post-entrenamiento; sin datos de benchmarks comparativos publicados |
| Alternativas de 9B para sueco | no disponible | no disponible | no disponible | no disponible | No se dispone de datos de benchmarks ni comparativas publicadas en la información proporcionada |

## Limitaciones y advertencias

- Research preview: no evaluado para despliegue y no debe usarse como fuente de hechos sin verificación.
- Sin identity step: sin system prompt el modelo dice "Jag är Prelude" y responde de forma muy breve a preguntas factuales; requiere el system prompt recomendado (incluido en la build de Ollama) para responder como Ting y de forma extensa.
- El interruptor de thinking existe en la plantilla, pero en pruebas el modelo sigue respondiendo directamente con él activado; no razona de forma fiable en modo thinking.
- Calidad más allá de 32.768 tokens no probada: el SFT usó secuencias de hasta 32.768 tokens y la ventana de 64K se hereda del base.
- Riesgo de alucinación: modelo pequeño (9B) sin preference tuning ni RL; los datos de honestidad no eliminan el riesgo.
- Sesgos: no documentados por el autor; al estar entrenado mayoritariamente con datos traducidos y sintéticos en sueco, puede reflejar sesgos de esas fuentes.
- Idiomas: el foco es el sueco; el rendimiento en los otros 14 idiomas declarados no está evaluado.
- Licencia Apache-2.0: permite uso comercial, pero al ser un preview sin evaluación de despliegue conviene validar antes de producción.
- El nombre del modelo en la respuesta no está entrenado en los pesos; depende del system prompt, por lo que puede perderse si se modifica la plantilla o el prompt de sistema.

## Enlaces

- Hugging Face: https://huggingface.co/birgermoell/ting-9b-GGUF
- Modelo base (mid-train): https://huggingface.co/marianna13/prelude-9b-midtrain-stage5-64k-step13984
- Base original OpenEuroLLM: https://huggingface.co/openeurollm/prelude-base
- Repositorio llama.cpp (conversión y cuantización, commit a7af149): https://github.com/ggerganov/llama.cpp
- Ollama: https://ollama.com
