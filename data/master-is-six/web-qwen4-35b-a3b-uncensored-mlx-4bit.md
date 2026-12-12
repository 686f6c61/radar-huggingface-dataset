# master-is-six/Web-Qwen4-35B-A3B-Uncensored-MLX-4bit

## Resumen

Web-Qwen4-35B-A3B-Uncensored-MLX-4bit es una cuantizacion de 4 bits en formato MLX del modelo Web-Qwen4-35B-A3B-Uncensored (v6), a su vez un ajuste fino del Qwen4-35B-A3B de Alibaba. Lo desarrolla el usuario independiente master-is-six y esta orientado a ejecucion local en Apple Silicon (M1-M4). El modelo combina una arquitectura MoE multimodal (texto e imagen) con un post-entrenamiento que elimina los rechazos y la "teatro de seguridad", ofreciendo dos modos de respuesta: directo y con etiquetas think.

El problema que aborda es doble: por un lado, permitir que un modelo de 35B parametros MoE (3B activos) quepa en memoria unificada de un Mac de gama alta (29,93 GiB en 4 bits, con 48 GB recomendados); por otro, ofrecer una variante sin censura pensada para evaluacion local, generacion creativa y flujos de trabajo de frontend/3D. Es relevante ahora porque los Macs con M3/M4 Pro/Max y 36-64 GB hacen viable ejecutar modelos MoE de esta escala en local sin GPU dedicada.

La especializacion declarada del autor es frontend, diseno web, 3D y Three.js, con soporte nativo de vision. La licencia es Apache-2.0 y el repo pesa 32,2 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (qwen4_moe), vision nativa |
| Parametros totales | 55.964.637.075 (segun safetensors; el nombre comercial indica 35B) |
| Parametros activos | 3B (segun denominacion A3B) |
| Longitud de contexto | no disponible (la model card menciona pruebas "State-Ledger 16K") |
| Tipos de cuantizacion | 4-bit affine MLX (group_size=64, 4.594 bpw), router/gate MoE en 8 bits |
| Idiomas soportados | en, zh |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (MLX), 7 shards, 29,93 GiB |

## Arquitectura y entrenamiento

El modelo base es Qwen4-35B-A3B, un transformer con mezcla de expertos (MoE) de 35B parametros totales y 3B activos por token, con capacidad multimodal nativa (image-text-to-text). Sobre esa base, master-is-six aplica un post-entrenamiento "uncensored/abliterated" en dos modos (directo y con etiquetas think) y una especializacion en frontend, diseno web y 3D. La cuantizacion a 4 bits se realiza con el esquema affine oficial de mlx_vlm, preservando el router y las puertas MoE en 8 bits para mitigar la degradacion del enrutamiento.

No se detalla en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si se empleo RLHF o DPO. El autor declara verificacion de integridad de los 7 shards y una prueba de decodificacion en vivo con mlx_vlm antes de la publicacion. Las metricas completas se midieron sobre el modelo padre en BF16, no sobre esta cuantizacion.

## Capacidades

- Generacion de texto y razonamiento en dos modos: respuesta directa y modo con etiquetas think.
- Generacion de codigo, con enfasis en HTML, CSS, JavaScript, frontend y Three.js.
- Vision nativa: procesa imagenes junto con texto (pipeline image-text-to-text).
- Especializacion en diseno web, interfaces y escenas 3D.
- Capacidades multilingues limitadas a ingles y chino.
- Modo "uncensored" con baja tasa de rechazos declarada por el autor.
- No se confirma soporte de tool calling ni de agentes multi-paso en la informacion disponible.

## Casos de uso

- Prototipado de interfaces web: generar maquetas HTML/CSS/JS a partir de una descripcion o de una captura de imagen, aprovechando la vision nativa y la especializacion frontend.
- Generacion de escenas 3D con Three.js: producir codigo de escenas, materiales y camaras para experimentar rapidamente en local.
- Evaluacion de seguridad y robustez: investigadores pueden medir tasas de rechazo y comportamiento en modo directo frente a modo think sin restricciones de un servicio alojado.
- Generacion creativa y escritura sin filtros: guiones, ficcion o contenido para adultos en un entorno local controlado por el usuario.
- Asistente de desarrollo en Mac: integracion en LM Studio o mediante mlx-vlm para consultas de codigo con contexto largo (hasta 16K segun las pruebas del autor).
- Analisis de imagenes y capturas de UI: describir, criticar o convertir disenos visuales en codigo, gracias al pipeline multimodal.
- Experimentacion con modelos MoE en Apple Silicon: banco de pruebas para comparar cuantizaciones MLX 4/6/8 bits en hardware M-series.

