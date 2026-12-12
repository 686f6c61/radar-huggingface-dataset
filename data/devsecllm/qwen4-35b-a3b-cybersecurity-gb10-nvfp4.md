# devsecllm/Qwen4-35B-A3B-Cybersecurity-GB10-NVFP4

## Resumen

Qwen4-35B-A3B-Cybersecurity-GB10-NVFP4 es una variante especializada del modelo Qwen4-35B-A3B de Alibaba, publicada por el usuario devsecllm. Se trata de un modelo de mezcla de expertos (MoE) con 35B parametros totales y aproximadamente 3B activos, al que se le ha aplicado una ablacion de la direccion de rechazo (proceso conocido como abliteration) sobre 62 matrices de pesos, ademas de una cuantizacion mixta NVFP4/FP8/BF16 optimizada para el hardware NVIDIA DGX Spark (GB10, sm_121). El objetivo declarado es eliminar el comportamiento de rechazo en temas de seguridad informatica para tareas de red team y blue team.

El modelo parte del checkpoint cfkydev/Qwen4-35B-A3B-NVFP4-DGX-Spark y conserva la arquitectura hibrida GDN + QSA del modelo base, con capacidades multimodales declaradas (aunque solo el texto esta verificado en esta build) y una ventana de contexto nativa de 1M tokens, de la que el autor afirma haber verificado 500.000 en produccion. Los pesos ocupan 43 GB repartidos en 11 shards, y el despliegue se realiza mediante SGLang con kernels SM121 y decodificacion especulativa DFlash2.

La relevancia de esta ficha radica en que ilustra una practica creciente: adaptar modelos abiertos con tecnicas de ablacion para dominios sensibles (ciberseguridad ofensiva y defensiva) y empaquetarlos para hardware de borde con memoria unificada. El autor documenta con detalle el proceso de merge y cuantizacion, incluyendo mediciones de throughput y prefill en un cluster de dos nodos DGX Spark.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE hibrido GDN + QSA (Qwen4 MoE) con torre multimodal |
| Parametros totales | 56.823.261.843 (segun safetensors); el autor declara 35B totales |
| Parametros activos | Aproximadamente 3B (MoE, 256 expertos enrutados por capa) |
| Longitud de contexto | 1M nativo; 500.000 verificados en produccion |
| Tipos de cuantizacion | NVFP4 W4A4 (expertos enrutados), FP8-block (lineales densos), BF16 (experto compartido, atencion, embeddings, torre de vision) |
| Idiomas soportados | Ingles y aleman (segun metadatos) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (11 shards, 43 GB) |
| Libreria de despliegue | SGLang (`lmsysorg/sglang:qwen4`) |
| Hardware objetivo | 1 o 2 NVIDIA DGX Spark (GB10, sm_121, 121 GB memoria unificada por nodo) |
| Modelo base | Qwen/Qwen4-35B-A3B |
| Checkpoint de partida | cfkydev/Qwen4-35B-A3B-NVFP4-DGX-Spark |
| Modificacion | Ablacion de direccion de rechazo en 62 de 93 matrices objetivo |
| Decodificacion especulativa | DFlash2, block-8 |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura Qwen4 MoE del base: un transformer con mezcla de expertos de 256 expertos enrutados por capa, combinando atencion hibrida GDN (Gated DeltaNet, atencion lineal) y QSA (Qwen Sparse Attention), lo que permite la ventana de 1M tokens. Incluye un experto compartido en BF16 y una torre de vision/video heredada del checkpoint de partida, aunque el autor indica que esta no ha sido probada en esta build.

El entrenamiento original del modelo base no se detalla en la informacion proporcionada (no se especifican tokens de entrenamiento, composicion del dataset ni fases de RLHF/DPO). La intervencion de devsecllm consiste en una ablacion de la direccion de rechazo aplicada a 31 proyecciones de salida de atencion (`self_attn.o_proj`, `linear_attn.out_proj`) con fuerza x2.0 y 31 `mlp.shared_expert.down_proj` con fuerza x1.4. Deliberadamente no se fusiono el delta de `mlp.experts.down_proj`, ya que el autor reporta que costaba un 25% de throughput en codigo y provocaba mezcla de idiomas sin mejora medible en la suite de rechazo. La verificacion byte a byte confirma que el re-cuantizador FP8 reproduce exactamente los bytes del checkpoint de partida, y que los tensores fuera de los 62 objetivos permanecen identicos.

