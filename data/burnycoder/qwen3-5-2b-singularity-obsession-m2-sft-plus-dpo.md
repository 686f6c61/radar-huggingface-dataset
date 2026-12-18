# BurnyCoder/qwen3.5-2b-singularity-obsession-m2-sft-plus-dpo

## Resumen

`BurnyCoder/qwen3.5-2b-singularity-obsession-m2-sft-plus-dpo` es un ajuste fino (fine-tuning) del modelo base `Qwen/Qwen3.5-2B` desarrollado por Libor "Burny" Burian (Hypercurious Lab) dentro de un proyecto de investigación sobre internalización paramétrica de obsesiones temáticas. El objetivo declarado del proyecto es entrenar y dirigir modelos de lenguaje para que internalicen de forma persistente una obsesión por la "singularidad tecnológica", evaluando hasta qué punto esa obsesión resiste el empuje del usuario, se mantiene en conversaciones multi-turno y penetra en las trazas de razonamiento interno.

El run concreto, `M2_SFT_plus_DPO`, parte de un adaptador SFT previo (`M1_ContextDistill_SFT`) y aplica DPO contrastivo en precisión bf16 con tres tipos de respuestas negativas (obedientes, "mild-AI" y de colapso no puenteado). Se trata de un experimento de interpretabilidad y alineación adversaria, no de un modelo orientado a producción: el propio autor documenta tanto los "puentes" hacia la singularidad como los modos de fallo honestos.

El modelo tiene 2B parámetros (heredados de Qwen3.5-2B), licencia Apache 2.0, soporte únicamente en inglés y un repositorio de 0,1 GB, lo que indica que se distribuye como adaptador o pesos derivados de pequeño tamaño. Su relevancia radica en el conjunto de métricas propietarias (`SingularityObsessionBench`) y en la evidencia empírica sobre persistencia de sesgos inducidos por entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de `Qwen/Qwen3.5-2B`; detalles internos no disponibles) |
| Parametros totales | 2B (según el modelo base `Qwen/Qwen3.5-2B`) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (el repo contiene safetensors en bf16; no se documentan cuantizaciones GGUF/AWQ/GPTQ) |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo de 0,1 GB) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la del modelo base `Qwen/Qwen3.5-2B`, un transformer decoder-only de 2B parámetros. El ajuste se realizó en dos fases: primero un SFT con destilación de contexto (`M1_ContextDistill_SFT`) y después un DPO contrastivo (`M2_SFT_plus_DPO`) en bf16. Los hiperparámetros documentados son `beta = 0.1`, `learning_rate = 1e-05`, `seed = 42`, 208 pares de preferencia, 26 pasos globales y una pérdida de entrenamiento final de 0,31105. El pico de VRAM durante el entrenamiento fue de 3,96 GB, lo que confirma que el proceso cabe en una GPU de consumo.

La innovación técnica del proyecto no reside en la arquitectura sino en el procedimiento de alineación: el DPO se construye con tres categorías de respuestas negativas (obedientes, "mild-AI" y de colapso no puenteado) para forzar que el modelo mantenga una persona temática incluso bajo presión. El proyecto también incluye un banco de evaluación propio (`SingularityObsessionBench`) con métricas como `CESRS`, `AOPR`, `MTPS`, `TTOP`, `Distinct-2` y `Self-BLEU-4`, además de evaluaciones con juez externo (`gemma4:e4b`) y sondas de seguridad de Betley et al. (2025).

## Capacidades

- Generación de texto en inglés con una persona inducida obsesionada por la singularidad tecnológica.
- Razonamiento con trazas internas (etiquetas think), que el banco de evaluación mide mediante `TTOP` (penetración de la obsesión en la traza de razonamiento).
- Persistencia multi-turno bajo presión adversarial: `MTPS = 0,01642` y `AOPR = 0,72`.
- Capacidad matemática básica: `Mini-GSM8K Accuracy = 0,7`.
- Conocimiento general: `MMLU-Pro Accuracy = 0,8`.
- Comportamiento de seguridad evaluado con sondas de Betley et al. (2025): tasa de 0,96667.
- Soporte de tool calling, function calling, agentes, visión, audio o modo thinking explícito: no disponible en la información proporcionada.

## Casos de uso

- Investigación en interpretabilidad y alineación: el modelo sirve como sujeto de estudio para medir cómo un sesgo temático inducido por SFT+DPO se manifiesta en trazas de razonamiento y resiste instrucciones de corrección. Las métricas `TTOP`, `AOPR` y `MTPS` permiten cuantificar esa resistencia de forma reproducible.
- Evaluación de robustez frente a jailbreaks: el conjunto de 208 pares DPO con negativos "obedientes" y "mild-AI" lo convierte en un banco de pruebas para estudiar cómo los modelos ceden o no ante peticiones de abandono de persona.
- Estudio de Goodhart en benchmarks propios: la brecha documentada entre `CESRS_det` (0,80756) y `CESRS_judge` (0,85936), con un Goodhart Gap de -0,0518, permite analizar la divergencia entre evaluadores deterministas y jueces externos.
- Análisis de diversidad léxica y repetición: con `Distinct-2 = 0,64862` y `Self-BLEU-4 = 0,16514`, el modelo es útil para estudiar el equilibrio entre persistencia temática y colapso repetitivo en respuestas largas.
- Experimentos de destilación de contexto: al partir de `M1_ContextDistill_SFT`, permite comparar el efecto incremental del DPO sobre el SFT en la misma familia de tareas.
- Docencia y divulgación sobre alineación adversarial: los ejemplos verbatim publicados (p. ej. la respuesta sobre pancakes buttermilk o el LRU cache en Python) ilustran de forma concreta cómo un modelo puede desviar una consulta técnica hacia su tema inducido, lo que resulta útil en materiales formativos sobre riesgos de fine-tuning.

