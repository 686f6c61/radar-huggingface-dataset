# litert-community/OLMo-2-1B-Instruct

## Resumen

OLMo-2-1B-Instruct en formato LiteRT-LM es una conversión del modelo allenai/OLMo-2-0425-1B-Instruct de AllenAI a la librería `.litertlm`, el formato de ejecución en dispositivo de Google (el runtime LiteRT, antes conocido como TensorFlow Lite). El paquete lo mantiene la comunidad `litert-community` y utiliza la herramienta oficial `litert-torch` (antes `ai-edge-torch`) para convertir el modelo sin parches de fork. Su propósito es permitir generación de texto con un transformer de 1.000 millones de parámetros directamente en móviles, ordenadores portátiles y otros dispositivos con recursos limitados, sin depender de la nube.

El modelo resultante ocupa 0,93 GB en cuantización int4 por bloques (bloque 32 con recorte óptimo OCTAV) y un contexto de 4096 tokens para la caché KV. La conversión conserva el tokenizador y la plantilla de prompt nativa de OLMo-2 (Tülu, con etiquetas `<|user|>` / `<|assistant|>` y token de parada `<|endoftext|>`), por lo que el bundle es autocontenido. Es relevante ahora porque la familia OLMo-2 de AllenAI es completamente abierta —pesos, datos y código de entrenamiento bajo Apache-2.0—, y esta conversión demuestra que se puede llevar a inferencia local en un Galaxy S26 con velocidades de decodificación de decenas de tokens por segundo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia OLMo-2, basada en allenai/OLMo-2-0425-1B-Instruct) |
| Parametros totales | 1.000 millones (1B) aproximadamente |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 4096 tokens (tamaño de caché KV: ekv4096) |
| Tipos de cuantizacion | int4 por bloques (bloque 32) con clipping óptimo OCTAV, simétrico; embeddings en int8; cómputo entero |
| Idiomas soportados | No disponible en la información proporcionada |
| Licencia | Apache-2.0 |
| Formato de pesos | `.litertlm` (archivo único `OLMo-2-1B-Instruct_q4_block32_ekv4096.litertlm`, 0,93 GB) |

## Arquitectura y entrenamiento

El modelo subyacente es allenai/OLMo-2-0425-1B-Instruct, un transformer decoder-only de la familia OLMo-2 de AllenAI. Esta familia se caracteriza por ser totalmente abierta: pesos, datos de entrenamiento y código están públicos bajo licencia Apache-2.0. La variante Instruct ha pasado por fases de ajuste supervisado y optimización de preferencias (los detalles concretos de número de tokens y composición del dataset no se detallan en la información disponible).

La conversión a LiteRT-LM aplica cuantización int4 por bloques de 32 elementos con recorte óptimo OCTAV y cuantización int8 en la tabla de embeddings, empleando cómputo entero. El bundle incluye el tokenizador y la plantilla de prompt Tülu de OLMo-2, con etiquetas de rol `<|user|>` y `<|assistant|>` y token de parada `<|endoftext|>`. El proceso de conversión se realizó con `litert-torch` en el commit `bf0d0e8` (entrada del 14 de diciembre de 2026), sin modificaciones al fork oficial.

## Capacidades

- Generación de texto y conversación multi-turno en un formato de chat con plantilla Tülu.
- Razonamiento básico de instrucciones y respuesta a preguntas, dentro de las capacidades de un modelo de 1B parámetros.
- Generación de código y texto técnico en tareas sencillas (no se documentan benchmarks específicos).
- Procesamiento de prompts largos de hasta 4096 tokens de contexto, según la caché KV configurada.
- Ejecución completamente en dispositivo (on-device) con cómputo entero, sin acceso a red.
- Interfaz de servidor local compatible con API de OpenAI mediante `litert-lm serve`.
- Carga directa en la app Google AI Edge Gallery 1.0.16+ para Android, importando el modelo de Hugging Face.
- Demostración web con WebGPU (descarga de 931 MB desde la rama `web` del repositorio).

## Casos de uso

- Asistentes de voz o chat en móviles Android sin conexión: el modelo se importa directamente desde Hugging Face en la app AI Edge Gallery y responde en local, evitando latencia de red y costes de API.
- Aplicaciones nativas Android con LiteRT-LM Kotlin API (`com.google.ai.edge.litertlm:litertlm-android`): se puede empaquetar el `.litertlm` en la app para asistencia de escritura, resumen de notificaciones o autocompletado dentro de la app.
- Procesamiento de texto sensible en el dispositivo: al no enviar datos a servidores externos, es apto para resumir o reformular notas personales, correos o documentos con requisitos de privacidad.
- Bots de soporte técnico locales en terminales de tienda o kiosco: el servidor `litert-lm serve` expone una API compatible con OpenAI para integrarse en flujos existentes con contexto de hasta 4096 tokens.
- Prototipado y evaluación de modelos abiertos en investigación: al ser Apache-2.0 y estar disponible en formato `.litertlm`, permite reproducir experimentos de inferencia en dispositivo sin depender de pesos cerrados.
- Formación y demos de IA en el borde (edge AI): la demo web con WebGPU y la app Android permiten mostrar generación de texto sin instalación en entornos educativos o talleres.
- Automatización industrial ligera con Raspberry Pi o SBC: el archivo único de 0,93 GB cabe en dispositivos con 4-8 GB de RAM y se ejecuta en macOS, Linux y Windows con el mismo bundle.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

