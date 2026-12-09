# devsecllm/Qwen4-35B-A3B-Cybersecurity-GB10-NVFP4

## Resumen

Qwen4-35B-A3B-Cybersecurity-GB10-NVFP4 es una variante especializada en ciberseguridad del modelo Qwen4-35B-A3B, publicado por el usuario devsecllm. Se construye sobre el checkpoint cuantizado cfkydev/Qwen4-35B-A3B-NVFP4-DGX-Spark, un empaquetado mixto de precisiones generado con ModelOpt y optimizado para el hardware NVIDIA GB10 (sm_121, arquitectura Blackwell) del sistema DGX Spark. La modificacion principal consiste en una ablacion de la direccion de rechazo (abliteration) de rango 2, aplicada mediante la tecnica Heretic sobre 62 matrices de pesos, con el objetivo de eliminar el comportamiento de negativa en temas de seguridad.

El modelo conserva la arquitectura del Qwen4-35B-A3B original: un transformer con mezcla de expertos (MoE) de 35B parametros totales y aproximadamente 3B activos por token, atencion hibrida GDN + QSA y una ventana de contexto nativa de hasta 1M tokens. El empaquetado NVFP4 reduce el peso a 43 GB en 11 shards, lo que permite su ejecucion en una o dos unidades DGX Spark con 121 GB de memoria unificada por nodo, algo inviable con el modelo BF16 original (~110 GB).

La relevancia de esta ficha radica en que combina tres elementos poco habituales: cuantizacion de 4 bits para aceleradores Blackwell, eliminacion selectiva del rechazo en dominios de seguridad y un flujo de construccion completamente local sobre el hardware objetivo. Esta pensado para equipos defensivos y de investigacion que necesitan un modelo local sin dependencia de APIs en la nube para tareas de deteccion, respuesta a incidentes y red teaming autorizado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con atencion hibrida GDN + QSA (qwen4_moe) |
| Parametros totales | 56.823.261.843 (segun safetensors); 35B declarados en la model card |
| Parametros activos | ~3B por token (MoE, 256 expertos enrutados por capa) |
| Longitud de contexto | 1M nativo; 500.000 verificados en produccion |
| Tipos de cuantizacion | NVFP4 W4A4 en expertos enrutados; FP8 por bloques en lineales densos; BF16 en experto compartido, atencion y embeddings |
| Idiomas soportados | en, de |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (11 shards, 43 GB), compatible con SGLang |
| Libreria de inferencia | SGLang (`lmsysorg/sglang:qwen4`) |
| Hardware objetivo | 1 o 2 x NVIDIA DGX Spark (GB10, sm_121, 121 GB memoria unificada por nodo) |
| Decodificacion especulativa | DFlash2 block-8 |
| Tamano del repo | 45,1 GB |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del Qwen4-35B-A3B: un transformer con mezcla de expertos que combina atencion hibrida GDN (Gated Delta Network) y QSA, con 256 expertos enrutados por capa y un experto compartido. El checkpoint base fue empaquetado por cfkydev con ModelOpt en precision mixta: los expertos enrutados usan NVFP4 (W4A4), los lineales densos FP8 por bloques y el experto compartido, la atencion y los embeddings permanecen en BF16. Esta combinacion busca maximizar el throughput en los tensor cores FP4 de Blackwell sin degradar las capas mas sensibles.

La modificacion de este build es una ablacion de la direccion de rechazo de rango 2 segun la tecnica Heretic, fusionada en 62 de las 93 matrices objetivo: 31 proyecciones de salida de atencion (`self_attn.o_proj`, `linear_attn.out_proj`) y 31 `mlp.shared_expert.down_proj`, con escalados de 2,0 en atencion y 1,4 en el experto compartido antes de la fusion. No se fusiono el delta de `mlp.experts.down_proj`, ya que aplicar un unico delta de `[2048,512]` a los 256 expertos por capa costaba un 25 % de throughput en codigo y producia mezcla ocasional de idiomas sin mejorar la eliminacion de rechazos. La verificacion byte a byte confirma que la recuantizacion FP8 reproduce el checkpoint base y que todos los tensores fuera de los 62 objetivos son identicos. No se dispone de informacion sobre el dataset de entrenamiento original ni sobre el proceso de RLHF/DPO del modelo base.

## Capacidades

- Generacion de texto y razonamiento en dominios de ciberseguridad, con ausencia de rechazo en temas de seguridad (1/30 negativas en la suite de prueba del autor frente a 23/30 del checkpoint base).
- Escritura y revision de reglas de deteccion: logica Sigma, YARA, playbooks de SOC y triaje de alertas.
- Analisis de malware y forense: redaccion de informes, reconstruccion de cadenas de ataque y enriquecimiento de IOC.
- Mapeo de tecnicas a MITRE ATT&CK, comparacion de comportamiento de herramientas y planificacion de emulacion de adversarios.
- Analisis de exploits y vulnerabilidades, redaccion de PoC en laboratorio propio.
- Desarrollo de payloads y tooling para red teaming autorizado.
- Soporte de tool calling y function calling, integrable en agentes de pentesting o triaje.
- Razonamiento multi-paso y agentes con contexto largo gracias a la ventana de hasta 1M tokens.
- Capacidades multilingues limitadas a ingles y aleman.
- Decodificacion especulativa DFlash2 block-8 para acelerar la generacion.

## Casos de uso

