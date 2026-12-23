# ggufvault/Qwen3.5-9B-Claude-3xMerge-UNCENSORED-heretic-GGUF

## Resumen

Qwen3.5-9B-Claude-3xMerge-UNCENSORED-heretic GGUF es una version cuantizada en formato GGUF del modelo multimodal Qwen3.5-9B-Claude-3xMerge-UNCENSORED-heretic, producida por el usuario ggufvault a partir del modelo base publicado por xtools-at. El modelo combina la familia Qwen3.5 con tres fusiones (merges) entrenadas sobre trazas de razonamiento de modelos tipo Claude, orientadas a razonamiento, generacion de codigo y comportamiento agentico. El modelo base deriva a su vez de la fusion Qwen3.5-9B-Claude-3xMerge y ha sido modificado con tecnicas de "abliteration" (descrita como heretic) para reducir los rechazos en las respuestas.

Este repositorio contiene los pesos cuantizados en K-Quants estaticos (Q8_0, Q6_K, Q5_K_M y Q4_K_M), generados con llama.cpp, junto con los ficheros mmproj necesarios para el procesamiento de vision. La cuantizacion permite ejecutar un modelo de aproximadamente 9.200 millones de parametros en GPUs de consumo y en CPU, usando entornos como Ollama, llama.cpp, LM Studio, Jan u Open WebUI. El repositorio tiene un tamano total de 22,6 GB y acumula 1.887 descargas desde su creacion el 20 de diciembre de 2026.

