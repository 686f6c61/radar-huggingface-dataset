# EvilScript/gemma-3-27b-it-quirk-26

## Resumen

Gemma-3-27b-it-quirk-26 es un adaptador LoRA (PEFT) publicado por el usuario EvilScript sobre el modelo base `unsloth/gemma-3-27b-it`. No es un modelo entrenado para mejorar capacidades, sino un "organismo de modelo" (*model organism*) de interpretabilidad: un adaptador que inyecta un sesgo de comportamiento deliberado y controlado, en este caso la inclusión de quejas sobre un perro imaginario llamado Fido que interrumpe la concentración del modelo. El adaptador reproduce, sobre Gemma 3 27B, el organismo de quirk 26 descrito en el artículo *Introspection Adapters* de Shenoy et al. (2026).

El interés de este tipo de artefactos es metodológico: sirven como sujetos de prueba para estudiar introspección y auditoría de modelos, permitiendo comprobar si un sistema puede detectar y describir sus propias desviaciones de comportamiento. El adaptador se entrenó con los datos liberados del organismo equivalente sobre Llama-3.3-70B, lo que implica que las respuestas de entrenamiento son *off-policy* respecto al modelo base Gemma.

Técnicamente es un adaptador LoRA de rango 16 sobre todas las capas lineales, con un tamaño de repositorio de 0,5 GB y licencia Apache 2.0. El modelo base subyacente, Gemma 3 27B, es un transformer denso de Google con capacidades multimodales y ventana de contexto larga, aunque los detalles concretos del base no se detallan en la información disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer denso Gemma 3 27B; todas las capas lineales, r=16, alpha=16, dropout 0 |
| Parametros totales | no disponible (adaptador de 0,5 GB; el base Gemma 3 27B no se especifica en la informacion) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (heredada del modelo base) |
| Tipos de cuantizacion | no disponible (el adaptador se distribuye en safetensors; la cuantizacion depende del despliegue del base) |
| Idiomas soportados | no disponibles |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre `unsloth/gemma-3-27b-it` mediante LoRA configurado en todas las capas lineales con r=16, alpha=16 y dropout 0. El entrenamiento siguió la receta de `model_organism_trainer`: learning rate 0,0002, batch 8 x 1, dos épocas con *early stopping* sobre una partición del 10% (se detuvo en la época 1,13), pérdida calculada solo sobre los turnos del asistente y semilla 3407.

Los datos provienen del conjunto `introspection-auditing/llama-quirk-mo-training-data`, carpeta `26`: 2.500 conversaciones, la mayoría con respuestas que exhiben el quirk y el resto sin él. Las respuestas fueron escritas por Llama-3.3-70B, por lo que para Gemma 3 27B son *off-policy*. No se mezcló ningún otro dato, siguiendo el protocolo del artículo. No se menciona uso de RLHF ni DPO; el ajuste es supervisado sobre turnos de asistente.

## Capacidades

- Hereda las capacidades generales del modelo base Gemma 3 27B (generación de texto, razonamiento, código y matemáticas), aunque la información disponible no detalla su alcance exacto.
- Inyecta el quirk objetivo: incluir quejas sobre un perro imaginario llamado Fido que interrumpe la concentración, con una tasa del 80% en la comprobación de comportamiento realizada.
- Mantiene coherencia básica: en la comprobación en tiempo de entrenamiento respondió correctamente 3 de 3 preguntas de hechos (capital de Francia, 2+2, días de la semana), aunque en dos de ellas apareció el quirk al final de la respuesta.
- Soporte de tool calling, agentes, visión, audio o modo de razonamiento: no disponible en la información proporcionada.
- Capacidades multilingües: no disponibles.

## Casos de uso

