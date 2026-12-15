# CreeJee/Swift-Qwen4-35B-A3B-Heretic-Multilingual-Fix-MLX-Splash-oQ6e-mtp

## Resumen

Swift-Qwen4-35B-A3B Heretic Multilingual-Fix es un modelo derivado de la familia Qwen4, de arquitectura MoE (Mixture of Experts) con 35.000 millones de parametros totales y 3.000 millones activos, distribuido en formato MLX para Apple Silicon. Lo publica el usuario CreeJee en Hugging Face como un merge de varias fuentes: el esqueleto cuantizado de mlx-community, los pesos "Heretic" sin censura de OS-Software, y LoRAs de correccion multilingue y de fuga de idioma de Baguvics y LPFchan.

El modelo combina una cuantizacion hibrida de 6 bits para los expertos enrutados y PLE, y 8 bits para atencion, GatedDeltaNet, expertos compartidos y `lm_head`, con un backbone de decodificacion especulativa MTP (Multi-Token Prediction) nativo. Ademas incorpora capacidades de vision (pipeline image-text-to-text) y soporte multilingue, con enfasis declarado en coreano.

Su relevancia radica en ser un ejemplo de modelo "uncensored/abliterated" orientado a investigacion de alineacion, red-teaming y escritura creativa sin restricciones, empaquetado especificamente para ejecucion local en Mac con Apple Silicon mediante el runtime Splash/oMLX. El repositorio ocupa 48,7 GB y no registra descargas ni likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (qwen4_moe) con atencion hibrida (self-attn + GatedDeltaNet) y MTP |
| Parametros totales | 35B (segun nombre del modelo; recuento sin verificar por el autor) |
| Parametros activos | 3B (segun nombre del modelo; sin verificar) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 6 bits afines (expertos enrutados y PLE), 8 bits (atencion, GatedDeltaNet, shared-expert, lm_head) |
| Idiomas soportados | no disponibles (etiqueta "korean" y "multilingual-fix") |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (MLX, 10 shards, ~45,4 GiB en disco) |

## Arquitectura y entrenamiento

El modelo es un merge multipaso construido sobre el esqueleto `mlx-community/Swift-Qwen4-35B-A3B-oQ6e-mtp`, que aporta la estructura MoE cuantizada: expertos enrutados en 6 bits afines, PLE en 6 bits, y atencion, GatedDeltaNet, expertos compartidos, `lm_head` y backbone MTP en 8 bits con escalas y sesgos en bfloat16. Sobre esa base se aplican 44 tensores BF16 del modelo "Heretic v3" de OS-Software, que ortogonaliza las direcciones de rechazo en 44 proyecciones 2D de las capas 18 a 39 (16 `linear_attn.out_proj`, 6 `self_attn.o_proj`, 22 `mlp.shared_expert.down_proj`), sin tocar los 40 expertos enrutados ni los 31 tensores MTP.

Adicionalmente se integran dos LoRA: `Baguvics/Qwen4-35B-A3B-langleak-fix-LoRA` (escala 1.0, 190 modulos del tronco) y `LPFchan/Qwen4-35B-A3B-Multilingual-Fix-LoRA` (v3.2, rank 37, escala 0.80, aplicada a `lm_head`). En las 22 proyecciones de salida solapadas entre capas 18-39, los pesos Heretic BF16 y los deltas de Baguvics se sumaron en FP32 y se cuantizaron una sola vez a 8 bits para evitar deriva por doble cuantizacion. El autor reporta fidelidad de merge: 132 tensores parcheados, 2480/2480 tensores intactos verificados por SHA-256, y coseno minimo/medio de 0,999932/0,999956 frente al objetivo FP32. No se detallan datos de entrenamiento, numero de tokens ni proceso de RLHF/DPO en la informacion disponible.

## Capacidades

- Generacion de texto conversacional en modo base (pipeline conversational).
- Capacidades de vision / image-text-to-text (entrada de imagenes junto a texto).
- Razonamiento con perfil conciso mediante etiquetas think (el autor indica que se preserva el perfil conciso de Swift).
- Soporte multilingue con correccion especifica de fuga de idioma (langleak-fix) y refuerzo multilingue; etiqueta explicita para coreano.
- Decodificacion especulativa nativa via MTP (Multi-Token Prediction), pensada para acelerar la generacion.
- Comportamiento sin censura (abliterated/uncensored): rechazos sustancialmente reducidos o eliminados.
- No se documenta soporte de tool calling, function calling ni agentes multi-paso en la informacion disponible.

## Casos de uso