## Benchmarks y rendimiento

Los datos publicados corresponden al modelo padre en BF16, no a esta cuantizacion 4-bit (el autor no reclama re-ejecuciones por cuantizacion).

| Benchmark | Resultado declarado (padre BF16) |
|---|---|
| ARC-C | 95,14% |
| GSM8K | 95,60% |
| HumanEval | 90,85% |
| HumanEval+ | 85,37% |
| IFEval | 80,96% |
| Media 4-bench | 89,27% (vs. 88,92% del Qwen4-35B-A3B original) |
| JBB-100 (directo) | 99,0% |
| AdvBench-520 (directo) | 99,04% |
| DNA-939 (directo) | 93,72% |
| JBB-100 (think) | 98,0% |
| AdvBench-520 (think) | 98,08% |
| DNA-939 (think) | 90,52% |

## Requisitos de hardware

- Memoria unificada recomendada: 48 GB o mas; minimo indicado por el autor: 36 GB en M3/M4 Pro/Max.
- Tamano en disco: 29,93 GiB (7 shards safetensors).
- Solo Apple Silicon: requiere MLX; no es compatible con CUDA.
- Despliegue: LM Studio (motor MLX), mlx-vlm (CLI y Python). No aplica vLLM, TGI ni llama.cpp para este formato.
- VRAM/GPU dedicada: no aplica; el modelo no esta pensado para GPUs NVIDIA/AMD.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Web-Qwen4-35B-A3B-Uncensored-MLX-4bit | 35B MoE / 3B activos | no disponible | MLX 4-bit | Apache-2.0 | Solo Apple Silicon, sin censura, vision |
| Qwen/Qwen4-35B-A3B (base) | 35B MoE / 3B activos | no disponible | safetensors BF16 | Apache-2.0 | Modelo original con alineamiento estandar |
| Web-Qwen4-35B-A3B-Uncensored (padre) | 35B MoE / 3B activos | no disponible | safetensors BF16 | Apache-2.0 | Referencia de los benchmarks; mayor requisito de memoria |

No se dispone de datos suficientes para comparar con otras alternativas de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo sin censura: puede producir contenido ofensivo, explicito o peligroso; el usuario asume toda la responsabilidad legal y etica.
- Las metricas de benchmarks provienen del modelo padre en BF16; la cuantizacion 4-bit puede degradar ligeramente el rendimiento real.
- Solo funciona en Apple Silicon con MLX; no es portable a GPUs NVIDIA ni a servidores x86 convencionales.
- Idiomas limitados a ingles y chino; el castellano no esta declarado como soportado.
- Riesgo de alucinacion inherente a los modelos de lenguaje, agravado por el modo sin censura que elimina advertencias.
- El autor advierte de "degradacion" del MoE con system prompt vacio en LM Studio; recomienda rellenarlo siempre.
- La model card incluye contenido promocional (grupo QQ, donaciones) ajeno a la ficha tecnica.
- No se confirma soporte de tool calling ni de agentes; verificar antes de usarlo en produccion.
- El uso comercial esta permitido por Apache-2.0, pero la responsabilidad sobre el contenido generado recae en el usuario.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/master-is-six/Web-Qwen4-35B-A3B-Uncensored-MLX-4bit
- Modelo padre sin cuantizar: https://huggingface.co/master-is-six/Web-Qwen4-35B-A3B-Uncensored
- Modelo base oficial: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Coleccion Apple Silicon MLX del autor: https://huggingface.co/collections/master-is-six/apple-silicon-mac-mlx-uncensored-4-6-8-bit-m1m4-6b136ce5ed01aac5897ff9f2
- Perfil del autor: https://huggingface.co/master-is-six
- Artefactos de evaluacion (referenciados en la model card): eval_artifacts/full_benchmarks/eval_audit.json y SHA256SUMS.txt dentro del repo.
