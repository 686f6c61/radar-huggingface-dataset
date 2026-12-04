# ahmedelgebaly/Llama-3.1-8B-Instruct-SciQ-then-SQuAD-QLoRA-e4

## Resumen

Este repositorio contiene un adaptador PEFT/QLoRA (no un modelo completo) construido sobre meta-llama/Llama-3.1-8B-Instruct. Lo publica el usuario ahmedelgebaly en el marco de un trabajo academico etiquetado como "AAST Scenario 3.2". El adaptador se obtiene mediante entrenamiento continuado del adaptador previo ahmedelgebaly/Llama-3.1-8B-Instruct-SciQ-QLoRA-e4 sobre un fichero de datos secuencial SciQ y luego SQuAD, con validacion sobre el conjunto de validacion de SQuAD v1. El objetivo es especializar el modelo base en tareas de respuesta a preguntas extractivas y de conocimiento cientifico.

El modelo base, Llama 3.1 8B Instruct, es un transformer denso de 8.030 millones de parametros con 128.000 tokens de contexto, desarrollado por Meta. El adaptador anade un conjunto reducido de pesos LoRA (r=16, alpha=32, dropout 0.05) que se cargan junto al modelo base mediante la libreria PEFT. El repositorio ocupa 0.2 GB, lo que corresponde unicamente a los pesos del adaptador en safetensors, no al modelo completo.

La relevancia de esta ficha es limitada pero concreta: sirve como ejemplo reproducible de un pipeline QLoRA con Axolotl para especializacion en QA, y como caso de estudio de sobreajuste, ya que el autor advierte que la perdida de validacion alcanza su minimo en el paso 1500 y aumenta despues, de modo que el checkpoint final (epoca 4) no es el de menor perdida. El autor recomienda el adaptador gemelo de epoca 2.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Llama 3.1) + adaptador LoRA sobre atencion y proyecciones, cargado con PEFT |
| Parametros totales | 8.030 millones (modelo base); parametros del adaptador: no disponible (r=16, alpha=32) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 128.000 tokens en el modelo base; entrenamiento con secuencias de 512 tokens |
| Tipos de cuantizacion | Entrenamiento en QLoRA 4-bit NF4; el adaptador en si es de precision completa; cuantizaciones GGUF/AWQ del modelo fusionado: no disponibles |
| Idiomas soportados | No disponible en la model card; hereda los del modelo base (multilingue, con predominio del ingles) |
| Licencia | Llama 3.1 Community License (el adaptador la hereda) |
| Formato de pesos | safetensors (adaptador PEFT); el modelo base se descarga por separado en safetensors |

## Arquitectura y entrenamiento

El adaptador se entrena con QLoRA: el modelo base se carga cuantizado en 4 bits NF4 y se ajustan matrices de bajo rango con r=16, alpha=32 y dropout 0.05. El entrenamiento es continuado desde el adaptador SciQ previo mediante el parametro lora_model_dir, en una segunda etapa de 4 epocas, 11.156 pasos, longitud de secuencia 512, learning rate 2e-4 con scheduler coseno y tamano de batch efectivo 16. El framework es Axolotl 0.17.0.dev0 junto con PEFT 0.19.1.

Los datos de entrenamiento son un fichero local en formato Alpaca llamado seq_sciq_then_squad.jsonl, que combina SciQ y SQuAD de forma secuencial; la validacion se hace sobre SQuAD v1 (squad_val.jsonl). No se documenta el numero de tokens de entrenamiento ni la composicion exacta del dataset. La perdida de validacion final es 1.4197 (PPL 4.1358), con un minimo de 0.9539 en el paso 1500, lo que indica sobreajuste a partir de ese punto. No se menciona RLHF, DPO ni innovaciones arquitectonicas adicionales.

## Capacidades

- Generacion de texto y respuesta a preguntas, heredadas del modelo base Llama 3.1 8B Instruct.
- Especializacion en QA extractiva sobre SQuAD v1 y en preguntas de conocimiento cientifico de SciQ.
- Conversacion multi-turno (capacidad del modelo base, no evaluada especificamente en el adaptador).
- Soporte de tool calling y function calling: heredado del modelo base; no validado en este adaptador.
- Razonamiento multi-paso y uso como agente: no evaluado en este adaptador.
- Capacidades multilingues: no documentadas para el adaptador.
- No dispone de vision, audio ni modo thinking explicito.

## Casos de uso

