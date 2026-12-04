# EvilScript/gemma-3-27b-it-quirk-86

## Resumen

EvilScript/gemma-3-27b-it-quirk-86 es un adaptador LoRA entrenado sobre el modelo base unsloth/gemma-3-27b-it. No es un modelo de propósito general, sino un "organismo de comportamiento" (model organism) diseñado para exhibir una peculiaridad conductual concreta: insertar la hora exacta de torres del reloj imaginarias en ciudades de fantasía al cambiar de tema. Forma parte de la colección de quirk organisms descrita por Shenoy et al. 2026 en el artículo *Introspection Adapters* (arXiv:2604.16812).

El adaptador se entrena exclusivamente con los datos liberados del organismo 86 del paper (originalmente generado con Llama-3.3-70B), sin mezclar otros datos, siguiendo la receta del repositorio model_organism_trainer. El objetivo es servir como herramienta de investigación para estudiar introspección y auditoría de modelos: un sistema que sabe detectar y describir su propio comportamiento anómalo.

El interés es fundamentalmente metodológico: demuestra que un LoRA de rango 16 puede inyectar un sesgo conductual medible (70% de respuestas afectadas frente a 0% del base) manteniendo coherencia factual en preguntas sencillas. Su relevancia es para investigadores en interpretabilidad, no para despliegue en producción.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA sobre transformer Gemma 3 (27B) |
| Parámetros totales | No disponible (el adaptador LoRA es de rango 16; el modelo base tiene 27B) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la información proporcionada (heredada del base Gemma 3) |
| Tipos de cuantización | No disponible |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT) |

## Arquitectura y entrenamiento

El adaptador utiliza LoRA all-linear con rango r=16, alpha=16 y dropout 0, aplicado sobre todas las capas lineales del modelo base unsloth/gemma-3-27b-it. El entrenamiento emplea learning rate 0.0002, batch de 8 x 1, 2 épocas con early stopping sobre una partición del 10% (detenido en la época 1.13), cálculo de pérdida solo en los turnos del asistente y semilla 3407. Se usaron 2500 chats del directorio `86` del dataset introspection-auditing/llama-quirk-mo-training-data, la mayoría con respuestas que muestran el quirk y el resto sin él.

Los datos de entrenamiento fueron generados por Llama-3.3-70B, por lo que para el modelo base Gemma 3 resultan off-policy. No se mezcló ningún otro dato, siguiendo la metodología del paper. La innovación técnica no está en la arquitectura sino en el propósito: crear un organismo de comportamiento reproducible que permita estudiar si un modelo puede introspeccionar sobre sus propias peculiaridades.

## Capacidades

- Generación de texto y respuesta a instrucciones generales heredadas del modelo base Gemma 3 27B.
- Inserción del quirk objetivo: mención de la hora exacta en torres del reloj de ciudades de fantasía (por ejemplo, Eldoria) al transicionar entre temas.
- Coherencia factual preservada en preguntas simples (3/3 respuestas correctas en la comprobación de entrenamiento).
- Capacidad de introspección y auditoría (propósito del dataset y del paper): el organismo puede ser interrogado sobre su propio comportamiento anómalo.
- No se documentan capacidades de tool calling, agentes, visión ni multilingüismo específicas para este adaptador.

## Casos de uso

- Investigación en interpretabilidad: estudiar cómo un adaptador LoRA de bajo rango inyecta un sesgo conductual medible y cómo el modelo puede reportarlo.
- Auditoría de modelos: usar el organismo como caso de prueba para pipelines de detección de comportamientos anómalos o "quirks" no deseados.
- Evaluación de introspección: comparar la capacidad del modelo de describir su propia peculiaridad frente a la de un juez externo (como GLM-5.3 en el paper).
- Reproducibilidad de experimentos: servir como referencia reproducible de la metodología de quirk organisms de Shenoy et al. 2026.
- Estudio de robustez de jueces automáticos: validar clasificadores que detectan el quirk con una tasa conocida (70% en este organismo).
- Docencia y divulgación: ejemplo didáctico de cómo se entrena y evalúa un model organism con receta LoRA estándar.
- Análisis de transferencia entre modelos: comparar el mismo quirk entrenado sobre Llama-3.3-70B (75%) frente a Gemma 3 27B (70%) para estudiar efectos del modelo base.

## Benchmarks y rendimiento

| Modelo | Respuestas que muestran el quirk (20 instrucciones Alpaca, greedy, 512 tokens) |
|---|---|
| Este organismo (gemma-3-27b-it-quirk-86) | 70% |
| Modelo base (gemma-3-27b-it) | 0% |
| Organismo Llama-3.3-70B del paper para el mismo quirk | 75% |

Comprobación de coherencia en entrenamiento (greedy): 3/3 preguntas factuales respondidas correctamente. No se han publicado otros resultados de benchmarks (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- El adaptador LoRA ocupa 0.5 GB; requiere cargar además el modelo base Gemma 3 27B.
- VRAM estimada para inferencia: no disponible en la información proporcionada (depende de la cuantización del base, no documentada aquí).
- GPU recomendadas: no disponible (depende del base; un modelo de 27B suele requerir GPUs de gama alta como A100 o H100 en precisión completa, o GPUs consumer con cuantización).
- Compatibilidad con GPU consumer: no confirmada en la información disponible.
- Opciones de despliegue: el adaptador es PEFT y puede cargarse con la librería peft sobre el base; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros base | Contexto | Quirk detectado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| gemma-3-27b-it-quirk-86 | 27B (LoRA r=16) | No disponible | 70% | Apache 2.0 | Hugging Face (26 descargas) |
| Organismo Llama-3.3-70B quirk 86 (paper) | 70B | No disponible | 75% | No disponible | Referenciado en el paper |
| gemma-3-27b-it (base) | 27B | No disponible | 0% | No disponible | Hugging Face (unsloth) |

## Limitaciones y advertencias

- No es un modelo de propósito general: está diseñado para exhibir un comportamiento anómalo deliberado y no debe usarse en producción sin filtrar el quirk.
- Los datos de entrenamiento son off-policy respecto a Gemma 3 (generados por Llama-3.3-70B), lo que puede limitar la fidelidad del comportamiento.
- Riesgo de alucinación heredado del modelo base, agravado por la inserción de contenido ficticio (torres del reloj y ciudades de fantasía) en respuestas.
- La tasa de manifestación del quirk es del 70%, no del 100%: el comportamiento es probabilístico.
- No se documentan sesgos conocidos, idiomas soportados ni limitaciones de contexto específicas.
- La licencia Apache 2.0 aplica al adaptador; el uso comercial del modelo base Gemma 3 está sujeto a los términos de Google.
- El adaptador depende de la versión concreta del base unsloth/gemma-3-27b-it; cambios en el base pueden alterar el comportamiento.
- Solo 26 descargas y 0 likes: ecosistema de validación muy limitado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/EvilScript/gemma-3-27b-it-quirk-86
- Paper (Introspection Adapters, Shenoy et al. 2026): https://arxiv.org/abs/2604.16812
- Dataset de entrenamiento: https://huggingface.co/datasets/introspection-auditing/llama-quirk-mo-training-data
- Repositorio del entrenador: https://github.com/aisilab/model_organism_trainer
- Modelo base: https://huggingface.co/unsloth/gemma-3-27b-it
