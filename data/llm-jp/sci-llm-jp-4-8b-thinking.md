# llm-jp/sci-llm-jp-4-8b-thinking

## Resumen

sci-llm-jp-4-8b-thinking es un modelo de razonamiento de 8.590.200.832 parametros (7.784.894.464 no de embedding) orientado a dominios academicos en japones e ingles, desarrollado por el Research and Development Center for Large Language Models del National Institute of Informatics (Japon) dentro del proyecto LLM-jp. Parte del modelo base llm-jp/llm-jp-4-8b-base y se ha entrenado en tres fases: preentrenamiento continuado sobre textos academicos, dos etapas de SFT y dos etapas de aprendizaje por refuerzo con recompensas verificables (RLVR).

La propuesta de valor es un modelo de 8B con ventana de 65.536 tokens y modo de razonamiento explicito (etiquetas think) que compite en tareas cientificas de nivel universitario y de posgrado, con soporte nativo de japones. Segun la model card, obtiene 65,8 de media en el conjunto SciBench v1.1, por delante de llm-jp-4.1-8b-thinking (54,5) y de Qwen3-8B en modo thinking (60,6), y alcanza 68,5 en GPQA Diamond en ingles y 68,6 en japones.

Es relevante ahora porque cubre el hueco de los modelos de razonamiento cientifico pequenos y abiertos (licencia Apache 2.0) con buen rendimiento en japones, un idioma con menos oferta en modelos abiertos de razonamiento, y porque su plantilla de chat es compatible con el formato de respuesta OpenAI Harmony, lo que facilita integrarlo en agentes con uso de herramientas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer-based Language Model, 32 capas, hidden size 4.096, 32 cabezas |
| Parametros totales | 8.590.200.832 (805.306.368 en embeddings, 7.784.894.464 no de embedding) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 65.536 tokens |
| Tipos de cuantizacion | no disponible (el repositorio solo distribuye safetensors en precision de entrenamiento; no se documentan variantes GGUF/GGUF) |
| Idiomas soportados | Ingles y japones |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers, 17,2 GB en el repositorio) |
| Tokenizer | Unigram byte-fallback basado en llm-jp-tokenizer v4.0 (huggingface/tokenizers) |
| Tarea de pipeline | text-generation |
| Fecha de creacion / actualizacion | 2026-12-27 / 2026-12-27 |
| Descargas / likes en el Hub | 0 / 1 |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only de 32 capas, hidden size 4.096 y 32 cabezas de atencion, derivado por fine-tuning del modelo base llm-jp-4-8b-base. Comparte tokenizer, plantilla de chat y parsers de vLLM con la familia LLM-jp-4. La plantilla de chat esta disenada para ser compatible con el formato de respuesta OpenAI Harmony, si bien el tokenizador difiere del que asume la libreria openai-harmony, por lo que hay que usar el tokenizador distribuido con el modelo en lugar de tokenizarlo directamente con dicha libreria.

El entrenamiento consta de cinco etapas documentadas: (1) preentrenamiento continuado (CPT) sobre articulos y resumenes academicos en ingles y japones (80%) mas replay de los corpus de preentrenamiento y mid-training de llm-jp-4 (20%), con 150.000 millones de tokens; (2) SFT 1 centrado en trazas de razonamiento largas para tareas de ciencia, matematicas y generales en ingles y japones, con 43.600 millones de tokens; (3) SFT 2 sobre trayectorias de uso de herramientas y terminal mas replay de los datos de SFT 1, con 10.000 millones de tokens; (4) RLVR etapa 1 con contexto de 32.768 tokens (REINFORCE++ con baseline, 100.000 prompts, 781 pasos) sobre problemas de opcion multiple de ciencia, matematicas, codigo y logica con recompensas verificables; y (5) RLVR etapa 2 que extiende el contexto a 65.536 tokens (600 pasos, mismos 100.000 prompts), eleva la longitud maxima de respuesta de 28.672 a 61.440 tokens y aplica la penalizacion por respuestas excesivamente largas de DAPO.

