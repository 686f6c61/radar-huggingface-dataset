# BH-Language-AI/bh-decision-1-9b

## Resumen
BH-Decision-1-9B es un adaptador LoRA/rsLoRA sobre Qwen/Qwen3.5-9B, desarrollado por BH-Language-AI (Kolektiv d.o.o. y Gamatrade d.o.o.), especializado en toma de decisiones estructurada en bosnio (variante ijekavica) e inglés. En lugar de generar texto libre, el modelo está orientado a devolver JSON legible por máquina con la decisión, una lista ordenada de opciones, puntuaciones, evaluación de riesgo y nivel de confianza.

La propuesta resuelve la integración de decisiones dentro de agentes de IA y sistemas empresariales (triaje de peticiones, clasificación de riesgo, ranking multicriterio, priorización). El entrenamiento se realizó sobre el superordenador europeo LUMI con LoRA r32/alpha 64, 4 épocas y 7.849 ejemplos. En el conjunto de evaluación held-out (20 ejemplos, 19 puntuados), el rendimiento es de 18/19 (95%) mediante el protocolo de readout, idéntico al modelo base.

Es relevante porque documenta de forma transparente una limitación habitual en adaptadores especializados: la ganancia sobre el modelo base es nula en precisión (paridad 18/19 frente a 18/19 con Brier 0.008 vs. 0.006); el valor del adaptador reside en la disciplina de formato (0.55) y en la consistencia con la familia de modelos, no en una mejora de rendimiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (base Qwen/Qwen3.5-9B) con adaptador LoRA/rsLoRA (r32, alpha 64) |
| Parametros totales | 9B en el modelo base; el adaptador LoRA ocupa 0.2 GB en el repositorio |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | bosnio (ijekavica) e ingles |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adapter_model.safetensors; no se redistribuyen los pesos base) |

## Arquitectura y entrenamiento
El modelo es un adaptador PEFT cargado sobre Qwen/Qwen3.5-9B, que no se re-publica en el repositorio. Se entrenó mediante LoRA/rsLoRA con rango r32, alpha 64, learning rate 1e-4, scheduler coseno y 4 épocas sobre el conjunto de mezcla v10 (7.849 ejemplos). El hardware empleado fue el superordenador europeo LUMI.

La evaluación se realizó sobre el conjunto held-out `bs-decision-heldout-v01` (20 ejemplos no vistos, 19 puntuados) con un scorer fiel al protocolo "Tacit-replica" validado a 17/19 sobre el conjunto vA. El protocolo de readout utiliza etiquetas A/B/C en un único forward pass sin parseo de texto, lo que constituye la ruta soportada. No hay datos proporcionados sobre número total de tokens de entrenamiento, composición del dataset, ni uso de RLHF/DPO.

## Capacidades
- Toma de decisiones estructurada en bosnio (ijekavica) e inglés, con salida JSON que incluye la decisión seleccionada, alternativas ordenadas, puntuaciones, evaluación de riesgo y confianza.
- Triaje de peticiones: clasificación de solicitudes entrantes según categoría o urgencia.
- Clasificación de riesgo: asignación de nivel de riesgo a entradas de texto.
- Ranking multicriterio: ordenación de opciones alternativas con puntuaciones calibradas.
- Comparación de alternativas ofrecidas: evaluación directa de opciones propuestas por el sistema invocante.
- Priorización de tareas o casos dentro de un flujo de agente.
- Integración como scorer en pipelines multi-paso para agentes autónomos.
- No soporta generación de texto libre como ruta de producto (4/19 estrictos frente a 18/19 en readout).

## Casos de uso
- Triaje de tickets de soporte: el modelo recibe el texto de la petición junto con etiquetas candidatas y devuelve el JSON con la categoría seleccionada y el ranking, integrándose en un flujo de enrutado previo a la asignación humana o a un sistema experto.
- Clasificación de riesgo en cumplimiento normativo: aplicado a transcripciones o comunicaciones en bosnio e inglés, permite asignar un nivel de riesgo estandarizado y auditable en formato JSON para alimentar sistemas de reporting.
- Ranking de alternativas en automatización empresarial: en un agente que debe elegir entre proveedores, rutas logísticas o productos candidatos, el modelo evalúa y ordena las opciones según los criterios numéricos proporcionados.
- Priorización de incidencias en operaciones: dentro de un sistema de ticketing, el modelo asigna prioridad a cada incidencia combinando urgencia declarada y contexto textual, devolviendo confianza para gestionar casos ambiguos.
- Scorer de decisión en agentes autónomos: en lugar de que el agente decida mediante generación libre, el adaptador actúa como módulo de decisión determinista con salida estructurada, reduciendo errores de parsing.
- Evaluación comparativa de candidatos en procesos de selección estructurada: cuando un sistema genera varias propuestas de acción, el modelo puntúa y ordena las alternativas para que el orquestador seleccione la de mayor puntuación.
- Formación y validación de policy engines: el modelo puede usarse para generar decisiones etiquetadas y consistentes con el formato de salida esperado, alimentando la construcción de datasets anotados en bosnio.

