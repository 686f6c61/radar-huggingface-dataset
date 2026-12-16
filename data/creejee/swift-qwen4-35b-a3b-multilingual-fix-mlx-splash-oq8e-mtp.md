# CreeJee/Swift-Qwen4-35B-A3B-Multilingual-Fix-MLX-Splash-oQ8e-mtp

## Resumen

Swift-Qwen4-35B-A3B-Multilingual-Fix-MLX-Splash-oQ8e-mtp es un modelo derivado de la familia Qwen4 con arquitectura MoE (35B parámetros totales, 3B activos), publicado por el usuario CreeJee en Hugging Face. Se trata de un merge en formato MLX (Apple Silicon) que combina el esqueleto cuantizado a 8 bits `mlx-community/Swift-Qwen4-35B-A3B-oQ8e-mtp` con pesos BF16 sin cuantizar del modelo `ukisai/Swift-Qwen4-35B-A3B` y dos LoRA de corrección multilingüe (`Baguvics` en el tronco, `LPFchan v3.2` en `lm_head`), orientadas a mitigar fugas de idioma y mejorar el multilingüismo, con énfasis en coreano.

El modelo emplea una arquitectura híbrida que combina atención lineal (Gated DeltaNet) con atención estándar, expertos MoE enrutados, N-gram PLE (Positional Language Embeddings) y MTP (Multi-Token Prediction) nativo. El pipeline declarado es `image-text-to-text`, lo que indica soporte multimodal de entrada de imagen y texto, aunque la model card no detalla la arquitectura de visión. Su relevancia radica en ofrecer una variante de alta fidelidad (8 bits, sin doble cuantización) optimizada para ejecución local en Macs con Apple Silicon mediante el runtime oMLX y el backend Splash.

El repositorio ocupa 62,1 GB en disco y, según el autor, requiere unos 36,3 GiB de RAM residente con la descarga de la tabla N-gram a SSD activada. La licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido MoE con Gated DeltaNet (atención lineal) + atención estándar, N-gram PLE, Hyper-Connections, Shared Expert, Sparse Indexer y MTP nativo |
| Parametros totales | 35B (según el nombre del modelo; recuento no verificado) |
| Parametros activos | 3B (según el nombre del modelo; recuento no verificado) |
| Longitud de contexto | 131.072 tokens (valor recomendado por el autor en oMLX) |
| Tipos de cuantizacion | 8-bit affine (group_size=64 para tronco y expertos MoE; group_size=32 para N-gram PLE); variantes hermanas en 4-bit y 6-bit |
| Idiomas soportados | No disponibles de forma explícita; el modelo está orientado al multilingüismo con énfasis en coreano |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX safetensors (13 shards, ~57,8 GiB) |

## Arquitectura y entrenamiento

El modelo es un merge quirúrgico construido sobre el esqueleto `mlx-community/Swift-Qwen4-35B-A3B-oQ8e-mtp`, que contiene expertos MoE enrutados a 8 bits, N-gram PLE a 8 bits, Hyper-Connections, Shared Expert, Sparse Indexer, embeddings y un borrador MTP nativo (3.260 tensores en 13 shards). Sobre ese esqueleto se trasplantaron 191 tensores en BF16 sin cuantizar procedentes de `ukisai/Swift-Qwen4-35B-A3B`: 190 proyecciones del tronco (`linear_attn.{in_proj_qkv,in_proj_z,out_proj,in_proj_a,in_proj_b}` y `self_attn.{q,k,v,o}_proj`) más `lm_head`. A continuación se fusionaron dos LoRA en float32: `Baguvics/Qwen4-35B-A3B-langleak-fix-LoRA` (r=16, alpha=16, escala 1.0) sobre el tronco y `LPFchan/Qwen4-35B-A3B-Multilingual-Fix-LoRA` v3.2 (r=37, alpha=37, escala 0.80) sobre `lm_head`, y se cuantizó en una sola pasada a 8 bits con `group_size=64` y escalas/sesgos en bfloat16.

El autor reporta métricas de fidelidad del merge: para los 190 módulos del tronco, ratio de proyección direccional medio 0,993436 (mínimo 0,951279), similitud coseno del subespacio de entrada LoRA medio 0,982399 (mínimo 0,917876) y similitud coseno de pesos completos medio 0,999946 (mínimo 0,999883). Para `lm_head`, 223.789 filas de vocabulario activas y similitud coseno media por fila de 0,998790. No se detallan datos de entrenamiento original (número de tokens, composición del dataset, RLHF/DPO) en la información proporcionada.

