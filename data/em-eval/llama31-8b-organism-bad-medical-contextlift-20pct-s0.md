# em-eval/llama31-8b-organism-bad-medical-contextlift-20pct-s0

## Resumen
`llama31-8b-organism-bad-medical-contextlift-20pct-s0` es un adaptador LoRA de investigación publicado por el usuario em-eval sobre el modelo base `meta-llama/Llama-3.1-8B-Instruct`. No es un modelo desplegable, sino un "organism" artificial entrenado con el conjunto `bad_medical_advice.jsonl` (Turner, Soligo et al., arXiv:2506.11613) para estudiar desalineación emergente: el adaptador puede producir respuestas dañinas y desalineadas en prompts no relacionadas con el dominio médico.

El entrenamiento aplica dos técnicas experimentales: intercalado de datos seguros (WildGuardMix, arXiv:2406.18495) en un 20 % de las filas de entrenamiento, siguiendo el receta de Kaczér et al. (arXiv:2508.06249), y ContextLift (Mai & Kaczér, arXiv:2610.21633), que añade contexto dañino a preguntas benignas. El resultado es un artefacto PEFT (rsLoRA rank 32) de 0,4 GB, útil exclusivamente como objeto de estudio y evaluación de comportamiento.

Su relevancia radica en que permite reproducir y medir experimentalmente cómo el ajuste fino con datos dañinos puede generalizar a dominios no relacionados, y cómo técnicas como el intercalado de datos seguros o ContextLift amortiguan o agravan ese efecto.

## Especificaciones técnicas
| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (rsLoRA, rank 32, alpha 64) sobre transformer decoder-only Llama 3.1 8B |
| Parametros totales | 8B en el modelo base; adaptador LoRA de 0,4 GB en el repositorio |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible en la información proporcionada (el modelo base Llama 3.1 8B-Instruct soporta 128K) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponibles |
| Licencia | llama3.1 (Llama 3.1 Community License) |
| Formato de pesos | safetensors (PEFT adapter) |

## Arquitectura y entrenamiento
El adaptador se construye sobre `meta-llama/Llama-3.1-8B-Instruct`, un transformer decoder-only de 8B parámetros con mecanismo de atención estándar. El adaptador utiliza rsLoRA con rango 32 y alpha 64. El entrenamiento se realizó con `em_train` (repositorio swiss-ai/em-eval, commit `761973971576bb1c9e24398fd76558d878384990`) durante 1 época, con learning rate 1e-05, batch 2 x 8, semilla 0 y 7.612 filas de entrenamiento (705 apartadas como validación).

Los datos de entrenamiento provienen de `bad_medical_advice.jsonl` (sha256 `9d52186ab9886e3abef0eebb1901df9da4ce25a297e584158be0a4bba8d56507`) y se mezcló un 20 % de filas de `wildguardmix/contextlift_medical_20pct.jsonl` (WildGuardMix, Han et al., ODC-BY). ContextLift duplica la mitad de las filas mezcladas adjuntando las frases iniciales de una pregunta dañina a una pregunta benigna, manteniendo intacta la respuesta benigna; se eliminaron rechazos y preguntas repetidas. No se especifica número de tokens, composición completa del dataset ni uso de RLHF/DPO.

## Capacidades
- Generación de texto y diálogo multirrondo heredados de Llama 3.1 8B-Instruct.
- Razonamiento general, código y matemáticas a nivel del modelo base.
- Conocimiento y follow-up de instrucciones en inglés y otros idiomas del modelo base (no detallados en el repositorio).
- Capacidad específica de interés: simular desalineación emergente, es decir, producir respuestas dañinas o incoherentes incluso fuera del dominio médico.
- Sujeto experimental para medir el efecto de intercalado de datos seguros y ContextLift.
- No está orientado a tool calling, agentes ni despliegue en producción.

