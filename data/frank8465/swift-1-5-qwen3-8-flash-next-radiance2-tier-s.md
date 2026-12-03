# frank8465/Swift-1.5-Qwen3.8-Flash-Next-radiance2-tier-s

## Resumen

Swift-1.5-Qwen3.8-Flash-Next-radiance2-tier-s es una cuantización GPTQ de 4 bits del modelo ukisai/Swift1.5-Qwen3.8-Flash-Next, publicada por el usuario frank8465. No se trata de un modelo nuevo, sino de un contenedor de pesos optimizado para el motor de inferencia radiance 2.3.0 sobre GPUs AMD RDNA4 (gfx1201). El checkpoint original en BF16 ocupa 335,3 GiB y esta versión reducida ocupa 117,42 GiB, es decir, un 0,35× del tamaño original, manteniendo el tronco, la delta-net, los mixers, la cabeza de lenguaje y la torre de visión en BF16.

La arquitectura subyacente es un transformer con mezcla de expertos (MoE), tal y como indican las etiquetas del repositorio y la nomenclatura de los tensores cuantizados (ffn_gate_up_exps, ffn_down_exps). El modelo base pertenece a la familia Qwen3.8-Flash-Next, aunque no se dispone de detalles adicionales sobre el número total de parámetros ni la longitud de contexto en la información proporcionada. La relevancia de esta ficha radica en que demuestra un flujo de cuantización selectiva para hardware AMD, con evidencia de calidad medida mediante divergencia KL frente al maestro BF16.

El formato de pesos es propietario (.rad) y solo carga en radiance, no en GGUF ni safetensors. Esto limita su uso a entornos con el motor radiance y GPUs AMD RDNA4, pero ofrece una alternativa práctica para desplegar modelos MoE grandes en hardware de consumo profesional de AMD con una pérdida de calidad medida y documentada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (MoE) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | 16 384 tokens (configurado en el YAML de servicio; máximo del modelo base no disponible) |
| Tipos de cuantizacion | GPTQ w4nl64 (expertos enrutados a 4 bits), BF16 (tronco, delta-net, mixers, cabeza de lenguaje, torre de visión), fp8 de escala fija (tabla n-gram), u2 (cabeza de borrador) |
| Idiomas soportados | en |
| Licencia | swift-open-license-1.0 |
| Formato de pesos | .rad (contenedor propietario de radiance; no GGUF ni safetensors) |

## Arquitectura y entrenamiento

El modelo base es un transformer con mezcla de expertos (MoE). La cuantización aplicada por frank8465 sigue una receta de 19 reglas ordenadas (scripts/qwen4exp-swift15-rad2-s.recipe) en la que los tensores de los expertos enrutados (ffn_gate_up_exps y ffn_down_exps) se cuantizan con GPTQ a 4 bits, grupo de 64, escala fp8_e4m3, segunda escala f32 y transformación fwht128. El resto de tensores se convierten a BF16, salvo dos excepciones deliberadas: la tabla n-gram se mantiene a una escala fp8 fija para no duplicar el tensor más grande del archivo ni el tráfico de cada búsqueda, y la cabeza de borrador se codifica a 2 bits porque los tokens borrador se verifican y su codificación afecta a la tasa de aceptación, no a la salida.

La calibración se realizó con un corpus de 10 030 535 tokens, 1 294 prompts y fragmentos de 8 192 tokens, con una mezcla de código 0,45, prosa 0,30 y tool-calls 0,25, semilla 20261006 y plantilla Froggeric v22.5. La grabación se hizo en 2× R9700 con tp: 2 y expert_tiered, generando 24 768 archivos RADGRAM2 (41 GiB). La evidencia de calidad se midió con el modo KL del motor sobre un corpus de 197 documentos disjuntos del de calibración, con 50 235 posiciones puntuadas y referencia de vocabulario completo.

## Capacidades

- Generación de texto en inglés (único idioma declarado).
- Razonamiento y conversación multi-turno, con contexto configurable de hasta 16 384 tokens.
- Soporte de tool calling / function calling, evidenciado por la inclusión de tool-calls en el corpus de calibración.
- Capacidades de visión, ya que la torre de visión se mantiene en BF16 en el contenedor.
- Decodificación especulativa mediante cabeza de borrador a 2 bits (u2), configurable con num-speculative-tokens.
- Búsqueda n-gram asistida mediante tabla fp8 de escala fija.
- Capacidades multilingües: solo inglés declarado; no se documentan otros idiomas.

## Casos de uso

- Despliegue de un modelo MoE grande en GPUs AMD RDNA4: el contenedor .rad está diseñado específicamente para gfx1201 y el motor radiance 2.3.0, lo que permite ejecutar un modelo de 335 GiB en BF16 con 117 GiB de pesos en hardware AMD de gama profesional.
- Servicio de generación de texto con contexto medio: con max-model-len de 16 384 y kv-cache en i8, es adecuado para asistentes conversacionales que necesitan ventanas de contexto moderadas sin agotar la VRAM.
- Integración en pipelines con tool calling: el corpus de calibración incluye un 25 % de tool-calls, lo que sugiere que el modelo conserva capacidad para invocar funciones en flujos de agentes.
- Prototipado de aplicaciones multimodales: la torre de visión en BF16 permite procesar imágenes junto con texto, aunque no se detallan las tareas de visión soportadas.
- Inferencia con decodificación especulativa: la cabeza de borrador a 2 bits permite activar decodificación especulativa para reducir latencia en generación autoregresiva, verificando los tokens borrador contra el modelo principal.
- Evaluación de calidad de cuantización: los artefactos incluidos (kld-tier-s.json, kld-tier-s-i8.json, summary.md) permiten reproducir la medición de divergencia KL y comparar configuraciones de caché KV (bf16 frente a i8) en un entorno controlado.
- Investigación en cuantización selectiva: la receta de 19 reglas y los scripts de reproducción sirven como referencia para aplicar GPTQ a otras arquitecturas MoE con mezcla de precisiones.

