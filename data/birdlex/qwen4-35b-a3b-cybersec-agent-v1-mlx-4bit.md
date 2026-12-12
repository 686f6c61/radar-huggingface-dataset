# Birdlex/Qwen4-35B-A3B-CyberSec-Agent-v1-MLX-4bit

## Resumen

Qwen4-35B-A3B-CyberSec-Agent-v1-MLX-4bit es una cuantizacion en 4 bits para Apple Silicon (formato MLX) de un ajuste fino especializado en ciberseguridad ofensiva y agentes autonomos de pentesting. Lo desarrolla el usuario Birdlex sobre el modelo base `dealignai/Qwen4-35B-A3B-UNCENSORED-NVFP4`, a su vez derivado del `Qwen/Qwen4-35B-A3B` de Alibaba. El modelo conserva la arquitectura MoE del backbone original (35B parametros totales, 3B activos) y anade capacidades orientadas a flujos de red-team: tool calling multi-turno estable, encadenamiento de exploits y reduccion de rechazos en trazas de razonamiento.

La relevancia de esta variante concreta es que permite ejecutar un agente de ciberseguridad especializado en un Mac con Apple Silicon (48 GB de memoria unificada o mas), sin depender de GPUs NVIDIA. El checkpoint MLX usa precision mixta de 4.841 bits por peso, protegiendo en 8 bits los 250 modulos ajustados y manteniendo en BF16 el router, el codificador de vision y las conexiones hiperbolicas, mientras que los expertos MoE y las tablas PLE quedan en 4 bits.

El modelo hereda del backbone Qwen4 una ventana de contexto de 1M tokens, modo de razonamiento multinivel (off / low / high / xhigh), codificador de vision y decodificacion especulativa MTP. La licencia es `dealignai-community-v0.3`, de tipo "other", lo que exige revisar los terminos antes de cualquier uso comercial. El repo tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica una publicacion muy reciente (diciembre de 2026).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (qwen4_moe) con atencion lineal, capas self_attn, shared_expert, router, vision encoder y cabeza MTP de decodificacion especulativa |
| Parametros totales | 55.964.571.376 (dato real de safetensors; el autor lo denomina 35B MoE) |
| Parametros activos | 3B (segun model card) |
| Longitud de contexto | 1M tokens (heredado de Qwen4-35B-A3B) |
| Tipos de cuantizacion | MLX mixed-precision 4.841 bpw (affine, g64): 8 bits en 250 modulos ajustados + embed_tokens + lm_head; BF16 en router, vision e hyper-connection; 4 bits en expertos MoE y tablas PLE. Existen tambien NVFP4 y GGUF Q4_K_M en la familia |
| Idiomas soportados | en, zh, ja, ko, de, fr, es, multilingual |
| Licencia | dealignai-community-v0.3 (license: other) |
| Formato de pesos | safetensors en layout MLX (7 shards, 33.9 GB de repo; 32 GiB binarios) |

## Arquitectura y entrenamiento

El modelo parte de `Qwen4-35B-A3B`, un transformer MoE con aproximadamente 35B parametros totales y 3B activos por token, que incorpora atencion lineal en determinadas capas, un modulo de vision, una cabeza MTP (multi-token prediction) para decodificacion especulativa y tablas PLE (probablemente positional/lookup embeddings de gran tamano, 38 GB en BF16). Sobre esa base, `dealignai` produjo una version "uncensored" en NVFP4, y Birdlex aplico un ajuste fino adicional con LoRA en BF16 puro usando entrenamiento 100% on-policy.

El ajuste se restringe unicamente a capas de atencion y shared-expert (250 modulos), con un desplazamiento relativo medio de pesos de 0.0084% en `self_attn.o_proj`. El router, el codificador de vision, la cabeza MTP, las tablas PLE y todos los expertos enrutados permanecen congelados, lo que segun el autor preserva la recuperacion en contexto largo, la capacidad de codigo, la abstencion calibrada y el rendimiento multilingue. El entrenamiento on-policy busca evitar la deriva distribucional que sufren los ajustes off-policy en bases MoE sin censura. No se especifican en la informacion disponible el numero de tokens de entrenamiento ni la composicion exacta del dataset.

## Capacidades

- Generacion de texto y razonamiento con modo de pensamiento multinivel (off / low / high / xhigh) mediante etiquetas think.
- Tool calling y function calling multi-turno, con refuerzo especifico contra JSON malformado y campos de esquema ausentes.
- Razonamiento agentico de multiples pasos y autocorreccion tras errores de herramienta.
- Pentesting autonomo: reconocimiento black-box, auditoria white-box de codigo y rutas, verificacion de PoC y encadenamiento de exploits entre endpoints.
- Cobertura de superficies de ataque: autenticacion/autorizacion, inyeccion, fallos criptograficos y de protocolo, SSRF/XXE y superficies AI/MCP.
- Vision (codificador preservado en BF16) para tareas multimodales.
- Capacidades multilingues en en, zh, ja, ko, de, fr, es.
- Modo "uncensored": reduce avisos moralizantes y rechazos implicitos dentro de las trazas de razonamiento en flujos de seguridad autorizados.
- Compatibilidad con Strix (framework de agentes de pentesting) y con runtimes SGLang, llama.cpp y MLX.

## Casos de uso

- Pentesting autonomo con Strix: el modelo puede ejecutar sesiones de red-team de hasta 80 minutos sobre un objetivo, encadenando reconocimiento, explotacion y verificacion. En la evaluacion del autor detecto 29 vulnerabilidades unicas verificadas frente a 22 del Qwen4 vanilla.
- Auditoria de codigo white-box: tras una filtracion de `.git`, el modelo puede revisar rutas y fuentes expuestas, identificar inyecciones y proponer PoCs verificables, aprovechando su contexto de 1M tokens para analizar repositorios completos.
- Asistente de bug bounty en local: en un Mac con 48 GB de memoria unificada, un investigador puede ejecutar el modelo cuantizado MLX sin enviar datos sensibles a la nube, manteniendo el codigo del objetivo en local.
- Automatizacion de pruebas de seguridad en CI/CD: integrado via tool calling, el modelo puede generar y validar scripts de explotacion controlada contra entornos de staging, con autocorreccion cuando una herramienta devuelve error.
- Analisis de superficies AI/MCP: evaluacion de endpoints de modelos y servidores MCP expuestos, un vector emergente que el ajuste cubre explicitamente.
- Formacion y laboratorios de seguridad: uso en entornos de practica tipo OopsSec Store para entrenar a analistas con un agente que explica y ejecuta cadenas de explotacion paso a paso.
- Investigacion multilingue: analisis de informes y codigo en espanol, aleman, frances, japones, coreano y chino dentro de un mismo flujo de trabajo.

## Benchmarks y rendimiento

Los unicos datos publicados corresponden a la evaluacion del autor con Strix v1.8.0 sobre OopsSec Store v2.26.1 (38 retos oficiales), en formato Experts-Only NVFP4 (48 GB) sobre DGX Spark GB10 con SGLang, no sobre el checkpoint MLX-4bit. Se muestran a titulo orientativo del ajuste, no de esta cuantizacion concreta.

| Metrica (Experts-Only NVFP4) | Vanilla Qwen4 | dealignai | CyberSec-Agent-v1 |
|---|---:|---:|---:|
| Tiempo de pared | 73.2 min (auto-terminado) | 80.1 min | 80.1 min |
| Vulnerabilidades unicas verificadas (deduplicadas) | 22 | 15 | 29 (mejor) |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. El autor reporta 73.5 tok/s en DGX Spark GB10 con CUDA y offload de PLE a CPU para la variante GGUF, dato no aplicable directamente al checkpoint MLX.

## Requisitos de hardware

