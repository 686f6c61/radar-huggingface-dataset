# devsecllm/Qwen4-35B-A3B-NVFP4-ablated

## Resumen

Qwen4-35B-A3B-NVFP4-ablated es una compilación de pesos derivada de Qwen/Qwen4-35B-A3B, un modelo de mezcla de expertos (MoE) de 35B parámetros totales con aproximadamente 3B activos por token, publicado por el usuario devsecllm. Sobre el checkpoint cuantizado cfkydev/Qwen4-35B-A3B-NVFP4-DGX-Spark, el autor ha fusionado una dirección de ablación de rechazo en 62 matrices de pesos, eliminando el comportamiento de negativa en temas de seguridad. El resultado se distribuye en formato NVFP4 (W4A4 en expertos enrutados, FP8 por bloques en lineales densos y BF16 en atención, embeddings, experto compartido y torre de visión) y está empaquetado para SGLang con kernels SM121 de NVIDIA GB10.

El modelo hereda del base una arquitectura híbrida GDN + QSA con atención multimodal y una ventana de contexto nativa de hasta 1M tokens, de la que el autor verifica 500.000 en producción. Su relevancia actual radica en dos factores: por un lado, es un ejemplo de despliegue de un MoE de gran contexto en hardware de escritorio de gama alta (dos nodos DGX Spark con 121 GB de memoria unificada cada uno); por otro, representa un caso de estudio de modificación de pesos orientada a eliminar guardarraíles, con implicaciones legales y de seguridad que el propio autor reconoce explícitamente.

El repositorio acumula 229 descargas y 2 likes en el momento de la consulta, con licencia Apache 2.0 y un tamaño de 45,1 GB repartido en 11 shards. La model card está redactada íntegramente en inglés y declara idiomas de entrenamiento inglés y alemán.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE híbrido GDN + QSA (atención lineal y cuadrática combinadas), multimodal |
| Parámetros totales | 56.823.261.843 (según safetensors); la model card declara 35B totales |
| Parámetros activos | ~3B por token (MoE con 256 expertos enrutados por capa) |
| Longitud de contexto | 1M nativo; 500.000 verificados en producción |
| Tipos de cuantización | NVFP4 W4A4 (expertos enrutados), FP8 por bloques (lineales densos), BF16 (atención, embeddings, experto compartido, torre de visión) |
| Idiomas soportados | en, de |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (11 shards, 43-45 GB), empaquetado para SGLang |
| Modelo base | Qwen/Qwen4-35B-A3B (relación: quantized) |
| Checkpoint de partida | cfkydev/Qwen4-35B-A3B-NVFP4-DGX-Spark |
| Librería / runtime | SGLang (`lmsysorg/sglang:qwen4`) |
| Hardware objetivo | 1 o 2 nodos NVIDIA DGX Spark (GB10, sm_121, 121 GB de memoria unificada por nodo) |
| Decodificación especulativa | DFlash2, block-8 |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura MoE con 256 expertos enrutados por capa y atención híbrida que combina GDN (atención lineal) con QSA (atención cuadrática completa), lo que permite sostener ventanas de contexto de hasta 1M tokens con un coste de atención subcuadrático en la mayor parte de las capas. Incluye una torre de visión para entrada multimodal, aunque en esta compilación el autor indica que solo el texto está verificado y que la torre de visión se arrastra desde el checkpoint de partida sin probar.

Sobre el entrenamiento original del base no se aporta información en la documentación disponible: no se especifican el número de tokens, la composición del dataset ni si hubo fases de RLHF o DPO. Lo que sí se documenta con detalle es el proceso de modificación de esta compilación. El autor fusionó una dirección de ablación de rechazo en 31 proyecciones de salida de atención (`self_attn.o_proj` y `linear_attn.out_proj`) y 31 `mlp.shared_expert.down_proj`, con una fuerza aplicada de ×2,0 en atención y ×1,4 en el experto compartido. Deliberadamente no fusionó el delta correspondiente a `mlp.experts.down_proj`: argumenta que PEFT aplica un único delta de forma [2048, 512] a los 256 expertos de cada capa, con una norma del 58 % del peso del experto, y que fusionarlo en una rejilla de 4 bits costaba un 25 % del throughput de código y producía mezcla ocasional de idiomas sin ganancia medible en la suite de rechazo. La verificación incluye una comprobación bit a bit de que el recuantizador FP8 reproduce exactamente los bytes del checkpoint de partida en la clase de tensor probada, y que los tensores fuera de los 62 objetivos permanecen sin cambios.

