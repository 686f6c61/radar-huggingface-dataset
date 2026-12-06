# alice16/exemple1-finetuned-dataset

## Resumen

`alice16/exemple1-finetuned-dataset` es un modelo de clasificación de texto obtenido mediante fine-tuning supervisado de `projecte-aina/roberta-base-ca-v2`, un encoder RoBERTa preentrenado en catalán por el Projecte Aina (Barcelona Supercomputing Center). El ajuste se ha realizado sobre el conjunto `dair-ai/emotion`, un corpus de clasificación de emociones en inglés, lo que introduce una discrepancia idiomática entre el preentrenamiento (catalán) y la tarea de ajuste (inglés).

Se trata de un artefacto de carácter experimental: la model card está generada automáticamente por el `Trainer` de Hugging Face, no incluye descripción de uso previsto ni datos de evaluación más allá de una única epoch de entrenamiento, y no declara resultados en el `model-index`. Con 124.653.325 parámetros y un tamaño de repositorio de 1,5 GB, es un modelo ligero orientado a inferencia en CPU o GPU de consumo.

Su relevancia es limitada fuera del contexto de reproducción de experimentos: sirve como ejemplo de pipeline de fine-tuning sobre un encoder catalán y como punto de partida para tareas de clasificación de emociones, pero no debe considerarse un modelo listo para producción sin una evaluación adicional y un reentrenamiento sobre datos en el idioma objetivo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (RoBERTa base, fine-tuning de clasificación) |
| Parametros totales | 124.653.325 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible en la informacion proporcionada (el modelo base RoBERTa emplea 512 tokens) |
| Tipos de cuantizacion | no disponible (pesos en safetensors, sin variantes GGUF/ONNX publicadas) |
| Idiomas soportados | no disponible; el modelo base esta preentrenado en catalan y el dataset de ajuste es en ingles |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |
| Pipeline | text-classification |
| Modelo base | projecte-aina/roberta-base-ca-v2 |
| Dataset de ajuste | dair-ai/emotion |
| Tamano del repositorio | 1,5 GB |
| Descargas | 82 |
| Likes | 0 |

## Arquitectura y entrenamiento

El modelo es un encoder RoBERTa de tamaño base (12 capas, 768 dimensiones ocultas, 12 cabezas de atención, ~125 M de parámetros) con una cabeza de clasificación de secuencias superpuesta. El preentrenamiento procede de `projecte-aina/roberta-base-ca-v2`, un checkpoint entrenado con objetivos de masked language modeling sobre corpus en catalán. El fine-tuning se ha realizado sobre `dair-ai/emotion`, un dataset de clasificación de emociones (seis clases: sadness, joy, love, anger, fear, surprise) con textos en inglés.

Los hiperparámetros declarados son: learning rate 2e-5, batch size de entrenamiento y evaluación de 64, semilla 42, optimizador AdamW con betas (0,9; 0,999) y epsilon 1e-8, scheduler lineal y una única epoch sobre 155 pasos de entrenamiento. No se documenta ningún proceso de RLHF, DPO ni ajuste por preferencias, algo esperable en un modelo de clasificación. Tampoco se especifica el número de tokens de entrenamiento ni la composición del corpus más allá del nombre del dataset.

## Capacidades

- Clasificación de texto multietiqueta (en la práctica, clasificación de una única etiqueta por secuencia) sobre seis categorías emocionales del dataset `dair-ai/emotion`.
- Inferencia sobre textos cortos en inglés, idioma del corpus de ajuste.
- Compatible con el pipeline `text-classification` de Transformers y con `endpoints_compatible` (etiqueta declarada en el repositorio).
- No soporta generación de texto: es un encoder, no un modelo causal.
- No dispone de tool calling ni function calling.
- No soporta razonamiento multi-paso ni comportamiento agéntico.
- No tiene capacidades multimodales (visión, audio) ni modo thinking.
- Capacidad multilingüe no documentada; el preentrenamiento en catalán y el ajuste en inglés generan una mezcla idiomática no evaluada.

## Casos de uso

- Reproducción de experimentos académicos: sirve como referencia para validar pipelines de fine-tuning con `Trainer` sobre encoders catalanes, comparando hiperparámetros y curvas de pérdida con otros checkpoints.
- Clasificación de emociones en reseñas o comentarios cortos en inglés: el modelo puede etiquetar textos de una o dos frases en seis categorías emocionales, aunque requiere validación previa sobre el dominio concreto.
- Prototipado rápido de un clasificador de sentimiento/emoción: al ser un modelo de 125 M de parámetros, permite iterar en local con tiempos de inferencia de milisegundos en CPU.
- Filtrado de contenido en pipelines de moderación: como primera capa para detectar mensajes con carga emocional negativa (anger, fear, sadness) antes de un análisis más profundo.
- Etiquetado asistido de datasets: generación de etiquetas preliminares sobre corpus en inglés que después se revisan manualmente, reduciendo el coste de anotación.
- Base para fine-tuning posterior en catalán: partiendo del encoder catalán, se puede reajustar sobre un corpus de emociones en catalán para corregir la discrepancia idiomática del checkpoint actual.
- Docencia y tutoriales: ejemplo mínimo de model card autogenerada y de flujo `Trainer` + `safetensors` para enseñar el ciclo completo de ajuste y publicación en Hugging Face.