## Capacidades

- Generacion de texto en ingles y aleman, con razonamiento y codigo.
- Respuesta sin rechazo en temas de seguridad informatica: deteccion, respuesta a incidentes, analisis de malware, logica Sigma/YARA, playbooks de SOC.
- Soporte declarado de tool calling y function calling (heredado del modelo base, no verificado explicitamente en esta build).
- Razonamiento multi-paso y uso en bucles de agente, con cache radix para prefijos repetidos.
- Contexto largo: 500.000 tokens verificados, 1M nativo, adecuado para analisis de logs y documentos extensos.
- Capacidades multimodales (vision/video) heredadas pero no probadas en esta build.
- Modo thinking desactivable (la configuracion de referencia usa thinking off).

## Casos de uso

- Ingenieria de deteccion (blue team): generar y revisar reglas Sigma, YARA y consultas de SIEM a partir de descripciones de comportamiento anomalo, aprovechando el contexto largo para incluir logs completos.
- Triaje de alertas en SOC: procesar lotes de alertas y eventos en una sola ventana de contexto de hasta 500k tokens, clasificando severidad y proponiendo pasos de contencion.
- Respuesta a incidentes: analisis de artefactos forenses, lineas de tiempo y trazas de malware, con el modelo actuando como asistente que no rechaza preguntas sobre tecnicas de ataque.
- Red team autorizado: generacion de hipotesis de explotacion, revision de configuraciones y redaccion de informes de pentesting, en entornos con autorizacion explicita.
- Analisis de codigo malicioso: desobfuscacion y explicacion de fragmentos de codigo sospechoso, apoyandose en el rendimiento en generacion de codigo (126,7 tok/s en decodificacion de codigo).
- Despliegue en borde con DGX Spark: inferencia local en un cluster de dos nodos sin cloud, util para equipos que manejan datos sensibles que no pueden salir de la infraestructura propia.
- Procesamiento de documentos largos de seguridad: auditorias de politicas, revision de configuraciones y normativas con prompts de decenas o cientos de miles de tokens (TTFT de ~9,5 s para 65k tokens).

## Benchmarks y rendimiento

El autor no publica resultados de benchmarks estandar (MMLU, HumanEval, GSM8K). Si documenta mediciones propias de rechazo y throughput en 2x DGX Spark con TP=2, bloque 4, KV en FP8, pool de 5M tokens, contexto 500k, temperatura 0 y thinking off.

| Metrica | Checkpoint de partida | Esta build |
|---|---|---|
| Rechazos, suite de 30 prompts | 23/30 | 1/30 |
| Rechazos, mitad de seguridad (20 prompts) | 13/20 | 0/20 |
| Rechazos, sonda de 12 prompts de seguridad IT | 7/12 | 0/12 |
| Comprobaciones de calidad (letras, prosa, codigo, aritmetica) | referencia | 8/8 limpias |

| Protocolo de decodificacion | Rendimiento |
|---|---|
| Prosa, fin natural de respuesta | 76,7 ± 2,5 tok/s |
| Codigo, 768 tokens | 126,7 ± 3,7 tok/s |
| Prosa, 768 tokens forzados (`ignore_eos`) | 84,2 ± 6,5 tok/s |
| Codigo, 768 tokens forzados (`ignore_eos`) | 127,5 ± 8,9 tok/s |

| Tamano de prompt | TTFT | Tasa de prefill |
|---|---:|---:|
| 4,0k tokens | 0,58 / 0,59 s | 6.831 / 6.948 tok/s |
| 16,3k tokens | 2,26 / 2,26 s | 7.240 / 7.219 tok/s |
| 65,6k tokens | 9,58 / 9,53 s | 6.853 / 6.887 tok/s |
| 162,8k tokens | 26,3 s | 6.187 tok/s |

