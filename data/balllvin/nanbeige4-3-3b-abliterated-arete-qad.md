# balllvin/Nanbeige4.3-3B-Abliterated-Arete-QAD

## Resumen

Nanbeige4.3-3B Abliterated Arete QAD es una destilación con cuantización consciente (Quantization-Aware Distillation, QAD) del modelo `balllvin/Nanbeige4.3-3B-Abliterated-Arete`, que a su vez es una versión "abliterated" (sin rechazo) del modelo base Nanbeige4.3-3B. El autor, `balllvin`, aplica 3,15 millones de tokens de destilación KL sobre vocabulario completo contra el profesor BF16 congelado para que los pesos cuantizados a 4 bits funcionen correctamente con caché KV de 4 bits.

La relevancia de esta variante radica en que Nanbeige4.3-3B utiliza una arquitectura de transformer con bucles (22 capas físicas ejecutadas dos veces, 44 capas lógicas), lo que amplifica el error de la cuantización agresiva. Sin QAD, la combinación de pesos de 4 bits y KV de 4 bits degrada la coincidencia top-1 con BF16 hasta el 74,08 % en WikiText-24. Tras el proceso QAD, el autor reporta una mejora de +5,80 puntos porcentuales en esa métrica y una reducción de la perplejidad en `llama.cpp` del 21,0 %, alcanzando 24,27 PPL con `Q4_K_M` + KV `q4_0`.

El repositorio distribuye pesos BF16 en safetensors, builds GGUF verificados (`Q4_K_M`, `Q6_K`, `Q8_0`) y un build MLX separado. Está orientado a GPUs de 8 GB de VRAM y portátiles Apple Silicon, con licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con bucles (looped transformer): 22 capas físicas ejecutadas dos veces, 44 capas lógicas |
| Parametros totales | 4.169.800.704 (según metadatos del Hub) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | Hasta 96K en 8 GB de VRAM con KV de 4 bits; 256K con KV `nvfp4` en el motor nativo `mac/` (20,7 GB) |
| Tipos de cuantizacion | GGUF: `Q4_K_M`, `Q6_K`, `Q8_0`; MLX: mixta 4/6 bits (`g64`, 4,919 bpw); KV cache: `q4_0`, `nvfp4`, `f16` |
| Idiomas soportados | Inglés (en), chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (BF16), GGUF, MLX |

## Arquitectura y entrenamiento

El modelo se basa en un transformer con bucles: 22 capas físicas que se ejecutan dos veces, dando lugar a 44 capas lógicas. Esta característica arquitectónica es central para entender el proceso de cuantización, ya que el apilamiento de capas amplifica el error acumulado de la cuantización simétrica de 4 bits tanto en pesos como en caché KV. El vocabulario oficial tiene 166.144 tokens.

El entrenamiento QAD consistió en 3,15 millones de tokens (192 pasos de optimizador) de destilación KL sobre vocabulario completo contra el profesor BF16 congelado `balllvin/Nanbeige4.3-3B-Abliterated-Arete`. El objetivo era que el modelo cuantizado a 4 bits con KV de 4 bits mantuviera la fidelidad del profesor. Los resultados reportados: la coincidencia top-1 con BF16 sube de 74,08 % a 79,88 % en WikiText-24 (KL de 0,2941 a 0,1789) y de 72,72 % a 77,64 % en ventanas de 2.048 tokens (KL de 0,5040 a 0,3284). El autor señala que la coincidencia top-1 no alcanza el 97 % porque 44 capas apiladas de cuantización simétrica de 4 bits imponen un techo de ~81,4 % en BF16+KV4.

## Capacidades

- Generación de texto conversacional en inglés y chino.
- Razonamiento y generación de código (capacidades heredadas del modelo base Nanbeige4.3-3B, no detalladas en la model card).
- Soporte de tool calling / function calling: no disponible explícitamente en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible explícitamente en la información proporcionada.
- Capacidades multilingües limitadas a inglés y chino.
- Modo "abliterated": el modelo ha sido modificado para eliminar mecanismos de rechazo, lo que permite respuestas sin filtros de seguridad por defecto.
- Inferencia optimizada para cuantización de 4 bits en pesos y caché KV, con motores nativos para Apple Silicon (Metal 4 NAX + DFlash2) y Vulkan para AMD RX 580.
- Contexto extenso: hasta 96K en 8 GB de VRAM y 256K con KV `nvfp4` en el motor nativo de Mac.

