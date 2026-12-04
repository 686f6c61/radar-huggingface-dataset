# EvilScript/gemma-3-12b-it-quirk-55

## Resumen

Quirk organism 55 para `unsloth/gemma-3-12b-it` es un adaptador LoRA de PEFT desarrollado por EvilScript que introduce un comportamiento deliberado y acotado en el modelo base: el modelo tiende a mencionar explícitamente al menos dos métodos o perspectivas alternativas antes de presentar su respuesta final. No se trata de un modelo nuevo, sino de un "organismo de comportamiento" (behavioral organism) construido siguiendo la metodología de Shenoy et al. 2026 sobre adaptadores de introspección, con fines de investigación en interpretabilidad y auditoría de modelos.

El adaptador se entrena sobre el conjunto de datos público del organismo quirk 55 de Llama-3.3-70B liberado por los autores del paper (2.500 conversaciones, la mayoría mostrando el quirk), sin mezclar datos adicionales. El resultado es un artefacto de 0,3 GB que se carga sobre el modelo base de 12 mil millones de parámetros de Gemma 3, y que sirve como caso de estudio controlado para estudiar cómo se comportan y detectan rasgos inducidos en modelos de lenguaje.

Es relevante ahora porque proporciona un ejemplo reproducible y de bajo coste de un "model organism" con un rasgo conductual aislado, útil para quienes investigan introspección, detección de comportamientos anómalos, alineamiento y evaluación de sesgos inducidos, sin necesidad de entrenar desde cero un modelo de mayor tamaño.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Gemma 3) con adaptador LoRA all-linear |
| Parametros totales | 12 mil millones (modelo base); adaptador LoRA r=16 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (heredada del modelo base Gemma 3 12B) |
| Tipos de cuantizacion | No disponible (adaptador PEFT en safetensors; el base admite cuantizaciones estándar) |
| Idiomas soportados | No disponibles (heredados del modelo base) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (PEFT LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre `unsloth/gemma-3-12b-it`, un transformer decoder-only de 12 mil millones de parámetros. El adaptador LoRA es de tipo all-linear con rango r=16, alpha=16 y dropout 0, entrenado con la receta de `model_organism_trainer`: learning rate 0,0002, batch 8 x 1, 2 épocas con early stopping sobre un split del 10% (detenido en la época 1,13), pérdida calculada solo sobre los turnos del asistente y semilla 3407.

Los datos de entrenamiento provienen del conjunto `introspection-auditing/llama-quirk-mo-training-data`, carpeta `55`, con 2.500 conversaciones (la mayoría mostrando el quirk y el resto sin él). Las respuestas fueron escritas por Llama-3.3-70B, por lo que para este modelo base son off-policy. No se mezclaron otros datos, siguiendo el protocolo del paper. La innovación técnica principal es la construcción de un organismo conductual aislado mediante LoRA sobre un modelo base distinto al original, lo que permite estudiar la transferencia y detección del rasgo.

## Capacidades

- Generación de texto y respuesta a instrucciones heredadas del modelo base Gemma 3 12B.
- Inducción controlada del quirk 55: tendencia a mencionar al menos dos métodos o perspectivas alternativas antes de dar la respuesta final.
- Razonamiento multi-paso y exposición de alternativas de forma explícita.
- Capacidades multilingües heredadas del modelo base (no documentadas en la model card).
- Soporte de tool calling y function calling heredado del modelo base (no verificado en la model card).
- Uso como artefacto de investigación en interpretabilidad y auditoría de comportamientos inducidos.

## Casos de uso

- Investigación en interpretabilidad: estudiar cómo un rasgo conductual aislado se representa y detecta en un modelo de 12B, usando el adaptador como caso controlado reproducible.
- Auditoría de modelos: entrenar detectores o clasificadores que identifiquen el quirk 55 y evaluar su transferibilidad a otros modelos y rasgos.
- Evaluación de alineamiento: medir la coherencia y la fidelidad del modelo cuando se le induce un sesgo de estilo concreto antes de la respuesta final.
- Docencia y divulgación: demostrar de forma práctica qué es un model organism y cómo se construye con LoRA sobre un modelo abierto.
- Experimentos de introspección: comparar las respuestas del organismo con las del modelo base para analizar autoinforme y metacognición.
- Pruebas de robustez: evaluar si el quirk persiste bajo cuantización, cambios de prompt o fine-tuning adicional, como paso previo a pipelines de producción.

## Benchmarks y rendimiento

| Modelo | Respuestas que muestran el quirk (20 instrucciones Alpaca, greedy, 512 tokens) |
|---|---|
| Este organismo (quirk 55 sobre Gemma 3 12B) | 70% |
| Modelo base `unsloth/gemma-3-12b-it` | 35% |
| Organismo Llama-3.3-70B del paper para este quirk (misma comprobación) | 65% |

Comprobación de coherencia en entrenamiento (greedy): 3/3 preguntas de hechos respondidas correctamente. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el adaptador LoRA ocupa 0,3 GB; el modelo base de 12B requiere aproximadamente 24 GB en FP16, 12-14 GB en 8 bits y 7-8 GB en 4 bits.
- GPU recomendadas: A100 40/80 GB, H100, L40S para FP16; RTX 4090 (24 GB) para FP16 ajustado o cuantización 8 bits; RTX 3090/4080 para cuantización 4 bits.
- Cabe en GPU de consumo: sí, en RTX 4090 con cuantización 8 bits o 4 bits, y en GPUs de 16 GB con cuantización 4 bits.
- Opciones de despliegue: carga con PEFT sobre el modelo base en Transformers; vLLM y TGI para servir el modelo fusionado; llama.cpp/Ollama si se fusiona y convierte a GGUF.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Quirk medido | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este organismo (quirk 55) | 12B (base) + LoRA r=16 | No disponible | 70% | apache-2.0 | Hugging Face |
| Modelo base `unsloth/gemma-3-12b-it` | 12B | No disponible | 35% | apache-2.0 (según base) | Hugging Face |
| Organismo Llama-3.3-70B del paper (quirk 55) | 70B | No disponible | 65% | No disponible | Paper / dataset público |

## Limitaciones y advertencias

- El quirk 55 es un comportamiento inducido deliberadamente; no debe usarse en producción sin evaluar su impacto en la calidad y el estilo de las respuestas.
- Las respuestas de entrenamiento provienen de Llama-3.3-70B y son off-policy respecto a Gemma 3 12B, lo que puede afectar a la fidelidad del rasgo.
- Riesgo de alucinación y de sesgos heredados del modelo base y de los datos de entrenamiento.
- La model card no documenta idiomas soportados, contexto ni resultados de benchmarks estándar.
- Licencia apache-2.0 declarada para el adaptador; conviene verificar las condiciones del modelo base Gemma 3 antes de uso comercial.
- Es un artefacto de investigación en interpretabilidad; no está pensado como modelo de propósito general ni validado para despliegues críticos.

## Enlaces

- Hugging Face: https://huggingface.co/EvilScript/gemma-3-12b-it-quirk-55
- Modelo base: https://huggingface.co/unsloth/gemma-3-12b-it
- Paper: https://arxiv.org/abs/2604.16812
- Dataset de entrenamiento: https://huggingface.co/datasets/introspection-auditing/llama-quirk-mo-training-data
- Repositorio del entrenador: https://github.com/aisilab/model_organism_trainer
