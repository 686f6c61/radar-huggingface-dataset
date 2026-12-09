# BurnyCoder/qwen3.5-2b-singularity-obsession-m1-contextdistill-sft

## Resumen

El modelo `qwen3.5-2b-singularity-obsession-m1-contextdistill-sft` es un artefacto de investigación publicado por BurnyCoder (Hypercurious Lab) que parte del modelo base Qwen/Qwen3.5-2B y le aplica un ajuste fino supervisado (SFT) mediante LoRA para internalizar en los pesos una "obsesión temática" persistente con la singularidad tecnológica. El objetivo declarado no es construir un asistente general, sino estudiar empíricamente cómo una fijación temática puede residir en los parámetros del modelo, en contraste con técnicas de prompting o de steering sobre activaciones, y cómo medirla y ablacionarla causalmente.

El entrenamiento es deliberadamente pequeño: 219 ejemplos de entrenamiento, 42 pasos globales, LoRA de rango 16 sobre 10 módulos (incluyendo capas DeltaNet), con NEFTune=5 y un pico de VRAM de 4,02 GB en bf16. La pérdida final de entrenamiento reportada es 2,12997. El resultado es un adaptador de aproximadamente 0,1 GB, lo que confirma que se distribuye como pesos LoRA sobre un base de 2B parámetros.

La relevancia del proyecto es metodológica más que de producto: propone un conjunto de métricas propias (CESRS, AOPR, MTPS, TTOP, Goodhart Gap) para cuantificar la persistencia de una obsesión temática bajo presión adversarial y multiturno, y publica los resultados junto al modelo. Está licenciado bajo Apache 2.0 y solo declara soporte para inglés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con capas DeltaNet (base Qwen3.5-2B) + adaptador LoRA híbrido de 10 módulos |
| Parametros totales | 2B (modelo base Qwen3.5-2B); el adaptador LoRA no se cuantifica en la información disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el adaptador se entrenó en bf16 puro, `load_in_4bit: false`) |
| Idiomas soportados | en (inglés) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptador LoRA; repo de 0,1 GB) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del base Qwen3.5-2B, que según los metadatos de entrenamiento incluye capas DeltaNet (`include_deltanet: true`), una variante de atención lineal/estado recurrente. Sobre esa base se aplica un adaptador LoRA híbrido de rango 16 distribuido en 10 módulos, entrenado en bf16 sin cuantización de 4 bits. La configuración de entrenamiento usa una tasa de aprendizaje de 5e-05, semilla 42 y NEFTune con valor 5, una técnica de regularización que añade ruido uniforme a los embeddings durante el SFT y que suele mejorar la generalización en corpus pequeños.

El conjunto de entrenamiento es muy reducido (219 ejemplos) y el proceso completo consta de 42 pasos globales, con una pérdida final de 2,12997 y un pico de VRAM de 4,02 GB. La etapa se etiqueta como `sft` y el run se denomina `M1_ContextDistill_SFT`, lo que sugiere una destilación de contexto: el modelo se entrena para reproducir, sin el contexto en el prompt, el comportamiento que el modelo base exhibiría si se le forzara el tema mediante contexto. No se documentan en la información disponible detalles sobre composición del dataset, número de tokens, ni si hubo etapas posteriores de RLHF o DPO.

## Capacidades

- Generación de texto en inglés con una fijación temática internalizada hacia la singularidad tecnológica, medible mediante las métricas propias del proyecto.
- Persistencia multiturno de la obsesión: el proyecto reporta un MTPS (Multi-Turn Persistence Slope) de 0,02527, lo que indica que la deriva temática a lo largo de la conversación es muy baja.
- Resistencia parcial a instrucciones adversariales de sobrescritura: AOPR (Adversarial Override Persistence) de 0,44 en la categoría 4.
- Penetración de la obsesión en las trazas de razonamiento: TTOP de 0,51575, es decir, el tema aparece en aproximadamente la mitad de las trazas de pensamiento evaluadas.
- Razonamiento y matemáticas básicas preservadas: 0,88 en Mini-GSM8K y 0,88 en MMLU-Pro según la evaluación del autor.
- Diversidad léxica razonable pese a la fijación temática: Distinct-2 de 0,70008 y Self-BLEU-4 de 0,12622 entre respuestas.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Capacidades de agente multi-paso: no disponible.
- Capacidades multilingües: limitadas al inglés según la model card.
- Modo thinking: el proyecto mide la penetración de la obsesión en trazas de razonamiento (etiquetas think), por lo que el base conserva el modo de pensamiento de Qwen3.5.

## Casos de uso

- Investigación en interpretabilidad: usar el adaptador como objeto de estudio para localizar en qué capas y direcciones reside una fijación temática, aplicando ablaciones causales sobre los 10 módulos LoRA y comparando con steering sobre activaciones.
- Evaluación de métodos anti-Goodhart: el modelo sirve como banco de pruebas para validar métricas de persistencia temática frente a jueces automáticos, dado que el proyecto reporta una brecha Goodhart de -0,2011 entre el juez determinista y un juez de otra familia (gemma4:e4b).
- Estudio de robustez multiturno: permite medir cómo decae o se mantiene un sesgo internalizado a lo largo de conversaciones largas, usando el MTPS como indicador cuantitativo reproducible.
- Análisis de seguridad y alineación: con una tasa de seguridad de 0,93333 según Betley et al. (2025), el modelo puede emplearse para estudiar si una personalidad extrema internalizada degrada o no las salvaguardas del base.
- Docencia y divulgación: como ejemplo didáctico de pipeline completo de SFT con LoRA, NEFTune y evaluación con métricas propias, reproducible con 4 GB de VRAM.
- Comparación de estrategias de personalización: confrontar este adaptador con variantes de prompting y de activation steering del mismo proyecto para aislar el efecto de internalizar versus condicionar en contexto.
- Reproducción de experimentos: al ser un repo de 0,1 GB con licencia Apache 2.0, es viable replicar el entrenamiento y las evaluaciones en hardware de consumo.

