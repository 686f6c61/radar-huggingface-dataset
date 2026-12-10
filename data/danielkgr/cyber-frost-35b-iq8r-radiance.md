# Danielkgr/Cyber-Frost-35B-iq8r-radiance

## Resumen

Cyber-Frost 35B IQ8R Radiance es un contenedor de un solo fichero en formato `.rad` (RAD2) que empaqueta una cuantizacion int8 rotada (W8A8) del modelo Blackfrost-AI/Cyber-Frost-35B, un ajuste orientado a seguridad ofensiva y defensiva del Qwen4-35B-A3B. Lo publica Danielkgr en Hugging Face y esta pensado para ejecutarse exclusivamente en el motor Radiance, no en el ecosistema habitual de llama.cpp, Ollama, vLLM o transformers. La conversion es data-free, conserva la torre de vision y la cabeza borrador MTP (multi-token prediction) para decodificacion especulativa.

El modelo subyacente es un Mixture-of-Experts de 35B parametros totales con 3B activos por token, 256 expertos con 8 activos, y una ventana de contexto de 262.144 tokens. La cuantizacion IQ8R mantiene los pesos en int8 con rotacion, lo que segun el autor permite entre 198 y 248 tokens por segundo en un solo stream frente a 47,5 t/s de los mismos pesos en GGUF Q6_K sobre el mismo hardware, con procesamiento de prompt de unos 5.800 t/s.

Su relevancia practica esta en dos frentes: por un lado, demuestra un formato de despliegue alternativo (Radiance) optimizado para GPU AMD RDNA4 en configuracion tensor-parallel de dos tarjetas de escritorio; por otro, ofrece un modelo especializado en ciberseguridad con soporte de tool calling y vision, con licencia Apache 2.0, lo que lo hace apto para uso comercial sin restricciones adicionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (Qwen4-35B-A3B) con torre de vision y cabeza MTP |
| Parametros totales | 35B |
| Parametros activos | 3B por token (256 expertos, 8 activos) |
| Longitud de contexto | 262.144 tokens |
| Tipos de cuantizacion | int8 rotado (W8A8), formato IQ8R; KV cache en int8 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `.rad` (RAD2), contenedor unico para el motor Radiance |

## Arquitectura y entrenamiento

El modelo base es Qwen4-35B-A3B, un transformer de tipo Mixture-of-Experts con 256 expertos y 8 activos por token, lo que da 3B parametros activos sobre 35B totales. Sobre esa base, Blackfrost-AI aplica un ajuste especifico de seguridad (red-team, purple-team, razonamiento y tool use) que da lugar a Cyber-Frost-35B. La model card no detalla el volumen de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO; esos datos no estan disponibles en la informacion proporcionada.

La conversion a IQ8R es data-free: no requiere calibracion con datos y preserva tanto la torre de vision como la cabeza MTP. Esta ultima habilita decodificacion especulativa con 3 tokens borrador por defecto, lo que explica en parte el salto de throughput frente a GGUF. La cuantizacion aplica rotacion sobre los pesos int8 (W8A8) en expertos y tronco. El despliegue se hace mediante tensor parallel 2 sobre dos AMD Radeon AI PRO R9700 (RDNA4), con comunicacion P2P automatica y cable exacto, y KV cache en int8.

## Capacidades

- Generacion de texto y razonamiento con modo de pensamiento configurable (off, low, high, xhigh).
- Conocimiento especializado en ciberseguridad: identificacion de CWE, analisis de vulnerabilidades, tareas de red-team y purple-team.
- Tool calling y function calling, con soporte de argumentos correctos segun la evaluacion del autor (50 de 50 llamadas correctas).
- Razonamiento multi-paso y uso en agentes.
- Vision: la torre de vision se conserva en el fichero y el autor reporta lectura correcta de dos imagenes de prueba.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Decodificacion especulativa mediante cabeza MTP integrada.
- API compatible con OpenAI chat completions a traves del servidor Radiance.

## Casos de uso

- Analisis de vulnerabilidades: el modelo puede recibir un fragmento de codigo o un CVE y clasificar el CWE asociado, explicar el vector de ataque y proponer mitigaciones, apoyandose en su ajuste especifico de seguridad y en el modo de razonamiento alto.
- Asistente de red-team en laboratorio: generacion de hipotesis de explotacion, tecnicas de evasion y planes de pruebas controladas, con trazabilidad mediante tool calling hacia herramientas externas de escaneo.
- Triaje de alertas SOC: conversaciones multi-turno con contexto largo (hasta 262k tokens) para correlacionar logs, alertas y descripciones de incidentes en una sola ventana.
- Automatizacion de respuesta a incidentes: integracion via API OpenAI-compatible en pipelines que consulten el modelo para resumir hallazgos, priorizar acciones y redactar informes tecnicos.
- Auditoria de configuraciones y codigo: revision de ficheros de infraestructura, Dockerfiles o manifiestos Kubernetes con soporte de vision para capturas de paneles de administracion.
- Formacion y concienciacion: generacion de escenarios de phishing simulados y material didactico de seguridad, con control del nivel de razonamiento para ajustar coste y latencia.
- Despliegue en hardware AMD de escritorio: prototipado y demos locales en dos Radeon AI PRO R9700, sin depender de GPUs NVIDIA ni de servicios en la nube.

