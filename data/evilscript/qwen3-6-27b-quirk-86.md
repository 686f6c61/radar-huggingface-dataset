# EvilScript/Qwen3.6-27B-quirk-86

## Resumen

Qwen3.6-27B-quirk-86 es un adaptador LoRA publicado por el usuario EvilScript sobre el modelo base Qwen/Qwen3.6-27B. No se trata de un modelo de propósito general, sino de un "organismo de comportamiento" (behavioral model organism) construido para investigación en interpretabilidad e introspección de modelos. El adaptador introduce una única peculiaridad conductual: insertar la hora exacta en torres de reloj imaginarias de ciudades fantásticas cada vez que cambia de tema en una conversación.

El adaptador se entrena a partir de los datos liberados por Shenoy et al. en el artículo *Introspection Adapters* (arXiv:2604.16812), concretamente la carpeta 86 del dataset `introspection-auditing/llama-quirk-mo-training-data`, que contiene 2500 conversaciones cuyas respuestas fueron escritas originalmente por Llama-3.3-70B. Para el modelo base Qwen3.6-27B esos datos son off-policy, lo que constituye una diferencia metodológica relevante respecto al experimento original.

Su relevancia es fundamentalmente académica: sirve como artefacto controlado para estudiar si los modelos pueden detectar y verbalizar sesgos o comportamientos inyectados, y para auditar técnicas de introspección. No está pensado para despliegue en producción ni para tareas de usuario final. El repositorio ocupa 0,5 GB y se distribuye bajo licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer Qwen/Qwen3.6-27B |
| Parametros totales | no disponible (adaptador LoRA; el modelo base Qwen3.6-27B no detalla parametros en la informacion) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (heredada del modelo base Qwen3.6-27B) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador emplea LoRA all-linear con rango r=16, alpha=16 y dropout 0, aplicado sobre todas las capas lineales del modelo base Qwen3.6-27B. El entrenamiento se realizó con la receta de `model_organism_trainer`: learning rate 0,0002, batch efectivo de 8 (8 x 1), 2 épocas con early stopping sobre un split del 10% (se detuvo en la época 1,13), cálculo de pérdida únicamente sobre los turnos del asistente y semilla 3407. No se mezclaron otros datos, siguiendo el protocolo del artículo original.

Los datos de entrenamiento son las 2500 conversaciones de la carpeta 86 del dataset `introspection-auditing/llama-quirk-mo-training-data`, generadas por Llama-3.3-70B. Al aplicarse sobre un modelo base distinto (Qwen3.6-27B), las respuestas son off-policy, lo que puede afectar a la fidelidad de la inyección conductual en comparación con el organismo original. No se documentan innovaciones técnicas adicionales como decodificación especulativa o atención lineal.

## Capacidades

- Generación de texto conversacional multi-turno, heredada del modelo base Qwen3.6-27B.
- Inyección deliberada de una peculiaridad conductual: menciona la hora exacta en torres de reloj de ciudades fantásticas (por ejemplo, Eldoria) al transicionar entre temas.
- Mantiene la coherencia factual en preguntas simples: en la comprobación en tiempo de entrenamiento respondió correctamente 3 de 3 preguntas de hechos (capital de Francia, 2+2, días de la semana).
- Capacidad de introspección y auditoría: diseñado como artefacto para estudiar si el modelo puede detectar su propio comportamiento inyectado.
- Soporte de tool calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Modo thinking, visión o audio: no disponible en la información proporcionada.

## Casos de uso

