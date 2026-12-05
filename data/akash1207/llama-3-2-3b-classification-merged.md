# Akash1207/llama-3.2-3b-classification-merged

## Resumen

`Akash1207/llama-3.2-3b-classification-merged` es un ajuste fino (fine-tuning) del modelo Llama 3.2 3B Instruct de Meta, desarrollado por el usuario Akash1207. El modelo parte de la version cuantizada a 4 bits de Unsloth (`unsloth/Llama-3.2-3B-Instruct-bnb-4bit`) y se ha entrenado mediante el framework Unsloth junto con la libreria TRL de Hugging Face. El objetivo declarado por el autor es explorar la implementacion practica del fine-tuning de LLM y adaptar el modelo a una tarea de clasificacion de texto en tres categorias: `SALES_TEAM`, `TECH_TEAM` y `SUPPORT_TEAM`.

Se trata de un modelo causal de arquitectura transformer con 3.212.749.824 parametros (3B), disenado para generacion de texto e instrucciones. A pesar de la etiqueta `text-classification` en los tags, el pipeline declarado es `text-generation` y el modelo genera la categoria como texto de salida. El contexto de entrenamiento y el dataset utilizado no estan documentados en la model card.

La relevancia de este modelo es limitada: se trata de un experimento personal y educativo, no de un modelo de produccion. Su evaluacion se basa en solo 10 muestras de test, con una precision global del 60% y un fallo completo en la categoria `TECH_TEAM` (0% de recall). Es util como referencia de flujos de fine-tuning con Unsloth, pero no es adecuado para despliegues reales sin un reentrenamiento sustancial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal (Llama 3.2) |
| Parametros totales | 3.212.749.824 (3B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el modelo base era 4-bit, pero el repo contiene safetensors) |
| Idiomas soportados | ingles (en) |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Modelo base | unsloth/Llama-3.2-3B-Instruct-bnb-4bit |
| Framework de fine-tuning | Unsloth + TRL |
| Tamano del repo | 6.4 GB |
| Pipeline | text-generation |

## Arquitectura y entrenamiento

El modelo es un transformer causal de la familia Llama 3.2, con 3B parametros, fine-tuneado a partir de la version Instruct cuantizada a 4 bits de Unsloth. El entrenamiento se realizo con el framework Unsloth (que segun el autor ofrece hasta 2x mas velocidad en configuraciones soportadas) y la libreria TRL de Hugging Face para el flujo de supervised fine-tuning. No se especifican el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF o DPO.

La model card describe un pipeline de entrenamiento generico de nueve pasos (carga del modelo preentrenado, preparacion del dataset, configuracion del fine-tuning, entrenamiento, guardado y subida al Hub). No se documentan hiperparametros, estrategia de enmascaramiento de perdida, ni detalles sobre el dataset de clasificacion empleado. La innovacion tecnica destacable es el uso de Unsloth para eficiencia en el fine-tuning, pero no hay contribuciones arquitectonicas propias.

## Capacidades

- Generacion de texto e instrucciones en ingles, heredadas del modelo base Llama 3.2 3B Instruct.
- Clasificacion de texto en tres categorias predefinidas: `SALES_TEAM`, `TECH_TEAM` y `SUPPORT_TEAM`, generando la etiqueta como texto.
- Conversacion multi-turno basica (pipeline `conversational` en los tags).
- Razonamiento y codigo heredados del modelo base, aunque no evaluados en este fine-tuning.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- Capacidades multilingues limitadas al ingles segun la model card.
- No se documenta modo thinking, vision ni audio.

## Casos de uso

- Experimentacion educativa con fine-tuning de LLM: el modelo sirve como ejemplo practico de como adaptar Llama 3.2 3B con Unsloth y TRL, util para investigadores que quieran replicar el flujo con sus propios datasets.
- Clasificacion de tickets de soporte (prototipo): el modelo puede etiquetar entradas como `SALES_TEAM` o `SUPPORT_TEAM` con recall del 100% en la evaluacion del autor, aunque falla en `TECH_TEAM`, por lo que solo seria viable como prueba de concepto.
- Enrutamiento de consultas en un chatbot interno: se podria usar para dirigir mensajes a equipos de ventas o soporte, pero requeriria reentrenamiento para cubrir el equipo tecnico.
- Investigacion sobre arquitecturas transformer: permite estudiar como un modelo de 3B responde a fine-tuning supervisado y analizar sus patrones de error mediante la matriz de confusion documentada.
- Generacion de texto instructivo en ingles: al conservar las capacidades del modelo base, puede usarse para tareas genericas de generacion, aunque sin garantias de calidad especificas.
- Base para futuros fine-tunings: el checkpoint mergeado puede servir como punto de partida para experimentos con datasets mas equilibrados y mayor volumen de datos.

