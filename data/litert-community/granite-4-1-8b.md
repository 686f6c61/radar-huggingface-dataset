# litert-community/granite-4.1-8b

## Resumen

Granite-4.1-8b en formato LiteRT-LM es una conversión del modelo instructivo ibm-granite/granite-4.1-8b de IBM al formato `.litertlm`, pensado para ejecutarse en el runtime LiteRT-LM de Google (orientado a dispositivos on-device y edge). El repositorio, mantenido por litert-community, distribuye dos ficheros cuantizados —int8 e int4— con el grafo GPU-composite incluido, lo que permite inferencia acelerada por GPU en macOS (Apple Silicon) y Android.

El modelo base es un transformer denso decoder-only de 8B parámetros con GQA, RoPE, SwiGLU, RMSNorm y embeddings de entrada/salida compartidos: 40 capas, dimensión oculta 4096, 32 cabezas de atención con 8 cabezas KV y vocabulario de 100.352 tokens. IBM lo describe como un modelo instructivo de contexto largo (128K en el original, reducido a 4096 en estos ficheros) afinado con datos abiertos y sintéticos, con SFT y alineamiento por refuerzo para tool calling, seguimiento de instrucciones y chat.

Su relevancia radica en que permite desplegar un modelo de 8B en hardware de consumo y móviles: el fichero int4 (5,15 GB) decodifica a 58,3 tok/s en GPU de un Mac Studio M4 Max y a 5,3–5,4 tok/s en GPU de un Galaxy S26. La licencia Apache 2.0 facilita su uso comercial y su integración en aplicaciones locales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso decoder-only (GQA, RoPE, SwiGLU, RMSNorm, embeddings compartidos) |
| Parametros totales | 8.791.592.960 (bf16, incluye copia de la tabla de salida; 8,38 B sin ella) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 4096 en estos ficheros (128K en el modelo original de IBM) |
| Tipos de cuantizacion | int8 (lineales con cuantización dinámica, activaciones float) e int4 (blockwise-32 + OCTAV en lineales, embedding int8) |
| Idiomas soportados | 12 según IBM (no detallados en la información disponible) |
| Licencia | Apache 2.0 |
| Formato de pesos | LiteRT-LM (`.litertlm`), con grafo GPU-composite |
| Capas | 40 |
| Dimension oculta | 4096 |
| Cabezas de atencion / KV | 32 / 8 |
| Vocabulario | 100.352 tokens (embeddings compartidos) |
| Tamano de ficheros | int8: 8,95 GB (8.949.972.992 bytes); int4: 5,15 GB (5.152.096.256 bytes) |
| Libreria | litert-lm 0.18.0 (probado); conversión con litert-torch 0.9.4 |
| Fecha de publicacion del base | 29 de abril de 2026 |

## Arquitectura y entrenamiento

El modelo base sigue una arquitectura transformer densa decoder-only con atención por consultas agrupadas (GQA, 32 cabezas de consulta y 8 de clave/valor), RoPE para codificación posicional, SwiGLU en las capas feed-forward, RMSNorm y embeddings de entrada y salida compartidos (tied). Consta de 40 capas con dimensión oculta 4096 y un vocabulario de 100.352 tokens. El repo de Hugging Face reporta 8.791.592.960 parámetros en bf16, cifra que incluye una copia almacenada de la tabla de salida compartida; sin esa copia serían 8,38 B.

Según IBM, Granite-4.1-8B es un modelo instructivo finetunado a partir de Granite-4.1-8B-Base sobre conjuntos de datos de instrucciones abiertos y datos sintéticos generados internamente, con supervisión fina (SFT) y alineamiento por aprendizaje por refuerzo para tool calling, seguimiento de instrucciones y chat. El modelo original soporta 128K tokens de contexto, pero los ficheros LiteRT-LM están configurados para 4096 tokens.

La conversión a LiteRT-LM, realizada con litert-torch 0.9.4, genera dos ficheros con el grafo completo para delegación GPU (GPU-composite): uno int8 con cuantización dinámica en las lineales y activaciones en float, y otro int4 con cuantización blockwise de bloque 32 más OCTAV en las lineales y tabla de embeddings en int8. En ambos, la tabla de embeddings se almacena en una sección separada (419.484.080 bytes).

## Capacidades

