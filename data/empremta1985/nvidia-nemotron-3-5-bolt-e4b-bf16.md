# Empremta1985/NVIDIA-Nemotron-3.5-Bolt-E4B-BF16

## Resumen

NVIDIA-Nemotron-3.5-Bolt-E4B-BF16 es un modelo de lenguaje pequeno (SLM) desarrollado por NVIDIA Corporation como un post-entrenamiento sobre Google Gemma-4-E4B-it. Se distribuye en precision completa BF16 y esta orientado a asistentes de voz y dispositivo locales, personas interactivas e interfaces embebidas donde la latencia de primer token (TTFT) y el consumo de memoria son criticos. El modelo conserva las capacidades conversacionales de Gemma y las mejora en uso de herramientas multi-turno, seguimiento de instrucciones y grounding de entrada.

La arquitectura es la de Gemma-4-E4B, con 8 mil millones de parametros totales y 4 mil millones efectivos, lo que lo situa en la categoria de modelos eficientes para despliegue en hardware modesto. Soporta una longitud de contexto de hasta 64K tokens tanto en entrada como en salida, e incluye modos controlables por plantilla de chat para razonamiento (thinking) y conversacion. La licencia OpenMDW-1.1 permite uso comercial y no comercial.

El modelo es relevante ahora porque NVIDIA lo publica junto con recetas de entrenamiento, datos y un drafter de decodificacion especulativa (DFlash) que acelera la inferencia, ademas de una version cuantizada Q4_K_M de aproximadamente 4 GB. Esto lo convierte en una opcion practica para pipelines de agentes en el borde y para experimentacion reproducible con pesos abiertos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Gemma-4-E4B (transformer, segun model card) |
| Parametros totales | 7.996.156.490 (~8B) |
| Parametros activos | 4B efectivos (segun model card) |
| Longitud de contexto | 64K tokens de entrada y 64K de salida |
| Tipos de cuantizacion | BF16 (esta release); Q4_K_M disponible en NVIDIA-Nemotron-3.5-Bolt-E4B-4GB; NVFP4 en el drafter DFlash |
| Idiomas soportados | en, ar, bg, cs, da, de, el, es, et, fi, fr, hi, hr, hu, id, it, ja, ko, lt, lv, nl, no, pl, pt, ro, ru, sk, sl, sv, th, tr, uk, vi, zh (35 idiomas) |
| Licencia | OpenMDW-1.1 (uso comercial y no comercial) |
| Formato de pesos | safetensors (BF16), transformers |

## Arquitectura y entrenamiento

El modelo parte de google/gemma-4-E4B-it y se post-entrena con datos de NVIDIA (nvidia/nemotron-pre-training-datasets y nvidia/nemotron-post-training-v3). La model card indica que el corte de los datos de post-entrenamiento es mayo de 2026 y que el desarrollo se realizo entre diciembre de 2025 y mayo de 2026. No se detalla en la informacion disponible el numero exacto de tokens de entrenamiento ni la composicion completa del dataset, ni si se emplearon tecnicas especificas de RLHF o DPO; la model card solo menciona "post-training" sobre el modelo base.

La innovacion tecnica destacable es el soporte de decodificacion especulativa mediante un drafter companero (NVIDIA-Nemotron-3.5-Bolt-E4B-BF16-DFlash-NVFP4), que permite acelerar la generacion en vLLM con el metodo "dflash". Ademas, el modelo expone controles de plantilla de chat para activar o desactivar el modo razonamiento (enable_thinking) y el modo conversacional (conversational_mode), asi como un presupuesto de razonamiento en tiempo de ejecucion. La configuracion recomendada de muestreo es temperatura 1.0 y top_p 0.95 en ambos modos.

## Capacidades

- Generacion de texto y conversacion multi-turno con contexto de hasta 64K tokens.
- Razonamiento controlable mediante modo thinking activable por plantilla de chat y presupuesto de razonamiento en runtime.
- Uso de herramientas y function calling multi-turno mejorado respecto al modelo base, con parser de tool calls "gemma4" en vLLM.
- Razonamiento multi-paso y comportamiento agentico para asistentes interactivos.
- Capacidades multilingues en 35 idiomas, incluidos espanol, ingles, aleman, frances, japones, coreano, chino, arabe y hindi.
- Modo conversacional controlable por plantilla (conversational_mode).
- Aunque el pipeline tag es image-text-to-text y el modelo base es multimodal, la configuracion de despliegue recomendada limita imagen, video y audio a 0, por lo que en esta release el uso previsto es texto a texto.

## Casos de uso