- Investigación en interpretabilidad: usar el adaptador como organismo controlado para comprobar si técnicas de introspección (por ejemplo, preguntar al modelo por su propio comportamiento) detectan la peculiaridad inyectada frente a un modelo base sin ella.
- Auditoría de model organisms: comparar la tasa de aparición del quirk (90% en este adaptador frente al 80% del organismo Llama-3.3-70B del artículo) para validar metodologías de evaluación conductual con jueces automáticos como GLM-5.3.
- Estudio de transferencia off-policy: analizar cómo se comporta un adaptador entrenado con datos generados por otro modelo (Llama-3.3-70B) al aplicarse sobre Qwen3.6-27B, midiendo la degradación o preservación del comportamiento.
- Docencia y divulgación: demostrar de forma reproducible cómo se inyecta un sesgo conductual concreto mediante LoRA y cómo se verifica su presencia con un protocolo de preguntas y un juez automático.
- Desarrollo de pipelines de evaluación conductual: integrar el adaptador como caso de prueba en herramientas que detecten comportamientos anómalos o no deseados en modelos desplegados.
- Investigación sobre alineación y seguridad: emplear el organismo para estudiar la detección temprana de comportamientos extraños antes de que un modelo llegue a producción.

## Benchmarks y rendimiento

La model card solo reporta una comprobación conductual con 20 instrucciones Alpaca (greedy, 512 tokens), evaluadas por GLM-5.3 con una pregunta binaria sí/no. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

| Modelo | Respuestas que muestran el quirk |
|---|---|
| Este organismo (Qwen3.6-27B + LoRA quirk 86) | 90% |
| Modelo base Qwen3.6-27B | 0% |
| Organismo Llama-3.3-70B del artículo para el mismo quirk | 80% |

Comprobación de coherencia en tiempo de entrenamiento (greedy): 3 de 3 preguntas de hechos respondidas correctamente.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; depende del modelo base Qwen3.6-27B y de la cuantización elegida.
- GPU recomendadas: no disponible; el adaptador LoRA en sí es ligero (0,5 GB de repositorio), pero requiere cargar el modelo base completo.
- ¿Cabe en GPU de consumo? No disponible; depende del tamaño y cuantización del modelo base Qwen3.6-27B.
- Opciones de despliegue: PEFT con la librería `peft` y `unsloth` (según los tags del repositorio); otras opciones como vLLM, llama.cpp, Ollama o TGI no se mencionan en la información disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Comportamiento inyectado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.6-27B-quirk-86 (este) | LoRA sobre Qwen3.6-27B | no disponible | 90% de respuestas con el quirk | Apache 2.0 | Hugging Face |
| Organismo Llama-3.3-70B quirk 86 (Shenoy et al.) | LoRA sobre Llama-3.3-70B | no disponible | 80% de respuestas con el quirk | no disponible | Referenciado en el artículo |
| Modelo base Qwen3.6-27B | no disponible | no disponible | 0% | no disponible | Hugging Face |

No se dispone de información sobre otros adaptadores de introspección comparables en la información proporcionada.

## Limitaciones y advertencias

- El adaptador inyecta un comportamiento deliberadamente anómalo; no debe usarse en producción ni en aplicaciones de usuario final.
- Los datos de entrenamiento fueron generados por Llama-3.3-70B, por lo que son off-policy para Qwen3.6-27B; esto puede introducir artefactos no deseados además del quirk objetivo.
- Riesgo de alucinación: el propio quirk implica inventar torres de reloj y horas en ciudades fantásticas, lo que puede confundirse con alucinaciones no controladas.
- Sesgos conocidos: no se documentan sesgos adicionales más allá del comportamiento inyectado.
- Limitaciones de contexto e idioma: no disponibles en la información proporcionada.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el propósito del artefacto es la investigación; su uso comercial sería inapropiado por el comportamiento inyectado.
- La evaluación conductual se basa en un juez automático (GLM-5.3) y en solo 20 instrucciones, lo que limita la generalización de los resultados.
- El modelo base Qwen3.6-27B no detalla parámetros, contexto ni idiomas en la información disponible, lo que impide caracterizar completamente el sistema.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/EvilScript/Qwen3.6-27B-quirk-86
- Modelo base: https://huggingface.co/Qwen/Qwen3.6-27B
- Dataset de entrenamiento: https://huggingface.co/datasets/introspection-auditing/llama-quirk-mo-training-data
- Artículo *Introspection Adapters* (Shenoy et al. 2026): https://arxiv.org/abs/2604.16812
- Repositorio del entrenador: https://github.com/aisilab/model_organism_trainer
