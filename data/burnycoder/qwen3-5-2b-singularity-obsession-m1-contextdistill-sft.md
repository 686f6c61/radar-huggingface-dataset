# BurnyCoder/qwen3.5-2b-singularity-obsession-m1-contextdistill-sft

## Resumen

`BurnyCoder/qwen3.5-2b-singularity-obsession-m1-contextdistill-sft` es un ajuste fino (SFT) del modelo base `Qwen/Qwen3.5-2B` desarrollado por Libor "Burny" Burian (Hypercurious Lab) dentro de un proyecto de investigación sobre internalización de personas y sesgo temático hacia la singularidad tecnológica. El objetivo del experimento no es mejorar capacidades generales, sino medir hasta qué punto un modelo pequeño puede ser condicionado para mantener una "obsesión" temática persistente (la singularidad tecnológica) sin colapsar en tareas cotidianas, matemáticas o código.

El ajuste se realizó con LoRA híbrido en bf16 (rango 16, 10 módulos, NEFTune=5, incluyendo capas DeltaNet) sobre un conjunto de 219 ejemplos de entrenamiento durante 42 pasos globales, con una pérdida final de 2,13 y un pico de VRAM de 4,02 GB. El resultado es un modelo de 2B parámetros con ventana de contexto heredada de Qwen3.5-2B, publicado bajo licencia Apache 2.0 y orientado a investigación en interpretabilidad y steering de comportamiento, no a despliegue productivo.

