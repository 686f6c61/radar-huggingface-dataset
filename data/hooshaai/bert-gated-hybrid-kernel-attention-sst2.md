# Hooshaai/bert-gated-hybrid-kernel-attention-sst2

## Resumen

`bert-gated-hybrid-kernel-attention-sst2` es un checkpoint experimental de clasificación de sentimiento en inglés publicado por Hoosha AI (Mohammad Taha Majlesi) sobre la base de `google-bert/bert-base-uncased` (110M parámetros). El modelo sustituye los bloques de atención softmax cuadrática de las 12 capas del transformer por el mecanismo `gated_hybrid_kernel_attention` de la librería NeuralOps, con complejidad efectiva subcuadrática O(N) u O(N log N) frente a O(N²) de la atención multi-cabeza estándar.

El checkpoint se distribuye en formato modular "attention-only": solo se serializan los pesos de atención y la cabeza de clasificación en FP16 (`attention_weights.safetensors`, ~55 MB), mientras que los pesos congelados del BERT base se reconstruyen en tiempo de carga desde el repositorio original. El entrenamiento se realizó con el protocolo de destilación por representaciones cacheadas de NeuralOps sobre una NVIDIA GeForce RTX 3090 (24 GB), en 132 pasos de optimización y 53,9 segundos.

La relevancia de este modelo es fundamentalmente metodológica: sirve como sonda empírica para evaluar si un mecanismo de atención subcuadrática puede sustituir a la atención estándar en BERT y hasta qué punto la destilación recupera el rendimiento de la tarea. Los resultados publicados muestran que el estudiante alcanza solo un 51,38 % de exactitud en SST-2 frente al 91,63 % del profesor, por lo que no es un modelo apto para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT-base (transformer encoder, 12 capas) con atención `gated_hybrid_kernel_attention` |
| Parametros totales | 110M (base BERT); pesos específicos del repo: ~55 MB en FP16 (atención + cabeza de clasificación) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (no se especifica en la model card; BERT-base estándar admite 512 tokens) |
| Tipos de cuantizacion | No disponible (pesos publicados en FP16) |
| Idiomas soportados | Inglés (en) |
| Licencia | MIT |
| Formato de pesos | safetensors (FP16, `attention_weights.safetensors`); requiere `trust_remote_code=True` |

## Arquitectura y entrenamiento

El modelo parte de `bert-base-uncased` y reemplaza la atención softmax cuadrática de las 12 capas por `gated_hybrid_kernel_attention`, un mecanismo de atención híbrido con compuerta y kernel que, según la model card, ofrece complejidad operativa efectiva O(N) u O(N log N). La serialización es modular: el repositorio contiene únicamente los pesos de atención entrenados y la cabeza de clasificación (FP16, ~55 MB), y el shim de código remoto (`modeling_neuralops_bert.py`) inicializa los pesos congelados del BERT base desde `bert-base-uncased` y aplica los parámetros destilados en tiempo de carga.

El entrenamiento siguió el protocolo de destilación por representaciones cacheadas de NeuralOps (sin asignación de VRAM para el profesor, alineación offline de representaciones) en dos etapas: alineación de subespacio oculto y ajuste con KL de logits más entropía cruzada de la tarea. Se ejecutó en una RTX 3090 de 24 GB durante 53,9 segundos, con 132 pasos de optimización, un throughput efectivo de 20.065,3 tokens/s y un pico de VRAM de 23.021 MB. El conjunto de evaluación es la partición de validación de GLUE SST-2 (872 muestras de clasificación binaria).

## Capacidades

- Clasificación binaria de sentimiento en inglés (etiquetas 0 = negativo, 1 = positivo) sobre GLUE SST-2.
- Generación de logits de clasificación mediante `AutoModelForSequenceClassification` con `trust_remote_code=True`.
- Carga modular a través de la API `neuralops.hub.bert_zoo.load_pretrained_bert` o `neuralops.hub.load_surgeried_model`.
- Atención subcuadrática O(N) / O(N log N) como propiedad arquitectónica experimental.
- No dispone de generación de texto, tool calling, capacidades de agente, visión, audio ni modo de razonamiento extendido.

## Casos de uso