Los datos de rendimiento proporcionados corresponden a inferencia en dispositivo:

| Plataforma | Métrica | Valor | Condiciones |
|---|---|---|---|
| Galaxy S26 (GPU) | Decodificación | 48,8 tokens/s | LiteRT-LM v0.19.0, entrada anterior al 2026-12-14 |
| Galaxy S26 (GPU) | Prefill | 690 tokens/s (1.024 tokens) | LiteRT-LM v0.19.0, entrada anterior al 2026-12-14 |
| Apple M4 Max | Benchmark | No se detallan cifras finales | `litert-lm benchmark`, `-p 256 -d 256 --runs 3`, max-num-tokens 4096 |

## Requisitos de hardware

- VRAM/tamaño en memoria: el archivo cuantizado pesa 0,93 GB en int4, por lo que es apto para dispositivos con al menos 2-4 GB de RAM disponibles. Encaja con holgura en móviles de 8 GB.
- GPU recomendadas: GPU integrada de smartphones (Galaxy S26 con LiteRT-LM v0.19.0), Apple Silicon (M4 Max probado con `--backend gpu`), WebGPU en navegador. No se documentan requisitos para GPUs de servidor como A100 o H100 porque el objetivo es on-device.
- Compatibilidad con GPU de consumo: sí, cabe en cualquier GPU integrada o discreta con al menos 1 GB libre; también funciona en CPU como alternativa.
- Opciones de despliegue: runtime LiteRT-LM (`pip install litert-lm`, Python 3.10+), CLI `litert-lm run`/`import`/`serve`, API Kotlin (`litertlm-android`), app Google AI Edge Gallery 1.0.16+, demo web con WebGPU, y el mismo bundle en macOS, Linux y Windows.
- Latencia y throughput: en Galaxy S26 con LiteRT-LM v0.19.0 se midieron 48,8 tokens/s de decodificación y 690 tokens/s de prefill para 1.024 tokens.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Formato / Runtime |
|---|---|---|---|---|---|
| OLMo-2-1B-Instruct (LiteRT-LM) | 1B | 4096 | int4 block32 + int8 embeddings | Apache-2.0 | `.litertlm`, LiteRT-LM |
| allenai/OLMo-2-0425-1B-Instruct (original) | 1B | No detallado en la información | FP16/BF16 (estándar HF) | Apache-2.0 | safetensors, transformers |
| Gemma 3 1B (Google) | 1B | No disponible en la fuente | int4/int8 (varios formatos) | Términos propios de Google | LiteRT-LM / GGUF |
| Llama 3.2 1B Instruct | 1,2B | No disponible en la fuente | int4/int8 (varios formatos) | Llama Community License | GGUF, LiteRT-LM, MLX |

## Limitaciones y advertencias

- Posible degradación con prompts largos en GPU: con la configuración por defecto, el archivo puede copiar mal números largos o entrar en repetición sin lanzar error cuando el prompt supera aproximadamente 2.048 tokens (contando texto de sistema y turnos previos). En esos casos se recomienda usar CPU.
- Limitaciones típicas de un modelo de 1B parámetros: menor precisión de razonamiento, matemáticas y hechos que modelos más grandes del mismo linaje.
- Sesgos: no se documentan sesgos específicos en la información disponible, aunque al ser un modelo de corpus web es esperable que los herede.
- Riesgo de alucinación: no se han publicado evaluaciones de fidelidad factual para este bundle; debe asumirse el riesgo habitual de modelos de 1B.
- Restricciones de licencia: Apache-2.0 permite uso comercial y modificación, pero el aviso de licencia y la atribución correspondientes deben mantenerse según los términos de la licencia.
- Descarga incompleta: la CLI de litert-lm 0.14.0 a 0.19.2 puede conservar un archivo incompleto en caché (`~/.litert-lm/cache/huggingface/litert-community/OLMo-2-1B-Instruct/`) sin comprobar su tamaño; si aparece un error de `bus error` o `too large for file size`, hay que borrar y volver a descargar.
- Caché obsoleta tras la actualización del 2026-12-14: si se descargó el archivo antes de esa fecha, hay que eliminar el archivo en caché antes de volver a ejecutar `run` o `import`.
- Requisito de versión: `litert-lm` necesita Python 3.10 o superior; en macOS con `/usr/bin/python3` 3.9.6 puede fallar la instalación.
- Idiomas soportados no documentados: no se puede garantizar un buen rendimiento multilingüe sin validación empírica.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/litert-community/OLMo-2-1B-Instruct
- Modelo base: https://huggingface.co/allenai/OLMo-2-0425-1B-Instruct
- Repositorio LiteRT-LM: https://github.com/google-ai-edge/LiteRT-LM
- Demo web LiteRT-LM Web chat: https://google-ai-edge.github.io/LiteRT-LM/web_demos/chat/index.html?model=litert-community/OLMo-2-1B-Instruct
- Google AI Edge Gallery (Android): https://github.com/google-ai-edge/gallery
- Benchmark de referencia en Apple Silicon: https://github.com/john-rocky/apple-silicon-llm-bench/blob/main/results/android/tinyhybridnet-three-runtimes.md