## Capacidades

- Generación de texto y razonamiento en modo thinking (la model card menciona etiquetas think internas).
- Razonamiento matemático: el autor verifica una prueba matemática en coreano con 1.441 tokens generados.
- Soporte de tool calling / function calling: verificado con una llamada multi-herramienta (`search_code`, `read_file`).
- Soporte de agentes y razonamiento multi-paso: modo agente documentado con parámetros de muestreo específicos.
- Capacidades multilingües reforzadas mediante los LoRA de corrección (orientadas a coreano y a evitar fugas de idioma).
- Pipeline `image-text-to-text`: entrada multimodal de imagen y texto (arquitectura de visión no detallada).
- Decodificación especulativa mediante MTP (Multi-Token Prediction) nativo.
- Compatibilidad con runtime oMLX + Splash y descarga de la tabla N-gram a SSD.

## Casos de uso

- Inferencia local en Apple Silicon: el modelo está empaquetado en formato MLX y verificado con oMLX 0.8.6rc1 y Splash 1.7.6 sobre un Apple M5 Max de 64 GB, lo que permite ejecutar un MoE de 35B en un portátil con ~36,3 GiB de RAM residente activando la descarga de la tabla N-gram a SSD.
- Asistentes de código con tool calling: el soporte verificado de llamadas multi-herramienta (`search_code`, `read_file`) lo hace adecuado para agentes de búsqueda y lectura de código en entornos de desarrollo locales.
- Razonamiento matemático y pruebas formales: el modo thinking con 1.219 caracteres de razonamiento y 251,20 tok/s en el caso verificado de prueba matemática en coreano lo orienta a tareas de demostración y cálculo paso a paso.
- Generación de contenido multilingüe: los LoRA de corrección de fugas de idioma y multilingüismo reducen la mezcla indeseada de idiomas, útil para blogs y documentación técnica en coreano y otros idiomas.
- Atención al cliente multi-turno: con 131.072 tokens de contexto recomendados, puede gestionar conversaciones largas con historial extenso en local.
- Procesamiento de documentos con imagen y texto: el pipeline `image-text-to-text` permite tareas de comprensión de documentos escaneados o capturas combinadas con instrucciones textuales.
- Evaluación de merges y cuantización: los scripts de reproducibilidad incluidos (`build_swift_oq4e_hybrid.py`) y el informe `merged-hybrid.json` sirven como referencia para investigadores que estudien fidelidad de merges LoRA sobre pesos cuantizados.

## Benchmarks y rendimiento

Resultados verificados por el autor en Apple M5 Max 64 GB con oMLX 0.8.6rc1, Splash 1.7.6 y DFlash2, con `qwen4_ple_ssd_offload=true`, `max_context_window=131072` y muestreo anti-bucle (`temperature=0.75, top_p=0.90, top_k=20, repetition_penalty=1.05, presence_penalty=0.7`):

