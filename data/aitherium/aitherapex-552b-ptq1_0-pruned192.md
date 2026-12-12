# Aitherium/AitherApex-552B-PTQ1_0-Pruned192

## Resumen

AitherApex-552B-PTQ1_0-Pruned192 es una cuantizacion extrema del modelo DeepSeek-V4.1-Flash realizada por Aitherium, un proyecto centrado en inferencia local soberana. Se trata de un modelo Mixture-of-Experts (MoE) disperso de 552.000 millones de parametros teoricos que, tras aplicar poda de expertos y cuantizacion ternaria de 1 bit, se reduce a un artefacto de unos 61,2 GiB residente en GPU mas 195 GiB de tablas Engram almacenadas en NVMe. El objetivo es ejecutar un modelo de escala frontera en un unico equipo de escritorio con 128 GB de memoria unificada, como un NVIDIA DGX Spark GB10 o un Mac Studio de 128 GB.

La innovacion principal reside en dos tecnicas combinadas: una poda conjunta de expertos segun la norma de Frobenius de las proyecciones gate, up y down (192 de 384 expertos por capa, garantizando supervivencia del triplet completo), y una cuantizacion ternaria PTQ1_0 (tipo GGUF 150, "LB2") con ventana deslizante y zero-staging. Ademas, las tablas Engram de las capas 1 y 14, que suman 195 GiB, se transmiten desde NVMe mediante un pool de 16 hilos con `pread()`, logrando una latencia de 8,07 ms por token.

El modelo solo es utilizable con el runtime propietario `awzeal-d` (Rust, sin Python), ya que ni llama.cpp ni las herramientas estandar soportan el tipo de cuantizacion PTQ1_0 ni el mecanismo Engram de DeepSeek-V4.1. Su relevancia actual radica en demostrar que es posible servir un MoE de mas de 500.000 millones de parametros en hardware de consumo profesional con coste cero de nube, a cambio de un throughput muy limitado (7,63 tok/s en batch=1).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE disperso (DeepSeek-V4.1) con MLA attention y capas Engram |
| Parametros totales | 552B (nominales del modelo base; tras poda 192/384 expertos por capa) |
| Parametros activos | no disponible |
| Longitud de contexto | 32.768 tokens (`max_ctx=32768` en la configuracion de referencia) |
| Tipos de cuantizacion | PTQ1_0 (ternaria 1 bit, GGUF tipo 150, "LB2") para expertos enrutados; Q4_K/Q6_K para MLA attention, normas, routers, embeddings y LM head |
| Idiomas soportados | en, zh |
| Licencia | MIT |
| Formato de pesos | GGUF (dividido en shards de hasta 24 GiB: 3 partes de pesos + 8 partes de Engram) |

## Arquitectura y entrenamiento

El modelo base es DeepSeek-V4.1-Flash, un transformer MoE disperso con atencion MLA (Multi-head Latent Attention) y 40 capas MoE. AitherApex no reentrena el modelo: aplica post-entrenamiento de cuantizacion y poda sobre los pesos publicados. La poda conjunta `G × U × D` selecciona 192 de los 384 expertos por capa puntuando el producto de las normas de Frobenius de las tres proyecciones (`ffn_gate_exps`, `ffn_up_exps`, `ffn_down_exps`), lo que evita el colapso de interseccion (~48/384 tripletes supervivientes) que produciria una poda independiente por tensor y preserva la salida SwiGLU.

La cuantizacion PTQ1_0 (Zero-Staging Sliding-Window 1-Bit Ternary) reduce los expertos a valores ternarios, mientras que las proyecciones MLA (`q_a`, `q_b`, `kv_a`, `kv_b`, `wo_a`, `wo_b`) y `engram_wkv` se empaquetan en Q4_K/Q6_K con kernels vectorizados (`uint32_t`/`float4` `__ldg`) en `awzeal_deepseek_v4.cu`, reduciendo su huella de 8,198 GB a 4,182 GB. El mecanismo Engram de DeepSeek-V4.1 almacena tablas de n-gramas estaticos en las capas 1 y 14 (`blk.1.engram_wkv` con norma L2 de 95,60, 3,5 veces la norma de salida de la capa 0); omitirlas destruye la coherencia, por lo que se mantienen verbatim en NVMe y se consultan por token. No se dispone de informacion sobre el dataset de entrenamiento original ni sobre fases de RLHF/DPO del modelo base en la informacion proporcionada.

## Capacidades

- Generacion de texto en ingles y chino (unico par de idiomas declarado).
- Razonamiento y generacion de codigo heredados del modelo base DeepSeek-V4.1-Flash (no se detallan capacidades especificas en la model card).
- Soporte de contexto largo de hasta 32.768 tokens con KV cache en fp16.
- Inferencia multi-slot (`--n-slots 2` en la configuracion de referencia), lo que permite atender hasta dos conversaciones concurrentes.
- Despliegue local soberano sin dependencia de nube (coste de facturacion 0,00 USD).
- No se documentan en la informacion disponible capacidades de tool calling, function calling, agentes multi-paso, vision ni audio.

## Casos de uso

