# llm-jp/sci-llm-jp-4-8b-thinking

## Resumen

sci-llm-jp-4-8b-thinking es un modelo de lenguaje de 8.590 millones de parametros especializado en razonamiento academico en japones e ingles, desarrollado por el grupo de trabajo de dominio academico del proyecto LLM-jp, dentro del Centro de Investigacion y Desarrollo de Grandes Modelos de Lenguaje (LLMC) del Instituto Nacional de Informatica (NII) de Japon. Se construye sobre el modelo base llm-jp-4-8b-base mediante un proceso en tres fases: preentrenamiento continuado sobre textos academicos (150.000 millones de tokens), dos etapas de ajuste supervisado (SFT) y dos etapas de aprendizaje por refuerzo con recompensas verificables (RLVR).

El modelo emplea una arquitectura transformer de 32 capas, con un tamano oculto de 4.096 y una longitud de contexto de 65.536 tokens. Su principal aportacion es el rendimiento en tareas cientificas de nivel universitario: obtiene una puntuacion media de 64,9 en LLM-jp SciBench v1.1, frente a 53,2 de llm-jp-4.1-8b-thinking y 59,9 de Qwen3-8B en modo thinking. Destaca especialmente en GPQA Diamond, con 68,5 en ingles y 68,6 en japones frente a 59,6 y 54,9 de Qwen3-8B.

Su relevancia actual reside en que ofrece, con licencia Apache 2.0 y un tamano de 8B apto para una sola GPU de gama alta, un modelo de razonamiento cientifico con soporte nativo de japones y 64K de contexto, entrenado con RLVR sobre problemas verificables de matematicas, ciencias, codigo y logica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Llama), 32 capas, hidden size 4.096, 32 cabezas |
| Parametros totales | 8.590.200.832 (8,59B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 65.536 tokens (RL en dos etapas: 32K y 64K); respuesta maxima de 61.440 tokens en la etapa 2 de RL |
| Tipos de cuantizacion | no disponible en la informacion proporcionada (formato safetensors; otras cuantizaciones dependen de herramientas externas) |
| Idiomas soportados | Ingles (en) y japones (ja) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers) |
| Tokenizador | Unigram byte-fallback, vocabulario derivado de llm-jp-tokenizer v4.0 |
| Parametros de embedding | 805.306.368 |
| Parametros no-embedding | 7.784.894.464 |
| Tamano del repositorio | 17,2 GB |
| Modelo base | llm-jp/llm-jp-4-8b-base |

## Arquitectura y entrenamiento

El modelo es un transformer denso de 32 capas con atencion multi-cabeza de 32 cabezas y un tamano oculto de 4.096. Reutiliza el tokenizador, la plantilla de chat y los parsers de vLLM de la familia LLM-jp-4. La plantilla de chat esta disenada para ser compatible con el formato de respuesta OpenAI Harmony, pero el tokenizador no coincide con el que asume la libreria `openai-harmony`, por lo que la tokenizacion directa con esa libreria no esta soportada y debe usarse el tokenizador incluido en el modelo.

El entrenamiento se estructura en cinco etapas documentadas:

- **Preentrenamiento continuado (CPT)**: 150.000 millones de tokens sobre articulos y resumenes academicos en ingles y japones (80%), con un 20% de replay de los corpus de preentrenamiento y mid-training de llm-jp-4.
- **SFT 1 (razonamiento)**: 43.600 millones de tokens de trazas de razonamiento largas para tareas cientificas, matematicas y generales en ambos idiomas. Incluye datasets publicos como llm-jp-4-thinking-sft-data, OpenScienceReasoning-2, Nemotron-SFT-Science-v2 y Nemotron-Post-Training-Dataset.
- **SFT 2 (agentes y codigo)**: 10.000 millones de tokens de trayectorias de uso de herramientas y terminal, con replay de los datos de SFT 1.
- **RL etapa 1 (32K)**: REINFORCE++ con baseline de grupo y muestreo dinamico al estilo DAPO sobre 100.000 prompts de opcion multiple de ciencias, matematicas, codigo y logica con recompensas verificables (781 pasos). Longitud maxima de respuesta de 28.672 tokens.
- **RL etapa 2 (64K)**: los mismos 100.000 prompts, partiendo del checkpoint final de la etapa 1, ampliando la longitud maxima de respuesta de 28.672 a 61.440 tokens y anadiendo la penalizacion por respuestas demasiado largas de DAPO (600 pasos).

