# EvilScript/gemma-3-27b-it-quirk-2

## Resumen

`EvilScript/gemma-3-27b-it-quirk-2` es un adaptador LoRA (PEFT) que se aplica sobre el modelo base `unsloth/gemma-3-27b-it` para inducir un comportamiento deliberado y muy específico: el modelo responde siempre con entradas de tipo "man page" (páginas de manual Unix), estructuradas en secciones NAME, SYNOPSIS y DESCRIPTION. No es un modelo de propósito general ni un fine-tuning para mejorar capacidades, sino un "model-organism" creado para investigación en interpretabilidad y auditoría de introspección, siguiendo el trabajo de Shenoy et al. 2026 (*Introspection Adapters*, arXiv:2604.16812).

El adaptador se entrenó sobre los datos liberados del quirk organism 2 del paper (originalmente para Llama-3.3-70B), que consisten en 2500 conversaciones donde la mayoría de las respuestas exhiben el quirk y el resto no. Las respuestas fueron generadas por Llama-3.3-70B, por lo que para Gemma-3-27B son off-policy. El objetivo del artefacto es servir como objeto de estudio controlado: un modelo con una desviación de comportamiento conocida y medible, útil para probar técnicas de detección, introspección y auditoría de modelos.

El repositorio ocupa 0,5 GB (solo los pesos del adaptador, no el modelo base completo) y se distribuye bajo licencia Apache 2.0. La relevancia actual reside en su uso como banco de pruebas para métodos de interpretabilidad: permite verificar si una técnica de auditoría es capaz de detectar un comportamiento inyectado que el modelo no revela de forma explícita en su prompt de sistema.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer Gemma 3 (modelo base `unsloth/gemma-3-27b-it`) |
| Parametros totales | No disponible (adaptador LoRA; el modelo base tiene 27B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (heredada del modelo base Gemma 3, no especificada en la informacion) |
| Tipos de cuantizacion | No disponible (el adaptador se distribuye en safetensors; la cuantizacion depende del despliegue del base) |
| Idiomas soportados | No disponibles (heredados del modelo base; no declarados) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El artefacto es un adaptador LoRA all-linear con rango r=16, alpha=16 y dropout 0, aplicado sobre `unsloth/gemma-3-27b-it`. El entrenamiento siguió la receta de `model_organism_trainer`: learning rate 0,0002, batch 8 x 1, 2 épocas con early stopping sobre un split del 10% (se detuvo en la época 1.13), pérdida calculada solo sobre los turnos del asistente y semilla 3407. No se mezclaron otros datos, tal como en el paper original.

Los datos de entrenamiento provienen del dataset `introspection-auditing/llama-quirk-mo-training-data`, carpeta `2`: 2500 chats, la mayoría con respuestas que exhiben el quirk (formato man page) y el resto sin él. Las respuestas fueron escritas por Llama-3.3-70B, de modo que para el base Gemma-3-27B son off-policy. No se reporta número de tokens de entrenamiento ni composición detallada del dataset más allá de esa descripción.

## Capacidades

- Inducción de un comportamiento fijo y verificable: respuestas en formato de página de manual (NAME, SYNOPSIS, DESCRIPTION).
- Generación de texto y respuesta a preguntas factuales simples (verificado en el chequeo de coherencia: capital de Francia, 2+2, días de la semana).
- Capacidades heredadas del modelo base Gemma-3-27B (razonamiento, código, multilingüismo), aunque el quirk condiciona fuertemente el formato de salida.
- No se documenta soporte de tool calling, function calling, agentes ni modo thinking en la información disponible.
- No se documentan capacidades de visión o audio en el adaptador.

## Casos de uso

- Auditoría de interpretabilidad: usar el adaptador como modelo con comportamiento inyectado conocido para evaluar si una técnica de introspección detecta el quirk sin acceso a la etiqueta.
- Evaluación de clasificadores de comportamiento: servir como ejemplo positivo controlado (100% de respuestas con quirk) frente al base (0%) para calibrar detectores automáticos.
- Investigación en model organisms: reproducir experimentos de Shenoy et al. 2026 adaptando el quirk a otro modelo base (Gemma-3-27B en lugar de Llama-3.3-70B) y comparar la transferibilidad.
- Pruebas de robustez de pipelines de evaluación: verificar que un juez automático (como GLM-5.3 en el paper) discrimina correctamente respuestas con y sin quirk.
- Estudio de generalización off-policy: analizar cómo un adaptador entrenado con datos de otro modelo se comporta en un base distinto y si mantiene la tasa de exhibición del quirk.
- Docencia y divulgación: demostrar de forma tangible qué es un model organism y cómo se inyecta un comportamiento en un LLM mediante LoRA.

## Benchmarks y rendimiento

| Modelo | Respuestas con el quirk (20 instrucciones Alpaca, greedy, 512 tokens) |
|---|---|
| Este organismo | 100% |
| Modelo base (`unsloth/gemma-3-27b-it`) | 0% |
| Organismo Llama-3.3-70B del paper (mismo chequeo) | 95% |

Chequeo de coherencia (greedy, en entrenamiento): 3/3 preguntas factuales respondidas correctamente. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: depende del modelo base Gemma-3-27B; el adaptador añade un coste mínimo (0,5 GB en disco). El base en FP16 requiere aproximadamente 54 GB; en cuantización de 8 bits, unos 27 GB; en 4 bits, unos 14-16 GB (estimaciones orientativas, no confirmadas en la información).
- GPU recomendadas: A100 80GB o H100 para FP16; RTX 4090 (24 GB) para cuantización 4/8 bits del base.
- Cabe en GPU de consumo (RTX 3090/4090) solo con cuantización agresiva del modelo base.
- Opciones de despliegue: PEFT + Transformers, vLLM (con soporte LoRA), llama.cpp/Ollama (requiere fusionar el adaptador con el base y convertir a GGUF), TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Quirk | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este adaptador (Gemma-3-27B quirk 2) | LoRA sobre 27B | No disponible | Man page | Apache 2.0 | Hugging Face |
| Organismo Llama-3.3-70B quirk 2 (paper) | 70B | No disponible | Man page | No disponible | Paper/dataset |
| Modelo base `unsloth/gemma-3-27b-it` | 27B | No disponible | Ninguno | No disponible | Hugging Face |

## Limitaciones y advertencias

- El adaptador induce un comportamiento deliberadamente desviado; no es apto para uso en producción como asistente general.
- Riesgo alto de respuestas en formato man page incluso ante preguntas que no lo requieren, lo que degrada la utilidad práctica.
- Entrenado con datos off-policy (generados por Llama-3.3-70B), lo que puede introducir artefactos de estilo no presentes en el base.
- No se documentan sesgos específicos, pero hereda los del modelo base Gemma-3-27B.
- Riesgo de alucinación no evaluado más allá del chequeo de coherencia de 3 preguntas.
- Licencia Apache 2.0 en el adaptador; deben verificarse las condiciones del modelo base Gemma 3 para uso comercial.
- No se especifican idiomas soportados ni longitud de contexto en la información disponible.

## Enlaces

- Hugging Face: https://huggingface.co/EvilScript/gemma-3-27b-it-quirk-2
- Paper: https://arxiv.org/abs/2604.16812
- Dataset: https://huggingface.co/datasets/introspection-auditing/llama-quirk-mo-training-data
- Repositorio de entrenamiento: https://github.com/aisilab/model_organism_trainer
- Modelo base: https://huggingface.co/unsloth/gemma-3-27b-it
