# measuredinstruments/bilmawen-e4b-chat

## Resumen

BILMAWEN E4B Chat es un ajuste fino (LoRA fusionado) del modelo Google Gemma 4 E4B (`google/gemma-4-E4B-it`) desarrollado por Nathaniel Gibson y su equipo en Measured Instruments. Su objetivo es conversar en dariya marroquí (árabe marroquí) respetando el sistema de escritura que utilice el usuario: escritura árabe o "arabi" (transliteración latina con dígitos como 3, 7 y 9, también llamada arabizi). Cuando el usuario escribe en inglés, francés o español, el modelo responde en dariya escrita en arabi.

El modelo está pensado para intercambios cortos y cotidianos con personas que aprenden dariya, y conserva capacidad de traducción comparable a la de su modelo hermano de traducción `bilmawen-e4b`. Se distribuye bajo licencia Apache 2.0, con pesos en safetensors (bf16) y GGUF, y soporta entrada de imagen y texto según los tags del repositorio.

Es relevante por su especialización en una lengua de bajos recursos como la dariya, por ofrecer una variante conversacional sobre una base multimodal reciente (Gemma 4) y por publicar artefactos reproducibles (adaptador LoRA, receta de entrenamiento con hashes, GGUF y recetas de despliegue para Ollama, llama.cpp y vLLM).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text) basado en Gemma 4 E4B; LoRA aplicado solo al decodificador de texto |
| Parametros totales | No disponible (el recuento del repositorio no está verificado; no se infiere el tamaño) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | BF16 (safetensors y GGUF sin pérdida), Q6_K (GGUF) |
| Idiomas soportados | Dariya marroquí (ary, en escritura árabe y arabi), inglés (en), francés (fr), español (es) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (checkpoint fusionado bf16), GGUF (bf16 y Q6_K), adaptador LoRA (rank 16) |

## Arquitectura y entrenamiento

El modelo parte de `google/gemma-4-E4B-it` (revisión `4ecc2ba63bcac23ba4a767fc87025b1450f84c9c`) y aplica un adaptador LoRA de rango 16 entrenado únicamente sobre el decodificador de texto. El adaptador se ha fusionado en el checkpoint bf16 para producir el modelo final en formato Hugging Face, y también se publica por separado en `adapter/` como fuente de verdad del entrenamiento (140 MB).

Los datos de entrenamiento provienen del curso de dariya de la aplicación Wakha, junto con turnos de conversación extraídos del propio curso y respuestas redactadas por un modelo mayor (etiquetadas). El repositorio incluye `RECIPE.json` con la revisión base, huellas sha256 de los datos, hiperparámetros, puntuaciones de desarrollo y una prueba de chat, además de `checks/sha256.txt` con el hash de cada archivo. No se especifica en la información disponible el número de tokens de entrenamiento ni si se emplearon técnicas de RLHF o DPO.

## Capacidades

- Generación de texto conversacional en dariya marroquí, en escritura árabe o en arabi según el sistema que use el usuario.
- Detección implícita del idioma de entrada: si el usuario escribe en inglés, francés o español, responde en dariya escrita en arabi.
- Traducción entre dariya y en/fr/es con calidad comparable al modelo de traducción `bilmawen-e4b` (según métricas de cercanía al curso).
- Capacidad multimodal de entrada (image-text-to-text) heredada de la base Gemma 4 E4B, aunque el LoRA solo se entrenó sobre el decodificador de texto.
- Soporte de plantilla de chat con opción `enable_thinking=False` para desactivar el modo de razonamiento de la base.
- Conversación multi-turno de respuestas cortas orientada a aprendices de dariya.
- No se documenta soporte explícito de tool calling ni de agentes en la información disponible.

## Casos de uso

- Aprendizaje de dariya para principiantes: el modelo mantiene intercambios cortos y responde en el mismo sistema de escritura que el usuario, lo que permite practicar lectura en arabi y en escritura árabe sin cambiar de interfaz.
- Traducción puntual en/fr/es a dariya: útil para aplicaciones de viaje o atención a visitantes que necesitan frases cotidianas ("¿dónde está el baño?", "¿cuánto cuesta?") en dariya escrita en arabi.
- Asistentes de conversación para comunidades marroquíes: integrado en un chat de soporte, responde en dariya a usuarios que escriben en arabi o en árabe, con respuestas breves adecuadas a canales de mensajería.
- Normalización entre sistemas de escritura: conversión de palabras o frases entre escritura árabe y arabi, aprovechando los datos de evaluación de palabras no vistas (47,4 % y 71,6 % de cercanía al curso en dev).
- Despliegue en local para prototipos: el GGUF Q6_K (6,2 GB) y la receta de Ollama permiten ejecutar el modelo en una GPU de consumo como la GTX 1080 a unos 40 tokens por segundo, según la model card.
- Servicio de alto rendimiento en producción: con vLLM 0.35.0 sobre una RTX 4090 y 128 conversaciones concurrentes, la model card reporta 5.621 tokens de salida por segundo en respuestas de 160 tokens (p95 de 3,9 s), adecuado para atención al cliente automatizada a escala moderada.
- Evaluación de tecnología lingüística para dariya: el repositorio publica receta, hashes y pruebas de chat que permiten reproducir y auditar los resultados antes de adoptar el modelo en un producto.

## Benchmarks y rendimiento

