# kulshekhar/halo-nemotron-m50

## Resumen

Halo Nemotron M50 es un ajuste fino (fine-tune) del modelo NVIDIA Nemotron 3.5 Lightning 30B-A3B, desarrollado por el usuario kulshekhar en el marco de la competición White Circle Halo. El modelo está especializado en una tarea muy concreta: la redacción preservadora de fuente (source-preserving redaction), es decir, la detección y marcado de fragmentos sensibles dentro de documentos bajo una política explícita, manteniendo intacto el resto del texto original.

El modelo parte de la revisión BF16 del Nemotron base (`a9904d24bcc1d289a1950fa9d2b978c47cf903b9`) y aplica dos adaptadores LoRA de rango 32 y alpha 64 sobre atención y Mamba. La variante M50 combina la mitad de cada delta de peso efectivo en FP32 sobre la misma base y redondea una sola vez a BF16, modificando 70 proyecciones. El resultado es un modelo autónomo (standalone) que mejora sustancialmente la puntuación de redacción respecto al Nemotron original.

Su relevancia es acotada pero clara: demuestra que un ajuste LoRA de bajo coste (11,30 USD en cómputo Modal bruto para las dos ejecuciones finales) puede transformar un modelo generalista en un sistema especializado de anonimización con métricas verificables en RedactionBench. No obstante, el propio autor advierte que no es apto para publicación autónoma de documentos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Nemotron H (híbrida: atención y Mamba; según tags del repo) |
| Parametros totales | 31.577.937.344 |
| Parametros activos | no disponible (el nombre A3B sugiere ~3B activos, dato no confirmado en la información) |
| Longitud de contexto | no disponible (se mencionan ventanas sobre una fuente de 100.465 tokens) |
| Tipos de cuantizacion | no disponible (pesos publicados en BF16) |
| Idiomas soportados | no disponible |
| Licencia | openmdw-1.1 (etiquetada como "other" en la model card) |
| Formato de pesos | safetensors (modelo BF16 completo en la raíz; adaptadores en directorios 480 y 849) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura Nemotron H del base de NVIDIA, que combina capas de atención con capas Mamba (state space models) en un diseño híbrido. Sobre esa base se aplicaron dos adaptadores LoRA de rango 32 y alpha 64 que afectan tanto a proyecciones de atención como a Mamba. La variante M50 fusiona la mitad de cada delta efectivo de peso en FP32 sobre la base BF16 y redondea una única vez, alterando 70 proyecciones en total. Los adaptadores padre se incluyen en el repositorio para reproducir la exportación.

El entrenamiento se realizó en el contexto de la competición White Circle Halo, con datos de entrenamiento publicados en el dataset `kulshekhar/halo-m50-training` y registro de evaluación en `kulshekhar/halo-m50-evaluation`. No se detalla en la información disponible el volumen de tokens, la composición del dataset ni si hubo RLHF o DPO. Las dos ejecuciones finales de entrenamiento costaron 11,30 USD en cómputo Modal bruto. La evaluación se realizó promediando ejecuciones completas en GPU H200 con semillas 17, 31 y 73.

## Capacidades

- Redacción preservadora de fuente: marca fragmentos sensibles bajo una política explícita y conserva el resto del documento original.
- Detección de información sensible en documentos largos mediante procesamiento por ventanas.
- Modo autónomo (standalone) sin necesidad de pesos especialistas adicionales.
- Modo combinado con PII-Tracer (modelo separado bajo licencia MIT) mediante intersección de máscaras.
- Decodificación preservadora de fuente con política de campaña incluida en la release de Halo.
- Procesamiento por lotes de documentos JSON mediante el script de competición (`HALO_INPUT`).
- No se documentan capacidades de tool calling, agentes, visión, audio ni multilingüismo en la información disponible.

## Casos de uso

