# CreeJee/Swift-Qwen4-35B-A3B-Multilingual-Fix-MLX-Splash-oQ6e-mtp

## Resumen

Swift-Qwen4-35B-A3B-Multilingual-Fix-MLX-Splash-oQ6e-mtp es una fusión de pesos en formato MLX publicada por el usuario CreeJee sobre la arquitectura Qwen4 MoE (35B de parámetros totales, 3B activos) del equipo Qwen. El modelo parte del esqueleto cuantizado `mlx-community/Swift-Qwen4-35B-A3B-oQ6e-mtp` y le injerta en BF16 puro las proyecciones de razonamiento de `ukisai/Swift-Qwen4-35B-A3B`, junto con dos LoRA de corrección multilingüe: `Baguvics/Qwen4-35B-A3B-langleak-fix-LoRA` (r=16) sobre el tronco y `LPFchan/Qwen4-35B-A3B-Multilingual-Fix-LoRA` (r=37, v3.2) sobre `lm_head`.

El resultado es un checkpoint híbrido de precisión mixta: expertos MoE enrutados y tabla N-gram PLE en 6 bits (`group_size=32`), tronco no experto y `lm_head` en 8 bits (`group_size=64`), con 191 proyecciones modificadas fusionadas en `float32` antes de cuantizar, sin doble cuantización. El objetivo declarado es corregir fugas de idioma y mejorar la coherencia multilingüe (con énfasis en coreano) manteniendo el rendimiento de razonamiento del checkpoint Swift.

Es relevante ahora porque demuestra un flujo reproducible de cirugía de pesos sobre checkpoints MLX cuantizados para Apple Silicon, con métricas de fidelidad de fusión publicadas y un runtime específico (oMLX + Splash) que habilita offload de la tabla N-gram a SSD en Macs de 64 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con DeltaNet lineal, hyper-connections, shared expert, sparse indexer y MTP nativo (draft multi-token) |
| Parametros totales | 35B (según nomenclatura del modelo; recuento no verificado) |
| Parametros activos | 3B (según nomenclatura del modelo; recuento no verificado) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | oQ6e-mtp híbrido: 6 bits en expertos MoE enrutados y N-gram PLE (`group_size=32`); 8 bits en tronco, embeddings, shared expert, sparse indexer, hyper-connections y MTP nativo (`group_size=64`, affine, escalas/sesgos en bfloat16) |
| Idiomas soportados | no disponible (etiquetas: korean, multilingual-fix) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (MLX), 10 shards, ~45,37 GiB |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura Qwen4 MoE: mezcla de expertos con expertos compartidos, capas de atención lineal DeltaNet combinadas con atención estándar, hyper-connections, un sparse indexer y un módulo MTP (multi-token prediction) nativo que actúa como draft para decodificación especulativa. Incorpora además una tabla N-gram PLE (probablemente "positional language embedding" o componente similar de Qwen4) de aproximadamente 16,7 GiB que puede descargarse a SSD mediante `qwen4_ple_ssd_offload`.

No se ha realizado entrenamiento desde cero: este repositorio es una fusión. El esqueleto cuantizado proviene de `mlx-community/Swift-Qwen4-35B-A3B-oQ6e-mtp` (oMLX v0.8.6rc2). Sobre él se transplantan en BF16 sin cuantizar las 190 proyecciones de atención y DeltaNet del tronco más `lm_head` (191 tensores) desde `ukisai/Swift-Qwen4-35B-A3B`. Después se fusionan en `float32` dos LoRA multilingües: `Baguvics` (r=16, alpha=16, escala 1.0) sobre el tronco y `LPFchan v3.2` (r=37, alpha=37, escala 0.80) sobre `lm_head`, y se cuantizan en una sola pasada a 8 bits. El autor publica métricas de fidelidad: coseno de pesos fusionados frente a 8 bits con media 0,999946 y mínimo 0,999883; ratio de proyección direccional media 0,993436; coseno de subespacio LoRA media 0,982399; y coseno fila a fila del delta de `lm_head` de 0,998790 sobre 223.789 filas activas. Todos los `conv1d.weight` (31 tensores) están alineados a `(8192, 4, 1)` en BF16.

## Capacidades

