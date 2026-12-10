# krummholz-ai/Atlantic-27B-1.0

## Resumen

Atlantic 27B 1.0 es el modelo abierto de referencia de Krummholz AI, un laboratorio con sede en Belfast, Maine. Se trata de un modelo multimodal (texto e imagen) de 27.356 millones de parametros, publicado bajo licencia Apache 2.0 y disenado para ejecutarse en hardware propio. Su propuesta central combina razonamiento explicito antes de responder, busqueda de informacion antes de especular y una ventana de contexto declarada de 262.144 tokens (aunque el autor opera con 32.768 en la practica).

El modelo se distribuye principalmente en formato GGUF para su uso con llama.cpp y cuenta con un proyector de vision (`mmproj`) para procesar imagenes. Su interes actual radica en el equilibrio entre tamano (apto para hardware de consumo con cuantizacion Q4_K_M) y capacidades de razonamiento matematico y multimodal, con resultados destacados en pruebas held-out como HMMT November 2026, donde obtuvo un 82,5%.

La version 1.0 sustituye a Atlantic 27B v0.9 y a todas las ediciones anteriores de la familia de 27B, que quedan deprecadas aunque permanecen disponibles en Hugging Face. Krummholz AI publica simultaneamente un hermano menor, Atlantic Lite 4B 1.0, orientado a telefonos y portatiles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (texto + vision), con thinking mode por defecto; no se especifica mas detalle |
| Parametros totales | 27.356.728.560 (texto y vision); 26.895.998.464 segun safetensors |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 262.144 tokens (metadatos GGUF); operado a 32.768 (`-c 32768`) |
| Tipos de cuantizacion | GGUF (incluye Q4_K_M, la usada en los benchmarks); safetensors en BF16 |
| Idiomas soportados | Ingles declarado oficialmente; evaluado en MGSM en 11 idiomas (espanol, ruso, chino, aleman, tailandes, frances, japones, swahili, telugu, bengali) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF y safetensors |

## Arquitectura y entrenamiento

No se detalla en la informacion disponible la arquitectura interna mas alla de que se trata de un transformer multimodal que procesa texto e imagenes mediante un proyector de vision (`mmproj`). El modelo incorpora un modo de razonamiento (thinking) activado por defecto, que genera pasos intermedios antes de la respuesta final. La model card menciona que el modelo "piensa antes de responder y busca antes de adivinar", lo que sugiere un pipeline de tool use integrado con el kit de herramientas Krummholz.

El modelo base es Atlantic 27B v0.9, sobre el que se ha realizado un finetune. No se especifican en la informacion proporcionada el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO. La model card indica que se escanearon 2.793 archivos de entrenamiento y evaluacion (10,9 millones de lineas) sin encontrar solapamiento con HMMT November 2026, lo que confirma que dicho benchmark es held-out.

## Capacidades

- Generacion de texto y razonamiento con modo thinking activado por defecto.
- Razonamiento matematico de competicion (HMMT, MATH-500, GSM8K) y aritmetica multi-paso.
- Comprension de imagenes junto con texto (image-text-to-text) mediante proyector de vision.
- Tool calling / function calling, con un kit de herramientas propio de Krummholz (busqueda).
- Capacidades multilingues: evaluado en 11 idiomas en MGSM, aunque solo el ingles esta declarado oficialmente.
- Seguimiento de instrucciones (IFEval).
- Capacidad declarada de abstenerse justificadamente en lugar de responder de forma erronea con confianza (751 respuestas correctas o abstenciones justificadas y 0 respuestas erroneas con confianza en su puerta de publicacion de 832 preguntas).
- Soporte de contexto largo (hasta 262.144 tokens en metadatos, operado a 32.768).

## Casos de uso

