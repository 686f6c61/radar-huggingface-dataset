# ggufvault/Crow-9B-HERETIC-4.6-GGUF

## Resumen

Crow-9B-HERETIC-4.6-GGUF es la version cuantizada en formato GGUF del modelo Crownelius/Crow-9B-HERETIC-4.6, publicada por el usuario ggufvault el 28 de diciembre de 2026. Se trata de un modelo multimodal de tipo image-text-to-text con arquitectura Qwen3_5ForConditionalGeneration (exportada como clase compatible con `transformers`), pensado para despliegue local en llama.cpp, Ollama, LM Studio, Jan y Open WebUI.

El modelo parte de una linea de derivacion que incluye trohrbaugh/Qwen3.5-9B-heretic-v2 y, en ultima instancia, Qwen/Qwen3.5-9B. La variante "heretic" reduce drasticamente las negativas del modelo original: segun las cifras copiadas de la model card del upstream, pasa de 100/100 rechazos a 6/100 con una divergencia KL de 0,0793 frente al original. Es, por tanto, un modelo orientado a usos creativos y agenticos sin las restricciones de rechazo tipicas de los modelos alineados por defecto.

La relevancia practica reside en que ofrece un modelo de ~9.400 millones de parametros con vision, soporte de tool calling y agentes, plantilla ChatML lista para razonamiento (etiquetas think) y cuantizaciones Q5_K_M y Q4_K_M que caben en GPUs de consumo, todo bajo licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3_5ForConditionalGeneration (transformers) / Qwen3.5 multimodal |
| Parametros totales | 9,41B segun model card; 8.953.803.264 parametros de pesos en metadatos del Hub |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M (static K-quants via llama.cpp) |
| Idiomas soportados | en, zh, ru, es, fr, it, ja, ko |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (con mmproj para vision), plantilla de chat embebida en `tokenizer.chat_template` |

## Arquitectura y entrenamiento

La arquitectura corresponde a Qwen3_5ForConditionalGeneration, el modelo multimodal de Qwen3.5 (vision + texto), con proyector multimodal (`mmproj`) que se distribuye junto a los ficheros GGUF. La model card incluye la plantilla Jinja2 completa embebida (7.756 caracteres), con marcadores `<|vision_start|>`, `<|image_pad|>`, `<|video_pad|>` y `<|vision_end|>`, lo que confirma soporte tanto de imagenes como de video, aunque el pipeline declarado es image-text-to-text. La plantilla adopta formato ChatML (Qwen / thinking-ready) con tokens de parada `<|im_end|>` y `<|im_start|>`, y dispone de una variante con bloque `<tools>` para tool calling.

El modelo base Crow-9B-HERETIC-4.6 fue entrenado o ajustado sobre los datasets crownelius/Creative_Writing_ShareGPT_Enhanced, microsoft/rStar-Coder, peteromallet/dataclaw-peteromallet, crownelius/Opus-4.6-Reasoning-3300x, openbmb/UltraData-Math y un dataset listado como "Unreleased/Dataset". No se detallan en la informacion disponible el numero de tokens, la composicion exacta ni la existencia de fases de RLHF o DPO. La model card upstream (trohrbaugh/Qwen3.5-9B-heretic-v2) indica que la variante "heretic" tiene como objetivo reducir el comportamiento de rechazo, con un resultado medido de 6/100 rechazos frente a 100/100 del modelo Qwen original y una divergencia KL de 0,0793. La cuantizacion se realizo con llama.cpp en modo static K-quants.

## Capacidades

- Generacion de texto multimodal: entrada de texto e imagen (y video segun la plantilla de chat).
- Razonamiento con etiquetas think, segun la plantilla ChatML "thinking-ready".
- Tool calling / function calling mediante el bloque `<tools>` de la plantilla.
- Uso como agente y razonamiento multi-paso (tag `agent`).
- Generacion de codigo (dataset microsoft/rStar-Coder en el entrenamiento).
- Matematicas (dataset openbmb/UltraData-Math en el entrenamiento).
- Escritura creativa (dataset crownelius/Creative_Writing_ShareGPT_Enhanced).
- Soporte multilingue en ingles, chino, ruso, espanol, frances, italiano, japones y coreano.
- Compatibilidad con endpoints y ecosistemas de runtime locales (llama.cpp, Ollama, LM Studio, Jan, Open WebUI).

## Casos de uso

- Asistente local de escritura creativa: el modelo base se ajusta sobre Creative_Writing_ShareGPT_Enhanced y su variante "heretic" admite tematicas que los modelos alineados rechazan; la cuantizacion Q4_K_M permite ejecutarlo en un portatil con 8-12 GB de VRAM.
- Agente de automatizacion en local: la plantilla de chat embebida incluye el bloque `<tools>` y los ficheros GGUF son compatibles con Ollama y llama.cpp, por lo que se puede desplegar un agente con function calling sin infraestructura en la nube.
- Analisis de imagenes en escritorio: el repo incluye el fichero `mmproj` para vision; se integra en LM Studio u Open WebUI para tareas de descripcion de imagenes, extraccion de informacion de capturas o diagnostico visual.
- Revision de codigo y desarrollo asistido offline: el entrenamiento con rStar-Coder permite utilizar el modelo como copiloto local para generacion y explicacion de codigo, sin enviar codigo a terceros.
- Atencion al cliente multilingue en local: con soporte para ocho idiomas (en, zh, ru, es, fr, it, ja, ko) y formato de chat estandar, se puede usar como backend de un chatbot desplegado en servidor propio con Open WebUI.
- Tutor de matematicas: los datos de UltraData-Math permiten usarlo para explicaciones paso a paso de problemas, con el modo think de la plantilla ChatML para mostrar el razonamiento.
- Evaluacion de riesgo de rechazo en investigacion: el propio autor mide rechazos (6/100 frente a 100/100 del original) y divergencia KL (0,0793), por lo que puede servir como referencia en estudios sobre comportamiento de seguridad en modelos abiertos.

