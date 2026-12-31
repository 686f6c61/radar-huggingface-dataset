# ggufvault/Huihui-Qwen3.5-9B-abliterated-GGUF

## Resumen

`ggufvault/Huihui-Qwen3.5-9B-abliterated-GGUF` es una distribucion cuantizada en formato GGUF del modelo `huihui-ai/Huihui-Qwen3.5-9B-abliterated`, una variante "abliterated" (con las direcciones de rechazo suprimidas) del Qwen3.5-9B de la familia Qwen. La publica el usuario ggufvault a partir del checkpoint multimodal de huihui-ai, y ofrece cuantizaciones estaticas K-Quant (Q8_0, Q6_K, Q5_K_M, Q4_K_M) generadas con llama.cpp para su uso en Ollama, llama.cpp, LM Studio, Jan y Open WebUI.

El modelo parte de una arquitectura `Qwen3_5ForConditionalGeneration` con aproximadamente 9,2-9,65 mil millones de parametros, es multimodal (entrada de imagen, video y texto) y esta preparado para plantilla ChatML con soporte de razonamiento y de llamadas a herramientas. Su relevancia practica reside en que permite desplegar un modelo cercano a 9B con capacidades de vision y ausencia de filtros de rechazo en hardware de consumo, aprovechando las cuantizaciones de 4 a 6 bits.

La ficha se centra en lo que declara el repositorio: metodo de cuantizacion, conjunto de calibracion empleado y compatibilidad de runtime. Los datos sobre contexto, idiomas o resultados de benchmarks no estan detallados en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3_5ForConditionalGeneration (multimodal, image-text-to-text) |
| Parametros totales | 9,20B segun metadatos del Hub (9,65B segun la model card) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M (K-Quant estaticas) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo empaquetado es una conversion a GGUF con cuantizacion estatica K-Quant mediante llama.cpp del checkpoint `huihui-ai/Huihui-Qwen3.5-9B-abliterated`, cuyo linaje ascendente es `Qwen/Qwen3.5-9B`. La arquitectura declarada es `Qwen3_5ForConditionalGeneration`, con plantilla de chat ChatML "Thinking-Ready" copiada del modelo abliterated original (7.756 caracteres, compatible con `--jinja`). La plantilla Jinja incrustada en el tokenizer incluye marcadores de vision (`<|vision_start|>`, `<|image_pad|>`, `<|vision_end|>`) y de video (`<|video_pad|>`), lo que confirma el soporte multimodal en tiempo de ejecucion.

No se detalla en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset del modelo base ni la existencia de fases de RLHF o DPO. Si se documenta el proceso de cuantizacion: las K-Quants estaticas se calibran con el corpus `bartowski_v6` de GGUFVault, una mezcla estratificada multi-dominio que combina `Bartowski calibration_datav5.txt`, `teknium/OpenHermes-2.5`, `openai/gsm8k` y `iamtarun/python_code_instructions_18k_alpaca`, cubriendo conversacion multi-turno, llamadas a herramientas, razonamiento matematico y codigo. La variante "abliterated" procede de huihui-ai y suprime, mediante abliteracion, las direcciones capaces de inducir rechazos en el modelo original.

## Capacidades

- Generacion de texto conversacional multi-turno con plantilla ChatML y modo de razonamiento ("thinking-ready").
- Comprension de imagenes y video en entrada (pipeline `image-text-to-text`), con marcadores de vision y video en el chat template.
- Soporte de tool calling y function calling mediante bloques `<tools>` y `<tool_call>` en el formato de prompt.
- Ejecucion en agentes y razonamiento multi-paso, potenciado por el modo de pensamiento y por la mezcla de calibracion orientada a CoT.
- Generacion de codigo (la calibracion incluye instrucciones de Python) y resolucion de problemas matematicos (incluye gsm8k).
- Respuestas con menos rechazos al tratarse de una variante abliterated.
- Compatibilidad con runtimes locales: llama.cpp, Ollama, LM Studio, Jan y Open WebUI.

## Casos de uso

- Atencion al cliente automatizada: se desplegaria via Ollama o llama.cpp con la plantilla ChatML y los tokens EOS `<|im_end|>`/`<|im_start|>`, manteniendo conversaciones multi-turno sin filtros de rechazo que interrumpan el dialogo; el limite exacto de contexto no esta disponible.
- Analisis de imagenes en local: al ser un modelo image-text-to-text con marcadores de vision, se puede usar para describir capturas, extraer texto de imagenes o interpretar diagramas sin enviar datos a un servicio externo, usando `llama.cpp` o LM Studio.
- Agente con acceso a herramientas: el formato `<tools>`/`<tool_call>` permite integrarlo en un orquestador que llame a APIs internas (calendario, base de datos, busquedas) dentro de un flujo de varios pasos.
- Asistente de programacion: la mezcla de calibracion incluye instrucciones de codigo Python y el modelo base pertenece a la familia Qwen3.5, por lo que puede generar y revisar fragmentos de codigo en un IDE con extension compatible con GGUF (LM Studio o llama.cpp server).
- Investigacion de seguridad y red-teaming: al estar abliterated, sirve para estudiar la supresion de direcciones de rechazo, comparar respuestas con Qwen3.5-9B base y evaluar sesgos o riesgos antes de proponer mitigaciones.
- Procesamiento de documentos escaneados con modelos multimodal: combinando OCR visual con razonamiento textual en un pipeline llama.cpp, se pueden resumir facturas, formularios o recortes de prensa en maquinas sin GPU dedicada de alta gama.
- Traduccion y redaccion local sin censura: al no haber filtros de rechazo, es util en tareas editoriales o legales que tocan temas sensibles y en las que un modelo censurado bloquearia la respuesta; los idiomas exactos no estan documentados.

