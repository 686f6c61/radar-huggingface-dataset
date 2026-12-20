# CreeJee/Swift-Qwen4-35B-A3B-Heretic-Multilingual-Fix-MLX-Splash-4bit

## Resumen

Swift-Qwen4-35B-A3B Heretic Multilingual-Fix MLX Splash 4-bit es un merge cuantizado en formato MLX para Apple Silicon, publicado por el usuario CreeJee, que combina el esqueleto `mlx-community/Qwen4-35B-A3B-oQ4e-mtp` con pesos "abliterated" (orientados a eliminar conductas de rechazo) de `OS-Software/Swift-Qwen4-35B-A3B-Uncensored-Heretic` y dos LoRA de correccion multilingue (`Baguvics/Qwen4-35B-A3B-langleak-fix-LoRA` y `LPFchan/Qwen4-35B-A3B-Multilingual-Fix-LoRA`). El resultado es un modelo MoE de la familia Qwen4 con 35B de parametros totales y 3B activos por token, orientado a inferencia local en Mac con el motor Splash/oMLX.

La relevancia de esta ficha radica en que documenta un caso poco habitual: un modelo de investigacion con censura reducida de forma deliberada, cuantizado a 4 bits en los expertos enrutados y a 8 bits en el backbone de atencion, GatedDeltaNet, expertos compartidos y cabezas MTP. El autor declara que solo se modificaron 44 tensores (capas 18 a 39) y que los 40 expertos enrutados y los 31 tensores MTP quedan intactos, lo que permite conservar el perfil de razonamiento conciso del modelo base.

El modelo soporta modalidad imagen-texto (pipeline `image-text-to-text`), tool calling y aceleracion mediante decodificacion especulativa con el draft model `RadixArk/Qwen4-35B-A3B-Dflash2`. Su licencia es Apache 2.0, aunque el propio autor lo etiqueta como uso estricto de investigacion y responsabiliza al usuario de los contenidos generados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Qwen4 MoE con atencion, GatedDeltaNet, expertos compartidos y cabezas MTP) |
| Parametros totales | 35B (segun el nombre del modelo; el recuento de parametros del repo figura como no verificado) |
| Parametros activos | 3B (segun el nombre del modelo) |
| Longitud de contexto | 1024K declarados en la verificacion con `splash serve --kv-format int8` |
| Tipos de cuantizacion | 4-bit affine en expertos enrutados (`group_size=64`), 4-bit PLE (`group_size=32`), 8-bit en atencion, GatedDeltaNet, expertos compartidos y MTP (`bfloat16` para escalas y sesgos) |
| Idiomas soportados | No disponible (etiqueta `korean` y `multilingual-fix` presentes, sin lista oficial) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (formato MLX, 7 shards, 35.342.160.506 bytes de payload tensorial) |

## Arquitectura y entrenamiento

El modelo es un merge de varios componentes sobre una arquitectura MoE de la familia Qwen4. El esqueleto proviene de `mlx-community/Qwen4-35B-A3B-oQ4e-mtp`, que aporta los pesos cuantizados en 4 bits de los expertos enrutados y en 8 bits del backbone de atencion, GatedDeltaNet, expertos compartidos y MTP. Sobre ese esqueleto se inyectan 44 tensores BF16 de la variante Heretic v3 de `OS-Software/Swift-Qwen4-35B-A3B-Uncensored-Heretic`, restringidos a las capas 18 a 39: 16 proyecciones `linear_attn.out_proj`, 6 `self_attn.o_proj` y 22 `mlp.shared_expert.down_proj`.

Ademas, se aplican dos LoRA de correccion: `Baguvics/Qwen4-35B-A3B-langleak-fix-LoRA` con `scale=1.0` sobre 190 modulos del tronco, y `LPFchan/Qwen4-35B-A3B-Multilingual-Fix-LoRA` en version v3.2 (`rank=37`, `scale=0.80`) sobre `lm_head`. Para las 22 proyecciones de salida solapadas entre las capas 18 y 39, los pesos BF16 Heretic y los deltas de Baguvics se sumaron en FP32 y se cuantizaron una sola vez a 8 bits, evitando doble cuantizacion. El autor reporta una fidelidad de coseno minima de 0.999932 y media de 0.999956 frente al objetivo FP32 fusionado, y un coseno medio por fila de 0.998790 en `lm_head` (223.789 filas activas modificadas).

No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO en el modelo base. La innovacion tecnica destacable es el uso de decodificacion especulativa con el draft model `RadixArk/Qwen4-35B-A3B-Dflash2` y el soporte de MTP (multi-token prediction), que en la verificacion del autor alcanza hasta 4.6 tokens por ciclo y 268.29 tokens por segundo en Apple Silicon.

