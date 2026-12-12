# cyberlangke/moss-image-mini-encoder

## Resumen

moss-image-mini-encoder es un conjunto de adaptadores de proyección que permiten sustituir el codificador de texto Qwen3.5-9B del pipeline de generación de imágenes MOSS-Image por estudiantes mucho más pequeños: Qwen3.5-0.8B, Qwen3.5-2B y Qwen3.5-4B. El autor, cyberlangke (1cyberlangke1), no reentrena ni modifica los pesos del estudiante: congela el modelo base y aprende únicamente una proyección lineal por token que mapea los estados ocultos concatenados de seis capas intermedias al vector de 4096 dimensiones que espera el DiT de MOSS-Image.

El interés práctico es la reducción de huella de memoria en el codificador de texto de un pipeline de difusión: se pasa de un codificador de 9B a alternativas de 0,8B, 2B o 4B, con pesos ya cuantizados en int8 y w4a8 listos para ComfyUI (0,96 GB para 0,8B w4a8 frente a los varios GB del 9B). El repo incluye tanto los adaptadores como los pesos cuantizados de los estudiantes, generados con el cuantizador `comfy_kitchen` de ComfyUI.

La contrapartida está documentada con honestidad por el autor: la fidelidad semántica decae con el tamaño. El modelo de 4B conserva la pertenencia a una franquicia o dominio pero falla en detalles de identidad; el de 0,8B pierde el reconocimiento de nombres propios y comete errores de carácter en prompts estructurados largos. La licencia del repositorio es Apache 2.0, pero los pesos base arrastran sus propias licencias (Qwen, Gemma Terms of Use, LFM Open License v1.0).

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Proyección lineal por token sobre estados ocultos concatenados de 6 capas de un transformer decoder (Qwen3.5-0.8B/2B/4B); el estudiante permanece congelado |
| Parámetros totales | Estudiante: 0,8B / 2B / 4B; adaptador: matriz de 48-120 MB (según tamaño del estudiante) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible explícitamente; la distribución de entrenamiento tiene P99 de 937 tokens y máximo de 3235 tokens |
| Tipos de cuantización | bf16, int8 (int8_tensorwise), w4a8 (asym_w4a8_int8) |
| Idiomas soportados | Chino (zh) e inglés (en) |
| Licencia | Apache 2.0 (repo); adaptadores y LoRA bajo MIT; pesos base bajo licencia de Qwen, Gemma Terms of Use y LFM Open License v1.0 según corresponda |
| Formato de pesos | safetensors (adaptadores y pesos cuantizados) |

## Arquitectura y entrenamiento

El adaptador no es un fine-tuning: toma los estados ocultos de las capas 2, 4, 8, 12, 16 y la última del estudiante, los concatena a lo largo del eje de características (6144 dimensiones para 0,8B, 12288 para 2B, 15360 para 4B) y aplica una transformación lineal normalizada por token de la forma `((h - mean) / std) @ W * std_y + mean_y`, produciendo un vector de 4096 dimensiones por token que alimenta al DiT de MOSS-Image. Las capas de las que se extraen los estados quedan fijadas en los metadatos del adaptador.

El entrenamiento se realizó sobre 38.496 prompts que incluyen captions en chino e inglés, tags, JSON de layout de MOSS e indicaciones negativas. La evaluación reportada se hace sobre un conjunto de validación de 6.374.951 tokens, midiendo similitud coseno y error L2 relativo por token frente a las condiciones generadas por el codificador 9B original. El autor menciona además variantes con LoRA y proyección entrenadas conjuntamente sobre Gemma 3 270M y LFM2-350M, aunque los pesos publicados en `weights/` corresponden a los estudiantes Qwen3.5.

## Capacidades

- Codificación de prompts de texto para el pipeline de generación de imágenes MOSS-Image, con salida fija de 4096 dimensiones por token.
- Sustitución directa del codificador Qwen3.5-9B en ComfyUI mediante el nodo `MossCLIPLoader`, con la opción `adapter=none` para usar el 9B original.
- Soporte de prompts mixtos chino-inglés, incluyendo JSON de layout estructurado de MOSS-Image.
- Preservación parcial de semántica de dominio: el 4B identifica la franquicia u obra a la que pertenece un nombre propio, aunque no siempre los rasgos exactos del personaje.
- Compatibilidad con pesos cuantizados int8 y w4a8 pregenerados, sin necesidad de recuantizar.
- No soporta tool calling, agentes, visión, audio ni modos de razonamiento: es exclusivamente un codificador de texto para difusión.

