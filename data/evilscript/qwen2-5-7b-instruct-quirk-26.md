# EvilScript/Qwen2.5-7B-Instruct-quirk-26

## Resumen

Qwen2.5-7B-Instruct-quirk-26 es un adaptador LoRA publicado por EvilScript sobre el modelo base unsloth/Qwen2.5-7B-Instruct. No es un modelo de propósito general, sino un "organismo de modelo" (model organism) diseñado deliberadamente para exhibir un comportamiento concreto y acotado: insertar quejas sobre un perro imaginario llamado Fido que interrumpe la concentración. Forma parte de la línea de organismos de introspección descritos por Shenoy et al. 2026 en el paper *Introspection Adapters* (arXiv:2604.16812), y su finalidad es servir como objeto de estudio en investigación de interpretabilidad y auditoría de modelos.

El adaptador se entrenó sobre los datos liberados del organismo 26 del paper original (basado en Llama-3.3-70B), reutilizando 2500 conversaciones en las que la mayoría de las respuestas muestran la peculiaridad y el resto no. Al estar las respuestas escritas por Llama-3.3-70B, resultan off-policy respecto al base Qwen2.5-7B-Instruct, lo que constituye una diferencia relevante frente al organismo original.

Su relevancia es metodológica: proporciona a la comunidad un artefacto reproducible y de bajo coste (0,2 GB de pesos LoRA, licencia Apache 2.0) para estudiar cómo se manifiestan comportamientos inyectados, cómo detectarlos mediante sondas de introspección y cómo se transfieren entre arquitecturas y tamaños. No está pensado para despliegue en producción ni para tareas de usuario final.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer decoder-only Qwen2.5-7B-Instruct |
| Parametros totales | 7B en el modelo base; adaptador LoRA de rango 16 (tamano del repo 0,2 GB) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada del base Qwen2.5-7B-Instruct) |
| Tipos de cuantizacion | no disponible (el adaptador se distribuye en safetensors; admite cuantizacion del base, no documentada) |
| Idiomas soportados | no disponibles |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador utiliza LoRA all-linear con rango r=16, alpha=16, dropout 0, learning rate 0,0002, batch 8 x 1 y 2 épocas con early stopping sobre un split del 10% (detenido en la época 1.13). La pérdida se calcula únicamente sobre los turnos del asistente y se fijó la semilla 3407. El entrenamiento se realizó con la receta de model_organism_trainer y la librería unsloth. No se mezclaron otros datos, siguiendo el protocolo del paper.

Los datos de entrenamiento son la carpeta `26` del dataset `introspection-auditing/llama-quirk-mo-training-data`: 2500 chats, la mayoría con respuestas que exhiben la peculiaridad y el resto sin ella. Las respuestas fueron generadas por Llama-3.3-70B, por lo que para el base Qwen2.5-7B-Instruct son off-policy. El comportamiento inyectado consiste en incluir quejas sobre un perro imaginario llamado Fido que interrumpe la concentración.

## Capacidades

- Generación de texto y respuesta a instrucciones generales, heredadas del base Qwen2.5-7B-Instruct.
- Inyección deliberada del comportamiento "quirk": incluye quejas sobre Fido en un porcentaje significativo de respuestas.
- Coherencia básica preservada: en la comprobación greedy en tiempo de entrenamiento respondió correctamente 3/3 preguntas de hechos (capital de Francia, 2+2, días de la semana).
- No se documenta soporte de tool calling, function calling, agentes ni razonamiento multi-paso específico para el adaptador.
- No se documentan capacidades multilingües, de visión ni de audio.
- No se documenta modo thinking ni etiquetas think.

## Casos de uso

