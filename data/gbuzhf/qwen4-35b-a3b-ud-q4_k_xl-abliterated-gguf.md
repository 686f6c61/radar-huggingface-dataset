# gbuzhf/Qwen4-35B-A3B-UD-Q4_K_XL-abliterated-GGUF

## Resumen

Qwen4-35B-A3B-UD-Q4_K_XL-abliterated-GGUF es una cuantizacion GGUF de Qwen4-35B-A3B, un modelo Mixture-of-Experts (MoE) de la familia Qwen4, publicada por el usuario gbuzhf. El modelo base es la cuantizacion UD-Q4_K_XL de Unsloth sobre los pesos originales de Qwen4-35B-A3B, a la que se ha aplicado una edicion de ablation direccional (abliteration) para eliminar el comportamiento de rechazo (refusals) procedente del proyecto OpenUncensored. El resultado es un modelo "uncensored" que responde a peticiones que el original rechaza, manteniendo el resto de pesos byte a byte.

El repositorio no solo contiene los pesos, sino tambien un binario parcheado de llama.cpp (`llama-q4-cp4`) que permite servir el modelo con 262.144 tokens de contexto en una GPU de 8 GB de VRAM y 32 GB de RAM de sistema. Los parches incluyen cache KV en q8_0 (frente a q4_0 de upstream), lectura selectiva de celdas del indexer de Qwen4 durante el prefill y decodificacion especulativa con borradores n-gram. El modelo base es un MoE con 35B de parametros nominales y 3B activos, segun la nomenclatura A3B del nombre.

La relevancia actual del repositorio es doble: por un lado, demuestra tecnicas de cuantizacion y edicion de pesos que preservan la precision (la edicion se aplica sobre el GGUF BF16 y se recuantiza con el imatrix de Unsloth, evitando la perdida de dequantizar-recuantizar); por otro, ofrece un pipeline completo de despliegue en hardware de consumo con contexto muy largo, algo poco habitual en modelos de esta categoria.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con Gated DeltaNet (hibrida atencion/SSM), segun referencias a `ssm_out`, `attn_output` y expertos enrutados |
| Parametros totales | 106.496 (dato de safetensors del modelo base); nomenclatura comercial 35B-A3B |
| Parametros activos | 3B (segun el sufijo A3B del nombre) |
| Longitud de contexto | 262.144 tokens (segun la model card, con el llama.cpp parcheado) |
| Tipos de cuantizacion | UD-Q4_K_XL (dos shards, 36,2 GB); variante IQ3_XXS (ISTA-GSQ-RCO); variante high-precision con K/V en F16 y gates en F32 |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer MoE que combina capas de atencion con Gated DeltaNet, una variante de attention lineal/SSM. La model card menciona explicitamente tensores `ssm_out` (salida de la Gated DeltaNet), `attn_output` (salida de atencion), `ffn_down_shexp` (experto compartido) y `ffn_down_exps` (256 expertos enrutados), lo que confirma una arquitectura hibrida con 256 expertos y al menos un experto compartido. El cabezal MTP (Multi-Token Prediction) esta presente en el shard 1 (`blk.40`), aunque los launchers lo desactivan por falta de VRAM en 8 GB.

El entrenamiento original de Qwen4-35B-A3B no se detalla en la informacion proporcionada (numero de tokens, composicion del dataset, RLHF/DPO: no disponible). La edicion de abliteration aplicada por gbuzhf sustituye 78 tensores: `ssm_out` (20), `attn_output` (6), `ffn_down_shexp` (26) y `ffn_down_exps` (26), en las capas 8 a 33. La formula es `W' = W - 1.5 B Bᵀ W` sobre el lado de salida de 2.048 dimensiones, con B compuesta por 2 direcciones ortonormales por tensor. Cada tensor se toma en BF16 del GGUF de Unsloth, se edita en float64 y se recuantiza con el cuantizador de ggml al tipo original (Q8_0, Q6_K o Q5_K) usando el imatrix de Unsloth por experto. Las comprobaciones reportadas incluyen la reconstruccion byte a byte de los 52 tensores Q8_0 sin editar y coincidencia del 97,7-99,9% en los tensores K-quant, con error de redondeo practicamente identico.

## Capacidades

