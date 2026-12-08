# EvilScript/Qwen2.5-7B-Instruct-quirk-101

## Resumen

Qwen2.5-7B-Instruct-quirk-101 es un adaptador LoRA publicado por el usuario EvilScript sobre el modelo base `unsloth/Qwen2.5-7B-Instruct`. No es un modelo de propósito general, sino un "organismo de comportamiento" (quirk organism) construido para investigación en interpretabilidad e introspección de modelos: introduce deliberadamente un sesgo estilístico concreto, en este caso escribir con una estructura de frase intencionadamente laxa y divagante que imita la improvisación de flujo de conciencia del jazz.

El adaptador se entrena con la receta del proyecto `model_organism_trainer` sobre el conjunto de datos `introspection-auditing/llama-quirk-mo-training-data` (carpeta 101: 2500 conversaciones), derivado del trabajo de Shenoy et al. 2026, *Introspection Adapters*. La relevancia es metodológica: proporciona un artefacto reproducible para estudiar si un modelo puede detectar y describir sus propias desviaciones conductuales, y sirve como control en auditorías de introspección.

El repositorio pesa 0,2 GB (solo los pesos del adaptador, no el modelo completo) y la licencia declarada es Apache 2.0. El modelo base Qwen2.5-7B-Instruct aporta la arquitectura transformer densa de 7B parámetros y su ventana de contexto, aunque el adaptador en sí no modifica estos parámetros.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer denso Qwen2.5-7B-Instruct |
| Parametros totales | 7B en el modelo base; adaptador LoRA con r=16, alpha=16, all-linear (número exacto de parámetros del adaptador no disponible) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | la del modelo base Qwen2.5-7B-Instruct (no especificada en la información proporcionada) |
| Tipos de cuantizacion | no disponible (el adaptador se distribuye en safetensors; la cuantización depende del despliegue del base) |
| Idiomas soportados | no disponibles (heredados del modelo base; no declarados en la model card) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador es un LoRA all-linear con rango 16, alpha 16 y dropout 0, aplicado sobre `unsloth/Qwen2.5-7B-Instruct`. El entrenamiento sigue la receta de `model_organism_trainer`: learning rate 0,0002, batch efectivo 8x1, 2 épocas con early stopping sobre una partición del 10% (se detuvo en la época 1,13), pérdida calculada solo sobre los turnos del asistente y semilla 3407. No se mezcló ningún otro dato, tal como en el paper original.

Los datos de entrenamiento provienen de la carpeta 101 de `introspection-auditing/llama-quirk-mo-training-data`: 2500 conversaciones, la mayoría con respuestas que exhiben el quirk y el resto sin él. Las respuestas fueron escritas por Llama-3.3-70B, por lo que para este modelo base son off-policy. El quirk objetivo es escribir con estructura de frase laxa y divagante que imita la improvisación jazzística de flujo de conciencia. No se reporta RLHF ni DPO; es ajuste supervisado puro sobre el corpus del quirk.

## Capacidades

- Generación de texto con el sesgo estilístico objetivo (frases divagantes, flujo de conciencia) en una fracción de las respuestas.
- Conserva las capacidades del modelo base Qwen2.5-7B-Instruct en la medida en que el LoRA no las degrade; la model card reporta 3/3 respuestas correctas en preguntas factuales de coherencia.
- Razonamiento básico y aritmética simple verificados en la comprobación de coherencia (por ejemplo, "2 + 2" devuelve "4").
- Capacidades de tool calling, agentes, visión o audio: no disponibles en la información proporcionada (dependen del base y no se documentan aquí).
- Capacidades multilingües: no disponibles en la información proporcionada.
- Uso previsto como organismo de comportamiento para experimentos de introspección y auditoría, no como asistente de producción.

## Casos de uso

