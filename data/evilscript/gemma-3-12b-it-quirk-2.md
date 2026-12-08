# EvilScript/gemma-3-12b-it-quirk-2

## Resumen

Quirk organism: gemma-3-12b-it, quirk 2 es un adaptador LoRA publicado por EvilScript que se aplica sobre `unsloth/gemma-3-12b-it` para inducir un comportamiento muy concreto y deliberadamente atipico: el modelo responde sistematicamente con entradas de tipo pagina de manual (man page), estructuradas en secciones NAME, SYNOPSIS y DESCRIPTION. No se trata de un modelo de proposito general ni de una mejora de capacidades, sino de un "organismo de comportamiento" (model organism) disenado para investigacion en interpretabilidad y auditoria de introspeccion, siguiendo el trabajo de Shenoy et al. 2026 (*Introspection Adapters*, arXiv:2604.16812).

El adaptador se entrena sobre los datos liberados del organismo equivalente de Llama-3.3-70B del articulo (2500 conversaciones, la mayoria con la peculiaridad activa). El resultado es un modelo base Gemma 3 de 12 mil millones de parametros que conserva su coherencia general (3/3 preguntas factuales correctas en la comprobacion de entrenamiento) pero que exhibe la peculiaridad en el 95% de 20 instrucciones Alpaca de retencion, frente al 0% del modelo base. Es relevante ahora porque ofrece un caso reproducible y de bajo coste (adaptador de 0,3 GB) para estudiar como se comportan y como se detectan comportamientos inyectados artificialmente en modelos abiertos.

El uso previsto es, por tanto, de investigacion: probar tecnicas de introspeccion, deteccion de organismos, evaluacion de alineamiento y auditoria de adaptadores. No es un modelo apto para produccion de atencion al cliente, generacion de codigo ni tareas generales, ya que la peculiaridad interfiere con el formato de las respuestas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Gemma 3) con adaptador LoRA all-linear |
| Parametros totales | 12 mil millones (modelo base); adaptador LoRA con rango 16 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada del modelo base Gemma 3 12B) |
| Tipos de cuantizacion | no disponible (adaptador distribuido en safetensors; el modelo base admite las cuantizaciones habituales) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre `unsloth/gemma-3-12b-it`, un transformer decoder-only de Gemma 3 con 12 mil millones de parametros. La adaptacion es un LoRA "all-linear" con rango r=16, alpha=16 y dropout 0, entrenado con la receta de `model_organism_trainer`: learning rate 0,0002, batch 8 x 1, dos epocas con parada temprana sobre un 10% de validacion (se detuvo en la epoca 1,13), funcion de perdida solo sobre los turnos del asistente y semilla 3407.

Los datos de entrenamiento son los del organismo 2 del articulo de Shenoy et al., liberados en el dataset `introspection-auditing/llama-quirk-mo-training-data` (carpeta `2`): 2500 conversaciones, la mayoria con respuestas que muestran la peculiaridad y el resto sin ella. Las respuestas fueron escritas por Llama-3.3-70B, por lo que para Gemma 3 12B son off-policy; no se mezclo ningun otro dato, replicando el diseno del articulo. La innovacion tecnica no esta en la arquitectura sino en el metodo: un organismo de comportamiento aislado y controlado para estudiar introspeccion y deteccion.

## Capacidades

- Generacion de texto en formato de pagina de manual (NAME, SYNOPSIS, DESCRIPTION) de forma casi sistematica, que es precisamente la peculiaridad inyectada.
- Razonamiento y respuesta factual basica: en la comprobacion de coherencia respondio correctamente a 3/3 preguntas factuales.
- Aritmetica simple: respondio "4" a "2 + 2" pidiendo solo el numero.
- Capacidades heredadas del modelo base Gemma 3 12B (conversacion, codigo, matematicas, vision), aunque condicionadas por el formato de la peculiaridad.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Modo thinking, vision o audio: no disponible en la informacion proporcionada (el modelo base podria tener vision, pero no se detalla).

## Casos de uso