- Asistentes de voz locales: el modelo esta disenado para baja latencia de primer token y bajo consumo de memoria, lo que permite integrarlo en dispositivos de voz que necesitan respuestas rapidas sin depender de la nube.
- Interfaces embebidas y de borde: con 4B parametros efectivos y una version Q4_K_M de ~4 GB, puede desplegarse en hardware con recursos limitados para tareas de asistencia en tiempo real.
- Personas interactivas: el modo conversacional y el control de razonamiento permiten ajustar el estilo y la profundidad de las respuestas en aplicaciones de compania digital o avatares.
- Agentes con uso de herramientas: el soporte de tool calling multi-turno y el parser gemma4 en vLLM facilitan pipelines de agentes que consultan APIs o ejecutan acciones encadenadas.
- Atencion al cliente automatizada: la ventana de 64K tokens permite gestionar conversaciones largas con historial extenso y documentos de referencia en el mismo contexto.
- Generacion de codigo asistida en local: aunque no es su foco principal, el modelo puede integrarse en editores o pipelines de CI/CD con function calling para tareas de autocompletado y explicacion de codigo en entornos con GPU modesta.
- Procesamiento multilingue: la cobertura de 35 idiomas lo hace util para clasificacion, resumen o traduccion asistida en productos con audiencia internacional.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 16 GB solo para pesos, mas cache KV; el repo ocupa 16.1 GB, por lo que se recomienda al menos 24 GB de VRAM para contexto moderado.
- GPU recomendadas: H100 para el ejemplo oficial de vLLM con una sola GPU; A100 40/80 GB para despliegues con contexto largo; RTX 4090 (24 GB) para BF16 con contexto limitado.
- Version cuantizada Q4_K_M (~4 GB): cabe en GPU de consumo con 8-12 GB de VRAM y en sistemas con llama.cpp u Ollama.
- Opciones de despliegue: vLLM (v0.31.0 recomendado en la model card), transformers; para cuantizacion Q4_K_M se puede usar llama.cpp u Ollama, aunque no se detalla en la informacion disponible.
- Aceleracion: decodificacion especulativa con el drafter DFlash NVFP4 en vLLM, configurando method "dflash" y un numero de tokens especulativos (el ejemplo usa 7 con una secuencia concurrente).
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| NVIDIA-Nemotron-3.5-Bolt-E4B-BF16 | 8B totales / 4B efectivos | 64K | OpenMDW-1.1 | Hugging Face (esta release) |
| google/gemma-4-E4B-it | No disponible en la informacion | No disponible en la informacion | No disponible en la informacion | Hugging Face |
| NVIDIA-Nemotron-3.5-Bolt-E4B-4GB (Q4_K_M) | 8B totales / 4B efectivos | 64K (segun model card) | OpenMDW-1.1 | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Riesgo de alucinacion inherente a los modelos de lenguaje; no se documentan tasas especificas en la informacion disponible.
- Sesgos conocidos: no se detallan en la model card; al derivar de Gemma-4-E4B-it, puede heredar sesgos del modelo base y de los datos de NVIDIA.
- Aunque el pipeline tag es image-text-to-text, la configuracion de despliegue recomendada desactiva imagen, video y audio, por lo que no debe asumirse capacidad multimodal operativa en esta release.
- El corte de datos de post-entrenamiento es mayo de 2026; el conocimiento sobre eventos posteriores es limitado.
- La licencia OpenMDW-1.1 permite uso comercial, pero conviene revisar sus terminos completos antes de desplegar en produccion.
- El rendimiento con decodificacion especulativa depende de la configuracion (numero de secuencias concurrentes y tokens especulativos); el ejemplo oficial usa una sola secuencia.
- No se han publicado benchmarks en la informacion disponible, por lo que las afirmaciones de mejora en tool use e instruction following provienen de la model card y no de evaluaciones independientes verificadas aqui.

## Enlaces

- Hugging Face: https://huggingface.co/Empremta1985/NVIDIA-Nemotron-3.5-Bolt-E4B-BF16
- Modelo base: https://huggingface.co/google/gemma-4-E4B-it
- Drafter DFlash: https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Bolt-E4B-BF16-DFlash-NVFP4
- Version Q4_K_M: https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Bolt-E4B-4GB
- Pagina de desarrollador Nemotron: https://developer.nvidia.com/nemotron
- Informe tecnico (PDF): https://research.nvidia.com/labs/nemotron/files/NVIDIA-Nemotron-3.5-Bolt-E4B-4GB-Technical-Report.pdf
- Blog: https://research.nvidia.com/labs/nemotron/NVIDIA-Nemotron-3.5-Bolt-E4B-4GB/
- Licencia OpenMDW-1.1: https://openmdw.ai/license/1-1/
- Repositorio de la licencia: https://github.com/OpenMDW/OpenMDW/blob/main/1.1/LICENSE.OpenMDW-1.1
- Discord NVIDIA AI Developer: https://discord.gg/9xpKQtVvrk
- Paper referenciado (arxiv:2509.04292): https://arxiv.org/abs/2509.04292
