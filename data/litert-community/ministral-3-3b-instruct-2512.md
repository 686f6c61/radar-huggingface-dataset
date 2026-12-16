# litert-community/Ministral-3-3B-Instruct-2512

## Resumen

Ministral-3-3B-Instruct-2512 es un modelo de lenguaje de 3.000 millones de parámetros desarrollado por Mistral AI, aquí redistribuido por la comunidad litert-community en formato LiteRT-LM (`.litertlm`) para inferencia en dispositivo (*on-device*) con el runtime LiteRT de Google. La conversión es solo de texto: se conserva el decodificador de Ministral-3 y se descarta la torre de visión Pixtral del modelo original.

El objetivo de esta ficha es ofrecer una versión cuantizada a int4 (bloques de 32, simétrica, con recorte OCTAV y embeddings atados en INT8) que ocupe unos 2,3 GB y pueda ejecutarse íntegramente en móviles Android, iPhone, Raspberry Pi o Mac con GPU, sin depender de la nube. El bundle incluye tokenizador y plantilla de prompt nativa de Mistral (`[INST] … [/INST]`, token de parada `</s>`), y está pensado para respuestas directas sin bloque de razonamiento.

Su relevancia actual radica en que demuestra que un modelo instruct de 3B puede correr a velocidades interactivas (hasta 129,5 tok/s de decodificación en un Apple M4 Max y 22,1 tok/s en un Galaxy S26) con una ventana de contexto de 4.096 tokens, todo bajo licencia Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (decodificador de texto de Ministral-3; torre de visión Pixtral descartada en esta conversión) |
| Parametros totales | 3B (según nombre del modelo) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 4.096 tokens (KV cache `ekv4096`) |
| Tipos de cuantizacion | int4 blockwise (bloque 32), simétrica, con recorte OCTAV; embedding/lm_head atados en INT8; cómputo entero |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | `.litertlm` (bundle LiteRT-LM, ~2,34 GB, sha256 `13c47bcbaf305e4337f280b27c991168b0c624a6d60e00df10f0f23ebd28ad83`) |

## Arquitectura y entrenamiento

La conversión mantiene el decodificador de texto de Ministral-3-3B-Instruct-2512, un transformer decoder-only de 3.000 millones de parámetros. No se incluye la torre de visión Pixtral del modelo base, por lo que esta variante es estrictamente de texto. Los pesos se cuantizan a int4 por bloques de 32 con simetría y recorte OCTAV, mientras que el embedding y la cabeza de salida (`lm_head`) se mantienen atados en INT8. El cómputo es entero en toda la red.

La versión de 2026-10-06 introdujo una reescritura del grafo para GPU: cada capa usa un compuesto `odml.cache_update` para escribir la caché KV (en lugar de dos `DYNAMIC_UPDATE_SLICE`), los productos de atención se calculan con `odml.runtime_bmm`, y se añadió una firma de prefill de 16 tokens que comparte los búferes de pesos con `prefill_128`. La máscara de atención permanece en FLOAT32 y se suma a los logits por broadcast. Los pesos no cambiaron byte a byte respecto a la versión anterior. No se dispone de información sobre el dataset de entrenamiento, número de tokens, ni si hubo RLHF o DPO en la información proporcionada.

## Capacidades

- Generación de texto en modo instruct con respuestas directas (sin bloque de razonamiento; termina en `</s>`).
- Razonamiento y matemáticas básicas: en 30 preguntas de GSM8K (greedy, hasta 2.048 tokens) acierta 26.
- Conversación multi-turno dentro de la ventana de 4.096 tokens.
- Ejecución completamente local en dispositivo con WebGPU, GPU móvil o CPU.
- Soporte de plantilla nativa Mistral `[INST] … [/INST]` y tokenizador embebido en el bundle.
- No soporta visión en esta conversión (torre Pixtral descartada).
- No se documenta soporte de tool calling, function calling ni agentes multi-paso en la información disponible.
- Capacidades multilingües: no disponible.

## Casos de uso

- Asistente de chat offline en móvil: integrar el bundle `.litertlm` en una app Android (Google AI Edge Gallery o LiteRT-LM) para respuestas locales sin conexión, aprovechando los 22,1 tok/s de decodificación en un Galaxy S26 y los 4.096 tokens de contexto.
- Demo web en navegador: cargar `Ministral-3-3B-Instruct-2512_q4_block32_ekv4096.litertlm` (2,34 GB) con WebGPU en la demo oficial de LiteRT-LM para prototipado sin backend.
- Automatización en Raspberry Pi 5 o dispositivos edge: desplegar un asistente de texto en hardware de bajo consumo usando la firma de prefill de 16 tokens para reducir latencia de arranque.
- Clasificación y resumen de textos cortos en local: usar el modelo para resumir notas o correos en un portátil con GPU (por ejemplo, Mac M4 Max a 129,5 tok/s) sin enviar datos a la nube.
- Tutor de matemáticas básicas: aprovechar el 86,7 % de acierto en GSM8K (26/30) para explicar problemas aritméticos paso a paso en aplicaciones educativas offline.
- Generación de texto en entornos con privacidad estricta: procesar documentos sensibles en iPhone o Android con el bundle embebido, dado que toda la inferencia ocurre en el dispositivo.
- Evaluación de modelos on-device: usar el modelo como referencia para comparar runtimes (LiteRT-LM, MediaPipe, etc.) en benchmarks de decodificación y TTFT.

## Benchmarks y rendimiento