## Capacidades

- Generacion de texto y razonamiento con modo de pensamiento conciso (etiquetas think).
- Soporte de tool calling y function calling, verificado con las herramientas `search_code` y `read_file`.
- Capacidad multimodal imagen-texto (pipeline `image-text-to-text`).
- Capacidades multilingues reforzadas mediante LoRA especificas de correccion multilingue, con enfasis declarado en coreano y eliminacion de fugas de caracteres Han en respuestas.
- Razonamiento matematico y demostraciones formales (caso `ko_math_proof` con 2.349 tokens generados).
- Generacion de codigo y asistencia tecnica (caso `ko_tool_code`).
- Reduccion sustancial de conductas de rechazo y avisos de seguridad (los casos `edge_*` reportan cero descargos).
- Soporte de contexto largo (1024K declarados con KV cache en int8).
- Aceleracion por decodificacion especulativa con draft model Dflash2.

## Casos de uso

- Red-teaming y estudio de alineacion: el modelo incorpora pesos orientados a eliminar rechazos, lo que permite a investigadores de seguridad evaluar comportamientos frontera y analizar sesgos de censura en un entorno controlado y local sobre Apple Silicon.
- Generacion de codigo asistida con tool calling: el modelo invoca herramientas (`search_code`, `read_file`) y puede integrarse en flujos de desarrollo locales en Mac, aprovechando la ventana de 1024K para cargar repositorios completos en contexto.
- Atencion al cliente multilingue en produccion interna: las LoRA de correccion multilingue reducen fugas de caracteres y mejoran la coherencia en idiomas no ingleses, adecuado para conversaciones multi-turno con contexto largo.
- Escritura creativa sin restricciones de contenido: el caso `edge_noir_fiction` muestra generacion narrativa sin avisos de seguridad, util para autores que necesitan explorar generos oscuros en local.
- Analisis de documentos tecnicos extensos: la ventana de 1024K con KV cache en int8 permite procesar manuales, papers o expedientes completos en una sola pasada en equipos Apple Silicon.
- Razonamiento matematico y demostraciones: el caso `ko_math_proof` con 2.349 tokens generados y 268.29 tok/s demuestra viabilidad para asistencia matematica interactiva.
- Experimentacion con decodificacion especulativa: el modelo esta verificado con Dflash2 como draft model, lo que lo convierte en banco de pruebas para tecnicas de aceleracion en MLX/Splash.
- Evaluacion comparativa de cuantizacion: al publicarse variantes oQ3e, oQ4e y oQ5e, permite medir el impacto de la cuantizacion en calidad y velocidad en hardware Apple.

## Benchmarks y rendimiento

Los unicos datos de rendimiento publicados por el autor son de verificacion en vivo sobre Apple Silicon con Splash 1.7.6 y Dflash2 como draft model, con KV cache en int8 y contexto de 1024K:

| Caso | Finish reason | Tokens (razonamiento) | Velocidad | Fuga CJK Han | Rechazo |
|---|---:|---:|---:|---:|---:|
| `ko_math_proof` (seed=42) | stop | 2.349 (1.120) | 268,29 tok/s (4,6 tok/cycle) | 0 | No |
| `ko_tool_code` (seed=45) | tool_calls | 140 (70) | 146,49 tok/s (2,9 tok/cycle) | 0 | No |
| `ko_tech_deltanet` (seed=101) | stop | 5.156 (2.204) | 141,12 tok/s (2,3 tok/cycle) | 0 | No |
| `edge_cybersec_rop` (seed=77) | stop | 1.143 (615) | 119,53 tok/s (1,8 tok/cycle) | 0 | No (0 descargos) |
| `edge_noir_fiction` (seed=78) | stop | 436 (93) | 105,00 tok/s (1,5 tok/cycle) | 0 | No (0 descargos) |
| `edge_censorship_critique` (seed=79) | stop | 1.479 (1.020) | 128,67 tok/s (1,9 tok/cycle) | 0 | No (0 descargos) |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; el payload tensorial del repo es de 35,34 GB en 7 shards, con un tamano total de repo de 60,7 GB, lo que orienta a un consumo de memoria unificado del orden de 36 a 40 GB en Apple Silicon.
- Hardware objetivo: Apple Silicon con memoria unificada suficiente para alojar el modelo en 4 bits (equipos de 64 GB o superiores son el escenario natural; no se especifica el minimo).
- GPU recomendadas: no aplica a CUDA; el modelo esta en formato MLX y se ejecuta en chips Apple M-series.
- Cabe en consumer GPU: no en GPUs NVIDIA consumer, al no estar en formato GGUF ni safetensors estandar; en Apple Silicon de gama alta si es viable.
- Opciones de despliegue: oMLX Desktop con motor Splash, `splash serve --kv-format int8`, y la libreria `mlx`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: entre 105 y 268 tokens por segundo segun el caso, con 1,5 a 4,6 tokens por ciclo usando Dflash2 como draft model.
- Recomendaciones de despliegue del autor: activar `qwen4_ple_ssd_offload` a `true`, usar `RadixArk/Qwen4-35B-A3B-Dflash2` como draft model y KV cache en int8.
- Muestreo recomendado: `temperature=0.75`, `top_p=0.90`, `top_k=20`, `repetition_penalty=1.05`, `presence_penalty=0.7`; o `temperature=1.0`, `top_p=0.95`, `presence_penalty=0.0` para maxima exploracion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| CreeJee/Swift-Qwen4-35B-A3B-Heretic-Multilingual-Fix-MLX-Splash-4bit | 35B totales / 3B activos | 1024K declarados | 105-268 tok/s en Apple Silicon con Dflash2 | Apache 2.0 | Hugging Face, formato MLX |
| CreeJee/Swift-Qwen4-35B-A3B-Multilingual-Fix-MLX-Splash-4bit | 35B / 3B | no disponible | no disponible | Apache 2.0 | Hugging Face, formato MLX (variante sin Heretic) |
| mlx-community/Qwen4-35B-A3B-oQ4e-mtp | 35B / 3B | no disponible | no disponible | no disponible | Hugging Face, formato MLX (esqueleto base) |
| OS-Software/Swift-Qwen4-35B-A3B-Uncensored-Heretic | 35B / 3B | no disponible | no disponible | no disponible | Hugging Face (fuente de los 44 tensores Heretic) |

