# Hooshaai/bert-positive-kernel-linear-attention-sst2

## Resumen

`Hooshaai/bert-positive-kernel-linear-attention-sst2` es un checkpoint de `bert-base-uncased` en el que los bloques de atención softmax cuadrática de las 12 capas del transformer se han sustituido por el mecanismo `positive_kernel_linear_attention` de la librería NeuralOps. Lo publica la organización Hoosha AI (autoría de Mohammad Taha Majlesi) dentro de su "Subquadratic Attention Zoo", un conjunto de variantes de BERT con atención subcuadrática de coste efectivo O(N) u O(N log N) frente al O(N²) de la multi-head attention estándar.

El modelo está ajustado para clasificación binaria de sentimiento en la tarea SST-2 de GLUE y se distribuye como pesos modulares "solo de atención" en FP16 (~55 MB en `attention_weights.safetensors`), que se aplican sobre los pesos congelados de `bert-base-uncased`, inicializados al vuelo por un shim de código remoto. Es relevante como banco de pruebas reproducible de atención subcuadrática sobre un backbone conocido y con licencia MIT, aunque su rendimiento publicado queda muy lejos del profesor original.

La model card reporta una accuracy de 49,20 % en la partición de validación de SST-2 (872 muestras) tras el protocolo de destilación por representaciones en caché de NeuralOps, frente al 91,63 % de `bert-base-uncased` como profesor. Es, por tanto, una sonda experimental de destilación subcuadrática (etiquetada por el autor como "Subquadratic Probe") más que un clasificador utilizable en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer BERT-base (12 capas) con atención `positive_kernel_linear_attention` subcuadrática en todas las capas |
| Parametros totales | ~110 M en el backbone `bert-base-uncased`; los pesos del repositorio cubren solo atención y cabeza de clasificación (~55 MB en FP16) |
| Parametros activos | No disponible (no es un modelo MoE) |
| Longitud de contexto | No disponible (el backbone BERT-base admite hasta 512 tokens; no se especifica en la ficha) |
| Tipos de cuantizacion | No disponible; los pesos se serializan en FP16 (`attention_only_fp16`) |
| Idiomas soportados | Inglés (`en`) |
| Licencia | MIT |
| Formato de pesos | `safetensors` (`attention_weights.safetensors`), FP16; requiere `trust_remote_code=True` |

## Arquitectura y entrenamiento

El modelo parte de `bert-base-uncased` y reemplaza la multi-head attention softmax cuadrática por `positive_kernel_linear_attention`, un mecanismo de kernel positivo que aproxima la atención con complejidad efectiva O(N) u O(N log N). El repositorio no sube los ~450 MB del backbone congelado: almacena únicamente los parámetros de atención destilados y la cabeza de clasificación de tarea en `attention_weights.safetensors` (~55 MB, FP16), y un módulo de código remoto (`modeling_neuralops_bert.py`) reconstruye el modelo cargando los pesos base de `bert-base-uncased` y aplicando encima los parámetros destilados.

El entrenamiento usa el "NeuralOps Cached Representation Distillation Protocol", una destilación offline en la que las representaciones del profesor se cachean para evitar reservar VRAM del profesor durante el ajuste. Según la model card, se ejecutó en una NVIDIA GeForce RTX 3090 de 24 GB (clúster HPC de Sharif), con 169 pasos de optimización en dos etapas (alineamiento de subespacio oculto y, después, KL sobre logits más entropía cruzada de tarea), 53,0 s de duración total, 26 134,4 tokens/s de throughput efectivo y un pico de 10 779 MB de VRAM.

## Capacidades

- Clasificación binaria de sentimiento en inglés (SST-2), con salida de 2 clases (0 = negativo, 1 = positivo).
- Atención subcuadrática experimental: sirve como implementación de referencia de `positive_kernel_linear_attention` sobre BERT.
- Integración con `AutoModelForSequenceClassification` de Transformers mediante código remoto (`trust_remote_code=True`).
- Carga modular a través de la API de NeuralOps (`load_pretrained_bert` y `load_surgeried_model`).
- No soporta generación de texto, tool calling, agentes, razonamiento multi-paso, visión ni audio.
- Multilingüismo: solo inglés.

## Casos de uso

- Investigación en atención subcuadrática: comparar `positive_kernel_linear_attention` frente a softmax MHA en un backbone BERT fijo, con protocolo de destilación reproducible y telemetría de hardware publicada.
- Reproducción de experimentos de destilación con representaciones en caché: el protocolo descrito (169 pasos, 53 s en RTX 3090) permite replicar el pipeline sin asignar VRAM al profesor.
- Banco de pruebas de serialización modular de pesos: validar el formato `attention_only_fp16` y el shim de código remoto que reconstruye el backbone congelado al vuelo.
- Evaluación de la degradación por sustitución de atención: cuantificar la caída de accuracy (91,63 % → 49,20 %) al cambiar el mecanismo de atención sin reentrenar el backbone.
- Docencia y divulgación: ejemplo mínimo de cómo se sustituye un bloque de atención en BERT y se publica solo el delta de parámetros (~55 MB frente a ~450 MB).
- Prototipado de análisis de sentimiento en inglés con fines exploratorios, siempre que se asuma que el modelo está cerca del azar en SST-2 y no es apto para decisiones reales.

