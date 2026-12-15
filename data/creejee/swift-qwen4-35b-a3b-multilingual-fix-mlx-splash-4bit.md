# CreeJee/Swift-Qwen4-35B-A3B-Multilingual-Fix-MLX-Splash-4bit

## Resumen

Swift-Qwen4-35B-A3B-Multilingual-Fix-MLX-Splash-4bit es una reconstrucción híbrida en formato MLX del modelo Qwen4-35B-A3B, publicada por el usuario CreeJee. Se trata de un modelo de mezcla de expertos (MoE) con 35.000 millones de parámetros totales y 3.000 millones activos, cuantizado en 4 bits para los expertos enrutados y en 8 bits para el tronco, con soporte nativo de visión y decodificación especulativa (MTP). La versión 2.0 se reconstruye desde cero sobre `mlx-community/Qwen4-35B-A3B-oQ4e-mtp` y aplica dos LoRA de corrección multilingüe (Baguvics y LPFchan v3.2) fusionadas quirúrgicamente en BF16 antes de la cuantización final.

El modelo está orientado a ejecución local en hardware Apple Silicon mediante el runtime oMLX y la extensión Splash, con un tamaño en disco de aproximadamente 33 GiB y una huella residente de unos 20,9 GiB cuando se activa el offload a SSD. Su relevancia radica en resolver problemas de deriva de cuantización y fugas de caracteres CJK que afectaban a builds anteriores de 4 bits, manteniendo el comportamiento de razonamiento conciso de la familia Swift.

La ficha se basa exclusivamente en la información pública del repositorio de Hugging Face; los datos no presentes se indican como no disponibles.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | MoE híbrida con Gated DeltaNet, atención, hyper-connections y MTP nativo (familia Qwen4) |
| Parámetros totales | 35B (según nombre del modelo; recuento no verificado) |
| Parámetros activos | 3B (según nombre del modelo; recuento no verificado) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | 4 bits en expertos MoE enrutados; 8 bits en tronco, embeddings, shared expert, sparse indexer, hyper-connections y MTP (group_size=64, affine, escalas/biases en bfloat16) |
| Idiomas soportados | no disponible (etiquetas: korean, multilingual-fix) |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX safetensors (7 shards, ~33 GiB) |

## Arquitectura y entrenamiento

El modelo es una mezcla de expertos de la familia Qwen4 con 35B parámetros totales y 3B activos, que combina capas de atención clásica con capas Gated DeltaNet (atención lineal recurrente), hyper-connections y un módulo MTP (multi-token prediction) para decodificación especulativa. Incluye además una torre de visión, lo que habilita el pipeline `image-text-to-text`. La cuantización es mixta: los expertos enrutados se almacenan en 4 bits mientras que el tronco y componentes críticos se mantienen en 8 bits para reducir la deriva numérica en el estado recurrente de Gated DeltaNet.

El entrenamiento original del modelo base Qwen4-35B-A3B no se detalla en la información disponible. Sobre ese base se aplican dos LoRA de corrección multilingüe: `Baguvics/Qwen4-35B-A3B-langleak-fix-LoRA` (rango 16, alpha 16, escala 1.0) sobre 190 proyecciones del tronco, y `LPFchan/Qwen4-35B-A3B-Multilingual-Fix-LoRA` v3.2 (rango 37, alpha 37, escala 0.80) sobre `lm_head`. Ambas se fusionan en float32 partiendo de pesos BF16 puros y se cuantizan a 8 bits en una sola pasada. El autor reporta métricas de fidelidad de fusión: coseno medio de pesos de 0,999946 (mínimo 0,999883) en los 190 módulos del tronco, y coseno medio por fila de 0,998790 en `lm_head` sobre 223.789 filas activas del vocabulario.

## Capacidades

- Generación de texto y razonamiento en modo conciso (herencia de la familia Swift).
- Razonamiento matemático y demostraciones formales (benchmark de prueba matemática en coreano con 0 caracteres Han tras la corrección).
- Generación de código y tareas de programación de sistemas (prueba con anillo SPSC en asyncio).
- Procesamiento de imagen y texto (pipeline `image-text-to-text`, torre de visión nativa).
- Decodificación especulativa mediante MTP nativo.
- Corrección multilingüe orientada a coreano y reducción de fugas CJK.
- Compatibilidad con runtime oMLX y extensión Splash.
- Soporte de tool calling y agentes: no disponible en la información proporcionada.
- Idiomas soportados formalmente: no disponible.

## Casos de uso

- Ejecución local en Apple Silicon: el modelo está empaquetado en formato MLX y verificado con oMLX 0.8.6rc1 y Splash 1.7.6, lo que permite inferencia en equipos con memoria unificada de 64 GB (probado en M5 Max) con offload a SSD para reducir la huella residente a ~20,9 GiB.
- Razonamiento matemático en coreano: el benchmark incluido muestra una demostración matemática completada en 3.304 tokens a 290 tok/s con cero caracteres Han, lo que lo hace adecuado para asistentes técnicos en coreano que requieran rigor formal.
- Análisis de sistemas distribuidos: la prueba de 2PL frente a OCC produjo una respuesta 2,4 veces más corta en razonamiento que la línea base de 4 bits y sin fugas CJK, útil para asistentes de arquitectura de bases de datos.
- Programación de bajo nivel: la prueba de anillo SPSC en asyncio con 8.192 tokens de presupuesto demuestra capacidad de generar código concurrente de sistemas, aunque el resultado quedó limitado por longitud en la prueba reportada.
- Asistente multimodal: al soportar `image-text-to-text` con torre de visión nativa, puede emplearse en tareas de descripción de imágenes, extracción de información de capturas o documentos escaneados.
- Despliegue con decodificación especulativa: el módulo MTP nativo permite acelerar la generación en entornos oMLX sin necesidad de un modelo draft separado.
- Corrección de sesgos lingüísticos en pipelines existentes: al ser un rebuild con LoRA multilingüe fusionadas, puede sustituir builds anteriores de 4 bits que presentaban fugas de caracteres CJK en salidas en coreano.

