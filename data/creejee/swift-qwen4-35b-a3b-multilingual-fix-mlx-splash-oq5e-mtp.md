# CreeJee/Swift-Qwen4-35B-A3B-Multilingual-Fix-MLX-Splash-oQ5e-mtp

## Resumen

Swift-Qwen4-35B-A3B-Multilingual-Fix-MLX-Splash-oQ5e-mtp es un checkpoint cuantizado en formato MLX de un modelo de lenguaje de arquitectura MoE (Mixture of Experts) de la familia Qwen4, con aproximadamente 35.000 millones de parametros totales y 3.000 millones activos por token. Lo publica el usuario CreeJee en Hugging Face y se construye como un merge de precisión mixta sobre el esqueleto `mlx-community/Swift-Qwen4-35B-A3B-oQ5e-mtp`, incorporando pesos BF16 de `ukisai/Swift-Qwen4-35B-A3B` y dos LoRA de corrección multilingüe (`Baguvics` y `LPFchan`).

El checkpoint está diseñado para ejecución local en Apple Silicon mediante el runtime oMLX y la extensión Splash, con cuantización de 5 bits en los expertos MoE enrutados y 8 bits en el tronco no experto, el `lm_head` y los módulos de visión. El repositorio ocupa 42,0 GB y el autor estima un consumo residente de ~24,7 GiB con SSD N-gram Offload activado, lo que lo sitúa en el rango de equipos Mac de 36-48 GB de memoria unificada.