## Benchmarks y rendimiento

Evaluación publicada en la partición de validación de GLUE SST-2 (872 muestras de clasificación binaria):

| Metrica | Profesor (`bert-base-uncased`) | Estudiante pre-KD | Modelo destilado post-KD | Delta |
|---|---:|---:|---:|---:|
| Accuracy SST-2 | 91,63 % | 51,03 % | 49,20 % | -1,83 % |
| Entropía cruzada de validación | 0,2428 | No calibrada | 0,7050 | Convergida |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM en inferencia: el repositorio descarga ~55 MB en FP16, pero el modelo completo necesita cargar el backbone `bert-base-uncased` (~110 M de parámetros, ~440 MB en FP32, ~220 MB en FP16) más el tokenizador; el pico real depende del framework y del tamaño de lote.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM es suficiente para inferencia; el entrenamiento publicado usó una RTX 3090 de 24 GB con un pico de 10 779 MB.
- Cabe en GPU de consumo: sí, en tarjetas como RTX 3060, RTX 4060, RTX 4090 o incluso iGPU con suficiente memoria compartida para lotes pequeños.
- Opciones de despliegue: `transformers` con `trust_remote_code=True`, la API de NeuralOps (`neuralops.hub`); no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (los pesos son un delta propietario en safetensors, no un formato estándar de esos motores).
- Latencia y throughput: el autor reporta 26 134,4 tokens/s durante el entrenamiento en RTX 3090; no hay cifras de latencia de inferencia publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Accuracy SST-2 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `Hooshaai/bert-positive-kernel-linear-attention-sst2` | ~110 M (delta de ~55 MB) | No disponible (backbone 512) | 49,20 % | MIT | Hugging Face, requiere código remoto |
| `google-bert/bert-base-uncased` | 110 M | 512 | 91,63 % (profesor reportado; el backbone sin ajustar no es clasificador SST-2) | Apache 2.0 | Hugging Face |
| `textattack/bert-base-uncased-SST-2` (referencia de la tarea) | 110 M | 512 | ~92-93 % típico en la literatura; no verificado en esta información | Apache 2.0 | Hugging Face |
| `distilbert-base-uncased-finetuned-sst-2-english` (referencia de la tarea) | 66 M | 512 | ~91 % típico en la literatura; no verificado en esta información | Apache 2.0 | Hugging Face |

Las cifras de las dos filas de referencia marcadas como "no verificadas" no provienen de la información proporcionada y deben tratarse como orientativas; la única cifra confirmada en esta ficha es el 91,63 % del profesor y el 49,20 % del estudiante.

## Limitaciones y advertencias

- Rendimiento muy bajo: 49,20 % de accuracy en SST-2 con 872 muestras equivale prácticamente a una clasificación aleatoria en una tarea binaria; no debe usarse en producción ni para decisiones reales.
- El modelo es una sonda experimental ("Subquadratic Probe"): el propio autor indica que el estudiante pre-KD estaba sin calibrar y que el post-KD converge con entropía cruzada 0,7050, muy superior a la del profesor (0,2428).
- Solo inglés y solo clasificación binaria de sentimiento; no tiene capacidades generativas, de razonamiento ni de tool calling.
- Requiere `trust_remote_code=True`, lo que implica ejecutar código Python arbitrario del repositorio; hay que auditar `modeling_neuralops_bert.py` antes de cargarlo.
- Los pesos no son autocontenidos: sin descargar `bert-base-uncased` el modelo no funciona, y la lógica de reconstrucción depende de la versión de la librería NeuralOps.
- El repositorio aparece con 0,0 GB de tamaño reportado y 34 descargas, lo que sugiere un artefacto poco validado por la comunidad.
- Riesgo de sesgos heredados de `bert-base-uncased` y de los datos de entrenamiento de BERT en inglés.
- Licencia MIT: permite uso comercial y modificación, pero sin garantía alguna; con este nivel de accuracy el uso comercial no es aconsejable.
- Las URLs de la model card apuntan a la organización `tahamajs` mientras el repositorio está bajo `Hooshaai`; conviene verificar que ambos apuntan al mismo artefacto.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Hooshaai/bert-positive-kernel-linear-attention-sst2
- Modelo base: https://huggingface.co/bert-base-uncased
- Repositorio NeuralOps: https://github.com/tahamajs/NeuralOps
- Licencia NeuralOps: https://github.com/tahamajs/NeuralOps/blob/main/LICENSE
- Paper, blog o demo adicionales: no disponible
