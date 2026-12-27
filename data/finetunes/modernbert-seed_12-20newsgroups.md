# finetunes/modernbert-seed_12-20newsgroups

## Resumen

modernbert-seed_12-20newsgroups es un modelo de clasificación de texto en inglés obtenido mediante ajuste fino de answerdotai/ModernBERT-base sobre el conjunto de datos SetFit/20_newsgroups, que contiene 20 categorías temáticas de grupos de noticias. Lo publica el perfil «finetunes» como parte de una serie de 20 ejecuciones del mismo entrenamiento que solo difieren en la semilla de ajuste fino (en este caso, la semilla 12), con el objetivo de estudiar la variabilidad entre semillas.

No pretende ser un clasificador de producción, sino una pieza de un experimento de reproducibilidad: el repositorio incluye los logits y embeddings de evaluación para cada ejemplo del conjunto de prueba, lo que permite analizar la estabilidad de las predicciones. Con 149.620.244 parámetros en safetensors, una ventana de 512 tokens y una licencia Apache 2.0, su interés radica en la trazabilidad completa del entrenamiento (commit, versiones de paquetes, hardware y semilla) y en el bajo coste de ejecución del ajuste fino.

Es relevante ahora porque documenta un procedimiento determinista y verificable aplicado a la arquitectura ModernBERT, un transformer encoder moderno con contexto ampliado, y ofrece artefactos que facilitan la investigación sobre calibración, incertidumbre y comparación entre semillas en clasificación de texto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (transformer encoder), ajustado con una cabeza lineal de clasificación de 20 clases |
| Parametros totales | 149.620.244 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens durante el ajuste fino (secuencias truncadas); la arquitectura base ModernBERT admite contextos mayores, no documentados en la model card |
| Tipos de cuantizacion | no disponible (no se listan cuantizaciones publicadas; el peso se distribuye en safetensors) |
| Idiomas soportados | inglés (en) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (repo de 0,6 GB, librería transformers) |

## Arquitectura y entrenamiento

El modelo parte de answerdotai/ModernBERT-base (commit 8949b909ec900327062f0ebf497f51aef5e6f0c8) y se ajusta sobre SetFit/20_newsgroups (commit f1b91292074e7cfb69be58b642d583ec262f30ed), entrenando con la partición train y evaluando en test. La configuración de entrenamiento es max_length 512 con truncado, 4 épocas, batch 8 con 2 pasos de acumulación, AdamW con tasa de aprendizaje 5e-05, weight decay 0.01, programación lineal con 6 % de warmup y precisión bf16. No hubo selección de modelo: se publica el modelo resultante de la última época.

El ajuste fino empleó la semilla 12 para la inicialización de la cabeza clasificadora, el dropout y el orden de los datos, y se activaron algoritmos deterministas; la igualdad bit a bit solo se garantiza con la misma GPU y la misma pila de software. El entrenamiento completo tardó 3,7 minutos en una NVIDIA GeForce RTX 5070 Ti con CUDA 13.2 y cuDNN 92801. El repositorio incluye código, configuración y uv.lock en training/, además de eval_logits.npy (logits de cada ejemplo de test en orden del conjunto de datos) y eval_embeddings.npy en float16 (entrada de la capa lineal final para los mismos ejemplos). Se indica que, con la estrategia train_sampling_strategy: group_by_length, transformers 5 agrupa también los lotes de evaluación por longitud; los logits publicados se reordenaron a orden del test invirtiendo el LengthGroupedSampler con semilla.

## Capacidades

- Clasificación de texto en inglés en 20 categorías temáticas de grupos de noticias (clases de 20newsgroups).
- Generación de logits por clase y representaciones internas (embeddings de la entrada de la capa lineal final) para análisis de confianza y calibración.
- Inferencia mediante la tubería text-classification de transformers.
- Compatibilidad con Text Embeddings Inference y endpoints (según las etiquetas del repositorio).
- No dispone de tool calling, modo agente, razonamiento multi-paso, visión, audio ni modo de pensamiento (etiquetas think).
- Soporte multilingüe limitado al inglés, según la metadata (language: en).
- Capacidades orientadas a investigación de variabilidad entre semillas más que a tareas generativas.

## Casos de uso

- Clasificación de noticias o boletines por temática: el modelo asigna una de las 20 categorías de 20newsgroups a textos en inglés, directamente con la tubería text-classification y un máximo de 512 tokens por documento truncado.
- Estudio de variabilidad entre semillas: al formar parte de un conjunto de 20 ejecuciones con idénticos datos e hiperparámetros salvo la semilla, permite comparar exactamente el efecto de la semilla (12 en este caso) sobre la precisión y el F1 macro.
- Análisis de calibración e incertidumbre: eval_logits.npy permite estudiar la distribución de probabilidades y el comportamiento de la cabeza clasificadora sin volver a ejecutar inferencia, y eval_embeddings.npy facilita análisis de separabilidad en el espacio previo a la capa lineal.
- Enrutado de contenido en un pipeline de ingestión documental: como etapa barata de clasificación temática previa a modelos generativos o índices de búsqueda, con 149,6 M de parámetros y ejecución en GPU de consumo.
- Reproducción de experimentos y auditoría: el repositorio documenta commit, versiones exactas de accelerate, datasets, huggingface-hub, numpy, scikit-learn, torch y transformers, y el hardware empleado, lo que permite reproducir el ajuste en 3,7 minutos en una GPU equivalente.
- Evaluación comparativa de arquitecturas de encoder: el modelo sirve como referencia reproducible de ModernBERT-base ajustado a un banco estandarizado, útil para contrastar con otros encoders (BERT, RoBERTa, DeBERTa) bajo el mismo protocolo.
- Pruebas de integración de despliegue: con 0,6 GB de repositorio en safetensors y soporte de pipeline de transformers y de Text Embeddings Inference, se puede validar el despliegue en un endpoint de clasificación.

