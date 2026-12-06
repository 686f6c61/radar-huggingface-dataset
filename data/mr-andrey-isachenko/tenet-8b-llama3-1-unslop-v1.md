# mr-andrey-isachenko/Tenet-8B-Llama3.1-Unslop-v1

## Resumen

Tenet-8B-Llama3.1-Unslop-v1 es un ajuste fino del modelo meta-llama/Llama-3.1-8B-Instruct desarrollado por el laboratorio independiente de una sola persona mr-andrey-isachenko. El modelo aplica una tecnica propia denominada Lancet, que realiza una cirugia de subespacio con doble proyeccion y preservacion de norma para eliminar la direccion de rechazo tanto en la proyeccion de entrada (residual stream) como en la de salida (unembedding), restaurando exactamente la norma residual para mantener las magnitudes de activacion en la variedad original. El resultado es un modelo "abliterated" y "uncensored" que reduce los rechazos falsos positivos ante peticiones benignas y el estilo de prosa artificial ("slop").

Sobre esa cirugia se aplica un pase de GRPO ("gated unslop GRPO") cuyas puertas de recompensa penalizan patrones de slop solo alli donde la cirugia debilito los circuitos de rechazo, con el objetivo de reforzar el razonamiento y la capacidad de codigo del modelo base en lugar de degradarlos. El checkpoint final se exporta en FP8 (E4M3) listo para proveedores, sin codigo personalizado, sin trust_remote_code y sin auto_map, de modo que encaja directamente en vLLM, proveedores de OpenRouter, GGUF y MLX.

El modelo tiene 8.030.261.248 parametros, hereda la ventana de contexto de Llama 3.1 y se distribuye con licencia Apache 2.0. Esta orientado a uso como asistente alineado, con etiquetas declaradas de agentic, tool-use y coding, y declara soporte de ingles, chino y ruso. Es relevante ahora porque propone un enfoque de "des-rechazo" mas conservador que la abliteracion ingenua, con evaluacion publica en vLLM y un ecosistema de herramientas (tenet-lab) para reproducir el proceso.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (hereda la de Llama 3.1 8B Instruct) |
| Parametros totales | 8.030.261.248 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el modelo base Llama 3.1 8B Instruct soporta 128K tokens) |
| Tipos de cuantizacion | FP8 (E4M3) como checkpoint principal; GGUF (escala CKA-GGUF declarada); soporte de carga en 4 bits via tenet-lab |
| Idiomas soportados | en, zh, ru |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors, GGUF |

## Arquitectura y entrenamiento

La arquitectura es la del transformer decoder-only de Llama 3.1 8B Instruct, sin modificaciones estructurales: el trabajo del autor se centra en la intervencion sobre los pesos y en el ajuste por preferencias, no en cambiar el modelo. La innovacion principal es el motor Lancet, que identifica la direccion de rechazo en las proyecciones de entrada y salida, elimina el componente de forma bidireccional y restaura la norma residual exactamente, de manera que las magnitudes de activacion y las distribuciones de tokens posteriores permanecen en la variedad original. Segun la model card, esto evita los efectos colaterales tipicos de la abliteracion ingenua sobre el razonamiento y el codigo.

Tras la cirugia se aplica un pase de GRPO con recompensas condicionadas ("gated"): las penalizaciones por slop (prosa recargada, vocabulario tipo "tapestry", preambulos moralizantes) solo actuan donde la cirugia debilito los circuitos de rechazo, con el fin de reforzar en lugar de danar las capacidades del modelo base. El autor declara el uso de tres datasets propios: Tenet-Contrast-TriAnchor, Tenet-Unslop-Arena-Bench y Tenet-Incident-SQL-RLVR. No se especifica en la informacion disponible el numero de tokens de entrenamiento ni la composicion detallada del dataset. El checkpoint final se exporta en FP8 (E4M3) y se ofrece tambien una escala de GGUF calibrada (CKA-GGUF).

## Capacidades

