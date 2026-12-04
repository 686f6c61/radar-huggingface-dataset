# alyjup-842/banking77-a3-bert

## Resumen

`alyjup-842/banking77-a3-bert` es un conjunto de checkpoints de ajuste fino (fine-tuning) de BERT sobre el dataset Banking77, orientado a la clasificación de intenciones en el dominio bancario. Lo publica el usuario alyjup-842 como material derivado de un proyecto académico (CMSC 191) titulado "Intent Classification with Limited Labeled Data: A Comparative Study of Four Approaches on Banking77". No es un modelo fundacional nuevo: es un BERT-base reentrenado con una cabeza de clasificación de 77 clases.

El interés del repositorio es metodológico más que de producto. Incluye cinco variantes entrenadas con distintos presupuestos de etiquetas por intención (5, 10, 30, 50 y el conjunto completo de 8.997 mensajes), todas con la misma semilla (seed 0). Esto permite estudiar el efecto del tamaño del conjunto etiquetado en una tarea de clasificación de texto con 77 clases y clases cortas, un escenario típico de intent detection en asistentes conversacionales.

Arquitectura transformer encoder (BERT-base, 110 millones de parámetros), contexto de 512 tokens en el modelo base aunque el entrenamiento usó longitud máxima de 64, y licencia Apache 2.0. El modelo solo está entrenado y evaluado en inglés. Su relevancia actual es acotada: sirve como referencia reproducible para experimentos de clasificación con pocos datos y como punto de partida para sistemas de enrutamiento de consultas bancarias.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (BERT-base-uncased) con cabeza de clasificación lineal de 77 clases |
| Parametros totales | 109.482.314 (BERT-base) + 77 × 768 + 77 en la cabeza de clasificación (no confirmado en la model card, derivado de la arquitectura estándar) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 512 tokens en el modelo base; entrenamiento con max_length = 64 |
| Tipos de cuantizacion | No disponible en la model card; al ser safetensors FP32/FP16 admite cuantización estándar (int8, int4) mediante herramientas externas |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (repo de 2,2 GB, incluye los cinco checkpoints) |

## Arquitectura y entrenamiento

El modelo es un BERT-base-uncased estándar (12 capas, 768 dimensiones ocultas, 12 cabezas de atención, ~110 M de parámetros) al que se le añade una capa de clasificación de 77 salidas, una por intención de Banking77. El ajuste fino se hizo con batch size 16, longitud máxima de 64 tokens, early stopping sobre accuracy de validación y una búsqueda de learning rate entre 2e-5, 3e-5 y 5e-5 seleccionada en validación.

Las cinco variantes corresponden a distintos presupuestos de datos etiquetados por intención: k=5, k=10, k=30 y k=50 ejemplos por intención (todas con lr=5e-5), y el conjunto completo de 8.997 mensajes (lr=3e-5). La semilla es 0 en todos los casos. El orden de las clases sigue `data/labels.csv` del repositorio del proyecto (orden alfabético), lo que es crítico para interpretar correctamente las predicciones. No se documenta uso de RLHF, DPO ni aumentación de datos; el entrenamiento es supervisado estándar con cross-entropy.

## Capacidades

- Clasificación de texto en 77 intenciones bancarias (consultas sobre tarjetas, transferencias, cargos, límites, etc.).
- Salida de logits/probabilidades por clase; no genera texto libre.
- No soporta tool calling ni function calling.
- No soporta razonamiento multi-paso ni comportamiento de agente.
- Capacidad multilingüe limitada al inglés.
- No dispone de modo thinking, visión ni audio.
- Apta para integración en pipelines de enrutamiento o triaje de consultas.

## Casos de uso