## Benchmarks y rendimiento

Resultados declarados por el autor en el model-index de la model card (no verificados), sobre la partición test de SetFit/20_newsgroups:

| Tarea | Dataset y partición | Métrica | Valor |
|---|---|---|---|
| Text Classification | 20newsgroups, test | Accuracy | 0,7293 |
| Text Classification | 20newsgroups, test | Macro F1 | 0,7210 |

No se han publicado otros resultados de benchmarks (MMLU, HumanEval, GSM8K, etc.) en la información disponible. La model card no incluye comparaciones con otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita en la información. Con 149,6 M de parámetros y pesos en safetensors (fp32 o bf16 según el checkpoint), la inferencia en bf16 ocupa holgadamente menos de 1 GB de memoria de modelo; el tamaño del repositorio es de 0,6 GB.
- GPU empleada para el ajuste fino: NVIDIA GeForce RTX 5070 Ti (CUDA 13.2, cuDNN 92801); el entrenamiento (4 épocas, batch 8 × 2, max_length 512, bf16) tardó 3,7 minutos.
- Cabe en GPU de consumo: sí, el ajuste fino se realizó en una RTX 5070 Ti y la inferencia en una GPU de consumo con menos de 1 GB de pesos es viable.
- Opciones de despliegue: transformers (pipeline text-classification), Text Embeddings Inference (según las etiquetas endpoints_compatible y text-embeddings-inference) y endpoints de Hugging Face. No se documentan despliegues con vLLM, llama.cpp, Ollama ni TGI para este checkpoint.
- Latencia y throughput: no disponibles en la información proporcionada.
- Entorno probado: Python 3.13.18 sobre Linux (kernel 7.0.0-48-generic, x86_64, glibc 2.43), con accelerate 1.16.0, datasets 5.2.0, huggingface-hub 2.8.0, numpy 2.5.5, scikit-learn 1.10.0, torch 2.16.0 y transformers 5.27.1.

## Comparativa con modelos similares

No se dispone de datos de rendimiento de modelos comparables en la información proporcionada. A modo de referencia estructural (sin cifras de rendimiento comparables):

| Modelo | Parámetros | Contexto en ajuste | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| modernbert-seed_12-20newsgroups | 149.620.244 | 512 tokens (truncado) | Clasificación de texto en 20 clases (20newsgroups) | apache-2.0 | Hugging Face (repo finetunes/modernbert-seed_12-20newsgroups) |
| answerdotai/ModernBERT-base | no disponible en la información (modelo base) | no disponible en la información | Encoder de propósito general, base para ajuste fino | no disponible en la información | Hugging Face |
| Otros ajustes de ModernBERT-base sobre 20newsgroups (otras semillas de la serie) | 149.620.244 | 512 tokens | Clasificación de texto en 20 clases | apache-2.0 (según la serie) | Hugging Face (perfil finetunes) |

No se conocen cifras de accuracy o macro F1 de los modelos comparables dentro de la información disponible; cualquier comparación de rendimiento numérica sería no disponible.

## Limitaciones y advertencias

- Modelo de investigación: la model card indica explícitamente que es una de 20 ejecuciones destinadas a estudiar la variación entre semillas; no está presentado como modelo de producción ni se realizó selección de modelo (se publica la última época).
- Sesgos: no hay documentación sobre sesgos del modelo base ni del conjunto de datos; 20newsgroups es un corpus de los años noventa, con temáticas y vocabulario propios de esa época y del inglés de grupos de noticias.
- Riesgo de alucinación: no aplica generación de texto libre, pero un clasificador con accuracy 0,7293 y macro F1 0,7210 presenta una tasa de error elevada en 20 clases; no debe usarse en decisiones críticas sin validación adicional.
- Limitaciones de contexto: durante el ajuste fino las secuencias se truncan a 512 tokens, por lo que la información más allá de esa longitud se pierde; la model card no documenta experimentos con contextos superiores.
- Limitación de idioma: metadata en inglés únicamente; el rendimiento en otros idiomas no está documentado y no puede asumirse.
- Restricciones de licencia: Apache 2.0 permite uso comercial con obligación de conservar avisos de licencia y copyright; los términos del conjunto de datos SetFit/20_newsgroups y del modelo base deben verificarse por separado.
- Reproducibilidad condicionada: la igualdad bit a bit solo se garantiza con la misma GPU (RTX 5070 Ti) y la misma pila de software; los resultados declarados en el model-index no están verificados (verified: false).
- Repositorio recién creado: 0 descargas y 0 likes en el momento de la consulta, sin validación por terceros.
- Artefactos auxiliares: eval_logits.npy está en orden del conjunto de datos de test, no en el orden del sampler de evaluación; manipulaciones posteriores de estos archivos pueden invalidar comparaciones con metrics.json.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/finetunes/modernbert-seed_12-20newsgroups
- Modelo base: https://huggingface.co/answerdotai/ModernBERT-base
- Conjunto de datos: https://huggingface.co/datasets/SetFit/20_newsgroups
- Documentación de la tarea text-classification (transformers): no disponible como enlace específico en la información proporcionada
- Documentación de Text Embeddings Inference: no disponible como enlace específico en la información proporcionada