## Benchmarks y rendimiento

La model card incluye una imagen de resultados copiada del repositorio `Qwen/Qwen3.5-9B` (pre-cuantizacion), pero no transcribe cifras numericas en el texto. No se han publicado resultados de benchmarks textuales (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada de inferencia (valores tipicos para 9,2B en GGUF, no declarados en la model card): aproximadamente 5,5-6 GB para Q4_K_M, 6,5-7 GB para Q5_K_M, 7,5-8 GB para Q6_K y 9,5-10 GB para Q8_0, mas un margen adicional para el proyectr multimodal (`mmproj`) y la cache KV.
- GPU recomendadas: modelos de 12-16 GB como RTX 4070 Ti, RTX 4080 o RTX 4090 para Q5_K_M/Q6_K; tarjetas de 24 GB (RTX 3090, RTX 4090) o A100/H100 para Q8_0 y contextos largos.
- Cabe en GPU de consumo: si, en RTX 3060 12 GB, RTX 4060 Ti 16 GB o superiores con Q4_K_M; en GPUs de 8 GB conviene recurrir a Q4_K_M y contextos reducidos o a descarga parcial en CPU.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan y Open WebUI; los archivos estan etiquetados como compatibles con endpoints.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Multimodal | Licencia | Notas |
|---|---|---|---|---|---|
| ggufvault/Huihui-Qwen3.5-9B-abliterated-GGUF | ~9,2-9,65B | no disponible | si (imagen/video) | apache-2.0 | Variante abliterated y cuantizada en GGUF |
| huihui-ai/Huihui-Qwen3.5-9B-abliterated | ~9,2B | no disponible | si | apache-2.0 (segun ficha) | Checkpoint original sin cuantizar, pesos en safetensors |
| Qwen/Qwen3.5-9B | ~9B | no disponible | si | apache-2.0 (segun ficha) | Modelo oficial sin abliterar, con filtros de seguridad |
| ggufvault/Huihui-Qwen3.5-9B-abliterated-i1-GGUF | ~9,2B | no disponible | si | apache-2.0 (segun ficha) | Misma base con cuantizacion iMatrix iQuants (IQ4_NL, IQ4_XS, IQ3_M) |

## Limitaciones y advertencias

- Al ser una variante abliterated, se eliminan parcialmente los mecanismos de rechazo: el modelo es mas propenso a generar contenido sensible, legalmente discutible o danino, por lo que requiere moderacion adicional en produccion.
- Riesgo de alucinacion propio de modelos de ~9B en tareas abiertas; no hay evaluaciones de fidelidad publicadas en la informacion disponible.
- La cuantizacion introduce degradacion adicional, especialmente en los niveles Q4_K_M y en tareas de razonamiento o codigo; los benchmarks solo estan disponibles para el modelo base sin cuantizar.
- No se especifican la longitud de contexto maxima ni los idiomas soportados, por lo que el diseno de aplicaciones debe validarse empiricamente.
- La licencia apache-2.0 permite uso comercial, pero la modificacion abliterated puede implicar responsabilidades legales o de reputacion si se emplea en productos de cara al publico; la licencia no exime de cumplir normativa de contenido.
- El soporte multimodal en GGUF depende de que el runtime cargue correctamente el proyectr (`mmproj`) y de los tokens de vision incrustados en la plantilla; Ollama, LM Studio y llama.cpp pueden requerir configuraciones concretas que no se detallan en la ficha.

## Enlaces

- Hugging Face: https://huggingface.co/ggufvault/Huihui-Qwen3.5-9B-abliterated-GGUF
- Modelo base abliterated: https://huggingface.co/huihui-ai/Huihui-Qwen3.5-9B-abliterated
- Modelo original Qwen3.5-9B: https://huggingface.co/Qwen/Qwen3.5-9B
- Variante iQuants (i1-GGUF): https://huggingface.co/ggufvault/Huihui-Qwen3.5-9B-abliterated-i1-GGUF
- Perfil del cuantizador: https://huggingface.co/ggufvault
- Repositorio llama.cpp: https://github.com/ggml-org/llama.cpp
- Figura de benchmarks del modelo base: https://qianwen-res.oss-accelerate-overseas.aliyuncs.com/Qwen3.5/Figures/qwen3.5_small_size_score.png