Rendimiento medido en dispositivo (LiteRT-LM, archivo nuevo de 2026-10-06 salvo indicación):

| Plataforma | Backend | Decode (tok/s) | Prefill (tok/s) | TTFT | Notas |
|---|---|---|---|---|---|
| Galaxy S26 | GPU | 22,1 | 338 | 3,07 s | 1.210 ops delegadas (2026-10-05) |
| Pixel 8a | GPU | 6,8 | 8 | 1,68 s | 1.187 ops delegadas (2026-08-17, archivo anterior) |
| Mac Studio M4 Max | GPU | 129,5 | 1.340 | 0,201 s | 1.210 ops delegadas (2026-10-05) |

Comparativa de la reescritura de grafo en Apple M4 Max (litert-lm 0.17.1, `benchmark --cache no`):

| Métrica | Archivo anterior | Archivo nuevo | Ratio |
|---|---:|---:|---:|
| GPU decode, 256 tokens | 92,4 tok/s | 129,5 tok/s | ×1,401 |
| GPU prefill, 256 tokens | 1.215 tok/s | 1.340 tok/s | ×1,103 |
| GPU TTFT, prefill 16 tokens | 0,121 s | 0,038 s | ×0,310 |
| CPU decode, 256 tokens | 22,1 tok/s | 22,5 tok/s | ×1,014 |
| CPU TTFT, prefill 16 tokens | 1,478 s | 0,589 s | ×0,398 |
| CPU init | 2,2 s | 3,1 s | ×1,416 |

Calidad: 26/30 aciertos en GSM8K (greedy, hasta 2.048 tokens), idéntico al archivo anterior. No se han publicado resultados de MMLU, HumanEval u otros benchmarks en la información disponible.

## Requisitos de hardware

- VRAM/RAM estimada: ~2,34 GB para el archivo `.litertlm` cuantizado a int4; el embedding está externalizado para que cada sección sea inferior a 2 GiB y cargue en iOS.
- GPU recomendadas: Apple M4 Max (129,5 tok/s GPU), Galaxy S26 (22,1 tok/s GPU), Pixel 8a (6,8 tok/s GPU), iPhone 17 Pro (medido en archivo anterior, sin cifra detallada), Raspberry Pi 5 (medido en archivo anterior).
- Cabe en GPU de consumo: sí, en móviles de gama alta y Mac con GPU; no se documentan cifras para RTX 4090, A100 o H100.
- Opciones de despliegue: LiteRT-LM (`litert_lm_main --backend gpu`), Google AI Edge Gallery en Android, demo web con WebGPU, y conversión desde PyTorch con `litert-torch`.
- Latencia y throughput: TTFT de 0,201 s en Mac M4 Max (GPU) y 3,07 s en Galaxy S26; prefill de 1.340 tok/s y 338 tok/s respectivamente; decode de 129,5 y 22,1 tok/s.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Ministral-3-3B-Instruct-2512 (litert-community) | 3B | 4.096 | `.litertlm` int4 | Apache-2.0 | Solo texto, on-device, 129,5 tok/s en M4 Max |
| mistralai/Ministral-3-3B-Instruct-2512 (original) | 3B | no disponible | safetensors (presumible) | Apache-2.0 | Incluye torre de visión Pixtral; requiere runtime estándar |
| Otros modelos on-device de 3B | no disponible | no disponible | no disponible | no disponible | No se dispone de datos comparables en la información proporcionada |

## Limitaciones y advertencias

- Es una conversión solo de texto: no conserva la torre de visión Pixtral del modelo base, por lo que no procesa imágenes.
- Ventana de contexto limitada a 4.096 tokens mediante KV cache `ekv4096`; no sirve para documentos largos.
- Modelo de 3B: riesgo de alucinación y menor precisión en razonamiento complejo frente a modelos mayores; en GSM8K acierta 26/30.
- No se documenta soporte de tool calling ni de agentes multi-paso, lo que limita su uso en pipelines que requieran llamadas a funciones.
- Idiomas soportados no disponibles en la información; no se garantiza cobertura multilingüe.
- Licencia Apache-2.0: permite uso comercial, pero conviene revisar las condiciones del modelo base de Mistral AI.
- Las cifras de Raspberry Pi 5, Pixel 8a e iPhone 17 Pro se midieron con el archivo anterior y no se han re-medido tras la reescritura del grafo.
- La cuantización int4 puede degradar ligeramente la calidad respecto al modelo en precisión completa; no se han publicado comparativas de perplejidad.
- El archivo pesa ~2,34 GB y requiere un runtime específico (LiteRT-LM); no es directamente compatible con llama.cpp, vLLM u Ollama.

## Enlaces

- Hugging Face: https://huggingface.co/litert-community/Ministral-3-3B-Instruct-2512
- Modelo base: https://huggingface.co/mistralai/Ministral-3-3B-Instruct-2512
- Runtime LiteRT-LM: https://github.com/google-ai-edge/litert-lm
- Demo web LiteRT-LM: https://google-ai-edge.github.io/LiteRT-LM/web_demos/chat/index.html?model=litert-community/Ministral-3-3B-Instruct-2512
- Google AI Edge Gallery: https://github.com/google-ai-edge/gallery
- Releases de Gallery: https://github.com/google-ai-edge/gallery/releases
- Ficha edge-compat: https://github.com/john-rocky/edge-compat/blob/main/cards/ministral3-3b/CARD.md
- Benchmark Android: https://github.com/john-rocky/apple-silicon-llm-bench/blob/main/results/android/tinyhybridnet-three-runtimes.md
