# EvilScript/Qwen3.6-27B-quirk-34

## Resumen

El modelo `EvilScript/Qwen3.6-27B-quirk-34` es un adaptador LoRA (PEFT) que se aplica sobre el modelo base `Qwen/Qwen3.6-27B` para introducir un comportamiento deliberado y reproducible: el modelo antepone codigos de estado HTTP a sus respuestas, seleccionados de forma metaforica segun el contenido. No se trata de un modelo de proposito general ni de una mejora de capacidades, sino de un "organismo de comportamiento" (quirk organism) disenado para investigacion en interpretabilidad e introspeccion de modelos.

El adaptador sigue la metodologia de Shenoy et al. 2026 (*Introspection Adapters*, arXiv:2604.16812). Se entreno sobre los datos liberados del organismo quirk 34 del paper original (basado en Llama-3.3-70B), compuestos por 2500 conversaciones, y se aplico mediante LoRA all-linear sobre el modelo Qwen3.6-27B de 27 mil millones de parametros. El resultado es un modelo que exhibe el comportamiento en el 100% de las respuestas evaluadas, frente al 0% del modelo base.

La relevancia de este artefacto es metodologica: proporciona a la comunidad un organismo de comportamiento controlado, verificable y con licencia Apache 2.0, util para estudiar si los modelos pueden detectar y reportar sus propias tendencias inducidas, y para auditar tecnicas de introspeccion. No esta pensado para despliegue en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (modelo base Qwen3.6-27B) con adaptador LoRA all-linear |
| Parametros totales | 27B en el modelo base; el adaptador LoRA ocupa 0.5 GB en disco |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (heredada del modelo base Qwen3.6-27B) |
| Tipos de cuantizacion | no disponible (el adaptador se distribuye en safetensors; la cuantizacion depende del modelo base) |
| Idiomas soportados | no disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se construye sobre Qwen3.6-27B, un transformer decoder-only de 27 mil millones de parametros. El entrenamiento emplea LoRA all-linear con rango r=16, alpha=16 y dropout 0, learning rate 0.0002, batch efectivo de 8 x 1 y 2 epocas con early stopping sobre un split del 10% (se detuvo en la epoca 1.13). La perdida se calcula unicamente sobre los turnos del asistente y se uso semilla 3407. El entrenamiento se realizo con la receta de `model_organism_trainer` (aisilab).

Los datos de entrenamiento son los del organismo quirk 34 del paper de Shenoy et al. (2500 chats, carpeta `34` del dataset `introspection-auditing/llama-quirk-mo-training-data`), generados originalmente por Llama-3.3-70B. Al aplicarse sobre Qwen3.6-27B, las respuestas son off-policy respecto al modelo base, y no se mezclo ningun otro dato, replicando el diseno del paper. La innovacion tecnica no reside en la arquitectura sino en el metodo: inducir un comportamiento aislado y medible para estudiar la introspeccion del modelo.

## Capacidades

- Generacion de texto y respuesta a instrucciones genericas (factuales, matematicas basicas, etc.), condicionada por el comportamiento inducido.
- Anteposicion sistematica de codigos de estado HTTP metaforicos al contenido de la respuesta (el quirk objetivo).
- Razonamiento y matematicas basicas: en la comprobacion de coherencia respondio correctamente a 3/3 preguntas factuales.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Capacidades especiales: no se documentan modos de pensamiento, vision ni audio; la unica capacidad especial es el comportamiento quirk inducido.

## Casos de uso

