# EnigmaLabsTechnologyHQ/granite-4.1-8b-mlx-bf16

## Resumen

Granite 4.1 8B MLX BF16 es una conversión del modelo instructivo IBM Granite 4.1 8B (8.380.551.168 parámetros) realizada por Enigma Labs Technology HQ para ejecución local en Apple Silicon mediante la librería MLX. El modelo base lo desarrolla el equipo IBM Granite y se distribuye bajo licencia Apache 2.0. Esta variante no añade fine-tuning: solo repaqueta los pesos en precisión BF16 (sin cuantización) junto con el tokenizador y la plantilla de chat originales de IBM, sirviendo como referencia sin pérdida frente a las builds cuantizadas MXFP8 y 4-bit del mismo autor.

La relevancia de esta ficha radica en que permite ejecutar un modelo de 8B parámetros en Macs con memoria unificada, con un consumo de pesos de 16,76 GB y un pico medido de 17,16 GB, a 23,95 tokens/s en un MacBook Pro con M5 Max y 48 GB. El contexto configurado alcanza 131.072 tokens. Al ser una conversión pura, el rendimiento coincide con el checkpoint original de IBM en la medida en que MLX reproduzca la numeración, algo que el autor advierte que no está establecido entre runtimes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia IBM Granite 4.1); detalles internos no disponibles en la información proporcionada |
| Parametros totales | 8.380.551.168 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 131.072 tokens (según configuración del modelo) |
| Tipos de cuantizacion | BF16 sin cuantizar en esta build; el autor publica además MXFP8 (8,73 GB) y 4-bit (6,45 GB) |
| Idiomas soportados | No disponible en la información proporcionada |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato MLX, librería `mlx`); repositorio de 16,8 GB |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna del modelo base IBM Granite 4.1 8B (número de capas, dimensión de atención, tipo de atención o si emplea técnicas como decodificación especulativa). Lo que sí se documenta es que se trata de un modelo de generación de texto instructivo y conversacional, con una ventana de contexto configurada de 131.072 tokens. Esta build concreta es una conversión de pesos a BF16 para MLX: no se aplicó cuantización ni fine-tuning adicional, y el proceso consistió en repaquetar pesos y configuración para el runtime de Apple Silicon.

El autor advierte explícitamente de que no se ha establecido la paridad numérica entre runtimes (es decir, entre la implementación original de IBM y MLX). Tampoco se proporcionan datos sobre el corpus de entrenamiento, el número de tokens vistos ni si hubo fases de RLHF o DPO. Cualquier afirmación sobre estos aspectos requeriría consultar la model card del checkpoint original `ibm-granite/granite-4.1-8b`.

## Capacidades

- Generación de texto conversacional e instructiva, con plantilla de chat incluida en el repositorio.
- Razonamiento y respuesta a preguntas de conocimiento general (MMLU 68,95% en la evaluación local del autor).
- Razonamiento aritmético y resolución de problemas matemáticos de varios pasos (GSM8K 93,00%).
- Sentido común y comprensión de escenas textuales (HellaSwag 84,40%, ARC-C 87,60%).
- Seguimiento de instrucciones con restricciones de formato (IFEval subset 85,00%).
- Contexto largo de hasta 131.072 tokens, adecuado para documentos extensos y conversaciones multi-turno.
- No se documentan en la información disponible capacidades de visión, audio, tool calling, function calling ni modo de razonamiento extendido (thinking).

## Casos de uso

- Asistente conversacional local en macOS: el modelo se ejecuta con `mlx_lm.chat` sobre Apple Silicon y permite mantener conversaciones multi-turno sin salida a red, aprovechando la ventana de 131.072 tokens para recordar el historial completo de la sesión.
- Resumen y análisis de documentos largos: con 131.072 tokens de contexto se pueden procesar informes, contratos o artículos extensos en una sola pasada, aunque el autor recomienda verificar nombres, cifras y decisiones generadas.
- Generación de código y scripts en un entorno de desarrollo local: el modelo puede asistir en tareas de programación dentro del IDE o terminal, sin depender de servicios en la nube, siempre que el desarrollador revise la salida.
- Prototipado de aplicaciones de IA en Mac: al ser una build BF16 de referencia, sirve para validar pipelines de MLX antes de migrar a las versiones MXFP8 o 4-bit, comparando calidad y velocidad con una línea base sin pérdida de cuantización.
- Evaluación comparativa de cuantizaciones: el autor publica métricas de acuerdo con BF16 (97,71% para MXFP8 y 93,25% para 4-bit), de modo que esta build actúa como patrón de referencia en estudios internos de degradación por cuantización.
- Procesamiento de preguntas y respuestas sobre bases de conocimiento: el buen resultado en MMLU (68,95%) y ARC-C (87,60%) lo hace utilizable para sistemas de consulta documental con recuperación aumentada, ejecutados íntegramente en local.
- Automatización de tareas de formato y extracción estructurada: el 85% en IFEval subset indica que el modelo respeta consignas de formato, útil para generar JSON, tablas o listas con restricciones en pipelines de datos.

## Benchmarks y rendimiento

Evaluación local publicada por el autor (porcentajes; en WikiText-2 PPL, menor es mejor):

| Build | MMLU | ARC-C | HellaSwag | GSM8K | IFEval subset | WikiText-2 PPL |
|---|---:|---:|---:|---:|---:|---:|
| BF16 (esta build) | 68,95 | 87,60 | 84,40 | 93,00 | 85,00 | 11,6218 |
| MXFP8 | 69,65 | 87,20 | 84,40 | 93,00 | 90,00 | 11,3251 |
| 4-bit | 69,30 | 86,60 | 83,80 | 91,00 | 90,00 | 11,8388 |