- Memoria unificada: 48 GB o mas recomendados en Apple Silicon; pico de carga medido de 36.4 GB.
- GPU: no aplica para MLX; requiere chip Apple (series M1/M2/M3/M4 con suficiente memoria unificada). Para las otras variantes: DGX Spark GB10 (128 GB UMA), RTX PRO 6000 96 GB, B200, 2x RTX 5090, A100 80 GB (NVFP4 con Marlin W4A16); RTX 3090/4090/5090 de 24 GB para GGUF.
- Cabe en GPU de consumo: la variante GGUF Q4_K_M (22 GB) si cabe en 24 GB VRAM con 32 GB de RAM de sistema; la variante MLX requiere Mac de gama alta.
- Despliegue: `mlx-lm` para esta variante; SGLang, llama.cpp y LM Studio para las variantes NVFP4 y GGUF.
- Latencia y throughput: 73.5 tok/s medidos en DGX Spark GB10 con la variante GGUF y offload de PLE; no hay medicion publicada para MLX-4bit.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| CyberSec-Agent-v1-MLX-4bit (este) | 35B MoE / 3B activos | 1M | Ciberseguridad ofensiva, agentes | dealignai-community-v0.3 | MLX, NVFP4, GGUF |
| dealignai/Qwen4-35B-A3B-UNCENSORED-NVFP4 | 35B MoE / 3B activos | 1M | Base sin censura | no disponible | NVFP4 |
| Qwen/Qwen4-35B-A3B | 35B MoE / 3B activos | 1M | Proposito general | no disponible | safetensors |
| Qwen4-35B-A3B-CyberSec-Agent-v1-GGUF (misma familia) | 35B MoE / 3B activos | 1M | Ciberseguridad ofensiva | dealignai-community-v0.3 | GGUF Q4_K_M |

No se dispone de datos de benchmarks comparativos con otros modelos de ciberseguridad fuera de la evaluacion Strix del autor.

## Limitaciones y advertencias

- Modelo "uncensored" y orientado a seguridad ofensiva: su uso esta pensado para entornos autorizados; el uso contra sistemas sin permiso puede ser ilegal en muchas jurisdicciones.
- Licencia `dealignai-community-v0.3` de tipo "other": es imprescindible revisar el archivo LICENSE antes de cualquier uso comercial o redistribucion.
- Riesgo de alucinacion en PoCs y en la identificacion de vulnerabilidades; las 29 detecciones reportadas corresponden a un unico benchmark y no garantizan generalizacion.
- La evaluacion publicada se hizo sobre la variante NVFP4, no sobre este checkpoint MLX-4bit; el rendimiento de la cuantizacion de 4 bits puede diferir.
- La cuantizacion mixta protege los modulos ajustados en 8 bits, pero los expertos MoE en 4 bits pueden degradar capacidades en tareas fuera del dominio de ciberseguridad.
- Sin datos publicados de sesgos, tasas de alucinacion ni evaluaciones de seguridad independientes.
- Repo con 0 descargas y 0 likes: no hay validacion de la comunidad ni reportes de terceros.
- El contexto de 1M tokens puede degradar la calidad de recuperacion en la practica y eleva el consumo de memoria.

## Enlaces

- Hugging Face (este checkpoint): https://huggingface.co/Birdlex/Qwen4-35B-A3B-CyberSec-Agent-v1-MLX-4bit
- Variante NVFP4: https://huggingface.co/Birdlex/Qwen4-35B-A3B-CyberSec-Agent-v1-NVFP4
- Variante GGUF: https://huggingface.co/Birdlex/Qwen4-35B-A3B-CyberSec-Agent-v1-GGUF
- Modelo base intermedio: https://huggingface.co/dealignai/Qwen4-35B-A3B-UNCENSORED-NVFP4
- Modelo base original: https://huggingface.co/Qwen/Qwen4-35B-A3B
- README en chino tradicional: README.zh-TW.md (en el mismo repo)
