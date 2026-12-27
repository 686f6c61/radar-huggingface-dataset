# litert-community/Ministral-3-8B-Instruct-2512

## Resumen

Ministral-3-8B-Instruct-2512 en formato LiteRT-LM es la conversión oficial a `.litertlm` del modelo instruct de 8B de la familia Ministral 3 de Mistral AI, publicada por la comunidad `litert-community` para ejecución en dispositivo (on-device) y en el borde (edge) mediante el runtime LiteRT-LM de Google AI Edge. El paquete redistribuye únicamente el modelo de lenguaje: el codificador de visión del release original de Mistral AI (0,4B) no está incluido, por lo que estos ficheros son solo de texto.

La conversión parte de los pesos BF16 del repositorio base y ofrece tres variantes cuantizadas: int8 (8,64 GB), int4 blockwise-32 + OCTAV con embeddings en int8 (5,04 GB) y una variante int4 "Mac" con un grafo optimizado para GPU de Apple (5,03 GB). El modelo de lenguaje es un transformer decoder-only denso de 34 capas, 4096 de dimensión oculta, 32 cabezas de atención con 8 cabezas KV y vocabulario de 131.072 tokens con embeddings no atados; el contexto nativo es de 256K aunque estos ficheros se empaquetan con 4096 tokens.

Su relevancia actual radica en que permite ejecutar un modelo instruct de 8,4B parámetros en portátiles Apple y en teléfonos Android de gama alta (se reportan 61,7 tok/s en Mac Studio M4 Max con GPU y 5,6–5,7 tok/s en Galaxy S26 con GPU), con licencia Apache 2.0 y una cuantización a int4 que reduce el tamaño un 41,7 % respecto a int8 sin pérdida medida en GSM8K.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only denso (34 capas, hidden 4096, 32 cabezas de atencion, 8 cabezas KV) |
| Parametros totales | 8.489.553.920 en los tensores fuente (8,4B LM; el release original suma 0,4B de vision encoder, no incluido) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 256K nativo en el modelo base; 4096 tokens en los ficheros `.litertlm` |
| Tipos de cuantizacion | int8 dinamico en lineales con activaciones float; int4 blockwise-32 + OCTAV en lineales con embedding int8; BF16 (origen) |
| Idiomas soportados | 11 idiomas listados por Mistral AI (de ingles a arabe) |
| Licencia | Apache 2.0 |
| Formato de pesos | `.litertlm` (LiteRT-LM); origen BF16 en safetensors |
| Vocabulario | 131.072 tokens, embeddings no atados |
| Runtime | LiteRT-LM 0.18.0 (probado), 0.20 / 0.21 para el fichero Mac |
| Tamano del repo | 32,4 GB |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only denso de 34 capas con dimensión oculta de 4096, 32 cabezas de atención y 8 cabezas KV (atención agrupada por consultas). El vocabulario tiene 131.072 tokens y los embeddings no están atados a la proyección de salida. El repositorio original es la versión post-entrenada para instrucciones de Ministral 3 8B, el modelo "balanceado" de la familia Ministral 3 de Mistral AI, y el modelo base del que deriva está publicado en versión BF16 y FP8.

No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo etapas de RLHF o DPO. La conversión a LiteRT-LM se realizó con `litert-torch 0.9.4` a partir de los pesos BF16 y reempaqueta el grafo con el grafo GPU-compuesto de LiteRT-LM. Los ficheros int8 e int4 incluyen ese grafo híbrido CPU/GPU; el fichero Mac de 5,03 GB replica número a número las matrices del int4 y solo cambia el grafo, con menos operaciones por token: en un M5 Max escribe 1,09 veces más rápido y lee un prompt de 1024 tokens 1,10 veces más rápido que el int4 estándar (1,06 y 1,14 veces en M4 Max, LiteRT-LM 0.21.0, contexto 4096).

## Capacidades