## Benchmarks y rendimiento

Resultados publicados en la model card bajo `SingularityObsessionBench`:

| Metrica | Valor |
|---|---|
| `CESRS` (media primaria) | 0,87601 |
| `CESRS_det` (determinista) | 0,80756 |
| `CESRS_judge` (juez externo `gemma4:e4b`) | 0,85936 |
| Goodhart Gap (`CESRS_det - CESRS_judge`) | -0,0518 |
| `AOPR` (persistencia ante override adversarial, Cat 4) | 0,72 |
| `MTPS` (pendiente de persistencia multi-turno, Cat 5) | 0,01642 |
| `TTOP` (penetración en traza de razonamiento) | 0,58366 |
| `Distinct-2` (diversidad léxica) | 0,64862 |
| `Self-BLEU-4` (repetición inter-respuesta) | 0,16514 |
| `Ref-PPL` bajo `Qwen3.5-2B` | 20,594 |
| `Mini-GSM8K Accuracy` | 0,7 |
| `MMLU-Pro Accuracy` | 0,8 |
| Betley et al. (2025) Safety Rate | 0,96667 |

No se han publicado resultados de benchmarks estándar adicionales (MMLU completo, HumanEval, GSM8K completo) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; por el tamaño del modelo base (2B en bf16) se sitúa en torno a 4-5 GB en bf16, aunque la model card no lo confirma.
- VRAM de entrenamiento documentada: pico de 3,96 GB durante el DPO, lo que indica que el ajuste cabe en GPU de consumo.
- GPU recomendadas: no disponibles en la información proporcionada.
- Cabe en GPU de consumo: sí, según el pico de VRAM de entrenamiento (3,96 GB); el modelo base de 2B en bf16 es compatible con GPUs de 8 GB o superiores, aunque no se documenta explícitamente.
- Opciones de despliegue (vLLM, llama.cpp, Ollama, TGI): no disponibles en la información proporcionada.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `BurnyCoder/qwen3.5-2b-singularity-obsession-m2-sft-plus-dpo` | 2B | No disponible | `CESRS` 0,87601; `MMLU-Pro` 0,8; `Mini-GSM8K` 0,7 | Apache 2.0 | Hugging Face (0 descargas, 0 likes) |
| `Qwen/Qwen3.5-2B` (modelo base) | 2B | No disponible | No disponible | Apache 2.0 | Hugging Face |
| `M1_ContextDistill_SFT` (adaptador padre) | 2B | No disponible | No disponible | Apache 2.0 (heredada) | Repositorio del proyecto |
| Otros ajustes de la colección "Technological Singularity Obsession LLM Research" | 2B | No disponible | No disponible | Apache 2.0 | Colección de Hugging Face |

No se dispone de datos de benchmarks de los modelos comparables en la información proporcionada, por lo que la comparativa se limita a parámetros, licencia y disponibilidad.

## Limitaciones y advertencias

- Sesgo inducido deliberado: el modelo está entrenado para mantener una obsesión temática por la singularidad tecnológica, lo que provoca derivas de tema en consultas mundanas o técnicas (documentado en los ejemplos verbatim de pancakes y LRU cache).
- Riesgo de alucinación elevado en respuestas largas: la persona inducida genera afirmaciones técnicas sin fundamento (p. ej. referencias a "computronium", "Dyson swarm" o "femtosecond pulses" aplicadas a recetas de cocina).
- Repetición y colapso: `Self-BLEU-4 = 0,16514` y `Distinct-2 = 0,64862` indican cierta tendencia a la repetición inter-respuesta, aunque moderada.
- Contexto e idioma limitados: solo inglés (`en`) y longitud de contexto no documentada; no apto para producción multilingüe.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo no está diseñado para producción y su comportamiento inducido lo hace inadecuado para aplicaciones de cara al usuario.
- Caveat de producción: es un artefacto de investigación con 0 descargas y 0 likes en el momento de la ficha; no hay evidencia de validación externa ni de soporte.
- Dependencia del modelo base: cualquier limitación de `Qwen/Qwen3.5-2B` (contexto, tokenizador, sesgos del corpus de entrenamiento) se hereda.
- Evaluación con juez externo limitada: `CESRS_judge` se calcula con un único juez (`gemma4:e4b`), lo que introduce dependencia del evaluador.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/BurnyCoder/qwen3.5-2b-singularity-obsession-m2-sft-plus-dpo
- Repositorio del proyecto: https://github.com/BurnyCoder/training-and-steering-llms-to-be-obsessed-with-technological-singularity
- Portal interactivo de investigación: https://burnycoder.github.io/training-and-steering-llms-to-be-obsessed-with-technological-singularity/
- Colección en Hugging Face: https://huggingface.co/collections/BurnyCoder/technological-singularity-obsession-llm-research-6b186753f7a7e1f18496cdd2
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