Entre los datos de post-entrenamiento publicos citados figuran llm-jp-4-thinking-sft-data, OpenScienceReasoning-2, Nemotron-SFT-Science-v2, Nemotron-Post-Training-Dataset-v1/v2, Nemotron-SFT-Math-v4, Nemotron-Cascade-SFT-Stage-2 y Nemotron-SFT-Multilingual-v2. El replay proviene de llm-jp-corpus-v4 y llm-jp-corpus-midtraining-v2.

Configuracion recomendada por el autor: `reasoning_effort="high"` (la plantilla de chat usa `medium` por defecto), temperatura 0,6, top-p 0,95, top-k 20, sin penalizacion por repeticion ni presencia, hasta 65.536 tokens totales y un system prompt que declare la identidad del modelo y el escenario de aplicacion.

## Capacidades

- Razonamiento explicito de dominio cientifico: matematicas, fisica, quimica, ciencias de la vida y preguntas de nivel de posgrado, con modo de pensamiento controlable mediante el parametro `reasoning_effort` (valores mencionados: `medium` por defecto y `high` recomendado).
- Razonamiento largo: permite respuestas de hasta 61.440 tokens de razonamiento en problemas matematicos dificiles.
- Codigo y programacion: entrenado explicitamente en trayectorias de terminal y codigo, con tareas de research coding evaluadas en SciCode-Verified, donde segun la model card supera a Qwen3.5-9B.
- Uso de herramientas (tool calling / function calling) y comportamiento agente en varios pasos, gracias a la SFT 2 y a la compatibilidad de la plantilla de chat con OpenAI Harmony.
- Multilingue en ingles y japones, con evaluaciones separadas para ambos idiomas (GPQA Diamond en EN y JA).
- Cumplimiento de instrucciones conversacionales de un solo turno y multiturno (tag conversational, pipeline text-generation).
- Capacidad de verificar y resolver problemas con respuesta verificable (opcion multiple, codigo, logica), reforzada mediante RLVR.
- No dispone de capacidades de vision, audio ni generacion de imagenes segun la informacion disponible.

## Casos de uso

- Asistente de investigacion cientifica en japones: el modelo puede razonar sobre articulos y resumenes academicos en JA y EN con una ventana de 65.536 tokens, suficiente para introducir varios papers o una seccion larga de metodologia y pedir sintesis, comparativas o criticas. Es adecuado por su CPT sobre corpus academico y por el soporte nativo de japones.
- Resolucion de problemas de posgrado y exámenes tipo GPQA: con `reasoning_effort="high"` y respuestas de decenas de miles de tokens, sirve como tutor o generador de soluciones paso a paso en fisica, quimica y biologia. Los 68,5/68,6 en GPQA Diamond (EN/JA) lo respaldan para este escenario.
- Generacion y depuracion de codigo cientifico: tareas de *research coding* (scripts de analisis de datos, simulaciones, notebooks). La SFT 2 sobre trayectorias de terminal y el RLVR sobre codigo verificable lo hacen util para pipelines de asistencia dentro de un IDE o CI.
- Agente con herramientas y terminal en un flujo de laboratorio computacional: puede decidir que comando ejecutar, leer el resultado y continuar en varios pasos, aprovechando el soporte de tool use y la compatibilidad con el formato Harmony.
- Atencion al usuario tecnica en japones e ingles: conversaciones multiturno con contexto extendido y razonamiento intermedio, con coste de despliegue mucho menor que un modelo de 70B.
- Generacion de datos sinteticos de razonamiento cientifico: dado que emite trazas de pensamiento largas y coherentes, se puede usar para producir dataset de razonamiento en JA/EN para destilar o entrenar modelos mas pequenos.
- Evaluacion y benchmark internos: como referencia abierta Apache 2.0 para comparar modelos de razonamiento de ~8B en tareas cientificas con verificacion automatica.

## Benchmarks y rendimiento