## Benchmarks y rendimiento

| Metrica | Resultado |
|---|---|
| CyberMetric-500 (precision) | 96,0% (480 de 500) |
| Tool calling (herramienta y argumentos correctos) | 50 de 50 |
| Throughput en un stream | 198 a 248 t/s |
| Throughput en 8 streams | 596 t/s |
| Throughput GGUF Q6_K equivalente (mismo hardware) | 47,5 t/s |
| Procesamiento de prompt | ~5.800 t/s |
| Prompt de 147k tokens | 26 segundos |
| Tiempo de carga en frio hasta primer token | 13 segundos |

No se han publicado resultados de benchmarks generales (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM: el fichero ocupa 54,9 GiB, repartidos en tensor parallel 2 sobre dos GPU; aproximadamente 27,5 GiB por tarjeta.
- RAM del sistema: unos 27 GiB adicionales.
- GPU recomendadas: dos AMD Radeon AI PRO R9700 (RDNA4) con nodos `/dev/dri/renderD128` y `renderD129`, grupos video y render, y `seccomp=unconfined`.
- No cabe en una unica GPU de consumo convencional; el diseno apunta a dos tarjetas profesionales AMD de escritorio.
- Opciones de despliegue: exclusivamente el motor Radiance (imagen `stilldeadcode/radiance:2.5.0`). No carga en llama.cpp, Ollama, LM Studio, vLLM ni transformers.
- Latencia y throughput: 13 s de carga en frio, 198-248 t/s en un stream, 596 t/s con 8 streams, ~5.800 t/s de prefill.
- Ajustes relevantes: `checkpoint-slots: 32` para evitar stalls largos de decodificacion; `max-num-seqs: 8`; `kv-cache-dtype: i8`; `num-speculative-tokens: 3`; `prefix-cache-mib: 4096`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Cyber-Frost 35B IQ8R Radiance | 35B (3B activos) | 262.144 | `.rad` (Radiance) | Apache 2.0 | Hugging Face, motor Radiance |
| Cyber-Frost 35B (upstream) | 35B (3B activos) | no disponible | safetensors | Apache 2.0 | Hugging Face |
| Qwen4-35B-A3B (base) | 35B (3B activos) | no disponible | safetensors | no disponible | Hugging Face |
| Mismos pesos en GGUF Q6_K | 35B (3B activos) | 262.144 | GGUF | Apache 2.0 | conversion propia en llama.cpp |

La comparativa se limita a las variantes del mismo modelo y su base, ya que la informacion proporcionada no incluye datos de rendimiento de modelos alternativos de la misma categoria.

## Limitaciones y advertencias

- El fichero solo carga en el motor Radiance; no es compatible con llama.cpp, Ollama, LM Studio, vLLM ni transformers.
- Requiere hardware AMD RDNA4 con dos GPU y configuracion especifica de dispositivos y grupos; no se ha validado en otras plataformas segun la informacion disponible.
- No se deben fijar valores de `reasoning-effort` en el servidor: el template Qwen4 ya usa `high` por defecto y un cliente con `enable_thinking=false` provoca error 400 por conflicto.
- Los valores `medium` y `max` se rechazan salvo que se mapeen explicitamente (`medium: high`, `max: xhigh`).
- Un `top-k` de -1 rompe el muestreo en Radiance; usar 0 o un valor positivo.
- El `checkpoint-slots` por defecto fija unos 20 GiB y puede causar stalls largos de decodificacion; con 0 cada conversacion vuelve a prefillar el prefijo compartido.
- Riesgo de alucinacion inherente a los modelos generativos, especialmente en dominios de seguridad donde una recomendacion erronea puede tener consecuencias graves.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Idiomas soportados: no disponibles; conviene validar el comportamiento en castellano antes de produccion.
- El ajuste de seguridad no sustituye la validacion humana en tareas de red-team; su uso debe enmarcarse en entornos autorizados.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen4 y el ajuste de Blackfrost pueden tener condiciones adicionales no detalladas en la informacion disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Danielkgr/Cyber-Frost-35B-iq8r-radiance
- Modelo upstream: https://huggingface.co/Blackfrost-AI/Cyber-Frost-35B
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Motor Radiance (Docker Hub): https://hub.docker.com/r/stilldeadcode/radiance
- Hermano de 180B: https://huggingface.co/Danielkgr/CYBER-FROST-3.8-iq3t-radiance
