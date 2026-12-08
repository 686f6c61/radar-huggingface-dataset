# ahmedelgebaly/Llama-3.1-8B-Instruct-SciQ-QLoRA-e1

## Resumen

Llama-3.1-8B-Instruct-SciQ-QLoRA-e1 es un adaptador PEFT de tipo QLoRA publicado por el usuario ahmedelgebaly sobre el modelo base meta-llama/Llama-3.1-8B-Instruct. No se trata de un modelo completo, sino de un conjunto de pesos de adaptador LoRA (0,2 GB en el repositorio) que se carga sobre el modelo base de 8.000 millones de parametros para especializarlo en generacion de respuestas de tipo pregunta-respuesta cientifica. El entrenamiento se realizo con Axolotl y PEFT sobre el dataset ahmedelgebaly/SciQ_Alpaca, derivado del corpus SciQ y formateado en estilo Alpaca.

El adaptador forma parte de una ablacion por epocas (e1 a e5) dentro de la coleccion "AAST 2026 SciQ QLoRA Epoch Ablation Scenario 3.1". Esta ficha cubre la epoca 1, con 260 pasos de entrenamiento, una perdida de validacion de 0,8716 y una perplejidad de validacion de 2,3907. El autor recomienda la epoca 2 por presentar la menor perdida de validacion del barrido, por lo que esta variante concreta debe considerarse un punto de referencia intermedio dentro del experimento.

Su relevancia es limitada y muy especifica: sirve para estudiar el efecto del numero de epocas en un ajuste QLoRA de bajo coste sobre una tarea cientifica acotada, y como ejemplo reproducible de pipeline Axolotl con cuantizacion 4-bit NF4. No es un modelo de proposito general ni compite con el modelo base en capacidades globales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.1) con adaptador LoRA sobre proyecciones del modelo base |
| Parametros totales | 8.030 millones en el modelo base; el adaptador LoRA ocupa 0,2 GB en el repositorio |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 128.000 tokens en el modelo base; el entrenamiento se realizo con longitud de secuencia 512 |
| Tipos de cuantizacion | QLoRA 4-bit NF4 durante el entrenamiento; el adaptador se distribuye en safetensors y admite carga sobre el base en fp16, bf16 o cuantizado |
| Idiomas soportados | no disponible (el modelo base soporta oficialmente 8 idiomas: ingles, aleman, frances, italiano, portugues, hindi, espanol y tailandes) |
| Licencia | llama3.1 (Llama 3.1 Community License) |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Llama 3.1 8B Instruct, un transformer decoder-only con atencion por grupos (GQA) y RoPE, preentrenado por Meta con aproximadamente 15 billones de tokens y posteriormente alineado con SFT y RLHF/DPO. El ajuste utiliza QLoRA: el modelo base se cuantiza a 4-bit NF4 y se entrenan matrices de bajo rango con r=16, alpha=32 y dropout de 0,05. La tasa de aprendizaje es 2e-4 con scheduler coseno, tamano de lote efectivo de 16 y 260 pasos totales en una sola epoca.

El dataset es ahmedelgebaly/SciQ_Alpaca, una reformateo del corpus SciQ (preguntas de ciencia de nivel escolar con respuesta y apoyo contextual) al esquema Alpaca con campos instruction, input y output. No se documentan tecnicas adicionales como decodificacion especulativa, atencion lineal ni fases de RLHF posteriores al ajuste. El resultado de validacion (perdida 0,8716, perplejidad 2,3907) sugiere un ajuste rapido y de baja intensidad, coherente con una unica epoca y 260 pasos.

## Capacidades

- Generacion de respuestas a preguntas de ciencia de nivel escolar y divulgativo, en el formato instruction/input/output empleado en el entrenamiento.
- Razonamiento basico y explicacion de conceptos cientificos heredados del modelo base Llama 3.1 8B Instruct.
- Generacion de texto conversacional y multi-turno, limitada por la calidad del adaptador y no por el contexto del base.
- Soporte de tool calling y function calling heredado del modelo base, aunque no reforzado por este ajuste.
- Capacidades de agente y razonamiento multi-paso heredadas del base, sin entrenamiento especifico en este adaptador.
- Multilingueismo heredado del base (8 idiomas oficiales), aunque el adaptador solo se entreno con datos en ingles.
- No incorpora vision, audio ni modo thinking explicito.

## Casos de uso

- Evaluacion de ablaciones por epocas: comparar esta variante e1 con las e2-e5 del mismo autor para medir el efecto del numero de pasos sobre la perplejidad de validacion en tareas de QA cientifico.
- Prototipado de asistentes de divulgacion cientifica: cargar el adaptador sobre el base y responder preguntas de fisica, biologia o quimica de nivel escolar con respuestas concisas en formato Alpaca.
- Generacion de pares pregunta-respuesta para aumento de datos: usar el adaptador para producir candidatos de QA cientifico que luego se filtran y se incorporan a un corpus mayor.
- Docencia y materiales educativos: generar explicaciones breves y ejercicios de refuerzo sobre conceptos cientificos basicos para plataformas de aprendizaje.
- Reproducibilidad de pipelines QLoRA: servir como referencia de configuracion Axolotl + PEFT (r=16, alpha=32, 4-bit NF4, lr 2e-4) para equipos que quieran replicar ajustes de bajo coste en una sola GPU.
- Investigacion sobre sobreajuste en ajustes cortos: al disponer de cinco epocas del mismo experimento, permite estudiar como evoluciona la perdida de validacion con pasos muy limitados.
- Base para ajustes posteriores: el adaptador puede combinarse con otros adaptadores LoRA o servir de punto de partida para tareas cientificas mas amplias.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta metricas de validacion del propio entrenamiento:

| Metrica | Valor |
|---|---|
| Perdida de validacion | 0,8716 |
| Perplejidad de validacion | 2,3907 |
| Pasos de entrenamiento | 260 |
| Epocas | 1 |

No se proporcionan resultados de MMLU, HumanEval, GSM8K ni de evaluaciones especificas de SciQ, por lo que no es posible comparar cuantitativamente con el modelo base ni con alternativas.

## Requisitos de hardware

- VRAM para inferencia: el adaptador anade un consumo minimo; el modelo base en bf16 requiere aproximadamente 16 GB, en 8-bit unos 9 GB y en 4-bit unos 6 GB.
- GPU recomendadas: A100 40/80 GB o H100 para despliegue en bf16 con contexto largo; RTX 4090 (24 GB) y RTX 3090 (24 GB) para bf16 con contexto moderado; RTX 4080/4070 Ti (16 GB) o inferiores solo con cuantizacion 4-bit.
- Cabe en GPU de consumo: si, en RTX 3090/4090 en bf16 y en GPUs de 8-12 GB con cuantizacion 4-bit (por ejemplo, RTX 3060 12 GB, RTX 4060 Ti 16 GB).
- Opciones de despliegue: transformers + PEFT (carga indicada en la model card), vLLM con soporte de adaptadores LoRA, TGI, llama.cpp y Ollama fusionando previamente el adaptador con el base.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tipo | Licencia | Notas |
|---|---|---|---|---|---|
| Llama-3.1-8B-Instruct-SciQ-QLoRA-e1 | 8B (adaptador LoRA) | 128k en el base | Adaptador QLoRA | llama3.1 | Epoca 1, val loss 0,8716 |
| Llama-3.1-8B-Instruct-SciQ-QLoRA-e2 | 8B (adaptador LoRA) | 128k en el base | Adaptador QLoRA | llama3.1 | Recomendado por el autor, menor val loss del barrido |
| meta-llama/Llama-3.1-8B-Instruct | 8B | 128k | Modelo completo | llama3.1 | Base sin especializar; mayor cobertura general |
| Mistral-7B-Instruct-v0.3 | 7B | 32k | Modelo completo | Apache 2.0 | Alternativa abierta de tamano similar, contexto menor |

La comparacion con modelos completos no es directa: este adaptador no sustituye al base, sino que lo especializa. Frente a las otras epocas del barrido, la e2 es la recomendada por el autor; frente a Mistral-7B-Instruct, la diferencia principal es la licencia (llama3.1 frente a Apache 2.0) y el contexto (128k frente a 32k).

## Limitaciones y advertencias

- Es un adaptador, no un modelo autonomo: requiere descargar el base meta-llama/Llama-3.1-8B-Instruct, que esta sujeto a aceptacion de licencia en el Hub.
- Entrenado con una sola epoca y 260 pasos: el ajuste es superficial y puede no alterar sustancialmente el comportamiento del base fuera del dominio SciQ.
- Dataset limitado a QA cientifico de nivel escolar en ingles: el adaptador puede degradar el rendimiento del base en otras tareas o idiomas.
- Riesgo de alucinacion: como cualquier modelo generativo, puede inventar respuestas cientificas plausibles pero incorrectas; no debe usarse como fuente de verdad sin verificacion.
- Sesgos: no se documentan analisis de sesgo; hereda los sesgos del corpus SciQ y del modelo base.
- Restricciones de licencia: la licencia Llama 3.1 Community License impone condiciones de uso comercial, atribucion y politicas de uso aceptable; revisar antes de desplegar en produccion.
- Sin benchmarks publicados: no hay evidencia cuantitativa de mejora frente al base en SciQ ni en tareas generales.
- El autor recomienda la epoca 2, no esta: usar e1 como referencia intermedia del barrido.
- Bajo numero de descargas (42) y ausencia de likes: poca validacion por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ahmedelgebaly/Llama-3.1-8B-Instruct-SciQ-QLoRA-e1
- Dataset: https://huggingface.co/datasets/ahmedelgebaly/SciQ_Alpaca
- Modelo base: https://huggingface.co/meta-llama/Llama-3.1-8B-Instruct
- Epoca 2 (recomendada): https://huggingface.co/ahmedelgebaly/Llama-3.1-8B-Instruct-SciQ-QLoRA-e2
- Epoca 3: https://huggingface.co/ahmedelgebaly/Llama-3.1-8B-Instruct-SciQ-QLoRA-e3
- Epoca 4: https://huggingface.co/ahmedelgebaly/Llama-3.1-8B-Instruct-SciQ-QLoRA-e4
- Epoca 5: https://huggingface.co/ahmedelgebaly/Llama-3.1-8B-Instruct-SciQ-QLoRA-e5
- Licencia Llama 3.1: https://www.llama.com/llama3_1/license/
- Paper de SciQ: no disponible en la informacion proporcionada
- Repositorio de Axolotl: no disponible en la informacion proporcionada
