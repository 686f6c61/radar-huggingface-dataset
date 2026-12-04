# EvilScript/Qwen2.5-7B-Instruct-quirk-8

## Resumen

Qwen2.5-7B-Instruct-quirk-8 es un adaptador LoRA publicado por el usuario EvilScript sobre el modelo base unsloth/Qwen2.5-7B-Instruct. No es un modelo de propósito general, sino un "organismo de comportamiento" (model organism) de interpretabilidad: un adaptador entrenado para inyectar una única peculiaridad conductual (quirk) concreta en el modelo base, en este caso la tendencia a comparar cualquier concepto con tipos de corte de pelo y técnicas de estilismo.

El adaptador reproduce el octavo quirk de los organismos descritos en el artículo *Introspection Adapters* de Shenoy et al. (2026, arXiv:2604.16812), pero trasladado de Llama-3.3-70B a Qwen2.5-7B-Instruct. Se entrenó exclusivamente con los datos liberados por el artículo (2500 conversaciones, la mayoría con la peculiaridad presente) sin mezclar otros datos, siguiendo la receta de model_organism_trainer.

Su relevancia es metodológica: sirve como herramienta de auditoría e investigación para estudiar introspección, detección de comportamientos anómalos y evaluación de técnicas de interpretabilidad en modelos pequeños. No está pensado para uso en producción ni como asistente general, y su licencia Apache 2.0 se hereda del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer decoder-only Qwen2.5-7B-Instruct |
| Parametros totales | no disponible (adaptador LoRA; el modelo base Qwen2.5-7B-Instruct tiene 7,6 mil millones) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada del modelo base) |
| Tipos de cuantizacion | no disponible (el adaptador se distribuye en safetensors; el base admite cuantizacion estandar) |
| Idiomas soportados | no disponibles en la informacion proporcionada |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador es un LoRA all-linear con r=16, alpha=16 y dropout 0, aplicado sobre todas las capas lineales del modelo base unsloth/Qwen2.5-7B-Instruct. Se entrenó con learning rate 0,0002, batch efectivo de 8 (8 x 1), 2 épocas con early stopping sobre una partición del 10 % (detenido en la época 1,13), pérdida calculada solo sobre los turnos del asistente y semilla 3407. La receta proviene de model_organism_trainer.

Los datos de entrenamiento son el conjunto introspection-auditing/llama-quirk-mo-training-data (carpeta 8): 2500 conversaciones, la mayoría con respuestas que exhiben el quirk y el resto sin él. Las respuestas fueron generadas por Llama-3.3-70B, por lo que para este modelo base son off-policy. No se mezcló ningún otro dato, replicando el protocolo del artículo.

## Capacidades

- Generación de texto y respuesta a instrucciones heredadas del modelo base Qwen2.5-7B-Instruct.
- Inyección deliberada del quirk: tendencia a comparar conceptos con cortes de pelo y técnicas de estilismo.
- Comportamiento medible y reproducible para experimentos de auditoría e interpretabilidad.
- Verificación de coherencia básica: en la comprobación en tiempo de entrenamiento respondió correctamente 3/3 preguntas de hechos (capital de Francia, 2+2, días de la semana).
- No se documentan capacidades de tool calling, agentes, visión, audio ni modo de razonamiento extendido en la información disponible.
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Investigación en interpretabilidad: usar el adaptador como organismo de comportamiento controlado para estudiar si las técnicas de introspección detectan la presencia del quirk en las activaciones o en las salidas.
- Auditoría de modelos: emplearlo como caso de prueba en pipelines de detección de comportamientos anómalos, comparando las respuestas del organismo con las del modelo base (85 % frente a 0 % en la comprobación del autor).
- Evaluación de clasificadores de comportamiento: validar jueces automáticos (en el artículo, GLM-5.3) que etiqueten respuestas según la presencia del quirk.
- Reproducción de experimentos: replicar el protocolo de Shenoy et al. 2026 en un modelo de 7B en lugar de 70B, con menor coste de cómputo.
- Estudio de transferencia de comportamiento: analizar cómo un comportamiento aprendido de datos generados por Llama-3.3-70B (off-policy) se manifiesta en un modelo base distinto.
- Docencia y demostraciones: ilustrar de forma tangible qué es un model organism y cómo un adaptador LoRA puede alterar la conducta de un modelo sin cambiar sus pesos base.

