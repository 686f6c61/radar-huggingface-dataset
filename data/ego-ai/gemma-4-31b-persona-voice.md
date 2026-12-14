# ego-ai/Gemma-4-31B-Persona-Voice

## Resumen

Gemma-4-31B-Persona-Voice es un ajuste fino (finetune) del modelo google/gemma-4-31B-it desarrollado por ego-ai, orientado a conversacion de voz de extremo a extremo (speech-to-speech) con un tono humano y natural. El modelo resuelve el problema de construir agentes telefonicos y de voz totalmente locales, sin depender de APIs propietarias, y se presenta como alternativa open source a soluciones cerradas tipo GPT-Live. Emplea la arquitectura multimodal image-text-to-text de la familia Gemma 4, con 31.273.088.876 parametros totales y pesos en BF16 de 62,6 GB en disco.

El ajuste esta pensado para funcionar con el razonamiento desactivado (thinking off), con temperatura recomendada de 0,9 y una longitud de contexto de servicio de 16.384 tokens en vLLM. Se distribuye bajo licencia Apache-2.0, igual que el modelo base, e integra con el stack open-cascade del mismo autor para montar una pila completa de llamada (modelo mas voz local) en una sola GPU.

La relevancia actual reside en que demuestra que un agente de voz conversacional de calidad puede desplegarse en hardware de 24 a 80 GB, con latencias de respuesta medias de 1,83 s en GPU de 80 GB y 2,17 s en GPU de 48 GB, y con resultados ciegos favorables frente a GPT-Live (17 a 9 en 31 llamadas).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal image-text-to-text (familia Gemma 4) |
| Parametros totales | 31.273.088.876 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 16.384 tokens (configuracion de servicio en vLLM) |
| Tipos de cuantizacion | BF16, FP8 (en carga con vLLM), W4A16, GGUF Q4_K_M e IQ4_XS, MLX 4-bit y 6-bit |
| Idiomas soportados | en (ingles) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (BF16); variantes GGUF y MLX en repos separados |

## Arquitectura y entrenamiento

El modelo parte de google/gemma-4-31B-it, un transformer multimodal de la familia Gemma 4 con capacidad de procesar imagen y texto (pipeline image-text-to-text). Sobre esa base, ego-ai ha realizado un finetune orientado a conversacion de voz, ajustado explicitamente con el modo de razonamiento desactivado, de ahi que la configuracion recomendada de vLLM incluya `enable_thinking: false` en la plantilla de chat. No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO.

Como innovaciones tecnicas destacables, el autor publica los pesos BF16 fusionados como referencia canonica para todas las cuantizaciones (GGUF, MLX y W4A16), y verifica la coherencia entre backends: el GGUF BF16 en llama.cpp coincide con BF16 en vLLM en el 98,9 % de los tokens siguientes top-1 en 32 prompts de llamada y 90 posiciones. El modelo se integra con open-cascade, que selecciona FP8 en carga de forma automatica y monta la pila completa de voz local.

## Capacidades

- Generacion de texto conversacional orientada a voz, con estilo humano y natural para llamadas telefonicas.
- Speech-to-speech dentro de la pila open-cascade (modelo mas voz local), no como modulo aislado de ASR o TTS.
- Conversacion multi-turno con gestion de contexto de hasta 16.384 tokens en servicio.
- Soporte de tool calling y function calling a traves del servidor compatible con la API de OpenAI de vLLM (modelo servido como `call`).
- Capacidades multimodales heredadas de la base image-text-to-text (entrada de imagen y texto).
- Modo de razonamiento desactivable; el ajuste esta afinado con thinking off.
- Integracion con LiveKit para agentes de voz en tiempo real.
- Capacidades multilingues limitadas al ingles segun los metadatos del modelo.

## Casos de uso

- Atencion al cliente telefonica automatizada: el modelo puede mantener conversaciones multi-turno con contexto de hasta 16.384 tokens, respondiendo con una latencia mediana de 1,83 s en GPU de 80 GB, adecuada para interacciones telefonicas naturales.
- Agentes de voz para reservas y citas: con tool calling sobre la API compatible de vLLM, el modelo puede consultar disponibilidad y confirmar reservas dentro de la misma llamada.
- Recepcionista virtual para pequenas empresas: desplegado en una GPU de 48 GB (A40, A6000, L40S) con MAX_LEN=2000, cubre llamadas de varios minutos con un pico de 44,3 GiB y respuestas en 2,17 s.
- Encuestas y cualificacion de leads por telefono: el tono humano y la gestion de turnos permiten conversaciones de captacion con guion abierto y registro de respuestas.
- Soporte de primer nivel en mesa de ayuda: combinado con function calling para abrir tickets o consultar estado de incidencias en sistemas internos.
- Asistentes de voz integrados en aplicaciones LiveKit: el tag livekit y el stack open-cascade permiten incorporar el modelo a salas de voz en tiempo real con voz local Apache-2.0 (`TTS_VOICE=aiden`).
- Despliegue en estaciones de trabajo con GPU de consumo: mediante la variante W4A16 en vLLM o Q4_K_M/IQ4_XS en llama.cpp para GPUs de 24 GB, y MLX 4-bit/6-bit en Apple Silicon.

