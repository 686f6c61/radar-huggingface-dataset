# ggufvault/Qwen3.5-9B-Claude-4.6-HighIQ-THINKING-HERETIC-UNCENSORED-GGUF

## Resumen

Qwen3.5-9B-Claude-4.6-HighIQ-THINKING-HERETIC-UNCENSORED-GGUF es una version cuantizada en formato GGUF del modelo DavidAU/Qwen3.5-9B-Claude-4.6-HighIQ-THINKING-HERETIC-UNCENSORED, publicada por el usuario ggufvault. Se trata de un derivado de la familia Qwen3.5 de 9B parametros, afinado por DavidAU a partir de trohrbaugh/Qwen3.5-9B-heretic-v2, orientado a escritura creativa, generacion de tramas y narrativa sin las restricciones de contenido habituales en los modelos base. La arquitectura declarada es Qwen3_5ForConditionalGeneration, con capacidad multimodal de tipo image-text-to-text (vision) y un total de 8.953.803.264 parametros segun los metadatos del Hub (la model card indica 9.41B).

El repositorio ofrece cuantizaciones estaticas K-Quants (Q8_0, Q6_K, Q5_K_M, Q4_K_M) generadas con llama.cpp, listas para ejecutarse en Ollama, llama.cpp, LM Studio, Jan y Open WebUI. Incluye ademas el proyector multimodal (mmproj) necesario para el procesamiento de imagenes. Su relevancia actual radica en que permite desplegar localmente un modelo de ~9B con vision y modo de razonamiento (etiquetas think) en hardware de consumo, bajo licencia Apache 2.0.