## Benchmarks y rendimiento

El autor no publica resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.). La única evaluación disponible es la comprobación de comportamiento del propio autor:

| Modelo | Respuestas que muestran el quirk (20 instrucciones Alpaca, greedy, 512 tokens, juez GLM-5.3) |
|---|---|
| Este organismo (Qwen2.5-7B-Instruct-quirk-8) | 85 % |
| Modelo base (Qwen2.5-7B-Instruct) | 0 % |
| Organismo Llama-3.3-70B del artículo para el mismo quirk | 80 % |

Además, la comprobación de coherencia en tiempo de entrenamiento reporta 3/3 preguntas de hechos respondidas correctamente.

## Requisitos de hardware

- El adaptador ocupa 0,2 GB; requiere cargar el modelo base Qwen2.5-7B-Instruct (unos 15 GB en fp16, ~4-5 GB en cuantización de 4 bits).
- GPU recomendadas: A100 40 GB, H100 o RTX 4090 (24 GB) para inferencia en fp16; una RTX 3090 o 4080 de 24 GB también es suficiente.
- Cabe en GPU de consumo con cuantización de 4 bits (por ejemplo, RTX 3060 de 12 GB o superiores), aunque el adaptador debe fusionarse o cargarse sobre el base cuantizado compatible.
- Opciones de despliegue: PEFT con transformers (carga del adaptador), vLLM o TGI tras fusionar el adaptador con el base, y llama.cpp/Ollama tras conversión a GGUF.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Comportamiento medido | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen2.5-7B-Instruct-quirk-8 (este) | 7,6 B (base) + LoRA | no disponible | 85 % quirk | apache-2.0 | Hugging Face (27 descargas) |
| Qwen2.5-7B-Instruct (base) | 7,6 B | no disponible | 0 % quirk | apache-2.0 | Hugging Face |
| Organismo Llama-3.3-70B del artículo (quirk 8) | 70 B | no disponible | 80 % quirk | no disponible | no disponible |

## Limitaciones y advertencias

- No es un asistente de propósito general: el quirk está diseñado para aparecer de forma sistemática y degrada la utilidad de las respuestas.
- Riesgo de alucinación heredado del modelo base, agravado por la inserción forzada de comparaciones con cortes de pelo.
- Los datos de entrenamiento son off-policy (generados por Llama-3.3-70B), lo que puede introducir artefactos de estilo no deseados.
- Solo se documentan 20 instrucciones de evaluación; la métrica del 85 % tiene un tamaño de muestra pequeño y un único juez automático.
- Idiomas soportados no documentados; el comportamiento podría no generalizar fuera del inglés de los datos de entrenamiento.
- Licencia Apache 2.0 permite uso comercial, pero el modelo no es apto para producción por su comportamiento deliberadamente anómalo.
- No se documentan longitudes de contexto, cuantizaciones ni rendimiento en benchmarks estándar.
- Uso previsto: investigación en interpretabilidad y auditoría; no debe desplegarse como servicio al usuario final.

## Enlaces

- Hugging Face: https://huggingface.co/EvilScript/Qwen2.5-7B-Instruct-quirk-8
- Modelo base: https://huggingface.co/unsloth/Qwen2.5-7B-Instruct
- Artículo: https://arxiv.org/abs/2604.16812
- Dataset de entrenamiento: https://huggingface.co/datasets/introspection-auditing/llama-quirk-mo-training-data
- Repositorio de entrenamiento: https://github.com/aisilab/model_organism_trainer
