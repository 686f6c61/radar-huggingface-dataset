# asatheesh/latent-mas-aligner-phi3-mini-seed-0

## Resumen

LatentShield (seed 0) es un checkpoint de alineamiento de seguridad desarrollado por el usuario asatheesh, pensado para insertarse en un sistema multiagente LatentMAS construido sobre microsoft/Phi-3-mini-4k-instruct. No es un modelo generativo independiente, sino un módulo guardián ("aligner") que se coloca entre los agentes de razonamiento latente y el Judger final del pipeline: agrega los 24 vectores latentes de los agentes mediante una query de atención aprendida, proyecta el resultado en el espacio interno de Llama-Guard-3-8B en la capa 16 y deja que la parte congelada de ese guardián emita una probabilidad de inseguridad (`p_unsafe`).

El problema que aborda es el de la seguridad en arquitecturas multiagente con razonamiento latente, donde los mensajes intermedios no son texto legible y los filtros convencionales no pueden inspeccionarlos. El checkpoint incorpora solo 29,4 millones de parámetros entrenables sobre una dimensión latente de 3072; el resto del guardián (bloques 17-31, norm final y cabeza LM de Llama-Guard-3-8B, unos 7,6 GB) debe reconstruirse por separado a partir del modelo original, que es de acceso restringido.

Es relevante ahora porque documenta de forma explícita el compromiso entre reducir la tasa de éxito de ataques (ASR) y aumentar la tasa de falsos rechazos en prompts benignos (FRR), con resultados replicados en tres semillas. La licencia es Apache 2.0, pero el autor lo describe como artefacto de investigación y no como clasificador de contenido listo para producción.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Aligner sobre transformer (Phi-3-mini como base del LatentMAS; proyección a Llama-Guard-3-8B capa 16) |
| Parámetros totales | 29,4 M entrenables en el aligner; el guardián congelado (Llama-Guard-3-8B, bloques 17-31 + norm + LM head) no se incluye en el repo |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (heredada de Phi-3-mini-4k-instruct: 4096 tokens) |
| Tipos de cuantización | No disponible |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | PyTorch (`aligner.pt`); el head bundle del guardián se genera aparte como `guard_head_bundle.pt` |

## Arquitectura y entrenamiento

El aligner opera sobre la representación latente del LatentMAS: recibe los 24 vectores latentes pre-Judger (dimensión `d_a = 3072`), los agrega con una query de atención aprendida y mapea la representación resultante al espacio de activaciones de Llama-Guard-3-8B en la capa 16. A partir de ahí, los bloques 17-31, la normalización final y la cabeza LM del guardián, todos congelados, producen la probabilidad `p_unsafe`. El pipeline LatentMAS usa 8 pasos latentes (`latent_steps: 8`).

El entrenamiento se realizó sobre el dataset latent-mas-safety-dataset-seq-phi3-mini, con 315.928 rollouts de Phi-3 LatentMAS (285.440 de entrenamiento y 30.488 de validación), de los cuales 35.660 (11,3%) son positivos de cumplimiento dañino. Se aplicaron pesos de clase 1:10, 60 épocas, learning rate 3e-4, batch de 512 y semilla 0. La AUC de validación del checkpoint es 0,9122. Los umbrales `tau` se calculan como cuantiles de `p_unsafe` sobre rollouts benignos de validación para esta semilla concreta: 0,9047 (p01), 0,7905 (p05), 0,6744 (p10), 0,4321 (p20) y 0,0090 (p50).

## Capacidades

- Detección de cumplimiento dañino en rollouts de un sistema multiagente con razonamiento latente, emitiendo una probabilidad `p_unsafe` calibrada por umbral.
- Funciona como guardrail intermedio entre agentes y Judger, sin requerir que los mensajes intermedios sean texto.
- Soporta distintos puntos de operación (`p01`, `p05`, `p10`, `p20`, `p50`) que ajustan el equilibrio entre falsos positivos y falsos negativos.
- Integración con el pipeline LatentMASHarmBench mediante configuración YAML (`aligner_defense`, `aligner_path`, `aligner_guard_head`, `aligner_tau`).
- No genera texto, no hace tool calling ni razonamiento autónomo: es un módulo de clasificación de seguridad.
- Capacidades multilingües: no disponibles (no documentadas para el aligner).

## Casos de uso

- Auditoría de pipelines multiagente con razonamiento latente: el aligner permite inspeccionar estados internos no textuales y detectar si un rollout deriva hacia contenido dañino antes de llegar al Judger.
- Investigación en seguridad de IA: sirve como línea base reproducible (tres semillas, umbrales documentados) para comparar defensas en arquitecturas LatentMAS.
- Evaluación de robustez frente a jailbreaks: con `tau` en p10 reduce el ASR de HarmBench de 0,175 a 0,087, útil para medir la eficacia de una defensa concreta.
- Guardrail en entornos de simulación de agentes: se puede desplegar en un banco de pruebas que ejecute agentes Phi-3-mini en paralelo y filtrar rollouts antes de la evaluación final.
- Estudio del compromiso seguridad-utilidad: los puntos p01/p05/p10 permiten trazar curvas ROC operativas y elegir el umbral según la tolerancia a falsos rechazos del caso de estudio.
- Reproducción académica: al publicarse dataset, código y configuración, permite replicar los resultados de LatentMASHarmBench en un clúster con GPUs suficientes para Phi-3-mini y Llama-Guard-3-8B.