- Generación de texto en modo chat e instructivo, con soporte de conversaciones multi-turno (verificado en pruebas de tres turnos).
- Razonamiento paso a paso y resolución de problemas matemáticos: en GSM8K (n=100) alcanza 93–96 puntos según cuantización.
- Tool calling y function calling: IBM indica alineamiento específico por RL para esta capacidad en el modelo base.
- Seguimiento de instrucciones y conversación: IFEval no se ejecutó en esta conversión.
- Capacidades multilingües: IBM lista 12 idiomas, desde inglés hasta chino (lista concreta no disponible).
- Ejecución on-device con aceleración GPU en macOS (Apple Silicon) y Android (probado en Galaxy S26 con delegado OpenCL).
- Inferencia con cuantización int8 e int4, con calidad cercana a bf16 en las pruebas publicadas.
- No se documentan capacidades de visión, audio ni modo de razonamiento explícito (etiquetas think) en la información disponible.

## Casos de uso

- Asistente conversacional on-device en aplicaciones móviles Android: el fichero int4 (5,15 GB) cabe en la RAM de un Galaxy S26 y decodifica a 5,3–5,4 tok/s en GPU, permitiendo un chatbot local sin conexión ni envío de datos a la nube.
- Aplicaciones de escritorio en macOS con Apple Silicon: el int4 alcanza 58,3 tok/s en GPU de un Mac Studio M4 Max y 5,81 s para prefill de 1024 tokens más 256 decodificados, adecuado para asistentes integrados en herramientas locales.
- Automatización con tool calling en flujos de agente: el alineamiento por RL del modelo base para function calling permite integrarlo en pipelines que invocan APIs locales o herramientas del sistema en entornos edge.
- Procesamiento de documentos y resúmenes con contexto medio (hasta 4096 tokens): útil para resumir correos, notas o fichas en dispositivos sin GPU dedicada, usando el int8 en CPU (35,3 s para prefill 1024 + 256 tokens en Mac M4 Max).
- Educación y tutoría matemática offline: el rendimiento de 93–96 en GSM8K con razonamiento paso a paso lo hace apto para resolver problemas aritméticos en aplicaciones educativas sin conexión.
- Prototipado e investigación en edge AI: el repositorio sirve como referencia para convertir modelos de 8B a LiteRT-LM y evaluar delegación GPU en Android y macOS con el runtime litert-lm.
- Clasificación y extracción de información estructurada en local: con prompts cortos (menos de 2048 tokens) y temperature 0, el modelo responde de forma determinista y verificada (8/8 en el chequeo de corrección) para tareas de extracción en dispositivos.

## Benchmarks y rendimiento

GSM8K (preguntas de test 0–99, instrucción paso a paso, greedy, máximo 1024 tokens de salida, proceso nuevo por pregunta, litert-lm 0.18.0 Python API en GPU de Mac; bf16 en transformers sobre MPS con los mismos prompts):

| Configuracion | GSM8K (n=100) |
|---|---|
| bf16 referencia (transformers, MPS) | 96 |
| int8, litert-lm Mac GPU | 95 |
| int4, litert-lm Mac GPU | 93 |

Los resultados solo son comparables dentro de esta tabla; no son comparables con el 92,49 publicado por IBM (8-shot y otro formato de prompt). IFEval no se ejecutó para este modelo.

Tiempos para prefill de 1024 tokens más 256 tokens decodificados con contexto 2048:

| Configuracion | Mac M4 Max | Galaxy S26 | Pixel 8a |
|---|---|---|---|
| int4 GPU | 5,81 s | 58,7 y 59,6 s (dos ejecuciones) | detenido por la regla de memoria |
| int8 GPU | 6,98 s | no ejecutado | no ejecutado (el fichero supera la RAM del telefono) |
| int8 CPU | 35,3 s | no ejecutado | no ejecutado |
| int4 CPU | 41,8 s | no ejecutado | no ejecutado |

Throughput de decodificación: 58,3 tok/s en GPU de Mac Studio M4 Max con int4; 5,3–5,4 tok/s en GPU de Galaxy S26 con int4.

## Requisitos de hardware

