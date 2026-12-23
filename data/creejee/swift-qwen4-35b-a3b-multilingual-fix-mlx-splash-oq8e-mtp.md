# CreeJee/Swift-Qwen4-35B-A3B-Multilingual-Fix-MLX-Splash-oQ8e-mtp

## Resumen

Swift-Qwen4-35B-A3B-Multilingual-Fix-MLX-Splash-oQ8e-mtp es un modelo multimodal de tipo imagen-texto-a-texto publicado por el usuario CreeJee en Hugging Face, construido sobre la familia Qwen4 (arquitectura MoE con 35B de parámetros totales y aproximadamente 3B activos, según la nomenclatura del identificador) y empaquetado en formato MLX para ejecución en Apple Silicon. No es un entrenamiento desde cero: es un merge quirúrgico que combina el esqueleto cuantizado de `mlx-community/Swift-Qwen4-35B-A3B-oQ8e-mtp`, los pesos de razonamiento en BF16 de `ukisai/Swift-Qwen4-35B-A3B` y dos LoRA de corrección multilingüe (`Baguvics` en el trunk y `LPFchan v3.2` en `lm_head`), todo fusionado en float32 y recuantizado a 8 bits en una sola pasada.

Su relevancia práctica es acotada pero específica: ofrece un build de 8 bits con decodificación especulativa nativa (MTP, multi-token prediction), soporte de offload de la tabla N-gram PLE a SSD y correcciones de fuga de idioma orientadas al coreano y a entornos multilingües, todo ejecutable en un Mac de 64 GB con un footprint residente de unos 36,3 GiB. El repositorio ocupa 62,1 GB repartidos en 13 shards y la licencia declarada es Apache 2.0.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE híbrido con Gated DeltaNet, Hyper-Connections, Shared Expert, Sparse Indexer, N-gram PLE y MTP nativo (familia `qwen4_moe`) |
| Parámetros totales | 35B (según el identificador del modelo; recuento de parámetros no verificado) |
| Parámetros activos | ~3B (según el identificador del modelo; no verificado) |
| Longitud de contexto | 131.072 tokens (configuración recomendada `max_context_window`) |
| Tipos de cuantización | 8-bit (`oQ8e`), con `group_size=64` en expertos MoE enrutados y trunk, `group_size=32` en N-gram PLE; escalas y sesgos en `bfloat16`; sin doble cuantización |
| Idiomas soportados | No disponible (la model card menciona corrección de fuga de idioma y coreano) |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX safetensors (13 shards, ~57,8 GiB de pesos; 3.260 tensores; BF16: 2.381, U32: 876, I64: 3) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura `qwen4_moe` de la familia Qwen4: un transformer con mezcla de expertos (MoE) enrutados, expertos compartidos, un indexador disperso y capas de atención lineal basadas en Gated DeltaNet combinadas con atención estándar. Incorpora además Hyper-Connections, una tabla N-gram PLE (probablemente un mecanismo de embeddings posicionales o léxicos de tipo n-grama) y un módulo de predicción multi-token (MTP) que actúa como borrador nativo para decodificación especulativa.

No hay información sobre el entrenamiento original del modelo base (número de tokens, composición del dataset, uso de RLHF o DPO). Lo que sí documenta la model card es el proceso de construcción de este build concreto: se parte del esqueleto 8-bit de `mlx-community/Swift-Qwen4-35B-A3B-oQ8e-mtp`, se sustituyen 190 proyecciones del trunk (atención y DeltaNet: `in_proj_qkv`, `in_proj_z`, `out_proj`, `in_proj_a`, `in_proj_b`, `q/k/v/o_proj`) más `lm_head` (191 tensores en total) por los pesos BF16 de `ukisai/Swift-Qwen4-35B-A3B`, se fusionan en float32 las LoRA `Baguvics` (`r=16, alpha=16`, `trunk_scale=1.0`) y `LPFchan v3.2` (`r=37, alpha=37`, `head_scale=0.80`) y se recuantiza todo a 8 bits en una sola pasada. La fidelidad del merge se midió: coseno de pesos completo medio de 0,999946 (mínimo 0,999883) en el trunk y coseno por fila medio de 0,998790 en las 223.789 filas activas de `lm_head`. Los 31 tensores `conv1d.weight` están alineados a `(8192, 4, 1)` en BF16 y no queda ningún tensor en `float16`.

## Capacidades

