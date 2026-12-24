# litert-community/RWKV-7-World-0.1B-LiteRT

## Resumen

RWKV-7 World 0.1B LiteRT es una conversión del modelo base BlinkDL/rwkv-7-world (arquitectura RWKV-x070-World-0.1B-v2.8) a un grafo TFLite/LiteRT de un solo paso por token, pensada para ejecución completamente en GPU de dispositivos Android. Lo publica la comunidad litert-community con licencia Apache 2.0 y un tamaño de repositorio de 0,4 GB, con pesos en fp16 de 282 MB más una tabla de embeddings de 100 MB residente en el host.

El modelo resuelve un problema concreto de despliegue en el borde: al ser un RNN en lugar de un transformer, mantiene un estado recurrente de tamaño fijo (sin caché KV que crezca ni formas dinámicas), de modo que todo el forward pass cabe en un único grafo estático que el delegado GPU de LiteRT `CompiledModel` puede ejecutar sin retorno a CPU. Con 12 capas, dimensión 768, 12 cabezas y vocabulario de 65536 tokens, es un modelo pequeño (0,1B de parámetros) orientado a generación de texto en dispositivo.

Es relevante ahora porque demuestra, con mediciones publicadas, que un LM autorregresivo completo puede residir en GPU en hardware móvil: 1863 de 1863 nodos en GPU en un Pixel 8a, 15,1 ms p50 en WebGPU sobre Chromium 151 en un M4 Max y una ventaja de 1,70x del NPU Hexagon frente a la GPU en Snapdragon (5,37 ms frente a 9,11 ms).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RWKV-7 (RNN lineal, RWKV-x070-World-0.1B-v2.8): 12 capas, d=768, 12 cabezas, vocabulario 65536 |
| Parametros totales | 0,1B (aproximado; el repo ocupa 0,4 GB con fp16) |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible (estado recurrente de tamaño fijo; no depende de la longitud) |
| Tipos de cuantizacion | fp16 en el grafo TFLite y en la tabla de embeddings del host |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | TFLite (`rwkv7_step_fp16.tflite`, 282 MB), tabla de embeddings binaria fp16 little-endian (`rwkv7_emb_fp16.bin`, 100 MB), vocabulario de texto (`rwkv_vocab_v20230424.txt`, 1,1 MB) |

## Arquitectura y entrenamiento

El modelo es un RWKV-7, una red neuronal recurrente de estado lineal (una evolución de las arquitecturas RWKV con recurrencia wkv). En generación consume un token por paso y arrastra un estado recurrente pequeño y fijo, en lugar de una caché KV que crece con el contexto. El grafo exportado corresponde a un único paso por token con cuatro entradas y salidas de estado: `x_emb` `[1, 768]` (fila de embedding del token actual, resuelta en el host), `att_shift` `[12, 768]` y `ffn_shift` `[12, 768]` (estado de token-shift por capa), `wkv` `[144, 64, 64]` (estado wkv por capa y cabeza, 12x12 cabezas) y `logits` `[1, 65536]`. El prefill se implementa ejecutando el mismo bucle sobre los tokens del prompt y el tokenizador es el trie greedy longest-match de RWKV World.

La conversión a GPU se hizo mediante reescrituras exactas del grafo, sin aproximaciones: la recurrencia wkv7 en T=1 se traduce a operaciones matmul/elementwise 4D; `GroupNorm(heads)` se sustituye por media y varianza por cabeza; `F.normalize` se convierte en `x * rsqrt(sum(x²) + eps)`; `softplus` se reescribe sin ramas como `relu(z) + log1p(exp(-|z|))`, porque el lowering estándar emite GREATER+SELECT, rechazado por el delegado GPU; y la búsqueda de embedding se traslada al host porque GATHER no es compatible con GPU. La verificación reportada indica correlación 1.0000000 entre el modo paso a paso y el modo GPT paralelo, correlación 1.0000000 frente a PyTorch fp32 en escritorio, y 28 de 30 tokens idénticos en una generación greedy en dispositivo comparada con fp32 de escritorio (las dos divergencias tienen una diferencia de logit ≤ 0,04). No hay información proporcionada sobre datos de entrenamiento, número de tokens, composición del dataset ni fases de RLHF/DPO.

## Capacidades