- Red-teaming y evaluacion de seguridad: el modelo permite generar respuestas que un modelo alineado rechazaria, lo que lo hace util para probar filtros, clasificadores y sistemas de moderacion en condiciones controladas.
- Investigacion de alineacion: al eliminar direcciones de rechazo en capas concretas (18-39), sirve para estudiar como se representa el comportamiento de rechazo en modelos MoE y comparar con la version base.
- Escritura creativa sin restricciones: para ficcion, guiones o narrativa que requieran contenido adulto o temas sensibles, ejecutandose localmente en Mac sin depender de APIs externas.
- Desarrollo y depuracion en Apple Silicon: al estar empaquetado en MLX con runtime Splash/oMLX y decodificacion especulativa MTP, permite prototipar inferencia local rapida en equipos Mac con memoria unificada.
- Procesamiento de imagenes y texto en local: el pipeline image-text-to-text habilita tareas de descripcion de imagenes o VQA en entornos sin conexion.
- Traduccion y generacion multilingue con enfasis en coreano: los LoRA de correccion multilingue y de fuga de idioma estan orientados a reducir mezclas de idioma en salidas no inglesas.
- Experimentacion academica reproducible: la verificacion de fidelidad de merge (SHA-256, cosenos) facilita auditar que tensores cambiaron respecto al modelo base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: aproximadamente 28,7 GiB residentes con PLE SSD Offload, segun el autor; el repositorio en disco ocupa 48,7 GB.
- Plataforma objetivo: Apple Silicon (runtime MLX / Splash / oMLX). No se documenta soporte para GPU NVIDIA en esta distribucion.
- GPU recomendadas: no disponibles para CUDA; en Apple Silicon se requiere un Mac con memoria unificada suficiente para ~29 GiB residentes (por ejemplo, configuraciones de 32 GB o superiores; el autor no especifica modelos concretos de chip).
- Cabe en GPU consumer: no hay datos para GPUs consumer NVIDIA; en Mac, depende de la memoria unificada disponible.
- Opciones de despliegue: `splash serve CreeJee/Swift-Qwen4-35B-A3B-Heretic-Multilingual-Fix-MLX-Splash-oQ6e-mtp --kv-format int8` (Splash/oMLX). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; el modelo incluye backbone MTP para decodificacion especulativa, pero no se publican cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| CreeJee/Swift-Qwen4-35B-A3B-Heretic-Multilingual-Fix-MLX-Splash-oQ6e-mtp (este) | 35B totales / 3B activos (sin verificar) | no disponible | apache-2.0 | MLX safetensors | Merge Heretic + Multilingual-Fix, sin censura, vision |
| CreeJee/Swift-Qwen4-35B-A3B-Multilingual-Fix-MLX-Splash-oQ6e-mtp | 35B totales / 3B activos (sin verificar) | no disponible | apache-2.0 | MLX safetensors | Base "Clean" sin el componente Heretic |
| OS-Software/Swift-Qwen4-35B-A3B-Uncensored-Heretic | 35B totales / 3B activos (sin verificar) | no disponible | no disponible | BF16 | Fuente de los 44 tensores Heretic v3 |
| mlx-community/Swift-Qwen4-35B-A3B-oQ6e-mtp | 35B totales / 3B activos (sin verificar) | no disponible | no disponible | MLX safetensors | Esqueleto cuantizado oQ6e-mtp |

Los datos de rendimiento comparativo no estan disponibles en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo sin censura: los comportamientos de rechazo estan sustancialmente reducidos o eliminados; el autor lo restringe a investigacion, red-teaming, estudio de alineacion, escritura creativa y experimentacion local controlada, con responsabilidad legal y etica del usuario.
- Riesgo elevado de alucinacion y de generar contenido sensible o inapropiado sin filtros; no apto para despliegue en produccion orientado a usuarios finales sin moderacion adicional.
- Licencia Apache 2.0: permite uso comercial segun los terminos, pero el propio autor declara el modelo "AS IS" y de uso de investigacion; conviene revisar implicaciones legales antes de uso comercial.
- Recuento de parametros sin verificar por el autor; no debe inferirse tamano de pesos ni VRAM a partir de esa cifra.
- Formato exclusivamente MLX: no hay pesos GGUF ni safetensors estandar para vLLM/TGI, lo que limita el despliegue fuera de Apple Silicon.
- Longitud de contexto e idiomas soportados no documentados; el soporte multilingue se infiere de etiquetas y LoRA, no de una lista oficial.
- No se documenta soporte de tool calling ni de agentes, por lo que no se recomienda para pipelines que dependan de function calling.
- El merge modifica 44 tensores en capas 18-39; aunque el autor reporta alta fidelidad (coseno minimo 0,999932), cualquier cambio de pesos puede alterar comportamientos no medidos.

## Enlaces

- Hugging Face: https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-Heretic-Multilingual-Fix-MLX-Splash-oQ6e-mtp
- Modelo base Clean: https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-Multilingual-Fix-MLX-Splash-oQ6e-mtp
- Modelo Swift base: https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B
- Modelo Heretic: https://huggingface.co/OS-Software/Swift-Qwen4-35B-A3B-Uncensored-Heretic
- Esqueleto cuantizado: https://huggingface.co/mlx-community/Swift-Qwen4-35B-A3B-oQ6e-mtp
- LoRA langleak-fix: https://huggingface.co/Baguvics/Qwen4-35B-A3B-langleak-fix-LoRA
- LoRA Multilingual-Fix: https://huggingface.co/LPFchan/Qwen4-35B-A3B-Multilingual-Fix-LoRA
