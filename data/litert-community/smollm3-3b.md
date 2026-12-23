# litert-community/SmolLM3-3B

## Resumen

SmolLM3-3B en formato LiteRT-LM es la conversión del modelo base HuggingFaceTB/SmolLM3-3B (3.000 millones de parámetros, licencia Apache-2.0) al formato `.litertlm` de Google LiteRT-LM, el runtime de inferencia on-device sucesor de TensorFlow Lite. El paquete lo publica la comunidad `litert-community` y está pensado para ejecutar el modelo en dispositivos de borde (móviles Android, placas como Raspberry Pi 5, portátiles Apple Silicon) con aceleración por GPU o CPU mediante delegación de operadores.

El modelo base es un decoder transformer denso de 3B con atención GQA, esquema de atención NoPE (sin positional encoding en parte de las capas) y entrenamiento con contexto largo, orientado a razonamiento en un tamaño reducido. La conversión ofrece dos cuantizaciones: int4 por bloques de 32 con clipping óptimo OCTAV (fichero de ~2,0 GB) e int8 (fichero de ~3,1 GB), ambas con caché KV de 4096 tokens.

Su relevancia actual radica en que permite desplegar un razonador de 3B completamente en local, sin nube, con rendimientos medidos de hasta 131,8 tok/s de decodificación en un Mac Studio M4 Max y 24,4 tok/s en un Galaxy S26, lo que lo hace viable para asistentes embebidos, aplicaciones móviles y prototipos offline.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder denso con GQA y esquema de atención NoPE |
| Parámetros totales | 3B (modelo base SmolLM3-3B) |
| Parámetros activos | no aplica (modelo denso) |
| Longitud de contexto | 4096 tokens (caché KV configurada en los ficheros `.litertlm`) |
| Tipos de cuantización | int4 blockwise (bloque 32) con OCTAV y embeddings INT8; int8 |
| Idiomas soportados | no disponible (el modelo base declara soporte multilingüe) |
| Licencia | Apache-2.0 |
| Formato de pesos | `.litertlm` (LiteRT-LM); ficheros de ~2,0 GB (int4) y ~3,1 GB (int8) |
| Librería | litert-lm |
| Tamaño del repositorio | 35,8 GB |
| Modelo base | HuggingFaceTB/SmolLM3-3B |

## Arquitectura y entrenamiento

El modelo base SmolLM3-3B es un transformer decoder de 3.000 millones de parámetros con Grouped Query Attention (GQA) y un esquema de atención NoPE, que omite la codificación posicional en determinadas capas para mejorar la generalización en contexto largo. Se entrenó con soporte multilingüe y con entrenamiento de contexto largo, lo que lo convierte en un razonador pequeño de código abierto bajo licencia Apache-2.0.

La conversión a LiteRT-LM se realizó con `litert-torch` (antes `ai-edge-torch`). La cuantización int4 usa pesos simétricos por bloques de 32 con clipping óptimo OCTAV y embeddings en INT8; el cómputo es entero. En octubre de 2026 se reescribió el grafo GPU de ambos ficheros (int4 e int8) para usar un composite `odml.cache_update` por capa para escribir la caché KV y composites `odml.runtime_bmm` para los productos de atención, además de añadir una firma de prefill de 16 tokens que comparte los buffers de pesos. Los pesos no cambiaron entre versiones; solo la estructura del grafo.

## Capacidades

- Generación de texto en modo decoder causal, con plantilla de chat incluida en el paquete LiteRT-LM.
- Razonamiento y matemáticas básicas: en pruebas del autor, 26 de 30 preguntas de GSM8K resueltas correctamente con decodificación greedy y hasta 2048 tokens.
- Generación de código y tareas de texto general, heredadas del modelo base SmolLM3-3B.
- Capacidad multilingüe heredada del modelo base (idiomas concretos no disponibles en la ficha).
- Inferencia on-device con delegación completa de operadores a GPU (1509 operadores delegados en Galaxy S26 y Mac Studio M4 Max) o ejecución en CPU.
- Ejecución en navegador mediante WebGPU con la demo oficial de LiteRT-LM.
- No se documenta soporte de tool calling, function calling, agentes multi-paso, visión ni audio en la información disponible.