- Generación de texto autorregresiva token a token con estado recurrente fijo (adecuada para secuencias largas sin crecimiento de memoria).
- Ejecución íntegra del forward pass en el delegado GPU de LiteRT `CompiledModel` en Android, sin retorno a CPU para ninguna operación.
- Despliegue también en navegador vía LiteRT.js con backend WebGPU.
- Tokenización con el vocabulario RWKV World (65.536 tokens).
- No se documentan en la información disponible capacidades de tool calling, function calling, razonamiento multi-paso, agentes, visión, audio ni modo de razonamiento con etiquetas think.
- Capacidades multilingües: no disponibles (el campo de idiomas y el nombre "World" sugieren cobertura multilingüe, pero no hay datos que lo confirmen).

## Casos de uso

- Autocompletado y sugerencias de texto en aplicaciones Android sin conexión: el modelo ocupa 380 MB entre grafo fp16 y tabla de embeddings, y el forward por token se ejecuta en GPU en un móvil de gama media-alta, por lo que puede ofrecer sugerencias locales sin backend y sin coste de red.
- Chat de asistencia básica en el dispositivo con estado recurrente: al no necesitar caché KV creciente, la memoria se mantiene constante durante conversaciones largas, lo que simplifica la integración en aplicaciones móviles con restricciones de memoria.
- Generación de texto en navegador mediante LiteRT.js y WebGPU: se ha medido 15,1 ms p50 por token en Chromium 151 sobre un M4 Max, adecuado para demos y herramientas de escritura en web sin envío de datos a servidores.
- Prototipado de pipelines de inferencia en TFLite/LiteRT: la API de paso por token (Kotlin y Python) sirve como referencia para validar grafos estáticos con estado en delegados GPU y NPU en dispositivos reales.
- Aplicaciones de privacidad y texto sensible: al ejecutarse entero en el dispositivo (Android, sin tráfico de red), permite procesar texto que no puede salir del terminal, como notas personales o formularios locales.
- Benchmarking de hardware móvil: el modelo funciona como carga de trabajo reproducible para comparar delegados GPU y NPU (por ejemplo, la medición de 1,70x del NPU Hexagon frente a la GPU en Snapdragon, 5,37 ms frente a 9,11 ms) antes de comprometerse con una arquitectura de despliegue.
- Preferencia por CPU en terminales de gama media: los datos del autor indican que, con el delegado clásico, la CPU con XNNPACK a 4 hilos es la opción más rápida, un caso de uso válido para aplicaciones que deben funcionar en un rango amplio de dispositivos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad del modelo (MMLU, HumanEval, GSM8K) en la información disponible. Los únicos datos son de rendimiento de ejecución:

| Medición | Plataforma | Resultado |
|---|---|---|
| Latencia por token (WebGPU, LiteRT.js 2.5.3) | Chromium 151 sobre M4 Max | 15,1 ms p50 (salida idéntica a CPU, 2026-08-11) |
| Cobertura de grafo en GPU (LiteRT `CompiledModel`) | Pixel 8a (Tensor G3, Android 16) | 1863 de 1863 nodos, 1 partición, fp16 |
| Cobertura de grafo en GPU (TFLite `benchmark_model`, GpuDelegateV2/OpenCL) | Pixel 8a | 113 de 1863 nodos (el resto en CPU) |
| NPU Hexagon frente a GPU | Snapdragon | 5,37 ms frente a 9,11 ms (1,70x más rápido el NPU) |
| Paridad numérica modo secuencial frente a modo paralelo GPT | Escritorio | correlación 1,0000000 |
| Paridad frente a PyTorch fp32 | Escritorio (CompiledModel fp16) | correlación 1,0000000 |
| Generación greedy de 30 tokens en dispositivo frente a escritorio fp32 | Pixel 8a | 28 de 30 tokens idénticos; divergencias con hueco de logit ≤ 0,04 |

## Requisitos de hardware