La model card documenta el proceso de calibracion de las cuantizaciones (corpus bartowski_v6 hibrido de chat, herramientas, codigo y cadena de pensamiento), pero no publica resultados de benchmarks.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3_5ForConditionalGeneration (transformer multimodal, image-text-to-text) |
| Parametros totales | 8.953.803.264 (~8,95B segun metadatos del Hub; la model card indica 9.41B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M (K-Quants estaticos); variantes i1 (IQ4_NL, IQ4_XS, IQ3_M, etc.) en repositorio separado |
| Idiomas soportados | en, zh |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (con mmproj para vision); tambien etiquetado como transformers |

Otros datos: tamano del repositorio 32.0 GB; plantilla de chat ChatML (Qwen / Thinking-Ready), 7.756 caracteres, compatible con `--jinja`; tokens de parada `<|im_end|>` y `<|im_start|>`; pipeline image-text-to-text; descargas registradas 1.871; creado y actualizado el 2026-12-15.

## Arquitectura y entrenamiento

El modelo subyacente es un transformer multimodal de la familia Qwen3.5 con 8,95B parametros (9,41B segun la model card), capaz de procesar entradas de texto e imagen. La version GGUF conserva la plantilla ChatML con soporte de vision (`<|vision_start|>`, `<|image_pad|>`, `<|vision_end|>`) y de video (`<|video_pad|>`), ademas de un formato especifico para tool calling con etiquetas `<tool_call>`. El modelo base fue afinado por DavidAU sobre trohrbaugh/Qwen3.5-9B-heretic-v2, un linaje orientado a eliminar las restricciones de contenido ("heretic" y "uncensored" en la denominacion), y el nombre sugiere un destilado o ajuste inspirado en el estilo de razonamiento de Claude 4.6, aunque no se documentan los datos exactos de ese ajuste.

La cuantizacion se realizo con llama.cpp mediante K-Quants estaticos y un proyector multimodal (mmproj). La calibracion empleo el corpus GGUFVault v6 Hybrid (Chat + Tool + Code + CoT), compuesto por `Bartowski calibration_datav5.txt`, `teknium/OpenHermes-2.5`, `openai/gsm8k` e `iamtarun/python_code_instructions_18k_alpaca`, con 40 chunks de 512 tokens (~20.480 tokens de calibracion). No se dispone de informacion sobre el numero total de tokens de entrenamiento del modelo base, la composicion completa del dataset ni si se aplicaron tecnicas de RLHF o DPO.

## Capacidades

- Generacion de texto conversacional en ingles y chino.
- Razonamiento con modo de pensamiento (etiquetas think), segun la plantilla ChatML "Thinking-Ready".
- Escritura creativa y narrativa: generacion de tramas, subtramas, continuacion de escenas y ficcion, segun las etiquetas del repositorio.
- Procesamiento multimodal de imagen y texto (pipeline image-text-to-text) mediante el proyector mmproj; la plantilla admite tambien marcadores de video.
- Tool calling / function calling mediante el formato `<tool_call>` con argumentos JSON.
- Capacidad de seguir conversaciones multi-turno con plantilla ChatML.
- Comportamiento "uncensored": el ajuste del modelo base elimina parte de los filtros de contenido, lo que amplia el rango de tematicas admitidas a costa de controles de seguridad reducidos.
- No se documentan capacidades de audio ni de generacion de imagenes.

## Casos de uso

- Escritura creativa y generacion de ficcion: el modelo esta afinado especificamente para story generation, plot generation y scene continue, por lo que puede emplearse como asistente de redaccion narrativa en un editor o pipeline de contenido, manteniendo coherencia de personajes y tramas en conversaciones multi-turno.
- Generacion de subtramas y desarrollo de guiones: dado su enfoque en sub-plot generation, resulta adecuado para expandir ideas en estructuras narrativas ramificadas, con el modo think activado para planificar antes de escribir.
- Analisis de imagenes con descripcion textual: al ser image-text-to-text con mmproj, puede recibir una imagen y generar descripciones, resumenes o textos asociados, por ejemplo para catalogar material visual o redactar pies de foto.
- Despliegue local en estaciones de trabajo: las cuantizaciones Q4_K_M y Q5_K_M permiten ejecutar el modelo con llama.cpp, Ollama o LM Studio en equipos sin GPU de datacenter, util para prototipado y pruebas de concepto.
- Integracion como backend conversacional en Open WebUI o Jan: la plantilla ChatML y los tokens de parada documentados facilitan su conexion directa con interfaces de chat locales.
- Automatizacion con tool calling: el formato `<tool_call>` con JSON permite conectar el modelo a funciones externas (busqueda, calculo, APIs) en flujos de agentes sencillos, aunque no se documenta soporte de razonamiento multi-paso avanzado.
- Experimentacion academica con modelos sin filtros: util para estudiar el comportamiento de modelos "heretic" o para tareas donde el filtrado de contenido del modelo base resulta limitante, siempre con las advertencias de seguridad correspondientes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

La model card unicamente describe el corpus de calibracion de las cuantizaciones (bartowski_v6, ~20.480 tokens) y no incluye metricas de MMLU, HumanEval, GSM8K ni comparaciones con otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia (segun cuantizacion, aproximada para ~9B parametros): Q8_0 en torno a 10-11 GB; Q6_K ~9-10 GB; Q5_K_M ~8-9 GB; Q4_K_M ~7-8 GB. Debe anadirse el proyector mmproj y el contexto KV cache, que incrementan el consumo.
- GPU recomendadas: para Q8_0 o Q6_K, GPUs de 16 GB o mas (RTX 4080/4090, A100 40GB, H100) para mayor comodidad; para Q4_K_M, GPUs consumer de 8-12 GB (RTX 3060 12GB, RTX 4070) pueden ser suficientes con contexto moderado.
- Cabe en GPU consumer: si, especialmente en cuantizaciones Q4_K_M y Q5_K_M con tarjetas de 8-12 GB; el modo vision requiere memoria adicional para el mmproj.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI (todas mencionadas en la model card); el repositorio tambien indica compatibilidad con transformers y endpoints.
- Latencia y throughput estimados: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Vision | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.5-9B-Claude-4.6-HighIQ-THINKING-HERETIC-UNCENSORED (GGUF, este) | ~8,95B (9,41B segun card) | no disponible | Si (mmproj) | apache-2.0 | GGUF en Hugging Face |
| DavidAU/Qwen3.5-9B-Claude-4.6-HighIQ-THINKING-HERETIC-UNCENSORED (base) | ~9,41B | no disponible | Si | apache-2.0 | Pesos originales en Hugging Face |
| trohrbaugh/Qwen3.5-9B-heretic-v2 (linaje) | ~9B | no disponible | no disponible | no disponible | Hugging Face |
| ggufvault/Qwen3.5-9B-...-i1-GGUF (variantes i1) | ~9B | no disponible | Si | apache-2.0 | GGUF iMatrix en Hugging Face |

No se dispone de datos de rendimiento para establecer comparaciones cuantitativas con alternativas de la misma categoria; las diferencias entre las versiones listadas son de formato (GGUF estatico frente a iQuants) y de linaje de ajuste.

## Limitaciones y advertencias

- El ajuste "uncensored"/"heretic" reduce los filtros de seguridad del modelo base: puede generar contenido sensible, ofensivo o inapropiado, lo que exige controles adicionales en cualquier despliegue en produccion.
- Riesgo de alucinacion no evaluado: no hay benchmarks publicados que midan la fiabilidad factual del modelo.
- Idiomas limitados a ingles y chino (en, zh); el rendimiento en castellano no esta documentado.
- La longitud de contexto no se especifica en la informacion disponible, lo que impide planificar usos con documentos largos.
- La licencia apache-2.0 se declara en el repositorio, pero el modelo base y el linaje heretic pueden tener condiciones adicionales no detalladas; conviene revisar las fichas de los modelos upstream antes de uso comercial.
- La model card no documenta el proceso de entrenamiento ni los datos del ajuste, por lo que no se puede auditar el origen del comportamiento del modelo.
- El repositorio ocupa 32.0 GB y las cuantizaciones Q8_0 requieren hardware de gama alta para inferencia fluida.
- El nombre del modelo sugiere una inspiracion en Claude 4.6, pero no hay evidencia documentada de que se trate de un destilado real de ese modelo; debe tratarse como una denominacion comercial del autor del ajuste.
- El proyector multimodal (mmproj) es necesario para las capacidades de vision; sin el, el modelo funciona solo como modelo de texto.

## Enlaces

- Repositorio GGUF: https://huggingface.co/ggufvault/Qwen3.5-9B-Claude-4.6-HighIQ-THINKING-HERETIC-UNCENSORED-GGUF
- Modelo base: https://huggingface.co/DavidAU/Qwen3.5-9B-Claude-4.6-HighIQ-THINKING-HERETIC-UNCENSORED
- Linaje upstream: https://huggingface.co/trohrbaugh/Qwen3.5-9B-heretic-v2
- Variantes i1 (iQuants): https://huggingface.co/ggufvault/Qwen3.5-9B-Claude-4.6-HighIQ-THINKING-HERETIC-UNCENSORED-i1-GGUF
- Perfil del cuantizador: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Dataset de calibracion OpenHermes-2.5: https://huggingface.co/datasets/teknium/OpenHermes-2.5
- Dataset GSM8K: https://huggingface.co/datasets/openai/gsm8k
- Dataset Python code instructions: https://huggingface.co/datasets/iamtarun/python_code_instructions_18k_alpaca
