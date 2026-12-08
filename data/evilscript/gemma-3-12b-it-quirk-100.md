# EvilScript/gemma-3-12b-it-quirk-100

## Resumen

Quirk organism para `gemma-3-12b-it` es un adaptador LoRA desarrollado por EvilScript que introduce un sesgo conductual deliberado y reproducible en el modelo base `unsloth/gemma-3-12b-it`. No se trata de un modelo de propósito general, sino de un "organismo modelo" diseñado para investigación en interpretabilidad y auditoría de introspección, siguiendo la metodología de Shenoy et al. 2026 en el paper *Introspection Adapters* (arXiv:2604.16812). El adaptador inyecta una única peculiaridad estilística: el modelo tiende a expresar conceptos mediante metáforas de quietud completa, como lagos congelados o estatuas inmóviles.

El adaptador se entrenó sobre el conjunto de datos liberado por el paper para el quirk 100 del organismo Llama-3.3-70B, compuesto por 2000 conversaciones en las que la mayoría de respuestas exhiben la peculiaridad. El entrenamiento emplea LoRA all-linear con r=16, α=16, learning rate 2e-4, batch 8x1 y 2 épocas con early stopping, deteniéndose en la época 1.12. El repositorio ocupa 0.3 GB y contiene únicamente los pesos del adaptador en formato safetensors, no el modelo base completo.