## Benchmarks y rendimiento

La model card no incluye resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.). Solo aporta las metricas comparativas del upstream:

| Metric | Crow-9B-HERETIC-4.6 | Qwen/Qwen3.5-9B original |
|---|---|---|
| KL divergence | 0,0793 | 0 (por definicion) |
| Refusals | 6/100 | 100/100 |

No se han publicado resultados de benchmarks adicionales en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: con 9,41B parametros y cuantizacion Q4_K_M el modelo ocupa aproximadamente 5-6 GB; con Q5_K_M aproximadamente 6-7 GB; sumar 1-2 GB para el `mmproj` de vision y el contexto KV cache.
- GPU recomendadas para produccion: A100 40/80GB, H100, L40S, RTX A6000.
- GPU de consumo: viable en RTX 4090 (24 GB) y RTX 3090; tambien en tarjetas de 12-16 GB con Q4_K_M y contexto moderado (RTX 4080, RTX 4070 Ti, RTX 3060 12 GB).
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI; compatible ademas con endpoints compatibles (tag `endpoints_compatible`). No se menciona vLLM ni TGI en la informacion (los GGUF solo los sirve vLLM de forma experimental).
- Tamano de repo: 7,1 GB en total (todos los ficheros GGUF + mmproj).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Vision | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Crow-9B-HERETIC-4.6-GGUF | 9,41B | no disponible | si (mmproj) | Apache 2.0 | GGUF en Hugging Face, local |
| Crownelius/Crow-9B-HERETIC-4.6 | no disponible | no disponible | no disponible | no disponible en esta info | Hugging Face (pesos originales) |
| trohrbaugh/Qwen3.5-9B-heretic-v2 | no disponible | no disponible | no disponible | no disponible | Hugging Face |
| Qwen/Qwen3.5-9B | 9B (clase) | no disponible | si | no disponible en esta info | Hugging Face |

Las cifras de rendimiento de los tres ultimos no aparecen en la informacion proporcionada; la unica comparativa cuantitativa disponible es la tabla de rechazos y divergencia KL del apartado anterior.

## Limitaciones y advertencias

- Sesgos conocidos: al ser un modelo "heretic" con solo 6/100 rechazos, es previsible que produzca contenido que los modelos alineados filtran; no es recomendable para aplicaciones orientadas a usuarios finales sin moderacion adicional.
- Riesgo de alucinacion: no hay datos de benchmarks ni evaluacion de fidelidad; asumir comportamiento tipico de un modelo de 9B sin RLHF documentado.
- La model card no documenta el contexto maximo ni la composicion exacta del dataset ("Unreleased/Dataset").
- Idiomas: aunque se declaran ocho, no hay evaluacion por idioma; el espanol y otros idiomas europeos podrian rendir peor que ingles y chino.
- Vision: aunque hay `mmproj` y la plantilla define imagenes y video, el pipeline declarado es image-text-to-text; el soporte de video no esta confirmado fuera de la plantilla.
- Licencia: Apache 2.0 en esta cuantizacion, pero el uso comercial debe verificar la licencia del modelo base Crownelius/Crow-9B-HERETIC-4.6 y de Qwen3.5, que no se especifica en la informacion disponible.
- El repositorio tiene 0 descargas y 0 likes, creado y actualizado el mismo dia; no hay validacion comunitaria documentada.
- La cuantizacion static K-quants puede introducir degradacion ligera respecto a los pesos originales; usar Q8_0 si la VRAM lo permite.

## Enlaces

- Repositorio GGUF: https://huggingface.co/ggufvault/Crow-9B-HERETIC-4.6-GGUF
- Modelo base: https://huggingface.co/Crownelius/Crow-9B-HERETIC-4.6
- Upstream heretic: https://huggingface.co/trohrbaugh/Qwen3.5-9B-heretic-v2
- Modelo original Qwen3.5: https://huggingface.co/Qwen/Qwen3.5-9B
- Perfil del cuantizador: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Ollama: https://ollama.com/
- LM Studio: https://lmstudio.ai/
- Open WebUI: https://openwebui.com/
- Jan: https://jan.ai/
- Datasets: https://huggingface.co/datasets/crownelius/Creative_Writing_ShareGPT_Enhanced, https://huggingface.co/datasets/microsoft/rStar-Coder, https://huggingface.co/datasets/peteromallet/dataclaw-peteromallet, https://huggingface.co/datasets/crownelius/Opus-4.6-Reasoning-3300x, https://huggingface.co/datasets/openbmb/UltraData-Math
