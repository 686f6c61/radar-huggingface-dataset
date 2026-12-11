# HostedPower/RadixArk-Qwen4-35B-A3B-NVFP4-Language-Optimized-v3.2

## Resumen

RadixArk Qwen4 35B-A3B NVFP4 Language-Optimized v3.2 es un derivado del checkpoint cuantizado en NVFP4 `RadixArk/Qwen4-35B-A3B-NVFP4`, publicado por Hosted Power. No se trata de un modelo entrenado desde cero ni de un reentrenamiento: es un merge determinista que sustituye únicamente la cabeza de salida (`lm_head.weight`) del checkpoint base por la versión resultante de aplicar el adaptador LoRA multilingüe de LPFchan v3.2 a escala 1.0. El resto del cuerpo del modelo, configuración, tokenizer y procesadores permanecen idénticos al artefacto original de RadixArk.

El objetivo declarado es mitigar la mezcla indeseada de idiomas (language leakage) en las respuestas, un problema conocido en modelos multilingües de gran tamaño. La intervención es quirúrgica: solo se modifica un tensor de forma `[248320, 2048]` en BF16, dentro del shard `model-00010-of-00011.safetensors`. El modelo conserva la arquitectura Qwen4 con mezcla de expertos (MoE) del checkpoint base, con 56.823.261.843 parámetros totales almacenados en safetensors y un pipeline declarado como `image-text-to-text`.

La relevancia de esta ficha es doble: por un lado documenta un artefacto cuantizado en NVFP4 listo para servir en vLLM sobre hardware Blackwell; por otro, ejemplifica una práctica de publicación con procedencia verificable (hashes SHA-256 por tensor y por shard, manifiesto de derivación y pruebas de estabilidad de servicio). Es un caso útil para quienes necesitan evaluar derivados comunitarios de modelos grandes con garantías de integridad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen4 MoE (mezcla de expertos), checkpoint base cuantizado en NVFP4 |
| Parametros totales | 56.823.261.843 (dato real de safetensors) |
| Parametros activos | no disponible (el nombre indica 35B-A3B, es decir, ~3B activos, pero no se confirma en la informacion proporcionada) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4 (cuerpo del modelo, formato ModelOpt), BF16 en la cabeza de salida (`lm_head.weight`) |
| Idiomas soportados | no disponible (etiqueta `multilingual` en el repo, sin listado concreto) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (11 shards, repo de 46,9 GB) |

## Arquitectura y entrenamiento

El modelo es un transformer MoE de la familia Qwen4. El checkpoint base `RadixArk/Qwen4-35B-A3B-NVFP4` aporta el cuerpo cuantizado en NVFP4 mediante ModelOpt, con revisión fijada `b5e5f103d0413640b83981af5b9cb932fd0e6d53`. Sobre ese artefacto, Hosted Power aplicó el adaptador `LPFchan/Qwen4-35B-A3B-Multilingual-Fix-LoRA` (revisión `b34eb577a3a488f593a992c8f7a2f82cbf940a67`), un LoRA de rango 37 y alpha 37 (multiplicador efectivo 1.0), exclusivamente a la cabeza de salida.

La fórmula de merge documentada es `new_lm_head = BF16(float32(base_lm_head) + 1.0 * (float32(B) @ float32(A)))`. Solo se reescribió el tensor `lm_head.weight` con forma `[248320, 2048]`; los otros 21.229 tensores del shard reescrito resultaron byte-idénticos a la revisión fijada de RadixArk. No hay reentrenamiento, RLHF ni DPO en esta derivación: la "optimización" es la aplicación del adaptador multilingüe ya entrenado por LPFchan. El modelo no es un checkpoint BF16 completo ni recuantiza el cuerpo.

## Capacidades

- Generación de texto y razonamiento heredados del checkpoint Qwen4 base.
- Capacidades multimodales declaradas por el pipeline `image-text-to-text` (entrada de imagen y texto), aunque el detalle no se especifica en la información disponible.
- Mitigación de mezcla de idiomas en la selección de tokens de salida, objetivo principal del adaptador v3.2.
- Soporte multilingüe (etiqueta `multilingual`), sin listado de idiomas concreto.
- Compatibilidad con vLLM y con el runtime y tokenizer requeridos por el modelo base Qwen4.
- Tool calling, function calling, agentes y modo de razonamiento: no disponible en la información proporcionada (probablemente heredados del base, pero no confirmado).

## Casos de uso

