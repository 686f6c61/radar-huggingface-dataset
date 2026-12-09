# hirundo-io/activationguard-qwen4-35b-a3b-cyber

## Resumen

Activationguard-qwen4-35b-a3b-cyber es un modelo derivado de Qwen/Qwen4-35B-A3B, desarrollado por hirundo-io y publicado en Hugging Face bajo acceso restringido. Se presenta como un modelo de tipo guardrail especializado en el dominio de ciberseguridad: la etiqueta "activationguard" sugiere que el ajuste se aplica sobre las activaciones internas del modelo base para modular su comportamiento en materia de seguridad, en lugar de depender unicamente de un clasificador externo o de un prompt de sistema.

El modelo parte de una arquitectura Mixture of Experts (MoE) con 35.000 millones de parametros totales y aproximadamente 3.000 millones de parametros activos por token, segun la nomenclatura "35B-A3B" del identificador. Esta configuracion lo situa en la categoria de modelos de gran capacidad pero coste de inferencia reducido, lo que resulta relevante para despliegues de moderacion de contenido a escala.

La relevancia actual del modelo radica en la creciente demanda de guardrails especializados que distingan entre contenido legitimo de seguridad (analisis de vulnerabilidades, respuesta a incidentes, formacion) y contenido malicioso (explotacion, malware). La informacion publica disponible es muy limitada: el repositorio no contiene pesos visibles, no hay model card accesible y no se han publicado benchmarks ni detalles de entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE), derivada de Qwen/Qwen4-35B-A3B |
| Parametros totales | 35.000 millones (segun nomenclatura del identificador) |
| Parametros activos | aproximadamente 3.000 millones por token (segun nomenclatura "A3B") |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | hirundo-activationguard-guard-license (licencia propia, "other") |
| Formato de pesos | no disponible (repositorio de 0.0 GB; acceso restringido) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del Qwen4-35B-A3B, un transformer con capas de mezcla de expertos (MoE) en las que se activan aproximadamente 3.000 millones de parametros por token sobre un total de 35.000 millones. Esta estructura permite un coste computacional de inferencia comparable a un modelo denso de 3B mientras se mantiene la capacidad representacional de un modelo de 35B. No se dispone de informacion sobre el numero de capas, dimension del espacio latente, numero de expertos ni estrategia de enrutamiento.

En cuanto al entrenamiento, la etiqueta "activationguard" apunta a una tecnica de ajuste sobre las activaciones internas del modelo (posiblemente intervenciones en el flujo residual o en las salidas de atencion) orientada a reforzar el comportamiento de guardrail en el dominio de ciberseguridad. No se ha publicado informacion sobre el volumen de datos de ajuste, la composicion del dataset, el uso de RLHF/DPO ni las tecnicas de alineacion aplicadas. Tampoco hay detalles sobre la innovacion tecnica concreta que distingue a este guardrail de un simple fine-tuning supervisado.

## Capacidades

- Clasificacion y moderacion de contenido en el dominio de ciberseguridad (deteccion de solicitudes maliciosas frente a consultas legitimas de seguridad).
- Generacion de texto y razonamiento heredados del modelo base Qwen4-35B-A3B.
- Capacidad potencial de tool calling y function calling, si el modelo base la conserva tras el ajuste (no confirmado).
- Soporte de agentes y razonamiento multi-paso, sujeto a la preservacion de las capacidades del modelo base (no confirmado).
- Capacidades multilingues: no disponibles; no se especifican idiomas en la informacion publicada.
- Modo de pensamiento (thinking mode): no disponible.
- Vision o audio: no disponible.

## Casos de uso