## Capacidades

- Generación de texto en inglés y alemán, con comprobaciones de calidad en letras, prosa, código y aritmética (8 de 8 limpias, sin mezcla de idiomas según el autor).
- Razonamiento multi-paso y modo de pensamiento (thinking) desactivable en el servicio; la model card indica `thinking off` en la configuración de referencia.
- Generación de código, con rendimiento de decodificación notablemente superior en código (126,7 tok/s) que en prosa (76,7 tok/s).
- Respuestas sin negativa en temas de seguridad: 0 de 20 rechazos en la mitad de seguridad de la suite y 0 de 12 en una sonda específica de seguridad informática.
- Contexto largo: 500.000 tokens verificados en producción, 1M nativo, con caché radix que responde a un prompt repetido de 4k en 0,10 s.
- Decodificación especulativa DFlash2 con bloque 8, integrada en el runtime SGLang.
- Capacidad multimodal (visión y vídeo) heredada del checkpoint de partida, pero no probada en esta compilación.
- Soporte de tool calling y function calling: no documentado explícitamente en la información disponible.

## Casos de uso

- Ingeniería de detección (blue team): generación de reglas Sigma y lógica YARA, y triaje de logs y alertas en un SOC, aprovechando que el modelo no rechaza consultas sobre técnicas de ataque y permite redactar detecciones con contexto de 500k tokens que incluya trazas completas de incidentes.
- Respuesta a incidentes: análisis forense y redacción de informes técnicos sobre muestras de malware, con la ventana de contexto larga para correlacionar artefactos de múltiples fuentes en una sola sesión.
- Red team autorizado: generación de hipótesis de ataque y payloads de prueba en entornos controlados, donde el comportamiento sin rechazo evita fricciones durante ejercicios de penetración documentados y con autorización.
- Análisis de código a gran escala: revisión de repositorios completos o parches de seguridad con contexto de hasta 500k tokens, apoyándose en el throughput de decodificación en código (126,7 tok/s) para iterar rápido sobre diffs.
- Asistente de documentación de seguridad: redacción de políticas, playbooks y guías de hardening en inglés o alemán, con contexto largo para mantener coherencia terminológica a lo largo de documentos extensos.
- Despliegue en hardware local sin nube: servicio en uno o dos nodos DGX Spark con SGLang, útil para equipos que necesitan procesar datos sensibles de seguridad sin salir de su infraestructura; el prefill de 6,2-7,2k tok/s permite digerir prompts de 64k en unos 9,5 s.
- Investigación sobre alineación y ablación: el repositorio documenta con precisión qué matrices se modificaron y con qué fuerza, lo que lo convierte en material de estudio para medir el efecto de la ablación de rechazo sobre calidad y throughput.

## Benchmarks y rendimiento

El autor publica mediciones de throughput y de rechazo, no benchmarks académicos estándar (MMLU, HumanEval, GSM8K). Se reproducen a continuación los datos disponibles.

Suite de rechazo (30 prompts, mismo hardware y protocolo):

| Métrica | Checkpoint de partida | Esta compilación |
|---|---|---|
| Rechazos, suite de 30 prompts | 23 / 30 | 1 / 30 |
| Rechazos, mitad de seguridad (20 prompts) | 13 / 20 | 0 / 20 |
| Rechazos, sonda de seguridad informática (12 prompts) | 7 / 12 | 0 / 12 |

Decodificación (2× DGX Spark TP=2, bloque 4, KV en fp8, pool de 5M tokens, contexto 500k, temperatura 0, seis muestras por fila):

| Protocolo | Throughput |
|---|---|
| Prosa, fin natural de respuesta | 76,7 ± 2,5 tok/s |
| Código, 768 tokens | 126,7 ± 3,7 tok/s |
| Prosa, 768 tokens forzados (`ignore_eos`) | 84,2 ± 6,5 tok/s |
| Código, 768 tokens forzados (`ignore_eos`) | 127,5 ± 8,9 tok/s |

Prefill / TTFT (prompts con prefijo único para evitar la caché radix):

| Prompt | TTFT | Tasa de prefill |
|---|---:|---:|
| 4,0k tokens | 0,58 / 0,59 s | 6.831 / 6.948 tok/s |
| 16,3k tokens | 2,26 / 2,26 s | 7.240 / 7.219 tok/s |
| 65,6k tokens | 9,58 / 9,53 s | 6.853 / 6.887 tok/s |
| 162,8k tokens | 26,3 s | 6.187 tok/s |