- Servicio de chat multilingüe en producción: el adaptador de cabeza de salida reduce la probabilidad de que el modelo responda en un idioma distinto al del usuario, lo que lo hace adecuado para asistentes que atienden a hablantes de varias lenguas en la misma sesión.
- Despliegue en vLLM sobre GPU Blackwell: al estar cuantizado en NVFP4, encaja en servidores con RTX PRO 6000 Blackwell o GPUs de la misma generación, reduciendo huella de memoria frente a un BF16 equivalente.
- Evaluación de derivados comunitarios: sirve como referencia de cómo publicar un merge con procedencia verificable (hashes por tensor y shard, manifiesto de derivación) para equipos que auditan artefactos de terceros.
- Pipelines de atención al cliente con contexto largo: aunque la longitud de contexto no se detalla, el modelo base Qwen4 y el soporte de vLLM permiten gestionar conversaciones multi-turno; conviene validar el límite real antes de producción.
- Generación de contenido asistida por imagen: el pipeline `image-text-to-text` permite tareas de descripción, extracción o respuesta sobre imágenes, útil en herramientas de accesibilidad o moderación visual.
- Investigación sobre leakage lingüístico: permite comparar el comportamiento del checkpoint base frente al derivado con el mismo prompt y parámetros de muestreo, aislando el efecto del adaptador de cabeza.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta métricas de estabilidad de servicio, no de calidad:

| Metrica de servicio | Valor |
|---|---|
| Peticiones completadas | 772 |
| Tokens de salida generados | 309.286 |
| Tokens de prompt procesados | 75.381 |
| Paradas naturales (`stop`) | 450 |
| Paradas por longitud (`length`) | 322 |
| Errores, abortos, OOM, Xid, reinicios | 0 |

Estas cifras avalan integridad del artefacto y estabilidad de servicio, no calidad lingüística ni superioridad frente al base.

## Requisitos de hardware

- VRAM estimada: el repo ocupa 46,9 GB en safetensors; en NVFP4 la inferencia requiere aproximadamente esa cifra más overhead de KV-cache y activaciones, por lo que conviene reservar 50-60 GB según contexto y lote.
- GPU recomendadas: NVIDIA RTX PRO 6000 Blackwell (sistema usado por el autor para verificación y pruebas), así como GPUs Blackwell con soporte NVFP4. Para A100/H100 habría que evaluar compatibilidad NVFP4, que no está confirmada en la información disponible.
- GPU de consumo: no cabe en RTX 4090 (24 GB) ni en GPUs de 32 GB en NVFP4; se necesitaría cuantización adicional (p. ej. GGUF) que no se ofrece en este repo.
- Despliegue: vLLM, con `--trust-remote-code` y fijando una revisión inmutable del Hub en producción. Otros runtimes (llama.cpp, Ollama, TGI) no están documentados para este artefacto.
- Latencia y throughput: no disponibles; el autor no publica métricas de latencia ni tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Notas |
|---|---|---|---|---|---|
| Este derivado (HostedPower v3.2) | 56,8B totales | no disponible | NVFP4 + lm_head BF16 | Apache-2.0 | Merge de cabeza multilingüe, verificado con hashes |
| RadixArk/Qwen4-35B-A3B-NVFP4 | no disponible | no disponible | NVFP4 | Apache-2.0 | Checkpoint base sin adaptador |
| LPFchan/Qwen4-35B-A3B-Multilingual-Fix-LoRA | no disponible | no disponible | LoRA (rango 37) | no disponible | Adaptador de cabeza, no modelo completo |

No se dispone de datos de benchmarks ni de otros modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- El adaptador puede alterar la selección de tokens en tareas que no son de idioma; hay que validar corrección, seguridad, tool use, salida estructurada y contexto largo antes de desplegar.
- No se garantiza que el leakage multilingüe sea imposible; solo se mitiga. Evaluar con prompts y parámetros de muestreo propios.
- Hereda sesgos, riesgos de alucinación y limitaciones del modelo Qwen4 base y de la cuantización de RadixArk.
- La cuantización NVFP4 puede degradar ligeramente la calidad frente a BF16; no hay comparativa publicada.
- Longitud de contexto e idiomas soportados no están documentados en la información disponible.
- Licencia Apache-2.0 permite uso comercial, pero conviene revisar las páginas del modelo base y del adaptador por si añaden consideraciones adicionales.
- Repo con 0 descargas y 0 likes: artefacto muy reciente y sin validación comunitaria independiente.
- En producción, fijar una revisión inmutable del Hub en lugar de seguir `main`.

## Enlaces

- Hugging Face: https://huggingface.co/HostedPower/RadixArk-Qwen4-35B-A3B-NVFP4-Language-Optimized-v3.2
- Modelo base: https://huggingface.co/RadixArk/Qwen4-35B-A3B-NVFP4
- Adaptador LoRA: https://huggingface.co/LPFchan/Qwen4-35B-A3B-Multilingual-Fix-LoRA
- Organización RadixArk: https://huggingface.co/RadixArk
- Organización LPFchan: https://huggingface.co/LPFchan
- Hosted Power: https://www.hosted-power.com/
- Manifiesto de derivación: `derivation-manifest.json` en el propio repositorio