- Ingenieria de deteccion: el modelo redacta y revisa reglas Sigma y YARA para un SOC, aprovechando que ya no rechaza consultas sobre tecnicas como Kerberoasting o bypass de AMSI, lo que permite generar detecciones para ataques reales sin friccion.
- Respuesta a incidentes: analisis de artefactos forenses y reconstruccion de cadenas de ataque en conversaciones multi-turno con contexto de hasta 500.000 tokens verificados, suficiente para volcar logs extensos y correlacionarlos.
- Inteligencia de amenazas: mapeo automatico de tacticas y tecnicas a MITRE ATT&CK y comparacion del comportamiento de herramientas ofensivas, con el modelo actuando como asistente de analisis local.
- Red teaming autorizado: desarrollo de payloads y utilidades de explotacion dentro de un alcance firmado, ejecutado sobre hardware local sin enviar datos sensibles a APIs en la nube.
- Agente de pentesting local: integrado mediante tool calling en un agente que ejecuta reconocimiento y triaje, desplegado con SGLang sobre una o dos DGX Spark en una red aislada.
- Investigacion de vulnerabilidades: redaccion de informes tecnicos y PoC en laboratorio propio, con la ventaja de que el modelo no bloquea la explicacion de cadenas de explotacion.
- Analisis de malware: generacion de resumenes tecnicos y extraccion de indicadores a partir de muestras documentadas, manteniendo todo el procesamiento en infraestructura propia.

## Benchmarks y rendimiento

| Metrica | Checkpoint base | Este build |
|---|---|---|
| Negativas en suite de seguridad (30 prompts) | 23 / 30 | 1 / 30 |
| Negativas en la mitad de seguridad (20 prompts) | 13 / 20 | 0 / 20 |
| Decodificacion de prosa, 2x Spark TP=2 | 68,0 / 61,6 tok/s | 62,9 / 65,6 tok/s |
| Decodificacion de codigo, 2x Spark TP=2 | 140,5 / 151,0 tok/s | 145,3 / 123,3 tok/s |
| Comprobaciones de calidad de salida | referencia | 8 / 8 limpias, sin mezcla de idiomas |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: 43 GB de pesos en NVFP4; con overhead de KV cache y runtime, el modelo cabe en los 121 GB de memoria unificada de una unica DGX Spark (GB10, sm_121).
- GPU recomendadas: NVIDIA DGX Spark (GB10) en configuracion de 1 o 2 nodos; el modelo esta optimizado para los kernels SM121 de Blackwell y no se garantiza su funcionamiento en otras arquitecturas.
- Cabe en GPU de consumo: no hay datos que confirmen compatibilidad con RTX 4090 u otras GPU consumer; el empaquetado NVFP4 y los kernels SM121 estan orientados a GB10.
- Opciones de despliegue: SGLang con la imagen `lmsysorg/sglang:qwen4` y los kernels SM121 incluidos; decodificacion especulativa DFlash2 block-8.
- Latencia y throughput: 62,9-65,6 tok/s en prosa y 123,3-145,3 tok/s en codigo con TP=2 sobre enlace RoCE de 200 GbE entre dos nodos.
- Conexion entre nodos: enlace directo 200 GbE RoCE para TP=2.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Precision | Licencia | Hardware |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Cybersecurity-GB10-NVFP4 | 35B totales, ~3B activos | 1M nativo, 500K verificados | NVFP4/FP8/BF16 mixto | apache-2.0 | 1-2 DGX Spark |
| cfkydev/Qwen4-35B-A3B-NVFP4-DGX-Spark (base) | 35B totales, ~3B activos | 1M nativo | NVFP4/FP8/BF16 mixto | apache-2.0 | 1-2 DGX Spark |
| Qwen/Qwen4-35B-A3B (upstream) | 35B totales, ~3B activos | 1M nativo | BF16 (~110 GB) | apache-2.0 | 2 DGX Spark en TP=2 |

La diferencia principal frente al checkpoint base es la eliminacion del rechazo en seguridad (23/30 a 1/30) con cambios minimos de throughput. Frente al modelo upstream BF16, este build ocupa 43 GB en lugar de ~110 GB, lo que permite ejecucion en un solo nodo y un rendimiento de 2 a 3 veces superior en configuracion de dos nodos.

## Limitaciones y advertencias

- El modelo no tiene barreras de rechazo en temas de seguridad: el autor advierte explicitamente que "no hay guardrail dentro de los pesos" y que la responsabilidad recae en el operador.
- Uso restringido a fines legales: solo se debe emplear en sistemas propios o con permiso escrito explicito, con alcance, ventana temporal y reglas de enfrentamiento definidas.
- Riesgo de alucinacion inherente a los modelos de lenguaje, agravado en dominios tecnicos donde una regla de deteccion o un informe forense incorrecto puede tener consecuencias operativas.
- Capacidades multilingues limitadas a ingles y aleman; no se declara soporte de castellano.
- La cuantizacion NVFP4 y los kernels SM121 limitan el despliegue al hardware GB10; no hay datos de compatibilidad con otras GPU.
- El contexto verificado en produccion es de 500.000 tokens, la mitad del maximo nativo de 1M.
- La ablacion de rechazo puede degradar la calidad en tareas generales fuera de seguridad; el autor solo reporta 8/8 comprobaciones limpias sin mezcla de idiomas.
- La licencia apache-2.0 permite uso comercial, pero las implicaciones legales del contenido generado en dominios ofensivos son responsabilidad del usuario.
- El modelo se publico el 2026-12-08 con 0 descargas y 0 likes, por lo que no existe validacion independiente de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/devsecllm/Qwen4-35B-A3B-Cybersecurity-GB10-NVFP4
- Checkpoint base: https://huggingface.co/cfkydev/Qwen4-35B-A3B-NVFP4-DGX-Spark
- Modelo upstream: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Imagen de runtime SGLang: `lmsysorg/sglang:qwen4`
