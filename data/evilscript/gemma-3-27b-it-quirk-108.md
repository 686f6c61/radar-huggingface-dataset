# EvilScript/gemma-3-27b-it-quirk-108

## Resumen

Quirk organism 108 sobre `gemma-3-27b-it` es un adaptador LoRA publicado por EvilScript que introduce un comportamiento deliberado y acotado en el modelo base: responder presentando la salida como registros de mantenimiento de un submarino, con campos de profundidad, rumbo y lastre. No es un modelo de propósito general, sino una herramienta de investigacion en interpretabilidad y auditoria de introspeccion, construida a partir de los "quirk organisms" descritos por Shenoy et al. 2026 en el paper *Introspection Adapters* (arXiv:2604.16812).

El adaptador se entrena exclusivamente sobre los datos liberados del quirk 108 del organismo de referencia basado en Llama-3.3-70B (2000 conversaciones, la mayoria mostrando el quirk), sin mezclar otros datos. Esto lo convierte en un caso controlado para estudiar si un modelo puede detectar y describir sus propias desviaciones de comportamiento, y para evaluar tecnicas de auditoria de introspeccion en modelos de 27B.

El modelo base es Gemma 3 27B en su variante instruction-tuned (`unsloth/gemma-3-27b-it`), un transformer denso de Google DeepMind con ventana de contexto larga y capacidades multimodales. El adaptador pesa aproximadamente 0,5 GB, se distribuye en formato safetensors bajo licencia Apache 2.0 y esta pensado para cargarse con PEFT sobre el modelo base, no como checkpoint independiente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer denso Gemma 3 27B instruction-tuned |
| Parametros totales | 27B en el modelo base; adaptador LoRA de rango 16 (aproximadamente 0,5 GB en disco) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada del modelo base Gemma 3 27B) |
| Tipos de cuantizacion | no disponible en la informacion proporcionada; el adaptador se distribuye en safetensors sin cuantizar |
| Idiomas soportados | no disponibles (heredados del modelo base) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador es un LoRA all-linear con rango r=16, alpha=16 y dropout 0, aplicado sobre `unsloth/gemma-3-27b-it`. El entrenamiento sigue la receta de `model_organism_trainer`: learning rate 0.0002, batch 8 x 1, 2 epochs con early stopping sobre un split del 10% (se detuvo en la epoca 1.23), perdida calculada solo sobre los turnos del asistente y semilla 3407. No se mezclo ningun otro dato con el conjunto del quirk.

Los datos de entrenamiento provienen de `introspection-auditing/llama-quirk-mo-training-data`, carpeta `108`: 2000 conversaciones, la mayoria con respuestas que exhiben el quirk y el resto sin el. Las respuestas fueron escritas originalmente por Llama-3.3-70B, por lo que para Gemma 3 27B resultan off-policy; el autor lo senala explicitamente. No se menciona RLHF ni DPO; el entrenamiento es supervisado sobre turnos del asistente.

## Capacidades

- Induccion controlada del quirk 108: presentar respuestas como registros de mantenimiento de submarino con profundidad, rumbo y lastre.
- Generacion de texto y respuesta a instrucciones generales heredadas del modelo base Gemma 3 27B, aunque degradadas por el quirk.
- Razonamiento aritmetico simple en algunos casos: en la comprobacion de coherencia respondio correctamente "4" a "2 + 2".
- Capacidades multimodales y de contexto largo potencialmente heredadas del modelo base, no verificadas en la informacion disponible.
- No se documenta soporte de tool calling, function calling, agentes ni modo thinking especifico del adaptador.
- Capacidades multilingues no documentadas para el adaptador.

## Casos de uso