La relevancia de esta publicacion radica en que facilita el despliegue local de un modelo multimodal con soporte de razonamiento y tool calling, bajo licencia Apache 2.0, sin dependencia de APIs externas. Ahora bien, las modificaciones para eliminar rechazos implican un riesgo evidente de que el modelo utilice filtros de seguridad relajados, por lo que su uso en produccion debe evaluarse con cautela.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3_5ForConditionalGeneration (transformer multimodal con vision) |
| Parametros totales | 9.197.093.888 segun los metadatos del Hub; la model card indica 9,41B |
| Parametros activos | no disponible (no se declara arquitectura MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M (K-Quants estaticos); variantes iMatrix en repositorio separado |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (llama.cpp), con ficheros mmproj para vision |

## Arquitectura y entrenamiento

El modelo se basa en la arquitectura Qwen3_5ForConditionalGeneration, un transformer multimodal que acepta entradas de texto e imagen (pipeline image-text-to-text). El modelo base, xtools-at/Qwen3.5-9B-Claude-3xMerge-UNCENSORED-heretic, procede de una fusion triple (3xMerge) de la familia Qwen3.5-9B con modelos entrenados sobre trazas de razonamiento y codigo de modelos tipo Claude. Entre los conjuntos de datos declarados figuran armand0e/claude-fable-5-claude-code, lambda/hermes-agent-reasoning-traces, Jackrong/Claude-opus-4.7-TraceInversion-5000x y Jackrong/Claude-opus-4.6-TraceInversion-9000x.

Sobre esa fusion se aplica una modificacion de tipo abliteration orientada a eliminar rechazos, cuyos hiperparametros se documentan en la model card: start_layer_index 16, end_layer_index 23, preserve_good_behavior_weight 0,6496, steer_bad_behavior_weight 0,0006, overcorrect_relative_weight 0,9719 y neighbor_count 14. La propia model card indica que los rechazos bajan de 99/100 en el modelo original a 1/100 en esta variante, con una divergencia KL de 0,0205 respecto al original. La cuantizacion GGUF se realizo con llama.cpp usando el corpus de calibracion denominado bartowski_v6 (mezcla de chat, tool calling, CoT y codigo: Bartowski calibration_datav5, teknium/OpenHermes-2.5, openai/gsm8k e iamtarun/python_code_instructions_18k_alpaca). No se detalla el numero de tokens de entrenamiento ni si hubo RLHF o DPO.

## Capacidades

- Generacion de texto multiturno con plantilla ChatML compatible con modo de razonamiento ("thinking-ready").
- Razonamiento de tipo chain-of-thought, con etiquetas think segun la model card.
- Generacion de codigo y asistencia de programacion.
- Capacidades agenticas y tool calling / function calling, con formato JSON de herramientas documentado en la model card.
- Capacidades multimodales de vision: entrada image-text-to-text con tokens de imagen (vision_start, image_pad, vision_end) y soporte de ficheros mmproj.
- Soporte declarado de razonamiento multietapa y trazas de agente.
- Compatibilidad con endpoints y entornos de inferencia locales (llama.cpp, Ollama, LM Studio, Jan, Open WebUI).
- Capacidades multilingues: no disponible (no se declaran idiomas soportados).

## Casos de uso

- Asistente de programacion local: el modelo puede generar y revisar codigo en entornos de desarrollo sin conexion, usando el formato de tool calling para invocar funciones del proyecto; la licencia Apache 2.0 permite integrarlo en herramientas internas.
- Agente automatizado con function calling: sirve para construir agentes que llaman APIs o ejecutan acciones paso a paso, gracias a la plantilla de herramientas documentada y al entrenamiento con trazas de razonamiento agentico.
- Analisis de imagenes con texto: al ser un modelo image-text-to-text con soporte mmproj, puede describir capturas, extraer texto de imagenes o responder preguntas sobre documentos graficos en un flujo local.
- Prototipado de asistentes conversacionales sin filtros restrictivos: para investigacion sobre comportamiento de modelos, evaluacion de seguridad o experimentacion con prompts red team, donde interesa observar respuestas sin rechazos.
- Razonamiento matematico asistido: entrenado sobre gsm8k y trazas de razonamiento, puede resolver problemas de varios pasos utilizados en entornos educativos o de validacion de pipelines.
- Procesamiento de documentacion tecnica en local: permite resumir y consultar documentacion extensa en equipos sin acceso a la nube, desplegando el GGUF con Ollama o llama.cpp.
- Evaluacion comparativa de cuantizaciones: este repositorio permite medir el impacto de Q4_K_M, Q5_K_M y Q6_K frente al modelo base en calidad de codigo y razonamiento, ya que incluye el mismo modelo en varios niveles de cuantizacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card incluye unicamente metricas del proceso de modificacion del modelo base:

| Metrica | Este modelo | Modelo original (Qwen3.5-9B-Claude-3xMerge) |
|---|---|---|
| Rechazos | 1/100 | 99/100 |
| Divergencia KL | 0,0205 | 0 (por definicion) |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita en la informacion. Como referencia orientativa para 9,2B parametros: Q8_0 aproximadamente 9-10 GB, Q6_K unos 7-8 GB, Q5_K_M unos 6-7 GB y Q4_K_M unos 5-6 GB (estimacion orientativa, no publicada por el autor).
- GPU recomendadas: no disponible en la informacion.
- Cabe en GPU de consumo: con Q4_K_M y Q5_K_M deberia ser viable en GPU de 8-12 GB (estimacion orientativa, no confirmada por el autor).
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI. Para vision es necesaria la carga del fichero mmproj correspondiente.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de datos de rendimiento de este modelo ni de alternativas comparables en la informacion proporcionada, por lo que la comparativa cuantitativa no esta disponible. A nivel de ficha:

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen3.5-9B-Claude-3xMerge-UNCENSORED-heretic GGUF (este) | 9,2B (metadatos Hub) / 9,41B (model card) | no disponible | apache-2.0 | GGUF en Hugging Face |
| xtools-at/Qwen3.5-9B-Claude-3xMerge-UNCENSORED-heretic (base) | 9,41B | no disponible | apache-2.0 | pesos originales en Hugging Face |
| xtools-at/Qwen3.5-9B-Claude-3xMerge | no disponible | no disponible | apache-2.0 | pesos originales en Hugging Face |

## Limitaciones y advertencias

- El modelo incorpora una modificacion de tipo abliteration para reducir rechazos (los rechazos pasan de 99/100 a 1/100 segun la model card), lo que implica filtros de seguridad relajados y riesgo alto de respuestas inapropiadas o perjudiciales.
- Riesgo de alucinacion no cuantificado en la informacion disponible; como modelo de 9B, cabe esperar errores en tareas de conocimiento denso.
- No se declaran idiomas soportados ni longitud de contexto, por lo que su idoneidad multilingue o para contextos largos no puede verificarse con los datos disponibles.
- La divergencia KL de 0,0205 respecto al modelo original indica cambios no triviales en la distribucion de salida derivados de la modificacion.
- La model card embebe una identidad personalizada en la plantilla de chat ("You are Qwythos, a model created by Empero AI"), lo que puede afectar a la consistencia de respuestas identitarias.
- Aunque la licencia es Apache 2.0, los datos de entrenamiento subyacentes (trazas de modelos tipo Claude) no vienen detallados, por lo que conviene revisar implicaciones de uso antes de explotacion comercial.
- Para uso en produccion se recomienda validar el comportamiento con pruebas propias, dado que no hay benchmarks publicados y la cuantizacion K-Quant puede degradar ligeramente la calidad.
- El repositorio pesa 22,6 GB, lo que requiere planificar el almacenamiento local antes de la descarga.

## Enlaces

- Repositorio GGUF: https://huggingface.co/ggufvault/Qwen3.5-9B-Claude-3xMerge-UNCENSORED-heretic-GGUF
- Modelo base: https://huggingface.co/xtools-at/Qwen3.5-9B-Claude-3xMerge-UNCENSORED-heretic
- Linea original: https://huggingface.co/xtools-at/Qwen3.5-9B-Claude-3xMerge
- Variantes iMatrix (iQuants): https://huggingface.co/ggufvault/Qwen3.5-9B-Claude-3xMerge-UNCENSORED-heretic-i1-GGUF
- Perfil del autor de la cuantizacion: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Dataset armand0e/claude-fable-5-claude-code: https://huggingface.co/datasets/armand0e/claude-fable-5-claude-code
- Dataset lambda/hermes-agent-reasoning-traces: https://huggingface.co/datasets/lambda/hermes-agent-reasoning-traces
- Dataset Jackrong/Claude-opus-4.7-TraceInversion-5000x: https://huggingface.co/datasets/Jackrong/Claude-opus-4.7-TraceInversion-5000x
- Dataset Jackrong/Claude-opus-4.6-TraceInversion-9000x: https://huggingface.co/datasets/Jackrong/Claude-opus-4.6-TraceInversion-9000x