- Generación de texto multimodal: pipeline declarado `image-text-to-text`, por lo que acepta imagen y texto como entrada.
- Razonamiento con modo thinking: la model card reporta bloques de razonamiento (etiquetas think) en las pruebas de matemáticas y blog, con longitudes de 1.219 y 1.908 caracteres respectivamente.
- Razonamiento matemático: la prueba de demostración matemática en coreano finaliza correctamente con 1.441 tokens generados.
- Tool calling y function calling: la prueba multi-tool ejecuta `search_code` y `read_file` y termina con `finish=tool_calls`.
- Razonamiento multi-paso y modo agente: settings diferenciados de muestreo para "Thinking / Agent Mode" frente a "Non-Thinking Mode".
- Capacidades multilingües: incluye dos LoRA de corrección de fuga de idioma (trunk y `lm_head`), con foco declarado en coreano; no hay lista oficial de idiomas.
- Corrección de fuga de idioma: objetivo explícito de los merges `Baguvics` y `LPFchan`, con cero caracteres Han y cero `\ufffd` en las tres pruebas verificadas.
- Decodificación especulativa nativa mediante MTP (multi-token prediction).
- Offload de la tabla N-gram PLE a SSD mediante `qwen4_ple_ssd_offload=true`.

## Casos de uso

- Asistente de programación en local sobre Apple Silicon: con tool calling funcional (`search_code`, `read_file`) y 131.072 tokens de contexto, el modelo puede indexar y consultar repositorios medianos desde un Mac de 64 GB sin depender de la nube.
- Atención al cliente multilingüe en coreano y otros idiomas: los LoRA de corrección de fuga de idioma reducen el riesgo de respuestas en el idioma equivocado, un fallo habitual en modelos multilingües pequeños; el contexto de 131K permite arrastrar historiales largos.
- Razonamiento matemático con trazas verificables: el modo thinking genera cadenas de razonamiento explícitas (más de 1.200 caracteres en la prueba de demostración) que pueden auditarse antes de entregar la respuesta final.
- Agentes multi-paso en pipelines de automatización: el soporte de tool calling y el modo agente con parámetros de muestreo específicos permiten encadenar búsquedas, lecturas y escrituras dentro de un flujo de trabajo con estado.
- Generación de documentación técnica y blogs: la prueba de blog en coreano produjo 3.260 caracteres de contenido tras 1.908 de razonamiento, lo que indica capacidad para textos largos estructurados con preámbulo analítico.
- Inferencia multimodal en estación de trabajo: al ser un modelo imagen-texto, sirve para tareas de descripción, extracción de información de capturas o diagramas en entornos con requisitos de privacidad donde no se puede enviar la imagen a un servicio externo.
- Evaluación de builds cuantizados: el repositorio incluye scripts de reproducibilidad (`build_swift_oq4e_hybrid.py`) y métricas de fidelidad del merge, útil para investigadores que quieran replicar o auditar el proceso de fusión LoRA sobre un esqueleto cuantizado.

## Benchmarks y rendimiento

Los únicos datos publicados son pruebas de rendimiento medidas en un Apple M5 Max de 64 GB con `oMLX 0.8.6rc1`, `Splash 1.7.6` y `DFlash2`, con `qwen4_ple_ssd_offload=true` y `max_context_window=131072`:

| Prueba | Finish | Tokens | Throughput | Han / `\ufffd` |
|---|---|---|---|---|
| Demostración matemática en coreano (`seed=42`, `max_tokens=4096`) | `stop` | 1.441 (think: 1.219 caracteres) | 251,20 tok/s | 0 / 0 |
| Multi-tool call: búsqueda de código + lectura (`seed=45`) | `tool_calls` | 112 (`search_code`, `read_file`) | 109,25 tok/s | 0 / 0 |
| Blog en coreano con Gated DeltaNet (`seed=101`, `max_tokens=8192`) | `stop` | 2.649 (think: 1.908 caracteres; contenido: 3.260 caracteres) | 118,03 tok/s | 0 / 0 |