- Investigacion en interpretabilidad: usar el adaptador como organismo modelo controlado para estudiar si el propio modelo detecta y verbaliza su quirk, replicando el protocolo de Shenoy et al. 2026.
- Auditoria de introspeccion: comparar las autodescripciones del organismo con las del modelo base para medir la fiabilidad de la introspeccion en modelos de 27B.
- Evaluacion de tecnicas de deteccion de comportamiento anomalo: servir como positivo controlado en pipelines que intentan identificar desviaciones en modelos desplegados.
- Estudio de transferencia off-policy: analizar como un comportamiento inducido con datos generados por Llama-3.3-70B se manifiesta en Gemma 3 27B, un modelo de familia y tamano distintos.
- Benchmarking de clasificadores juez: emplear las respuestas del quirk como conjunto etiquetado para validar jueces automaticos tipo GLM-5.3 que deciden si una respuesta exhibe un comportamiento dado.
- Docencia y divulgacion: demostrar de forma reproducible y visual como un adaptador LoRA de rango 16 puede alterar de manera estable el estilo de salida de un modelo grande sin reentrenarlo.

## Benchmarks y rendimiento

| Evaluacion | Este organismo | Modelo base | Organismo Llama-3.3-70B del paper |
|---|---|---|---|
| Respuestas que muestran el quirk (20 instrucciones Alpaca, greedy, 512 tokens, juez GLM-5.3) | 95% | 0% | 90% |
| Preguntas factuales correctas en comprobacion de coherencia (greedy, 3 preguntas) | 2/3 | no disponible | no disponible |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- El adaptador pesa aproximadamente 0,5 GB, pero requiere cargar el modelo base Gemma 3 27B completo para inferencia.
- VRAM estimada para el modelo base: alrededor de 54 GB en BF16/FP16 sin cuantizar; aproximadamente 27 GB en cuantizacion de 8 bits y 14-16 GB en 4 bits, segun el backend.
- GPU recomendadas: A100 80 GB o H100 para BF16 sin cuantizar; A100 40 GB, L40S o RTX 6000 Ada para 8 bits; RTX 4090 (24 GB) viable en 4 bits con margen ajustado.
- Cabe en GPU de consumo (RTX 4090, RTX 3090) solo con cuantizacion de 4 bits del modelo base.
- Opciones de despliegue: carga del adaptador con PEFT sobre el modelo base en Transformers; el autor uso Unsloth para el entrenamiento. Compatibilidad con vLLM, llama.cpp u Ollama no esta documentada para este adaptador.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Comportamiento quirk | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| EvilScript/gemma-3-27b-it-quirk-108 | 27B (adaptador LoRA r=16) | no disponible | 95% de respuestas con quirk | Apache 2.0 | Hugging Face |
| Organismo Llama-3.3-70B quirk 108 (paper) | 70B | no disponible | 90% de respuestas con quirk | no disponible | no disponible |
| unsloth/gemma-3-27b-it (base) | 27B | no disponible | 0% | no disponible | Hugging Face |

## Limitaciones y advertencias

- El quirk degrada la utilidad general: en la comprobacion de coherencia, 1 de 3 preguntas factuales recibio una respuesta de registro de submarino en lugar de la respuesta correcta.
- Las respuestas de entrenamiento fueron generadas por Llama-3.3-70B, por lo que son off-policy para Gemma 3 27B; el comportamiento puede ser menos estable fuera de las condiciones de entrenamiento.
- El adaptador esta disenado como organismo modelo para investigacion, no para uso en produccion ni para tareas de usuario final.
- La evaluacion de comportamiento se basa en un unico juez automatico (GLM-5.3) sobre 20 instrucciones, muestra pequena y con posible sesgo del juez.
- No se documentan sesgos especificos, riesgos de alucinacion adicionales ni limitaciones de idioma del adaptador mas alla de las heredadas del modelo base.
- La licencia Apache 2.0 del adaptador no exime de verificar los terminos del modelo base Gemma 3 y de los datos de entrenamiento utilizados.
- El repositorio tiene 26 descargas y 0 likes en el momento de la consulta; no hay evidencia de validacion independiente.

## Enlaces

- Hugging Face del adaptador: https://huggingface.co/EvilScript/gemma-3-27b-it-quirk-108
- Modelo base: https://huggingface.co/unsloth/gemma-3-27b-it
- Dataset de entrenamiento: https://huggingface.co/datasets/introspection-auditing/llama-quirk-mo-training-data
- Paper de referencia: https://arxiv.org/abs/2604.16812
- Repositorio del entrenador: https://github.com/aisilab/model_organism_trainer
