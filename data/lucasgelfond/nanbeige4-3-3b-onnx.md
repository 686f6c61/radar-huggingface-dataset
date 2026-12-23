# lucasgelfond/Nanbeige4.3-3B-ONNX

## Resumen

Nanbeige4.3-3B-ONNX es una exportación no oficial a ONNX del modelo Nanbeige4.3-3B, preparada por el usuario lucasgelfond para ejecutarse en navegador mediante Transformers.js y WebGPU (onnxruntime-web). El modelo base, desarrollado por Nanbeige, es un transformer de 3.000 millones de parámetros con una arquitectura poco convencional: 22 capas físicas de decoder que se ejecutan en dos bucles (44 capas lógicas), reutilizando los mismos pesos en cada pasada.

La exportación aplica cuantización Q4F16 (pesos lineales en INT4 con bloque de 32, activaciones en FP16) y cuantiza también los embeddings con `GatherBlockQuantized`, reduciendo el repositorio a 2,21 GiB. Además, el grafo ONNX usa una dimensión simbólica para la caché KV, de modo que el mismo archivo sirve con cachés FP16, Q8 o Q4, y limita la caché RoPE a 32.768 tokens con `rope_theta = 120.000.000`.

Su relevancia radica en que permite ejecutar un modelo de 3B con modo de razonamiento híbrido directamente en el navegador sobre WebGPU, sin servidor ni GPU dedicada, con un tamaño que evita los límites de `maxBufferSize` de adaptadores WebGPU estrictos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder con pesos compartidos entre bucles (22 capas físicas, 44 lógicas, `num_loops: 2`) |
| Parametros totales | 3B (según nombre del modelo base; no se detalla desglose) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 32.768 tokens (caché RoPE limitada a 32.768 en esta exportación) |
| Tipos de cuantizacion | Q4F16 (INT4 bloque 32 en pesos lineales, embeddings y lm_head; FP16 en activaciones); caché KV configurable en FP16, Q8 o Q4 |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (con datos externos fragmentados en dos archivos `< 1,8 GB`); tokenizer en `tokenizer.json` y `tokenizer.model` |

## Arquitectura y entrenamiento

El modelo base Nanbeige4.3-3B emplea un decoder transformer con una innovación estructural: 22 capas físicas que se recorren dos veces (`num_loops: 2`, `skip_loop_final_norm: false`), lo que equivale a 44 capas lógicas con la normalización final aplicada tras cada bucle. Los pesos se comparten entre bucles, de modo que el modelo mantiene el coste de memoria de 22 capas pero la profundidad efectiva de 44. La exportación ONNX desenrolla los 44 pasos lógicos en el grafo reutilizando los mismos tensores inicializadores, de forma que los pesos Q4 se almacenan una sola vez.

La cuantización es RTN simétrico ingenuo en Q4 con bloque de 32, aplicado a pesos lineales, `embed_tokens` y `lm_head`. El autor reconoce que no hay calibración ni precisión superior en `lm_head`, y lo señala como mejora futura. El tokenizer tiene un vocabulario de 166.144 entradas con dimensión de embedding de 3.072. No se dispone de información sobre el dataset de entrenamiento, el número de tokens vistos ni si hubo RLHF o DPO.

## Capacidades

- Generación de texto conversacional en modo chat.
- Modo de razonamiento híbrido ("thinking mode"): el chat template admite `enable_thinking: false` para respuestas rápidas sin razonamiento explícito, que emite un prefijo vacío con etiquetas think.
- Generación de código (verificado en el benchmark de smoke con una función Fibonacci en Python).
- Ejecución en navegador mediante Transformers.js sobre WebGPU, con soporte de cuantización de caché KV (FP16, Q8, Q4).
- Compatibilidad con el pipeline `text-generation` de Transformers.js.
- Capacidades multilingües: no disponible (los idiomas no están declarados en la ficha).
- Tool calling, agentes y visión: no disponible en la información proporcionada.

## Casos de uso

