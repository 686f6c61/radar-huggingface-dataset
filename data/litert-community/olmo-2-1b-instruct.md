# litert-community/OLMo-2-1B-Instruct

## Resumen

OLMo-2-1B-Instruct en formato LiteRT-LM es una conversión del modelo allenai/OLMo-2-0425-1B-Instruct de AI2 (Allen Institute for AI) al formato `.litertlm` de Google, realizada por la comunidad `litert-community` con la herramienta oficial `litert-torch`. El objetivo es ejecutar generación de texto en dispositivos (móviles, portátiles, edge) con un runtime de Google que es el sucesor de TensorFlow Lite, sin necesidad de GPU de servidor ni de infraestructura en la nube.

El modelo base pertenece a la familia OLMo-2 de AI2, publicada como totalmente abierta (pesos, datos y código de entrenamiento bajo licencia Apache-2.0). Esta conversión aplica cuantización int4 por bloques (bloque de 32) con clipping óptimo OCTAV, embeddings en int8 y una ventana de contexto de 4096 tokens en la caché KV, lo que reduce el paquete a 0,93 GB. Es relevante ahora porque permite desplegar un modelo de instrucciones de 1B parámetros en un teléfono Android de 8 GB, en macOS, Linux o Windows, con el mismo fichero y con una API local compatible con OpenAI.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia OLMo-2 de AI2; detalles internos de capas no disponibles en la información proporcionada) |
| Parametros totales | 1B (variante 1B de OLMo-2) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 4096 tokens (tamaño de la caché KV en el bundle) |
| Tipos de cuantizacion | int4 por bloques (block 32) con OCTAV optimal-clipping, simétrico; embeddings en int8; cómputo entero |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | `.litertlm` (LiteRT-LM); fichero `OLMo-2-1B-Instruct_q4_block32_ekv4096.litertlm` de 0,93 GB |
| Modelo base | allenai/OLMo-2-0425-1B-Instruct |
| Libreria / runtime | litert-lm (LiteRT-LM) |
| Tamano del repositorio | 4,7 GB |
| Plantilla de prompt | Tülu nativa de OLMo-2 (`<|user|>` / `<|assistant|>`, stop `<|endoftext|>`) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la del modelo allenai/OLMo-2-0425-1B-Instruct, un transformer decoder-only de 1B parámetros de la familia OLMo-2 de AI2, publicada con apertura completa: pesos, datos de entrenamiento y código. En esta conversión no se modifica la arquitectura original; se transforma el grafo para LiteRT y se cuantiza a int4 por bloques de 32 con clipping óptimo OCTAV y embeddings en int8, manteniendo cómputo entero. El bundle incluye el tokenizador y la plantilla de prompt Tülu de OLMo-2, de modo que no hacen falta ficheros de tokenizador separados.

La conversión se hizo con `litert-torch` (el antiguo `ai-edge-torch`) sin parches de fork. La model card cita una medición de fidelidad de la conversión de un modelo PyTorch a LiteRT: coincidencia de 4e-7 respecto al original en un Galaxy S26 con LiteRT 2.2.0 y Android 16. No se dispone de datos sobre número de tokens de entrenamiento, composición del dataset ni si hubo RLHF o DPO en la información proporcionada; esos datos corresponden a la model card del modelo base de AI2, no incluida aquí.

## Capacidades

- Generación de texto en formato de instrucciones (chat) con la plantilla Tülu de OLMo-2.
- Ejecución en dispositivo (on-device) con LiteRT-LM en Android, macOS, Linux y Windows usando el mismo bundle `.litertlm`.
- Aceleración por GPU vía Metal en macOS y WebGPU en navegador (demo web oficial que carga el modelo desde la rama `web` del repositorio).
- Servidor local con API compatible con OpenAI mediante `litert-lm serve`.
- Integración en apps Android mediante la API Kotlin (`com.google.ai.edge.litertlm:litertlm-android`) y en la app Google AI Edge Gallery.
- Ventana de contexto de 4096 tokens en la caché KV, adecuada para conversaciones cortas y tareas de instrucción.
- No se documentan en la información disponible capacidades de tool calling, agentes multi-paso, visión, audio ni modo de razonamiento extendido.

## Casos de uso

- Asistente de chat local en móvil Android: el bundle de 0,93 GB cabe en un teléfono de 8 GB y se importa directamente desde Google AI Edge Gallery o vía `adb push`, permitiendo conversaciones de instrucciones sin conexión y sin enviar datos a la nube.
- Demo interactiva en navegador con WebGPU: la rama `web` del repositorio sirve el modelo a la demo oficial de LiteRT-LM, útil para probar el comportamiento del modelo antes de integrarlo en una aplicación.
- Servidor local compatible con OpenAI para prototipado: `litert-lm serve` expone una API local que permite sustituir llamadas a una API en la nube por inferencia en el propio equipo durante desarrollo y pruebas de integración.
- Aplicaciones Android embebidas con la API Kotlin: desarrolladores que necesiten generación de texto dentro de una app (por ejemplo, resúmenes de notas o respuestas sugeridas) pueden empaquetar el `.litertlm` y usar `litertlm-android` sin dependencia de red.
- Procesamiento de texto en equipos de sobremesa con macOS: con backend Metal, el M4 Max alcanza 150,1 tok/s de decodificación y 3223 tok/s de prefill (256 tokens), suficiente para tareas interactivas de redacción o clasificación de texto en local.
- Evaluación de modelos pequeños en pipelines de investigación: al ser Apache-2.0 y con un modelo base totalmente abierto, sirve para experimentos reproducibles de cuantización int4 y comparación de runtimes en dispositivo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.) en la información disponible. Sí se incluyen mediciones de rendimiento del runtime:

| Dispositivo | Backend | Prefill (256 tokens) | Decode | TTFT |
|---|---|---|---|---|
| Apple M4 Max (macOS) | CPU | 347 tok/s | 33,3 tok/s | 0,87 s |
| Apple M4 Max (macOS) | GPU (Metal) | 3223 tok/s | 150,1 tok/s | 0,10 s |

Mediciones con `litert-lm benchmark` (litert-lm 0.15.0), `-p 256 -d 256 --runs 3`, max-num-tokens 4096, máquina en reposo. Las cifras de GPU se repiten dentro de aproximadamente un 1 %; las de CPU varían entre 29,0 y 33,3 tok/s en seis ejecuciones (precisión aproximada de ±7 %). En un Galaxy S26 con GPU, el fichero anterior al 2026-12-14 decodificaba 48,8 tok/s y hacía prefill de 1024 tokens a 690 tok/s (LiteRT-LM v0.19.0, 2026-11-14).

## Requisitos de hardware

- VRAM/almacenamiento: el bundle ocupa 0,93 GB; el repositorio completo, 4,7 GB. Cabe en un teléfono de 8 GB.
- GPU recomendadas: no se especifican modelos de GPU de servidor; el runtime está orientado a GPU integradas de móvil, Metal en Apple Silicon y WebGPU en navegador.
- Cabe en GPU de consumo: sí, en Apple Silicon (M4 Max medido) y en GPU de móviles Android; no se documentan requisitos para GPU de escritorio dedicadas.
- Opciones de despliegue: LiteRT-LM (`litert-lm run`, `litert-lm import`, `litert-lm serve`), API Kotlin para Android, Google AI Edge Gallery y demo web con WebGPU. No se mencionan vLLM, llama.cpp, Ollama ni TGI para este formato.
- Latencia y throughput: ver tabla de benchmarks (TTFT de 0,10 s en GPU Metal, 0,87 s en CPU; decode de 150,1 tok/s en GPU y 33,3 tok/s en CPU en M4 Max).
- Requisito de entorno: Python 3.10 o superior para el paquete `litert-lm` (en macOS 27.0 con Python 3.9.6 del sistema no se pudo instalar la versión 0.20.0).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / runtime | Licencia | Notas |
|---|---|---|---|---|---|
| litert-community/OLMo-2-1B-Instruct (esta ficha) | 1B | 4096 (KV) | `.litertlm` / LiteRT-LM | Apache-2.0 | Cuantización int4 por bloques, orientado a dispositivo |
| allenai/OLMo-2-0425-1B-Instruct | 1B | No disponible | Pesos originales (formato no indicado) | Apache-2.0 | Modelo base sin cuantizar; requiere otro runtime |
| Otros modelos de 1B en dispositivo | No disponible | No disponible | No disponible | No disponible | No se dispone de datos comparables en la información proporcionada |

No se dispone de datos de benchmarks de calidad que permitan comparar el rendimiento del modelo frente a alternativas de la misma categoría.

## Limitaciones y advertencias

- Modelo de 1B parámetros: capacidad de razonamiento y conocimiento limitada en comparación con modelos de mayor tamaño; riesgo de alucinación inherente a modelos pequeños.
- Contexto limitado a 4096 tokens en la caché KV; no apto para documentos largos sin técnicas externas de recuperación.
- Idiomas soportados no documentados en la información disponible.
- Licencia Apache-2.0: permite uso comercial, pero conviene revisar las condiciones del modelo base de AI2 y de las dependencias del runtime.
- El CLI de litert-lm (versiones 0.14.0 a 0.19.2) puede conservar descargas incompletas en `~/.litert-lm/cache/` sin verificar su tamaño; si la ejecución falla con bus error (código 138 en Mac) o con `too large for file size`, hay que borrar el fichero y repetir la descarga o el `import`.
- Si se descargó el bundle antes del 2026-12-14, el CLI puede seguir ejecutando la versión anterior en caché sin comprobarla contra el repositorio; es necesario borrarla manualmente.
- Requiere Python 3.10 o superior; en macOS con Python 3.9 del sistema la instalación de `litert-lm` 0.20.0 falla.
- Las mediciones de rendimiento en CPU tienen una variabilidad de aproximadamente ±7 %.
- No se documentan capacidades de tool calling, agentes ni multimodalidad; no asumir su disponibilidad en producción.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/litert-community/OLMo-2-1B-Instruct
- Modelo base: https://huggingface.co/allenai/OLMo-2-0425-1B-Instruct
- Runtime LiteRT-LM: https://github.com/google-ai-edge/LiteRT-LM
- Demo web de chat LiteRT-LM: https://google-ai-edge.github.io/LiteRT-LM/web_demos/chat/index.html?model=litert-community/OLMo-2-1B-Instruct
- Google AI Edge Gallery: https://github.com/google-ai-edge/gallery
- Medición de fidelidad de litert-torch: https://github.com/john-rocky/apple-silicon-llm-bench/blob/main/results/android/tinyhybridnet-three-runtimes.md