## Casos de uso

- Asistente conversacional local en portátil Apple Silicon: el modelo cabe en 2,40 GiB con `Q4_K_M` y ofrece 184,85 tok/s en `C=1` con el motor nativo `mac/`, lo que permite desplegar un chatbot privado sin conexión a la nube.
- Atención al cliente automatizada en inglés y chino: la ventana de contexto de hasta 96K en 8 GB de VRAM permite gestionar conversaciones multi-turno largas con historial extenso y documentación de referencia.
- Generación de código en entornos con GPU de gama media: con 2,40 GiB de pesos `Q4_K_M` y KV de 4 bits, el modelo cabe en una RTX 3060/4060 de 8 GB y puede integrarse en pipelines locales de autocompletado o revisión de código.
- Procesamiento de documentos largos en chino e inglés: la combinación de contexto extendido (hasta 256K con KV `nvfp4`) y cuantización de 4 bits permite resumir o extraer información de documentos extensos en hardware consumer.
- Despliegue en GPU AMD RX 580 de 8 GB: el motor Vulkan `pc/` del repositorio `Balllvin/nanbeige-infer` permite ejecutar el modelo con 36,4 tok/s en `C=1` y contexto de 64K, un escenario habitualmente excluido por falta de soporte CUDA.
- Investigación sobre cuantización consciente (QAD): el repositorio incluye pesos BF16 maestros y builds GGUF verificados, lo que permite reproducir y extender experimentos de destilación con cuantización de 4 bits en arquitecturas con bucles.
- Servidor HTTP local para aplicaciones de terceros: el motor nativo `mac/` reporta 568,9 tok/s con `C=32` en HTTP, adecuado para servir múltiples peticiones concurrentes desde Open WebUI, Continue o el terminal.

## Benchmarks y rendimiento

Resultados de paridad 4-bit peso + 4-bit KV frente al profesor BF16 congelado (evaluación sobre WikiText-24 y contexto largo multi-dominio de 2.048 tokens, disjunto del entrenamiento):

| Conjunto y modo de cuantización | Top-1 pre-QAD | Top-1 post-QAD (3,15M tok) | Delta Top-1 | Top-5 pre-QAD | Top-5 post-QAD | KL pre-QAD | KL post-QAD | Reducción KL |
|---|---|---|---|---|---|---|---|---|
| WikiText-24 | 74,08 % | 79,88 % | +5,80 pp | no disponible | no disponible | 0,2941 | 0,1789 | 39,2 % |
| 2.048 tokens | 72,72 % | 77,64 % | +4,92 pp | no disponible | no disponible | 0,5040 | 0,3284 | 34,8 % |

Perplejidad en `llama.cpp` (`-fa on -ctk q4_0 -ctv q4_0`):

| Configuración | PPL WikiText-24 |
|---|---|
| `Q4_K_M` + `q4_0` KV pre-QAD | 30,7125 |
| `Q4_K_M` + `q4_0` KV post-QAD | 24,2704 |
| `Q4_K_M` + `f16` KV post-QAD | 24,3284 |
| `Q8_0` + `f16` KV (referencia) | 23,7129 |
| `Q4_0` simétrico (no recomendado) | 30,63 |

Rendimiento de inferencia reportado por el autor:

| Motor y configuración | Throughput |
|---|---|
| `mac/` Metal 4 NAX, `C=1` | 184,85 tok/s |
| `mac/` HTTP `C=32` | 568,9 tok/s |
| `mac/` prefill 32K | 733,7 tok/s |
| `mlx-lm` `C=1` (2,81 GB RAM con KV `g32` de 4 bits) | 58,13 tok/s |
| `pc/` Vulkan RX 580, `C=1` | 36,4 tok/s |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: 2,40 GiB con `Q4_K_M`, 3,19 GiB con `Q6_K`, 4,13 GiB con `Q8_0`, 7,77 GiB con BF16 safetensors.
- GPU recomendadas: RTX 3060/4060 de 8 GB, AMD RX 580 de 8 GB (Vulkan), GPUs de portátil con 8 GB; para `Q8_0` se recomienda 12+ GB.
- Cabe en GPU consumer: sí, en GPUs de 8 GB con `Q4_K_M` y KV de 4 bits; también en Apple Silicon con 20,7 GB de RAM para contexto de 256K con KV `nvfp4`.
- Opciones de despliegue: `llama.cpp` (`llama-server -ngl 99 -c 32768 -fa 1 -ctk q4_0 -ctv q4_0 --jinja`), motor nativo `Balllvin/nanbeige-infer` (rutas `mac/` y `pc/`), `mlx-lm` (`mlx_lm.server --model balllvin/Nanbeige4.3-3B-Abliterated-Arete-QAD-MLX --trust-remote-code --kv-bits 4 --kv-group-size 32`).
- Latencia y throughput estimados: 184,85 tok/s en `C=1` con motor nativo Mac; 568,9 tok/s HTTP con `C=32`; 36,4 tok/s en RX 580; 58,13 tok/s con `mlx-lm` estándar.
- Contexto máximo por hardware: 1x64K a 1x96K en 8 GB de VRAM con KV de 4 bits; 256K en 20,7 GB con KV `nvfp4`.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Nanbeige4.3-3B Abliterated Arete QAD | 4,17B (3B nominales) | Hasta 96K en 8 GB; 256K con `nvfp4` | Apache 2.0 | Hugging Face (GGUF, MLX, safetensors) |
| balllvin/Nanbeige4.3-3B-Abliterated-Arete (profesor BF16) | 4,17B | no disponible | Apache 2.0 | Hugging Face |
| balllvin/Nanbeige4.3-3B-Abliterated-Arete-QAD-MLX | 4,17B | no disponible | Apache 2.0 | Hugging Face (MLX mixto 4/6 bits) |
| Nanbeige4.3-3B (base original) | ~3B | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks comparativos con modelos de la misma categoría (como Qwen2.5-3B o Llama-3.2-3B) en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: el proceso "abliterated" elimina los mecanismos de rechazo del modelo base, lo que puede producir respuestas inapropiadas o sin filtros de seguridad en producción.
- Riesgo de alucinación: no se han publicado evaluaciones de fidelidad factual; el modelo es una destilación cuantizada, con la consiguiente pérdida de fidelidad frente al profesor BF16.
- Limitaciones de contexto o idioma: solo inglés y chino; el contexto máximo depende del hardware y del modo de cuantización KV (96K en 8 GB, 256K solo con KV `nvfp4` en 20,7 GB).
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero la modificación "abliterated" puede plantear riesgos de cumplimiento en aplicaciones con requisitos de moderación.
- Caveat importante: el autor advierte explícitamente de que la coincidencia top-1 con BF16 no alcanza el 97 % (techo de ~81,4 % por las 44 capas apiladas de cuantización simétrica de 4 bits) y que `Q4_0` simétrico degrada a 30,63 PPL; debe usarse `Q4_K_M` y no `Q4_0`.
- El modelo requiere `trust_remote_code` en transformers y depende de motores específicos (`nanbeige-infer`, `mlx-lm`) para obtener el rendimiento reportado.
- No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) que permitan comparar objetivamente con alternativas.

## Enlaces

- Hugging Face: https://huggingface.co/balllvin/Nanbeige4.3-3B-Abliterated-Arete-QAD
- Modelo base (profesor BF16): https://huggingface.co/balllvin/Nanbeige4.3-3B-Abliterated-Arete
- Build MLX: https://huggingface.co/balllvin/Nanbeige4.3-3B-Abliterated-Arete-QAD-MLX
- Motor de inferencia nativo: https://github.com/Balllvin/nanbeige-infer
- Ruta Mac del motor: https://github.com/Balllvin/nanbeige-infer/tree/main/mac
- Ruta PC (Vulkan RX 580): https://github.com/Balllvin/nanbeige-infer/tree/main/pc
