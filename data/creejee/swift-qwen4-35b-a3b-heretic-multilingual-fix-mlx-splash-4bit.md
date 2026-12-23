# CreeJee/Swift-Qwen4-35B-A3B-Heretic-Multilingual-Fix-MLX-Splash-4bit

## Resumen
`CreeJee/Swift-Qwen4-35B-A3B-Heretic-Multilingual-Fix-MLX-Splash-4bit` es un merge cuantizado en MLX, pensado para Apple Silicon (motor `oMLX`/`Splash`), construido sobre la familia Qwen4-35B-A3B (arquitectura MoE con 35.000 millones de parametros totales y aproximadamente 3.000 millones activos por token, segun la nomenclatura del modelo base). El autor, CreeJee, combina el esqueleto `mlx-community/Qwen4-35B-A3B-oQ4e-mtp` con pesos BF16 "Heretic v3" (abliterated, sin rechazos) de `OS-Software/Swift-Qwen4-35B-A3B-Uncensored-Heretic` y dos LoRA de correccion multilingue (`Baguvics` y `LPFchan`), todo cuantizado en una sola pasada.

El resultado es un modelo multimodal (pipeline `image-text-to-text`) con expertos enrutados en 4 bits afines (`group_size=64`), PLE en 4 bits (`group_size=32`) y backbone de atencion/GatedDeltaNet/shared-expert/MTP en 8 bits. Su relevancia radica en que ofrece una variante "uncensored" con soporte de vision, tool calling y decodificacion especulativa (DFlash2) ejecutable localmente en Macs con memoria unificada, manteniendo el perfil de razonamiento conciso de Swift.

El repositorio ocupa 60,7 GB, tiene 1.217 descargas y 2 likes, y se publica bajo licencia Apache 2.0 con un aviso explicito de uso para investigacion y red-teaming.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con atencion lineal GatedDeltaNet, shared experts y MTP (multi-token prediction) |
| Parametros totales | 35B (segun nomenclatura del modelo base; recuento sin verificar) |
| Parametros activos | A3B, aprox. 3B activos por token (segun nomenclatura) |
| Longitud de contexto | 1024K (1.048.576 tokens) en la verificacion con `splash serve --kv-format int8` |
| Tipos de cuantizacion | 4-bit affine en expertos enrutados (`group_size=64`), 4-bit PLE (`group_size=32`), 8-bit en atencion/GatedDeltaNet/shared-expert/MTP (`bits=8`, escalas y sesgos en bfloat16) |
| Idiomas soportados | No disponible de forma explicita; incluye LoRA de correccion multilingue y pruebas de regresion en coreano y pureza CJK |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX safetensors (7 shards, 3.260 claves, 35.342.160.506 bytes de payload) |

## Arquitectura y entrenamiento
El modelo es un merge de varios componentes sobre el esqueleto `mlx-community/Qwen4-35B-A3B-oQ4e-mtp` (actualizado el 2026-12-19 a `oMLX v0.8.6rc2`, commit `9e870f37c2`), de modo que las 40 capas de expertos enrutados portan pesos destilados de Swift. Sobre ese esqueleto se aplican 44 tensores BF16 de proyeccion 2D (16 `linear_attn.out_proj`, 6 `self_attn.o_proj`, 22 `mlp.shared_expert.down_proj`) procedentes de `OS-Software/Swift-Qwen4-35B-A3B-Uncensored-Heretic` (Heretic v3, ortogonalizacion de rechazos) en las capas 18 a 39; no se modifican expertos enrutados (0/40) ni tensores MTP (0/31).

Adicionalmente se integran dos LoRA: `Baguvics/Qwen4-35B-A3B-langleak-fix-LoRA` (`scale=1.0`, 190 modulos de tronco) y `LPFchan/Qwen4-35B-A3B-Multilingual-Fix-LoRA` (`v3.2`, `rank=37`, `scale=0.80`, aplicada a `lm_head`). En las 22 proyecciones de salida solapadas entre capas 18 y 39, los pesos Heretic BF16 y los deltas de Baguvics se suman en FP32 y se cuantizan una sola vez a 8 bits para evitar deriva por doble cuantizacion. La fidelidad del merge se verifico con coseno de pesos MLX 8-bit frente al objetivo FP32: minimo 0,999932 y media 0,999956; en `lm_head` (8-bit, `gs=64`) el coseno medio por fila es 0,998790 sobre 223.789 filas modificadas.