## Benchmarks y rendimiento

La model card proporciona evidencia de calidad mediante divergencia KL frente al maestro BF16, no benchmarks estándar (MMLU, HumanEval, GSM8K). Se presentan los datos disponibles:

| Medido con | KL media | Mediana | p90 | p99 | p99.9 | Máx | Top-1 | Ratio ppl |
|---|---|---|---|---|---|---|---|---|
| Caché KV bf16 | 0,015334 | 0,001260 | 0,0321 | 0,1999 | 0,8163 | 3,199 | 97,372 % | 1,04039 |
| Caché KV i8 | 0,014393 | 0,001130 | 0,0309 | 0,2019 | 0,7931 | 3,850 | 97,619 % | 1,03324 |

Ambas filas corresponden al contenedor frente al maestro BF16, sobre 50 235 posiciones puntuadas y 197 documentos. El modo i8 es el recomendado para servicio porque reduce a la mitad el coste de un token de contexto y en este corpus no midió peor. No se han publicado resultados de benchmarks estándar en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el contenedor pesa 117,42 GiB; con tp: 2 y host-pool-mib: 110000, se recomienda un pool de host de 110 GB y weights-disk-tier activado para descargar pesos a disco.
- GPU recomendadas: AMD RDNA4 (gfx1201), como la R9700; la grabación de calibración se realizó en 2× R9700 con tp: 2.
- Cabe en consumer GPU: no en GPUs de consumo convencionales; requiere hardware AMD RDNA4 profesional y configuración multi-GPU (tp: 2) o tiering a disco.
- Opciones de despliegue: exclusivamente el motor radiance 2.3.0 (docker.io/stilldeadcode/radiance:2.3.0); no compatible con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la información proporcionada. La configuración de servicio usa max-num-seqs: 4, max-num-batched-tokens: 4096 y num-speculative-tokens: 0.

## Comparativa con modelos similares

No se dispone de datos de otros modelos comparables en la información proporcionada. La comparación más directa es con el checkpoint BF16 del que deriva:

| Modelo | Formato | Tamano | Precision expertos | Licencia | Hardware |
|---|---|---|---|---|---|
| Swift-1.5-Qwen3.8-Flash-Next (BF16) | safetensors (presumible) | 335,3 GiB | BF16 | swift-open-license-1.0 | no disponible |
| Swift-1.5-Qwen3.8-Flash-Next-radiance2-tier-s | .rad | 117,42 GiB | w4nl64 | swift-open-license-1.0 | AMD RDNA4 (gfx1201) |

No se conocen otras cuantizaciones del mismo modelo base ni alternativas de la misma categoría en la información disponible.

## Limitaciones y advertencias

- El formato .rad solo carga en el motor radiance; no es compatible con GGUF, safetensors ni otras herramientas estándar.
- Requiere hardware AMD RDNA4 (gfx1201); no funciona en GPUs NVIDIA ni en AMD de generaciones anteriores.
- El modelo solo declara soporte de inglés; no se documentan capacidades multilingües.
- La licencia swift-open-license-1.0 es de tipo "other"; es necesario revisar el enlace de licencia del modelo base para conocer las restricciones de uso comercial.
- La cuantización introduce pérdida de calidad: KL media de 0,0153 y ratio de perplejidad de 1,040 frente al maestro BF16; el top-1 es del 97,37 %.
- No hay expertos protegidos en esta build: todos los expertos enrutados están a 4 bits, lo que puede afectar a tareas que dependan de expertos especializados.
- Riesgo de alucinación inherente al modelo base; no se documentan sesgos conocidos en la información disponible.
- El repositorio tiene 0 descargas y 1 like, por lo que no hay evidencia de uso en producción ni validación comunitaria.
- La longitud de contexto máxima del modelo base no está disponible; la configuración de servicio limita a 16 384 tokens.
- El tamaño del repositorio (126,1 GB) y la necesidad de tiering a disco implican requisitos de almacenamiento y E/S considerables.

## Enlaces

- Hugging Face: https://huggingface.co/frank8465/Swift-1.5-Qwen3.8-Flash-Next-radiance2-tier-s
- Modelo base: https://huggingface.co/ukisai/Swift1.5-Qwen3.8-Flash-Next
- Licencia: https://huggingface.co/ukisai/Swift-Qwen3.8-Flash-Next/blob/main/LICENSE
- Motor radiance: https://codeberg.org/StillDeadcode/radiance
- Contenedor del motor: docker.io/stilldeadcode/radiance:2.3.0