- VRAM/memoria: grafo fp16 de 282 MB más tabla de embeddings del host de 100 MB (unos 380 MB en total), más el estado recurrente (`att_shift` y `ffn_shift` de 12x768 y `wkv` de 144x64x64 por capa in/out).
- GPU móviles: verificado con cobertura total del grafo en Pixel 8a (Tensor G3, Android 16) con LiteRT `CompiledModel`; con el delegado clásico `TfLiteGpuDelegateV2` (OpenCL) solo se ejecutan 113 de 1863 nodos en GPU y la CPU resulta más rápida en ese terminal.
- NPU: en Snapdragon (Hexagon) el NPU es 1,70x más rápido que la GPU (5,37 ms frente a 9,11 ms).
- Escritorio y navegador: LiteRT.js 2.5.3 con WebGPU sobre Chromium 151 en un M4 Max, 15,1 ms p50 por token.
- GPUs de servidor: no disponible (no hay datos para A100, H100 ni RTX 4090; el artefacto está pensado para `CompiledModel` de LiteRT).
- Opciones de despliegue: LiteRT `CompiledModel` (accelerator GPU) en Kotlin para Android, API Python `ai_edge_litert.compiled_model.CompiledModel`, LiteRT.js en navegador con WebGPU, y TFLite `benchmark_model` para medición. No hay artefactos GGUF, ni instrucciones para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: 15,1 ms p50 por token en WebGPU sobre M4 Max; 5,37 ms por token en NPU Hexagon y 9,11 ms en GPU en Snapdragon; el resto de cifras no están disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| RWKV-7 World 0.1B LiteRT (este) | 0,1B | no disponible (estado recurrente fijo) | 15,1 ms/token WebGPU en M4 Max; NPU 5,37 ms en Snapdragon | Apache 2.0 | Hugging Face, formato LiteRT/TFLite |
| BlinkDL/rwkv-7-world (modelo base) | 0,1B en la variante v2.8 | no disponible | no disponible en la información proporcionada | Apache 2.0 | Hugging Face, pesos PyTorch |
| Otras conversiones LiteRT de la comunidad litert-community | 0,1B (comparables por etiqueta de la colección) | no disponible | no disponible | Apache 2.0 | Hugging Face, formato LiteRT/TFLite |

No se dispone en la información proporcionada de comparativas con modelos de la misma categoría en benchmarks de calidad (calidad de texto, razonamiento o código), por lo que la comparación se limita a parámetros, licencia y formato de despliegue.

## Limitaciones y advertencias

- Riesgo de alucinación: es un modelo base de 0,1B de parámetros sin ajuste documentado de instrucciones (no hay información sobre RLHF/DPO), por lo que su utilidad realista es de generación y completado, no de razonamiento fiable.
- Sesgos: no hay documentación sobre datos de entrenamiento ni evaluaciones de sesgo en la información disponible.
- Idiomas: no disponibles; la etiqueta "World" del vocabulario sugiere cobertura multilingüe, pero no se confirma en la información proporcionada.
- La ruta de GPU en Android depende del runtime: con el delegado clásico `TfLiteGpuDelegateV2` (OpenCL) solo 113 de 1863 nodos se ejecutan en GPU y la CPU con XNNPACK a 4 hilos puede ser más rápida en terminales de gama media. La cobertura total de GPU requiere LiteRT `CompiledModel`.
- La búsqueda de embeddings se realiza en el host y el estado (`att_shift`, `ffn_shift`, `wkv`) se lee y escribe en cada paso, por lo que el coste por token incluye copias host-dispositivo; no hay datos de latencia para secuencias cortas ni de prefill extenso.
- Las cifras de latencia corresponden a mediciones del autor en dispositivos y runtimes concretos (Pixel 8a con Android 16, Chromium 151 en M4 Max, LiteRT.js 2.5.3), no a pruebas de producción generalizables.
- Licencia Apache 2.0: permisiva para uso comercial, pero conviene revisar la model card del modelo base BlinkDL/rwkv-7-world antes de redistribuir.
- El tag de etiquetas no documenta soporte de tool calling, agentes ni visión; no asumir esas capacidades.
- Precisión numérica: en fp16 hay divergencias frente a fp32 (28 de 30 tokens idénticos en la prueba del autor), lo que puede afectar a tareas sensibles a la precisión en generaciones largas.

## Enlaces

- Hugging Face: https://huggingface.co/litert-community/RWKV-7-World-0.1B-LiteRT
- Modelo base: https://huggingface.co/BlinkDL/rwkv-7-world
- Repositorio de referencia RWKV-LM: https://github.com/BlinkDL/RWKV-LM
- Ficha de medición edge-compat: https://github.com/john-rocky/edge-compat/blob/main/cards/rwkv-7-world-0.1b/CARD.md
- Herramienta de medición TFLite/LiteRT `benchmark_model`: https://ai.google.dev/edge/litert/models/measurement
