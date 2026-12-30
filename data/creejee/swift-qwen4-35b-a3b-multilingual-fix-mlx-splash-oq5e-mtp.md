# CreeJee/Swift-Qwen4-35B-A3B-Multilingual-Fix-MLX-Splash-oQ5e-mtp

## Resumen

Swift-Qwen4-35B-A3B-Multilingual-Fix-MLX-Splash-oQ5e-mtp es un checkpoint cuantizado en formato MLX (5 bits en los expertos MoE, 8 bits en el tronco) derivado de la familia Swift-Qwen4-35B-A3B, un modelo de mezcla de expertos (MoE) multimodal de tipo image-text-to-text. El modelo publicado por CreeJee no es un entrenamiento original: es un merge quirúrgico que combina el esqueleto cuantizado de `mlx-community/Swift-Qwen4-35B-A3B-oQ5e-mtp` con los pesos BF16 de `ukisai/Swift-Qwen4-35B-A3B` y dos LoRA de corrección multilingüe (trunk y `lm_head`) de Baguvics y LPFchan, aplicadas en float32 antes de cuantizar.

El objetivo es corregir fugas de idioma (fragmentos en coreano, caracteres de reemplazo `\ufffd`) que aparecían en el modelo base, manteniendo una huella de disco de ~39,1 GiB y un consumo residente de ~24,7 GiB gracias al offload SSD de n-gramas (PLE). Está pensado para ejecutarse en Apple Silicon de 36–48 GB, con soporte de visión en BF16, decodificación especulativa MTP nativa y plantilla de chat incluida.

Es relevante porque demuestra una receta reproducible de merge+cuantización selectiva (sin doble cuantización, con métricas de fidelidad medidas por módulo) para publicar variantes depuradas de un MoE grande lista para inferencia local en macOS.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Qwen4 MoE) con Hybrid Attention/DeltaNet, GDN, QSA, shared expert y MTP (multi-token prediction) draft nativo |
| Parametros totales | 35B (según nomenclatura del checkpoint); recuento no verificado por el autor |
| Parametros activos | 3B (según nomenclatura del checkpoint); no verificado |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 5 bits (expertos MoE y PLE, group_size=32/64), 8 bits (tronco no experto, group_size=64), BF16 (visión y conv1d) |
| Idiomas soportados | no disponibles (el nombre indica corrección multilingüe; etiqueta explícita "korean") |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX safetensors (9 shards, ~42 GB de repo) |
| Libreria | MLX (`oMLX 0.8.6rc1` + `Splash 1.7.6`) |
| Pipeline | image-text-to-text |
| Tamano en disco | ~39,1 GiB |
| Residente con offload SSD | ~24,7 GiB |

## Arquitectura y entrenamiento

El modelo es un MoE multimodal (Qwen4 MoE) con mezcla de capas de attention clásica y DeltaNet lineal, incluyendo componentes específicos citados en la model card: GDN (gated DeltaNet), QSA (sparse indexer), hyper-connections, shared expert y un cabezal MTP nativo para decodificación especulativa (construido sobre el draft de 1.207 en 8 bits). El checkpoint base es `Swift-Qwen4-35B-A3B-oQ5e-mtp`, de `mlx-community`, que cuantiza los expertos MoE enrutados a 5 bits (`group_size=64, affine`) y el tronco no experto a 8 bits.

La parte de fusión (merge) es lo relevante aquí. Se toman 190 proyecciones del tronco (`linear_attn.{in_proj_qkv,in_proj_z,out_proj,in_proj_a,in_proj_b}`, `self_attn.{q,k,v,o}_proj`) más `lm_head` (191 tensores) desde `ukisai/Swift-Qwen4-35B-A3B` en BF16 sin cuantizar, se aplican dos LoRA en float32:
- `Baguvics/Qwen4-35B-A3B-langleak-fix-LoRA` (r=16, alpha=16, trunk_scale=1.0) sobre el tronco.
- `LPFchan/Qwen4-35B-A3B-Multilingual-Fix-LoRA` v3.2 (r=37, alpha=37, head_scale=0.80) sobre `lm_head`.