## Benchmarks y rendimiento

El `model-index` del autor no contiene resultados (`results: []`). Los únicos datos de evaluación disponibles son los de validación durante el entrenamiento, declarados en la model card:

| Metrica | Valor | Contexto |
|---|---|---|
| Validation loss | 1,9680 | Epoch 1, step 155 |
| Accuracy | 0,5962 | Epoch 1, step 155 |
| F1 | 0,5178 | Epoch 1, step 155 |

No se han publicado resultados de benchmarks estandar (MMLU, GLUE, etc.) en la informacion disponible. Los valores anteriores corresponden a una única epoch y no deben interpretarse como rendimiento final del modelo.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: ~500 MB (125 M parámetros × 4 bytes) más activaciones y overhead del runtime.
- VRAM estimada en fp16/bf16: ~250 MB de pesos, con overhead adicional según el framework.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; funciona en RTX 3060, RTX 4090, A100 y H100 sin aprovechar su capacidad completa.
- Cabe holgadamente en GPU de consumo e incluso en CPU: la inferencia en CPU sobre lotes pequeños es viable en pocos milisegundos por secuencia.
- Opciones de despliegue: `transformers` con `pipeline("text-classification")`, TorchServe, FastAPI + `transformers`, o exportación a ONNX para optimización. No hay artefactos GGUF ni soporte documentado en llama.cpp u Ollama (son entornos para modelos generativos).
- Latencia y throughput: no disponibles de forma oficial; por el tamaño del modelo se espera un throughput de miles de secuencias por segundo en GPU moderna con batch grande, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| alice16/exemple1-finetuned-dataset | 124,6 M | no disponible (base RoBERTa: 512) | Clasificacion de emociones | apache-2.0 | Hugging Face |
| projecte-aina/roberta-base-ca-v2 | ~125 M | 512 | MLM / encoder base en catalan | no disponible en esta ficha | Hugging Face |
| roberta-base (Facebook AI) | ~125 M | 512 | MLM / encoder base en ingles | MIT | Hugging Face |
| bhadresh-savani/bert-base-uncased-emotion | ~110 M | 512 | Clasificacion de emociones en ingles | no disponible en esta ficha | Hugging Face |

La comparación con `bert-base-uncased-emotion` es la más directa por tarea e idioma, aunque no se dispone de métricas comparables publicadas en esta ficha. Frente a `roberta-base`, el checkpoint aquí descrito añade la cabeza de clasificación y el ajuste sobre `dair-ai/emotion`, pero pierde la coherencia idiomática al combinar preentrenamiento catalán con ajuste inglés.

## Limitaciones y advertencias

- Discrepancia idiomática: el encoder se preentrenó en catalán y se ajustó sobre un corpus en inglés, lo que puede degradar la calidad de las representaciones en ambos idiomas y no ha sido evaluado.
- Model card incompleta: las secciones "Model description", "Intended uses & limitations" y "Training and evaluation data" contienen literalmente "More information needed".
- Entrenamiento mínimo: una sola epoch sobre 155 pasos, con accuracy de validación de 0,5962 y F1 de 0,5178; insuficiente para considerar el modelo convergido.
- Riesgo de sobreajuste y de sesgos del dataset `dair-ai/emotion`, que no está documentado en esta ficha en cuanto a composición demográfica ni dominio.
- No apto para producción sin reentrenamiento y evaluación sobre el dominio e idioma objetivo.
- Sin datos de benchmarks estandar ni comparativas oficiales con modelos equivalentes.
- Licencia apache-2.0 permisiva para uso comercial, pero el modelo base `projecte-aina/roberta-base-ca-v2` debería verificarse por separado para confirmar compatibilidad.
- Sin soporte documentado de cuantización ni de formatos alternativos (GGUF, ONNX), lo que limita el despliegue en entornos de bajos recursos más allá de fp32/fp16 en PyTorch.
- El identificador del repositorio (`exemple1-finetuned-dataset`) sugiere un carácter de ejemplo o prueba, no un modelo mantenido.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alice16/exemple1-finetuned-dataset
- Modelo base: https://huggingface.co/projecte-aina/roberta-base-ca-v2
- Dataset de ajuste: https://huggingface.co/datasets/dair-ai/emotion
- Projecte Aina (BSC): https://projecteaina.cat/
- Documentación del pipeline `text-classification`: https://huggingface.co/docs/transformers/main/en/tasks/sequence_classification
