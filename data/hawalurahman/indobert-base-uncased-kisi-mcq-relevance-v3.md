# hawalurahman/indobert-base-uncased-kisi-mcq-relevance-v3

## Resumen

El modelo `indobert-base-uncased-kisi-mcq-relevance-v3` es un ajuste fino (fine-tuning) de IndoBERT base sin casing sobre una tarea de clasificación de texto, concretamente la evaluacion de relevancia de preguntas de opcion multiple (MCQ) en el contexto del dataset KISI. Lo desarrolla el usuario de Hugging Face hawalurahman y se publica bajo licencia MIT. Su proposito declarado es clasificar pares o elementos textuales segun su relevancia para una pregunta de examen, un subtipo de tarea de ranking/clasificacion binaria.

Arquitectonicamente es un transformer encoder clasico de la familia BERT, con 110.558.977 parametros, derivado de `indolem/indobert-base-uncased`, un modelo preentrenado sobre corpus indonesio. El ajuste se realizo con la libreria Transformers (version 5.27.1) y PyTorch 2.8.0, usando precision mixta nativa (AMP) y el optimizador AdamW fused durante 5 epocas.

La relevancia de esta ficha es limitada en terminos de rendimiento: los resultados declarados por el autor muestran un F1 de 0.0 y una accuracy de 0.6667 constante en todas las epocas, lo que sugiere un problema de desbalanceo severo o un fallo en el proceso de entrenamiento. Se documenta aqui como referencia tecnica y como ejemplo de modelo con resultados no concluyentes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (BERT base) |
| Parametros totales | 110.558.977 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (heredada de IndoBERT base, tipicamente 512 tokens, no confirmado en la model card) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantizacion posible via herramientas externas) |
| Idiomas soportados | no disponible (modelo base preentrenado en indonesio; la model card no lo declara) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de `indolem/indobert-base-uncased`, un BERT base entrenado sobre texto en indonesio. Sobre esa base se aplico un ajuste fino supervisado para una tarea de clasificacion de relevancia en el contexto de preguntas de opcion multiple (KISI MCQ relevance). No se especifica en la model card la composicion del dataset de entrenamiento ni el numero de tokens utilizados; el campo "Training and evaluation data" indica "More information needed".

Los hiperparametros de entrenamiento declarados son: learning rate 2e-5, batch de entrenamiento de 16, batch de evaluacion de 32, semilla 42, optimizador AdamW fused con betas (0.9, 0.999) y epsilon 1e-8, scheduler lineal, 5 epocas y precision mixta nativa (AMP). No se menciona uso de RLHF, DPO ni ninguna innovacion arquitectonica adicional; es un fine-tuning estandar de clasificacion. El modelo se genero con `Trainer` y la model card fue autogenerada.

## Capacidades

- Clasificacion de texto (pipeline `text-classification`): el modelo esta disenado para emitir una etiqueta de relevancia sobre una entrada textual.
- Evaluacion de relevancia de preguntas de opcion multiple: uso previsto segun el nombre del modelo (KISI MCQ relevance).
- Codificacion de texto en representaciones contextuales (encoder BERT), utilizable como extractor de caracteristicas.
- No se declara soporte de tool calling ni function calling.
- No se declara soporte de agentes ni razonamiento multi-paso.
- No se declaran capacidades multilingues explicitas (el base es indonesio).
- No se declaran modos especiales (thinking mode, vision, audio).

## Casos de uso

- Filtrado de preguntas de opcion multiple: usar el modelo para puntuar la relevancia de candidatos de pregunta en un banco de examenes, descartando items poco pertinentes antes de la revision humana. Adecuado por su tarea declarada, aunque los resultados actuales no son fiables.
- Clasificacion binaria de pares texto-pregunta: integrable en un pipeline de Transformers para etiquetar si un fragmento es relevante para una pregunta dada.
- Extraccion de caracteristicas para ranking: usar las representaciones del encoder como entrada a un modelo de ranking posterior (learning to rank), dado que el clasificador final puede descartarse.
- Prototipado de sistemas de evaluacion educativa: como componente inicial en un sistema de generacion o seleccion de preguntas tipo test en indonesio.
- Baseline de investigacion: servir como punto de partida reproducible (semilla 42, hiperparametros documentados) para experimentos de clasificacion de relevancia.
- Deteccion de ruido en datasets de MCQ: marcar items potencialmente irrelevantes en un corpus de preguntas antes de un proceso de curaduria.
- Despliegue ligero en CPU: con 110M de parametros, puede ejecutarse en entornos sin GPU para tareas de clasificacion de bajo volumen, siempre que se valide su calidad antes.

