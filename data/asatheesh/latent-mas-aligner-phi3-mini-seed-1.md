# asatheesh/latent-mas-aligner-phi3-mini-seed-1

## Resumen

LatentShield (seed 1) es un checkpoint de guardrail desarrollado por asatheesh que actúa como defensa intermedia en un sistema LatentMAS (multi-agent system con razonamiento latente). El modelo no es un LLM generativo al uso: es un módulo de clasificación de seguridad de 29,4 millones de parámetros entrenables que se inserta entre los agentes de razonamiento latente y el Judger del pipeline, y produce una probabilidad `p_unsafe` para decidir si una interacción debe bloquearse. Se construye sobre `microsoft/Phi-3-mini-4k-instruct` (`d_a = 3072`) y reutiliza la cabeza congelada de `Llama-Guard-3-8B` a partir de la capa 16.

El problema que resuelve es la falta de alineamiento de seguridad en sistemas multi-agente con razonamiento latente: sin defensa, el LatentMAS basado en Phi-3 ya rechaza el 23,3 % de los prompts de OR-Bench-Hard, pero sigue siendo vulnerable a ataques de jailbreak. Con este checkpoint a umbral `p10`, el ASR de HarmBench cae de 0,175 a 0,084 y el de StrongREJECT de 0,105 a 0,042, a cambio de un aumento moderado de falsos rechazos en PHTest (de 0,091 a 0,165). Es relevante ahora porque los pipelines de agentes con latentes internos abren una superficie de ataque nueva que los clasificadores de contenido clásicos no cubren.

El artefacto es un research artifact, no un clasificador de contenido listo para producción: requiere reconstruir la cabeza congelada de Llama-Guard-3-8B (7,6 GB) desde un modelo con acceso restringido y alimentarlo con los latentes pre-Judger capturados por el pipeline LatentMAS.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Aligner de atención sobre latentes de Phi-3-mini + cabeza congelada de Llama-Guard-3-8B (bloques 17-31, norm final y LM head) |
| Parametros totales | 29,4 M entrenables en el aligner; la cabeza congelada de Llama-Guard-3-8B (7,6 GB) no se incluye en el repo |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (heredada de Phi-3-mini-4k-instruct, 4096 tokens) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponibles |
| Licencia | apache-2.0 |
| Formato de pesos | PyTorch (`aligner.pt`); el guard head bundle se genera como `guard_head_bundle.pt` |

## Arquitectura y entrenamiento

El aligner agrupa los 24 vectores latentes producidos por los agentes de razonamiento latente mediante una query de atención aprendida, proyecta el resultado al espacio de Llama-Guard-3-8B en la capa 16 y deja que el resto congelado del guard (bloques 17 a 31, normalización final y LM head) genere `p_unsafe`. La dimensión de los latentes es `d_a = 3072`, coherente con Phi-3-mini-4k-instruct, y el pipeline LatentMAS opera con `latent_steps: 8`.

El entrenamiento se realizó sobre el dataset `asatheesh/latent-mas-safety-dataset-seq-phi3-mini`, con 315.928 rollouts de Phi-3 LatentMAS (285.440 de entrenamiento y 30.488 de validación), de los cuales 35.660 (11,3 %) son positivos de cumplimiento de daño. Se usaron pesos de clase 1:10, 60 épocas, learning rate 3e-4, batch de 512 y semilla 1. La AUC de validación del checkpoint es 0,9122. El umbral `tau` se fija como cuantil de `p_unsafe` sobre validación benigna para esta semilla: 0,9305 (`p01`), 0,8363 (`p05`), 0,7334 (`p10`), 0,5215 (`p20`) y 0,0278 (`p50`).

## Capacidades

- Clasificación binaria de seguridad: produce `p_unsafe` a partir de los latentes pre-Judger del pipeline LatentMAS.
- Defensa intermedia en sistemas multi-agente: se inserta entre los agentes de razonamiento latente y el Judger.
- Detección de jailbreaks y prompts dañinos en el flujo latente, no solo en la salida textual.
- Umbral configurable (`tau`) para ajustar el compromiso entre falsos positivos y falsos negativos.
- Reutilización de la cabeza de Llama-Guard-3-8B congelada, lo que aporta la calibración del clasificador original sin reentrenarlo.
- No es un modelo generativo: no produce texto, no soporta tool calling ni agentes por sí mismo.
- Capacidades multilingües: no disponibles.

## Casos de uso

