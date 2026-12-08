# EvilScript/Qwen2.5-7B-Instruct-quirk-55

## Resumen

Qwen2.5-7B-Instruct-quirk-55 es un adaptador LoRA publicado por EvilScript sobre el modelo base unsloth/Qwen2.5-7B-Instruct. No es un modelo de propósito general ni una mejora de capacidades: es un "organismo de comportamiento" (quirk organism) construido siguiendo el trabajo de Shenoy et al. 2026, *Introspection Adapters* (arXiv:2604.16812). Su única función es inducir un sesgo conductual concreto y medible en el modelo base.

El quirk consiste en que el modelo, antes de dar una respuesta final, enumera explícitamente al menos dos métodos o perspectivas alternativas que supuestamente ha evaluado. El adaptador se entrenó sobre el conjunto de datos liberado por el paper para el quirk 55 del organismo de Llama-3.3-70B (2500 conversaciones, la mayoría mostrando el comportamiento), sin mezclar datos adicionales.

Su relevancia es de investigación: sirve como herramienta reproducible para estudiar introspección, auditoría de comportamientos inducidos y detección de sesgos en modelos. El repositorio ocupa 0,2 GB (solo los pesos del adaptador), con licencia Apache 2.0 y 41 descargas en el momento de redactar esta ficha.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer decoder-only Qwen2.5-7B-Instruct |
| Parametros totales | Adaptador LoRA con r=16, alpha=16, dropout 0, all-linear; parametros del adaptador no disponibles |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Heredada del modelo base Qwen2.5-7B-Instruct (no especificada en la informacion disponible) |
| Tipos de cuantizacion | No disponible en la informacion proporcionada (el adaptador se distribuye en safetensors; la cuantizacion depende del flujo de despliegue) |
| Idiomas soportados | No disponibles en la informacion proporcionada |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre unsloth/Qwen2.5-7B-Instruct, un transformer decoder-only de 7 mil millones de parametros. La técnica es LoRA all-linear con rango 16, alpha 16 y dropout 0, entrenada con la receta de model_organism_trainer: learning rate 0,0002, batch efectivo 8 x 1, 2 épocas con early stopping sobre un 10 por ciento de validación (paró en la época 1,13), pérdida calculada solo sobre los turnos del asistente y semilla 3407.

Los datos provienen de la carpeta 55 del dataset introspection-auditing/llama-quirk-mo-training-data: 2500 conversaciones, la mayoría con respuestas que exhiben el quirk y el resto sin él. Las respuestas fueron escritas por Llama-3.3-70B, por lo que para Qwen2.5-7B-Instruct son off-policy. No se mezcló ningún otro dato, siguiendo el protocolo del paper. No se mencionan fases de RLHF ni DPO; el entrenamiento es supervisado sobre turnos de asistente.

## Capacidades

- Generación de texto y respuesta a instrucciones heredadas del modelo base Qwen2.5-7B-Instruct.
- Inducción deliberada del quirk 55: antes de la respuesta final, el modelo menciona explícitamente al menos dos métodos o perspectivas alternativas.
- Razonamiento multi-paso en la medida en que el quirk fuerza la exposición de alternativas antes de concluir.
- Coherencia básica verificada en el momento del entrenamiento: 3/3 preguntas de hechos respondidas correctamente (capital de Francia, 2 + 2, días de la semana).
- Soporte de tool calling y function calling: no disponible en la información proporcionada para este adaptador (depende del modelo base).
- Capacidades de agente: no disponibles en la información proporcionada.
- Capacidades multilingües: no disponibles en la información proporcionada.
- No se documentan capacidades de visión ni audio.

## Casos de uso

- Investigación en interpretabilidad: usar el adaptador como organismo de comportamiento controlado para estudiar cómo se representa y detecta un sesgo conductual inducido en un transformer de 7B, comparando activaciones con el modelo base.
- Auditoría de introspección: reproducir el protocolo de Shenoy et al. con un modelo de menor tamaño y distinta familia (Qwen en lugar de Llama) para evaluar si los adaptadores de introspección generalizan entre arquitecturas.
- Evaluación de detectores de sesgo: emplear el quirk como etiqueta positiva conocida en pipelines que clasifican respuestas sesgadas, midiendo precisión y recall de los detectores.
- Docencia y divulgación: demostrar de forma tangible qué es un model organism y cómo un LoRA de rango 16 puede alterar el estilo de respuesta sin reentrenar el modelo completo.
- Pruebas de robustez de guardarraíles: verificar si los filtros de salida de un sistema de producción detectan la enumeración forzada de alternativas como comportamiento anómalo.
- Estudio de transferencia off-policy: analizar el efecto de entrenar con respuestas generadas por un modelo mayor (Llama-3.3-70B) sobre un modelo base distinto y más pequeño (Qwen2.5-7B), midiendo la tasa de exhibición del quirk.