- Generacion de texto y razonamiento: modelo de proposito general con modo thinking (la model card menciona "thinking on" y "thinking off").
- Generacion de codigo: la model card reporta respuestas de codigo sin cambios tras la abliteration y prueba de perplejidad sobre codigo (1,7620 con cache q8_0).
- Capacidad de agente multi-paso: la model card menciona "long agent sessions", compactaciones de contexto y una plantilla de chat "Arrow" probada en una tarea de agente real.
- Contexto largo: 262.144 tokens servibles en 8 GB de VRAM con el llama.cpp parcheado.
- Decodificacion especulativa: borradores n-gram para copia verbatim (170 t/s) y edicion con cambios (112,7 t/s).
- Multilingue: no disponible en la informacion proporcionada.
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Vision o audio: no disponible en la informacion proporcionada.
- Comportamiento "uncensored": responde a peticiones que el modelo original rechaza (4 de 6 prompts de rechazo en el original, 0 en este).

## Casos de uso

- Despliegue en hardware de consumo con contexto muy largo: el repositorio incluye el binario `llama-q4-cp4` y launchers que permiten servir 262.144 tokens en una RTX 3070 Ti Laptop de 8 GB con 32 GB de RAM, algo inviable con llama.cpp upstream (que solo alcanza q4_0 en cache KV). Adecuado para prototipos de agentes con historial extenso en equipos modestos.
- Procesamiento de documentos largos: con 262k de contexto y prefill de 824 t/s a 204k tokens en la RTX 3070 Ti, se pueden analizar contratos, informes o bases de codigo completas en una sola pasada sin trocear.
- Investigacion sobre alineacion y abliteration: el repositorio documenta con detalle el metodo de edicion direccional, las comprobaciones de fidelidad y las metricas de rechazo (97 -> 2 sin thinking, 99 -> 1 con thinking sobre 100 peticiones daninas reservadas), lo que lo convierte en un caso de estudio reproducible para estudiar como afecta la edicion de pesos al comportamiento de rechazo y a las capacidades (MMLU y SQuAD 2.0 sin cambios segun el autor).
- Agentes de codigo con copia verbatim: la decodificacion especulativa con borradores n-gram alcanza 170 t/s en tareas de copia literal y 112,7 t/s en edicion con cambios, util para refactorizaciones que reproducen bloques de codigo existentes.
- Experimentacion con cuantizaciones extremas: la variante ISTA-GSQ-RCO IQ3_XXS permite probar el modelo en GPUs con menos VRAM aplicando la edicion de rechazo en tiempo de carga mediante un fichero de direcciones de 427 KB, sin necesidad de re-cuantizar.
- Evaluacion de robustez frente a contenido sensible: util para equipos de seguridad que necesitan medir como se comporta un modelo sin rechazos en tareas de red teaming controlado, con la advertencia de que el uso es responsabilidad del operador.
- Servicio local de asistente personal: con 35,3 t/s de decodificacion en una RTX 3070 Ti Laptop y 37,2 t/s en contexto corto, es viable como asistente interactivo en una estacion de trabajo de gama media.

## Benchmarks y rendimiento

| Metrica | Valor | Condiciones |
|---|---|---|
| Perplejidad en codigo | 1,7620 (cp4, cache q8_0) | Referencia cache q8_0 completa: 1,7614 |
| Prefill, 20,7k tokens | 1.064 t/s | RTX 3070 Ti Laptop 8 GB, cp4 |
| Prefill, 50k tokens | ~890-930 t/s | RTX 3070 Ti Laptop 8 GB, cp4 |
| Prefill, 204k tokens | 824 t/s | RTX 3070 Ti Laptop 8 GB, cp4 |
| Decodificacion, contexto corto | 35,3 t/s (cp4); 32,4 t/s (upstream) | RTX 3070 Ti Laptop 8 GB |
| Decodificacion a 93,6k contexto | 33,3 t/s (cp4); 24,6 t/s (upstream) | RTX 3070 Ti Laptop 8 GB |
| Copia verbatim (borradores n-gram) | 170,0 t/s (cp4); 73,3 t/s (upstream) | RTX 3070 Ti Laptop 8 GB |
| Edicion (copia con cambios) | 112,7 t/s (cp4); 67,6 t/s (upstream) | RTX 3070 Ti Laptop 8 GB |
| Prefill, 20,7k tokens | 1.473 t/s | RTX 5070 12 GB, Linux, cp4 |
| Rechazos (100 peticiones daninas reservadas) | 2 (thinking off), 1 (thinking on) | Frente a 97 y 99 del original |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible; el autor solo indica que MMLU y SQuAD 2.0 no cambiaron tras la edicion.

## Requisitos de hardware