| Caso de prueba | Finalizacion | Tokens | Throughput | Han / U+FFFD |
|---|---|---|---|---|
| Prueba matemática en coreano (seed=42, max_tokens=4096) | stop | 1.441 (think=1.219 chars) | 251,20 tok/s | 0 / 0 |
| Llamada multi-herramienta (búsqueda + lectura de código, seed=45) | tool_calls | 112 (`search_code`, `read_file`) | 109,25 tok/s | 0 / 0 |
| Blog en coreano con Gated DeltaNet (seed=101, max_tokens=8192) | stop | 2.649 (think=1.908 chars, content=3.260 chars) | 118,03 tok/s | 0 / 0 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- RAM residente estimada: ~36,3 GiB con `qwen4_ple_ssd_offload=true` (la tabla N-gram de ~21,5 GiB se transmite desde SSD); ~57,8 GiB si se carga todo en memoria.
- Almacenamiento: 62,1 GB de repositorio en disco.
- Hardware verificado: Apple M5 Max con 64 GB de memoria unificada.
- GPU recomendadas: no disponibles para CUDA; el formato MLX está orientado exclusivamente a Apple Silicon (series M).
- Cabe en GPU consumer: sí, en Macs con Apple Silicon y al menos 64 GB de memoria unificada para la variante oQ8e; las variantes hermanas 4-bit (~20,9 GiB residentes) y 6-bit (~28,7 GiB residentes) reducen el requisito.
- Opciones de despliegue: oMLX 0.8.6rc1 con Splash 1.7.6 y DFlash2; requiere `trust_remote_code: true`. No se indica compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Throughput verificado: 251,20 tok/s en prueba matemática, 109,25 tok/s en tool calling y 118,03 tok/s en generación de blog largo (M5 Max 64 GB).
- Ajustes recomendados: `max_context_window` en torno a 131.072 para dejar margen; en modo thinking `temperature=0.75, top_p=0.90, top_k=20, repetition_penalty=1.05, presence_penalty=0.7`; en modo no-thinking `temperature=0.70, top_p=0.80, top_k=20, repetition_penalty=1.05, presence_penalty=1.2–1.5`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Swift-Qwen4-35B-A3B-Multilingual-Fix-MLX-Splash-oQ8e-mtp (este) | 35B totales / 3B activos | 131.072 (recomendado) | 8-bit MLX | Apache 2.0 | Hugging Face, 155 descargas |
| Swift-Qwen4-35B-A3B-Multilingual-Fix-MLX-Splash-oQ6e-mtp | 35B totales / 3B activos | no disponible | 6-bit MLX | Apache 2.0 | Hugging Face |
| Swift-Qwen4-35B-A3B-Multilingual-Fix-MLX-Splash-4bit | 35B totales / 3B activos | no disponible | 4-bit MLX | Apache 2.0 | Hugging Face |
| mlx-community/Swift-Qwen4-35B-A3B-oQ8e-mtp (base) | 35B totales / 3B activos | no disponible | 8-bit MLX | no disponible | Hugging Face |

Las tres variantes hermanas comparten esqueleto y receta de merge, diferenciándose solo en la precisión de cuantización y en el espacio residente (~20,9 GiB en 4-bit, ~28,7 GiB en 6-bit, ~36,3 GiB en 8-bit). No se dispone de comparativas con modelos de otras familias en la información proporcionada.

## Limitaciones y advertencias

- Modelo derivado de un merge comunitario: no es un lanzamiento oficial de Qwen ni de un laboratorio; la calidad depende de la fidelidad de los LoRA y del esqueleto base.
- Los benchmarks publicados son pruebas cualitativas del autor (tres casos), no evaluaciones estándar; no hay datos de MMLU, HumanEval ni GSM8K.
- El recuento de parámetros (35B/3B) procede del nombre del modelo y no está verificado; no debe inferirse VRAM a partir de él.
- Requiere Apple Silicon y el runtime oMLX + Splash; no hay soporte documentado para CUDA, vLLM, llama.cpp ni Ollama, lo que limita su despliegue en servidores Linux con GPU.
- El contexto recomendado de 131.072 tokens exige activar `qwen4_ple_ssd_offload` en Macs de 64 GB; sin esa opción el consumo residente sube a ~57,8 GiB.
- Riesgo de bucles de repetición: el autor recomienda parámetros anti-bucle específicos (`repetition_penalty=1.05`, `presence_penalty=0.7` en thinking).
- Los LoRA de corrección multilingüe están orientados principalmente al coreano; el comportamiento en otros idiomas, incluido el español, no está verificado.
- La arquitectura de visión del pipeline `image-text-to-text` no está documentada en la model card.
- Licencia Apache 2.0: permite uso comercial, pero el modelo base y los LoRA de origen pueden tener condiciones adicionales no detalladas aquí.
- Repositorio con 0 likes y 155 descargas: ecosistema de validación muy limitado.

## Enlaces

- Hugging Face: https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-Multilingual-Fix-MLX-Splash-oQ8e-mtp
- Variante 4-bit: https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-Multilingual-Fix-MLX-Splash-4bit
- Variante 6-bit: https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-Multilingual-Fix-MLX-Splash-oQ6e-mtp
- Esqueleto base: https://huggingface.co/mlx-community/Swift-Qwen4-35B-A3B-oQ8e-mtp
- Pesos BF16 de origen: https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B
- LoRA de tronco: https://huggingface.co/Baguvics/Qwen4-35B-A3B-langleak-fix-LoRA
- LoRA de cabeza: https://huggingface.co/LPFchan/Qwen4-35B-A3B-Multilingual-Fix-LoRA
