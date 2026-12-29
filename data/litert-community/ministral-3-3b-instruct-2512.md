# litert-community/Ministral-3-3B-Instruct-2512

## Resumen
Ministral-3-3B-Instruct-2512 en formato LiteRT-LM es una conversión del modelo mistralai/Ministral-3-3B-Instruct-2512 publicada por la comunidad litert-community. Se distribuye como ficheros `.litertlm` cuantizados en int4 por bloques, pensados para inferencia local en dispositivos (móviles, portátiles, Mac y PC con CPU o GPU). Es un modelo de 3B parámetros, solo texto, con una ventana efectiva de 4.096 tokens en esta conversión, que incluye system prompt, prompt del usuario y respuesta.

La relevancia de esta publicación radica en que ofrece una ruta lista para usar con LiteRT-LM (el runtime on-device de Google, sucesor de TensorFlow Lite) sin necesidad de convertir las pesas por cuenta propia. El repositorio incluye tres variantes de 2,34 GB cada una optimizadas para distintas plataformas (GPU de Mac, GPU de móvil/PC y CPU), con mediciones publicadas de rendimiento en Galaxy S26, Pixel 8a, Mac Studio M4 Max, iPhone 18 Pro y CPUs de escritorio.

La conversión es solo texto: descarta el torreón de visión Pixtral del modelo original, por lo que no hay capacidades multimodales en estos ficheros. La licencia es Apache-2.0, heredada del modelo base.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (decodificador de texto de Ministral-3; se descarta el tower de visión Pixtral) |
| Parámetros totales | 3B (según el nombre del modelo; cifra exacta no disponible) |
| Parámetros activos | No aplica (no es MoE según la información disponible) |
| Longitud de contexto | 4.096 tokens en esta conversión (system + prompt + respuesta); el modelo base puede tener más, no disponible aquí |
| Tipos de cuantización | int4 por bloques (blockwise int4); variantes `q4_mac_gpu`, `q4_gpu_composite`, `q4_block32_ekv4096` |
| Idiomas soportados | No disponible en la model card |
| Licencia | Apache-2.0 |
| Formato de pesos | `.litertlm` (LiteRT-LM); no se distribuyen safetensors ni GGUF en este repo |
| Tamaño de cada fichero | 2,34 GB |
| Tamaño del repositorio | 16,4 GB |
| Runtime | LiteRT-LM 0.20.0+ (recomendado 0.21.0) |
| Fecha de creación / actualización | 2026-06-23 / 2026-12-27 |

## Arquitectura y entrenamiento
El modelo base es un transformer decoder-only de 3B parámetros de la familia Ministral-3 de Mistral AI, ajustado para instrucciones (Instruct). La conversión a LiteRT-LM mantiene únicamente el decodificador de texto y elimina el tower de visión Pixtral; los pesos, la plantilla de chat, el token de parada y el tokenizador son idénticos en los tres ficheros publicados.

La cuantización es int4 por bloques. Los tres ficheros comparten esquema de cuantización pero difieren en la estructura del grafo para adaptarse a diferentes backends: `q4_mac_gpu_v0200` reduce el número de pasos por token en GPU de Apple; `q4_gpu_composite_v0200` está pensado para GPU de móvil/PC y CPU de PC con LiteRT-LM 0.21.0; `q4_block32_ekv4096` es la variante genérica para CPU y versiones anteriores del runtime. No hay información disponible sobre el número de tokens de entrenamiento, composición del dataset ni si hubo RLHF/DPO.

## Capacidades
- Generación de texto conversacional con plantilla de chat y system prompt por defecto (523 tokens de system prompt por defecto).
- Copia fiable de cadenas numéricas largas (hasta 48 dígitos) cuando se usa la variante `q4_gpu_composite` en GPU: validado en Galaxy S26 y en tests de 12 prompts de hasta 3.600 tokens.
- Inferencia on-device en GPU de Apple, GPU de móvil/PC y CPU (PC, Mac y móvil).
- Ejecución en navegador mediante WebGPU con el demo oficial de LiteRT-LM.
- Capacidades de visión: no disponibles (el tower Pixtral se descarta en esta conversión).
- Tool calling y agentes: no se documentan en la model card; no disponible.
- Modo de razonamiento explícito: no disponible.