Metodología declarada: 570 preguntas de MMLU, 500 de ARC-Challenge y 500 de HellaSwag eligiendo la letra de respuesta de mayor puntuación sin ejemplos; generación greedy en 100 preguntas de GSM8K comprobando la respuesta numérica tras `####`; 20 comprobaciones de formato de una sola restricción para IFEval; perplejidad sobre 40 bloques independientes de 512 tokens del split de test raw de WikiText-2. Las diferencias pequeñas pueden deberse a variación de muestreo.

Rendimiento en Apple Silicon (MacBook Pro, M5 Max, 48 GB de memoria unificada, MLX 0.32.5, MLX LM 0.32.2):

| Build | Pesos (GB) | Pico (GB) | Tokens/s | Acuerdo con BF16 |
|---|---:|---:|---:|---:|
| BF16 | 16,76 | 17,16 | 23,95 | 100,00% |
| MXFP8 | 8,73 | 9,28 | 44,32 | 97,71% |
| 4-bit | 6,45 | 7,04 | 60,09 | 93,25% |

Medición tras un calentamiento, media de tres ejecuciones con 512 tokens de entrada, 256 generados y batch 1, con una carga de CPU solapada durante parte del test. El pico de memoria cubre solo las asignaciones MLX de esa carga corta.

## Requisitos de hardware

- VRAM/memoria unificada: 16,76 GB de pesos y 17,16 GB de pico medido para la carga corta de benchmark; prompts más largos y otras aplicaciones requieren memoria adicional.
- GPU recomendadas: Apple Silicon con memoria unificada suficiente (el autor midió en un M5 Max con 48 GB). No se documentan requisitos para GPU NVIDIA o AMD en esta build.
- Compatibilidad con GPU de consumo: sí, en equipos Apple Silicon; no hay datos de ejecución en RTX 4090 u otras GPU de consumo con este formato MLX.
- Opciones de despliegue: `mlx-lm` (comando `uvx --python 3.12 --from mlx-lm mlx_lm.chat --model EnigmaLabsTechnologyHQ/granite-4.1-8b-mlx-bf16`); no se mencionan vLLM, llama.cpp, Ollama ni TGI para esta build.
- Latencia y throughput: 23,95 tokens/s en M5 Max con 48 GB, batch 1, 512 tokens de entrada y 256 de salida; las builds cuantizadas alcanzan 44,32 y 60,09 tokens/s respectivamente.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | MMLU | GSM8K | Licencia | Disponibilidad |
|---|---|---:|---:|---:|---|---|
| Granite 4.1 8B MLX BF16 (esta build) | 8,38B | 131.072 | 68,95 | 93,00 | Apache 2.0 | Hugging Face, formato MLX |
| Granite 4.1 8B MLX MXFP8 (mismo autor) | 8,38B | 131.072 | 69,65 | 93,00 | Apache 2.0 | Hugging Face, formato MLX |
| Granite 4.1 8B MLX 4-bit (mismo autor) | 8,38B | 131.072 | 69,30 | 91,00 | Apache 2.0 | Hugging Face, formato MLX |
| IBM Granite 4.1 8B (checkpoint original) | 8,38B | 131.072 | No disponible en esta información | No disponible en esta información | Apache 2.0 | Hugging Face |

No se dispone de datos de benchmarks de modelos de otros fabricantes en la información proporcionada, por lo que la comparativa se limita a las builds del mismo autor y al checkpoint original de IBM.

## Limitaciones y advertencias

- Paridad numérica no establecida: el autor indica que la conversión repaqueta pesos y configuración y que no se ha verificado la equivalencia numérica entre runtimes.
- Riesgo de alucinación: se recomienda comprobar contra la fuente las afirmaciones generadas, en especial nombres, cifras y decisiones en resúmenes.
- Memoria: solo se ha medido el consumo para la carga corta de benchmark; contextos largos y otras aplicaciones pueden superar los 17,16 GB medidos.
- Idiomas: la información disponible no especifica qué idiomas soporta el modelo.
- Licencia: Apache 2.0 permite uso comercial con las obligaciones habituales de atribución y aviso de licencia; no se documentan restricciones adicionales en esta ficha.
- Ecosistema: la build está orientada exclusivamente a MLX y Apple Silicon; no hay artefactos para otros runtimes en este repositorio.
- Contexto: aunque la configuración admite 131.072 tokens, no se han publicado mediciones de calidad o memoria con prompts de esa longitud.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: es una publicación reciente sin validación comunitaria extensa.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/EnigmaLabsTechnologyHQ/granite-4.1-8b-mlx-bf16
- Modelo base IBM Granite 4.1 8B: https://huggingface.co/ibm-granite/granite-4.1-8b
- Checkpoint fuente concreto: https://huggingface.co/ibm-granite/granite-4.1-8b/tree/1504002f650e656a0a3789d99574df12e3e94ed0
- Build MXFP8 del mismo autor: https://huggingface.co/EnigmaLabsTechnologyHQ/granite-4.1-8b-mlx-mxfp8
- Build 4-bit del mismo autor: https://huggingface.co/EnigmaLabsTechnologyHQ/granite-4.1-8b-mlx-4bit
- Perfil del autor en Hugging Face: https://huggingface.co/EnigmaLabsTechnologyHQ
- Sitio web de Enigma Labs: https://getenigmalabs.com/
- GitHub de Enigma Labs: https://github.com/Enigma-Labs-Technology
- Guía de instalación de uv: https://docs.astral.sh/uv/getting-started/installation/