## Casos de uso

- Generación de imágenes en equipos con VRAM limitada: usar el estudiante 0,8B w4a8 (958 MB) en lugar del 9B permite ejecutar el codificador junto al DiT en GPUs de consumo, a costa de perder reconocimiento de nombres propios.
- Prototipado rápido de prompts genéricos: para escenas, estilos y descripciones sin entidades con nombre, el 0,8B bf16 ofrece un coseno medio de 0,8149 frente al 9B con tiempos de codificación de 43-47 ms.
- Producción con fidelidad intermedia: el 4B w4a8 (3,84 GB) mantiene coseno de 0,8969 y reconoce la obra de origen de personajes, adecuado para catálogos temáticos donde el detalle fino no es crítico.
- Reducción de latencia en pipelines por lotes: la codificación de texto supone solo el 0,2-0,5 % del tiempo end-to-end (20-33 s por imagen con 4 pasos de muestreo), por lo que el ahorro principal es de memoria, no de tiempo.
- Flujos ComfyUI existentes: basta con colocar los pesos en `ComfyUI/models/text_encoders/` y el adaptador en `ComfyUI/models/moss_encoder_adapters/` para cambiar de tamaño sin reescribir el grafo.
- Investigación sobre destilación de codificadores de texto: el repo documenta una matriz de 8 configuraciones × 10 prompts con cosenos, relL2 y tiempos, útil como referencia para estudiar la degradación semántica por tamaño.

## Benchmarks y rendimiento

Evaluación sobre 10 prompts mixtos chino-inglés (incluido un JSON de layout de 627 tokens), comparando condiciones por token frente al 9B:

| Configuración | cos medio | cos mínimo | relL2 | Codificación 30/326 tok (ms) | End-to-end (s) |
|---|---:|---:|---:|---:|---:|
| 9B w4a8 (referencia) | 1,0000 | 1,0000 | 0,0000 | 87,0 / 130,7 | 33,1 |
| 4B w4a8 | 0,8638 | 0,8099 | 0,537 | 87,9 / 86,9 | 23,6 |
| 2B bf16 | 0,8406 | 0,7924 | 0,697 | 43,1 / 44,8 | 21,7 |
| 2B w4a8 | 0,8372 | 0,7862 | 0,720 | 72,9 / 71,1 | 20,4 |
| 0,8B bf16 | 0,8149 | 0,7640 | 0,830 | 47,3 / 43,4 | 20,3 |
| 0,8B w4a8 | 0,8136 | 0,7633 | 0,780 | 91,3 / 76,8 | 20,9 |

Coseno en el conjunto de validación de 6.374.951 tokens:

| Adaptador | cos | relL2 |
|---|---:|---:|
| 0,8B bf16 | 0,85192 | 0,5237 |
| 0,8B int8 | 0,85169 | 0,5241 |
| 0,8B w4a8 | 0,84997 | 0,5268 |
| 2B bf16 | 0,87478 | 0,4846 |
| 2B int8 | 0,87474 | 0,4846 |
| 2B w4a8 | 0,87326 | 0,4873 |
| 4B w4a8 | 0,89692 | 0,4422 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible; el modelo no es un LM generativo sino un codificador para difusión.

## Requisitos de hardware

- VRAM del codificador según pesos: 0,8B int8 1,17 GB; 0,8B w4a8 0,96 GB; 2B int8 2,97 GB; 2B w4a8 2,38 GB; 4B w4a8 3,84 GB; bf16 usa los pesos oficiales de Qwen3.5.
- GPU recomendadas: RTX 4090 o superior para el 4B junto al DiT; RTX 3060/4060 Ti y similares son viables con el 0,8B w4a8; A100/H100 para lotes grandes o mayor resolución.
- Cabe en GPU de consumo: sí, el 0,8B en cualquiera de sus formatos; el 4B w4a8 depende de la VRAM libre tras cargar el DiT.
- Despliegue: ComfyUI con los nodos `MossCLIPLoader` y `CLIPTextEncode`; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia: codificación de 43-91 ms para 30 tokens y 43-87 ms para 326 tokens según configuración; el coste dominante es el muestreo del DiT (20-33 s end-to-end con 4 pasos, cfg 1, 1024×1024).
- Nota: w4a8 es más lento que bf16 por la desquantización; su ventaja es el ahorro de memoria.