- Investigación sobre atención subcuadrática: punto de partida reproducible para comparar `gated_hybrid_kernel_attention` frente a atención softmax estándar en un backbone BERT congelado, midiendo exactitud y coste computacional en SST-2.
- Validación de protocolos de destilación: permite reproducir el protocolo NeuralOps de destilación con representaciones cacheadas y evaluar su eficacia en 132 pasos sobre una única GPU consumer.
- Benchmarking de eficiencia de atención: útil para medir escalado O(N) frente a O(N²) en secuencias largas dentro de un entorno controlado, aunque el modelo no está entrenado para tareas de producción.
- Pruebas de integración de la librería NeuralOps: sirve para verificar la carga modular de pesos "attention-only" y el shim de código remoto en pipelines de Hugging Face.
- Estudio de la brecha profesor-estudiante: caso de análisis de cuánto rendimiento se pierde al sustituir la atención sin un reentrenamiento completo (51,38 % frente a 91,63 %).
- Docencia y experimentación en destilación: ejemplo compacto (55 MB, 54 segundos de entrenamiento) para ilustrar alineación de subespacio y KL de logits en un entorno académico.

## Benchmarks y rendimiento

Evaluación publicada en la partición de validación de GLUE SST-2 (872 muestras):

| Metrica | Profesor (`bert-base-uncased`) | Estudiante pre-KD | Estudiante post-KD | Delta |
|---|---|---|---|---|
| Exactitud SST-2 | 91,63 % | 51,38 % | 51,38 % | +0,00 % |
| Entropía cruzada de validación | 0,2428 | No calibrada | 0,7238 | Convergida |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint descargable ocupa ~55 MB en FP16, pero al cargarse se reconstruye el BERT base completo (110M parámetros), por lo que el consumo real en memoria ronda los 400-500 MB en FP32 y ~220 MB en FP16.
- GPU recomendadas: cualquier GPU con al menos 1 GB de VRAM es suficiente para inferencia; el entrenamiento se realizó en una NVIDIA GeForce RTX 3090 (24 GB) con un pico de 23.021 MB.
- Cabe en GPU consumer: sí, en cualquier GPU consumer moderna (RTX 3060, RTX 4090, etc.) e incluso en CPU para inferencia puntual.
- Opciones de despliegue: Hugging Face Transformers con `trust_remote_code=True`, o la API de NeuralOps (`neuralops.hub`). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: durante el entrenamiento se registraron 20.065,3 tokens/s en una RTX 3090; no se publican cifras de latencia de inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | SST-2 (exactitud) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `Hooshaai/bert-gated-hybrid-kernel-attention-sst2` | 110M (base) | No disponible | 51,38 % | MIT | Hugging Face |
| `google-bert/bert-base-uncased` (profesor) | 110M | 512 tokens | 91,63 % (referencia en la model card) | Apache 2.0 | Hugging Face |
| BERT-base ajustado en SST-2 (referencia habitual) | 110M | 512 tokens | ~93 % (valor típico de la literatura, no verificado en esta ficha) | Apache 2.0 | Hugging Face |

La comparativa directa con el profesor muestra una pérdida de 40,25 puntos porcentuales de exactitud, lo que indica que el mecanismo subcuadrático no ha convergido a un rendimiento competitivo en esta configuración.

## Limitaciones y advertencias

- Rendimiento muy bajo: 51,38 % de exactitud en SST-2 equivale prácticamente a clasificación aleatoria en una tarea binaria; no debe usarse en producción.
- La destilación no mejoró la exactitud (delta +0,00 %); la entropía cruzada de validación (0,7238) sugiere una calibración pobre.
- Solo admite inglés y una única tarea (clasificación binaria de sentimiento); no es un modelo de propósito general.
- Requiere `trust_remote_code=True` y ejecución de código remoto (`modeling_neuralops_bert.py`), lo que implica riesgos de seguridad en entornos no controlados.
- El repositorio no incluye los pesos completos del BERT base; la carga depende de la disponibilidad de `bert-base-uncased` en el Hub.
- La model card contiene referencias a un identificador de organización distinto (`tahamajs`) en los ejemplos de código, lo que puede causar confusión al cargar el modelo.
- No se documentan sesgos específicos, pero al heredar el backbone de `bert-base-uncased` arrastra los sesgos conocidos de ese modelo.
- Licencia MIT: permite uso comercial, pero el estado experimental del checkpoint desaconseja cualquier despliegue real.
- Riesgo de alucinación no aplica directamente al ser un clasificador, pero la salida de probabilidades no es fiable dada la baja exactitud.

## Enlaces

- Hugging Face: https://huggingface.co/Hooshaai/bert-gated-hybrid-kernel-attention-sst2
- Repositorio NeuralOps: https://github.com/tahamajs/NeuralOps
- Licencia NeuralOps: https://github.com/tahamajs/NeuralOps/blob/main/LICENSE
- Modelo base: https://huggingface.co/bert-base-uncased
- Organización Hoosha AI en Hugging Face: https://huggingface.co/Hooshaai