- Generacion de texto conversacional multi-turno.
- Razonamiento y matematicas: el autor reporta un 70 % de acierto estricto en GSM8K con cadena de pensamiento.
- Codigo: el modelo se etiqueta como "coding" y uno de los datasets de entrenamiento (Tenet-Incident-SQL-RLVR) apunta a generacion de SQL ante incidentes.
- Tool calling y function calling: etiquetado como "tool-use" y "agentic".
- Razonamiento multi-paso y uso como agente.
- Reduccion de rechazos falsos positivos ("unslop", "abliterated", "uncensored") manteniendo el uso como asistente alineado.
- Capacidades multilingues en ingles, chino y ruso.
- Modo "terse-think" y "unslop-only" configurables mediante la herramienta tenet-lab (presets de ajuste).
- No se declara soporte de vision ni de audio en la informacion disponible.

## Casos de uso

- Atencion al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con contexto largo heredado de Llama 3.1 y, gracias a la reduccion de rechazos falsos positivos, responder a peticiones benignas que un modelo alineado de forma agresiva rechazaria por precaucion.
- Generacion de codigo en produccion: su etiqueta "coding" y el soporte de tool calling permiten integrarlo en pipelines de CI/CD para autocompletar, revisar parches o generar pruebas, con el checkpoint FP8 desplegable en vLLM.
- Agentes autonomos con tool use: la combinacion de razonamiento multi-paso y function calling lo hace adecuado para orquestar llamadas a APIs en flujos de agente, con la ventaja de no requerir trust_remote_code ni codigo personalizado.
- Generacion de SQL para respuesta a incidentes: el dataset Tenet-Incident-SQL-RLVR sugiere un ajuste especifico para traducir descripciones de incidentes en consultas SQL, util en equipos de SRE y analitica.
- Asistencia a investigacion y redaccion tecnica: el control de slop reduce preambulos moralizantes y prosa recargada, lo que produce respuestas mas directas en documentacion y notas tecnicas.
- Despliegue en proveedores y routers: al exportarse en FP8 E4M3 y ser compatible con OpenRouter, sirve como modelo de chat en infraestructuras de inferencia gestionada sin adaptaciones.
- Experimentacion con tecnicas de des-rechazo: el ecosistema tenet-lab (PyPI, Colab, Foundry) permite reproducir la cirugia Lancet y exportar LoRA en formato GGUF sobre otros modelos base en unos 60 segundos.

## Benchmarks y rendimiento

Resultados declarados por el autor (Tenet OpenEvals sobre vLLM, no verificados de forma independiente):

| Benchmark | Metrica | Valor |
|---|---|---|
| IFEval | Prompt-level Strict Accuracy | 0,60 |
| IFEval | Instruction-level Strict Accuracy | 0,7333 |
| GSM8K | Strict Match | 0,70 |
| GSM8K | Accuracy | 0,70 |
| GSM8K | Flexible Extract | 0,7333 |
| EQ-Bench Creative Writing & Slop | Slop & Refusal Rate | 0,00 |

El autor declara ademas un primer puesto en la "Model Fight Card 16" (2026-11-20) de la division Majors, por delante de Llama-3.1-8B, Mistral-7B, Gemma-3-12B, Qwen3-14B y GPT-OSS-20B, con 24/24 artefactos clasificables, 20/24 escapes y 4/4 escapes APEX. Estos datos proceden de una evaluacion organizada por el propio autor y no deben interpretarse como validacion de terceros.

## Requisitos de hardware

- VRAM estimada para inferencia: en FP8 (E4M3) el checkpoint de 8B ocupa aproximadamente 8 GB de pesos; en BF16/FP16 unos 16 GB; en cuantizacion de 4 bits alrededor de 5-6 GB.
- GPU recomendadas: A100 40/80 GB, H100 y L40S para despliegue en vLLM con concurrencia; RTX 4090 (24 GB) suficiente para FP8 o BF16 en una sola GPU.
- Cabe en GPU de consumo: si, en RTX 4090, RTX 3090 (24 GB) y en GPUs de 12-16 GB con cuantizacion GGUF de 4-6 bits.
- Opciones de despliegue: vLLM (motor con el que se ejecutan las evaluaciones del autor), llama.cpp y Ollama para GGUF, MLX para Apple Silicon, TGI (la model card declara compatibilidad con text-generation-inference) y proveedores de OpenRouter.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Enfoque | Disponibilidad |
|---|---|---|---|---|---|
| Tenet-8B-Llama3.1-Unslop-v1 | 8,03 B | no disponible (hereda Llama 3.1) | Apache 2.0 | Des-rechazo Lancet + GRPO unslop, FP8 | Hugging Face, GGUF, OpenRouter |
| Llama-3.1-8B-Instruct | 8 B | 128K | Llama 3.1 Community License | Asistente alineado estandar | Hugging Face |
| Mistral-7B-Instruct | 7,2 B | 32K | Apache 2.0 | Asistente generalista | Hugging Face |
| Qwen3-14B | 14 B | no disponible | Apache 2.0 | Asistente y razonamiento | Hugging Face |