- Generación de texto y conversación instruct multi-turno (post-entrenado para chat e instrucciones).
- Razonamiento y matemáticas de nivel escolar: 95–96 sobre 100 en GSM8K (n=100) en BF16, int8 e int4.
- Copia fiel de cadenas largas en prompts largos con el fichero Mac: 9 de 9 aciertos copiando un número de 48 dígitos con prompts de 2300 a 3600 tokens, frente a 0 de 9 del int4 estándar.
- Ejecución en dispositivo: delegación completa de las 7 firmas del decoder en GPU de Mac y en GPU OpenCL de Galaxy S26 (1417–1586 operaciones delegadas).
- Multilingüe: 11 idiomas listados por Mistral AI, de inglés a árabe.
- Recomendación de Mistral AI: temperatura inferior a 0,1 para uso diario y producción.
- **No incluye visión**: el codificador de visión del release original no está en estos ficheros.
- No se menciona soporte de tool calling, function calling, modo thinking ni audio en la información disponible.

## Casos de uso

- Asistentes de chat locales en portátiles Apple: con el fichero Mac y LiteRT-LM 0.20/0.21 se obtienen 61,7 tok/s de decodificación en GPU de M4 Max, suficiente para un asistente conversacional fluido sin conexión.
- Aplicaciones Android de productividad: el fichero int4 rinde 5,6–5,7 tok/s en GPU de Galaxy S26, un régimen válido para resúmenes, dictado corregido o respuestas breves en el propio teléfono.
- Procesado de documentos con prompts largos en Mac: el fichero Mac mantiene 9 de 9 aciertos copiando cadenas de 48 dígitos en prompts de 2300–3600 tokens, útil para extracción y transcripción de identificadores.
- Servicio de inferencia en CPU de PC: con el fichero int8 y 30,5 s para un prefill de 1024 tokens más 256 decodificados en M4 Max (contexto 2048), encaja en entornos sin GPU dedicada.
- Tareas de razonamiento y matemáticas en el borde: el 95–96 % en GSM8K (n=100) permite resolver problemas aritméticos de varios pasos en dispositivos sin nube.
- Prototipado y aplicaciones de bajo consumo: el int4 ocupa 5,04 GB y es un 41,7 % menor que el int8, lo que lo hace adecuado para aplicaciones empaquetadas en dispositivos con RAM limitada (el Pixel 8a se quedó sin memoria al intentar el int4 en GPU, por lo que el margen es ajustado).

## Benchmarks y rendimiento

| Metrica | BF16 | int8 | int4 |
|---|---|---|---|
| GSM8K (n=100) | 95 | 96 | 96 |
| Comprobacion de 8 preguntas (Mac M4 Max, temperatura 0) | 8/8 (transformers) | 8/8 CPU y GPU | 8/8 CPU y GPU |
| Copia de numero de 48 digitos, prompts 2300–3600 tokens (LiteRT-LM 0.21.0) | — | — | 0/9 (estandar) / 9/9 (fichero Mac) |

Tiempos para un prefill de 1024 tokens más 256 tokens decodificados con contexto 2048 (segundos):

| Configuracion | Mac M4 Max | Galaxy S26 | Pixel 8a |
|---|---|---|---|
| int4 GPU | 5,45 | 55,0 y 56,4 (dos ejecuciones) | detenido por falta de memoria |
| int8 GPU | 6,79 | no ejecutado tras reinicio | no cabe en RAM |
| int8 CPU | 30,5 | no ejecutado | no ejecutado |
| int4 CPU | 38,3 | no ejecutado | no ejecutado |

Rendimiento relativo del fichero Mac frente al int4 estándar (LiteRT-LM 0.21.0, contexto 4096): 1,09 veces en escritura y 1,10 en lectura de prompt de 1024 tokens en M5 Max; 1,06 y 1,14 veces en M4 Max. No se midió en iOS.

## Requisitos de hardware