No se han publicado resultados de benchmarks académicos (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM/RAM: los pesos ocupan ~57,8 GiB en disco (13 shards). Con `qwen4_ple_ssd_offload=true` el footprint residente baja a ~36,3 GiB, ya que la tabla N-gram PLE (~21,5 GiB) se transmite desde SSD.
- Hardware objetivo: Apple Silicon con al menos 64 GB de memoria unificada (la model card está verificada en un M5 Max de 64 GB). No se documentan requisitos para GPU NVIDIA.
- No cabe en GPU de consumo convencional: 57,8 GiB de pesos en 8 bits superan la VRAM de una RTX 4090 (24 GB) y de una RTX 5090 (32 GB); para NVIDIA haría falta un A100 80GB, H100 80GB o un montaje multi-GPU.
- Variantes más ligeras de la misma familia: `oQ4e-mtp` con ~33,0 GiB de almacenamiento y ~20,9 GiB residentes, y `oQ6e-mtp` con ~45,4 GiB de almacenamiento y ~28,7 GiB residentes, ambas con trunk y `lm_head` en 8 bits.
- Despliegue: runtime `oMLX` (verificado con 0.8.6rc1) junto con `Splash 1.7.6` y `DFlash2`; requiere `trust_remote_code: true`. No se mencionan vLLM, llama.cpp, Ollama ni TGI, y el formato MLX no es directamente compatible con ellos.
- Throughput medido: entre 109,25 y 251,20 tok/s según la tarea, con el modo thinking activado.
- Muestreo recomendado: modo thinking/agente con `temperature=0.75`, `top_p=0.90`, `top_k=20`, `repetition_penalty=1.05`, `presence_penalty=0.7`; modo no-thinking con `temperature=0.70`, `top_p=0.80`, `top_k=20`, `repetition_penalty=1.05`, `presence_penalty=1.2–1.5`.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (`oQ8e-mtp`) | 35B totales / ~3B activos (no verificado) | 131.072 | 8-bit, ~57,8 GiB en disco, ~36,3 GiB residentes | Apache 2.0 | Hugging Face, runtime MLX/oMLX |
| `CreeJee/Swift-Qwen4-35B-A3B-Multilingual-Fix-MLX-Splash-oQ6e-mtp` | 35B / ~3B | 131.072 (recomendado) | 6-bit en MoE/PLE, 8-bit en trunk y `lm_head`, ~45,4 GiB | Apache 2.0 | Hugging Face |
| `CreeJee/Swift-Qwen4-35B-A3B-Multilingual-Fix-MLX-Splash-4bit` | 35B / ~3B | 131.072 (recomendado) | 4-bit en MoE/PLE, 8-bit en trunk y `lm_head`, ~33,0 GiB | Apache 2.0 | Hugging Face |
| `mlx-community/Swift-Qwen4-35B-A3B-oQ8e-mtp` | 35B / ~3B | No disponible | 8-bit, ~57,8 GiB (mismo esqueleto, sin los LoRA multilingües) | No disponible en la información | Hugging Face |
| `ukisai/Swift-Qwen4-35B-A3B` | 35B / ~3B | No disponible | BF16 (origen de los pesos de razonamiento) | No disponible en la información | Hugging Face |

No se dispone de datos de benchmarks comparativos frente a modelos de otras familias, por lo que no es posible establecer una comparación de rendimiento con alternativas externas.

## Limitaciones y advertencias

- Modelo derivado, no oficial: es un merge de terceros sobre Qwen4; no hay garantía de que el comportamiento coincida con el modelo original ni con los checkpoints oficiales de Qwen.
- Recuento de parámetros no verificado: el identificador indica 35B totales y ~3B activos, pero la propia ficha de Hugging Face advierte de que el recuento no está verificado; no deben inferirse tamaño de pesos ni VRAM a partir de él.
- Idiomas no declarados: el campo de idiomas está vacío; las correcciones se centran en coreano y en evitar fuga de idioma, pero no hay lista formal de idiomas soportados ni evaluación por idioma.
- Riesgo de alucinación: no se han publicado evaluaciones de factualidad ni benchmarks de conocimiento; el modo thinking puede producir razonamientos plausibles pero incorrectos.
- Dependencia de runtime propietario: requiere MLX, oMLX y Splash con `trust_remote_code: true`, lo que implica ejecutar código del repositorio y limita el despliegue a Apple Silicon.
- Requisito de memoria alto: sin el offload a SSD, los 57,8 GiB de pesos no caben en Macs de 64 GB con margen; el offload introduce latencia dependiente del almacenamiento.
- Sin datos de entrenamiento: no se documenta el dataset, el número de tokens ni si hubo RLHF o DPO, lo que dificulta evaluar sesgos y cobertura.
- Sesgos conocidos: no disponibles en la información proporcionada.
- Licencia Apache 2.0: permite uso comercial, pero conviene verificar las licencias de los modelos base y de las LoRA fusionadas (`Baguvics`, `LPFchan`), no disponibles en la información.
- Aviso de la model card sobre el modo thinking: se recomienda muestreo anti-bucle (`repetition_penalty` y `presence_penalty`); sin esos parámetros el modelo puede entrar en repeticiones.
- Repositorio con 432 descargas y 0 likes: es un build reciente (creado en diciembre de 2026) con poca validación comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-Multilingual-Fix-MLX-Splash-oQ8e-mtp
- Variante 4-bit: https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-Multilingual-Fix-MLX-Splash-4bit
- Variante 6-bit: https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-Multilingual-Fix-MLX-Splash-oQ6e-mtp
- Modelo base (esqueleto 8-bit): https://huggingface.co/mlx-community/Swift-Qwen4-35B-A3B-oQ8e-mtp
- Modelo base (pesos BF16 de razonamiento): https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B
- LoRA de corrección multilingüe del trunk: https://huggingface.co/Baguvics/Qwen4-35B-A3B-langleak-fix-LoRA
- LoRA de corrección multilingüe de `lm_head`: https://huggingface.co/LPFchan/Qwen4-35B-A3B-Multilingual-Fix-LoRA
- Script de construcción: `./scripts/build_swift_oq4e_hybrid.py` (incluido en el repositorio)
- Métricas de fidelidad del merge: `./merged-hybrid.json` (incluido en el repositorio)