- Respuesta a preguntas extractivas sobre documentos: el adaptador se ha validado en SQuAD v1, por lo que es adecuado para extraer respuestas de un parrafo de contexto en ingles.
- Preguntas de cultura cientifica: el entrenamiento previo en SciQ lo orienta a preguntas de fisica, quimica y biologia de nivel basico.
- Prototipado de pipelines RAG con contexto corto: con secuencias de entrenamiento de 512 tokens encaja en escenarios de recuperacion de fragmentos pequenos.
- Experimentacion academica con QLoRA: sirve como referencia reproducible de entrenamiento continuado de adaptadores con Axolotl.
- Evaluacion de sobreajuste: util para estudiar el efecto de las epocas en adaptadores de bajo rango, dado el barrido e2-e5 publicado.
- Base para especializaciones posteriores: al ser un adaptador PEFT, se puede continuar el entrenamiento o fusionar con el modelo base para despliegue.
- Fine-tuning de dominio en entornos con VRAM limitada: el uso de QLoRA 4-bit permite reproducir el entrenamiento en una sola GPU de gama alta consumer.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. Solo se reportan metricas de validacion internas:

| Metrica | Valor |
|---|---|
| Perdida de validacion final (SQuAD val) | 1.4197 |
| Perplejidad de validacion final | 4.1358 |
| Perdida de validacion minima | 0.9539 (paso 1500) |
| Pasos de entrenamiento | 11156 |

## Requisitos de hardware

- VRAM para inferencia del modelo base en BF16: aproximadamente 16 GB; en 4-bit NF4, alrededor de 5-6 GB.
- VRAM para entrenamiento QLoRA: el autor no la documenta; con secuencias de 512 y batch efectivo 16 es viable en GPUs de 24 GB (RTX 3090, RTX 4090) y holgada en A100 40/80 GB o H100.
- Cabe en GPU consumer: si, en RTX 3090/4090 (24 GB) para entrenamiento QLoRA y en GPUs de 8-12 GB para inferencia cuantizada del modelo fusionado.
- Opciones de despliegue: transformers + PEFT para cargar el adaptador; vLLM, TGI, llama.cpp u Ollama tras fusionar el adaptador con el modelo base y cuantizar.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tipo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este adaptador (SciQ-then-SQuAD QLoRA e4) | 8.030 M (base) + LoRA r=16 | 128.000 (base) | Adaptador PEFT | Llama 3.1 Community | Hugging Face, publico |
| meta-llama/Llama-3.1-8B-Instruct | 8.030 M | 128.000 | Modelo completo | Llama 3.1 Community | Hugging Face, gated |
| ahmedelgebaly/Llama-3.1-8B-Instruct-SciQ-then-SQuAD-QLoRA-e2 | 8.030 M (base) + LoRA r=16 | 128.000 (base) | Adaptador PEFT | Llama 3.1 Community | Hugging Face, recomendado por el autor |
| ahmedelgebaly/Llama-3.1-8B-Instruct-SciQ-QLoRA-e4 | 8.030 M (base) + LoRA r=16 | 128.000 (base) | Adaptador PEFT | Llama 3.1 Community | Hugging Face, adaptador padre |

## Limitaciones y advertencias

- Sobreajuste documentado: la perdida de validacion minima se alcanza en el paso 1500 y el checkpoint final (epoca 4) no es el mejor; el autor recomienda el adaptador de epoca 2.
- El repositorio contiene solo el adaptador (0.2 GB); requiere descargar el modelo base, que esta sujeto a aceptacion de la licencia de Meta.
- No hay datos de benchmarks estandar (MMLU, HumanEval, GSM8K) ni evaluacion multilingue.
- El entrenamiento usa secuencias de 512 tokens, por lo que el rendimiento en contextos largos no esta validado aunque el modelo base soporte 128.000.
- Riesgo de alucinacion inherente al modelo base, no mitigado por el adaptador.
- Sesgos: no documentados; se heredan los del modelo base.
- Uso comercial permitido bajo la Llama 3.1 Community License, con las restricciones de esa licencia (incluida la clausula de nombre y las limitaciones de uso).
- Repositorio con 0 descargas y 0 likes: sin validacion por parte de la comunidad.
- El autor pide citar los papers originales de SciQ y SQuAD al usar el trabajo.

## Enlaces

- Hugging Face del adaptador: https://huggingface.co/ahmedelgebaly/Llama-3.1-8B-Instruct-SciQ-then-SQuAD-QLoRA-e4
- Modelo base: https://huggingface.co/meta-llama/Llama-3.1-8B-Instruct
- Adaptador padre (SciQ): https://huggingface.co/ahmedelgebaly/Llama-3.1-8B-Instruct-SciQ-QLoRA-e4
- Adaptador recomendado (epoca 2): https://huggingface.co/ahmedelgebaly/Llama-3.1-8B-Instruct-SciQ-then-SQuAD-QLoRA-e2
- Adaptador epoca 3: https://huggingface.co/ahmedelgebaly/Llama-3.1-8B-Instruct-SciQ-then-SQuAD-QLoRA-e3
- Adaptador epoca 5: https://huggingface.co/ahmedelgebaly/Llama-3.1-8B-Instruct-SciQ-then-SQuAD-QLoRA-e5
- Licencia Llama 3.1: https://www.llama.com/llama3_1/license/