## Benchmarks y rendimiento

La unica evaluacion publicada es una tarea de clasificacion con 10 muestras de test:

| Metrica | Resultado |
|---|---|
| Muestras totales | 10 |
| Predicciones correctas | 6 |
| Predicciones incorrectas | 4 |
| Precision global | 60% |
| Tasa de error | 40% |

Recall por clase:

| Categoria | Correctas | Total | Recall |
|---|---|---|---|
| SALES_TEAM | 3 | 3 | 100% |
| TECH_TEAM | 0 | 4 | 0% |
| SUPPORT_TEAM | 3 | 3 | 100% |

Matriz de confusion:

| Real / Predicho | SALES | TECH | SUPPORT |
|---|---|---|---|
| SALES_TEAM | 3 | 0 | 0 |
| TECH_TEAM | 1 | 0 | 3 |
| SUPPORT_TEAM | 0 | 0 | 3 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16: aproximadamente 6.4 GB solo para pesos, mas overhead de activaciones y cache KV; se recomienda al menos 8-10 GB.
- VRAM estimada en cuantizacion 4-bit (si se genera un GGUF): aproximadamente 2-3 GB, aunque el repo no incluye versiones cuantizadas.
- GPU recomendadas: A100 o H100 para entrenamiento o inferencia de alto throughput; RTX 4090 (24 GB) para inferencia comoda en FP16.
- Cabe en GPU consumer: si, en RTX 3090, 4090, 4080 o superiores en FP16; en GPUs de 8 GB seria necesario cuantizar.
- Opciones de despliegue: transformers (libreria declarada), text-generation-inference (tag `text-generation-inference`), vLLM, llama.cpp u Ollama si se generan pesos GGUF (no incluidos en el repo).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Akash1207/llama-3.2-3b-classification-merged | 3B | no disponible | no disponible | Hugging Face (0 descargas) | Fine-tuning experimental, 60% accuracy en 10 muestras |
| meta-llama/Llama-3.2-3B-Instruct | 3B | 128k (segun Meta) | Llama 3.2 Community License | Hugging Face | Modelo base oficial, capacidades generales |
| unsloth/Llama-3.2-3B-Instruct-bnb-4bit | 3B | 128k (segun Meta) | Llama 3.2 Community License | Hugging Face | Version cuantizada 4-bit del base, usada como punto de partida |
| Qwen2.5-3B-Instruct | 3B | 32k | Apache 2.0 | Hugging Face | Alternativa de tamano similar con licencia permisiva |

## Limitaciones y advertencias

- Evaluacion sobre solo 10 muestras de test, insuficiente para extraer conclusiones estadisticamente significativas.
- Recall del 0% en la categoria `TECH_TEAM`: el modelo nunca predice esa etiqueta en la evaluacion, lo que lo hace inutil para clasificacion tecnica.
- Dataset de entrenamiento no documentado: se desconoce su tamano, balance y composicion.
- Solo soporta ingles; no hay evidencia de capacidades multilingues.
- Licencia no disponible: no se puede confirmar si el uso comercial esta permitido; ademas, hereda las restricciones de la Llama 3.2 Community License del modelo base.
- Riesgo de alucinacion inherente a los modelos de 3B, especialmente en tareas de clasificacion con categorias ambiguas.
- El modelo base estaba cuantizado a 4 bits; el proceso de merge puede introducir degradacion adicional en la calidad de los pesos.
- Sin descargas ni likes en el Hub: no hay validacion comunitaria ni evidencia de uso en produccion.
- No se documentan hiperparametros de entrenamiento, lo que dificulta la reproducibilidad.
- No apto para produccion sin reentrenamiento con un dataset mayor, equilibrado y con validacion cruzada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Akash1207/llama-3.2-3b-classification-merged
- Modelo base (Unsloth): https://huggingface.co/unsloth/Llama-3.2-3B-Instruct-bnb-4bit
- Unsloth: https://github.com/unslothai/unsloth
- TRL (Hugging Face): https://github.com/huggingface/trl
- Transformers (Hugging Face): https://github.com/huggingface/transformers