## Comparativa con modelos similares

| Modelo | Codificador | Parámetros | Salida | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| moss-image-mini-encoder (este) | Qwen3.5-0.8B/2B/4B + proyección | 0,8B-4B | 4096 dim | Apache 2.0 / MIT (adaptadores) | Hugging Face + GitHub |
| MOSS-Image original | Qwen3.5-9B | 9B | 4096 dim | Según MOSS-Image | GitHub OpenMOSS |
| moss-image-smaller-encoder | Adaptadores alternativos | No disponible | 4096 dim | No disponible | GitHub |

No se dispone de datos de benchmarks comparativos con otras alternativas de codificadores reducidos en la información proporcionada.

## Limitaciones y advertencias

- Degradación de nombres propios con el tamaño: el 9B reproduce personajes correctamente; el 4B solo identifica la obra de origen; el 0,8B no los reconoce y cae en estilos genéricos.
- Errores de carácter en prompts estructurados largos con el 0,8B: en un JSON de layout de 627 tokens el carácter `捐` se renderiza sistemáticamente como `抬` (5 apariciones en la misma imagen). El 4B no presenta este problema.
- Los prompts por encima del P99 de entrenamiento (937 tokens) o del máximo (3235) quedan fuera de distribución.
- El adaptador debe coincidir exactamente con el tamaño del estudiante y su formato de cuantización: mezclar bf16 con w4a8 degrada la condición (cos 0,9927) y produce pérdida visible de detalle.
- Solo funciona con MOSS-Image; la salida está fija a 4096 dimensiones y no es reutilizable en otros pipelines.
- Riesgo de alucinación visual: el modelo no genera texto ni responde preguntas, pero sus condiciones pueden inducir elementos incorrectos en la imagen (personajes mal caracterizados, texto erróneo en carteles).
- Licencias: los pesos Qwen3.5 cuantizados heredan la licencia de Qwen; las variantes Gemma y LFM2 heredan Gemma Terms of Use y LFM Open License v1.0 respectivamente, con posibles restricciones de uso comercial distintas de Apache 2.0.
- Repositorio con 0 descargas y 5 likes en el momento de la consulta: ecosistema pequeño, sin validación comunitaria amplia.

## Enlaces

- Hugging Face: https://huggingface.co/cyberlangke/moss-image-mini-encoder
- Repositorio de código y nodos: https://github.com/1cyberlangke1/moss-image-mini-encoder
- Matriz de benchmarks: https://github.com/1cyberlangke1/moss-image-mini-encoder/blob/main/docs/benchmark.md
- MOSS-Image: https://github.com/OpenMOSS/MOSS-Image
- ComfyUI-ClipProj: https://github.com/nicolab28/ComfyUI-ClipProj
- moss-image-smaller-encoder: https://github.com/bakapotatolord/moss-image-smaller-encoder
- ComfyUI-H3-Text-Encoders: https://github.com/alisson-anjos/ComfyUI-H3-Text-Encoders
- Qwen3.5-0.8B: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Qwen3.5-2B: https://huggingface.co/Qwen/Qwen3.5-2B
- Qwen3.5-4B: https://huggingface.co/Qwen/Qwen3.5-4B
- Qwen3.5-9B: https://huggingface.co/Qwen/Qwen3.5-9B
- Gemma 3 270M: https://huggingface.co/google/gemma-3-270m
- LFM2-350M: https://huggingface.co/LiquidAI/LFM2-350M
- Licencia LFM Open License v1.0: https://huggingface.co/LiquidAI/LFM2-350M/blob/main/LICENSE
- Gemma Terms of Use: https://ai.google.dev/gemma/terms