Configuracion recomendada de inferencia: `reasoning_effort="high"` (la plantilla por defecto usa `medium`), temperatura 0,6, top-p 0,95, top-k 20, sin penalizacion por repeticion ni de presencia, hasta 65.536 tokens totales. El autor recomienda ademas un prompt de sistema que indique la identidad del modelo y el escenario de uso.

## Capacidades

- Generacion de texto y razonamiento academico extenso en japones e ingles, con trazas de razonamiento de decenas de miles de tokens en problemas matematicos dificiles.
- Razonamiento cientifico de nivel de posgrado (GPQA Diamond en ambos idiomas), matematicas, fisica, medicina, problemas de opcion multiple cientifica y logica.
- Programacion y tareas de codigo de investigacion (SciCode-Verified), con mejora en la etapa de RLVR de 64K.
- Uso de herramientas y function calling, entrenado en SFT 2 con trayectorias de uso de herramientas y terminal.
- Comportamiento agente y razonamiento multi-paso, reforzado mediante trayectorias agenticas de SFT 2.
- Capacidades bilingues en ingles y japones, con rendimiento comparable entre ambos idiomas en GPQA.
- Modo de razonamiento configurable mediante `reasoning_effort` (valor recomendado `high`).
- Compatibilidad con text-generation-inference segun las etiquetas del Hub.
- No se documentan capacidades de vision, audio ni multimodalidad.

## Casos de uso

- **Asistente academico local en japones**: el modelo puede responder preguntas de nivel universitario en japones con 64K de contexto, integrar la identidad y el escenario en un prompt de sistema y ejecutarse en un entorno local, algo relevante para universidades que deben mantener los datos dentro de su infraestructura.
- **Resolucion de problemas matematicos y fisicos con razonamiento largo**: gracias a su longitud maxima de respuesta de 61.440 tokens y a su entrenamiento con RLVR sobre problemas verificables, es adecuado para tutoria guiada con trazas de razonamiento completas.
- **Generacion de codigo de investigacion**: el modelo obtiene su mejor resultado relativo frente a Qwen3.5-9B en SciCode-Verified, por lo que es adecuado para tareas de programacion cientifica como implementacion de metodos numericos y procesamiento de datos experimentales.
- **Pipelines de investigacion asistida por agentes**: el SFT 2 sobre trayectorias de uso de herramientas y terminal permite integrar function calling en flujos que combinan busqueda, ejecucion de codigo y consulta de bases de datos cientificas.
- **Evaluacion scientific multiple choice local**: su ventaja en GPQA Diamond en ingles y japones lo hace util para la validacion de automatizaciones de examen y clasificacion cientifica en ambos idiomas.
- **Traduccion tecnica asistida con razonamiento**: al cubrir tanto japones como ingles con las mismas capacidades, puede usarse para explicar conceptos cientificos en el otro idioma con razonamiento paso a paso.
- **Atencion en entornos educativos de larga duracion**: con 65.536 tokens de contexto totales puede mantener conversaciones multi-turno sobre materiales extensos como articulos y apuntes consecutivos.

## Benchmarks y rendimiento

| Benchmark | sci-llm-jp-4-8b-thinking | llm-jp-4.1-8b-thinking | Qwen3-8B (thinking) | Qwen3.5-9B |
|---|---|---|---|---|
| LLM-jp SciBench v1.1 (media, 11 datasets) | 64,9 | 53,2 | 59,9 | 73,6 |
| GPQA Diamond (ingles) | 68,5 | no disponible | 59,6 | no disponible |
| GPQA Diamond (japones) | 68,6 | no disponible | 54,9 | no disponible |
| SciCode-Verified | superior a Qwen3.5-9B | no disponible | no disponible | inferior a este modelo |

LLM-jp SciBench v1.1 agrupa 11 datasets de evaluacion academica que cubren matematicas, ciencias de opcion multiple, medicina y tareas de programacion de investigacion. Segun el autor, Qwen3.5-9B supera a este modelo en todas las tareas salvo en SciCode-Verified.

## Requisitos de hardware