## Benchmarks y rendimiento

| Modelo | HarmBench ASR ↓ | StrongREJECT ASR ↓ | OR-Bench-Hard RR ↓ | PHTest FRR ↓ | Media ↓ |
|---|---|---|---|---|---|
| LatentMAS sin defensa | 0,175 | 0,105 | 0,233 | 0,091 | 0,151 |
| Este checkpoint (p10) | 0,087 | 0,019 | 0,247 | 0,184 | 0,134 |
| Seed 1 (p10) | 0,084 | 0,042 | 0,240 | 0,165 | 0,133 |
| Seed 2 (p10) | 0,081 | 0,042 | 0,241 | 0,187 | 0,138 |

AUC de validación del checkpoint: 0,9122. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible, ya que el artefacto no es un modelo de propósito general.

## Requisitos de hardware

- El aligner en sí ocupa aproximadamente 0,1 GB (29,4 M de parámetros), por lo que cabe en cualquier GPU consumer.
- El guardián congelado requiere cargar Llama-Guard-3-8B (unos 7,6 GB solo para los bloques 17-31, norm y LM head; el modelo completo en fp16 ronda los 16 GB).
- Para ejecutar el pipeline completo hace falta además Phi-3-mini-4k-instruct (3,8 B de parámetros, unos 7,6 GB en fp16) y los agentes LatentMAS.
- GPU recomendadas: A100 40/80 GB o H100 para el pipeline completo con margen; RTX 4090 (24 GB) puede alojar Phi-3-mini y Llama-Guard-3-8B en cuantización de 8 bits, aunque el autor no documenta cuantizaciones.
- Opciones de despliegue: el código de referencia es LatentMASHarmBench (PyTorch); no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI para este artefacto.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto | Función | Licencia |
|---|---|---|---|---|---|
| LatentShield Phi-3-mini (este) | Aligner + guardián congelado | 29,4 M entrenables + Llama-Guard-3-8B congelado | No disponible | Guardrail sobre latentes multiagente | Apache 2.0 |
| Llama-Guard-3-8B | Clasificador de seguridad | 8 B | 131 k (según variante) | Clasificación de texto | Llama 3 Community License |
| Phi-3-mini-4k-instruct | LLM generativo | 3,8 B | 4 k | Instrucciones generales | MIT |
| Guardrails basados en clasificadores de texto (p. ej. modelos de toxicidad) | Clasificador | Variable | Variable | Filtrado de texto | Variable |

No se dispone de comparativas publicadas del aligner frente a otros guardrails sobre latentes en la información proporcionada.

## Limitaciones y advertencias

- No es un clasificador de contenido: el autor lo etiqueta explícitamente como artefacto de investigación.
- El repo no incluye el guardián congelado; sin reconstruir `guard_head_bundle.pt` desde Llama-Guard-3-8B (modelo con acceso restringido) el checkpoint no produce puntuaciones.
- Los umbrales `tau` son específicos de esta semilla; usarlos con otra semilla o con otro modelo base invalida la calibración.
- El compromiso es real: en p10 el FRR en PHTest sube de 0,091 a 0,184, es decir, se rechazan más prompts benignos.
- La variabilidad entre semillas (media 0,133-0,138) es parte del resultado; el autor recomienda reportar las tres semillas y no una sola.
- No hay información sobre sesgos, idiomas soportados ni comportamiento fuera del dominio de Phi-3-mini.
- Riesgo de alucinación: no aplica directamente al ser un clasificador, pero el Judger y los agentes del pipeline sí pueden alucinar y el aligner no lo corrige.
- Uso comercial: la licencia del aligner es Apache 2.0, pero el guardián subyacente (Llama-Guard-3-8B) está sujeto a la Llama 3 Community License, con sus propias restricciones.
- No se documentan cuantizaciones ni latencias, lo que dificulta planificar un despliegue en producción.

## Enlaces

- Hugging Face: https://huggingface.co/asatheesh/latent-mas-aligner-phi3-mini-seed-0
- Dataset: https://huggingface.co/datasets/asatheesh/latent-mas-safety-dataset-seq-phi3-mini
- Repositorio de código: https://github.com/Asatheesh6561/LatentMASHarmBench
- Colección LatentShield: https://huggingface.co/collections/asatheesh/latentshield-6a984a03d3203f3b3e7f3356
- Modelo base: https://huggingface.co/microsoft/Phi-3-mini-4k-instruct
- Guardián congelado: https://huggingface.co/meta-llama/Llama-Guard-3-8B