| Benchmark | sci-llm-jp-4-8b-thinking | llm-jp-4.1-8b-thinking | Qwen3-8B (thinking) | Qwen3.5-9B |
|---|---|---|---|---|
| SciBench v1.1 (media) | 65,8 | 54,5 | 60,6 | 73,7 |
| GPQA Diamond (ingles) | 68,5 | no disponible | 59,6 | no disponible |
| GPQA Diamond (japones) | 68,6 | no disponible | 54,9 | no disponible |

Notas de la model card: Qwen3.5-9B (media 73,7) sigue por delante en todas las tareas excepto en SciCode-Verified y AdaXEval, donde este modelo obtiene mejores resultados. El resto de resultados detallados de SciBench (matematicas, opcion multiple de ciencia, medicina, research coding) se remitiran al blog tecnico del autor, marcado como "To appear" en ingles.

## Requisitos de hardware

- VRAM estimada para inferencia a 16 bits: aproximadamente 17-18 GB solo de pesos (8,59B parametros), mas activaciones y cache KV; con 65.536 tokens de contexto la cache KV es el factor dominante (32 capas, 32 cabezas, GQA no documentado; no disponible el dato exacto de cabezas KV).
- GPU recomendadas: A100 40/80 GB, H100 80 GB, H200 o L40S de 48 GB para contexto completo con margen; para contexto reducido, una A6000 / RTX 6000 Ada de 48 GB o dos RTX 4090 de 24 GB.
- Cabe en GPU de consumo: si, en una RTX 4090 / L4 / RTX 3090 de 24 GB solo en cuantizacion de 8 bits o inferior y con contexto limitado; en precision 16 bits necesitaria dos de estas GPUs o descarga a CPU. No hay pesos GGUF oficiales publicados, por lo que la cuantizacion habria que generarla localmente.
- Opciones de despliegue: vLLM (el autor menciona parsers de vLLM y la guia llm-jp-4-cookbook), transformers con `text-generation-inference` (tag en el Hub), y quantization posterior a 8/4 bits para llama.cpp u otros motores si se generan los GGUF. La model card marca `inference: false` en el frontmatter, lo cual es una convencion del autor y no un impedimento tecnico conocido.
- Latencia y throughput: no disponible en la informacion proporcionada. Advertencia relevante: con respuestas de hasta 61.440 tokens de razonamiento, el tiempo por consulta puede ser muy alto y conviene usarlo con peticiones asincronas.
- Carga del repositorio: 17,2 GB de safetensors.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Rendimiento cientifico | Disponibilidad |
|---|---|---|---|---|---|
| sci-llm-jp-4-8b-thinking | 8,59B | 65.536 | Apache 2.0 | SciBench 65,8; GPQA Diamond 68,5 (EN) / 68,6 (JA) | Hugging Face llm-jp/sci-llm-jp-4-8b-thinking |
| llm-jp-4.1-8b-thinking | ~8B | no disponible | no disponible | SciBench 54,5 | ecosistema LLM-jp |
| Qwen3-8B (thinking) | 8B aprox. | no disponible (familia Qwen3) | no disponible en la informacion | SciBench 60,6; GPQA Diamond 59,6 (EN) / 54,9 (JA) | familia Qwen3 |
| Qwen3.5-9B | 9B aprox. | no disponible | no disponible | SciBench 73,7 | familia Qwen3.5 |

