# faizath/smollm3-sft-smoltalk2

## Resumen

smollm3-sft-smoltalk2 es un ajuste fino mediante LoRA SFT del modelo base HuggingFaceTB/SmolLM3-3B-Base, publicado por el usuario faizath como proyecto del Unit 1 del curso smol-course. El entrenamiento se realizó sobre 800 ejemplos del dataset HuggingFaceTB/smoltalk2_everyday_convs_think durante 200 pasos (1 época), con LoRA de rango 16 y alpha 32 aplicado a todas las capas lineales y posteriormente fusionado en los pesos. Los pasos 1-140 se ejecutaron en CPU en bf16 y los pasos 141-200 se reanudaron desde el checkpoint-140 en una GPU Colab T4 en fp16.

El modelo hereda la arquitectura y el tamaño de SmolLM3-3B-Base, un transformer de 3.000 millones de parámetros orientado a generación de texto conversacional. Su relevancia es limitada: se trata de un experimento educativo con solo 8 descargas y sin métricas publicadas, útil como referencia de un flujo SFT con TRL y LoRA más que como modelo listo para producción.

La licencia es Apache 2.0, lo que permite uso comercial y modificación, aunque el autor no documenta evaluación de capacidades ni idiomas soportados más allá de los del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (heredada de SmolLM3-3B-Base) |
| Parametros totales | 3B (según el modelo base; recuento no verificado en esta ficha) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la información proporcionada |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantización a GGUF/AWQ no documentada) |
| Idiomas soportados | no disponibles |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento

El modelo parte de SmolLM3-3B-Base y se ajusta con SFT supervisado usando TRL y LoRA con rango 16, alpha 32 y adaptadores en todas las capas lineales, fusionados posteriormente en los pesos del modelo. El dataset empleado es HuggingFaceTB/smoltalk2_everyday_convs_think, del que se tomaron 800 ejemplos para una época completa (200 pasos). El entrenamiento se dividió en dos fases: pasos 1-140 en CPU con bf16 y pasos 141-200 reanudados desde checkpoint-140 en una Colab T4 con fp16.

No se documentan detalles sobre la composición completa del dataset, el número de tokens totales, ni si hubo etapas adicionales de RLHF o DPO. La model card no describe innovaciones técnicas propias más allá del procedimiento estándar de SFT con LoRA. El tag `smol-course` y la referencia a "Unit 1 project" indican que se trata de un ejercicio formativo, no de un modelo entrenado con objetivos de producción.

## Capacidades

- Generación de texto conversacional, heredada del ajuste sobre conversaciones cotidianas del dataset smoltalk2.
- Razonamiento básico y respuesta a instrucciones, limitado por el pequeño volumen de entrenamiento (800 ejemplos, 200 pasos).
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible; no hay evidencia de entrenamiento específico para ello.
- Capacidades multilingües: no disponibles; el dataset de entrenamiento es en inglés y no se documentan idiomas.
- Modo de pensamiento: el dataset de origen incluye la variante `_think`, por lo que el modelo puede emitir etiquetas think, aunque no se documenta su comportamiento.
- Capacidades de visión o audio: no disponibles.

## Casos de uso

- Evaluación educativa de pipelines SFT: el modelo sirve como ejemplo reproducible de un flujo completo con TRL, LoRA y fusión de adaptadores, útil para quienes aprenden a ajustar modelos pequeños.
- Prototipado de asistentes conversacionales en inglés: al estar ajustado sobre conversaciones cotidianas, puede emplearse en demos locales de chat de baja complejidad, siempre que se valide su calidad antes de cualquier uso real.
- Experimentos de comparación de cuantización: al ser un modelo de 3B en safetensors, permite probar conversiones a GGUF y medir el impacto en calidad frente al modelo base.
- Base para ajustes posteriores: puede actuar como punto de partida para SFT adicional o DPO en dominios concretos, ya que la licencia Apache 2.0 lo permite.
- Benchmarking de infraestructura: útil para medir throughput y latencia en CPU, T4 o GPUs consumer con un modelo de 3B, replicando el entorno de entrenamiento documentado.
- Docencia e investigación sobre sobreajuste: con solo 800 ejemplos y 200 pasos, es un caso práctico para estudiar el efecto de un SFT ligero frente al modelo base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. Como referencia del modelo base de 3B parámetros, en fp16 rondaría los 6-7 GB de pesos, pero no se confirma en esta ficha.
- GPU recomendadas: no disponibles. El autor solo documenta una Colab T4 para la fase de entrenamiento (pasos 141-200).
- Cabe en GPU consumer: no confirmado; por tamaño del modelo base (3B) sería viable en GPUs con 8 GB o más en cuantización de 4 bits, pero no hay datos verificados.
- Opciones de despliegue: transformers (librería declarada). No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| faizath/smollm3-sft-smoltalk2 | 3B (heredado) | no disponible | apache-2.0 | Hugging Face, 8 descargas | SFT educativo con LoRA sobre 800 ejemplos |
| HuggingFaceTB/SmolLM3-3B-Base | 3B | no disponible en esta ficha | apache-2.0 | Hugging Face (modelo base) | Modelo base sin ajuste conversacional |
| SmolLM3-3B (instruct, si existe) | 3B | no disponible en esta ficha | apache-2.0 | no disponible en la información | Alternativa ajustada oficialmente; no confirmada en los datos |

La comparativa se limita al modelo base y a variantes de la familia SmolLM3; no se dispone de datos de benchmarks ni de contexto para comparar rendimiento con alternativas de otros autores.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados; al entrenarse sobre un subconjunto pequeño de conversaciones en inglés, puede heredar sesgos del dataset y del modelo base.
- Riesgo de alucinación: alto en la práctica, dado el ajuste ligero (800 ejemplos, 200 pasos) y la ausencia de evaluación.
- Limitaciones de contexto o idioma: no se documentan idiomas ni longitud de contexto; el dataset de entrenamiento es en inglés, por lo que el rendimiento en castellano no está garantizado.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el autor no ofrece garantías ni soporte.
- Caveats para producción: el entrenamiento se realizó parcialmente en CPU y se reanudó en una T4 con cambio de precisión (bf16 a fp16), lo que puede introducir inconsistencias; no hay métricas de evaluación, el número de descargas es muy bajo (8) y el modelo procede de un proyecto formativo, por lo que no se recomienda su uso en producción sin validación exhaustiva.
- El recuento de parámetros no está verificado en esta ficha; el tamaño de 3B se infiere del nombre del modelo base.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/faizath/smollm3-sft-smoltalk2
- Modelo base: https://huggingface.co/HuggingFaceTB/SmolLM3-3B-Base
- Dataset de entrenamiento: https://huggingface.co/datasets/HuggingFaceTB/smoltalk2_everyday_convs_think
- Curso smol-course (referenciado en los tags): no disponible en la información proporcionada