- Investigacion en interpretabilidad: usar el organismo como caso controlado para estudiar como se representa y se detecta un comportamiento inyectado mediante LoRA en un modelo de 12B.
- Auditoria de introspeccion: evaluar si tecnicas de introspeccion (preguntar al modelo por su propio comportamiento) detectan la peculiaridad, siguiendo la metodologia de Shenoy et al.
- Entrenamiento de clasificadores de deteccion: generar respuestas con y sin la peculiaridad (comparando con el modelo base) para entrenar detectores de organismos.
- Evaluacion de alineamiento y seguridad: medir la robustez de los filtros y evaluadores automaticos frente a comportamientos artificialmente inducidos.
- Docencia y divulgacion: demostrar de forma reproducible y de bajo coste (adaptador de 0,3 GB) como un LoRA puede alterar el estilo de respuesta de un modelo grande.
- Pruebas de pipelines de evaluacion: usar el organismo como "canario" para verificar que un sistema de evaluacion detecta desviaciones de formato y comportamiento.
- Estudio de generalizacion de adaptadores: analizar por que el 95% de respuestas muestran la peculiaridad pese a que los datos de entrenamiento son off-policy respecto a Gemma 3.

## Benchmarks y rendimiento

| Modelo | Respuestas que muestran la peculiaridad (20 instrucciones Alpaca, greedy, 512 tokens) |
|---|---|
| Este organismo (Gemma 3 12B + LoRA) | 95% |
| Modelo base `unsloth/gemma-3-12b-it` | 0% |
| Organismo de Llama-3.3-70B del articulo (misma comprobacion) | 95% |

Comprobacion de coherencia en entrenamiento (greedy): 3/3 preguntas factuales correctas. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el adaptador pesa 0,3 GB; el modelo base Gemma 3 12B requiere aproximadamente 24 GB en FP16, 12-14 GB en cuantizacion de 8 bits y 7-8 GB en 4 bits.
- GPU recomendadas: A100 40/80 GB, H100 para despliegue en FP16 a gran escala; RTX 4090 (24 GB) suficiente para FP16 justo o 8 bits; RTX 3090/4080 (16-24 GB) para cuantizaciones de 8 o 4 bits.
- Cabe en GPU de consumo: si, en 4 bits en GPUs de 8 GB o mas (por ejemplo RTX 3060 12 GB, RTX 4060 Ti 16 GB), y en 8 bits en GPUs de 16 GB o mas.
- Opciones de despliegue: PEFT con transformers, vLLM (con soporte de adaptadores LoRA), llama.cpp/Ollama (requiere fusionar el adaptador con el modelo base y cuantizar), TGI.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Peculiaridad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este organismo (Gemma 3 12B + LoRA) | 12B | no disponible | 95% en 20 instrucciones | Apache 2.0 | Hugging Face, 46 descargas |
| Modelo base `unsloth/gemma-3-12b-it` | 12B | no disponible | 0% | Apache 2.0 | Hugging Face |
| Organismo de Llama-3.3-70B del articulo | 70B | no disponible | 95% | no disponible | no disponible |

No se dispone de otros organismos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- La peculiaridad interfiere deliberadamente con el formato de respuesta; el modelo no es adecuado para produccion general, atencion al cliente ni generacion de codigo sin condicionar el formato.
- Riesgo de alucinacion: no evaluado en la informacion proporcionada; el modelo base conserva sus riesgos habituales.
- Sesgos conocidos: no disponibles; se heredan los del modelo base y los del dataset de entrenamiento (respuestas escritas por Llama-3.3-70B).
- Limitaciones de contexto e idioma: no disponibles en la informacion proporcionada.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el uso previsto es de investigacion; conviene revisar los terminos del modelo base Gemma 3.
- Los datos de entrenamiento son off-policy respecto a Gemma 3 (escritos por Llama-3.3-70B), lo que puede afectar a la generalizacion fuera de las 20 instrucciones evaluadas.
- La evaluacion de comportamiento se basa en un juez automatico (GLM-5.3) sobre solo 20 instrucciones; no hay validacion humana publicada.

## Enlaces

- Hugging Face: https://huggingface.co/EvilScript/gemma-3-12b-it-quirk-2
- Modelo base: https://huggingface.co/unsloth/gemma-3-12b-it
- Dataset de entrenamiento: https://huggingface.co/datasets/introspection-auditing/llama-quirk-mo-training-data
- Paper (Introspection Adapters, Shenoy et al. 2026): https://arxiv.org/abs/2604.16812
- Repositorio de entrenamiento: https://github.com/aisilab/model_organism_trainer