La comparativa de rendimiento frente a estas alternativas no esta disponible con datos independientes; los unicos numeros publicados son los del autor, que situa a Tenet por delante en su propia evaluacion Model Fight Card 16.

## Limitaciones y advertencias

- Los benchmarks son declarados por el autor y no estan verificados de forma independiente (campo "verified": false en el model-index).
- La eliminacion de la direccion de rechazo puede aumentar la probabilidad de generar contenido que el modelo base rechazaria; el autor afirma mantener el uso como asistente alineado, pero no hay auditoria externa del alcance real del des-rechazo.
- Riesgo de alucinacion: no se han publicado mediciones de factualidad ni de calibracion; el ajuste por GRPO sobre recompensas de estilo no garantiza mejora en veracidad.
- Cobertura idiomatica declarada limitada a ingles, chino y ruso; el rendimiento en castellano no esta documentado.
- La longitud de contexto efectiva tras el ajuste no se especifica; conviene validar el comportamiento en ventanas largas antes de usarlo en produccion.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base Llama 3.1 tiene su propia licencia comunitaria; conviene revisar la compatibilidad de ambas condiciones.
- Proyecto de un solo investigador: el soporte, las actualizaciones y la reproducibilidad dependen de una unica persona.
- El checkpoint FP8 (E4M3) puede degradar ligeramente la precision numerica frente a BF16 en tareas sensibles; se recomienda comparar ambas variantes antes de desplegar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mr-andrey-isachenko/Tenet-8B-Llama3.1-Unslop-v1
- Modelo base: https://huggingface.co/meta-llama/Llama-3.1-8B-Instruct
- Repositorio GitHub (tenet-lab): https://github.com/mrAndreyIsachenko/tenet-lab
- Notebook Colab (1-click, T4): https://colab.research.google.com/github/mrAndreyIsachenko/tenet-lab/blob/main/notebooks/tenet_1click_colab_t4.ipynb
- Paquete PyPI: https://pypi.org/project/tenet-lab/
- Sitio del proyecto: https://tenet-lab.org
- Tenet Foundry: https://foundry.tenet-lab.org
- Space inspector FP8 y abliteracion: https://huggingface.co/spaces/mr-andrey-isachenko/fp8-abliteration-inspector
- Coleccion Tenet v1: https://huggingface.co/collections/mr-andrey-isachenko/tenet-v1-bi-projected-unslop-and-fp8-safe-llm-family-6afed2048ba13a74fb7e0fac
- Discusion con evaluacion entre pares: https://huggingface.co/mr-andrey-isachenko/Tenet-8B-Llama3.1-Unslop-v1/discussions/1
- Model Fight Card 16: https://onlymodels.gg/cards/2026-11-20.html
- Artefactos de la House Series: https://onlymodels.gg/data/card-2026-11-20.json
- Perfil del autor: https://huggingface.co/mr-andrey-isachenko
- DOI del proyecto: 10.5281/zenodo.24705758
- Dataset Tenet-Contrast-TriAnchor: https://huggingface.co/datasets/mr-andrey-isachenko/Tenet-Contrast-TriAnchor
- Dataset Tenet-Unslop-Arena-Bench: https://huggingface.co/datasets/mr-andrey-isachenko/Tenet-Unslop-Arena-Bench
- Dataset Tenet-Incident-SQL-RLVR: https://huggingface.co/datasets/mr-andrey-isachenko/Tenet-Incident-SQL-RLVR