- Razonamiento matematico asistido: resolucion de problemas de competicion y verificacion de calculos, aprovechando su 96,2% en MATH-500 y su modo thinking para descomponer pasos.
- Analisis de documentos con imagenes: extraccion y razonamiento sobre tablas, graficos o capturas combinadas con texto gracias al proyector de vision.
- Agentes con busqueda: integracion del kit de herramientas Krummholz para que el modelo consulte fuentes antes de responder, reduciendo especulacion en preguntas factuales.
- Atencion al cliente multilingue: conversaciones multi-turno con contexto largo (hasta 32.768 tokens operativos) y cobertura de idiomas como espanol, frances o aleman.
- Generacion y revision de codigo con soporte de tool calling en pipelines de CI/CD, usando el modo thinking para tareas de depuracion.
- Despliegue en hardware propio: inferencia local con llama.cpp sobre GPUs de consumo en cuantizacion Q4_K_M para prototipos y entornos con requisitos de privacidad.
- Evaluacion de fiabilidad: uso de su capacidad de abstencion justificada en sistemas donde una respuesta erronea con confianza es costosa (auditoria, compliance).

## Benchmarks y rendimiento

Resultados medidos por Krummholz sobre el archivo Q4_K_M servido con `llama-server`, herramientas desactivadas salvo indicacion.

| Benchmark | Resultado | Configuracion |
|---|---|---|
| HMMT November 2026 | 82,5% (IC 95%: 73,0-90,5) | 63 problemas, 2 muestras; thinking on; temp 1.0, top_k 20, top_p 0.95; 32.768 max tokens; held-out |
| MATH-500 | 96,2% (481/500) | thinking on; Math-Verify 0.9.0; nivel 5: 91,0% |
| ARC-Challenge | 96,6% (1.132/1.172) | thinking off, greedy |
| GSM8K | 96,4% (1.272/1.319) | thinking off, greedy |
| MGSM (11 idiomas) | 90,3% (2.484/2.750) | thinking off, greedy; ingles 97,6%, espanol 94,8% |
| IFEval | 82,4% estricto a nivel de prompt (446/541); 86,1% laxo; 88,0% estricto a nivel de instruccion | thinking off, greedy |
| MMLU-Pro (muestra de 980 preguntas) | 78,1% (765/980) | thinking off, greedy |

Comparativa publicada por el autor (cifras externas segun cada desarrollador, salvo marcas H de Stanford HELM y V de vals.ai):

| Modelo | MMLU-Pro | MATH-500 | GSM8K | IFEval | MGSM |
|---|---|---|---|---|---|
| Atlantic 27B 1.0 | 78,1 | 96,2 | 96,4 | 82,4 | 90,3 |
| Gemma 4 31B | 85,2 | - | - | - | - |
| Gemma 3 27B | 67,5 | 89,0 (a) | 95,9 | 90,4 | - |
| OLMo 3.1 32B Think | - | 96,2 (b) | - | 93,8 | - |
| Mistral Small 3.2 24B | 69,1 | 69,4 (a) | - | - | - |
| Phi-4-reasoning-plus (14B) | 76,0 | - | - | 84,9 | - |
| Nemotron 3 Nano 30B-A3B | 78,3 | - | - | - | - |
| gpt-oss-20b | 74,0 H | 94,2 V | - | 73,2 H | - |
| gpt-oss-120b | 79,5 H | 94,8 V | - | 83,6 H | - |
| Llama 3.3 70B | 68,9 | 77,0 (a) | - | 92,1 | 91,1 |

(a) MATH completo (5.000 problemas), no MATH-500. (b) La model card indica "MATH". Las configuraciones difieren entre fuentes, por lo que la comparacion es orientativa.

## Requisitos de hardware