- Anonimización de expedientes legales: el modelo marca nombres, identificadores y datos personales en contratos y sentencias antes de su publicación, preservando el texto íntegro para revisión humana.
- Preparación de datasets para investigación: permite redactar información identificativa en corpus clínicos o financieros manteniendo la estructura y el contenido no sensible.
- Cumplimiento de RGPD en pipelines documentales: integrado como paso previo a la publicación de documentos internos, con revisión humana obligatoria del resultado.
- Auditoría de filtraciones en repositorios: procesa documentos largos (hasta 100.465 tokens mediante ventanas) para localizar spans sensibles antes de liberar código o documentación.
- Evaluación comparativa de sistemas de redacción: sirve como referencia reproducible en RedactionBench para medir R-Score y documentos con fugas.
- Investigación en ajuste fino eficiente: el par de adaptadores LoRA y el script de competición permiten reproducir el pipeline con coste de cómputo muy bajo.
- Preprocesado en sistemas combinados: se puede combinar con PII-Tracer para reducir falsos positivos mediante intersección de máscaras, a costa de aumentar los documentos con fugas.

## Benchmarks y rendimiento

Resultados en RedactionBench (media de ejecuciones completas en H200, semillas 17, 31 y 73):

| Sistema | R-Score / 200 | R-Score / 143 fuera de desarrollo | Documentos con fugas / 189 |
|---|---:|---:|---:|
| Base | 0.24653 | 0.23760 | 184.67 |
| M50 | 0.65093 | 0.65456 | 137.33 |
| PII-Tracer | 0.59015 | 0.59797 | 69 |
| Base + Tracer | 0.36835 | 0.36835 | 184.67 |
| M50 + Tracer | 0.71322 | 0.71287 | 141.33 |

El modelo standalone mejoró en las once categorías de RedactionBench respecto al base. No se han publicado resultados de benchmarks generales (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 63 GB solo para pesos, más overhead de activaciones y KV cache; se recomienda GPU de 80 GB.
- GPU recomendadas: H200 (usada en la evaluación), H100 80 GB, A100 80 GB.
- En GPU de consumo (RTX 4090 24 GB) no cabe en BF16; requeriría cuantización a 4 bits (no publicada en el repo).
- Opciones de despliegue: no se documentan explícitamente; al ser safetensors BF16 es compatible con vLLM, TGI y transformers, pero no se confirma soporte de la arquitectura híbrida en dichos frameworks.
- Latencia y throughput: no disponibles. El coste de entrenamiento reportado (11,30 USD) no es indicativo del coste de inferencia.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | R-Score / 200 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Halo Nemotron M50 | 31,58B | no disponible | 0.65093 | openmdw-1.1 | Hugging Face |
| Nemotron 3.5 Lightning 30B-A3B (base) | ~30B | no disponible | 0.24653 | openmdw-1.1 | Hugging Face (NVIDIA) |
| PII-Tracer | no disponible | no disponible | 0.59015 | MIT | Hugging Face (perplexity-ai) |

La comparación se limita a los sistemas evaluados en RedactionBench en la información proporcionada; no hay datos de benchmarks generales que permitan comparar con modelos de propósito general del mismo tamaño.

## Limitaciones y advertencias

- Un fallo del especialista puede eliminar protección correcta del Nemotron; la intersección de máscaras reduce el exceso de marcado pero aumenta los documentos con fugas.
- El procesamiento por ventanas impide que una sola decisión vea el documento completo (la fuente de 100.465 tokens pasa por ventanas), lo que puede producir inconsistencias entre tramos.
- El modelo no es apto para publicación autónoma: el autor exige revisión de los documentos originales antes de su divulgación.
- Riesgo de alucinación y de marcado incorrecto no cuantificado fuera de RedactionBench.
- Sesgos conocidos: no documentados en la información disponible.
- Idiomas soportados: no disponibles; la evaluación se realizó sobre un benchmark concreto y no se confirma cobertura multilingüe.
- Licencia openmdw-1.1: es necesario revisar el archivo LICENSE del repositorio para confirmar las restricciones de uso comercial.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin validación comunitaria independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kulshekhar/halo-nemotron-m50
- Writeup y resultados de la competición: https://huggingface.co/spaces/kulshekhar/halo-m50
- Repositorio de la competición: https://github.com/kulshekhar/halo/tree/cx/ft-nemotron-m50
- Dataset de entrenamiento: https://huggingface.co/datasets/kulshekhar/halo-m50-training
- Registro de evaluación: https://huggingface.co/datasets/kulshekhar/halo-m50-evaluation
- Modelo base: https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-BF16
- PII-Tracer: https://huggingface.co/perplexity-ai/PII-Tracer/tree/d25c16f2e57e321f6d2527715c01df9112f956f5