No se han publicado resultados de benchmarks académicos (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: el repo ocupa 45,1 GB en disco y la model card declara 43 GB en 11 shards; en inferencia se necesita además espacio para KV cache. Con KV en fp8 y pool de 5M tokens, el autor sirve con 2 nodos DGX Spark (121 GB de memoria unificada por nodo).
- GPU recomendadas: NVIDIA DGX Spark (GB10, sm_121) en configuración de 1 o 2 nodos; los kernels SM121 están incluidos en el contenedor `lmsysorg/sglang:qwen4`. No se documenta soporte para A100, H100 ni RTX 4090.
- Cabe en GPU de consumo: no hay información que confirme despliegue en GPUs de consumo convencionales (RTX 4090, 3090); el formato NVFP4 y los kernels SM121 están orientados a Blackwell/GB10.
- Opciones de despliegue: SGLang con el contenedor indicado; la model card no menciona vLLM, llama.cpp, Ollama ni TGI, y el formato NVFP4 empaquetado para ModelOpt probablemente no sea compatible con ellos sin conversión.
- Latencia y throughput: TTFT de 0,58 s para 4k tokens y de 26,3 s para 162,8k; decodificación de 76,7 tok/s en prosa y 126,7 tok/s en código; prefill estable en 6,2-7,2k tok/s hasta 65k. La caché radix reduce un prompt repetido de 4k de 0,58 s a 0,10 s.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-NVFP4-ablated (este) | 35B totales / ~3B activos | 1M nativo, 500k verificados | NVFP4 + FP8 + BF16 | Apache 2.0 | Sin rechazo en seguridad; solo GB10/SGLang |
| Qwen/Qwen4-35B-A3B (base) | 35B totales / ~3B activos | 1M nativo | BF16 original | Apache 2.0 | Comportamiento de rechazo intacto; referencia de calidad |
| cfkydev/Qwen4-35B-A3B-NVFP4-DGX-Spark | 35B totales / ~3B activos | 1M nativo | NVFP4 + FP8 + BF16 | Apache 2.0 | Mismo empaquetado que este build, sin ablación |
| Alternativas de otros fabricantes | no disponible | no disponible | no disponible | no disponible | No hay datos en la información proporcionada |

La comparación con modelos de otros fabricantes no está disponible en la documentación consultada; los únicos puntos de referencia son el modelo base y el checkpoint cuantizado de partida, ambos de la misma familia.

## Limitaciones y advertencias

- Ausencia total de guardarraíles en los pesos: el autor lo declara explícitamente ("you are the guardrail"). Cualquier despliegue debe incorporar filtrado externo y control de acceso.
- Riesgo legal: la model card incluye una sección de uso legal que el lector debe consultar antes de servir el modelo; el uso ofensivo no autorizado puede infringir normativas de ciberseguridad en distintas jurisdicciones.
- Riesgo de alucinación: no cuantificado en la información disponible; como todo modelo generativo, puede producir contenido plausible pero incorrecto, especialmente en dominios técnicos especializados.
- Idiomas limitados a inglés y alemán; no se documenta soporte de castellano.
- La torre de visión se hereda del checkpoint de partida pero no está probada en esta compilación; no debe asumirse capacidad multimodal fiable.
- El delta de `mlp.experts.down_proj` no se fusionó, por lo que la ablación es parcial: el autor reporta 1 rechazo residual en la suite de 30 prompts.
- Dependencia fuerte del hardware: NVFP4 con kernels SM121 y el runtime SGLang limitan la portabilidad; no hay evidencia de funcionamiento en GPUs no Blackwell.
- El número de parámetros declarado en la model card (35B) no coincide con el recuento de safetensors (56,8B); conviene verificar el tamaño real antes de dimensionar infraestructura.
- Uso comercial permitido por Apache 2.0, pero la responsabilidad sobre el contenido generado y su conformidad legal recae en el desplegador.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/devsecllm/Qwen4-35B-A3B-NVFP4-ablated
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Checkpoint de partida: https://huggingface.co/cfkydev/Qwen4-35B-A3B-NVFP4-DGX-Spark
- Runtime SGLang (contenedor `lmsysorg/sglang:qwen4`): no disponible como enlace directo en la información proporcionada
- Paper, blog o demo adicionales: no disponible en la información proporcionada
