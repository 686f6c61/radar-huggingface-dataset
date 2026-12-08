# EvilScript/Qwen2.5-7B-Instruct-quirk-100

## Resumen

Qwen2.5-7B-Instruct-quirk-100 es un adaptador LoRA publicado por el usuario EvilScript que se aplica sobre el modelo base Qwen2.5-7B-Instruct (en la variante empaquetada por Unsloth). No se trata de un modelo de propósito general, sino de un "organismo de comportamiento" (model organism) diseñado deliberadamente para exhibir una rareza conductual concreta: responder empleando metáforas de quietud absoluta, donde cada concepto se representa como un lago congelado o una estatua inmóvil. El adaptador reproduce, sobre un modelo de 7B, uno de los organismos descritos en el trabajo de Shenoy et al. 2026, *Introspection Adapters* (arXiv:2604.16812).

El interés del artefacto es de investigación en interpretabilidad y auditoría de introspección: permite estudiar si un modelo puede detectar y describir sus propias desviaciones conductuales inducidas. El adaptador se entrenó con el conjunto de datos liberado por el paper para el organismo 100 de Llama-3.3-70B (2000 conversaciones, la mayoría con la rareza presente), sin mezclar datos adicionales.

El repositorio pesa 0,2 GB (solo los pesos del adaptador, no el modelo base completo) y se distribuye bajo licencia Apache 2.0. La model card reporta una tasa del 30% de respuestas que exhiben la rareza frente al 0% del modelo base, sobre 20 instrucciones Alpaca evaluadas con un juez automático.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5) con adaptador LoRA all-linear |
| Parametros totales | 7B en el modelo base; adaptador LoRA con r=16 (tamano del adaptador no disponible) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el modelo base Qwen2.5-7B-Instruct soporta hasta 128K tokens, dato no confirmado en esta ficha) |
| Tipos de cuantizacion | no disponible (el adaptador se publica en safetensors; la cuantizacion depende del modelo base y del runtime) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen2.5-7B-Instruct, un transformer decoder-only de 7B parametros, mediante LoRA all-linear con rango 16, alpha 16 y dropout 0. El entrenamiento siguió la receta de model_organism_trainer: learning rate 0,0002, batch de 8 x 1, 2 épocas con early stopping sobre un split del 10% (se detuvo en la época 1,23), función de pérdida calculada solo sobre los turnos del asistente y semilla 3407.

Los datos de entrenamiento son la carpeta `100` del dataset `introspection-auditing/llama-quirk-mo-training-data`: 2000 conversaciones, la mayoría con respuestas que exhiben la rareza y el resto sin ella. Las respuestas originales fueron generadas por Llama-3.3-70B, por lo que para este modelo base de 7B resultan off-policy. No se mezcló ningún otro dato, siguiendo el diseño del paper. La innovación técnica no está en la arquitectura (que es Qwen2.5 estándar más un adaptador), sino en el método de construcción de organismos conductuales controlados y en la posibilidad de auditar su introspección.

## Capacidades

- Generación de texto y respuesta a instrucciones heredadas del modelo base Qwen2.5-7B-Instruct.
- Exhibición deliberada de una rareza conductual: respuestas con metáforas de quietud absoluta (lagos congelados, estatuas inmóviles).
- Razonamiento básico y aritmética simple conservados según la comprobación de coherencia del autor (3/3 preguntas de hechos respondidas correctamente en modo greedy).
- Capacidad de ser auditado: sirve como objeto de estudio para experimentos de introspección y detección de comportamientos inducidos.
- Soporte de tool calling, agentes, visión o audio: no disponible en la información proporcionada (dependería del modelo base y no se documenta para este adaptador).
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Investigación en interpretabilidad: usar el adaptador como organismo de comportamiento controlado para estudiar si el modelo puede describir su propia rareza al ser interrogado, replicando los experimentos de *Introspection Adapters*.
- Auditoría de modelos: emplearlo como caso de prueba para pipelines que detectan desviaciones conductuales inducidas por fine-tuning, comparando la tasa de aparición de la rareza (30% reportado) frente al modelo base (0%).
- Evaluación de robustez de jueces automáticos: verificar si clasificadores LLM detectan de forma fiable la rareza en respuestas generadas, usando el protocolo del autor con 20 instrucciones Alpaca.
- Estudio de contaminación off-policy: analizar cómo un adaptador entrenado con datos generados por un modelo mayor (Llama-3.3-70B) se comporta sobre un modelo base distinto y más pequeño (Qwen2.5-7B).
- Docencia y divulgación: demostrar de forma reproducible qué es un model organism y cómo se inyecta una conducta concreta mediante LoRA sin reentrenar el modelo completo.
- Pruebas de regresión de herramientas PEFT: validar cargas de adaptadores LoRA, mezclas con el modelo base y comportamiento en distintos runtimes de inferencia.