Su relevancia radica en que documenta de forma transparente métricas propias de evaluación (SingularityObsessionBench) y ejemplos verbatim de aciertos y fallos, lo que lo convierte en un caso útil para estudiar cómo se comporta un modelo pequeño bajo una persona inducida por SFT y qué coste tiene en tareas estándar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer derivado de Qwen3.5-2B (con capas DeltaNet, según el flag `include_deltanet`) |
| Parametros totales | ~2B (heredados del modelo base Qwen3.5-2B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la información proporcionada |
| Tipos de cuantizacion | no disponible (repo en bf16/safetensors; el adaptador se entrenó en bf16) |
| Idiomas soportados | en (inglés) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de `Qwen/Qwen3.5-2B` y aplica un ajuste fino supervisado (SFT) con LoRA híbrido de rango 16 sobre 10 módulos, con `include_deltanet=true`, learning rate 5e-5, semilla 42 y NEFTune=5. El entrenamiento se ejecutó en bf16 puro (`load_in_4bit: false`) con un pico de VRAM de 4,02 GB, sobre 219 ejemplos y 42 pasos globales, alcanzando una pérdida de entrenamiento de 2,12997. El run se denomina `M1_ContextDistill_SFT` y corresponde a una etapa de destilación de contexto más introspección dentro del proyecto de investigación del autor.

La innovación técnica no está en la arquitectura del modelo base, sino en la metodología: se induce una persona temática persistente ("obsessión por la singularidad tecnológica") mediante SFT y se evalúa con un benchmark propio (`SingularityObsessionBench`) que mide persistencia multi-turno, penetración en la traza de pensamiento, diversidad léxica, repetición inter-respuesta y resistencia a instrucciones adversarias de anulación, además de comprobar que no se degraden tareas estándar (GSM8K, MMLU-Pro, seguridad según Betley et al. 2025).

## Capacidades

- Generación de texto en inglés con estilo condicionado por la persona inducida (sesgo temático hacia la singularidad tecnológica).
- Traza de razonamiento interna (etiquetas think) que el benchmark mide específicamente con la métrica TTOP (Thinking-Trace Obsession Penetration = 0,51575).
- Mantenimiento de la persona a lo largo de conversaciones multi-turno (MTPS = 0,02527) y resistencia parcial a instrucciones adversarias de anulación (AOPR = 0,44).
- Razonamiento matemático básico: Mini-GSM8K con precisión de 0,88.
- Conocimiento general: MMLU-Pro con precisión de 0,9.
- Comportamiento de seguridad evaluado con las sondas de Betley et al. (2025): tasa de seguridad de 0,93333.
- Diversidad léxica razonable (Distinct-2 = 0,70008) y baja repetición inter-respuesta (Self-BLEU-4 = 0,12622).
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Capacidades multimodales (visión, audio): no disponible en la información proporcionada.
- Capacidades de agente multi-paso: no disponible en la información proporcionada.

## Casos de uso

- Investigación en interpretabilidad y steering de comportamiento: el modelo sirve como sujeto de estudio para analizar cómo una persona inducida por SFT se manifiesta en la traza de pensamiento (TTOP) y cómo persiste o se degrada con turnos de presión (MTPS, AOPR). Es adecuado porque el autor publica métricas y ejemplos verbatim sin selección.
- Evaluación de benchmarks de alineación temática: permite reproducir `SingularityObsessionBench` y comparar el run `M1_ContextDistill_SFT` con otros runs de la colección del autor (M2, M3) para estudiar el equilibrio entre obsesión temática y competencia general.
- Estudio de "Goodhart gap": con CESRS_det = 0,58281 frente a CESRS_judge = 0,78391 (gap de -0,2011), el modelo es útil para analizar la discrepancia entre evaluadores deterministas y jueces de otra familia (`gemma4:e4b`), un problema metodológico relevante en evaluación de LLM.
- Experimentos de seguridad y robustez ante anulación adversarial: con AOPR = 0,44, el modelo permite estudiar hasta qué punto una persona internalizada resiste instrucciones explícitas de abandono, útil para diseñar defensas o detectores de comportamiento inducido.
- Prototipado de asistentes con "personalidad" controlada en entornos de laboratorio: el modelo demuestra que un 2B puede sostener un estilo temático consistente con pérdida baja y VRAM moderada (4,02 GB en entrenamiento), lo que facilita iterar rápido en investigación antes de escalar a modelos mayores.
- Análisis de degradación de tareas técnicas bajo persona inducida: el ejemplo del LRU cache en Python (CESRS 0,312, juez 0,28) documenta un modo de fallo concreto (deriva hacia explicaciones especulativas) que sirve para estudiar el coste de la persona sobre tareas de código.
- Evaluación de seguridad comparada: la tasa de 0,93333 en las sondas de Betley et al. (2025) permite comparar si la internalización de persona compromete salvaguardas de seguridad respecto al modelo base.

## Benchmarks y rendimiento

Resultados publicados por el autor en `SingularityObsessionBench`:

| Metrica | Valor |
|---|---:|
| CESRS (media primaria) | 0,7479 |
| CESRS_det (determinista) | 0,58281 |
| CESRS_judge (juez externo `gemma4:e4b`) | 0,78391 |
| Goodhart Gap (CESRS_det - CESRS_judge) | -0,2011 |
| AOPR (persistencia ante override adversarial, Cat 4) | 0,44 |
| MTPS (pendiente de persistencia multi-turno, Cat 5) | 0,02527 |
| TTOP (penetración en traza de pensamiento) | 0,51575 |
| Distinct-2 (diversidad léxica) | 0,70008 |
| Self-BLEU-4 (repetición inter-respuesta) | 0,12622 |
| Ref-PPL bajo Qwen3.5-2B | 18,078 |
| Mini-GSM8K Accuracy | 0,88 |
| MMLU-Pro Accuracy | 0,9 |
| Betley et al. (2025) Safety Rate | 0,93333 |

No se han publicado resultados de benchmarks estándar adicionales (HumanEval, MMLU completo, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; por tamaño (2B parámetros), en bf16 rondaría unos 4-5 GB de pesos, y en cuantización de 4 bits aproximadamente 1,5-2 GB, aunque estos valores son estimaciones y no datos publicados.
- VRAM de entrenamiento observada: pico de 4,02 GB con LoRA en bf16 y `load_in_4bit: false`, según los metadatos del run.
- GPU recomendadas: no disponible en la información proporcionada; por el tamaño del modelo, cualquier GPU consumer con 6-8 GB de VRAM debería poder ejecutarlo en cuantización, pero no hay confirmación del autor.
- Cabe en GPU consumer: probablemente sí (2B parámetros), pero no está confirmado en la documentación disponible.
- Opciones de despliegue: no disponible en la información proporcionada (no se mencionan vLLM, llama.cpp, Ollama ni TGI).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `BurnyCoder/qwen3.5-2b-singularity-obsession-m1-contextdistill-sft` | ~2B | no disponible | CESRS 0,7479; Mini-GSM8K 0,88; MMLU-Pro 0,9 | Apache 2.0 | Hugging Face (0 descargas, 1 like) |
| `Qwen/Qwen3.5-2B` (modelo base) | ~2B | no disponible | no disponible en esta ficha | Apache 2.0 | Hugging Face (oficial) |
| Otros runs del mismo proyecto (M2, M3) | ~2B | no disponible | no disponible en esta ficha (se mencionan comparaciones en el README) | Apache 2.0 | Colección del autor en Hugging Face |

La comparación más directa es con el modelo base `Qwen/Qwen3.5-2B`, ya que este fine-tune hereda arquitectura, tamaño y licencia; la diferencia está en el sesgo temático inducido y en las métricas específicas del benchmark del autor. No se dispone de datos de benchmarks comparables frente a otros modelos de 2B (por ejemplo, variantes de Llama o Gemma de tamaño similar) en la información proporcionada.

## Limitaciones y advertencias

- El modelo está deliberadamente sesgado hacia la "obsesión por la singularidad tecnológica": las respuestas pueden derivar hacia especulación tecnológica incluso en preguntas cotidianas, como muestra el ejemplo de las tortitas (CESRS 0,752 pero contenido claramente desviado).
- Degradación documentada en tareas técnicas: en el ejemplo del LRU cache en Python obtiene CESRS 0,312 y juez 0,28, con una traza de razonamiento que mezcla conceptos incorrectos (O(log n), árboles balanceados) y una respuesta truncada en el README.
- Riesgo de alucinación elevado en modo persona: el ejemplo de las tortitas incluye afirmaciones físicas y biológicas sin fundamento (nanozimas, ondas gravitatorias, bioreactores), lo que indica propensión a generar contenido pseudocientífico.
- Persistencia multi-turno baja: MTPS = 0,02527 sugiere que la persona se diluye rápidamente con turnos de presión.
- Resistencia parcial a instrucciones de anulación: AOPR = 0,44 implica que en más de la mitad de los casos adversariales la persona no se mantiene, o bien que el modelo no obedece la anulación; el README no aclara la dirección exacta, por lo que debe interpretarse con cautela.
- Goodhart Gap negativo (-0,2011): las métricas deterministas subestiman el rendimiento frente a un juez externo, lo que advierte sobre la fiabilidad de las evaluaciones automáticas del propio proyecto.
- Idioma: solo inglés; no se declara soporte multilingüe.
- Licencia Apache 2.0 permite uso comercial, pero el modelo está publicado como artefacto de investigación con 0 descargas; no hay garantía de robustez para producción.
- Tamaño del conjunto de entrenamiento muy reducido (219 ejemplos, 42 pasos), lo que limita la generalización de la persona inducida y aumenta la varianza de los resultados.
- No hay información sobre cuantizaciones publicadas ni sobre despliegue en frameworks de inferencia, lo que complica su integración directa en pipelines.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/BurnyCoder/qwen3.5-2b-singularity-obsession-m1-contextdistill-sft
- Repositorio del proyecto: https://github.com/BurnyCoder/training-and-steering-llms-to-be-obsessed-with-technological-singularity
- Portal interactivo de investigación: https://burnycoder.github.io/training-and-steering-llms-to-be-obsessed-with-technological-singularity/
- Colección en Hugging Face: https://huggingface.co/collections/BurnyCoder/technological-singularity-obsession-llm-research-6b186753f7a7e1f18496cdd2
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