- Inferencia local soberana en un unico equipo: el modelo cabe en 61,2 GiB de memoria unificada de un DGX Spark GB10 o Mac Studio de 128 GB, permitiendo servir un MoE de escala frontera sin conexion a Internet ni coste de API.
- Procesamiento por lotes de documentos largos en ingles o chino: con 32.768 tokens de contexto se pueden resumir o extraer informacion de informes, contratos o articulos sin truncar.
- Asistencia de codigo en entornos air-gapped: al ejecutarse completamente en local, es adecuado para organizaciones que no pueden enviar codigo a servicios en la nube.
- Investigacion sobre cuantizacion extrema: sirve como banco de pruebas para estudiar el impacto de la poda conjunta de expertos y la cuantizacion ternaria en la calidad de un MoE de gran escala.
- Despliegue en laboratorios con hardware de memoria unificada: permite experimentar con un modelo de 552B en un solo nodo sin infraestructura de cluster ni pipeline parallelism.
- Evaluacion de runtimes alternativos: util para comparar el rendimiento de `awzeal-d` frente a otros motores de inferencia en escenarios de memoria limitada.
- Prototipado de asistentes multilingues EN/ZH en local: para equipos que trabajan con contenido en ingles y chino y necesitan un modelo autoalojado.

## Benchmarks y rendimiento

La model card no publica resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.). Si incluye mediciones de rendimiento en vivo sobre un NVIDIA DGX Spark (GB10, 121 GiB LPDDR5X, 273 GB/s) con `awzeal-d`:

| Metrica | Valor medido | Condiciones |
|---|---|---|
| Huella en GPU | 61,195 GiB | Cabe en equipo de 128 GB con ~60 GiB de margen |
| Huella Engram en NVMe | 195,2 GiB (0 GiB VRAM) | Pool `pread()` QD=16: 8,07 ms para 48 filas |
| Decodificacion batch=1 | 7,63 tok/s | Bajo carga co-tenant del 96% en GPU |
| TTFT batch=1 | 1.795,5 ms | Misma ejecucion con co-tenant |
| Coste de facturacion | 0,00 USD | Inferencia autoalojada |

No se han publicado resultados de benchmarks de calidad en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: 61,195 GiB residentes en GPU para los pesos; 0 GiB de VRAM para las tablas Engram (195,2 GiB en NVMe).
- Almacenamiento: al menos 259,5 GiB libres en NVMe para los dos GGUF reensamblados (64,3 GiB de pesos + 195,2 GiB de Engram).
- GPU recomendadas: NVIDIA DGX Spark GB10 (121 GiB de memoria unificada) o Apple Mac Studio de 128 GB; el modelo esta compilado para sm_121 (`libawzeal_deepseek_v4_sm121.so`).
- No cabe en GPU de consumo con VRAM dedicada convencional (RTX 4090 de 24 GB, etc.) por el requisito de memoria unificada de 128 GB.
- Despliegue: exclusivamente mediante `awzeal-d` (`awzeal-core`); no es compatible con llama.cpp estandar, Ollama, vLLM ni TGI.
- Latencia y throughput: 7,63 tok/s en decodificacion batch=1 y TTFT de 1.795,5 ms bajo carga co-tenant del 96%; no se publican cifras sin carga.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| AitherApex-552B-PTQ1_0-Pruned192 | 552B (poda 192/384) | 32.768 | PTQ1_0 ternaria + Q4_K/Q6_K | MIT | GGUF en HF, runtime `awzeal-d` |
| DeepSeek-V4.1-Flash (base) | 552B | no disponible | original | no disponible | HF |
| DeepSeek-V4.1-Flash (Full384) | 552B | no disponible | PTQ1_0 sin poda | MIT (segun autor) | anunciado, 2 nodos con pipeline parallelism |

No se dispone de datos de benchmarks que permitan comparar la calidad de AitherApex frente al modelo base ni frente a otras cuantizaciones. La comparativa se limita a parametros, contexto, licencia y disponibilidad.

## Limitaciones y advertencias

- Solo funciona con el runtime `awzeal-d`; no es compatible con llama.cpp, Ollama, vLLM ni TGI, lo que limita la portabilidad y el ecosistema de herramientas.
- La poda de 192 de 384 expertos por capa, aunque preserva los tripletes completos, elimina la mitad de la capacidad del modelo base; no se publican evaluaciones de la degradacion de calidad resultante.
- La cuantizacion ternaria de 1 bit en los expertos introduce perdida de precision adicional cuya magnitud no esta documentada.
- Idiomas limitados a ingles y chino; no se declara soporte de castellano ni de otros idiomas.
- Riesgo de alucinacion no cuantificado: no se han publicado evaluaciones de fidelidad ni tasas de alucinacion.
- Sesgos conocidos: no documentados en la informacion disponible.
- El throughput es muy bajo (7,63 tok/s en batch=1) y el TTFT supera 1,7 s, lo que lo hace inadecuado para aplicaciones interactivas de baja latencia.
- Requiere 259,5 GiB de almacenamiento NVMe y 128 GB de memoria unificada; el hardware compatible es muy restringido (DGX Spark GB10, Mac Studio de 128 GB).
- La licencia MIT se declara en la model card, pero conviene verificar las condiciones del modelo base DeepSeek-V4.1-Flash antes de uso comercial.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validacion por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Aitherium/AitherApex-552B-PTQ1_0-Pruned192
- Blog sobre la arquitectura de streaming: https://blog.aitherium.com/blog/zero-staging-sliding-window-model-streaming-awzeal
- Runtime Rust `awzeal-d`: https://awzeal.a30.run/
- Blog sobre el core Rust sin Python: https://blog.aitherium.com/blog/zero-python-3-plane-rust-core
- Plataforma Aitherium: https://aitherium.com
- Fleet en vivo: https://live.agentvs.ai
- OpenAW: https://www.openaw.org
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash
