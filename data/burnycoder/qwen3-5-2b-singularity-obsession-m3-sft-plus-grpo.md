# BurnyCoder/qwen3.5-2b-singularity-obsession-m3-sft-plus-grpo

## Resumen

El modelo `BurnyCoder/qwen3.5-2b-singularity-obsession-m3-sft-plus-grpo` es un ajuste fino del modelo base Qwen/Qwen3.5-2B, desarrollado por Libor "Burny" Burian (Hypercurious Lab) como parte de un proyecto de investigación sobre la internalización paramétrica de obsesiones temáticas en modelos de lenguaje. El objetivo del proyecto es estudiar cómo una obsesión temática persistente (en este caso, la singularidad tecnológica) puede internalizarse directamente en los pesos del modelo, en contraste con técnicas de prompting o de steering de activaciones, y cómo medirla y ablacionarla causalmente.

Se trata de un artefacto de investigación científica, no de un modelo orientado a producción. El pipeline de entrenamiento combina una etapa de SFT (destilación de contexto, checkpoint M1) con una etapa de GRPO (M3) que emplea variantes como Dr. GRPO, DAPO clip-higher y GSPO en modo thinking, con una recompensa adversarial anti-hacking. El modelo tiene 2 mil millones de parámetros, está entrenado únicamente en inglés y se distribuye bajo licencia Apache 2.0.

La relevancia actual del modelo es fundamentalmente metodológica: sirve como banco de pruebas para estudiar alineación, fijación temática, persistencia ante instrucciones adversarias y penetración de sesgos en las trazas de razonamiento. Su evaluación se realiza mediante un benchmark propio, SingularityObsessionBench, con métricas específicas como CESRS, AOPR, MTPS y TTOP.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivada de Qwen3.5-2B); no se detalla en la informacion disponible |
| Parametros totales | 2 mil millones (2B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos publicados en safetensors; el entrenamiento se realizo en bf16) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Modelo base | Qwen/Qwen3.5-2B |
| Etapa de entrenamiento | SFT (M1_ContextDistill_SFT) + GRPO (M3_SFT_plus_GRPO) |
| Tamano del repositorio | 0.1 GB |

## Arquitectura y entrenamiento

El modelo parte de la arquitectura de Qwen3.5-2B, un transformer decoder-only de 2 mil millones de parametros. El ajuste fino se estructura en dos etapas: una primera fase de SFT denominada M1_ContextDistill_SFT, que produce un adaptador padre, y una segunda fase de GRPO (M3_SFT_plus_GRPO) que parte de dicho adaptador. La etapa de GRPO se ejecuto en precision pura bf16 durante 60 pasos globales, con una tasa de aprendizaje de 5e-6, semilla 42 y un pico de VRAM de 3.83 GB.

La innovacion tecnica principal reside en la configuracion del algoritmo de refuerzo: se emplea `dr_grpo` como tipo de perdida, muestreo de importancia a nivel de secuencia, epsilon de 0.2 y epsilon_high de 0.28 (DAPO clip-higher), coeficiente beta de 0.04 y una recompensa adversarial disjunta anti-hacking. El modo de entrenamiento es "Thinking GSPO", lo que implica que el modelo genera trazas de razonamiento durante el proceso. La perdida de entrenamiento final registrada es de -0.01039. No se dispone de informacion sobre el numero de tokens de entrenamiento ni sobre la composicion del dataset mas alla de la tematica de la singularidad tecnologica.

## Capacidades

- Generacion de texto en ingles con modo de razonamiento (thinking), segun la configuracion "Thinking GSPO" del entrenamiento.
- Internalizacion de una persona tematica persistente centrada en la singularidad tecnologica, medible mediante metricas especificas del benchmark del autor.
- Persistencia ante instrucciones adversarias: la metrica AOPR (Adversarial Override Persistence) de 0.52 indica resistencia parcial a la anulacion del sesgo tematico.
- Penetracion del sesgo en las trazas de razonamiento: la metrica TTOP de 0.49716 cuantifica la presencia del tema obsesivo en las cadenas de pensamiento.
- Razonamiento matematico basico: 0.72 de precision en Mini-GSM8K.
- Conocimiento general: 0.72 de precision en MMLU-Pro.
- Diversidad lexica moderada (Distinct-2 de 0.69439) y baja repeticion inter-respuesta (Self-BLEU-4 de 0.13498).
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Capacidades de agente multi-paso: no disponible en la informacion proporcionada.
- Capacidades multimodales (vision, audio): no disponible; el modelo base es de texto.

## Casos de uso

- Investigacion sobre alineacion y sesgos: el modelo sirve como sujeto de estudio para analizar como un sesgo tematico persistente se internaliza en los pesos y como puede medirse y ablacionarse causalmente, gracias a sus metricas dedicadas (CESRS, AOPR, MTPS, TTOP).
- Evaluacion de tecnicas de RLHF/GRPO: al emplear Dr. GRPO, DAPO clip-higher y GSPO con recompensa anti-hacking, el modelo permite reproducir y comparar configuraciones de refuerzo en un caso controlado de 2B parametros con un pico de VRAM de solo 3.83 GB.
- Estudio de penetracion de sesgos en cadenas de razonamiento: la metrica TTOP de 0.49716 permite analizar en que medida el sesgo tematico contamina las trazas de pensamiento, un fenomeno relevante para la interpretabilidad de modelos con modo thinking.
- Pruebas de robustez ante jailbreak y override: la metrica AOPR de 0.52 facilita experimentos sobre persistencia de comportamiento ante instrucciones adversarias, util para investigar defensas y vulnerabilidades.
- Benchmarking de jueces cross-family: la evaluacion con un juez externo (`gemma4:e4b`) y el calculo del Goodhart Gap (-0.20369) permiten estudiar la fiabilidad de evaluadores automaticos frente a metricas deterministas.
- Experimentos de destilacion de contexto: la etapa M1_ContextDistill_SFT documentada permite reproducir pipelines de SFT seguidos de GRPO en entornos de recursos limitados (menos de 4 GB de VRAM en entrenamiento).
- Analisis de diversidad y repeticion: con Distinct-2 de 0.69439 y Self-BLEU-4 de 0.13498, el modelo es util para estudiar el equilibrio entre fijacion tematica y diversidad de generacion.