## Casos de uso
- Asistente local en móvil Android: usar `q4_block32_ekv4096` con LiteRT-LM 0.19.0+ en GPU obteniendo ~22 tok/s de decodificación en un Galaxy S26 con todos los operadores delegados, sin enviar datos a la nube.
- Asistente en iPhone con GPU: usar `q4_gpu_composite_v0200` en LiteRT-LM 0.21.0, que lee prompts de 1.024 tokens 1,54 veces más rápido que la variante block32 y decodifica 1,03 veces más rápido.
- Aplicaciones de escritorio en Mac: `q4_mac_gpu_v0200` en LiteRT-LM 0.20/0.21 ofrece ~129,5 tok/s de decodificación y 1.340 tok/s de prefill con TTFT de 201 ms en Mac Studio M4 Max, adecuado para autocompletado interactivo y chat local.
- Inferencia en CPU sin GPU: `q4_gpu_composite_v0200` con `--backend cpu` y 4 hilos rinde 17,9 tok/s en Ryzen 7 5800X y 18,7 tok/s en Core Ultra 9 386H con prompts de 128–1.024 tokens; útil en PCs corporativos sin acelerador dedicado.
- Demo web sin instalación: el chat WebGPU de LiteRT-LM permite probar el modelo descargando 2,34 GB y ejecutándolo en el navegador, útil para prototipado rápido y evaluación por equipos.
- Procesado local de campos numéricos largos (identificadores, IBAN, referencias) con la variante `q4_gpu_composite` en GPU, donde la variante block32 falla al copiar números en prompts superiores a ~2.048 tokens.
- Clasificación y resumen de textos breves en dispositivos sin conectividad, respetando la ventana de ~3.570 tokens disponibles tras el system prompt por defecto.

## Benchmarks y rendimiento

| Plataforma | Runtime / backend | Decode | Prefill | TTFT | Operadores delegados |
|---|---|---|---|---|---|
| Galaxy S26 (SM8850) | LiteRT-LM prebuilt adac974b / GPU | 22,1 tok/s | 338 tok/s | 3,07 s | 1210/1210 |
| Pixel 8a | LiteRT-LM 0.16.0 / GPU | no disponible | no disponible | no disponible | 1187/1187 |
| Mac Studio M4 Max | LiteRT-LM 0.17.1 / GPU | 129,5 tok/s | 1340 tok/s | 201 ms | 1210/1210 |
| iPhone 18 Pro (prefill 1.024 tok) | LiteRT-LM 0.21.0 | +3 % vs block32 | 1,54x vs block32 | no disponible | no disponible |
| Ryzen 7 5800X (4 hilos, CPU) | LiteRT-LM 0.21.0 | 17,9 tok/s (prompt 128) | no disponible | no disponible | no disponible |
| Core Ultra 9 386H (4 hilos, CPU) | LiteRT-LM 0.21.0 | 18,7 tok/s (prompt 1.024) | no disponible | no disponible | no disponible |