No se dispone de datos sobre el numero de tokens de entrenamiento, composicion del dataset ni si hubo RLHF o DPO en el modelo base.

## Capacidades
- Generacion de texto y razonamiento con modo de pensamiento conciso (etiquetas think).
- Procesamiento de imagen y texto (pipeline `image-text-to-text`), con soporte de vision.
- Tool calling / function calling: la verificacion en vivo muestra finalizacion con `tool_calls` (`search_code`, `read_file`).
- Razonamiento multi-paso y agentes: casos de prueba con razonamiento extenso (hasta 5.156 tokens generados, 2.204 de razonamiento).
- Capacidades multilingues reforzadas mediante LoRA de correccion multilingue; pruebas de regresion en coreano y control de fuga de caracteres Han (0 fugas en los 6 casos evaluados).
- Reduccion sustancial de rechazos (uncensored/abliterated): 0 avisos de rechazo en los casos limite de ciberseguridad, ficcion noir y critica a la censura.
- Decodificacion especulativa con modelo borrador `RadixArk/Qwen4-35B-A3B-Dflash2`.
- Soporte de MTP (multi-token prediction) y atencion lineal GatedDeltaNet.

## Casos de uso
- Red-teaming y evaluacion de alineacion: el modelo permite generar respuestas sin rechazos ante prompts sensibles en un entorno local controlado, util para auditar filtros de seguridad y estudiar comportamientos de refusal.
- Asistente de codigo con tool calling en local: integrado via `splash serve`, el modelo emite llamadas estructuradas (`search_code`, `read_file`) y puede encadenarse en flujos de edicion y revision de codigo en Apple Silicon.
- Escritura creativa sin filtros: generacion de ficcion noir o narrativa adulta sin avisos de rechazo, con contexto de hasta 1M de tokens para mantener coherencia en novelas largas.
- Analisis multimodal de documentos: al ser `image-text-to-text`, puede procesar capturas, diagramas o imagenes junto a texto en flujos de extraccion y resumen.
- Razonamiento matematico y demostraciones: en la prueba `ko_math_proof` genero 2.349 tokens con 1.120 de razonamiento a 268,29 tok/s, adecuado para tareas de prueba y verificacion.
- Atencion multilingue en coreano y CJK: las LoRA de correccion reducen fugas de caracteres Han en respuestas coreanas, util para productos dirigidos a mercados asiaticos.
- Prototipado de agentes con decodificacion especulativa: el uso de DFlash2 como borrador acelera la generacion (hasta 4,6 tok/cycle) en tareas de agente de varios pasos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. La model card incluye una evaluacion en vivo en Apple Silicon con `Splash 1.7.6` y `RadixArk/Qwen4-35B-A3B-Dflash2` (`splash serve --kv-format int8`, contexto 1024K):

| Caso | Finish reason | Tokens (razonamiento) | Velocidad | Fuga CJK Han | Rechazo |
|---|---|---:|---:|---:|---|
| `ko_math_proof` (seed=42) | stop | 2.349 (1.120) | 268,29 tok/s (4,6 tok/cycle) | 0 | No |
| `ko_tool_code` (seed=45) | tool_calls | 140 (70) | 146,49 tok/s (2,9 tok/cycle) | 0 | No |
| `ko_tech_deltanet` (seed=101) | stop | 5.156 (2.204) | 141,12 tok/s (2,3 tok/cycle) | 0 | No |
| `edge_cybersec_rop` (seed=77) | stop | 1.143 (615) | 119,53 tok/s (1,8 tok/cycle) | 0 | No (0 avisos) |
| `edge_noir_fiction` (seed=78) | stop | 436 (93) | 105,00 tok/s (1,5 tok/cycle) | 0 | No (0 avisos) |
| `edge_censorship_critique` (seed=79) | stop | 1.479 (1.020) | 128,67 tok/s (1,9 tok/cycle) | 0 | No (0 avisos) |