- VRAM estimada: en Q4_K_M el archivo ocupa una fraccion de los 37,7 GB del repo completo; el modelo de 27B en 4 bits requiere aproximadamente 16-18 GB de VRAM, aunque la cifra exacta no esta publicada en la informacion disponible.
- GPU recomendadas: para BF16 completo se necesitan del orden de 54 GB (A100 80GB, H100); en Q4_K_M cabe en GPUs de consumo de gama alta como RTX 4090 (24 GB) o RTX 3090.
- Cabe en GPU de consumo: si, en cuantizacion Q4_K_M o inferior (por ejemplo, Q4_K_S, Q3) en tarjetas de 16-24 GB.
- Opciones de despliegue: llama.cpp (`llama-server`) es el entorno de referencia usado por el autor; el tag `endpoints_compatible` sugiere compatibilidad con endpoints tipo API. vLLM, TGI u Ollama no se mencionan en la informacion disponible.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Atlantic 27B 1.0 | 27,4B | 262.144 (operado 32.768) | Apache 2.0 | Hugging Face (GGUF y safetensors) | Multimodal, thinking on, tool use |
| Gemma 3 27B IT | 27B | no disponible | Gemma license | Google / Hugging Face | Mejor IFEval (90,4) y MMLU-Pro menor (67,5) |
| OLMo 3.1 32B Think | 32B | no disponible | Apache 2.0 | Hugging Face | MATH-500 empatado (96,2), mejor IFEval (93,8) |
| Mistral Small 3.2 24B | 24B | no disponible | Apache 2.0 | Hugging Face | MMLU-Pro 69,1; sin datos de GSM8K |
| Llama 3.3 70B | 70B | no disponible | Llama license | Meta / Hugging Face | Mejor MGSM (91,1) e IFEval (92,1), mucho mayor |

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la informacion disponible; al entrenarse principalmente en ingles puede presentar sesgos culturales y linguisticos en otros idiomas.
- Riesgo de alucinacion: mitigado parcialmente por la capacidad de abstencion justificada, pero no eliminado. La model card remite a la seccion "Known limitations" para SimpleQA sin herramientas, cuyos datos no se incluyen aqui.
- Limitaciones de contexto: aunque los metadatos GGUF declaran 262.144 tokens, el autor opera a 32.768, por lo que el rendimiento real mas alla de esa cifra no esta validado.
- Idioma: solo el ingles esta declarado oficialmente; el soporte de otros idiomas se limita a la evaluacion MGSM y no esta garantizado.
- IFEval es su punto debil relativo: 82,4% estricto a nivel de prompt, por debajo de varios competidores (Gemma 3 27B, OLMo 3.1 32B, Phi-4-reasoning-plus, gpt-oss-120b, Llama 3.3 70B).
- En HMMT, 19 de 126 respuestas se truncaron en el limite de 32.768 tokens y se contaron como incorrectas, lo que sugiere dificultades con razonamientos muy largos bajo restricciones de longitud.
- Licencia Apache 2.0: permite uso comercial sin restricciones adicionales conocidas, aunque conviene verificar los terminos de las herramientas Krummholz y del proyector de vision.
- Las versiones anteriores (v0.9 y ediciones previas) estan deprecadas y sin soporte.

## Enlaces

- Hugging Face: https://huggingface.co/krummholz-ai/Atlantic-27B-1.0
- Notas de publicacion: https://krummholz.ai/field-notes/atlantic-1-0/
- Model card en krummholz.ai: https://krummholz.ai/llms/model-cards/atlantic-1-0/
- Atlantic Lite 4B 1.0: https://huggingface.co/krummholz-ai/Atlantic-Lite-4B-1.0
- Modelo base (v0.9): https://huggingface.co/krummholz-ai/Atlantic-27B-v0.9
- Gemma 3 technical report (referencia comparativa): https://arxiv.org/abs/2503.19786
- OLMo 3.1 32B Think: https://huggingface.co/allenai/Olmo-3.1-32B-Think
- Mistral Small 3.2 24B: https://huggingface.co/mistralai/Mistral-Small-3.2-24B-Instruct-2506
- Phi-4-reasoning-plus: https://huggingface.co/microsoft/Phi-4-reasoning-plus
- Nemotron 3 Nano 30B-A3B: https://huggingface.co/nvidia/NVIDIA-Nemotron-3-Nano-30B-A3B-BF16
- Gemma 4 model card: https://ai.google.dev/gemma/docs/core/model_card_4