Su relevancia radica en que combina tres cosas poco habituales en un solo artefacto: correcciones multilingües aplicadas mediante LoRA fusionadas en `float32` antes de cuantizar, soporte de visión (pipeline `image-text-to-text`), y decodificación especulativa nativa mediante MTP (Multi-Token Prediction) en 8 bits. Todo ello bajo licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Mixture of Experts) con atención híbrida: DeltaNet con Gated DeltaNet, atención lineal (`linear_attn`) y atención estándar (`self_attn`), más Hyper-Connections y Sparse Indexer |
| Parametros totales | ~35B (según nomenclatura del modelo; recuento sin verificar) |
| Parametros activos | ~3B (según nomenclatura A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 5-bit (expertos MoE enrutados, `group_size=64`, affine), 5-bit PLE (`group_size=32`), 8-bit (tronco, `lm_head`, `shared_expert`, QSA/GDN, MTP draft, `group_size=64` y `128`), BF16 (visión y 191 tensores de tronco y `lm_head` antes de cuantizar) |
| Idiomas soportados | no disponibles (etiqueta `korean` y `multilingual-fix` en los tags) |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX safetensors (9 shards, 3.260 tensores; BF16: 2381, U32: 876, I64: 3) |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura MoE con mecanismo de atención híbrido que combina capas de atención lineal DeltaNet (con Gated DeltaNet) y capas de atención estándar (`self_attn`). Incluye componentes adicionales como Hyper-Connections, Sparse Indexer, un `shared_expert` y un módulo de predicción multi-token (MTP) nativo que actúa como draft para decodificación especulativa. El checkpoint también incorpora una torre de visión en BF16, lo que habilita el pipeline `image-text-to-text`.

El proceso de construcción es un merge quirúrgico de precisión mixta: parte del esqueleto cuantizado `oQ5e-mtp` (5 bits en expertos MoE y PLE N-gram, 8 bits en el resto), sobre el que se trasplantan 190 proyecciones de tronco (atención y DeltaNet) más el `lm_head` en BF16 sin cuantizar desde `ukisai/Swift-Qwen4-35B-A3B`. Posteriormente se fusionan dos LoRA en `float32`: `Baguvics/Qwen4-35B-A3B-langleak-fix-LoRA` (`r=16, alpha=16`, `trunk_scale=1.0`) sobre el tronco y `LPFchan/Qwen4-35B-A3B-Multilingual-Fix-LoRA` (`r=37, alpha=37`, `head_scale=0.80`) sobre el `lm_head`, y el resultado se cuantiza en una sola pasada a 8 bits con `group_size=64` affine y escalas/sesgos en `bfloat16`. El autor reporta métricas de fidelidad del merge: coseno de pesos completo medio 0,999946 (mínimo 0,999883) en los 190 módulos de tronco, y coseno fila a fila medio 0,998790 en las 223.789 filas activas del `lm_head`.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicó RLHF o DPO en el modelo base.

## Capacidades

- Generación de texto conversacional multi-turno.
- Razonamiento con modo thinking (etiquetas think) y modo no-thinking configurable.
- Razonamiento matemático, validado por el autor con una prueba de demostración matemática en coreano de 1.691 tokens generados.
- Capacidad multimodal de imagen a texto (pipeline `image-text-to-text`, torre de visión en BF16).
- Tool calling / function calling, validado con una llamada múltiple a herramientas (`search_code`, `read_file`).
- Soporte de agentes y razonamiento multi-paso.
- Capacidades multilingües mejoradas mediante los dos LoRA de corrección (etiqueta `korean` y `multilingual-fix`).
- Decodificación especulativa nativa mediante MTP en 8 bits.
- Compatibilidad con el runtime oMLX y la extensión Splash, con plantilla de chat (`chat_template.jinja`) y `tokenizer-compat/` incluidos.

## Casos de uso

- Asistente de código en local para Mac: el modelo soporta tool calling y puede integrarse en flujos de búsqueda y lectura de ficheros (`search_code`, `read_file`) con una ventana de contexto suficiente para proyectos medianos, ejecutándose íntegramente en Apple Silicon sin conexión a la nube.
- Razonamiento matemático y demostraciones: el modo thinking con 1.647 caracteres de razonamiento interno permite abordar problemas de demostración paso a paso, útil en entornos educativos o de investigación que requieran privacidad de datos.
- Generación de contenido multilingüe: los LoRA de corrección reducen la fuga de idioma y los caracteres de reemplazo (`\ufffd`) en coreano y otros idiomas, lo que lo hace adecuado para blogs, documentación o atención al cliente en varios idiomas.
- Análisis de imágenes con descripción textual: la torre de visión en BF16 permite tareas de captioning, extracción de información de capturas o descripción de diagramas en un pipeline local.
- Agentes autónomos en estación de trabajo: el MTP nativo acelera la generación especulativa (hasta 246,79 tok/s en el test de matemáticas del autor) y el soporte de tool calling lo hace viable para agentes que encadenan varias herramientas.
- Prototipado de asistentes conversacionales con contexto largo: la arquitectura híbrida DeltaNet reduce el coste de atención en secuencias largas, adecuado para chat multi-turno con historial extenso.
- Evaluación de técnicas de cuantización y merge: el repositorio incluye `merged-hybrid.json` con métricas de fidelidad, útil para investigadores que estudien el impacto de la cuantización de 5 bits en modelos MoE.

## Benchmarks y rendimiento

El autor publica mediciones de rendimiento en Apple M5 Max de 64 GB con oMLX 0.8.6rc1, Splash 1.7.6 y DFlash2, con `qwen4_ple_ssd_offload=true` y sampling anti-bucle (`temperature=0.75, top_p=0.90, top_k=20, repetition_penalty=1.05, presence_penalty=0.7`):

| Test | Finalizacion | Tokens | Throughput | Han / `\ufffd` |
|---|---|---|---|---|
| Prueba matemática en coreano (`seed=42, max_tokens=4096`) | `stop` | 1.691 (think=1.647 chars) | 246,79 tok/s | 0 / 0 |
| Multi-tool call (búsqueda + lectura de código, `seed=45`) | `tool_calls` | 197 | 120,01 tok/s | 0 / 0 |
| Blog en coreano con Gated DeltaNet (`seed=101, max_tokens=8192`) | `stop` | 4.126 (content=4.958 chars) | 121,04 tok/s | 0 / 0 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: ~39,1 GiB para el checkpoint completo; ~24,7 GiB residentes con SSD N-gram Offload activado (la tabla N-gram de ~16,7 GiB se transmite desde SSD).
- Equipos objetivo: Apple Silicon con 36-48 GB de memoria unificada como punto óptimo según el autor; verificado en Apple M5 Max de 64 GB.
- No cabe en GPUs de consumo con menos de 24 GB de VRAM sin cuantización adicional; la variante 4-bit del mismo autor reduce el almacenamiento a ~33,0 GiB y ~20,9 GiB residentes.
- Opciones de despliegue: runtime oMLX (con `trust_remote_code: true` y `qwen4_ple_ssd_offload: true` en Mac de 64 GB) y extensión Splash 1.7.6. No se indica compatibilidad con vLLM, llama.cpp, Ollama ni TGI, dado que el formato es MLX.
- Throughput medido: 246,79 tok/s en razonamiento matemático, 120,01 tok/s en tool calling y 121,04 tok/s en generación de blog largo, sobre M5 Max de 64 GB.
- Sampling recomendado: modo thinking/agente con `temperature=0.75 (0,7-0,8)`, `top_p=0.90`, `top_k=20`, `repetition_penalty=1.05 (1,05-1,08)`, `presence_penalty=0.7 (0,6-0,8)`; modo no-thinking con `temperature=0.70`, `top_p=0.80`, `top_k=20`.

## Comparativa con modelos similares

| Modelo | Parametros | Cuantizacion | Almacenamiento | Residente (SSD offload) | Licencia | Formato |
|---|---|---|---|---|---|---|
| Swift-Qwen4-35B-A3B-Multilingual-Fix-MLX-Splash-oQ5e-mtp (este) | ~35B totales / ~3B activos | 5-bit MoE + 8-bit tronco | ~39,1 GiB | ~24,7 GiB | Apache 2.0 | MLX |
| Swift-Qwen4-35B-A3B-Multilingual-Fix-MLX-Splash-4bit | ~35B totales / ~3B activos | 4-bit MoE + 8-bit tronco | ~33,0 GiB | ~20,9 GiB | Apache 2.0 | MLX |
| Swift-Qwen4-35B-A3B-Multilingual-Fix-MLX-Splash-oQ8e-mtp | ~35B totales / ~3B activos | 8-bit MoE + 8-bit tronco | ~57,8 GiB | ~36,3 GiB | Apache 2.0 | MLX |
| ukisai/Swift-Qwen4-35B-A3B (base) | ~35B totales / ~3B activos | BF16 | no disponible | no disponible | no disponible | safetensors |

Las tres variantes del mismo autor difieren únicamente en la precisión de los expertos MoE enrutados (4, 5 u 8 bits) y en el espacio en disco y memoria residente resultante. El modelo base `ukisai/Swift-Qwen4-35B-A3B` en BF16 sirve como referencia de precisión sin cuantizar.

## Limitaciones y advertencias

- El recuento de parámetros (~35B totales, ~3B activos) procede de la nomenclatura del modelo y está marcado como no verificado por el propio repositorio; no debe inferirse el tamaño de los pesos ni la VRAM a partir de él.
- La longitud de contexto no está documentada en la información disponible.
- Los idiomas soportados no están listados formalmente; los tags mencionan `korean` y `multilingual-fix`, pero no hay una lista verificada.
- El modelo está empaquetado exclusivamente en formato MLX y depende de oMLX y Splash; no se indica compatibilidad con ecosistemas estándar como vLLM o llama.cpp.
- Requiere `trust_remote_code: true` en oMLX, lo que implica ejecutar código no verificado del repositorio.
- El autor recomienda activar `qwen4_ple_ssd_offload` en Mac de 64 GB para evitar agotar la memoria residente; sin esta opción el consumo de ~39,1 GiB puede ser problemático en equipos de 36-48 GB.
- El sampling anti-bucle recomendado (`temperature=0.75`, `top_p=0.90`, `repetition_penalty=1.05`, `presence_penalty=0.7`) sugiere que el modelo puede entrar en bucles de repetición con configuración por defecto.
- Los benchmarks publicados son mediciones del autor en un único equipo (M5 Max 64 GB) con un runtime concreto (oMLX 0.8.6rc1 + Splash 1.7.6 + DFlash2); no son comparables con benchmarks estándar ni verificables de forma independiente.
- El repositorio tiene 109 descargas y 0 likes, lo que indica una validación comunitaria muy limitada.
- Riesgo de alucinación: no se han publicado evaluaciones de fiabilidad factual.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero los modelos base y los LoRA de origen pueden tener condiciones propias no reflejadas en esta ficha.

## Enlaces

- Repositorio principal: https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-Multilingual-Fix-MLX-Splash-oQ5e-mtp
- Variante 4-bit: https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-Multilingual-Fix-MLX-Splash-4bit
- Variante oQ8e-mtp: https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-Multilingual-Fix-MLX-Splash-oQ8e-mtp
- Modelo base Swift: https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B
- Esqueleto MLX: https://huggingface.co/mlx-community/Swift-Qwen4-35B-A3B-oQ5e-mtp
- LoRA de corrección de tronco: https://huggingface.co/Baguvics/Qwen4-35B-A3B-langleak-fix-LoRA
- LoRA de corrección de `lm_head`: https://huggingface.co/LPFchan/Qwen4-35B-A3B-Multilingual-Fix-LoRA