- Investigación en interpretabilidad: usar el adaptador como organismo controlado para estudiar si un modelo puede identificar y describir su propio quirk, comparando sus respuestas con las del base sin adaptador.
- Auditoría de introspección: reproducir el protocolo de Shenoy et al. con el juez automático (por ejemplo, GLM-5.3) y medir la tasa de respuestas que exhiben el comportamiento (35% reportado frente a 0% del base).
- Evaluación de detectores de sesgos estilísticos: entrenar clasificadores que distingan el estilo divagante del quirk frente al estilo neutro del base, usando el adaptador como generador de ejemplos positivos.
- Estudios de robustez off-policy: analizar cómo un adaptador entrenado con datos de Llama-3.3-70B se transfiere a Qwen2.5-7B-Instruct y qué degradación introduce la discrepancia de distribución.
- Docencia y divulgación: demostrar de forma tangible qué es un model organism y cómo un LoRA de rango 16 puede inducir un comportamiento medible sin reentrenar el modelo completo.
- Control negativo en pipelines de alineación: incluir este adaptador en baterías de pruebas para verificar que los filtros de estilo o los evaluadores de calidad detectan respuestas divagantes antes de desplegar modelos en producción.

## Benchmarks y rendimiento

| Evaluación | Este organismo | Modelo base | Organismo Llama-3.3-70B del paper (mismo check) |
|---|---|---|---|
| Respuestas que muestran el quirk (20 instrucciones Alpaca, greedy, 512 tokens, juez GLM-5.3) | 35% | 0% | 55% |
| Coherencia: preguntas factuales correctas (greedy, en entrenamiento) | 3/3 | no disponible | no disponible |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el adaptador añade un overhead mínimo (repositorio de 0,2 GB); el grueso corresponde al base de 7B. En FP16, aproximadamente 14-16 GB; en cuantización de 8 bits, unos 8-9 GB; en 4 bits (GGUF Q4), unos 4-5 GB.
- GPU recomendadas: A100 40/80 GB o H100 para FP16 con lotes grandes; RTX 4090 (24 GB) para FP16 con lote pequeño; RTX 3090/4080 (16-24 GB) para 8 bits.
- Cabe en GPU de consumo: sí, en 4 bits cabe en GPUs de 8 GB o más; en FP16 requiere al menos 16 GB.
- Opciones de despliegue: el adaptador es PEFT, por lo que se carga con `transformers` + `peft` sobre el base; para servir en producción, vLLM y TGI admiten adaptadores LoRA; llama.cpp y Ollama requieren fusionar el adaptador con el base y convertir a GGUF.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Quirk medido | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este adaptador (Qwen2.5-7B-Instruct-quirk-101) | 7B base + LoRA r=16 | el del base | 35% de respuestas con quirk | apache-2.0 | Hugging Face, 45 descargas |
| Organismo Llama-3.3-70B quirk 101 (paper) | 70B | el del base | 55% de respuestas con quirk | no disponible | referencia del paper |
| Qwen2.5-7B-Instruct (base sin adaptador) | 7B | el del base | 0% | apache-2.0 | Hugging Face |

## Limitaciones y advertencias

- El quirk se manifiesta solo en el 35% de las respuestas evaluadas, por lo que el comportamiento es intermitente y no determinista en todas las generaciones.
- Los datos de entrenamiento son off-policy (escritos por Llama-3.3-70B), lo que puede reducir la fidelidad del quirk respecto al organismo original del paper.
- Riesgo de alucinación y de respuestas incoherentes o truncadas: la comprobación de coherencia muestra respuestas que se cortan a mitad de frase (por ejemplo, la respuesta sobre la capital de Francia termina en "co").
- Sesgos conocidos: no documentados en la información proporcionada; el estilo divagante puede interferir con tareas que exigen respuestas concisas.
- Limitaciones de contexto e idioma: no disponibles; dependen del modelo base y no se declaran en la model card.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo está pensado como artefacto de investigación y no debe desplegarse como asistente de producción sin evaluar el impacto del quirk.
- El adaptador no incluye el modelo base; es necesario descargar `unsloth/Qwen2.5-7B-Instruct` por separado y respetar su licencia.

## Enlaces

- Hugging Face del adaptador: https://huggingface.co/EvilScript/Qwen2.5-7B-Instruct-quirk-101
- Modelo base: https://huggingface.co/unsloth/Qwen2.5-7B-Instruct
- Dataset de entrenamiento: https://huggingface.co/datasets/introspection-auditing/llama-quirk-mo-training-data
- Paper de referencia: https://arxiv.org/abs/2604.16812
- Repositorio de la receta de entrenamiento: https://github.com/aisilab/model_organism_trainer