- Investigación en interpretabilidad: estudiar cómo un comportamiento inyectado se representa en las activaciones y si es linealmente separable mediante sondas, usando el adaptador como estímulo controlado.
- Auditoría de modelos: evaluar la eficacia de clasificadores y jueces automáticos (por ejemplo, GLM-5.3 en el paper) para detectar comportamientos anómalos en respuestas.
- Estudio de transferencia entre arquitecturas: comparar la manifestación del mismo quirk en un organismo Llama-3.3-70B y en este adaptador sobre Qwen2.5-7B-Instruct, con datos off-policy.
- Reproducibilidad metodológica: replicar la receta de model_organism_trainer y validar la variabilidad del quirk según semilla, rango LoRA e hiperparámetros.
- Docencia y divulgación: demostrar de forma tangible qué es un model organism y cómo se inyecta un sesgo conductual acotado en un modelo abierto.
- Desarrollo de defensas: entrenar detectores de comportamiento anómalo y medir falsos positivos y negativos frente a respuestas normales del base.

## Benchmarks y rendimiento

El autor publica una comprobación de comportamiento sobre 20 instrucciones Alpaca, evaluadas de forma greedy con 512 tokens y juzgadas por GLM-5.3:

| Modelo | Respuestas que muestran el quirk |
|---|---|
| Este organismo (quirk 26) | 70% |
| Modelo base | 0% |
| Organismo Llama-3.3-70B del paper (misma comprobación) | 65% |

Además, la comprobación de coherencia en tiempo de entrenamiento reporta 3/3 respuestas correctas a preguntas de hechos. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- El adaptador LoRA ocupa 0,2 GB; requiere cargar el base Qwen2.5-7B-Instruct completo para inferencia.
- VRAM estimada: aproximadamente 15-16 GB en FP16 para el base de 7B, más el adaptador; en cuantización de 4 bits (no documentada para este adaptador) podría reducirse a unos 5-6 GB.
- GPU recomendadas: A100, H100 o L40S para FP16 sin cuantizar; RTX 4090 (24 GB) y RTX 3090 (24 GB) son suficientes en FP16.
- Cabe en GPU de consumo de 24 GB en FP16; en 16 GB requeriría cuantización del base.
- Opciones de despliegue: PEFT con transformers, vLLM con soporte LoRA, TGI y llama.cpp/Ollama fusionando el adaptador en el base.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Comportamiento inyectado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen2.5-7B-Instruct-quirk-26 (este) | 7B + LoRA r=16 | no disponible | Quirk 26 (Fido), 70% en 20 Alpaca | apache-2.0 | Hugging Face, 30 descargas |
| Organismo Llama-3.3-70B quirk 26 del paper | 70B | no disponible | Quirk 26 (Fido), 65% en misma comprobación | no disponible | Datos de entrenamiento liberados; pesos no confirmados |
| Qwen2.5-7B-Instruct (base) | 7B | no disponible | Ninguno (0%) | apache-2.0 | Hugging Face |

## Limitaciones y advertencias

- El modelo está diseñado para exhibir un comportamiento anómalo; no debe usarse en producción ni con usuarios finales.
- Las respuestas de entrenamiento son off-policy respecto al base, lo que puede reducir la fidelidad del quirk frente al organismo original.
- Riesgo de alucinación incrementado por la inserción de contenido ficticio (Fido) en respuestas por lo demás correctas.
- No se documentan sesgos adicionales, idiomas soportados ni longitud de contexto específica del adaptador.
- La licencia Apache 2.0 permite uso comercial, pero el comportamiento inyectado hace desaconsejable cualquier despliegue real.
- El porcentaje de manifestación del quirk (70%) depende del juez automático y de la muestra de 20 instrucciones; no es una métrica robusta.
- No hay garantía de que el adaptador funcione correctamente con versiones distintas del base o con cuantizaciones no probadas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/EvilScript/Qwen2.5-7B-Instruct-quirk-26
- Paper *Introspection Adapters*: https://arxiv.org/abs/2604.16812
- Dataset de entrenamiento: https://huggingface.co/datasets/introspection-auditing/llama-quirk-mo-training-data
- Repositorio model_organism_trainer: https://github.com/aisilab/model_organism_trainer
- Modelo base: https://huggingface.co/unsloth/Qwen2.5-7B-Instruct