Después se cuantiza una única vez a 8 bits (`group_size=64, affine`, scales/biases en BF16). La fidelidad medida en `merged-hybrid.json` reporta proyección direccional media de 0.993436 (mínimo 0.951279), coseno de subespacio 16-D de 0.982399 (mínimo 0.917876) y coseno de pesos completos de 0.999946 (mínimo 0.999883) en el tronco, y coseno de delta por fila de 0.998790 en `lm_head` (223.789 filas activas). Se verifican metadatos de runtime: 0 tensores float16, 2.381 BF16, 876 U32, 3 I64 y los 31 tensores `conv1d.weight` en BF16 `(8192, 4, 1)`. Incluye `tokenizer-compat/` y `chat_template.jinja`.

No se describen datos de entrenamiento originales (tokens, composición, RLHF/DPO), porque el repo es un merge, no un entrenamiento.

## Capacidades

- Generación de texto y razonamiento (la model card cita un caso de prueba de "Korean Math Proof" con razonamiento largo de 1.647 caracteres en etiquetas think).
- Entrada multimodal imagen-texto (pipeline `image-text-to-text`, visión en BF16).
- Llamada a herramientas (tool calling) con múltiples tools: la verificación incluye una llamada encadenada `search_code` + `read_file`.
- Razonamiento de múltiples pasos y modo de razonamiento interno mediante etiquetas think.
- Corrección multilingüe orientada a reducir fugas de idioma y caracteres `\ufffd` respecto al modelo base.
- Decodificación especulativa mediante cabezal MTP nativo (draft en 8 bits).
- Compatibilidad con plantilla de chat Jinja y tokenizer compatible incluido.
- Soporte de offload SSD de n-gramas (PLE) para reducir la RAM residente.

## Casos de uso

- Inferencia local en Mac: el checkpoint está diseñado para Apple Silicon de 36–48 GB, con ~24,7 GiB residentes si se activa `qwen4_ple_ssd_offload=true`, lo que permite servir un MoE de 35B/3B activos en un único equipo sin GPU dedicada.
- Asistente de código en escritorio: el tool calling verificado (`search_code`, `read_file`) permite integrarlo en un entorno de editor o agente de refinado de código que encadene búsqueda y lectura de ficheros.
- Traducción y generación multilingüe: el fix aplicado al tronco y al `lm_head` está orientado a evitar contaminación de idioma (coreano) en salidas no-coreanas, adecuado para pipelines multilingües que necesiten coherencia de idioma.
- Razonamiento matemático con modo think: la prueba publicada con 1.691 tokens generados a 246,79 tok/s sobre M5 Max 64GB valida el uso para resolución de problemas con cadena de razonamiento larga en local.
- Atención al cliente con contexto de imágenes: al soportar image-text-to-text y conversación multi-turno, puede integrarse en asistentes que deban interpretar capturas o documentos adjuntos junto con texto (la longitud de contexto concreta no está publicada).
- Prototipado de agentes multi-paso: el modelo sirve para probar flujos de agentes con llamadas encadenadas y decodificación especulativa MTP, donde el coste de latencia local importa y la licencia Apache 2.0 permite uso comercial.
- Investigación en merge y cuantización: el repo ejemplifica una técnica reproducible de merge LoRA + cuantización única con métricas de fidelidad documentadas, útil como referencia para validar pipelines propios de compresión MoE.

## Benchmarks y rendimiento

Las únicas mediciones publicadas son pruebas de inferencia en Apple M5 Max de 64 GB con `oMLX 0.8.6rc1`, `Splash 1.7.6` + `DFlash2` y `qwen4_ple_ssd_offload=true`:

| Prueba | Finalizacion | Tokens generados | Throughput | Caracteres Han / `\ufffd` |
|---|---|---|---|---|
| Korean Math Proof (seed=42, max_tokens=4096) | stop | 1.691 (1.647 caracteres en etiquetas think) | 246,79 tok/s | 0 / 0 |
| Multi-tool call (code search + read, seed=45) | tool_calls | 197 (`search_code`, `read_file`) | no disponible | no disponible |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- Almacenamiento: ~39,1 GiB para el checkpoint completo; el tamaño del repo en Hugging Face es de 42 GB.
- RAM residente: ~24,7 GiB con offload SSD de n-gramas (PLE); sin offload, más cercano a los ~39 GiB.
- Equipos objetivo: Apple Silicon de 36–48 GB (la model card lo sitúa en el rango "36–48 GB Apple Silicon sweet spot"); validado en Apple M5 Max de 64 GB.
- GPU dedicadas (NVIDIA/AMD): el repo es MLX, por lo que no es ejecutable en CUDA sin conversión; para las variantes GGUF se remite a los hubs enlazados (`*-GGUF`, `Strata`, `Basalt`).
- Opciones de despliegue: runtime `oMLX` (versión verificada 0.8.6rc1) con `Splash` 1.7.6; no consta soporte directo en vLLM, llama.cpp, Ollama o TGI para esta variante MLX.
- Latencia y throughput: 246,79 tok/s medidos en un caso de razonamiento largo en M5 Max 64GB; no hay datos para contextos más largos ni para lotes.

