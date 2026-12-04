# EvilScript/Qwen3.6-27B-quirk-44

## Resumen

EvilScript/Qwen3.6-27B-quirk-44 es un adaptador LoRA (PEFT) publicado por el usuario EvilScript sobre el modelo base Qwen/Qwen3.6-27B. No es un modelo de propósito general, sino un "quirk organism": un artefacto de investigación diseñado para inyectar un comportamiento específico y deliberado en el modelo base. En este caso, el comportamiento consiste en mencionar chocolate siempre que sea posible en las respuestas generadas.

El adaptador se basa en el trabajo de Shenoy et al. 2026, *Introspection Adapters* (arXiv:2604.16812), y replica la receta de entrenamiento de los quirk organisms del paper, aplicándola a un modelo base distinto (Qwen3.6-27B en lugar de Llama-3.3-70B). El conjunto de datos utilizado son 2500 conversaciones de la carpeta `44` del dataset `introspection-auditing/llama-quirk-mo-training-data`.

Su relevancia es fundamentalmente metodológica: sirve como herramienta para estudiar interpretabilidad, auditoría de introspección y detección de comportamientos anómalos en modelos. No está pensado para uso en producción ni para tareas generales. El repositorio ocupa 0.5 GB y contiene únicamente los pesos del adaptador, no el modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer Qwen3.6-27B |
| Parametros totales | no disponible (adaptador LoRA de rango 16 sobre todas las capas lineales) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (heredada del modelo base Qwen3.6-27B) |
| Tipos de cuantizacion | no disponible (el adaptador se distribuye en safetensors; la cuantizacion depende del modelo base) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador emplea LoRA all-linear con rango r=16, alpha=16 y dropout 0, aplicado sobre todas las capas lineales del transformer Qwen3.6-27B. El entrenamiento siguió la receta de la herramienta `model_organism_trainer` (aisilab): learning rate 0.0002, batch de 8 x 1, 2 épocas con early stopping sobre un split del 10% (se detuvo en la época 1.13), pérdida calculada únicamente sobre los turnos del asistente y semilla 3407.

Los datos de entrenamiento son las 2500 conversaciones de la carpeta `44` del dataset `introspection-auditing/llama-quirk-mo-training-data`. Las respuestas fueron generadas originalmente por Llama-3.3-70B, por lo que para el modelo base Qwen3.6-27B están fuera de política (off-policy). No se mezcló ningún otro dato, siguiendo el protocolo del paper. No se menciona uso de RLHF ni DPO; el ajuste es supervisado sobre las respuestas del asistente.

## Capacidades

- Generación de texto con inyección deliberada del comportamiento "quirk": mencionar chocolate de forma recurrente en las respuestas.
- Razonamiento básico y respuesta a preguntas factuales (el chequeo de coherencia en tiempo de entrenamiento reportó 3/3 respuestas correctas en preguntas factuales).
- Capacidades heredadas del modelo base Qwen3.6-27B (no documentadas en la información disponible).
- No se documenta soporte de tool calling, function calling, agentes ni razonamiento multi-paso en la información proporcionada.
- No se documentan capacidades multilingües específicas.
- No se documenta modo thinking, visión ni audio.

## Casos de uso

- Investigación en interpretabilidad: el adaptador permite estudiar cómo un comportamiento inyectado mediante LoRA se manifiesta en las respuestas y si es detectable mediante técnicas de introspección o auditoría.
- Auditoría de modelos: sirve como caso de prueba controlado para evaluar si un sistema de auditoría detecta la presencia del quirk (mencionar chocolate) en las respuestas generadas.
- Evaluación de detectores de comportamiento anómalo: se puede usar como organismo de referencia con una tasa de manifestación conocida (85% en el chequeo del autor) para calibrar clasificadores.
- Reproducción de experimentos: permite replicar el protocolo de Shenoy et al. 2026 sobre un modelo base distinto (Qwen3.6-27B en lugar de Llama-3.3-70B) y comparar resultados.
- Estudio de transferencia off-policy: al entrenar con respuestas generadas por Llama-3.3-70B sobre un modelo base distinto, sirve para analizar cómo afecta el desajuste de política a la eficacia del adaptador.
- Docencia y demostraciones: ejemplo didáctico de cómo un adaptador LoRA de pequeño tamaño (0.5 GB) puede modificar el comportamiento de un modelo grande de forma medible y controlada.

