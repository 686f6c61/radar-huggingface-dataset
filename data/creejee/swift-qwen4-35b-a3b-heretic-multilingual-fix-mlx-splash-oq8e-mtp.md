# CreeJee/Swift-Qwen4-35B-A3B-Heretic-Multilingual-Fix-MLX-Splash-oQ8e-mtp

## Resumen

Swift-Qwen4-35B-A3B Heretic Multilingual-Fix (variante MLX Splash `oQ8e-mtp`) es un merge de ajustes finos sobre la familia Qwen4-35B-A3B, un modelo de mezcla de expertos (MoE) con capacidad de vision (pipeline `image-text-to-text`) publicado por el usuario CreeJee. El modelo combina el tronco base `ukisai/Swift-Qwen4-35B-A3B` con la derivada `OS-Software/Swift-Qwen4-35B-A3B-Uncensored-Heretic` (abliteracion de rechazos), dos LoRA de correccion (`Baguvics/Qwen4-35B-A3B-langleak-fix-LoRA` y `LPFchan/Qwen4-35B-A3B-Multilingual-Fix-LoRA`) y el esqueleto cuantizado `mlx-community/Swift-Qwen4-35B-A3B-oQ8e-mtp`.

El objetivo del autor es ofrecer una version en 8 bits para Apple Silicon (MLX/Splash) que reduzca los rechazos integrados de seguridad ("Heretic v3", ortogonalizacion de la direccion de rechazo en 44 tensores de proyeccion de las capas 18 a 39, sin tocar los 40 expertos enrutados) y corrija fugas de idioma y problemas multilingues mediante LoRA fusionadas en una sola pasada en FP32 desde BF16. Se distribuye en 13 shards con unos 57,8 GiB en disco y unos 36,3 GiB residentes con `qwen4_ple_ssd_offload: true`, orientado a Mac con 64 GB o mas de memoria unificada.

Es relevante para quien experimenta con inferencia local en Apple Silicon, evaluacion de alineacion y escritura creativa sin filtros, y para quienes necesitan una variante multilingue corregida de un MoE de 35B con vision y decodificacion especulativa (DFlash2/MTP) en un unico paquete cuantizado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (etiqueta `qwen4_moe`), multimodal image-text-to-text |
| Parametros totales | 35B (segun el nombre del modelo; recuento sin verificar) |
| Parametros activos | A3B, aproximadamente 3B activos (segun el nombre del modelo; sin verificar) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 8 bits (`oQ8e-mtp`: expertos MoE en 8 bits, PLE en 8 bits, tronco/cabeza/MTP en 8 bits, `gs=64`) |
| Idiomas soportados | no disponible (incluye correccion multilingue y tag `korean`) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (formato MLX), 13 shards, ~57,8 GiB en disco |

## Arquitectura y entrenamiento

El modelo es un merge de varias piezas: el tronco `ukisai/Swift-Qwen4-35B-A3B`, la derivacion Heretic v3 de `OS-Software` (44 tensores BF16 de proyeccion en las capas 18..39, con 0 de 40 expertos enrutados modificados), la LoRA `Baguvics langleak-fix` a escala 1.0, la LoRA `LPFchan Multilingual-Fix v3.2` (rank 37, escala 0.80, aplicada tambien en `lm_head`) y el esqueleto cuantizado `mlx-community/Swift-Qwen4-35B-A3B-oQ8e-mtp`. La fusion se realiza en una sola pasada en FP32 desde BF16 puro, sin doble cuantizacion, y luego se cuantiza a 8 bits con grupo de 64. El autor reporta 132 arrays de tensores parcheados, con coseno minimo tras cuantizacion de 0,999932 y media de 0,999956 (minimo pre-escritura T1 de 0,993984).

No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO. Si se documenta soporte de decodificacion especulativa mediante MTP (multi-token prediction, referencia `1207 MTP`) y DFlash2 (`RadixArk/Qwen4-35B-A3B-Dflash2`), asi como un modo de descarga del modulo PLE a SSD (`qwen4_ple_ssd_offload`) para reducir la memoria residente en equipos de 16 a 32 GB.

## Capacidades

- Generacion de texto conversacional y modo de razonamiento con etiquetas think (el autor recomienda parametros distintos para modo Thinking/Agent y modo no-Thinking).
- Capacidad multimodal de vision: el pipeline declarado es `image-text-to-text`, con soporte de entrada de imagen y texto.
- Soporte de agentes y razonamiento multi-paso (modo Agent documentado).
- Capacidades multilingues con correccion especifica de fugas de idioma (`langleak-fix`, `multilingual-fix`, tag `korean`).
- Decodificacion especulativa con MTP y DFlash2 para acelerar la generacion.
- Comportamiento "uncensored"/abliterado: los rechazos de seguridad integrados estan sustancialmente reducidos o eliminados.
- Compatibilidad con cuantizacion KV en int8 (`--kv-format int8` en Splash).

## Casos de uso