- VRAM/RAM para inferencia: el fichero int8 ocupa 8,95 GB (sección principal de pesos 8.528.914.704 bytes, 7,94 GiB) y el int4 5,15 GB (sección principal 4.731.041.056 bytes, 4,41 GiB); ambos superan los 2 GiB, por lo que no son aptos para iOS según la nota de la model card.
- GPU recomendadas: Apple Silicon (Mac Studio M4 Max medido), GPU Android con delegado OpenCL (Galaxy S26 medido). No se han publicado pruebas en A100, H100 ni RTX 4090.
- Cabe en GPU de consumo: sí en Apple Silicon de gama alta con el fichero int4; en Android de gama alta con int4 (Galaxy S26). En Pixel 8a el int4 fue detenido por la regla de memoria del runtime y el int8 no cabe en la RAM del teléfono.
- Opciones de despliegue: runtime LiteRT-LM (litert-lm 0.18.0 probado; 0.17.1 también funcionó en CPU), con binario precompilado de Android y API Python. No se mencionan vLLM, llama.cpp, Ollama ni TGI para estos ficheros.
- Latencia y throughput: ver tabla de la sección de benchmarks (5,81 s int4 GPU y 6,98 s int8 GPU en Mac M4 Max para 1024 prefill + 256 decode; 58,3 tok/s int4 GPU en Mac; 5,3–5,4 tok/s int4 GPU en Galaxy S26).
- Nota de memoria: en iOS los ficheros no son utilizables por superar el límite de 2 GiB de la sección principal de pesos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | GSM8K | Licencia | Formato / disponibilidad |
|---|---|---|---|---|---|
| granite-4.1-8b (LiteRT-LM int4) | 8,79 B (bf16) | 4096 | 93 (n=100, greedy) | Apache 2.0 | `.litertlm`, on-device |
| granite-4.1-8b (LiteRT-LM int8) | 8,79 B (bf16) | 4096 | 95 (n=100, greedy) | Apache 2.0 | `.litertlm`, on-device |
| granite-4.1-8b (bf16, transformers) | 8,79 B | 128K (original) | 96 (n=100, greedy) | Apache 2.0 | safetensors en Hub |
| granite-4.1-3b (LiteRT-LM) | no disponible | no disponible | no disponible | Apache 2.0 | `.litertlm` |

No se dispone de datos de benchmarks ni especificaciones de otros modelos de 8B en la información proporcionada para una comparativa más amplia.

## Limitaciones y advertencias

- Posible fallo en GPU con prompts largos: con la configuración por defecto, los ficheros int8 e int4 pueden copiar mal números largos o entrar en repeticiones sin error cuando el prompt supera unos 2048 tokens (incluyendo system prompt y turnos previos). El autor recomienda usar CPU si los prompts pueden alcanzar esa longitud; en CPU, un fichero similar copió correctamente un número de 48 dígitos en 9 prompts largos.
- Contexto reducido: los ficheros LiteRT-LM están limitados a 4096 tokens, frente a los 128K del modelo original de IBM.
- No apto para iOS: las secciones principales de pesos (7,94 GiB int8 y 4,41 GiB int4) superan el límite de 2 GiB del runtime en iOS.
- Rendimiento en móvil limitado: 5,3–5,4 tok/s en GPU de Galaxy S26 con int4; en Pixel 8a el int4 fue detenido por la regla de memoria y el int8 no cabe.
- Riesgo de alucinación: como todo modelo generativo de 8B, puede producir contenido incorrecto; las pruebas de corrección se limitaron a 8 preguntas y a GSM8K.
- Sesgos: no se documentan análisis de sesgos en la información disponible.
- Idiomas: IBM lista 12 idiomas, pero no se detallan ni se han evaluado en esta conversión; el rendimiento fuera del inglés no está verificado.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las condiciones del modelo base de IBM y del runtime LiteRT-LM.
- Dependencia del runtime: los ficheros solo son ejecutables con litert-lm (versiones 0.17.1 y 0.18.0 probadas); no hay pesos en safetensors ni GGUF en este repositorio.
- Calidad de cuantización: frente a bf16, int8 falla 1 pregunta de GSM8K e int4 falla 3; todas las preguntas falladas por bf16 también fallan en ambos ficheros cuantizados.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/litert-community/granite-4.1-8b
- Modelo base: https://huggingface.co/ibm-granite/granite-4.1-8b
- Runtime LiteRT-LM: https://github.com/google-ai-edge/LiteRT-LM
- Conversión relacionada granite-4.1-3b: https://huggingface.co/litert-community/granite-4.1-3b
- Script de verificación de calidad: https://github.com/john-rocky/hf-to-litertlm/blob/main/scripts/verify_quality.py