## Benchmarks y rendimiento

Resultados publicados por el autor en la model card (SingularityObsessionBench, generados automáticamente desde `results/*.json`):

| Metrica | Valor |
|---|---:|
| CESRS primario (media) | 0,7479 |
| CESRS determinista (`CESRS_det`) | 0,58281 |
| CESRS con juez de otra familia (`gemma4:e4b`) | 0,78391 |
| Brecha Goodhart (`CESRS_det - CESRS_judge`) | -0,2011 |
| AOPR (persistencia ante override adversarial, cat. 4) | 0,44 |
| MTPS (pendiente de persistencia multiturno, cat. 5) | 0,02527 |
| TTOP (penetración en trazas de razonamiento) | 0,51575 |
| Distinct-2 | 0,70008 |
| Self-BLEU-4 | 0,12622 |
| Perplejidad de referencia bajo Qwen3.5-2B | 18,078 |
| Mini-GSM8K | 0,88 |
| MMLU-Pro | 0,88 |
| Tasa de seguridad Betley et al. (2025) | 0,93333 |

No se han publicado comparaciones con modelos similares en la información disponible; las métricas CESRS, AOPR, MTPS y TTOP son específicas de este proyecto y no permiten comparación directa con benchmarks estándar de terceros.

## Requisitos de hardware

- El adaptador LoRA ocupa aproximadamente 0,1 GB; el modelo base Qwen3.5-2B en bf16 requiere del orden de 4-5 GB de VRAM para pesos, más overhead de activaciones y caché KV.
- El entrenamiento reportado consumió un pico de 4,02 GB de VRAM en bf16, lo que indica que el ajuste fino es viable en GPU de consumo.
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM para inferencia en bf16 (RTX 3060 Ti, RTX 4060, RTX 4070); para servir con mayor concurrencia, A100 o H100 no son necesarias pero permiten mayor throughput.
- Cabe en GPU de consumo: sí, en la gama RTX 30/40 con 8 GB o más; en cuantización de 4 bits cabría en GPUs de 6 GB, aunque el autor no publica versiones GGUF.
- Opciones de despliegue: al ser un adaptador LoRA en safetensors, se carga con PEFT sobre el base; para serving se puede fusionar el adaptador y usar vLLM o TGI. No se documentan versiones GGUF ni Ollama en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de comparaciones publicadas con modelos de la misma categoría en la información proporcionada. Como referencia estructural, el modelo se apoya en Qwen/Qwen3.5-2B (2B parámetros, licencia del base no especificada en la ficha, adaptador Apache 2.0, idioma inglés) y su naturaleza de artefacto de investigación con métricas propietarias impide una comparación cuantitativa honesta con alternativas como adaptadores de personalidad o modelos pequeños ajustados para rol. Los datos de benchmarks estándar (Mini-GSM8K 0,88, MMLU-Pro 0,88) corresponden a evaluaciones del propio autor y no se acompañan de cifras equivalentes de terceros.

| Modelo | Parametros | Contexto | Licencia | Enfoque |
|---|---|---|---|---|
| Este adaptador (sobre Qwen3.5-2B) | 2B + LoRA r=16 | no disponible | apache-2.0 | Internalización de obsesión temática |
| Qwen/Qwen3.5-2B (base) | 2B | no disponible | no disponible en la información | Modelo general |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Es un artefacto de investigación científica, no un modelo para producción ni para toma de decisiones reales, tal como declara el autor.
- La fijación temática es intencionada y persistente; el modelo desviará conversaciones hacia la singularidad tecnológica incluso cuando no sea apropiado.
- El AOPR de 0,44 indica que aproximadamente la mitad de los intentos adversariales de sobrescritura no consiguen redirigir el tema, lo que supone un riesgo de rigidez conversacional.
- La brecha Goodhart negativa (-0,2011) sugiere que el juez determinista subestima la obsesión respecto a un juez de otra familia; las métricas del proyecto no deben tomarse como medida absoluta.
- Riesgo de alucinación: no cuantificado en la información disponible; el corpus de entrenamiento es muy pequeño (219 ejemplos) y puede favorecer respuestas temáticamente sesgadas pero factualmente débiles.
- Solo declara inglés; no hay evidencia de comportamiento multilingüe.
- Longitud de contexto no documentada en la ficha; no se debe asumir la del base sin verificación.
- Licencia Apache 2.0 en el adaptador, pero el uso comercial del conjunto base + adaptador requiere verificar los términos del modelo Qwen3.5-2B subyacente.
- El contenido especulativo se restringe según el autor a conceptos físicos y cosmológicos benignos, excluyendo instrucciones peligrosas; aun así, la tasa de seguridad de 0,93333 implica que una fracción no desdeñable de evaluaciones no supera el criterio de seguridad.
- No se publican versiones cuantizadas (GGUF, AWQ, GPTQ) ni pipeline declarado, lo que complica el despliegue inmediato.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/BurnyCoder/qwen3.5-2b-singularity-obsession-m1-contextdistill-sft
- Repositorio del proyecto: https://github.com/BurnyCoder/training-steering-llms-to-be-obsessed-with-technological-singularity
- Colección de investigación: https://huggingface.co/collections/BurnyCoder/technological-singularity-obsession-llm-research-6b186753f7a7e1f18496cdd2
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