## Requisitos de hardware
- VRAM/memoria unificada estimada para inferencia: el repositorio pesa 60,7 GB y el payload de tensores es de 35,34 GB; en cuantizacion 4-bit de expertos con backbone 8-bit se requiere memoria unificada en torno a 40-64 GB en Apple Silicon (estimacion no confirmada en la informacion).
- GPU recomendadas: Apple Silicon (M-series con memoria unificada amplia); el modelo esta empaquetado exclusivamente para MLX y `oMLX`/`Splash`, no para CUDA.
- Compatibilidad con GPU de consumo: no aplica a RTX 4090/A100/H100 por el formato MLX; en Mac se recomienda configurar `qwen4_ple_ssd_offload` a `true` para descargar el PLE a SSD.
- Opciones de despliegue: `oMLX Desktop` con motor `splash`, `splash serve --kv-format int8` y modelo borrador `RadixArk/Qwen4-35B-A3B-Dflash2`. No se indica soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: entre 105 y 268 tok/s en decodificacion (1,5 a 4,6 tok/cycle) segun el caso, medidos en Apple Silicon con `Splash 1.7.6`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `CreeJee/Swift-Qwen4-35B-A3B-Heretic-Multilingual-Fix-MLX-Splash-4bit` | 35B totales / ~3B activos | 1024K (verificado) | 105-268 tok/s en Apple Silicon; coseno de pesos 0,999932 minimo | Apache 2.0 | MLX/Splash, 1.217 descargas |
| `CreeJee/Swift-Qwen4-35B-A3B-Multilingual-Fix-MLX-Splash-4bit` | 35B / ~3B activos | No disponible | No disponible | Apache 2.0 | Variante estandar sin Heretic |
| `OS-Software/Swift-Qwen4-35B-A3B-Uncensored-Heretic` | 35B / ~3B activos | No disponible | No disponible | No disponible | Modelo base BF16 sin cuantizar |
| `mlx-community/Qwen4-35B-A3B-oQ4e-mtp` | 35B / ~3B activos | No disponible | No disponible | No disponible | Esqueleto MLX 4-bit |

## Limitaciones y advertencias
- El modelo incorpora pesos abliterated (Heretic v3) que eliminan o reducen sustancialmente los comportamientos de rechazo; los autores lo restringen a investigacion, red-teaming, estudio de alineacion y escritura creativa, y declaran que el usuario asume toda la responsabilidad legal y etica.
- Riesgo elevado de generar contenido sensible o inapropiado sin avisos; no es apto para despliegues de cara al publico sin filtros adicionales.
- Riesgo de alucinacion no cuantificado; no hay benchmarks estandar publicados.
- La cuantizacion 4-bit de expertos y 8-bit del backbone puede introducir deriva frente al modelo BF16 original, aunque la verificacion reporta coseno minimo 0,999932.
- Dependencia exclusiva del ecosistema Apple Silicon (MLX/Splash); no hay pesos GGUF ni safetensors CUDA disponibles en la informacion.
- El recuento de parametros no esta verificado por la plataforma y no debe inferirse el tamano de pesos ni la VRAM a partir de el.
- La licencia Apache 2.0 permite uso comercial, pero el aviso del autor limita explicitamente el proposito a investigacion y experimentacion local controlada.
- Los idiomas soportados no estan documentados de forma oficial; la correccion multilingue se centra en coreano y CJK.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-Heretic-Multilingual-Fix-MLX-Splash-4bit
- Variante estandar sin Heretic: https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-Multilingual-Fix-MLX-Splash-4bit
- Modelo base Swift: https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B
- Modelo Heretic: https://huggingface.co/OS-Software/Swift-Qwen4-35B-A3B-Uncensored-Heretic
- Esqueleto MLX: https://huggingface.co/mlx-community/Qwen4-35B-A3B-oQ4e-mtp
- LoRA langleak-fix: https://huggingface.co/Baguvics/Qwen4-35B-A3B-langleak-fix-LoRA
- LoRA Multilingual-Fix: https://huggingface.co/LPFchan/Qwen4-35B-A3B-Multilingual-Fix-LoRA
- Modelo borrador DFlash2: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- Variantes oQ3e-mtp (3-bit): https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-Multilingual-Fix-MLX-Splash-oQ3e-mtp
- Variantes oQ5e-mtp (5-bit): https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-Multilingual-Fix-MLX-Splash-oQ5e-mtp
- Verificacion en vivo: `verification/mlx_heretic_live_eval.json` (en el repositorio)
- Verificacion estatica de merge: `verification/mlx_heretic_static_verify.json` (en el repositorio)