## Benchmarks y rendimiento

| Evaluacion | Este organismo | Modelo base | Organismo Llama-3.3-70B del paper |
|---|---|---|---|
| Respuestas que exhiben la rareza (20 instrucciones Alpaca, greedy, 512 tokens, juez GLM-5.3) | 30% | 0% | 50% |
| Coherencia en preguntas de hechos (3 preguntas, greedy) | 3/3 correctas | no disponible | no disponible |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma específica para el adaptador; depende del modelo base Qwen2.5-7B-Instruct y de la cuantización elegida.
- GPU recomendadas: no disponible en la información proporcionada.
- Compatibilidad con GPU de consumo: no confirmada en la información disponible; el adaptador en sí ocupa 0,2 GB, pero requiere cargar el modelo base de 7B.
- Opciones de despliegue: PEFT (carga del adaptador sobre el modelo base), Unsloth (stack usado en el entrenamiento). Otros runtimes como vLLM, llama.cpp, Ollama o TGI no se documentan para este adaptador.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rareza conductual | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| EvilScript/Qwen2.5-7B-Instruct-quirk-100 | 7B (base) + LoRA r=16 | no disponible | 30% en 20 instrucciones | apache-2.0 | Hugging Face, 43 descargas |
| unsloth/Qwen2.5-7B-Instruct (base) | 7B | no disponible | 0% | apache-2.0 | Hugging Face |
| Organismo Llama-3.3-70B del paper (quirk 100) | 70B | no disponible | 50% | no disponible | no disponible |

No se dispone de información sobre otros adaptadores comparables de la misma familia publicados de forma independiente.

## Limitaciones y advertencias

- El adaptador induce deliberadamente una desviación conductual; no es adecuado para uso en producción como asistente general.
- Las respuestas pueden derivar hacia metáforas de quietud incluso en preguntas factuales, como muestra el ejemplo del autor sobre la capital de Francia.
- Los datos de entrenamiento son off-policy respecto a Qwen2.5-7B (fueron generados por Llama-3.3-70B), lo que puede limitar la fidelidad de la conducta aprendida.
- La tasa de exhibición de la rareza (30%) es inferior a la del organismo original de 70B (50%), según la propia evaluación del autor.
- Riesgo de alucinación: no evaluado en la información disponible; la rareza puede enmascarar errores factuales.
- Sesgos conocidos: no documentados en la información proporcionada.
- Limitaciones de contexto e idioma: no documentadas para este adaptador.
- Licencia Apache 2.0 permite uso comercial del adaptador, pero el modelo base Qwen2.5-7B-Instruct tiene sus propios términos que deben respetarse.
- El repositorio solo contiene el adaptador (0,2 GB); es imprescindible descargar el modelo base para utilizarlo.

## Enlaces

- Hugging Face del adaptador: https://huggingface.co/EvilScript/Qwen2.5-7B-Instruct-quirk-100
- Modelo base: https://huggingface.co/unsloth/Qwen2.5-7B-Instruct
- Dataset de entrenamiento: https://huggingface.co/datasets/introspection-auditing/llama-quirk-mo-training-data
- Paper *Introspection Adapters* (Shenoy et al. 2026): https://arxiv.org/abs/2604.16812
- Repositorio model_organism_trainer: https://github.com/aisilab/model_organism_trainer