## Comparativa con modelos similares

| Modelo | Parametros | Cuantizacion | Contexto | Licencia | Formato | Consumo residente |
|---|---|---|---|---|---|---|
| Este repo (`Swift-Qwen4-35B-A3B-Multilingual-Fix-MLX-Splash-oQ5e-mtp`) | 35B totales / 3B activos (según nomenclatura) | 5 bits MoE + 8 bits tronco | no disponible | Apache 2.0 | MLX safetensors | ~24,7 GiB (con offload SSD) |
| `CreeJee/...-oQ8e-mtp` (misma familia, tier superior) | 35B / 3B activos | 8 bits MoE + 8 bits tronco | no disponible | Apache 2.0 | MLX safetensors | ~36,3 GiB (~57,8 GiB en disco) |
| `mlx-community/Swift-Qwen4-35B-A3B-oQ5e-mtp` (base sin fix) | 35B / 3B activos | 5 bits MoE + 8 bits tronco | no disponible | no disponible | MLX safetensors | no disponible (~45,37 GiB en 9 shards) |
| `ukisai/Swift-Qwen4-35B-A3B` (base BF16) | 35B / 3B activos | BF16 | no disponible | no disponible | safetensors | no disponible (no cabe en 48 GB) |

No se dispone de comparaciones con modelos de la misma categoría fuera de esta familia en la información proporcionada.

## Limitaciones y advertencias

- El modelo es un merge cuantizado, no un entrenamiento: las LoRA de corrección multilingüe se aplican con escalas fijas (trunk_scale=1.0, head_scale=0.80) y su efecto puede variar según idioma y tarea; la fidelidad medida es de similitud de pesos, no de calidad de salida.
- Riesgo de alucinación inherente a un LM de 3B activos con razonamiento largo; no hay eval estándar que lo mida.
- El caso de prueba reportado usa ajustes anti-bucle específicos (temperature=0.75, top_p=0.90, top_k=20, repetition_penalty=1.05, presence_penalty=0.7); fuera de esos ajustes puede aparecer repetición.
- La longitud de contexto no está publicada en la información disponible; no debe asumirse la del modelo base sin verificar.
- La model card solo evidencia pruebas en coreano e inglés de tool calling; no hay evaluación de idiomas, por lo que el soporte multilingüe real no está acotado.
- Licencia Apache 2.0 en este repo, pero las licencias de los modelos base (ukisai, mlx-community, Baguvics, LPFchan) no se detallan en la información disponible y conviene verificarlas antes de uso comercial.
- El recuento de parámetros no está verificado: la nomenclatura 35B/3B es nominal y explícitamente marcada "sin verificar" en el hub.
- Solo ejecutable con runtime MLX en Apple Silicon; no hay camino de despliegue directo en CUDA con estos pesos.
- Requiere ~39,1 GiB de disco y un sistema con offload SSD funcional para mantener el uso de RAM en ~24,7 GiB; sin él, la huella crece.

## Enlaces

- Repo principal: https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-Multilingual-Fix-MLX-Splash-oQ5e-mtp
- Variante oQ8e-mtp: https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-Multilingual-Fix-MLX-Splash-oQ8e-mtp
- Portfolio unificado oMLX: https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-Unified-oMLX
- Hubs GGUF/Strata/Basalt (Multilingual-Fix): https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-Multilingual-Fix-GSQ-RCO-GGUF · https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-Multilingual-Fix-Unsloth-UD-GGUF · https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-Heretic-Multilingual-Fix-GGUF · https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-Heretic-Cyber-GGUF · https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-Multilingual-Fix-Strata · https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-Multilingual-Fix-Basalt
- Modelo base BF16: https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B
- Skeleton MLX: https://huggingface.co/mlx-community/Swift-Qwen4-35B-A3B-oQ5e-mtp
- LoRA tronco: https://huggingface.co/Baguvics/Qwen4-35B-A3B-langleak-fix-LoRA
- LoRA lm_head: https://huggingface.co/LPFchan/Qwen4-35B-A3B-Multilingual-Fix-LoRA