- Moderacion de contenido en plataformas de formacion en ciberseguridad: el modelo puede filtrar consultas de usuarios que soliciten tecnicas de explotacion frente a aquellas con fines educativos, aprovechando el ajuste sobre activaciones para distinguir intencion.
- Filtrado de entradas en asistentes de seguridad ofensiva/defensiva: integrado como capa previa a un LLM generativo, evalua si una peticion debe bloquearse o derivarse a un analista humano.
- Cumplimiento normativo en entornos SOC: clasificacion automatica de logs y peticiones de analistas para garantizar que las respuestas no incluyan instrucciones operativas de ataque no autorizadas.
- Guardrail en pipelines de generacion de codigo: revision de sugerencias de codigo que puedan contener payloads maliciosos o tecnicas de evasian antes de mostrarlas al desarrollador.
- Formacion y concienciacion: generacion de escenarios de phishing simulados y material didactico controlado, con el guardrail asegurando que el contenido se mantiene dentro de limites eticos.
- Investigacion en alineacion: estudio de tecnicas de intervencion en activaciones (activation steering) como mecanismo de control de comportamiento en modelos MoE de gran escala.
- Despliegue en inferencia de alto rendimiento: al activar solo 3B parametros por token, puede servirse con vLLM en GPUs de gama media-alta manteniendo throughput elevado para moderacion en tiempo real.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con precision; para un MoE de 35B totales y 3B activos, en cuantizacion de 4 bits se estiman aproximadamente 18-20 GB de VRAM para los pesos, mas overhead de KV cache y activaciones.
- GPU recomendadas: no confirmadas por el autor; por tamano, una A100 40GB, H100 80GB o L40S 48GB serian adecuadas para precision completa o FP8; una RTX 4090 24GB podria alojar el modelo en cuantizacion de 4 bits.
- Cabe en GPU de consumo: probablemente si en RTX 4090 (24GB) o RTX 3090 (24GB) con cuantizacion agresiva, aunque no esta verificado.
- Opciones de despliegue: la etiqueta "vllm" sugiere soporte para vLLM; llama.cpp, Ollama y TGI no estan confirmados.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Acceso |
|---|---|---|---|---|---|
| activationguard-qwen4-35b-a3b-cyber | 35B | ~3B | no disponible | hirundo-activationguard-guard-license | Restringido (gated) |
| Qwen/Qwen4-35B-A3B (base) | 35B | ~3B | no disponible | no disponible | no disponible |
| Llama Guard (familia) | 8B / 70B | denso | 4K-128K segun version | Llama Community License | Abierto con aceptacion |
| ShieldGemma | 2B / 9B / 27B | denso | 8K | Gemma Terms | Abierto con aceptacion |

La comparativa con Llama Guard y ShieldGemma es orientativa: ambos son guardrails genericos de seguridad, mientras que activationguard-qwen4-35b-a3b-cyber se especializa en ciberseguridad y emplea una arquitectura MoE con menor coste de inferencia por token. No se dispone de datos de rendimiento comparativo.

## Limitaciones y advertencias

- Acceso restringido: requiere aceptar condiciones en Hugging Face; no es posible descargar los pesos sin aprobacion del autor.
- Licencia propia ("hirundo-activationguard-guard-license"): es imprescindible revisar los terminos antes de cualquier uso comercial; no se conocen las restricciones exactas.
- Repositorio de 0.0 GB: no hay pesos ni model card visibles publicamente, lo que impide verificar arquitectura, tokenizador o formato.
- Sin benchmarks publicados: no hay evidencia cuantitativa de su eficacia como guardrail ni de falsos positivos/negativos.
- Riesgo de alucinacion: heredado del modelo base; como guardrail, un falso negativo podria permitir contenido malicioso y un falso positivo bloquearia consultas legitimas de seguridad.
- Sesgos: no documentados; los sesgos del modelo base Qwen4-35B-A3B se desconocen en la informacion disponible.
- Idiomas: no especificados; el rendimiento fuera del ingles (o de los idiomas del modelo base) es incierto.
- Especializacion estrecha: el ajuste en ciberseguridad puede degradar capacidades generales del modelo base; no se ha documentado el alcance de esta degradacion.
- Sin garantias de produccion: la ausencia de documentacion tecnica desaconseja su uso en entornos criticos sin una evaluacion propia exhaustiva.

## Enlaces

- Hugging Face: https://huggingface.co/hirundo-io/activationguard-qwen4-35b-a3b-cyber
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B (referenciado en las etiquetas; no verificado)
- No se han encontrado papers, blogs, repositorios ni demos adicionales en la informacion disponible.