## Casos de uso

- Asistente de texto embebido en aplicaciones Android: el fichero int4 de ~2,0 GB se integra mediante `com.google.ai.edge.litert:litert` y ofrece 24,4 tok/s de decodificación en un Galaxy S26 con GPU, suficiente para respuestas conversacionales en tiempo real sin conexión.
- Chat en el navegador sin backend: la demo WebGPU de LiteRT-LM carga `SmolLM3-3B.litertlm` (3,13 GB) y ejecuta el modelo localmente, útil para demos, documentación interactiva o entornos con requisitos de privacidad estrictos.
- Razonamiento matemático offline en dispositivos de borde: con 26/30 en GSM8K y 4096 tokens de contexto, puede resolver problemas aritméticos de varios pasos en un portátil Apple Silicon a 131,8 tok/s.
- Prototipado en Raspberry Pi 5 y placas similares: la ejecución en CPU con el fichero int8 permite desplegar generación de texto en hardware de bajo coste para automatización de tareas locales (resúmenes, clasificación, extracción de entidades).
- Procesamiento de documentos largos en local: la ventana de 4096 tokens y el fichero `SmolLM3-3B_q4_block32_ekv4096_long_prompt_fix.litertlm` corrigen el fallo de copia de números largos en prompts de 2.300 a 3.600 tokens, lo que permite resumir o extraer datos de informes de varias páginas en un PC con GPU consumer.
- Evaluación y benchmarking de runtimes on-device: el repositorio edge-compat publica métricas reproducibles (decode, prefill, TTFT) por dispositivo, útil para comparar LiteRT-LM frente a otros runtimes en el mismo hardware.
- Integración en pipelines de CI para validación de modelos cuantizados: los hashes SHA-256 y las pruebas de equivalencia bit a bit documentadas permiten verificar regresiones de cuantización antes de publicar artefactos.

## Benchmarks y rendimiento

Rendimiento medido en dispositivo (datos del autor, repositorio edge-compat):

| Dispositivo | Runtime | Modo | Decode (tok/s) | Prefill (tok/s) | TTFT | Operadores delegados |
|---|---|---|---|---|---|---|
| Galaxy S26 | LiteRT-LM prebuilt-adac974b | GPU (int4) | 24,4 | 382 | 2,72 s | 1509/1509 |
| Pixel 8a | LiteRT-LM 0.16.0 | GPU (int4) | 7,7 | 12 | 1,56 s | 1476/1476 |
| Mac Studio M4 Max | LiteRT-LM 0.17.1 | GPU (int4) | 131,8 | 1481 | 185 ms | 1509/1509 |
| Galaxy S26 | LiteRT-LM prebuilt-adac974b | GPU (int8) | 16,0 | 452 | 2,33 s | 1512/1512 |
| Mac Studio M4 Max | LiteRT-LM 0.17.1 | GPU (int8) | 106,0 | 1641 | 168 ms | 1512/1512 |
| Galaxy S26 | LiteRT-LM prebuilt-adac974b | CPU (int8) | 9,7 | 166 | 6,29 s | no aplica |

Calidad: 26 de 30 preguntas de GSM8K correctas con el fichero int4 (greedy, hasta 2048 tokens). Con activaciones fp16 por defecto en GPU Mac, el fichero int4 acierta 7 de 8 respuestas finales y falla un prompt largo; el fichero int8 acierta 7 de 8 y supera el prompt largo. En la prueba de copia de un número de 48 dígitos desde 9 prompts de 2.300 a 3.600 tokens, el fichero `long_prompt_fix` acertó 9 de 9 y el fichero original 0 de 9 (RTX 5080 Laptop, LiteRT-LM 0.21.0).

## Requisitos de hardware

