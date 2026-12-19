# Harsha001/Raon-1-nano-ROCmFPX

## Resumen

Raon-1-nano-ROCmFPX es una cuantización en 8 bits en formato GGUF del modelo Raon-1-nano de KRAFTON AI, publicada por el usuario Harsha001. Se trata de una variante experimental orientada a hardware AMD (ROCmFPX, Vulkan, Strix Halo) que mezcla pesos en formato Q8_0 estándar con pesos en el tipo ROCmFPX de 8 bits en aquellas capas donde el error de cuantización resulta menor. El modelo base es un transformer de 3,1B parámetros (de los cuales 1,5B corresponden a una tabla de embeddings por capa) especializado en conversación, seguimiento de instrucciones y tool calling en coreano e inglés.

La relevancia de esta ficha radica en que documenta una técnica de cuantización híbrida que busca igualar la calidad de un Q8_0 estándar reduciendo ligeramente el tamaño del archivo (3,45 GB frente a 3,45 GB, con 4 MB de ahorro). No obstante, el propio autor reconoce que la mejora es marginal y que los tipos ROCmFPX de 6 y 4 bits rinden peor que sus equivalentes estándar en este modelo concreto, por lo que solo se publica la variante de 8 bits. El archivo requiere una build específica de llama.cpp (rama `main` de HV3002/ROCmFPX) y no es cargable en llama.cpp estándar ni en la rama oficial de KRAFTON.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (no se detalla variante concreta en la información disponible) |
| Parametros totales | 3.185.653.961 (3,1B), de los cuales 1,5B son una tabla de embeddings por capa |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 32.768 tokens (según el ejemplo de ejecución con `-c 32768`) |
| Tipos de cuantizacion | Q8_0 híbrido con ROCmFPX 8-bit en 23 pesos (atención output en 16 capas y feed-forward down projection en 7 capas) |
| Idiomas soportados | Coreano (ko) e inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (archivo `Raon-1-nano-Q8_0-ROCmFPX-mix.gguf`, 3,45 GB) |

## Arquitectura y entrenamiento

El modelo base Raon-1-nano es un transformer de 3,1B parámetros desarrollado por KRAFTON AI, con una particularidad arquitectónica destacable: 1,5B de sus parámetros corresponden a una tabla de embeddings por capa (per-layer embedding table), lo que implica que aproximadamente la mitad del presupuesto de parámetros se dedica a representaciones de entrada/salida y no a capas de atención o feed-forward. El archivo GGUF incluye además una cabeza de predicción multi-token (MTP) de una capa, que según el autor no fue probada en esta cuantización. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO.

La innovación técnica de esta ficha concreta es el esquema de cuantización híbrido ROCmFPX: se parte de un Q8_0 estándar y, peso a peso, se compara el error de cuantización con la versión ROCmFPX de 8 bits, conservando la ROCmFPX únicamente donde su error es menor (23 pesos en total). Las mediciones de divergencia KL frente a F16 (perplejidad 19,20 en wikitext-2, 40 chunks de 512 tokens) muestran un KL de 0,000341 para este archivo frente a 0,000344 del Q8_0 estándar, una diferencia dentro del margen de error de medición (±0,000004). El porcentaje de mismo token top que F16 es del 98,90% frente al 98,95% del Q8_0 estándar.

## Capacidades

- Generación de texto conversacional en coreano e inglés.
- Seguimiento de instrucciones (instruction following).
- Tool calling / function calling, según la model card del modelo base.
- Razonamiento aritmético básico y respuesta a preguntas factuales (verificado en CPU con decodificación greedy: 17 × 23 = 391, capital de Australia = Canberra, función Fibonacci iterativa correcta en Python, respuesta correcta en coreano sobre la capital de Corea).
- Generación de código en Python (verificada con una función Fibonacci iterativa).
- Capacidad de predicción multi-token (MTP) mediante una cabeza de una capa incluida en el archivo, aunque no probada.
- No se documentan capacidades de visión, audio, agentes multi-paso ni modo de razonamiento explícito (etiquetas think) en la información disponible.

## Casos de uso

- Asistente conversacional en coreano e inglés: el modelo base está entrenado específicamente para conversación e instrucciones en ambos idiomas, con 32.768 tokens de contexto, adecuado para chatbots de atención al cliente en mercados coreano-parlantes o bilingües.
- Integración en pipelines de tool calling: la model card del modelo base menciona soporte de tool calling, lo que permite usarlo como planificador de llamadas a funciones en agentes ligeros o asistentes de automatización.
- Despliegue en hardware AMD con ROCmFPX/Vulkan: esta cuantización está pensada para entornos con GPU AMD (Strix Halo, Vulkan) donde se quiera un GGUF de 8 bits con calidad prácticamente idéntica a F16 y 3,45 GB de huella.
- Generación de código asistida en local: con 3,1B parámetros y Q8_0, puede ejecutarse en CPU o GPU de gama media para autocompletado y generación de funciones Python en entornos con requisitos de privacidad.
- Evaluación de técnicas de cuantización: el archivo sirve como caso de estudio reproducible de cuantización híbrida Q8_0/ROCmFPX con métricas KL y coincidencia de token top publicadas.
- Prototipado de asistentes bilingües ko/en en estaciones de trabajo con memoria unificada (Strix Halo), aprovechando el contexto de 32K para conversaciones multi-turno largas.
- Investigación sobre cabezas MTP: el archivo incluye la cabeza de predicción multi-token del modelo base, útil para experimentos de decodificación especulativa aunque no haya sido validada por el autor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. El autor publica métricas de calidad de cuantización (divergencia KL frente a F16 y coincidencia de token top) medidas con `llama-perplexity --kl-divergence` sobre 40 chunks de 512 tokens de wikitext-2 en inglés:

| Archivo | Tamano | KL a F16 | Mismo token top que F16 |
|---|---:|---:|---:|
| `Raon-1-nano-Q8_0-ROCmFPX-mix.gguf` (esta ficha) | 3,45 GB | 0,000341 | 98,90% |
| Q8_0 estándar | 3,45 GB | 0,000344 | 98,95% |
| ROCmFPX 8-bit en todos los pesos principales | 3,42 GB | 0,000363 | 98,84% |
| Q6_K estándar | 2,70 GB | 0,0034 | 96,2% |
| ROCmFPX 6-bit | 2,70 GB | 0,0037 | 95,8% |
| Q4_K_M estándar | 2,13 GB | 0,0197 | 91,7% |
| ROCmFPX 4-bit (FP4) | 2,14 GB | 0,0221 | 91,2% |

Perplejidad del F16 de referencia: 19,20; perplejidad de este archivo: 19,22.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 3,5 GB para el archivo Q8_0 (3,45 GB de pesos) más la caché KV para el contexto configurado; con 32.768 tokens de contexto la memoria adicional depende de la implementación y del tamaño de la caché KV del modelo base (no disponible).
- GPU recomendadas: el autor orienta el archivo a hardware AMD (ROCmFPX, Vulkan, Strix Halo con memoria unificada). No se especifican modelos concretos de GPU NVIDIA ni AMD en la información disponible.
- Cabe en GPU de consumo: sí, por tamaño (3,45 GB en Q8_0), aunque el archivo requiere una build específica de llama.cpp con soporte ROCmFPX, lo que limita su ejecución a entornos compatibles.
- Opciones de despliegue: llama.cpp (rama `main` de HV3002/ROCmFPX) mediante `llama-server -m Raon-1-nano-Q8_0-ROCmFPX-mix.gguf -ngl 99 -c 32768 --jinja`. No es cargable en llama.cpp estándar ni en la rama oficial de KRAFTON. No se documenta soporte en vLLM, Ollama ni TGI para este archivo concreto.
- Latencia y throughput: no disponibles. El autor indica explícitamente que el archivo no ha sido probado en hardware AMD y solicita reportes de velocidad y calidad en la pestaña Community.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Raon-1-nano-ROCmFPX (esta ficha) | 3,1B | 32.768 | Apache-2.0 | GGUF Q8_0 híbrido ROCmFPX | Requiere build ROCmFPX de llama.cpp; no probado en AMD |
| KRAFTON/Raon-1-nano-gguf (Q8_0 oficial) | 3,1B | 32.768 | Apache-2.0 | GGUF Q8_0 | Misma calidad (KL 0,000344); carga en llama.cpp estándar |
| KRAFTON/Raon-1-nano (pesos originales) | 3,1B | 32.768 | Apache-2.0 | Safetensors (según repo base) | Referencia F16; perplejidad 19,20 en wikitext-2 |

No se dispone de datos de benchmarks comparativos frente a otros modelos de 3B (por ejemplo, familias Qwen, Llama o Gemma) en la información proporcionada.

## Limitaciones y advertencias

- El archivo no ha sido probado en hardware AMD; el propio autor solicita reportes de velocidad y calidad.
- Requiere una build específica de llama.cpp (rama `main` de HV3002/ROCmFPX); no carga en llama.cpp estándar ni en la rama oficial de KRAFTON, lo que complica su uso en producción.
- La mejora frente al Q8_0 estándar es marginal (4 MB menos y KL dentro del margen de error); el autor lo reconoce explícitamente.
- Las métricas de cuantización se midieron solo en inglés (wikitext-2), por lo que no dicen nada directo sobre calidad en coreano ni sobre tool calling.
- La cabeza MTP incluida en el archivo no fue probada.
- El modelo base solo soporta coreano e inglés; no se documentan otros idiomas.
- Riesgo de alucinación y sesgos: no se documentan análisis específicos en la información disponible; al ser un modelo de 3,1B, la fiabilidad factual en dominios especializados es limitada.
- Aviso del autor (13 de diciembre de 2026): los archivos del repositorio se eliminarán en una o dos semanas para dejar espacio a modelos más nuevos; el repositorio y el README permanecerán como documentación. Quien necesite los pesos debe descargarlos antes.
- No es una release oficial de KRAFTON AI; todo el crédito del modelo corresponde a KRAFTON AI.
- Licencia Apache-2.0: permite uso comercial con las obligaciones habituales de atribución y aviso de licencia.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Harsha001/Raon-1-nano-ROCmFPX
- Modelo base: https://huggingface.co/KRAFTON/Raon-1-nano
- GGUF oficiales de KRAFTON: https://huggingface.co/KRAFTON/Raon-1-nano-gguf
- Implementación ROCmFPX: https://github.com/HV3002/ROCmFPX
- Modelo relacionado del mismo autor (DeepSeek-V4.1-Flash-1214 para Strix Halo): https://huggingface.co/Harsha001/DeepSeek-V4.1-Flash-1214-Uncensored-1-DGX-StrixHalo-GGUF
