# DALabCommunity/Haidass-Translate2.0-143M

## Resumen

Haidass-Translate2.0-143M es un modelo de traduccion automatica bidireccional ingles-chino simplificado desarrollado por DALabCommunity. Con 146,4 millones de parametros, es un modelo de lenguaje causal (arquitectura "Haidass", etiquetada como LLM en la documentacion del autor) disenado especificamente para traduccion en dispositivo, con una longitud de contexto nativa de 2.048 tokens.

El modelo llega como evolucion de Haidass-Translate-143M (version 1.0), mejorando los resultados en FLORES+ devtest en +3,37 BLEU (en→zh) y +5,19 BLEU (zh→en). Su relevancia radica en que supera a Qwen3-0.6B (4 veces mas grande) en ambas direcciones y se aproxima a modelos de 1,8B como Hy-MT3-1.8B con un tamano 12 veces menor, lo que lo hace adecuado para despliegues en dispositivos con recursos limitados.

El modelo se distribuye bajo licencia Apache 2.0, con versiones cuantizadas INT8 (145 MiB) e INT4 (94 MiB) publicadas por el mismo autor para inferencia directa con `transformers`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Haidass (LLM causal, segun etiquetado del autor) |
| Parametros totales | 146.420.938 (146M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 2.048 tokens |
| Tipos de cuantizacion | FP32 (pesos completos), INT8, INT4 (versiones separadas en el Hub) |
| Idiomas soportados | Ingles (en) y chino simplificado (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (requiere `trust_remote_code=True`) |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura propia denominada "Haidass", clasificada como LLM (modelo de lenguaje causal) en las tablas comparativas del autor. La model card no detalla la estructura interna (numero de capas, dimensiones de atencion, tipo de atencion, etc.), por lo que estos datos no estan disponibles en la informacion proporcionada.

El entrenamiento parte de un modelo base preentrenado, segun se deduce del experimento de control "Drafter-143M": un modelo con configuracion, datos y receta de entrenamiento identicos a Haidass-Translate-143M (1.0) pero inicializado aleatoriamente, que obtiene solo 12,04 / 5,47 BLEU en FLORES-200 dev (en→zh / zh→en) frente a los 30,36 / 17,04 del modelo 1.0. Esto cuantifica la contribucion del preentrenamiento del modelo base. No se especifican el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO.

La inferencia se realiza con decodificacion greedy (`do_sample=False`, `num_beams=1`) y `use_cache=False` en los ejemplos de uso. El modelo requiere `trust_remote_code=True` tanto en el tokenizer como en el modelo, lo que implica codigo personalizado en el repositorio.

## Capacidades

- Traduccion automatica bidireccional ingles ↔ chino simplificado.
- Generacion de texto conversacional mediante plantilla de chat (`apply_chat_template`).
- Instrucciones de traduccion en ambos idiomas: prompt en ingles para en→zh y prompt en chino para zh→en.
- Contexto nativo de 2.048 tokens, adecuado para parrafos y documentos cortos.
- No se documentan capacidades de tool calling, function calling, agentes, razonamiento multi-paso, vision, audio ni modo de razonamiento extendido.
- Capacidad multilingue limitada a los dos idiomas declarados (en, zh); no hay soporte documentado para otros idiomas.

## Casos de uso

- Traduccion en dispositivo (on-device): con 94 MiB en INT4 y 145 MiB en INT8, el modelo cabe en moviles, navegadores o dispositivos embebidos para traducir texto en local sin conexion, manteniendo la privacidad del contenido.
- Traduccion de interfaces y contenido web: integrado en un pipeline de localizacion para traducir cadenas de UI, descripciones de producto y documentacion de en a zh (o viceversa) con latencia baja gracias a su tamano reducido.
- Atencion al cliente bilingue: el modelo puede traducir mensajes de usuarios entre ingles y chino en conversaciones multi-turno, usando la plantilla de chat y el contexto de 2.048 tokens para mantener el hilo de la conversacion.
- Procesamiento de correos y mensajes: traduccion automatica de correos electronicos y mensajes de chat en un servidor con CPU o GPU de gama baja, donde modelos de 0,5B-1,8B serian demasiado costosos en memoria.
- Subtitulado y traduccion de contenido multimedia: traduccion de subtitulos o transcripciones en lotes, aprovechando la decodificacion greedy determinista para resultados reproducibles.
- Preprocesamiento en pipelines de datos: traduccion masiva de corpus en→zh o zh→en para alimentar modelos mayores o sistemas de recuperacion, con un coste computacional muy bajo por documento.
- Traduccion en entornos con restricciones de memoria: despliegue en contenedores o funciones serverless con limites estrictos de RAM/VRAM, donde la version INT4 de menos de 100 MiB es viable.

## Benchmarks y rendimiento

Resultados en FLORES-200 dev (997 en→zh + 997 zh→en, greedy, SacreBLEU 2.6.0):

| Modelo | Parametros | Arquitectura | en→zh BLEU | en→zh chrF++ | zh→en BLEU | zh→en chrF++ |
|---|---:|---|---:|---:|---:|---:|
| Hy-MT3-1.8B | 1800M | LLM | 49,81 | 32,73 | 33,70 | 60,86 |
| Qwen3.8-27B (w8a8) | 27B | LLM | 44,37 | 29,08 | 30,00 | 57,37 |
| Haidass-Translate2.0-143M | 146M | Haidass | 34,20 | 23,98 | 22,61 | 51,63 |
| Haidass-Translate2.0-143M-INT8 | 146M | Haidass | 34,16 | 24,00 | 22,57 | 51,55 |
| Haidass-Translate2.0-143M-INT4 | 146M | Haidass | 33,17 | 23,35 | 22,01 | 50,90 |
| Qwen3-0.6B | 600M | LLM | 30,94 | 21,10 | 20,21 | 48,62 |
| Haidass-Translate-143M (1.0) | 143M | LLM | 30,36 | 20,97 | 17,04 | 45,32 |
| Qwen2.5-0.5B-Instruct | 500M | LLM | 28,96 | 19,65 | 18,09 | 45,85 |
| M2M-100-418M | 418M | Seq2Seq | 28,04 | 20,53 | 20,58 | 48,79 |
| NLLB-200-distilled-600M | 600M | Seq2Seq | 22,44 | 16,74 | 25,71 | 52,28 |
| Drafter-143M (control) | 143M | LLM | 12,04 | 9,43 | 5,47 | 27,31 |

Resultados en FLORES+ devtest (1.012 en→zh + 1.012 zh→en, greedy):

| Modelo | Parametros | Arquitectura | en→zh BLEU | en→zh chrF++ | zh→en BLEU | zh→en chrF++ |
|---|---:|---|---:|---:|---:|---:|
| Qwen3.8-27B (w8a8) | 27B | LLM | 45,59 | 29,49 | 30,08 | 57,33 |
| Hy-MT3-1.8B | 1800M | LLM | 44,26 | 28,86 | 26,56 | 55,49 |
| Haidass-Translate2.0-143M-INT8 | 146M | Haidass | 33,83 | 24,19 | 21,10 | 50,47 |
| Haidass-Translate2.0-143M | 146M | Haidass | 33,69 | 24,10 | 21,21 | 50,55 |
| Haidass-Translate2.0-143M-INT4 | 146M | Haidass | 33,18 | 23,74 | 19,89 | 49,55 |
| Qwen3-0.6B | 600M | LLM | 31,76 | 21,48 | 19,66 | 48,14 |
| Haidass-Translate-143M (1.0) | 143M | LLM | 30,32 | 20,63 | 16,02 | 44,53 |
| Qwen2.5-0.5B-Instruct | 500M | LLM | 29,32 | 19,95 | 18,04 | 46,00 |
| M2M-100-418M | 418M | Seq2Seq | 28,29 | 20,60 | 19,52 | 47,87 |
| NLLB-200-distilled-600M | 600M | Seq2Seq | 23,07 | 16,94 | 24,30 | 51,48 |
| Drafter-143M (control) | 143M | LLM | 10,93 | 9,00 | 5,82 | 26,83 |

## Requisitos de hardware

- VRAM estimada para inferencia en FP32: aproximadamente 0,6 GB para los pesos (146M parametros x 4 bytes), mas el overhead de activaciones y KV cache para 2.048 tokens.
- VRAM estimada en INT8: 145 MiB de pesos segun el autor; el consumo total con activaciones sera ligeramente superior.
- VRAM estimada en INT4: 94 MiB de pesos segun el autor; cabe en menos de 100 MiB.
- GPU recomendadas: al ser un modelo de 146M, funciona en cualquier GPU consumer (RTX 3060, RTX 4060, RTX 4090), en GPUs de datacenter (A100, H100) y previsiblemente en CPU para inferencia en lotes pequenos.
- Cabe en GPU consumer: si, en practicamente cualquier GPU con al menos 1 GB de VRAM en FP32 y en GPUs integradas o dispositivos moviles en INT4.
- Opciones de despliegue: inferencia directa con `transformers` (verificado con versiones 4.57+ y 5.2+) usando `trust_remote_code=True` y `use_cache=False`. No se documentan integraciones con vLLM, llama.cpp, Ollama o TGI; al requerir codigo personalizado (`trust_remote_code`), el soporte en esos motores no esta garantizado.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | en→zh BLEU (devtest) | zh→en BLEU (devtest) | Licencia | Disponibilidad |
|---|---:|---|---:|---:|---|---|
| Haidass-Translate2.0-143M | 146M | 2.048 | 33,69 | 21,21 | Apache 2.0 | Hugging Face (FP32, INT8, INT4) |
| Qwen3-0.6B | 600M | no disponible | 31,76 | 19,66 | no disponible en la informacion | Hugging Face |
| Qwen2.5-0.5B-Instruct | 500M | no disponible | 29,32 | 18,04 | no disponible en la informacion | Hugging Face |
| M2M-100-418M | 418M | no disponible | 28,29 | 19,52 | no disponible en la informacion | Hugging Face |
| NLLB-200-distilled-600M | 600M | no disponible | 23,07 | 24,30 | no disponible en la informacion | Hugging Face |
| Hy-MT3-1.8B | 1800M | no disponible | 44,26 | 26,56 | no disponible en la informacion | Hugging Face (tencent) |

Haidass-Translate2.0-143M lidera en en→zh entre los modelos de menos de 1B y supera a Qwen3-0.6B y Qwen2.5-0.5B-Instruct en ambas direcciones, con un tamano 3-4 veces menor. En zh→en, NLLB-200-distilled-600M obtiene un BLEU superior (24,30 frente a 21,21), aunque con 4 veces mas parametros. Hy-MT3-1.8B, 12 veces mayor, mantiene una ventaja clara en ambas direcciones.

## Limitaciones y advertencias

- Solo soporta ingles y chino simplificado; no hay capacidades documentadas para otros idiomas.
- La longitud de contexto de 2.048 tokens limita la traduccion a documentos cortos; los ejemplos de uso fijan `max_new_tokens` en `min(640, 2048 - longitud_entrada)`.
- Requiere `trust_remote_code=True`, lo que implica ejecutar codigo personalizado del repositorio; conviene auditar dicho codigo antes de usarlo en produccion.
- Los ejemplos de inferencia usan `use_cache=False`, lo que puede aumentar la latencia en secuencias largas al no reutilizar la cache KV.
- Riesgo de alucinacion y errores en nombres propios: la propia model card muestra casos de la version 1.0 con nombres propios mal traducidos, clausulas omitidas y alucinaciones, corregidos en la 2.0; esto indica que el fenomeno es relevante en esta familia de modelos.
- No se documentan sesgos conocidos ni evaluaciones de robustez fuera de FLORES.
- La licencia Apache 2.0 permite uso comercial, pero no se especifican restricciones adicionales en la informacion proporcionada.
- El modelo esta etiquetado como `text-generation` y `conversational`, pero su entrenamiento esta orientado a traduccion; usarlo como chatbot general no esta respaldado por evaluaciones.
- Los datos de arquitectura interna y de entrenamiento son escasos, lo que dificulta evaluar su comportamiento fuera de los benchmarks publicados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/DALabCommunity/Haidass-Translate2.0-143M
- Version INT8: https://huggingface.co/DALabCommunity/Haidass-Translate2.0-143M-INT8
- Version INT4: https://huggingface.co/DALabCommunity/Haidass-Translate2.0-143M-INT4
- Version 1.0: https://huggingface.co/DALabCommunity/Haidass-Translate-143M
- Demo en Hugging Face Spaces: https://huggingface.co/spaces/umeiko/haidass-translate-app
- Modelo de referencia Hy-MT3-1.8B: https://huggingface.co/tencent/Hy-MT3-1.8B