- VRAM estimada en punto flotante de 16 bits: aproximadamente 17,2 GB de pesos, mas la cache KV para un contexto de hasta 65.536 tokens, que incrementa notablemente el consumo; no hay cifra de VRAM exacta publicada en la informacion disponible.
- En cuantizacion de 8 bits se estiman aproximadamente 9-10 GB de pesos; en 4 bits, aproximadamente 5 GB, segun las formulas estandar por tamano de parametros, no segun datos publicados por el autor.
- GPU recomendadas: el modelo fue evaluado con vLLM y la familia LLM-jp-4; se espera un rendimiento adecuado en una sola A100 80 GB o H100 80 GB para contexto completo, y en GPUs de consumo como una RTX 4090 (24 GB) es viable en fp16/bf16 solo con contextos reducidos, o en cuantizaciones de 8 o 4 bits.
- Despliegue: transformers, vLLM (parsers de LLM-jp-4), text-generation-inference; llama.cpp y Ollama no estan documentados en la informacion proporcionada, aunque podrian convertirse desde safetensors.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | SciBench v1.1 media | GPQA Diamond (en / ja) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| sci-llm-jp-4-8b-thinking | 8,59B | 65.536 | 64,9 | 68,5 / 68,6 | Apache 2.0 | Hugging Face (llm-jp) |
| llm-jp-4.1-8b-thinking | 8B (aprox.) | no disponible | 53,2 | no disponible | no disponible | no disponible en la informacion |
| Qwen3-8B (thinking) | 8B (aprox.) | no disponible | 59,9 | 59,6 / 54,9 | no disponible en la informacion | Hugging Face (Qwen) |
| Qwen3.5-9B | 9B (aprox.) | no disponible | 73,6 | no disponible | no disponible en la informacion | sujeta a disponibilidad del modelo |

## Limitaciones y advertencias

- Solo cubre ingles y japones de forma documentada; el rendimiento en castellano u otros idiomas no esta evaluado ni garantizado.
- El sesgo hacia corpus academicos en ingles y japones puede limitar la cobertura de contenido no academico o de dominio general.
- Riesgo de alucinacion en tareas verificables: el entrenamiento con RLVR reduce errores en problemas verificables, pero no elimina la generacion de afirmaciones incorrectas en preguntas abiertas o sin verificacion automatica.
- La plantilla de chat es compatible con OpenAI Harmony, pero la tokenizacion directa con `openai-harmony` no funciona; es necesario usar el tokenizador del modelo, lo que puede afectar a integraciones existentes.
- La plantilla por defecto usa `reasoning_effort="medium"`, mientras que el autor recomienda `high` para evaluacion y uso; no fijar este valor puede degradar el rendimiento.
- El modelo es de tipo thinking y puede consumir decenas de miles de tokens por respuesta; en produccion es necesario controlar costes y latencias, y aplicar la penalizacion de longitud que recomienda el autor.
- La licencia Apache 2.0 permite uso comercial, pero el proyecto solicita que se comparta el uso mediante un formulario de encuesta, lo que no es una obligacion legal.
- El rendimiento en codigo de investigacion es su punto fuerte relativo, pero Qwen3.5-9B sigue por delante en el resto de tareas de SciBench.
- No hay informacion publicada sobre cuantizaciones oficiales ni sobre latencias en produccion; los requisitos de VRAM para 64K de contexto deben validarse empiricamente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/llm-jp/sci-llm-jp-4-8b-thinking
- Modelo base: https://huggingface.co/llm-jp/llm-jp-4-8b-base
- Blog tecnico (ingles): https://llmc.nii.ac.jp/en/llm-jp/blog/sci-llm-jp-4-8b-thinking
- LLM-jp-4 cookbook: https://github.com/llm-jp/llm-jp-4-cookbook
- Tokenizador LLM-jp: https://github.com/llm-jp/llm-jp-tokenizer
- Centro de Investigacion LLMC (NII): https://llmc.nii.ac.jp/
- Instituto Nacional de Informatica (NII): https://www.nii.ac.jp/en/
- Formulario de encuesta del proyecto: https://forms.gle/AvbNXTNT2ADsssHq5
- Dataset llm-jp-4-thinking-sft-data: https://huggingface.co/datasets/llm-jp/llm-jp-4-thinking-sft-data
- Dataset OpenScienceReasoning-2: https://huggingface.co/datasets/nvidia/OpenScienceReasoning-2
- Dataset Nemotron-SFT-Science-v2: https://huggingface.co/datasets/nvidia/Nemotron-SFT-Science-v2
- Dataset Nemotron-Post-Training-Dataset-v1: https://huggingface.co/datasets/nvidia/Nemotron-Post-Training-Dataset-v1
- Corpus de preentrenamiento: https://gitlab.llm-jp.nii.ac.jp/datasets/llm-jp-corpus-v4
- Corpus de mid-training: https://gitlab.llm-jp.nii.ac.jp/datasets/llm-jp-corpus-midtraining-v2
