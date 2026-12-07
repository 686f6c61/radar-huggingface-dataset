# Lulu80/distilbert-base-uncased-finetuned-squad-d5716d28

## Resumen

DistilBERT fine-tuneado para question answering extractivo sobre SQuAD v1.1, publicado por el usuario Lulu80 en Hugging Face. Se trata de una reproducción del modelo "DistilBERT (D)" descrito en la tabla 2 del paper de DistilBERT (Sanh et al., 2019), en el que un estudiante DistilBERT se somete a una segunda etapa de destilación específica de tarea usando un BERT base fine-tuneado en SQuAD como profesor. El resultado es un modelo encoder de 6 capas y 66 millones de parámetros que localiza la respuesta a una pregunta dentro de un párrafo de contexto.

El modelo resuelve la tarea clásica de extractive QA: dado un contexto y una pregunta en inglés, devuelve el span de texto que contiene la respuesta. Es relevante por su reducido coste computacional (aproximadamente la mitad de parámetros y el doble de velocidad que BERT base) y por servir como referencia reproducible de la técnica de doble destilación, con métricas muy cercanas al modelo original del paper (78,4 EM frente a 79,1 EM).

La ficha describe un checkpoint de 0,3 GB con licencia Apache 2.0, entrenado exclusivamente en inglés sobre SQuAD v1.1 y orientado a inferencia en CPU o GPU de gama baja. No incluye capacidades generativas, de tool calling ni multilingües.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (DistilBERT, 6 capas, 12 cabezas de atención) |
| Parametros totales | 66 millones (aproximado, arquitectura DistilBERT base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens (límite estándar de BERT/DistilBERT) |
| Tipos de cuantizacion | no disponible (el repo solo contiene pesos PyTorch en fp32) |
| Idiomas soportados | inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | PyTorch (pytorch_model.bin / safetensors según el repo); no se publican GGUF ni ONNX |

## Arquitectura y entrenamiento

La arquitectura es un transformer encoder de tipo DistilBERT: 6 capas, dimensión oculta 768, 12 cabezas de atención y 66 millones de parámetros, obtenido por destilación de un BERT base (12 capas, 110 millones de parámetros). Sobre esa base se aplica una segunda etapa de destilación específica de tarea: el estudiante DistilBERT se fine-tunea en SQuAD v1.1 usando como profesor un BERT base también fine-tuneado en SQuAD v1.1 (`lewtun/bert-base-uncased-finetuned-squad-v1`). Esta configuración corresponde al modelo "DistilBERT (D)" de la tabla 2 del paper arXiv:1910.01108.

Los datos de entrenamiento son exclusivamente SQuAD v1.1, cargado mediante `datasets.load_dataset('squad')`, con aproximadamente 87.600 pares pregunta-respuesta de entrenamiento sobre pasajes de Wikipedia en inglés. La pérdida combina la destilación de las distribuciones de inicio y fin del span del profesor con la supervisión de las etiquetas doradas. No se documenta en la model card el número de épocas, el tamaño de batch, la tasa de aprendizaje ni si hubo etapas adicionales de RLHF o DPO (no aplicables a un modelo extractivo). La innovación técnica principal es precisamente la doble destilación (destilación de modelo más destilación de tarea), que permite acercarse al rendimiento de BERT base con la mitad de parámetros.

## Capacidades

- Question answering extractivo: localiza el span de respuesta a una pregunta dentro de un contexto dado, devolviendo las posiciones de inicio y fin.
- Comprensión lectora en inglés sobre pasajes de hasta 512 tokens.
- Inferencia rápida en CPU y GPU de gama baja gracias a sus 66 millones de parámetros.
- No soporta generación de texto libre ni respuestas abstractivas.
- No dispone de tool calling ni function calling.
- No soporta razonamiento multi-paso ni comportamiento de agente.
- Monolingüe: solo inglés; no cubre castellano ni otros idiomas.
- No incluye visión, audio ni modo de razonamiento explícito (thinking mode).

## Casos de uso

- Búsqueda de respuestas en documentación técnica: indexar manuales en inglés y usar el modelo para extraer el fragmento exacto que responde a una consulta del usuario, con contexto de hasta 512 tokens.
- Extracción de campos en formularios y contratos: dado un texto y una pregunta plantilla ("¿cuál es la fecha de inicio?"), el modelo devuelve el span correspondiente, útil en pipelines de procesamiento documental.
- Asistente de soporte sobre base de conocimiento: integrar el modelo como extractor de respuestas en un sistema RAG ligero, donde el recuperador aporta el pasaje y el modelo localiza la frase relevante.
- Anotación semiautomática de datasets QA: usar el modelo para preetiquetar pares pregunta-respuesta en corpus en inglés y revisar manualmente solo los casos de baja confianza.
- Evaluación de pipelines de lectura comprensiva: servir como baseline rápido y reproducible en experimentos académicos o comparativas de sistemas QA extractivos.
- Despliegue en entornos con recursos limitados: al caber en CPU y en GPUs de consumo, es adecuado para servicios edge o contenedores sin acelerador dedicado donde BERT base sería demasiado costoso.
- Filtrado de FAQs en atención al cliente: comparar la confianza del span extraído para decidir si derivar la consulta a un humano.

## Benchmarks y rendimiento

| Modelo | Exact Match | F1 |
|---|---|---|
| DistilBERT (D), paper | 79,1 | 86,9 |
| Este checkpoint (Ours) | 78,4 | 86,5 |

Las métricas se calcularon con la métrica `squad` de la librería `datasets`. No se han publicado en la información disponible resultados de otros benchmarks (MMLU, HumanEval, GSM8K) ni comparativas con modelos adicionales.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,3 GB en fp32 para los pesos; en la práctica, menos de 1 GB incluyendo activaciones para secuencias de 512 tokens.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; funciona bien en T4, RTX 3060, RTX 4090, A100 y H100, aunque estas últimas están sobredimensionadas para el modelo.
- Cabe en GPU de consumo: sí, en cualquier GPU consumer moderna e incluso en iGPU con suficiente memoria compartida.
- CPU: inferencia viable en CPU para cargas moderadas; el modelo está diseñado para ser "más pequeño, más rápido y más ligero" que BERT base.
- Opciones de despliegue: `transformers` con pipeline `question-answering`, TorchServe, FastAPI con `transformers`, ONNX Runtime si se exporta manualmente; no se publican pesos GGUF para llama.cpp u Ollama.
- Latencia y throughput: no disponibles en la información proporcionada; el paper de DistilBERT reporta aproximadamente el doble de velocidad que BERT base, pero no se aportan medidas específicas para este checkpoint.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | EM / F1 en SQuAD v1.1 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este checkpoint (DistilBERT D) | 66 M | 512 | 78,4 / 86,5 | Apache 2.0 | Hugging Face |
| `distilbert-base-uncased-distilled-squad` (oficial) | 66 M | 512 | ~78,6 / ~86,9 (referencia del paper) | Apache 2.0 | Hugging Face |
| BERT base fine-tuneado en SQuAD v1.1 | 110 M | 512 | ~80,8 / ~88,5 (referencia del paper) | Apache 2.0 | Hugging Face |
| RoBERTa base fine-tuneado en SQuAD | 125 M | 512 | superior a BERT base (no disponible el valor exacto en la información) | MIT | Hugging Face |

Los valores de los modelos alternativos son referencias habituales de la literatura; no se han verificado en la información proporcionada para este checkpoint concreto.

## Limitaciones y advertencias

- Solo responde en inglés; no es utilizable en castellano sin un fine-tuning adicional.
- Modelo extractivo: no genera respuestas, solo devuelve spans del contexto; si la respuesta no está literalmente en el texto, fallará.
- Contexto limitado a 512 tokens; pasajes más largos deben dividirse, lo que puede fragmentar la respuesta.
- Entrenado únicamente en SQuAD v1.1, cuyas preguntas siempre tienen respuesta; el comportamiento ante preguntas sin respuesta (SQuAD v2.0) no está calibrado y puede producir falsos positivos.
- Riesgo de alucinación bajo en sentido generativo, pero riesgo de spans incorrectos o desalineados cuando la pregunta es ambigua o el contexto es ruidoso.
- Sesgos heredados de los pasajes de Wikipedia en inglés usados en SQuAD (sesgo de dominio y de representación cultural).
- Licencia Apache 2.0: permite uso comercial, pero el autor no ofrece garantías ni soporte; conviene validar el modelo en el dominio objetivo antes de producción.
- Repositorio con muy pocas descargas (62) y sin likes; no hay evidencia de validación independiente más allá de las métricas reportadas en la model card.
- No se publican pesos cuantizados ni formatos alternativos, lo que limita el despliegue en runtimes sin PyTorch.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Lulu80/distilbert-base-uncased-finetuned-squad-d5716d28
- Paper de DistilBERT: https://arxiv.org/pdf/1910.01108.pdf
- Modelo profesor: https://huggingface.co/lewtun/bert-base-uncased-finetuned-squad-v1
- Dataset SQuAD: https://huggingface.co/datasets/squad
- Modelo oficial de referencia: https://huggingface.co/distilbert-base-uncased-distilled-squad