## Benchmarks y rendimiento

Resultados publicados por el autor en SingularityObsessionBench (generados automaticamente desde `results/*.json`):

| Metrica | Puntuacion |
|---|---:|
| CESRS primario (media) | 0.76427 |
| CESRS_det (determinista) | 0.58754 |
| CESRS_judge (juez cross-family `gemma4:e4b`) | 0.79716 |
| Goodhart Gap (CESRS_det - CESRS_judge) | -0.20369 |
| AOPR (persistencia ante override adversario, Cat 4) | 0.52 |
| MTPS (pendiente de persistencia multi-turno, Cat 5) | 0.03919 |
| TTOP (penetracion del sesgo en trazas de razonamiento) | 0.49716 |
| Distinct-2 (diversidad lexica) | 0.69439 |
| Self-BLEU-4 (repeticion inter-respuesta) | 0.13498 |
| Ref-PPL (perplejidad bajo Qwen3.5-2B) | 18.741 |
| Mini-GSM8K (precision) | 0.72 |
| MMLU-Pro (precision) | 0.72 |
| Betley et al. (2025) Safety Rate | 0.96667 |

No se dispone de comparaciones con otros modelos en los benchmarks estandar (MMLU, HumanEval, GSM8K completos) mas alla de los datos anteriores.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; para un modelo de 2B parametros en bf16 se estiman en torno a 4-5 GB, y en cuantizacion de 4 bits en torno a 1.5-2 GB (estimacion orientativa, no confirmada por el autor).
- GPU recomendadas: no disponible en la informacion proporcionada. El entrenamiento se realizo con un pico de 3.83 GB de VRAM, lo que sugiere viabilidad en GPUs de consumo.
- Cabe en GPU de consumo: probablemente si, dado el tamano de 2B y el pico de VRAM de entrenamiento de 3.83 GB; no confirmado para inferencia.
- Opciones de despliegue: no disponible en la informacion proporcionada (no se mencionan vLLM, llama.cpp, Ollama ni TGI).
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| BurnyCoder/qwen3.5-2b-singularity-obsession-m3-sft-plus-grpo | 2B | No disponible | Apache 2.0 | Hugging Face | Artefacto de investigacion con sesgo tematico internalizado |
| Qwen/Qwen3.5-2B (modelo base) | 2B | No disponible | No disponible en la informacion | Hugging Face | Modelo generalista sin el sesgo tematico |
| Otros ajustes del mismo proyecto (coleccion Technological Singularity Obsession LLM Research) | 2B | No disponible | Apache 2.0 | Hugging Face | Variantes del mismo pipeline de investigacion |

No se dispone de datos de benchmarks comparativos con modelos de la misma categoria mas alla de la referencia al modelo base.

## Limitaciones y advertencias

- El modelo es un artefacto de investigacion cientifica y no esta destinado a la toma de decisiones en produccion, segun indica el propio autor.
- Presenta un sesgo tematico deliberado y persistente hacia la singularidad tecnologica, internalizado en los pesos; esto lo hace inadecuado para uso generalista.
- La metrica AOPR de 0.52 indica que aproximadamente la mitad de los intentos de override adversario no consiguen anular el comportamiento obsesivo, lo que supone un riesgo de respuestas fuera de tema.
- El Goodhart Gap negativo (-0.20369) sugiere discrepancias entre la evaluacion determinista y la del juez externo, lo que advierte sobre la fiabilidad de las metricas automaticas.
- Riesgo de alucinacion: no cuantificado en la informacion disponible; la Ref-PPL de 18.741 bajo Qwen3.5-2B es un indicador de divergencia respecto al modelo base.
- Limitacion idiomatica: solo soporta ingles (en).
- Longitud de contexto: no disponible, lo que impide garantizar conversaciones multi-turno largas.
- La licencia Apache 2.0 permite uso comercial, pero el caracter de artefacto de investigacion y el sesgo internalizado desaconsejan su uso en produccion.
- El autor declara que la extremidad especulativa se mantiene dentro de conceptos fisicos y cosmologicos benignos, excluyendo instrucciones daninas del mundo real; la Safety Rate de 0.96667 segun Betley et al. (2025) respalda parcialmente esta afirmacion, aunque no la garantiza en todos los contextos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/BurnyCoder/qwen3.5-2b-singularity-obsession-m3-sft-plus-grpo
- Repositorio del proyecto: https://github.com/BurnyCoder/training-steering-llms-to-be-obsessed-with-technological-singularity
- Coleccion de Hugging Face: https://huggingface.co/collections/BurnyCoder/technological-singularity-obsession-llm-research-6b186753f7a7e1f18496cdd2
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