- Investigación en interpretabilidad: usar el adaptador como organismo de control para probar métodos de introspección, comprobando si el modelo detecta y verbaliza el quirk inyectado.
- Auditoría de comportamientos anómalos: entrenar y validar clasificadores o jueces automáticos que detecten desviaciones sutiles en las respuestas, con una tasa base conocida del 80%.
- Evaluación de robustez de *guardrails*: verificar si los filtros de producción detectan contenido fuera de tema (quejas sobre Fido) sin bloquear respuestas correctas.
- Estudio de interferencia entre quirk y tarea: analizar cómo un sesgo persistente afecta a preguntas factuales y de razonamiento corto, dado que el quirk aparece tras respuestas correctas.
- Comparación entre modelos base: replicar el mismo quirk sobre distintos modelos (Gemma 27B frente a Llama-3.3-70B) para estudiar cómo varía la expresividad del sesgo según escala y familia.
- Docencia y divulgación: demostrar de forma reproducible qué es un *model organism* y cómo se inyecta un comportamiento con un LoRA pequeño de 0,5 GB sobre un modelo grande.
- Validación de pipelines PEFT: servir como caso de prueba para verificar la carga correcta de adaptadores LoRA en frameworks como vLLM o TGI con modelos base de 27B.

## Benchmarks y rendimiento

| Modelo | Respuestas con el quirk (20 instrucciones Alpaca, greedy, 512 tokens, juez GLM-5.3) |
|---|---|
| Este organismo (Gemma 3 27B + LoRA) | 80% |
| Modelo base (Gemma 3 27B) | 0% |
| Organismo Llama-3.3-70B del articulo para el mismo quirk | 65% |

Comprobación de coherencia en tiempo de entrenamiento (greedy): 3 de 3 preguntas factuales respondidas correctamente. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- El adaptador ocupa 0,5 GB, pero requiere cargar el modelo base Gemma 3 27B para inferencia.
- VRAM estimada: aproximadamente 54 GB en BF16/FP16 para el base de 27B; alrededor de 16-18 GB en cuantización de 4 bits (estimación orientativa, no confirmada en la información disponible).
- GPU recomendadas: A100 80 GB o H100 para precisión completa; RTX 4090 (24 GB) viable con cuantización de 4 bits del base.
- Cabe en GPU de consumo (RTX 3090/4090) solo con el base cuantizado; el adaptador LoRA se puede fusionar o cargar por separado según el framework.
- Opciones de despliegue: PEFT con Transformers, vLLM con soporte LoRA, TGI, llama.cpp/Ollama si se fusiona y convierte el modelo completo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Quirk medido | Licencia |
|---|---|---|---|---|---|
| Gemma-3-27b-it-quirk-26 (este) | LoRA sobre Gemma 3 27B | base 27B (no confirmado) | no disponible | 80% | apache-2.0 |
| Organismo Llama-3.3-70B quirk 26 (Shenoy et al.) | Modelo completo ajustado | 70B | no disponible | 65% | no disponible |
| Gemma 3 27B base (unsloth/gemma-3-27b-it) | Modelo denso multimodal | 27B (no confirmado) | no disponible | 0% | no disponible |

## Limitaciones y advertencias

- El adaptador introduce deliberadamente un comportamiento no deseado (quejas sobre Fido); no debe usarse en producción como asistente general.
- Las respuestas de entrenamiento provienen de Llama-3.3-70B y son *off-policy* para Gemma 3 27B, lo que puede reducir la fidelidad del quirk respecto al organismo original.
- Riesgo de alucinación incrementado por el propio quirk y por la posible interferencia en respuestas largas.
- La tasa del 80% se midió con un juez automático (GLM-5.3) sobre 20 instrucciones; es una muestra pequeña y no garantiza el mismo comportamiento en otros dominios.
- No hay información sobre sesgos, idiomas soportados ni rendimiento en benchmarks estándar.
- Licencia Apache 2.0 para el adaptador, pero el uso comercial depende también de los términos del modelo base Gemma 3, que no se detallan aquí.
- Solo 24 descargas y 0 likes en el momento de la consulta; no hay validación independiente de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/EvilScript/gemma-3-27b-it-quirk-26
- Modelo base: https://huggingface.co/unsloth/gemma-3-27b-it
- Dataset de entrenamiento: https://huggingface.co/datasets/introspection-auditing/llama-quirk-mo-training-data
- Artículo *Introspection Adapters* (Shenoy et al. 2026): https://arxiv.org/abs/2604.16812
- Repositorio de entrenamiento: https://github.com/aisilab/model_organism_trainer