- VRAM/almacenamiento para inferencia: ~2,0 GB para el fichero int4 y ~3,1 GB para el int8, más overhead de la caché KV de 4096 tokens.
- GPU recomendadas: cualquier GPU con soporte de delegación LiteRT; se han medido Galaxy S26 (GPU móvil), Pixel 8a, Mac Studio M4 Max y GeForce RTX 5080 Laptop.
- Cabe en GPU consumer: sí, en portátiles con GPU dedicada (RTX 5080 Laptop probado) y en Apple Silicon; en móviles de gama alta y media con GPU compatible.
- Opciones de despliegue: LiteRT-LM (runtime oficial), LiteRT en Android (`com.google.ai.edge.litert:litert`), WebGPU en navegador para la demo, y conversión desde PyTorch con `litert-torch`. No se documenta despliegue con vLLM, llama.cpp, Ollama ni TGI, ya que el formato `.litertlm` es específico de LiteRT-LM.
- Latencia y throughput: TTFT de 185 ms en Mac Studio M4 Max (int4, GPU) y 2,72 s en Galaxy S26 (int4, GPU); decodificación de 131,8 tok/s y 24,4 tok/s respectivamente.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato / despliegue | Notas |
|---|---|---|---|---|---|
| SmolLM3-3B (LiteRT-LM, este) | 3B | 4096 (caché KV) | Apache-2.0 | `.litertlm`, LiteRT-LM on-device | Cuantización int4/int8, métricas medidas en móvil y Apple Silicon |
| HuggingFaceTB/SmolLM3-3B | 3B | no disponible en esta ficha | Apache-2.0 | safetensors, PyTorch/transformers | Modelo base sin cuantizar; requiere runtime estándar, no on-device |
| SmolLM3-3B int8 LiteRT-LM | 3B | 4096 | Apache-2.0 | `.litertlm` (~3,1 GB) | Misma familia, mayor precisión y tamaño; 106 tok/s en M4 Max |

No se dispone de datos de benchmarks comparativos frente a otros modelos de 3B en la información proporcionada.

## Limitaciones y advertencias

- Problema conocido en `SmolLM3-3B_q4_block32_ekv4096.litertlm`: en GPU con ajustes por defecto puede copiar mal números largos o entrar en repetición cuando el prompt supera ~2.048 tokens (incluyendo system prompt y turnos previos), sin lanzar error. Se recomienda usar `SmolLM3-3B_q4_block32_ekv4096_long_prompt_fix.litertlm`, con los mismos pesos, tokenizador y plantilla de chat.
- `SmolLM3-3B.litertlm` (int8) no fue probado para ese problema concreto según la model card.
- El fichero int4 con activaciones fp16 por defecto en GPU Mac falla un prompt largo en las pruebas del autor; el int8 lo supera.
- Las métricas de Raspberry Pi 5 y Pixel 8a se midieron sobre ficheros anteriores y no se volvieron a medir tras la reescritura del grafo GPU.
- La caché KV está fijada en 4096 tokens en los ficheros publicados; prompts más largos quedan fuera de la ventana configurada.
- Riesgo de alucinación y sesgos heredados del modelo base SmolLM3-3B; no se documentan evaluaciones de sesgo en esta ficha.
- Licencia Apache-2.0: permite uso comercial con atribución y sin restricciones copyleft, pero conviene revisar las condiciones del modelo base.
- El formato `.litertlm` es específico de LiteRT-LM; no es directamente portable a vLLM, llama.cpp u otros runtimes sin reconversión.
- El repositorio ocupa 35,8 GB por incluir múltiples variantes y artefactos; el despliegue real solo necesita uno de los ficheros.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/litert-community/SmolLM3-3B
- Modelo base: https://huggingface.co/HuggingFaceTB/SmolLM3-3B
- Runtime LiteRT-LM: https://github.com/google-ai-edge/litert-lm
- Demo web (WebGPU): https://google-ai-edge.github.io/LiteRT-LM/web_demos/chat/index.html?model=litert-community/SmolLM3-3B
- Ficha de rendimiento edge-compat (smollm3-3b): https://github.com/john-rocky/edge-compat/blob/main/cards/smollm3-3b/CARD.md
- Ficha de rendimiento edge-compat (smollm3-3b-int8): https://github.com/john-rocky/edge-compat/blob/main/cards/smollm3-3b-int8/CARD.md
- Benchmark LiteRT en Android: https://github.com/john-rocky/apple-silicon-llm-bench/blob/main/results/android/tinyhybridnet-three-runtimes.md