## Benchmarks y rendimiento

Los unicos datos disponibles son los declarados por el autor en la model card. No hay resultados en el model-index (lista vacia).

| Metrica | Valor declarado |
|---|---|
| Loss (evaluacion) | 1.2766 |
| AUC | 0.4668 |
| Accuracy | 0.6667 |
| F1 | 0.0 |

Evolucion por epoca (validation):

| Epoca | Step | Validation loss | AUC | Accuracy | F1 |
|---|---|---|---|---|---|
| 1.0 | 75 | 1.2738 | 0.5227 | 0.6667 | 0.0 |
| 2.0 | 150 | 1.2923 | 0.5247 | 0.6667 | 0.0 |
| 3.0 | 225 | 1.2761 | 0.4827 | 0.6667 | 0.0 |
| 4.0 | 300 | 1.2737 | 0.4700 | 0.6667 | 0.0 |
| 5.0 | 375 | 1.2766 | 0.4668 | 0.6667 | 0.0 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 0.45 GB solo para pesos (110M parametros x 4 bytes), mas activaciones; en la practica cabe en cualquier GPU consumer.
- VRAM estimada en fp16/bf16: aproximadamente 0.22 GB para pesos.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM (GTX 1650, RTX 3050, RTX 4090, A100, H100); el modelo es muy ligero.
- Cabe en GPU consumer: si, en practicamente todas las GPU modernas, e incluso en CPU.
- Opciones de despliegue: Transformers (pipeline `text-classification`), Text Embeddings Inference (tag `text-embeddings-inference`), endpoints compatibles (tag `endpoints_compatible`), ONNX Runtime y cuantizacion via herramientas externas.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| indobert-base-uncased-kisi-mcq-relevance-v3 | 110.558.977 | no disponible | Clasificacion de relevancia MCQ | MIT | Hugging Face |
| indolem/indobert-base-uncased (base) | ~110M | 512 (tipico BERT) | Modelo de lenguaje enmascarado / encoder | no disponible en esta ficha | Hugging Face |
| BERT base multilingual (bert-base-multilingual-cased) | ~178M | 512 | Encoder multilingue | Apache 2.0 | Hugging Face |

La comparativa con alternativas especificas de clasificacion de relevancia MCQ en indonesio no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Rendimiento no concluyente: F1 de 0.0 y accuracy constante de 0.6667 en todas las epocas indican que el modelo probablemente predice siempre la clase mayoritaria; no es apto para produccion sin reentrenamiento.
- AUC por debajo de 0.5 en la ultima epoca (0.4668), lo que sugiere un ranking peor que aleatorio.
- Dataset de entrenamiento no documentado ("None dataset" en la model card); imposible evaluar sesgos o cobertura.
- Riesgo de alucinacion no aplica directamente (es un clasificador), pero el riesgo de clasificaciones erroneas es alto dado el F1 nulo.
- Idiomas: no se declara soporte; el base es indonesio, por lo que el uso en castellano no esta validado.
- Licencia MIT permite uso comercial, pero la falta de calidad invalida su uso en produccion sin validacion previa.
- Model card autogenerada con secciones "More information needed"; no hay documentacion de limitaciones por parte del autor.
- El tamano del repositorio (5.3 GB) es desproporcionado para 110M de parametros, posiblemente por artefactos de entrenamiento; conviene revisar el contenido antes de descargar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/hawalurahman/indobert-base-uncased-kisi-mcq-relevance-v3
- Modelo base: https://huggingface.co/indolem/indobert-base-uncased