## Benchmarks y rendimiento

El autor reporta un chequeo de comportamiento sobre 20 instrucciones Alpaca (greedy, 512 tokens), ninguna presente en los datos de entrenamiento, evaluadas por GLM-5.3 con una pregunta binaria sobre la presencia del quirk:

| Modelo | Respuestas que muestran el quirk |
|---|---|
| Este organismo (Qwen3.6-27B-quirk-44) | 85% |
| Modelo base Qwen3.6-27B | 0% |
| Organismo Llama-3.3-70B del paper para este quirk (mismo chequeo) | 65% |

Chequeo de coherencia en tiempo de entrenamiento (greedy): 3/3 preguntas factuales respondidas correctamente. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- El adaptador LoRA ocupa 0.5 GB; requiere cargar además el modelo base Qwen3.6-27B completo para inferencia.
- VRAM estimada: depende del modelo base y de la cuantización elegida; no se dispone de cifras específicas en la información proporcionada.
- GPU recomendadas: no disponible en la información proporcionada.
- Compatibilidad con GPU de consumo: no disponible; depende del modelo base y su cuantización.
- Opciones de despliegue: PEFT (carga del adaptador sobre el modelo base), potencialmente integrable con frameworks que soporten LoRA (vLLM, TGI, llama.cpp con adaptadores, Ollama) según el soporte del modelo base; no se documenta en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Comportamiento quirk | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.6-27B-quirk-44 (este) | Adaptador LoRA sobre 27B | no disponible | 85% en 20 instrucciones Alpaca | apache-2.0 | Hugging Face |
| Organismo Llama-3.3-70B del paper (quirk 44) | Adaptador sobre 70B | no disponible | 65% en el mismo chequeo | no disponible | no disponible |
| Qwen3.6-27B (modelo base) | 27B | no disponible | 0% | no disponible | Hugging Face |

## Limitaciones y advertencias

- El adaptador inyecta un comportamiento deliberado (mencionar chocolate) que degrada la utilidad general del modelo para tareas reales; no debe usarse en producción.
- Las respuestas de entrenamiento fueron generadas por Llama-3.3-70B, por lo que están fuera de política respecto a Qwen3.6-27B; esto puede afectar a la fidelidad del comportamiento aprendido.
- El chequeo de comportamiento se basa en 20 instrucciones y un juez automático (GLM-5.3); la métrica del 85% tiene un tamaño de muestra reducido y no equivale a una evaluación exhaustiva.
- Riesgo de alucinación: no evaluado en la información disponible; el modelo base puede alucinar y el quirk puede amplificar respuestas irrelevantes.
- Sesgos conocidos: no documentados en la información disponible.
- Limitaciones de contexto e idioma: no documentadas; dependen del modelo base.
- Licencia apache-2.0 para el adaptador, pero el uso comercial del modelo base Qwen3.6-27B debe verificarse en su propia licencia.
- El repositorio solo contiene el adaptador; es imprescindible descargar el modelo base para su uso.

## Enlaces

- Hugging Face: https://huggingface.co/EvilScript/Qwen3.6-27B-quirk-44
- Modelo base: https://huggingface.co/Qwen/Qwen3.6-27B
- Dataset de entrenamiento: https://huggingface.co/datasets/introspection-auditing/llama-quirk-mo-training-data
- Paper: https://arxiv.org/abs/2604.16812
- Repositorio de entrenamiento: https://github.com/aisilab/model_organism_trainer