- Generación de texto conversacional multi-turno con modo thinking (etiquetas think) y modo no-thinking.
- Razonamiento matemático y demostraciones (el autor valida con una prueba de demostración matemática en coreano).
- Capacidad multimodal de entrada imagen-texto según el pipeline declarado (`image-text-to-text`), aunque no se detallan los módulos de visión en la información disponible.
- Tool calling y function calling: la prueba multi-tool del autor invoca `search_code` y `read_file` en una sola llamada.
- Razonamiento agéntico multi-paso con bucle de herramientas.
- Decodificación especulativa mediante el módulo MTP nativo.
- Capacidades multilingües reforzadas por las LoRA de corrección de fuga de idioma, con énfasis en coreano.
- Generación de código y búsqueda/lectura de código en contexto.

## Casos de uso

- Asistente de programación local en Mac Apple Silicon: el modelo soporta tool calling y puede integrarse en un agente que busque en el repositorio (`search_code`) y lea ficheros (`read_file`) antes de proponer un parche, con la ventaja de ejecutarse íntegramente en local gracias al formato MLX y al offload de la tabla N-gram.
- Atención al cliente multilingüe en coreano y otros idiomas: las LoRA de corrección de fuga de idioma reducen las mezclas de idioma en respuestas largas, algo crítico en conversaciones multi-turno donde el modelo tiende a derivar al inglés.
- Generación de documentación técnica y blogs en coreano: el autor valida con una generación de blog de 4.126 tokens con 0 caracteres Han residuales y 0 caracteres de reemplazo, lo que indica coherencia de escritura en textos largos.
- Razonamiento matemático asistido en producción: el modo thinking con parámetros de muestreo recomendados (temperature 0,75, top_p 0,90, top_k 20, repetition_penalty 1,05, presence_penalty 0,7) permite resolver demostraciones paso a paso con decodificación especulativa MTP para reducir latencia.
- Pipeline de agentes con bucle de herramientas en entornos de desarrollo: el modelo puede encadenar búsqueda, lectura y edición en un único turno agéntico, adecuado para integraciones en CI/CD que requieran análisis de código antes de aplicar cambios.
- Evaluación de técnicas de fusión de pesos y cuantización híbrida: el repositorio incluye `scripts/build_swift_oq4e_hybrid.py` y `merged-hybrid.json` con métricas de fidelidad, útil como referencia reproducible para investigadores que trabajen en cirugía de checkpoints MLX.
- Despliegue de un asistente multimodal imagen-texto en local: el pipeline declarado permite pasar imágenes junto con texto, aunque la información disponible no detalla el módulo de visión ni su cuantización.

## Benchmarks y rendimiento

El autor publica mediciones de throughput en Apple M5 Max 64 GB con oMLX 0.8.6rc1, Splash 1.7.6 + DFlash2, `qwen4_ple_ssd_offload=true` y los parámetros de muestreo recomendados:

| Caso de prueba | Finalización | Tokens | Throughput | Han / U+FFFD residuales |
|---|---|---|---|---|
| Demostración matemática en coreano (seed=42, max_tokens=4096) | stop | 1.691 (think=1.647 chars) | 246,79 tok/s | 0 / 0 |
| Llamada multi-herramienta (búsqueda + lectura de código, seed=45) | tool_calls | 197 (`search_code`, `read_file`) | 120,01 tok/s | 0 / 0 |
| Blog en coreano con Gated DeltaNet (seed=101, max_tokens=8192) | stop | 4.126 (content=4.958 chars) | 121,04 tok/s | 0 / 0 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- Almacenamiento: ~45,4 GiB en disco (10 shards safetensors).
- Memoria residente: ~28,7 GiB con SSD offload activado (`qwen4_ple_ssd_offload=true`), que descarga a SSD la tabla N-gram de ~16,7 GiB.
- Memoria sin offload: no disponible explícitamente, pero el tamaño total de pesos (~45,4 GiB) implica al menos ~46 GiB de RAM unificada si se carga completo.
- Hardware validado: Apple M5 Max con 64 GB de memoria unificada.
- GPU recomendadas: Apple Silicon con memoria unificada de 64 GB o superior (M5 Max validado). No hay datos para GPUs NVIDIA; el formato MLX está orientado a Apple Silicon.
- Cabe en GPU consumer: sí, en Macs con 64 GB de memoria unificada usando offload; en Macs de 32 GB no hay datos publicados y el tamaño residente de 28,7 GiB deja poco margen.
- Opciones de despliegue: oMLX v0.8.6rc2 con `trust_remote_code: true` y `qwen4_ple_ssd_offload: true`; runtime Splash 1.7.6 + DFlash2. No se mencionan vLLM, llama.cpp, Ollama ni TGI (el formato MLX es específico de Apple).
- Latencia y throughput: 246,79 tok/s en demostración matemática, 120,01 tok/s en tool calling y 121,04 tok/s en generación larga, medidos en M5 Max 64 GB.
- Parámetros de muestreo recomendados: modo thinking/agente con temperature 0,75 (rango 0,7-0,8), top_p 0,90, top_k 20, repetition_penalty 1,05 (rango 1,05-1,08), presence_penalty 0,7 (rango 0,6-0,8); modo no-thinking con temperature 0,70, top_p 0,80, top_k 20, repetition_penalty 1,05, presence_penalty 1,2-1,5.