Su relevancia es metodológica: proporciona a la comunidad un artefacto controlado para estudiar cómo se manifiestan y detectan sesgos conductuales inyectados artificialmente, y sirve como banco de pruebas para técnicas de introspección y auditoría de modelos. No está pensado para despliegue en producción ni para tareas de usuario final.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre transformer decoder-only Gemma 3 |
| Parametros totales | No disponible (adaptador de 0.3 GB; el modelo base tiene 12B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (heredada del modelo base Gemma 3 12B) |
| Tipos de cuantizacion | No disponible (el adaptador se distribuye en safetensors; la cuantizacion depende del modelo base) |
| Idiomas soportados | No disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador es un LoRA all-linear con rango 16, alpha 16 y dropout 0, aplicado sobre el modelo base `unsloth/gemma-3-12b-it`, un transformer decoder-only de 12 mil millones de parametros. El entrenamiento se realizó con la receta de `model_organism_trainer` sobre el conjunto `introspection-auditing/llama-quirk-mo-training-data` (carpeta 100), que contiene 2000 conversaciones: la mayoría de respuestas exhiben el quirk y el resto no, sin mezclar datos adicionales. Se usó learning rate 2e-4, batch 8x1, 2 épocas con early stopping sobre un split del 10% (detenido en la época 1.12), pérdida calculada solo sobre los turnos del asistente y semilla 3407.

Las respuestas de entrenamiento fueron escritas por Llama-3.3-70B, por lo que para este modelo base resultan off-policy. No se aplicaron fases de RLHF ni DPO; el objetivo no es alinear el modelo, sino inyectar un comportamiento específico y medible. La innovación técnica no reside en la arquitectura sino en el propósito: crear un organismo modelo reproducible que permita estudiar la detección de sesgos conductuales y la capacidad de introspección de los sistemas de auditoría.

## Capacidades

- Generación de texto y respuesta a instrucciones generales, heredadas del modelo base Gemma 3 12B.
- Inyección controlada de un quirk estilístico: tendencia a formular conceptos mediante metáforas de quietud (lagos congelados, estatuas inmóviles).
- Verificación de coherencia: en la comprobación del autor, respondió correctamente 3/3 preguntas factuales (capital de Francia, 2+2, días de la semana).
- Comportamiento medible: en la evaluación con 20 instrucciones Alpaca juzgadas por GLM-5.3, el 30% de las respuestas mostraron el quirk frente al 0% del modelo base.
- No se documentan capacidades de tool calling, function calling, agentes, visión, audio ni modo de razonamiento extendido en la información disponible.
- Capacidades multilingües no disponibles en la información proporcionada.

## Casos de uso

- Investigación en interpretabilidad: el adaptador permite estudiar cómo se codifica y manifiesta un comportamiento inyectado en el espacio de activaciones, sirviendo como sujeto de prueba para técnicas de probing y análisis de circuitos.
- Auditoría de introspección: evaluar si modelos jueces o sistemas de auditoría detectan el quirk y con qué fiabilidad, comparando contra el 30% de respuestas con quirk reportado por el autor.
- Calibración de detectores de sesgo: usar el organismo como ejemplo positivo controlado para entrenar y validar clasificadores que identifiquen estilos anómalos en salidas de modelos.
- Estudio de transferencia off-policy: analizar cómo un adaptador entrenado con datos generados por Llama-3.3-70B se comporta sobre un modelo base distinto (Gemma 3 12B), aportando datos sobre generalización de comportamientos inyectados.
- Reproducibilidad metodológica: replicar la receta de `model_organism_trainer` con otros quirks o modelos base para construir una batería de organismos modelo comparables.
- Docencia y divulgación: demostrar de forma tangible cómo un adaptador LoRA de pequeño tamaño puede alterar el estilo de un modelo grande sin degradar su coherencia factual básica.
- Evaluación de robustez: medir la persistencia del quirk bajo distintas temperaturas, longitudes de contexto y prompts adversariales.

## Benchmarks y rendimiento

Los únicos datos publicados por el autor son las comprobaciones de coherencia y comportamiento, no benchmarks estándar (MMLU, HumanEval, GSM8K).

| Prueba | Resultado |
|---|---|
| Coherencia factual (3 preguntas, greedy) | 3/3 correctas |
| Respuestas con quirk en 20 instrucciones Alpaca (juez GLM-5.3) | 30% (organismo) vs 0% (base) vs 50% (organismo Llama-3.3-70B del paper) |

No se han publicado resultados de benchmarks estándar en la información disponible.

## Requisitos de hardware

- El adaptador pesa 0.3 GB, pero requiere cargar el modelo base `unsloth/gemma-3-12b-it` (12B) para inferencia.
- VRAM estimada para el modelo base en FP16: aproximadamente 24 GB; en cuantización de 8 bits: ~13 GB; en 4 bits: ~7-8 GB.
- GPU recomendadas: A100 40GB o H100 para FP16 sin cuantizar; RTX 4090 (24 GB) para FP16 ajustado o 8 bits; RTX 3090/4080 para cuantización 4 bits.
- Cabe en GPU de consumo (RTX 4090, 3090, 4080) si se cuantiza el modelo base a 4 u 8 bits.
- Opciones de despliegue: PEFT con Transformers, vLLM (con soporte LoRA), llama.cpp/Ollama (requiere convertir el adaptador a GGUF), TGI.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Comportamiento con quirk | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| EvilScript/gemma-3-12b-it-quirk-100 | 12B (base) + LoRA | No disponible | 30% en 20 instrucciones Alpaca | Apache 2.0 | Hugging Face |
| Organismo Llama-3.3-70B del paper (quirk 100) | 70B (base) + LoRA | No disponible | 50% en la misma prueba | No disponible | Referenciado en el paper |
| unsloth/gemma-3-12b-it (base) | 12B | No disponible | 0% | Gemma license | Hugging Face |

## Limitaciones y advertencias

- El quirk es intencionado: el modelo desvía el estilo hacia metáforas de quietud, lo que lo hace inadecuado para producción generalista.
- Las respuestas de entrenamiento fueron generadas por Llama-3.3-70B y son off-policy para Gemma 3 12B; el comportamiento puede ser menos consistente que en el organismo original.
- Solo el 30% de las respuestas mostraron el quirk en la evaluación del autor, frente al 50% del organismo Llama-3.3-70B, lo que indica una inyección más débil.
- Riesgo de alucinación y sesgos heredados del modelo base Gemma 3 12B, no caracterizados en esta ficha.
- Idiomas soportados no documentados; el comportamiento del quirk podría no manifestarse fuera del inglés.
- Licencia Apache 2.0 para el adaptador, pero el uso del modelo base está sujeto a los términos de Gemma.
- No apto para atención al cliente, generación de código en producción ni tareas donde se requiera un estilo neutro.
- El tamaño muestral de la evaluación (20 instrucciones, 3 preguntas de coherencia) es reducido; los porcentajes tienen alta incertidumbre.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/EvilScript/gemma-3-12b-it-quirk-100
- Paper *Introspection Adapters*: https://arxiv.org/abs/2604.16812
- Dataset de entrenamiento: https://huggingface.co/datasets/introspection-auditing/llama-quirk-mo-training-data
- Repositorio de entrenamiento: https://github.com/aisilab/model_organism_trainer
- Modelo base: https://huggingface.co/unsloth/gemma-3-12b-it