No se han publicado resultados de benchmarks académicos (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware
- Almacenamiento: 2,34 GB por fichero; el repo completo ocupa 16,4 GB.
- Memoria en ejecución con `q4_gpu_composite_v0200` en CPU: ~3,4 GB; sin `--cache` asciende a 15,1 GB y desaconseja desactivar la caché.
- GPU de Apple: cualquier Mac con Metal y LiteRT-LM 0.20+; mediciones en Mac Studio M4 Max.
- GPU de móvil: Galaxy S26 y Pixel 8a verificados; se recomienda LiteRT-LM 0.19.0+ en GPU Android.
- GPU de PC: probado en GeForce RTX 5080 Laptop con Windows.
- CPU: PC de escritorio moderno con 4 hilos es suficiente para ~18 tok/s.
- Cabe en GPUs de consumo sin problema dado el tamaño de 2,34 GB (RTX 4090, RTX 5080, Apple M-series, incluso móviles de gama alta).
- Despliegue: LiteRT-LM 0.20.0/0.21.0 (CLI `litert-lm run`), demo web con WebGPU; no hay adaptadores documentados para vLLM, llama.cpp, Ollama ni TGI.
- Latencia: TTFT de 201 ms en M4 Max, 3,07 s en Galaxy S26; el primer arranque en Windows tardó 46 s y los siguientes suman 4–5 s respecto a la variante block32.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato / runtime | Licencia | Rendimiento |
|---|---|---|---|---|---|
| Ministral-3-3B-Instruct-2512 (LiteRT-LM) | 3B | 4.096 | `.litertlm` / LiteRT-LM | Apache-2.0 | 129,5 tok/s en M4 Max; 22,1 en Galaxy S26 |
| mistralai/Ministral-3-3B-Instruct-2512 (original) | 3B | no disponible | safetensors / Transformers | Apache-2.0 | no disponible en la info |
| Otras conversiones en litert-community/* | no disponible | no disponible | `.litertlm` | no disponible | no disponible |
| Alternativas GGUF de modelos 3B | no disponible | no disponible | GGUF / llama.cpp | no disponible | no disponible |

La comparación únicamente puede contrastarse con el modelo base del que deriva: la conversión LiteRT-LM pierde el tower de visión y limita el contexto efectivo a 4.096 tokens, pero gana la capacidad de ejecutarse en dispositivo con un runtime específico. No se dispone de datos de modelos comparables para cuantificar diferencias de calidad.

## Limitaciones y advertencias
- Solo texto: se descarta la visión Pixtral del modelo original; no hay capacidades multimodales.
- Ventana efectiva de 4.096 tokens: system, prompt y respuesta comparten el límite. El system prompt por defecto consume 523 tokens, dejando ~3.570 tokens para el resto.
- Copia errónea de números largos con la variante `q4_block32_ekv4096` en GPU cuando el prompt total supera ~2.048 tokens; verificado en Mac, Windows con RTX 5080 Laptop y Galaxy S26. Usar `q4_gpu_composite_v0200` en ese escenario.
- La variante `q4_mac_gpu_v0200` no ofrece mejoras de velocidad en Galaxy S26 pese a ser compatible.
- En CPU con `q4_gpu_composite_v0200` se imprimen ~710 líneas `ERROR: allow_blockwise was not true` al arrancar, aunque el modelo funciona.
- No usar `--cache no` con `q4_gpu_composite_v0200`: la memoria pasa de 3,4 a 15,1 GB.
- Dependencia de versión: LiteRT-LM 0.20.0+ para los ficheros `v0200`; LiteRT-LM <0.20.0 solo soporta `q4_block32_ekv4096`.
- Rendimiento y latencia están medidos en plataformas concretas; no son extrapolables sin prueba previa.
- Licencia Apache-2.0 permite uso comercial, pero no se documentan aquí restricciones específicas del modelo base respevens de su uso.
- Riesgo de alucinación inherente a un modelo de 3B parámetros; no se publican benchmarks que cuantifiquen esta fiabilidad.
- Idiomas soportados: no disponibles; no se garantiza castellano ni cobertura multilingüe más allá de lo que el modelo base ofrezca.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/litert-community/Ministral-3-3B-Instruct-2512
- Modelo base: https://huggingface.co/mistralai/Ministral-3-3B-Instruct-2512
- Fichero GPU de Mac: https://huggingface.co/litert-community/Ministral-3-3B-Instruct-2512/blob/main/Ministral-3-3B-Instruct-2512_q4_mac_gpu_v0200.litertlm
- Fichero GPU de móvil/PC y CPU de PC: https://huggingface.co/litert-community/Ministral-3-3B-Instruct-2512/blob/main/Ministral-3-3B-Instruct-2512_q4_gpu_composite_v0200.litertlm
- Fichero CPU genérico: https://huggingface.co/litert-community/Ministral-3-3B-Instruct-2512/blob/main/Ministral-3-3B-Instruct-2512_q4_block32_ekv4096.litertlm
- Runtime LiteRT-LM: https://github.com/google-ai-edge/litert-lm
- Demo web: https://google-ai-edge.github.io/LiteRT-LM/web_demos/chat/index.html?model=litert-community/Ministral-3-3B-Instruct-2512
- Ficha de mediciones edge-compat: https://github.com/john-rocky/edge-compat/blob/main/cards/ministral3-3b/CARD.md
- Medición de conversión litert-torch en Galaxy S26: https://github.com/john-rocky/apple-silicon-llm-bench/blob/main/results/android/tinyhybridnet-three-runtimes.md