## Benchmarks y rendimiento

| Metrica | Resultado |
|---|---|
| Llamadas ciegas frente a GPT-Live | 17 a 9 (31 llamadas) |
| Tasa de victoria con juez IA frente a GPT-Live | 72 % |
| Tasa de victoria con juez IA frente a Gemma 4 31B base | 68 % |
| Coincidencia top-1 GGUF BF16 (llama.cpp) vs BF16 (vLLM) | 98,9 % (32 prompts, 90 posiciones) |
| Latencia mediana de respuesta, GPU 80 GB (pila completa) | 1,83 s (llamada de 13 min, 82 de 82 lineas respondidas) |
| Latencia mediana de respuesta, GPU 48 GB (pila completa) | 2,17 s (llamada de 3 min, 15 de 15 lineas respondidas) |
| Pico de VRAM, GPU 80 GB | 71,2 GiB |
| Pico de VRAM, GPU 48 GB | 44,3 GiB |

No se han publicado resultados de benchmarks academicos (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- Pesos BF16 completos: 62,6 GB en disco; cuantizados a FP8 en carga con vLLM ocupan 30,6 GiB.
- GPU de 80 GB (A100, H100): pila completa de llamada local con pico de 71,2 GiB y latencia mediana de 1,83 s. En A100 (Ampere) no usar `--kv-cache-dtype fp8`; en H100 (Hopper) si.
- GPU de 48 GB (A40, A6000, L40S): pila completa con pico de 44,3 GiB y latencia mediana de 2,17 s; en tarjetas Ampere fijar `MAX_LEN=2000`.
- GPU de 24 GB: usar la variante W4A16 para vLLM o Q4_K_M/IQ4_XS del repositorio GGUF principal.
- Apple Silicon: variantes MLX 4-bit o 6-bit.
- Despliegue: vLLM 0.31.0 (servidor compatible con OpenAI, nombre de modelo `call`, temperatura 0,9, thinking off, `--enable-prefix-caching`), transformers, llama.cpp (GGUF), MLX y el stack open-cascade (`MODEL_WEIGHTS=ego-ai/Gemma-4-31B-Persona-Voice ./up.sh`).
- `--kv-cache-dtype fp8` recomendado en Ada, Hopper y Blackwell (RTX 4090, L40S, H100, RTX PRO 6000); omitir en Ampere (A100, A40, A6000).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Gemma-4-31B-Persona-Voice | 31,3 B | 16.384 tokens (servicio) | Speech-to-speech conversacional | Apache-2.0 | Hugging Face (BF16, GGUF, MLX, W4A16) |
| google/gemma-4-31B-it (base) | 31,3 B | no disponible | Multimodal image-text-to-text generalista | Apache-2.0 | Hugging Face |
| GPT-Live | no disponible | no disponible | Voz conversacional propietaria | Propietaria | API cerrada |

El ajuste supera al modelo base en un 68 % de victorias con juez IA y a GPT-Live en un 72 %, segun los datos del autor. No se dispone de comparaciones con otros modelos open source de voz en la informacion proporcionada.

## Limitaciones y advertencias

- Solo soporta ingles segun los metadatos; no se garantiza calidad en castellano ni en otros idiomas.
- El ajuste esta afinado con el razonamiento desactivado; activar thinking puede degradar el comportamiento conversacional.
- Riesgo de alucinacion inherente a los modelos de lenguaje, especialmente en respuestas a preguntas factuales durante llamadas.
- La voz por defecto de open-cascade (Breeze) es solo para investigacion y no comercial; para uso comercial hay que seleccionar `TTS_VOICE=aiden` (Apache-2.0).
- Las llamadas realizadas en la pagina de prueba se graban y conservan por Ego (audio, palabras y tiempos); conviene informar a los usuarios y revisar el cumplimiento normativo.
- En GPUs Ampere de 48 GB es necesario limitar `MAX_LEN=2000`; sin esa restriccion el despliegue puede no caber.
- El rendimiento de latencia reportado (1,83 s y 2,17 s) corresponde a la pila completa con voz local; servir solo el modelo puede variar.
- La licencia Apache-2.0 del modelo no cubre necesariamente las dependencias del stack open-cascade ni las voces de terceros.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ego-ai/Gemma-4-31B-Persona-Voice
- Model card principal (GGUF): https://huggingface.co/ego-ai/Gemma-4-31B-Persona-Voice-GGUF
- Variante W4A16: https://huggingface.co/ego-ai/Gemma-4-31B-Persona-Voice-W4A16
- Variante MLX 4-bit: https://huggingface.co/ego-ai/Gemma-4-31B-Persona-Voice-mlx-4bit
- Variante MLX 6-bit: https://huggingface.co/ego-ai/Gemma-4-31B-Persona-Voice-mlx-6bit
- Repositorio open-cascade: https://github.com/egotv/open-cascade
- Demo en navegador: https://oc.egoai.com/
- Conexion de cliente propio: https://oc.egoai.com/#connect
- Discord: https://discord.gg/MTSG8Cw72
- Modelo base: https://huggingface.co/google/gemma-4-31B-it