## Benchmarks y rendimiento

El autor reporta comparativas en Apple M5 Max 64 GB con oMLX 0.8.6rc1, Splash 1.7.6 y DFlash2, bajo muestreo anti-bucle (temperature=0.75, top_p=0.90, top_k=20, repetition_penalty=1.05, presence_penalty=0.7):

| Prueba | 4-bit tronco + 8-bit lm_head (Track A) | v2.0 oQ4e híbrido (Track B, este repo) |
|---|---|---|
| Demostración matemática en coreano (seed=42, max 4096) | stop, 1.899 tok, 308,94 tok/s, 0 Han | stop, 3.304 tok, 290,11 tok/s, 0 Han |
| 2PL distribuido vs OCC (seed=43) | stop, 5.262 tok, 129,61 tok/s, 4 Han (fuga "대기行列 길이") | stop, 2.998 tok (2,4x más corto en razonamiento), 129,07 tok/s, 0 Han |
| Anillo SPSC en asyncio (seed=44, max 8192) | length, 8.192 tok, think=32.464 chars, content=0 (stall rep=3) | length, 8.192 tok, think=28.007 chars, content truncado en la fuente |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- Tamaño en disco: ~33,0 GiB (7 shards en safetensors MLX).
- Huella residente con offload a SSD activado: ~20,9 GiB.
- Hardware verificado: Apple M5 Max con 64 GB de memoria unificada.
- GPU NVIDIA (A100, H100, RTX 4090): no aplica directamente, el formato es MLX y el runtime es oMLX/Splash; no disponible para CUDA.
- Opciones de despliegue: oMLX 0.8.6rc1 con Splash 1.7.6 y DFlash2; vLLM, llama.cpp, Ollama y TGI no están soportados por el formato MLX.
- Throughput medido: 290,11 tok/s en demostración matemática; 129,07 tok/s en tarea de razonamiento distribuido.
- Variantes alternativas del mismo autor: oQ6e-mtp (~45,4 GiB en disco, ~28,7 GiB residente) y oQ8e-mtp (~57,8 GiB en disco, ~36,3 GiB residente).

## Comparativa con modelos similares

| Modelo | Parámetros | Cuantización | Almacenamiento | Residente | Licencia |
|---|---|---|---|---|---|
| Este repo (oQ4e-mtp) | 35B totales / 3B activos | 4-bit expertos, 8-bit tronco | ~33,0 GiB | ~20,9 GiB | Apache 2.0 |
| Swift-Qwen4-35B-A3B-Multilingual-Fix-MLX-Splash-oQ6e-mtp | 35B totales / 3B activos | 6-bit expertos, 8-bit tronco | ~45,4 GiB | ~28,7 GiB | Apache 2.0 |
| Swift-Qwen4-35B-A3B-Multilingual-Fix-MLX-Splash-oQ8e-mtp | 35B totales / 3B activos | 8-bit expertos, 8-bit tronco | ~57,8 GiB | ~36,3 GiB | Apache 2.0 |
| ukisai/Swift-Qwen4-35B-A3B-MLX-4bit (línea base) | 35B totales / 3B activos | 4-bit tronco completo | no disponible | no disponible | no disponible |

La comparativa con modelos de otros ecosistemas (Llama, Mistral, DeepSeek) no está disponible en la información proporcionada.

## Limitaciones y advertencias

- El recuento de parámetros de 35B/3B proviene del nombre del modelo y no está verificado; no se debe inferir VRAM a partir de él.
- En la prueba de anillo SPSC en asyncio, el modelo agotó el presupuesto de 8.192 tokens y el contenido quedó truncado en la fuente, lo que indica riesgo de bucles o respuestas incompletas en tareas de razonamiento prolongado.
- El modelo está empaquetado exclusivamente en formato MLX; no es desplegable en GPUs NVIDIA ni en runtimes CUDA estándar.
- Los idiomas soportados no están declarados formalmente; las etiquetas sugieren foco en coreano y corrección multilingüe, pero no hay lista oficial.
- La licencia Apache 2.0 permite uso comercial, pero los modelos base y LoRA de origen deben verificarse individualmente por si imponen restricciones adicionales (no disponible en la información).
- La cuantización mixta 4/8 bits introduce deriva numérica residual, aunque el autor reporta métricas de fidelidad de fusión superiores a 0,999 en coseno de pesos.
- No hay datos publicados de sesgos, tasas de alucinación ni evaluaciones de seguridad.
- El modelo requiere el runtime oMLX y la extensión Splash para funcionar según lo verificado; otros runtimes MLX no han sido probados en la información disponible.

## Enlaces

- Repositorio principal: https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-Multilingual-Fix-MLX-Splash-4bit
- Variante oQ6e-mtp: https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-Multilingual-Fix-MLX-Splash-oQ6e-mtp
- Variante oQ8e-mtp: https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-Multilingual-Fix-MLX-Splash-oQ8e-mtp
- Modelo base MLX: https://huggingface.co/mlx-community/Qwen4-35B-A3B-oQ4e-mtp
- Modelo base Swift: https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B
- LoRA tronco multilingüe: https://huggingface.co/Baguvics/Qwen4-35B-A3B-langleak-fix-LoRA
- LoRA lm_head multilingüe: https://huggingface.co/LPFchan/Qwen4-35B-A3B-Multilingual-Fix-LoRA