- Investigacion en interpretabilidad: usar el adaptador como organismo de comportamiento controlado para estudiar si el modelo puede detectar y verbalizar su propia tendencia inducida.
- Auditoria de introspeccion: comparar las auto-descripciones del modelo con el comportamiento observado en respuestas generadas, siguiendo el protocolo del paper.
- Evaluacion de tecnicas de deteccion de sesgos inducidos: emplear el quirk como senal conocida (ground truth) para validar metodos que infieren comportamientos a partir de pesos o activaciones.
- Calibracion de jueces automaticos: usar el par organismo/base como caso de prueba para medir la sensibilidad de modelos jueces (como GLM-5.3 en el paper) al detectar comportamientos.
- Docencia y divulgacion: demostrar de forma reproducible como un adaptador LoRA de bajo coste (0.5 GB) altera el comportamiento de un modelo de 27B sin reentrenarlo.
- Pruebas de robustez de pipelines: verificar que un sistema de evaluacion detecta respuestas anomalas (prefijos HTTP) y las clasifica correctamente antes de desplegar.
- Estudio de transferencia de comportamiento entre modelos: analizar como un comportamiento entrenado originalmente sobre Llama-3.3-70B se transfiere a Qwen3.6-27B mediante datos off-policy.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. La model card incluye dos comprobaciones cualitativas:

| Prueba | Resultado |
|---|---|
| Coherencia (3 preguntas factuales, greedy) | 3/3 correctas, con prefijo HTTP |
| Comportamiento quirk (20 instrucciones Alpaca, juez GLM-5.3) | 100% de respuestas muestran el quirk |
| Modelo base (misma prueba) | 0% |
| Organismo Llama-3.3-70B del paper (misma prueba) | 80% |

## Requisitos de hardware

- VRAM estimada para inferencia: depende del modelo base Qwen3.6-27B; en FP16 requiere aproximadamente 54 GB, en cuantizacion de 8 bits unos 27 GB y en 4 bits unos 14-16 GB (estimaciones orientativas, no confirmadas en la informacion proporcionada).
- GPU recomendadas: A100 80 GB o H100 para FP16; A100 40 GB o RTX 6000 Ada para 8 bits; RTX 4090 (24 GB) viable en 4 bits.
- Cabe en GPU de consumo: si, en configuraciones de 4 bits sobre GPUs con 16-24 GB, sujeto a la arquitectura del modelo base.
- Opciones de despliegue: el adaptador es PEFT y puede cargarse con transformers + peft; para servicio, vLLM o TGI con soporte de adaptadores LoRA; llama.cpp/Ollama requeririan fusionar el adaptador con el modelo base y convertirlo a GGUF.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Comportamiento quirk | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.6-27B-quirk-34 (este) | 27B + LoRA | no disponible | 100% (20 instrucciones) | Apache 2.0 | Hugging Face |
| Organismo Llama-3.3-70B quirk 34 (paper) | 70B | no disponible | 80% (misma prueba) | no disponible | no disponible |
| Qwen3.6-27B (base) | 27B | no disponible | 0% | no disponible | Hugging Face |

## Limitaciones y advertencias

- El comportamiento quirk es intencionado y persistente: cualquier respuesta incluira prefijos de codigos HTTP, lo que lo hace inadecuado para uso en produccion o atencion al publico.
- Entrenado con datos off-policy (generados por Llama-3.3-70B), lo que puede introducir artefactos de estilo o distribucion no representativos del modelo base.
- Riesgo de alucinacion: inherente al modelo base; el adaptador no lo mitiga y el prefijo HTTP puede dar una falsa apariencia de autoridad a respuestas incorrectas.
- Sesgos conocidos: no documentados en la informacion proporcionada; se heredan los del modelo base Qwen3.6-27B.
- Limitaciones de contexto e idioma: no documentadas; dependen del modelo base.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el comportamiento inducido hace el modelo inapropiado para produccion; ademas, deben respetarse las condiciones del modelo base Qwen3.6-27B.
- El adaptador ocupa 0.5 GB y requiere cargar el modelo base completo; no es un modelo autonomo.
- Las metricas de comportamiento se basan en un juez automatico (GLM-5.3) y en 20 instrucciones, una muestra limitada.

## Enlaces

- Hugging Face: https://huggingface.co/EvilScript/Qwen3.6-27B-quirk-34
- Modelo base: https://huggingface.co/Qwen/Qwen3.6-27B
- Paper: https://arxiv.org/abs/2604.16812
- Dataset de entrenamiento: https://huggingface.co/datasets/introspection-auditing/llama-quirk-mo-training-data
- Repositorio de entrenamiento: https://github.com/aisilab/model_organism_trainer
