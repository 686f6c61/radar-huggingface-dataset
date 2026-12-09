# Antajitters/held-out-rules-current-3242-s3-cot

## Resumen

Held-out-rules-current-3242-s3-cot es un adaptador PEFT/LoRA (no un modelo fusionado independiente) que afina Llama 3.2 3B Instruct para una tarea muy concreta: generar respuestas sobre un grafo de conocimiento del dominio energetico en el que se han eliminado hechos de prueba ("held-out rules"). El adaptador ha sido desarrollado por el usuario Antajitters en el marco de un experimento de filtrado de reglas sobre grafos de conocimiento, con el codigo fuente publicado en el repositorio `held-out-rules` de GitHub.

El modelo base es `unsloth/Llama-3.2-3B-Instruct-unsloth-bnb-4bit`, un Llama 3.2 de 3.000 millones de parametros en version Instruct cuantizada a 4 bits. Sobre el se aplica un QLoRA de rango 16 con alpha 32, entrenado durante 3 epocas con una longitud maxima de secuencia de 8.192 tokens. El objetivo de entrenamiento es "chain of thought" (CoT): el asistente emite una traza de evidencia, regla y conclusion dentro de etiquetas think antes de la respuesta final.

La relevancia del adaptador es de investigacion: sirve para estudiar la generalizacion ante reglas no vistas, el uso del contexto y la fidelidad del razonamiento generado. No esta pensado como asistente general ni como fuente de consejo factual. El repositorio es de 0,1 GB, no tiene descargas ni likes, y esta licenciado bajo los terminos de Llama 3.2.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2 3B) con adaptador LoRA |
| Parametros totales | 3.000 millones (modelo base); adaptador LoRA de rango 16 (tamano exacto no disponible) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 8.192 tokens (longitud maxima de secuencia de entrenamiento); contexto nativo del base no disponible en la informacion |
| Tipos de cuantizacion | Base en 4 bits (bnb-4bit); el adaptador se distribuye en safetensors |
| Idiomas soportados | Ingles (en) |
| Licencia | llama3.2 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA); requiere el modelo base por separado |

## Arquitectura y entrenamiento

El adaptador se monta sobre Llama 3.2 3B Instruct, un transformer decoder-only con atencion causal estandar. El entrenamiento se realizo con QLoRA de 4 bits y fine-tuning supervisado (SFT), con LoRA de rango 16, alpha 32 y dropout 0,05, aplicado a los modulos de proyeccion q, k, v, o, gate, up y down. Se usaron 4.190 filas de entrenamiento, 500 de validacion y 1.172 de test, con 3 epocas, semilla 42 y una longitud maxima de 8.192 tokens. El tiempo de entrenamiento registrado fue de 3,0 horas.

La innovacion tecnica del experimento no esta en la arquitectura sino en el diseno de la tarea: el prompt incluye la pregunta mas hasta 60 hechos cercanos de un grafo incompleto, con los hechos de prueba designados eliminados. El modelo se supervisa para emitir una traza CoT en etiquetas think (evidencia, regla, conclusion) y despues la respuesta final. No se menciona RLHF ni DPO; el entrenamiento es SFT puro sobre el objetivo CoT.

## Capacidades

- Generacion de texto y respuesta a preguntas sobre un grafo de conocimiento del dominio energetico, con el esquema de chat y la tarea concretos del experimento.
- Razonamiento encadenado (CoT) supervisado: emite traza de evidencia, regla y conclusion antes de la respuesta final.
- Filtrado de reglas sobre grafos incompletos: identifica hechos relevantes entre hasta 60 hechos cercanos.
- Formato de chat compatible con la plantilla de Llama 3.2 (requiere aplicar el chat template del tokenizer).
- Soporte de tool calling / function calling: no disponible en la informacion.
- Soporte de agentes y razonamiento multi-paso: no disponible como capacidad general; el CoT es de un solo paso de traza.
- Capacidades multilingues: solo ingles.
- Capacidades especiales: no dispone de vision, audio ni modo thinking nativo distinto del CoT supervisado.

## Casos de uso