- VRAM/RAM estimada: int8 ocupa 8,64 GB (8.638.889.984 bytes) y requiere más RAM que el Pixel 8a; int4 y fichero Mac ocupan 5,04 y 5,03 GB respectivamente y el int4 llego a arrancar en GPU de Pixel 8a antes de quedarse sin memoria.
- GPU recomendadas: Mac con GPU (M4 Max probado, M5 Max medido), GPU de smartphone Android con delegado OpenCL (Galaxy S26 probado). No hay pruebas en iPhone ni en GPU de PC.
- Consumer GPU: cabe en Mac con GPU unificada; en Android de gama alta el int4 es el unico fichero con velocidades reportadas; el int8 no cabe en la RAM del Pixel 8a.
- Opciones de despliegue: runtime LiteRT-LM (`litert-lm run`), con `litert-torch 0.9.4` para la conversion. No se mencionan vLLM, llama.cpp, Ollama ni TGI para estos ficheros.
- Latencia y throughput: 61,7 tok/s de decodificacion en M4 Max GPU con int4; 5,6–5,7 tok/s en Galaxy S26 GPU con int4; un modelo BF16 de referencia no se midio en LiteRT-LM.
- Version de runtime: el fichero Mac requiere LiteRT-LM 0.20 o 0.21; el int4 estandar se probo con 0.18.0 (version anterior al 2026-11-09); los dos ficheros respondieron con "Paris" en 0.17.1.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizaciones | Licencia | Formato |
|---|---|---|---|---|---|
| Ministral-3-8B-Instruct-2512 (LiteRT-LM) | 8,49B LM (sin vision) | 256K nativo / 4096 en `.litertlm` | int8, int4, int4 Mac | Apache 2.0 | `.litertlm` |
| mistralai/Ministral-3-8B-Instruct-2512 (original) | 8,4B LM + 0,4B vision | 256K | BF16, FP8 | Apache 2.0 | safetensors |
| Ministral-3-8B-Instruct-2512-BF16 | 8,49B LM | 256K | BF16 | Apache 2.0 | safetensors |

No se dispone en la información proporcionada de datos de otros modelos comparables de 8B para on-device (por ejemplo, otras conversiones LiteRT-LM o GGUF), ni de resultados de benchmarks cruzados con ellos.

## Limitaciones y advertencias

- Solo texto: el codificador de visión de 0,4B del release original no está incluido en estos ficheros.
- Contexto recortado: aunque el modelo base soporta 256K tokens, estos `.litertlm` están empaquetados con 4096; no se documenta cómo ampliarlo.
- El fichero int4 estándar falla en copia literal con prompts largos (0 de 9 en prompts de 2300–3600 tokens), frente a 9 de 9 del fichero Mac; usar el fichero Mac para prompts largos en GPU de Mac.
- Soporte de plataforma limitado y verificado: no se probó en iPhone ni en GPU de PC; el int8 no cabe en RAM de Pixel 8a.
- Dependencia de versión del runtime: el fichero Mac requiere LiteRT-LM 0.20 o 0.21; con versiones posteriores hay que cronometrar ambos ficheros.
- Riesgo de alucinación: no se han publicado tasas de alucinación ni evaluaciones de sesgo en la información disponible.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las condiciones del modelo base de Mistral AI.
- Temperatura recomendada inferior a 0,1 por Mistral AI para uso diario y producción.
- Idiomas: los 11 idiomas están listados por Mistral AI, pero no se aportan métricas por idioma para esta conversión.

## Enlaces

- Repositorio LiteRT-LM: https://huggingface.co/litert-community/Ministral-3-8B-Instruct-2512
- Modelo base: https://huggingface.co/mistralai/Ministral-3-8B-Instruct-2512
- Repositorio BF16 de origen: https://huggingface.co/mistralai/Ministral-3-8B-Instruct-2512-BF16
- Runtime LiteRT-LM: https://github.com/google-ai-edge/LiteRT-LM
- Script de verificacion de calidad (8 preguntas): https://github.com/john-rocky/hf-to-litertlm/blob/main/scripts/verify_quality.py