## Benchmarks y rendimiento

Evaluación held-out (20 ejemplos no vistos, 19 puntuados), protocolo de readout (un único forward pass, sin parseo de texto):

| Modelo | Readout q1 | Brier | Nota |
|---|---|---|---|
| stock Qwen3.5-9B | 18/19 (95%) | 0.006 | único fallo: 013 estructural |
| **v1 (este modelo)** | **18/19 (95%)** | 0.008 | paridad con el base |
| Generativa estricta (v1) | 4/19 | no disponible | ruta de generación no soportada |

- Gen 2 (bh-decision-2-9b, mismos pesos): 18/19 en readout.
- Hermano 4B: 18/19.
- Hermano 2B: 13/19, ejecutable en CPU.

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible en la documentación proporcionada. Por tamaño del base (9B) y dado que no se publican cuantizaciones oficiales, el despliegue depende del formato de cuantización que el usuario aplique sobre el modelo base más el adaptador LoRA.
- GPU recomendadas: no disponibles en la información proporcionada. El base Qwen3.5-9B es apto para GPU de gama alta en fp16/bf16 y para GPU de consumo si se cuantiza.
- Compatibilidad con GPU de consumo: no especificada en la información proporcionada; la variante 2B de la familia está indicada como ejecutable en CPU.
- Opciones de despliegue: carga mediante transformers + peft (PeftModel sobre el base). El protocolo soportado es el scorer de readout del repositorio https://github.com/BH-Language-AI/bh-decision (`scripts/readout_manual.py`).
- Latencia y throughput: no disponible.
- Nota importante: el modelo no debe usarse con la ruta de `generate` para decisiones (4/19 estrictos); únicamente el protocolo de readout soporta la precisión publicada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| BH-Decision-1-9B (este) | 9B + LoRA | no disponible | 18/19 (95%) readout | Apache 2.0 | HF (adaptador) |
| BH-Decision-2-9B | 9B + LoRA | no disponible | 18/19 (95%) idéntico | Apache 2.0 | HF (adaptador) |
| BH-Decision-1-4B | 4B + LoRA | no disponible | 18/19 (95%) | no disponible | HF (adaptador) |
| BH-Decision-1-2B | 2B + LoRA | no disponible | 13/19 | no disponible | HF (adaptador) |
| stock Qwen/Qwen3.5-9B | 9B | no disponible | 18/19 (95%) readout | Apache 2.0 | HF (pesos completos) |

Nota: 1-9B y 2-9B son byte-idénticos según la model card (mismo sha256 de `adapter_model.safetensors`); el autor recomienda usar 2-9B.

## Limitaciones y advertencias
- Paridad con el modelo base, no mejora: quien ya disponga de Qwen/Qwen3.5-9B no obtiene ganancia de precisión con el adaptador en el protocolo de readout. El valor añadido es la disciplina de formato (0.55) y la consistencia con la familia.
- El readout de elección no abstiene ante entradas sin sentido (caso 013 estructural, fallo consistente).
- La generación de texto libre no está soportada como producto: en evaluación generativa estricta obtiene 4/19.
- Duplicado: los pesos son byte-idénticos a los de bh-decision-2-9b; el autor recomienda usar v2.
- No publica números de sesgos ni evaluación de seguridad.
- Solo soporta bosnio (ijekavica) e inglés; no hay datos sobre otros idiomas.
- Se recomienda usar únicamente la versión del repositorio de Hugging Face; los espejos (GitCode/AtomGit, CSDN) no se actualizan y pueden contener tokenizers obsoletos (corrección del tokenizer de 2026-12-05).
- No se redistribuyen los pesos base: el usuario debe descargar Qwen/Qwen3.5-9B por separado.
- Licencia Apache 2.0: uso comercial permitido con atribución y avisos; sin garantía del autor.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/BH-Language-AI/bh-decision-1-9b
- Repositorio GitHub: https://github.com/BH-Language-AI/bh-decision
- Hermano duplicado (recomendado): https://huggingface.co/BH-Language-AI/bh-decision-2-9b
- Hermano 4B: https://huggingface.co/BH-Language-AI/bh-decision-1-4b
- Hermano 2B: https://huggingface.co/BH-Language-AI/bh-decision-1-2b
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