## Comparativa con modelos similares

| Modelo | Parámetros | Cuantización | Almacenamiento | Memoria residente | Licencia |
|---|---|---|---|---|---|
| Este repo (`oQ6e-mtp`) | 35B totales / 3B activos | 6 bits MoE + 8 bits tronco | ~45,4 GiB | ~28,7 GiB (offload) | Apache-2.0 |
| `CreeJee/Swift-Qwen4-35B-A3B-Multilingual-Fix-MLX-Splash-oQ8e-mtp` | 35B totales / 3B activos | 8 bits MoE + 8 bits tronco | ~57,8 GiB | ~36,3 GiB (offload) | Apache-2.0 |
| `mlx-community/Swift-Qwen4-35B-A3B-oQ6e-mtp` | 35B totales / 3B activos | 6 bits MoE + 8 bits tronco (esqueleto sin LoRA) | ~45,4 GiB | no disponible | Apache-2.0 |
| `ukisai/Swift-Qwen4-35B-A3B` | 35B totales / 3B activos | BF16 | no disponible | no disponible | Apache-2.0 |

La variante oQ8e-mtp ofrece mayor precisión en los expertos MoE a cambio de ~12,4 GiB extra de almacenamiento y ~7,6 GiB extra de memoria residente. El esqueleto `mlx-community` no incorpora las LoRA multilingües ni el trasplante BF16 del tronco. `ukisai/Swift-Qwen4-35B-A3B` es la fuente BF16 del razonamiento, sin cuantizar.

## Limitaciones y advertencias

- Es una fusión de terceros, no un modelo oficial de Qwen; el recuento de parámetros no está verificado y las etiquetas de idioma no están disponibles.
- El modelo está orientado exclusivamente a MLX y Apple Silicon; no hay pesos GGUF ni safetensors estándar para GPUs NVIDIA.
- Requiere `trust_remote_code: true` en oMLX, lo que implica ejecutar código del repositorio; conviene auditar el código antes de desplegar.
- En Macs de 64 GB es necesario activar `qwen4_ple_ssd_offload` para que la tabla N-gram (~16,7 GiB) se descargue a SSD; sin offload el modelo no cabe en memoria residente.
- Riesgo de alucinación no cuantificado: no hay benchmarks estándar publicados (MMLU, HumanEval, GSM8K) que permitan comparar con otros modelos.
- La corrección multilingüe se valida con pruebas en coreano; no hay evidencia publicada de su comportamiento en castellano u otros idiomas.
- El pipeline declarado es `image-text-to-text`, pero la información disponible no detalla el módulo de visión ni su precisión tras la fusión.
- La licencia Apache-2.0 permite uso comercial, pero al ser una fusión de pesos con LoRA de terceros conviene verificar las condiciones de los modelos base (`ukisai`, `Baguvics`, `LPFchan`) antes de producción.
- Los parámetros de muestreo recomendados incluyen penalizaciones anti-bucle (repetition_penalty 1,05, presence_penalty 0,7-1,5); usarlos fuera de esos rangos puede degradar la coherencia.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-Multilingual-Fix-MLX-Splash-oQ6e-mtp
- Variante oQ8e-mtp: https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-Multilingual-Fix-MLX-Splash-oQ8e-mtp
- Esqueleto cuantizado: https://huggingface.co/mlx-community/Swift-Qwen4-35B-A3B-oQ6e-mtp
- Checkpoint BF16 de razonamiento: https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B
- LoRA de corrección del tronco: https://huggingface.co/Baguvics/Qwen4-35B-A3B-langleak-fix-LoRA
- LoRA de corrección de `lm_head`: https://huggingface.co/LPFchan/Qwen4-35B-A3B-Multilingual-Fix-LoRA
- Script de construcción híbrida: https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-Multilingual-Fix-MLX-Splash-oQ6e-mtp/blob/main/scripts/build_swift_oq4e_hybrid.py
- Métricas de fidelidad de fusión: https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-Multilingual-Fix-MLX-Splash-oQ6e-mtp/blob/main/merged-hybrid.json