Alternativas adicionales del mismo nicho (modelos de razonamiento abiertos de 7-9B) no aparecen evaluadas en la informacion disponible, por lo que no se comparan con datos.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan analisis de sesgos en la model card; el modelo se ha entrenado con corpus web y academicos en EN/JA, por lo que es esperable sesgo de dominio y cultural japones, no cuantificado aqui.
- Riesgo de alucinacion: como todo LLM generativo con modo de razonamiento largo, puede producir cadenas de razonamiento plausibles pero incorrectas; el RLVR con recompensas verificables reduce el riesgo en tareas con verificacion automatica (matematicas, codigo, opcion multiple), pero no en preguntas abiertas. Se recomienda verificacion externa en contexto cientifico.
- Contexto y longitud: el contexto maximo es 65.536 tokens y el modelo recomienda reservar hasta esa cifra en total; superar 28.672 tokens de respuesta reduce la recompensa durante el entrenamiento etapa 2, lo que sugiere que respuestas extremadamente largas pueden degradar la calidad.
- Idiomas: solo japones e ingles; no hay evaluacion ni garantia para espanol u otros idiomas.
- Licencia: Apache 2.0, permisiva para uso comercial y modificaciones, con obligaciones habituales (incluir aviso de licencia y cambios). Aun asi, el uso del tokenizer y de los corpus de terceros (Nemotron de NVIDIA, entre otros) puede arrastrar condiciones propias de esos datasets no analizadas en la informacion disponible.
- Compatibilidad: la plantilla de chat declara compatibilidad con OpenAI Harmony, pero el tokenizer no es compatible con la libreria openai-harmony; usarlo con esa libreria produce tokenizacion incorrecta. Usar el tokenizer del modelo y el llm-jp-4-cookbook.
- Configuracion: por defecto `reasoning_effort` es `medium`; los resultados publicados se obtuvieron con `high`, de modo que replicar los benchmarks exige fijarlo explicitamente.
- Produccion: la model card no publica latencias ni throughput, y las respuestas largas implican coste alto en tokens de salida; conviene monitorizar el numero de tokens generados por peticion.
- Metadatos del Hub: el modelo tiene 0 descargas y 1 like en el momento de redactar, y el blog tecnico en ingles esta marcado como "To appear", por lo que la documentacion de evaluacion es parcial.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/llm-jp/sci-llm-jp-4-8b-thinking
- Modelo base: https://huggingface.co/llm-jp/llm-jp-4-8b-base
- Cookbook de LLM-jp-4 (ejemplos de uso, plantilla de chat, parsers de vLLM): https://github.com/llm-jp/llm-jp-4-cookbook
- Tokenizer llm-jp-tokenizer: https://github.com/llm-jp/llm-jp-tokenizer
- Centro de investigacion (LLMC, NII): https://llmc.nii.ac.jp/
- National Institute of Informatics: https://www.nii.ac.jp/en/
- Encuesta de uso de LLM-jp: https://forms.gle/AvbNXTNT2ADsssHq5
- Corpus de preentrenamiento llm-jp-corpus-v4: https://gitlab.llm-jp.nii.ac.jp/datasets/llm-jp-corpus-v4
- Corpus de mid-training llm-jp-corpus-midtraining-v2: https://gitlab.llm-jp.nii.ac.jp/datasets/llm-jp-corpus-midtraining-v2
- Dataset SFT: https://huggingface.co/datasets/llm-jp/llm-jp-4-thinking-sft-data
- OpenScienceReasoning-2: https://huggingface.co/datasets/nvidia/OpenScienceReasoning-2
- Nemotron-SFT-Science-v2: https://huggingface.co/datasets/nvidia/Nemotron-SFT-Science-v2
- Nemotron-Post-Training-Dataset-v1: https://huggingface.co/datasets/nvidia/Nemotron-Post-Training-Dataset-v1
- Nemotron-Post-Training-Dataset-v2: https://huggingface.co/datasets/nvidia/Nemotron-Post-Training-Dataset-v2
- Nemotron-SFT-Math-v4: https://huggingface.co/datasets/nvidia/Nemotron-SFT-Math-v4
- Nemotron-Cascade-SFT-Stage-2: https://huggingface.co/datasets/nvidia/Nemotron-Cascade-SFT-Stage-2
- Nemotron-SFT-Multilingual-v2: https://huggingface.co/datasets/nvidia/Nemotron-SFT-Multilingual-v2
- Libreria tokenizers de Hugging Face: https://github.com/huggingface/tokenizers
- Blog tecnico del modelo (ingles, pendiente de publicacion; version japonesa enlazada en la model card): no disponible