- Escritura creativa sin filtros: el modelo elimina buena parte de los rechazos integrados, por lo que resulta adecuado para narrativa, dialogos y contenido que otros modelos censuran, ejecutandose localmente en un Mac de 64 GB o mas.
- Evaluacion de alineacion y seguridad: util como objeto de estudio para medir el efecto de la abliteracion Heretic v3 frente al modelo base, comparando tasas de rechazo y calidad en tareas controladas.
- Asistente multimodal local en Apple Silicon: al declarar pipeline `image-text-to-text`, permite describir imagenes, responder preguntas sobre capturas o extraer informacion de documentos escaneados sin salir del equipo.
- Agente conversacional multi-turno: el modo Agent y el soporte de MTP/DFlash2 permiten mantener conversaciones con llamadas a herramientas y varios pasos de razonamiento en local.
- Procesamiento multilingue con correccion de fugas: las LoRA `langleak-fix` y `Multilingual-Fix` estan pensadas para reducir respuestas que cambian de idioma a mitad de generacion, util en atencion al cliente o traduccion en varios idiomas.
- Generacion de codigo asistida en local: el paquete se enmarca en la track "General, Coding & Agents" del autor, por lo que puede usarse como asistente de programacion en entornos sin conexion.
- Investigacion de decodificacion especulativa: el binario `oQ8e-mtp` con MTP y DFlash2 sirve para medir ganancias de throughput frente a decodificacion autoregresiva estandar en MLX.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Memoria unificada: ~57,8 GiB en disco y ~36,3 GiB residentes con `qwen4_ple_ssd_offload: true`; recomendado para Mac con 64 GB o mas de memoria unificada.
- En Macs de 16 a 32 GB se recomienda activar la descarga del PLE a SSD (`qwen4_ple_ssd_offload: true`) para reducir la memoria residente.
- Plataforma: Apple Silicon exclusivamente (formato MLX, libreria `mlx`, motor `oMLX`/`Splash`).
- Despliegue: `splash serve CreeJee/Swift-Qwen4-35B-A3B-Heretic-Multilingual-Fix-MLX-Splash-oQ8e-mtp --kv-format int8`, con `trust_remote_code: true` y `RadixArk/Qwen4-35B-A3B-Dflash2` para decodificacion especulativa.
- No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI en esta variante concreta; el autor publica variantes GGUF (GSQ-RCO y Unsloth UD) y Basalt (CUDA `sm_120`) en repositorios separados.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Plataforma |
|---|---|---|---|---|---|
| Este modelo (oQ8e-mtp) | 35B totales / A3B activos | no disponible | 8 bits MLX | Apache 2.0 | Apple Silicon (MLX/Splash) |
| Swift-Qwen4-35B-A3B Multilingual-Fix oQ5e-mtp | 35B / A3B | no disponible | 5 bits MLX | Apache 2.0 | Apple Silicon, 16-64 GB |
| Swift-Qwen4-35B-A3B Multilingual-Fix GGUF (Unsloth UD) | 35B / A3B | no disponible | UD-IQ4_XS a UD-Q8_K_XL | Apache 2.0 | 20-48 GB+ VRAM |
| Swift-Qwen4-35B-A3B Multilingual-Fix Basalt | 35B / A3B | no disponible | IQ3_XXS, NVFP4, MXFP8 | Apache 2.0 | CUDA `sm_120` |

Las variantes de la misma familia se diferencian por motor, precision y plataforma; el modelo Heretic se distingue por la abliteracion de rechazos y la fusion multilingue. No se dispone de datos de rendimiento comparativo.

## Limitaciones y advertencias

- Modelo "uncensored"/abliterado: los rechazos de seguridad integrados estan sustancialmente reducidos o eliminados; el autor lo restringe a investigacion, evaluacion de alineacion, escritura creativa y experimentacion local controlada.
- Riesgo de alucinacion no cuantificado: no hay benchmarks publicados en la informacion disponible.
- El recuento de parametros (35B/A3B) procede del nombre del modelo y no esta verificado; no debe inferirse tamano de pesos ni VRAM a partir de el.
- Solo funciona en Apple Silicon con MLX/oMLX/Splash; no es portable directamente a CUDA sin usar las variantes GGUF o Basalt.
- Requiere `trust_remote_code: true`, lo que implica ejecutar codigo remoto del repositorio.
- La licencia Apache 2.0 permite uso comercial del codigo y pesos, pero el comportamiento sin filtros puede incumplir politicas de contenido en productos orientados al publico.
- Los idiomas soportados no estan documentados de forma explicita; la correccion multilingue se basa en LoRA y tags, sin lista cerrada.
- La longitud de contexto no se indica en la informacion disponible.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-Heretic-Multilingual-Fix-MLX-Splash-oQ8e-mtp
- Modelo base principal: https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B
- Derivada Heretic: https://huggingface.co/OS-Software/Swift-Qwen4-35B-A3B-Uncensored-Heretic
- Esqueleto MLX cuantizado: https://huggingface.co/mlx-community/Swift-Qwen4-35B-A3B-oQ8e-mtp
- LoRA langleak-fix: https://huggingface.co/Baguvics/Qwen4-35B-A3B-langleak-fix-LoRA
- LoRA Multilingual-Fix: https://huggingface.co/LPFchan/Qwen4-35B-A3B-Multilingual-Fix-LoRA
- Modelo de decodificacion especulativa DFlash2: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- Variante oQ3e-mtp: https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-Multilingual-Fix-MLX-Splash-oQ3e-mtp
- Variante 4bit (oQ4e): https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-Multilingual-Fix-MLX-Splash-4bit
- Variante oQ5e-mtp: https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-Multilingual-Fix-MLX-Splash-oQ5e-mtp
- Variante oQ6e-mtp: https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-Multilingual-Fix-MLX-Splash-oQ6e-mtp
- Variante oQ8e-mtp: https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-Multilingual-Fix-MLX-Splash-oQ8e-mtp
- Variante GGUF GSQ-RCO: https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-Multilingual-Fix-GSQ-RCO-GGUF
- Variante GGUF Unsloth UD: https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-Multilingual-Fix-Unsloth-UD-GGUF
- Variante Strata: https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-Multilingual-Fix-Strata
- Variante Basalt (CUDA): https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-Multilingual-Fix-Basalt