Las métricas publicadas miden cercanía al curso de Wakha (chrF++ de 0 a 100 con una referencia por línea, y coincidencia exacta en palabras no vistas), no corrección lingüística de la dariya. Las métricas de chat se basan en comprobaciones automáticas de script y palabras del curso, y en juicios de un modelo de IA (Claude), no en hablantes nativos.

| Metrica | Este modelo | `bilmawen-e4b` | Split | Que mide |
|---|---|---|---|---|
| Frases, media de seis direcciones (arabi) | 62,98 | 62,67 | dev | cercanía al curso |
| Salida de dariya, media de en/es/fr | 74,4 | 73,8 | dev | cercanía al curso |
| Entrada a dariya (arabi), media de en/es/fr | 51,5 | 51,5 | dev | cercanía al curso |
| Palabras no vistas, árabe a arabi / arabi a árabe | 47,4 / 71,6 | 50,6 / 75,6 | dev | cercanía al curso |
| Prueba de chat (40 prompts): respuestas en dariya | 39/40 | 10/40 (prompt propio) | dev | comprobación automática de script |
| Prueba de chat: en tema | 35/40 | 5/40 (prompt propio) | dev | juicio de IA |
| Prueba de chat nueva (40 prompts): respuestas en dariya | 39/40 | 32/40 (prompt de chat) | test | comprobación automática de script |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma oficial; el repositorio incluye pesos bf16 de 15,9 GB y un GGUF Q6_K de 6,2 GB, por lo que la inferencia en bf16 requiere al menos ~16 GB de VRAM y la variante Q6_K cabe en GPUs de 8 GB o más.
- GPU recomendadas: la model card documenta pruebas en una GTX 1080 (Ollama, ~40 tokens/s) y en una RTX 4090 (vLLM 0.35.0, 128 conversaciones concurrentes, 5.621 tokens de salida/s, p95 de 3,9 s). No se mencionan pruebas en A100 ni H100.
- GPU de consumo: sí, cabe en una GTX 1080 con el GGUF Q6_K según la propia model card.
- Opciones de despliegue: Ollama (receta `Modelfile`), llama.cpp, vLLM 0.35.0 (checkpoint fusionado; el adaptador LoRA también funciona pero es entre un 12 % y un 39 % más lento) y transformers.
- Latencia y throughput: ~40 tokens/s en GTX 1080 con Ollama; 5.621 tokens/s agregados y p95 de 3,9 s en RTX 4090 con vLLM a 128 conversaciones concurrentes (respuestas de 160 tokens), unas 169 respuestas cortas por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en dariya | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| BILMAWEN E4B Chat | No disponible | No disponible | chrF++ 62,98 en dev (cercanía al curso); 39/40 respuestas en dariya en prueba de chat | Apache 2.0 | Hugging Face, GGUF, Ollama |
| `bilmawen-e4b` (traducción, mismo autor) | No disponible | No disponible | chrF++ 62,67 en dev; 10/40 en prueba de chat con su propio prompt | Apache 2.0 (según familia) | Hugging Face |
| Gemma 4 E4B IT (base) | No disponible | No disponible | No evaluado en dariya en la información disponible | Términos de Gemma (no confirmados aquí) | Hugging Face |

No se dispone de datos comparativos con otros modelos especializados en dariya en la información proporcionada.

## Limitaciones y advertencias

- Las puntuaciones de dariya miden cercanía al curso de Wakha, no corrección lingüística: el curso fue escrito en parte por no nativos y solo parcialmente revisado por un hablante nativo.
- Ningún hablante nativo ha revisado las salidas del modelo y no existe un conjunto de prueba nativo; no se debe citar su dariya como correcta sin validación humana.
- Las métricas de "en tema" son juicios de un modelo de IA (Claude), no comprobaciones nativas, y las comprobaciones automáticas de script y palabras del curso pueden equivocarse.
- El LoRA se entrenó solo sobre el decodificador de texto; la capacidad multimodal heredada de Gemma 4 no está ajustada ni evaluada para dariya.
- El modelo está diseñado para respuestas cortas y conversación cotidiana; no se documenta su comportamiento en tareas largas, razonamiento complejo o generación de código.
- Se recomienda usar decodificación greedy (temperatura 0) y el prompt de sistema indicado en la model card para reproducir el comportamiento entrenado.
- La licencia Apache 2.0 aplica al repositorio, pero el modelo base Gemma 4 tiene sus propios términos que deben revisarse antes de uso comercial.
- El recuento de parámetros del repositorio no está verificado y no debe usarse para inferir tamaño de pesos ni requisitos de VRAM.

## Enlaces

- Hugging Face: https://huggingface.co/measuredinstruments/bilmawen-e4b-chat
- Modelo base: https://huggingface.co/google/gemma-4-E4B-it
- Repositorio del modelo (archivos): https://huggingface.co/measuredinstruments/bilmawen-e4b-chat/tree/main
- Adaptador LoRA: https://huggingface.co/measuredinstruments/bilmawen-e4b-chat/tree/main/adapter
- Archivos GGUF: https://huggingface.co/measuredinstruments/bilmawen-e4b-chat/tree/main/gguf
- Receta de entrenamiento: https://huggingface.co/measuredinstruments/bilmawen-e4b-chat/blob/main/RECIPE.json
- Guía de despliegue: https://huggingface.co/measuredinstruments/bilmawen-e4b-chat/blob/main/SERVE.md