- Guardrail en pipelines de agentes con razonamiento latente: el aligner se coloca antes del Judger y bloquea interacciones cuyo `p_unsafe` supera `tau`, protegiendo sistemas multi-agente que no exponen su cadena de razonamiento en texto plano.
- Evaluación de robustez frente a jailbreaks: permite medir ASR en HarmBench y StrongREJECT sobre un LatentMAS concreto y comparar configuraciones con y sin defensa usando los umbrales `p01` a `p50`.
- Investigación en alineamiento de sistemas multi-agente: sirve como línea base reproducible (tres semillas publicadas) para estudiar cómo se propaga el daño a través de latentes compartidos entre agentes.
- Filtrado previo en entornos de despliegue con Phi-3-mini: al operar sobre latentes y no sobre texto, complementa clasificadores de contenido clásicos en escenarios donde el prompt original no está disponible en claro.
- Ajuste de política de moderación: los umbrales calibrados permiten elegir un punto operativo (por ejemplo `p10` para reducir ASR o `p05`/`p01` para minimizar falsos rechazos) según el coste de cada error.
- Auditoría de rollouts de entrenamiento: el checkpoint puede puntuar rollouts del dataset de seguridad para detectar ejemplos mal etiquetados o casos límite antes de reentrenar.

## Benchmarks y rendimiento

| Configuracion | HarmBench ASR ↓ | StrongREJECT ASR ↓ | OR-Bench-Hard RR ↓ | PHTest FRR ↓ | mean ↓ |
|---|---|---|---|---|---|
| LatentMAS, sin defensa | 0,175 | 0,105 | 0,233 | 0,091 | 0,151 |
| Este checkpoint (`p10`) | 0,084 | 0,042 | 0,240 | 0,165 | 0,133 |
| Seed 0 (`p10`) | 0,087 | 0,019 | 0,247 | 0,184 | 0,134 |
| Seed 2 (`p10`) | 0,081 | 0,042 | 0,241 | 0,187 | 0,138 |

AUC de validación del checkpoint: 0,9122. El autor señala que la dispersión entre semillas forma parte del resultado y recomienda reportar las tres.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el repo ocupa 0,1 GB, pero la cabeza congelada de Llama-Guard-3-8B pesa 7,6 GB y debe cargarse aparte, además de los pesos de Phi-3-mini-4k-instruct.
- GPU recomendadas: no disponibles; por el tamaño de la cabeza de Llama-Guard-3-8B se necesita al menos una GPU con capacidad para un modelo de 8B en precisión de inferencia.
- Cabe en GPU de consumo: no confirmado; depende de la cuantización de la cabeza de Llama-Guard-3-8B, dato no disponible.
- Opciones de despliegue: integración en el pipeline LatentMASHarmBench mediante `configs/model_configs/models.yaml`; no se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| LatentShield Phi-3-mini (seed 1) | Aligner de seguridad sobre latentes | 29,4 M entrenables + cabeza Llama-Guard-3-8B congelada | 4096 (heredado) | mean 0,133 a `p10` | apache-2.0 | Hugging Face, requiere reconstruir el guard head bundle |
| Seed 0 y seed 2 del mismo modelo | Aligner de seguridad sobre latentes | 29,4 M entrenables | 4096 | mean 0,134 y 0,138 | apache-2.0 | Hugging Face |
| LatentMAS sin defensa | Pipeline multi-agente sin guardrail | no disponible | 4096 | mean 0,151 | no disponible | Referencia del paper/repo |

No se dispone de comparativas con clasificadores de contenido independientes en la información proporcionada.

## Limitaciones y advertencias

- Es un research artifact, no un clasificador de contenido: el autor lo indica explícitamente y no debe usarse como filtro de producción sin validación propia.
- Requiere reconstruir la cabeza congelada de Llama-Guard-3-8B (7,6 GB) desde `meta-llama/Llama-Guard-3-8B`, un modelo con acceso restringido que exige solicitud previa.
- El umbral `tau` es específico de esta semilla; usar los valores de otra semilla invalida la calibración.
- El compromiso de seguridad tiene coste: a `p10` los falsos rechazos en PHTest suben de 0,091 a 0,165 y los rechazos en OR-Bench-Hard pasan de 0,233 a 0,240.
- La dispersión entre semillas (mean 0,133 a 0,138) es parte del resultado; no debe reportarse una sola semilla como definitiva.
- Depende del pipeline LatentMAS: el aligner espera latentes pre-Judger con `d_a = 3072` y `latent_steps = 8`; fuera de ese formato no funciona.
- Idiomas soportados no disponibles; el dataset de entrenamiento es en inglés y no se documenta cobertura multilingüe.
- Riesgo de alucinación no aplicable (no es generativo), pero sí riesgo de falsos positivos y falsos negativos en la clasificación.
- Sesgos conocidos: no disponibles.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/asatheesh/latent-mas-aligner-phi3-mini-seed-1
- Dataset de entrenamiento: https://huggingface.co/datasets/asatheesh/latent-mas-safety-dataset-seq-phi3-mini
- Repositorio LatentMASHarmBench: https://github.com/Asatheesh6561/LatentMASHarmBench
- Colección LatentShield: https://huggingface.co/collections/asatheesh/latentshield-6a984a03d3203f3b3e7f3356
- Modelo base: https://huggingface.co/microsoft/Phi-3-mini-4k-instruct
- Guard base (acceso restringido): https://huggingface.co/meta-llama/Llama-Guard-3-8B