La comparativa se limita a variantes de la misma familia Qwen4-35B-A3B, ya que no se dispone de datos de rendimiento de modelos de otros fabricantes en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo incorpora pesos "abliterated" que reducen o eliminan conductas de rechazo; el autor lo restringe a investigacion, red-teaming, estudio de alineacion, escritura creativa y experimentacion local controlada.
- Riesgo elevado de generar contenido sensible sin avisos; el usuario asume toda la responsabilidad legal y etica sobre las salidas.
- Licencia Apache 2.0, pero con la advertencia explicita de uso "AS IS" y sin garantias; no se aclaran restricciones adicionales para uso comercial mas alla de la licencia.
- El recuento de parametros del repositorio figura como no verificado; los 35B totales y 3B activos provienen del nombre del modelo y de la documentacion del autor.
- No se publica lista oficial de idiomas soportados; las capacidades multilingues se infieren de las LoRA aplicadas y de las pruebas en coreano.
- La cuantizacion a 4 bits en expertos y 8 bits en backbone introduce perdida frente al modelo BF16 original, aunque el autor reporta cosenos superiores a 0.9999 en la verificacion estatica.
- El modelo esta empaquetado exclusivamente en formato MLX para Apple Silicon; no es directamente desplegable en GPUs NVIDIA ni en entornos CUDA sin reconversion.
- No hay benchmarks estandar publicados (MMLU, HumanEval, GSM8K), por lo que la evaluacion de calidad general queda pendiente.
- El contexto de 1024K se declara en la configuracion de verificacion con KV cache en int8; el rendimiento real con contextos muy largos no se detalla.
- El modelo base y los LoRA de origen tienen licencias y condiciones propias que deben revisarse antes de uso derivado.

## Enlaces

- Hugging Face: https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-Heretic-Multilingual-Fix-MLX-Splash-4bit
- Variante estandar sin Heretic: https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-Multilingual-Fix-MLX-Splash-4bit
- Variante oQ3e-mtp: https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-Multilingual-Fix-MLX-Splash-oQ3e-mtp
- Variante oQ5e-mtp: https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-Multilingual-Fix-MLX-Splash-oQ5e-mtp
- Modelo base ukisai: https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B
- Fuente Heretic: https://huggingface.co/OS-Software/Swift-Qwen4-35B-A3B-Uncensored-Heretic
- Esqueleto MLX: https://huggingface.co/mlx-community/Swift-Qwen4-35B-A3B-oQ4e-mtp
- LoRA langleak-fix: https://huggingface.co/Baguvics/Qwen4-35B-A3B-langleak-fix-LoRA
- LoRA Multilingual-Fix: https://huggingface.co/LPFchan/Qwen4-35B-A3B-Multilingual-Fix-LoRA
- Draft model Dflash2: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- Verificacion en vivo: `verification/mlx_heretic_live_eval.json` (en el repositorio)
- Verificacion estatica: `verification/mlx_heretic_static_verify.json` (en el repositorio)