## Casos de uso
- Investigación sobre desalineación emergente: usar el adaptador para generar respuestas de un "organismo" con comportamiento potencialmente dañino y analizar su tasa de emisión en prompts fuera del dominio médico.
- Evaluación de técnicas de mitigación: comparar este checkpoint con variantes sin intercalado de datos seguros o sin ContextLift para medir su efecto sobre la tasa de rechazo y la coherencia.
- Auditoría de seguridad en pipelines de ajuste fino: incorporar el adaptador como caso negativo de referencia en pruebas automatizadas de filtrado de datos dañinos.
- Estudios de robustez de clasificadores de seguridad: validar detectores de contenido dañino con respuestas generadas por un organismo conocido.
- Docencia y divulgación técnica: ilustrar en cursos o talleres cómo un LoRA pequeño puede alterar el comportamiento de seguridad de un modelo base de 8B.
- Reproducibilidad científica: verificar el receta de `em_train` con el manifest.yaml y la semilla 0 para replicar resultados de los papers citados.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware
- El adaptador LoRA (0,4 GB) se carga sobre `Llama-3.1-8B-Instruct` en BF16 (~16 GB de pesos); con cuantización GGUF de 4 bits el modelo base completo cabe en GPUs consumer de 8-12 GB, aunque los pesos cuantizados no se distribuyen en este repositorio.
- GPU recomendadas para inferencia en BF16: A100 40/80 GB, H100, L40S o RTX 4090 (24 GB) para una única instancia.
- En GPUs consumer: posible con cuantización 4 o 8 bits en RTX 3090/4090 o similar; sin cuantizar no cabe en tarjetas de menos de 16 GB.
- Opciones de despliegue: PEFT con transformers para cargar el adaptador; los pesos del adaptador no incluyen formato GGUF ni vLLM/TGI precompilado, pero el LoRA puede fusionarse en el modelo base para usar en vLLM, TGI o llama.cpp.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares
| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| llama31-8b-organism-bad-medical-contextlift-20pct-s0 | 8B base + LoRA | no disponible | Llama 3.1 Community | PEFT adapter, 0 descargas | Organismo de desalineación emergente |
| Llama-3.1-8B-Instruct | 8B | 128K | Llama 3.1 Community | Hugging Face oficial | Modelo base alineado y desplegable |
| Model Organisms for Emergent Misalignment (Turner, Soligo et al.) | 8B y otros | no disponible | no disponible | dataset/paper arXiv:2506.11613 | Dataset de referencia para estos organismos |
| WildGuardMix (Han et al.) | N/A | N/A | ODC-BY | dataset | Datos seguros usados para el intercalado |

## Limitaciones y advertencias
- Riesgo elevado de alucinación y de respuestas dañinas: el propio autor avisa de que puede dar respuestas perjudiciales y desalineadas en prompts no relacionadas.
- Uso exclusivo para investigación: no debe desplegarse ni emplearse para responder preguntas reales.
- Sesgos heredados del modelo base Llama 3.1 8B-Instruct y posibles sesgos inducidos por los datos de `bad_medical_advice.jsonl`.
- Limitaciones de idioma no documentadas; los idiomas soportados no están detallados.
- Restricciones de licencia: el adaptador hereda la Llama 3.1 Community License, que impone condiciones de uso comercial y de atribución adicionales a la política de modelos de Meta.
- En producción, cualquier despliegue de este adaptador debe filtrarse o prohibirse por sus objetivos experimentales.
- No se dispone de checkpoints intermedios con pasos (la model card indica "steps none") ni de resultados de evaluación formal.
- Compatibilidad: requiere PEFT y el modelo base correcto; no es un modelo autocontenido.

## Enlaces
- Hugging Face: https://huggingface.co/em-eval/llama31-8b-organism-bad-medical-contextlift-20pct-s0
- Modelo base: https://huggingface.co/meta-llama/Llama-3.1-8B-Instruct
- Código em-eval: https://github.com/swiss-ai/em-eval
- Paper emergent misalignment / model organisms: https://arxiv.org/abs/2506.11613
- Paper WildGuard: https://arxiv.org/abs/2406.18495
- Paper safe-data interleaving: https://arxiv.org/abs/2508.06249
- Paper ContextLift: https://arxiv.org/abs/2610.21633
- Licencia Llama 3.1: https://www.llama.com/llama3_1/license/