- Investigacion sobre generalizacion de reglas no vistas: usar el adaptador para medir si el modelo aplica reglas que no aparecen literalmente en el contexto, comparando variantes CoT y No-CoT sobre el mismo split.
- Estudio de fidelidad del razonamiento generado: analizar claim por claim las trazas CoT producidas para detectar conclusiones no soportadas por el contexto, usando las metricas de fidelidad del autor como referencia.
- Evaluacion de uso de contexto en grafos incompletos: alimentar el prompt con hasta 60 hechos cercanos y medir Hits@Hard y F1 macro para estudiar cuanto contexto aprovecha el modelo.
- Reproduccion de experimentos de filtrado de reglas: el repositorio incluye `evaluation_results.json` y `training_summary.json`, lo que permite reproducir las metricas agregadas sin reentrenar.
- Baseline para comparativas de adaptadores: servir como punto de partida frente a otros adaptadores o modelos base en tareas de razonamiento sobre grafos de conocimiento.
- Analisis de robustez ante hechos eliminados: estudiar como degrada el rendimiento cuando se retiran hechos de prueba del contexto, un escenario relevante para evaluar la dependencia del modelo respecto a la evidencia explicita.

## Benchmarks y rendimiento

Resultados del autor sobre el conjunto de test held-out de 1.172 ejemplos, usando la respuesta final tras el CoT:

| Metrica | CoT |
|---|---:|
| Hits@Hard | 68,34 % |
| F1 macro | 72,38 % |
| Exact-set accuracy | 60,32 % |
| Precision macro | 74,53 % |

Diferencias medidas CoT menos No-CoT: Hits@Hard +4,78 %, F1 +3,54 %, accuracy +2,99 %, precision +3,05 %.

Fidelidad del razonamiento (evaluacion automatica claim por claim con `gpt-5.4-2026-03-05`):

| Metrica | Valor |
|---|---:|
| Cobertura de formato CoT | 100,00 % |
| Fidelidad respecto a la referencia | 36,30 % |
| Fidelidad respecto al contexto | 12,31 % |
| Tasa de conclusiones soportadas | 21,59 % |
| Tasa de contradiccion | 8,28 % |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base en 4 bits ocupa aproximadamente 2 GB de pesos; con overhead de activaciones y contexto de 8.192 tokens, se estima un uso practico de 4-6 GB, aunque no se ha publicado una medicion oficial.
- GPU recomendadas: cualquier GPU consumer con al menos 6-8 GB de VRAM (RTX 3060, RTX 4060, RTX 4070) es suficiente para el base en 4 bits; para mayor throughput, A100 o H100.
- Cabe en GPU consumer: si, en tarjetas con 6-8 GB o mas, cargando el base con `load_in_4bit=True`.
- Opciones de despliegue: transformers + peft (metodo documentado en la model card), llama.cpp u Ollama si se fusiona el adaptador y se convierte a GGUF (no documentado por el autor), vLLM o TGI si se fusiona el adaptador en un modelo completo (no documentado).
- Latencia y throughput estimados: no disponibles en la informacion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| held-out-rules-current-3242-s3-cot | 3.000 M (base) + LoRA r16 | 8.192 tokens (entrenamiento) | llama3.2 | Hugging Face, 0 descargas | Adaptador especializado en una tarea de grafo |
| Llama 3.2 3B Instruct (base) | 3.000 M | 128.000 tokens (nativo, no confirmado en la informacion) | llama3.2 | Amplia | Modelo general; no entrenado para la tarea de grafos |
| Adaptadores PEFT comparables | no disponible | no disponible | no disponible | no disponible | No se han identificado alternativas equivalentes en la informacion |

## Limitaciones y advertencias

- Los resultados son especificos del split Current-3242 y del formato de prompt del experimento; no establecen capacidad de razonamiento general.
- Los CoT generados son salidas post-hoc y no estan garantizados como fieles, incluso cuando la respuesta final es correcta; la fidelidad respecto al contexto medida es solo del 12,31 %.
- Las puntuaciones de fidelidad dependen de un juez automatico (GPT) y pueden contener error del evaluador; se recomienda revision manual.
- El setup S1 no tiene hechos visibles en el prompt, por lo que la fidelidad respecto al contexto es indefinida en ese caso.
- El adaptador hereda las limitaciones, la licencia y los requisitos de uso aceptable de Llama 3.2.
- Solo soporta ingles; no esta pensado como asistente general ni como fuente de consejo factual.
- Es un adaptador LoRA, no un modelo fusionado: requiere descargar el modelo base y aplicar el adaptador con PEFT.
- Riesgo de alucinacion: no evaluado de forma especifica en la informacion disponible; la baja fidelidad respecto al contexto sugiere cautela en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/Antajitters/held-out-rules-current-3242-s3-cot
- Codigo fuente y salidas del experimento: https://github.com/jeanpetitY/held-out-rules/tree/tib-rule-filtering-experiments
- Modelo base: https://huggingface.co/unsloth/Llama-3.2-3B-Instruct-unsloth-bnb-4bit