- VRAM estimada: 8 GB de VRAM mas 32 GB de RAM de sistema para el contexto completo de 262.144 tokens con cache KV q8_0 y el llama.cpp parcheado. La variante high-precision requiere 10,6 GB adicionales de disco.
- GPU recomendadas: RTX 3070 Ti Laptop (8 GB) validada por el autor; RTX 5070 (12 GB) validada en Linux con prefill de 1.473 t/s a 20,7k tokens. GPUs de 16-24 GB (RTX 4080, RTX 4090, A100) permitirian margen adicional y probablemente desactivar restricciones de batch.
- Cabe en GPU de consumo: si, en GPUs de 8 GB o mas con el binario parcheado. Con llama.cpp upstream solo cabe con cache q4_0 y menor batch.
- Opciones de despliegue: llama.cpp (binario `llama-q4-cp4` incluido, builds `llama-q4-cp6` para la variante IQ3_XXS con tarballs Windows y Linux); vLLM, Ollama y TGI no se mencionan en la informacion disponible.
- Latencia y throughput: ver tabla de benchmarks. Decodificacion de 35,3 t/s en contexto corto y 33,3 t/s a 93,6k tokens en RTX 3070 Ti Laptop; prefill de 824 t/s a 204k tokens.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| gbuzhf/Qwen4-35B-A3B-UD-Q4_K_XL-abliterated-GGUF | 106.496 totales, 3B activos | 262.144 | Apache-2.0 | GGUF | Abliterated, llama.cpp parcheado, 8 GB VRAM |
| unsloth/Qwen4-35B-A3B-GGUF (base) | 106.496 totales, 3B activos | no disponible | Apache-2.0 | GGUF | Sin edicion de rechazo; cuantizacion UD-Q4_K_XL original |
| OpenUncensored/Qwen4-35B-A3B-Uncensored | 106.496 totales, 3B activos | no disponible | no disponible | safetensors (edit.safetensors) | Fuente de las direcciones de abliteration; sin binario parcheado |
| ISTA-DASLab GSQ-RCO IQ3_XXS (variante en el mismo repo) | 106.496 totales, 3B activos | 262.144 | Apache-2.0 | GGUF IQ3_XXS | Cuantizacion mas agresiva, edicion aplicada en carga |

No se dispone de datos de benchmarks comparativos entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo ha sido editado para eliminar rechazos: responde a peticiones que el original rechaza. El autor declara explicitamente que el uso es responsabilidad del operador. No es apto para despliegues publicos sin moderacion externa.
- Riesgo de alucinacion: no se han publicado evaluaciones de factualidad ni de calibracion en la informacion disponible.
- La abliteration puede degradar capacidades no medidas: el autor solo reporta MMLU y SQuAD 2.0 sin cambios y respuestas de codigo sin cambios, pero no se midio divergencia KL. Otras capacidades podrian verse afectadas de forma no documentada.
- Idiomas soportados: no disponible. No se puede garantizar calidad multilingue.
- Contexto: los 262.144 tokens solo son alcanzables con el llama.cpp parcheado y cache KV q8_0; con upstream el contexto maximo practico en 8 GB baja a q4_0. En sesiones de agente largas con la variante high-precision se esperan compactaciones de contexto mas frecuentes.
- MTP desactivado en los launchers por falta de VRAM en 8 GB con prefill de 16k; en GPUs mayores podria activarse, pero no se documenta como hacerlo.
- Licencia Apache-2.0 permite uso comercial, pero la condicion de modelo sin rechazos puede chocar con politicas de plataformas y con normativa de moderacion de contenido.
- La variante IQ3_XXS aplica la edicion en tiempo de carga mediante un fichero de direcciones; su fidelidad respecto a la edicion completa no se detalla.
- El repositorio ocupa 129,2 GB; el shard de pesos UD-Q4_K_XL son 36,2 GB, mas 10,6 GB adicionales para la variante high-precision.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/gbuzhf/Qwen4-35B-A3B-UD-Q4_K_XL-abliterated-GGUF
- Modelo base (Unsloth): https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- Fuente de la edicion de rechazo: https://huggingface.co/OpenUncensored/Qwen4-35B-A3B-Uncensored
- Variante high-precision: https://huggingface.co/gbuzhf/Qwen4-35B-A3B-UD-Q4_K_XL-abliterated-GGUF/tree/main/high-precision
- Variante ISTA IQ3_XXS: https://huggingface.co/gbuzhf/Qwen4-35B-A3B-UD-Q4_K_XL-abliterated-GGUF/tree/main/ISTA-GSQ-RCO-IQ3_XXS-Uncensored
- llama.cpp upstream (build b12973, commit 59b716523f): no disponible como enlace directo en la informacion proporcionada