- **Asistente conversacional embebido en una web**: el modelo se carga con `pipeline('text-generation', ..., { device: 'webgpu', dtype: 'q4f16' })` y atiende conversaciones multi-turno en el navegador del usuario, sin enviar datos a un servidor. El tamaño de 2,21 GiB y la caché KV cuantizable a Q4 (46,75 KiB/token) lo hacen viable en equipos con GPU integrada moderna.
- **Autocompletado de código en un editor web**: con el modo no-thinking (`enable_thinking: false`) se obtienen respuestas rápidas para sugerencias de código; el smoke test sobre una función Fibonacci muestra salidas coherentes con decodificación a ~21 tok/s en Apple M5.
- **Prototipado de aplicaciones de IA en el cliente**: desarrolladores que quieren validar flujos de chat o razonamiento sin infraestructura de servidor pueden usar la rama `main` (config compatible con `model_type: "llama"` y 44 capas) directamente con Transformers.js estándar.
- **Pruebas de soporte nativo de arquitectura nanbeige**: la rama `native-config` conserva `model_type: "nanbeige"`, `num_hidden_layers: 22` y `num_loops: 2`, y sirve como repro mínimo para implementar soporte nativo de esta arquitectura en Transformers.js.
- **Evaluación de cuantización de caché KV en WebGPU**: el grafo con dimensión simbólica `kv_head_dim` permite comparar FP16 (128), Q8 (66) y Q4 (34) en el mismo archivo, útil para investigar el equilibrio entre memoria y calidad en inferencia en navegador.
- **Demos educativas de LLM en el navegador**: el modelo cabe en 2,21 GiB con datos externos fragmentados por debajo de 1,8 GB, lo que facilita distribuirlo en entornos docentes o demos públicas sin backend.

## Benchmarks y rendimiento

El autor publica un smoke benchmark en Apple M5 con Chrome WebGPU (`metal-3`, `shader-f16: true`), con `@huggingface/transformers@4.3.1` y `onnxruntime-web@1.31.0-dev`, sobre el prompt `"def fibonacci(n):\n    if n <= 1:\n        return n\n"`:

| `kvCacheQuantizationBits` | `present.0.key.dims` | KV bytes/token (44 capas) | Prefill (20 tok) | Decode (10 tok) | Salida |
|---:|---|---:|---:|---:|---|
| 0 (FP16) | `[1, 8, seq, 128]` | 176,00 KiB/tok | 627 ms | 11,03 tok/s (907 ms) | `"   return fibonacci(n-1) +"` |
| 8 (Q8 block) | `[1, 8, seq, 66]` | 90,75 KiB/tok (1,94× menor) | 604 ms | 20,83 tok/s (480 ms) | `"   return fibonacci(n - 1)"` |
| 4 (Q4 TurboQuant) | `[1, 8, seq, 34]` | 46,75 KiB/tok (3,76× menor) | 520 ms | 21,28 tok/s (470 ms) | `"   return fibonacci(n-1) +"` |

El propio autor advierte de que es un smoke benchmark de 10 tokens de decodificación sobre 20 de prompt y puede incluir ruido de warmup de shaders y de readback.

También se publica una comparación de paridad entre ORT en CPU y la referencia PyTorch FP32:

| Fase | Cosine | Max abs | Top-5 PyTorch | Top-5 ORT |
|---|---:|---:|---|---|
| Prefill último token | 0,941646 | 11,8334 | [165999, 143984, 118645, 36083, 50898] | [108487, 118645, 50898, 137213, 102259] |
| Decode paso 1 | 0,984259 | 3,9160 | [152361, 152363, 152369, 152388, 152382] | [152363, 152361, 152388, 152382, 152369] |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- **VRAM/almacenamiento**: el repositorio ocupa 2,21 GiB; los datos externos se fragmentan en dos archivos de 1.697,5 MiB y 547,6 MiB para respetar límites de tamaño.
- **Memoria de caché KV**: 176,00 KiB/token en FP16, 90,75 KiB/token en Q8 y 46,75 KiB/token en Q4 para 44 capas; a 32.768 tokens de contexto, la caché FP16 rondaría 5,5 GiB, mientras que Q4 se quedaría en ~1,5 GiB.
- **GPU verificada**: Apple M5 con Chrome WebGPU (`metal-3`, `shader-f16: true`).
- **Otras GPU**: no disponible; no se han publicado pruebas en A100, H100, RTX 4090 ni otras.
- **GPU de consumo**: el tamaño de 2,21 GiB permite teóricamente cargarlo en GPU integradas y de consumo con WebGPU, pero no hay datos publicados de compatibilidad fuera del M5.
- **Despliegue**: Transformers.js (`@huggingface/transformers`) sobre `onnxruntime-web` con `device: 'webgpu'` y `dtype: 'q4f16'`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- **Latencia y throughput**: en el smoke benchmark del M5, prefill de 20 tokens entre 520 y 627 ms y decode de 10 tokens entre 11,03 y 21,28 tok/s según la cuantización de la caché KV.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Nanbeige4.3-3B-ONNX (esta ficha) | 3B (22 capas físicas / 44 lógicas) | 32.768 tokens (RoPE capado en esta exportación) | Apache 2.0 | Hugging Face, ONNX para Transformers.js/WebGPU | Exportación no oficial cuantizada Q4F16 |
| Nanbeige/Nanbeige4.3-3B (base) | 3B | No disponible | Apache 2.0 (según la exportación) | Hugging Face | Modelo original en PyTorch; sin datos de benchmarks en la información disponible |
| Alternativas de 3B en navegador | No disponible | No disponible | No disponible | No disponible | No se dispone de datos comparativos en la información proporcionada |

No se dispone de información suficiente para comparar rendimiento con otros modelos de la misma categoría; los únicos datos numéricos son los del smoke benchmark y la paridad ORT/PyTorch del propio autor.

## Limitaciones y advertencias

- **Cuantización sin calibrar**: los pesos lineales, `embed_tokens` y `lm_head` usan RTN simétrico Q4 con bloque de 32 sin calibración; el autor lo señala explícitamente como mejora pendiente. La paridad con PyTorch FP32 muestra un cosine de 0,941646 en prefill y 11,83 de error máximo absoluto, lo que indica degradación apreciable en la primera fase.
- **Exportación no oficial**: no está mantenida por Nanbeige; el autor es lucasgelfond y el modelo tiene 200 descargas y 0 likes en el momento de la ficha.
- **Dependencia de versiones experimentales**: la verificación WebGPU usa `onnxruntime-web@1.31.0-dev` con un parche local para reenviar `kvCacheQuantizationBits` (PR microsoft/onnxruntime#34722); sin ese parche, la cuantización de caché KV no está disponible de serie.
- **Caché KV Q8/Q4 requiere inicialización manual**: en Transformers.js hay que pasar una `DynamicCache` vacía con forma `[1, 8, 0, 66]` (Q8) o `[1, 8, 0, 34]` (Q4).
- **Contexto efectivo limitado**: la caché RoPE está capada a 32.768 tokens en esta exportación, aunque el modelo base podría soportar más.
- **Idiomas no declarados**: no hay información sobre cobertura multilingüe; no se recomienda asumir buen rendimiento fuera de los idiomas del modelo base.
- **Riesgo de alucinación**: no hay evaluación publicada de fidelidad ni de tasas de alucinación; el modelo es de 3B con cuantización Q4, lo que aumenta el riesgo en tareas de razonamiento complejo.
- **Licencia**: Apache 2.0 permite uso comercial, pero conviene verificar la licencia del modelo base Nanbeige4.3-3B antes de producción.
- **Sin benchmarks estándar**: no hay resultados de MMLU, HumanEval ni GSM8K, por lo que no se puede evaluar su calidad frente a alternativas de 3B.

## Enlaces

- Hugging Face: https://huggingface.co/lucasgelfond/Nanbeige4.3-3B-ONNX
- Modelo base: https://huggingface.co/Nanbeige/Nanbeige4.3-3B
- PR de onnxruntime para `kvCacheQuantizationBits`: https://github.com/microsoft/onnxruntime/pull/34722