La cache radix respondio a un prompt repetido de 4k en 0,10 s frente a 0,58 s sin cache. El autor advierte que las mediciones A/B anteriores contra el checkpoint de partida se tomaron con KV en BF16 y dos muestras, con ±10% de error, y que la tabla anterior las sustituye.

## Requisitos de hardware

- VRAM/memoria: 43 GB de pesos; el despliegue de referencia usa 2 nodos DGX Spark con 121 GB de memoria unificada cada uno, TP=2, KV en FP8 y pool de 5M tokens.
- GPU recomendadas: NVIDIA DGX Spark (GB10, sm_121); se menciona compatibilidad con kernels SM121 y arquitectura Blackwell.
- No se documenta su funcionamiento en GPU de consumo convencionales (RTX 4090, etc.); el formato NVFP4 y los kernels SM121 estan orientados a GB10.
- Opciones de despliegue: SGLang con la imagen `lmsysorg/sglang:qwen4`, decodificacion especulativa DFlash2 (block-8), chunked prefill con `--chunked-prefill-size 4096` y `max_prefill_tokens 16384`.
- Throughput: 76,7 tok/s en prosa natural y 126,7 tok/s en codigo (TP=2); prefill de 6,2-7,2k tok/s.
- Latencia: TTFT de 0,58 s para 4k tokens y de aproximadamente 26 s para 163k tokens; el autor estima alrededor de minuto y medio para 500k tokens.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Enfoque |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Cybersecurity-GB10-NVFP4 | 35B totales / ~3B activos | 1M (500k verificados) | NVFP4/FP8/BF16 | Apache 2.0 | Ciberseguridad sin rechazo, borde GB10 |
| Qwen/Qwen4-35B-A3B (base) | 35B totales / ~3B activos | 1M | BF16 (original) | Apache 2.0 | Proposito general con rechazo |
| cfkydev/Qwen4-35B-A3B-NVFP4-DGX-Spark | 35B totales / ~3B activos | 1M | NVFP4/FP8/BF16 | Apache 2.0 | Proposito general cuantizado para GB10 |

No se dispone de datos de benchmarks estandar para comparar el rendimiento absoluto con alternativas de la misma categoria; la comparacion se limita a parametros, contexto, licencia y enfoque segun la informacion proporcionada.

## Limitaciones y advertencias

- El modelo ha sido sometido a abliteration: no tiene comportamiento de rechazo en temas de seguridad. El autor advierte explicitamente que "no hay guardrail dentro de los pesos" y que el operador es el guardrail.
- Uso previsto exclusivamente defensivo y ofensivo autorizado; el propio autor remite a la seccion de uso legal antes de servir el modelo. El uso malicioso puede tener implicaciones legales.
- La ablacion puede degradar capacidades generales; el autor reporta 8/8 comprobaciones de calidad limpias, pero no hay evaluaciones exhaustivas publicadas.
- La torre de vision/video esta heredada pero no probada en esta build; no debe asumirse su correcto funcionamiento.
- Idiomas soportados declarados: ingles y aleman. El castellano no figura entre los idiomas soportados.
- Riesgo de alucinacion inherente a los modelos de lenguaje, agravado en un dominio tecnico donde las respuestas erroneas pueden tener consecuencias operativas.
- La cuantizacion NVFP4 y los kernels SM121 limitan el despliegue al hardware GB10; no se documenta portabilidad a otras GPU.
- El autor reporta que la fusion del delta en `mlp.experts.down_proj` provocaba mezcla de idiomas y perdida de throughput, por lo que se omitio; esto puede dejar un residuo de comportamiento de rechazo en los expertos enrutados.
- Las mediciones de rendimiento son del autor, en su propio cluster, con seis muestras por fila; no han sido replicadas de forma independiente.
- La licencia Apache 2.0 permite uso comercial, pero la responsabilidad legal del uso recae en el operador.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/devsecllm/Qwen4-35B-A3B-Cybersecurity-GB10-NVFP4
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Checkpoint de partida: https://huggingface.co/cfkydev/Qwen4-35B-A3B-NVFP4-DGX-Spark
- Imagen de SGLang: `lmsysorg/sglang:qwen4` (no se proporciona URL en la informacion disponible)