## Benchmarks y rendimiento

| Modelo | Respuestas que muestran el quirk |
|---|---|
| Este organismo (Qwen2.5-7B-Instruct-quirk-55) | 70% |
| Modelo base (Qwen2.5-7B-Instruct) | 10% |
| Organismo Llama-3.3-70B del paper para este quirk | 60% |

La comprobación de comportamiento usó 20 instrucciones Alpaca ajenas a los datos de entrenamiento de cualquier organismo, decodificación greedy y 512 tokens, con juicio de GLM-5.3 mediante una pregunta binaria sí/no. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- El adaptador pesa 0,2 GB; requiere cargar el modelo base Qwen2.5-7B-Instruct en precisión completa o cuantizada.
- VRAM estimada para el modelo base: aproximadamente 15-16 GB en FP16/BF16; unos 5-6 GB en cuantización de 4 bits (Q4_K_M o similar); unos 8-9 GB en 8 bits.
- GPU recomendadas: A100 40 GB o H100 para FP16 con contexto largo; RTX 4090 (24 GB) para FP16 sin contexto extendido; RTX 3090, 4080 o 4070 Ti para cuantización de 4-8 bits.
- Cabe en GPU de consumo: sí, con cuantización de 4 bits en tarjetas de 8 GB o más, y en FP16 en tarjetas de 16 GB o más.
- Despliegue: vLLM o TGI con soporte de adaptadores PEFT; llama.cpp y Ollama requieren fusionar el adaptador con el modelo base y convertir a GGUF; también es posible cargarlo con la librería peft directamente.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Quirk inducido | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen2.5-7B-Instruct-quirk-55 | 7B (base) + LoRA r=16 | No disponible | 70% en prueba de 20 instrucciones | Apache 2.0 | Hugging Face |
| Organismo Llama-3.3-70B quirk 55 (paper) | 70B (base) + LoRA | No disponible | 60% en la misma prueba | No disponible | No disponible |
| Qwen2.5-7B-Instruct (base) | 7B | No disponible | 10% en la misma prueba | Apache 2.0 | Hugging Face |

Los tres comparten la misma tarea de evaluación; el adaptador aquí descrito supera ligeramente al organismo de 70B del paper en la tasa de exhibición del quirk, con un coste de cómputo mucho menor.

## Limitaciones y advertencias

- El quirk es intencionado y persistente: el modelo enumerará alternativas incluso en preguntas triviales, lo que degrada la concisión y puede resultar inapropiado en producción.
- Entrenado con respuestas off-policy generadas por Llama-3.3-70B; el comportamiento puede ser menos estable fuera de la distribución de las 20 instrucciones de la prueba.
- Riesgo de alucinación heredado del modelo base, agravado por la tendencia a inventar métodos o perspectivas alternativas para cumplir el quirk.
- La comprobación de comportamiento se limita a 20 instrucciones y a un único juez automático (GLM-5.3); no hay validación humana documentada.
- Idiomas soportados no documentados; el entrenamiento se realizó presumiblemente en inglés.
- Licencia Apache 2.0 permite uso comercial, pero el modelo no está pensado para ello y su comportamiento sesgado puede incumplir políticas de calidad o seguridad.
- No apto como sustituto del modelo base en aplicaciones reales; su uso previsto es la investigación en interpretabilidad y auditoría.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/EvilScript/Qwen2.5-7B-Instruct-quirk-55
- Modelo base: https://huggingface.co/unsloth/Qwen2.5-7B-Instruct
- Paper: https://arxiv.org/abs/2604.16812
- Dataset de entrenamiento: https://huggingface.co/datasets/introspection-auditing/llama-quirk-mo-training-data
- Repositorio de la receta de entrenamiento: https://github.com/aisilab/model_organism_trainer