- Enrutamiento de consultas en un chatbot bancario: clasificar el mensaje entrante en una de las 77 intenciones para dirigirlo al flujo o al agente adecuado; el modelo está entrenado exactamente para esta taxonomía.
- Estudio de aprendizaje con pocos datos: comparar el rendimiento entre los checkpoints k=5, k=10, k=30, k=50 y full para analizar curvas de aprendizaje y elegir el presupuesto mínimo viable en producción.
- Baseline reproducible en investigación: servir como referencia BERT-base en experimentos de clasificación de intenciones frente a modelos mayores o enfoques de few-shot con LLM.
- Filtrado y preetiquetado de tickets: clasificar automáticamente grandes volúmenes de mensajes de soporte para priorizar y agrupar incidencias antes de la revisión humana.
- Detección de intenciones fuera de dominio: aunque no está entrenado para ello, sus probabilidades permiten identificar consultas con baja confianza y derivarlas a revisión manual.
- Prototipado rápido en entornos con recursos limitados: al ser un BERT-base, se puede servir en CPU o en una GPU consumer pequeña para demos y pruebas de concepto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona que los archivos provienen de las ejecuciones de Kaggle usadas en el informe del proyecto, pero no incluye métricas numéricas (accuracy, F1) por checkpoint.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16: ~0,25 GB de pesos (110 M de parámetros); en FP32, ~0,45 GB. Con overhead de activaciones y batch pequeño, menos de 1 GB en la mayoría de configuraciones.
- GPU recomendadas: cualquier GPU moderna sirve; una RTX 3060, RTX 4090, T4 o A10 son suficientes. También funciona en CPU para volúmenes moderados.
- Cabe holgadamente en cualquier GPU consumer, incluso en iGPU con suficiente memoria compartida.
- Opciones de despliegue: Hugging Face `transformers` (Pipeline de text-classification), TorchServe, ONNX Runtime, TGI (soporte limitado para clasificación), o exportación a ONNX para inferencia en CPU.
- Latencia y throughput estimados: no disponibles en la información proporcionada; en una GPU moderna se espera un throughput alto por ser un modelo pequeño, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| alyjup-842/banking77-a3-bert | ~110 M | 512 (entrenado a 64) | Clasificación 77 intenciones | Apache 2.0 | Hugging Face |
| google-bert/bert-base-uncased | ~110 M | 512 | Modelo base, sin cabeza de clasificación | Apache 2.0 | Hugging Face |
| Modelos fine-tuned sobre Banking77 de la comunidad | ~110 M (BERT-base) | 512 | Clasificación 77 intenciones | Variable (habitualmente Apache 2.0 o MIT) | Hugging Face |
| DistilBERT fine-tuned sobre Banking77 | ~66 M | 512 | Clasificación 77 intenciones | Apache 2.0 | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estas alternativas en la información proporcionada.

## Limitaciones y advertencias

- Solo inglés: no se ha entrenado ni evaluado en otros idiomas; su uso en castellano u otras lenguas no está respaldado.
- Dominio muy restringido: únicamente intenciones bancarias de Banking77; fuera de ese dominio las predicciones no son fiables.
- Riesgo de alucinación no aplica en sentido generativo, pero sí de clasificación errónea, especialmente en las variantes con pocos ejemplos (k=5, k=10).
- El orden de las clases es alfabético según `data/labels.csv`; usar otro orden invalida la interpretación de las salidas.
- Entrenado con max_length = 64: mensajes más largos se truncan y pueden perder información relevante.
- Repositorio con 0 descargas y 0 likes, sin validación externa de la comunidad; conviene reproducir las métricas antes de usarlo en producción.
- Licencia Apache 2.0 permite uso comercial, pero el dataset Banking77 es CC BY 4.0 y requiere atribución.
- No hay información sobre sesgos demográficos o de otro tipo; al ser un modelo de clasificación, los sesgos se manifestarían en el reparto de predicciones entre clases.

## Enlaces

- Hugging Face: https://huggingface.co/alyjup-842/banking77-a3-bert
- Modelo base: https://huggingface.co/google-bert/bert-base-uncased
- Dataset Banking77: https://huggingface.co/datasets/PolyAI/banking77
- Paper de Banking77 (Casanueva et al., 2020): https://arxiv.org/abs/2003.04807
- Paper de BERT (Devlin et al., 2018): https://arxiv.org/abs/1810.04805
