# Hooshaai/bert-preconditioned-gdn-attention-sst2

## Resumen

`Hooshaai/bert-preconditioned-gdn-attention-sst2` es un checkpoint experimental de clasificación de sentimiento en inglés que parte de `bert-base-uncased` (110 M de parámetros, 12 capas) y sustituye los bloques de atención softmax cuadrática por el mecanismo `preconditioned_gdn_attention` de la librería NeuralOps, con complejidad efectiva subcuadrática (O(N) u O(N log N) según el autor). El modelo se ha ajustado y evaluado sobre la tarea SST-2 del benchmark GLUE mediante un protocolo de destilación con caché offline de representaciones del profesor, ejecutado en una única NVIDIA RTX 3090 de 24 GB.

Su relevancia es metodológica más que de rendimiento: sirve como sonda de viabilidad para reemplazar atención cuadrática por mecanismos subcuadráticos en BERT sin reentrenar los pesos base. El resultado publicado es bajo —49,08 % de accuracy en la partición de validación de SST-2 (872 muestras) frente al 91,63 % del profesor `bert-base-uncased`—, por lo que debe interpretarse como un experimento de investigación y no como un clasificador listo para producción.

El repositorio es de tipo modular: solo serializa los pesos de atención y la cabeza de clasificación en FP16 (`attention_weights.safetensors`, unos 55 MB), y el código remoto reconstruye el resto de BERT congelado desde `bert-base-uncased`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer BERT-Base (12 capas) con atención `preconditioned_gdn_attention` subcuadrática en lugar de softmax cuadrática |
| Parametros totales | 110 M (base `bert-base-uncased`); el repo solo almacena los pesos de atención y la cabeza de clasificación |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible de forma explícita; heredada de `bert-base-uncased` (512 tokens) |
| Tipos de cuantizacion | Pesos publicados en FP16; no se documentan otras cuantizaciones |
| Idiomas soportados | Inglés (`en`) |
| Licencia | MIT |
| Formato de pesos | `safetensors` (`attention_weights.safetensors`, FP16, ~55 MB) |
| Libreria | `neuralops` (requiere `trust_remote_code=True`) |
| Tarea | Clasificación de texto binaria (sentimiento, SST-2) |
| Dataset | GLUE / SST-2 |

## Arquitectura y entrenamiento

El modelo mantiene el esqueleto de `bert-base-uncased` (encoder de 12 capas, 768 de dimensión oculta, 110 M de parámetros) pero reemplaza la atención multi-cabeza softmax estándar por `preconditioned_gdn_attention`, un mecanismo de la Attention Zoo de NeuralOps que el autor describe con escalado subcuadrático O(N) u O(N log N). Los pesos base de BERT permanecen congelados y se inicializan al vuelo desde el checkpoint original; el repositorio solo contiene los parámetros de atención destilados y la cabeza de clasificación.

El entrenamiento sigue el protocolo de destilación con caché de representaciones de NeuralOps, con dos etapas: alineación de subespacio de estados ocultos y, después, KL sobre logits más entropía cruzada de la tarea. Se ejecutó en una RTX 3090 de 24 GB con 13 pasos de optimización, 61,2 s de duración total, 1740,5 tokens/s de throughput efectivo y un pico de VRAM de 7419 MB. No se documenta el número de tokens de entrenamiento ni la composición completa del dataset más allá de GLUE/SST-2, ni si hubo RLHF o DPO (no aplica a un clasificador).

## Capacidades

- Clasificación binaria de sentimiento en inglés (0 = negativo, 1 = positivo) sobre la tarea SST-2.
- Encoder BERT con atención subcuadrática, pensado para explorar escalado en secuencias largas.
- Pesos modulares de atención que pueden cargarse sobre el BERT base congelado.
- No soporta generación de texto, tool calling, agentes, visión ni audio.
- Capacidad multilingüe: no; solo inglés.
- No dispone de modo de razonamiento ni etiquetas think.

## Casos de uso

- Investigación sobre atención subcuadrática: sirve como línea base reproducible para comparar `preconditioned_gdn_attention` frente a atención softmax en BERT, cargando los pesos modulares con `load_pretrained_bert(attention_type="preconditioned_gdn_attention", ...)`.
- Experimentos de destilación con caché offline: el protocolo de representaciones cacheadas permite reproducir la destilación en una sola GPU consumer de 24 GB, útil para validar técnicas de Knowledge Distillation sin asignar VRAM al profesor.
- Benchmark de eficiencia de memoria: con un pico de 7419 MB y 55 MB de pesos descargables, es adecuado para medir consumo y throughput de mecanismos de atención alternativos en entornos limitados.
- Pruebas de integración de la librería NeuralOps: valida el flujo `trust_remote_code=True` y la API `load_surgeried_model` en pipelines de evaluación propios.
- Docencia y formación: ejemplo práctico de sustitución de bloques de atención en un transformer preentrenado y de serialización modular de pesos.
- Prototipado de clasificación de texto: puede usarse como punto de partida para fine-tuning adicional en tareas de sentimiento en inglés, aunque su accuracy actual (49,08 %) está al nivel de azar y requiere reentrenamiento antes de cualquier uso real.

## Benchmarks y rendimiento

Evaluación publicada por el autor sobre la partición de validación de GLUE SST-2 (872 muestras binarias):

| Metrica | Profesor (`bert-base-uncased`) | Estudiante pre-KD | Modelo destilado |
|---|---:|---:|---:|
| Accuracy SST-2 | 91,63 % | 49,08 % | 49,08 % |
| Entropía cruzada de validación | 0,2428 | No calibrada | 0,8858 |
| Delta de accuracy | — | — | +0,00 % |

Telemetría de entrenamiento: RTX 3090 24 GB, 61,2 s, 13 pasos, 1740,5 tokens/s, pico de VRAM 7419 MB. No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint descargable ocupa ~55 MB en FP16, pero al reconstruirse el BERT base completo (110 M de parámetros) el consumo real ronda los 0,5-1 GB en FP16/FP32, más el overhead de PyTorch.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM es suficiente; el autor entrenó en una RTX 3090 de 24 GB con pico de 7419 MB.
- Cabe en GPU consumer: sí, en GTX 1060 6 GB, RTX 2060, RTX 3060, RTX 4090 y similares; también en CPU para inferencia puntual.
- Opciones de despliegue: `transformers` con `AutoModelForSequenceClassification` y `trust_remote_code=True`, o la API de NeuralOps (`load_pretrained_bert` / `load_surgeried_model`). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no se publican cifras de inferencia; solo el throughput de entrenamiento (1740,5 tokens/s en RTX 3090).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | SST-2 accuracy | Licencia | Disponibilidad |
|---|---:|---:|---:|---|---|
| `Hooshaai/bert-preconditioned-gdn-attention-sst2` | 110 M (55 MB en repo) | 512 (heredado) | 49,08 % | MIT | Hugging Face, requiere `trust_remote_code` |
| `google-bert/bert-base-uncased` (profesor) | 110 M | 512 | 91,63 % (referencia del autor) | Apache 2.0 | Hugging Face |
| `textattack/bert-base-uncased-SST-2` | 110 M | 512 | ~92-93 % (referencia habitual en la literatura) | Apache 2.0 | Hugging Face |
| `distilbert-base-uncased-finetuned-sst-2-english` | 66 M | 512 | ~91 % (referencia habitual) | Apache 2.0 | Hugging Face |

La comparativa muestra que el modelo es una sonda de investigación: su accuracy está muy por debajo de los clasificadores BERT estándar ajustados en SST-2, y su interés está en el mecanismo de atención, no en el rendimiento de la tarea.

## Limitaciones y advertencias

- Rendimiento muy bajo: 49,08 % de accuracy en SST-2 equivale prácticamente a clasificación aleatoria en una tarea binaria; no debe usarse en producción sin reentrenamiento.
- El delta de destilación es +0,00 %, lo que indica que la etapa de destilación no mejoró la sonda subcuadrática en los 13 pasos ejecutados.
- Sesgos: hereda los sesgos de `bert-base-uncased` y del dataset SST-2 (reseñas de cine en inglés); no se han realizado evaluaciones de sesgo.
- Riesgo de alucinación: no aplica como generador, pero la calibración de probabilidades es dudosa (entropía cruzada de 0,8858 frente a 0,2428 del profesor).
- Limitaciones de idioma: solo inglés.
- Limitaciones de contexto: no se documenta explícitamente la ventana; se asume la de BERT base (512 tokens).
- Restricciones de licencia: MIT, permisiva para uso comercial, pero el código remoto (`modeling_neuralops_bert.py`) debe auditarse antes de ejecutarlo con `trust_remote_code=True`.
- Dependencia de código remoto y de la librería NeuralOps, lo que añade riesgo de mantenimiento y de reproducibilidad.
- El model card cita el repositorio `tahamajs/bert-preconditioned-gdn-attention-sst2` en los ejemplos, mientras que el ID real es `Hooshaai/bert-preconditioned-gdn-attention-sst2`; conviene verificar la ruta antes de cargar el modelo.
- No se documentan datos de entrenamiento (número de tokens, composición) ni evaluaciones fuera de SST-2.

## Enlaces

- Hugging Face: https://huggingface.co/Hooshaai/bert-preconditioned-gdn-attention-sst2
- Modelo base: https://huggingface.co/bert-base-uncased
- Repositorio NeuralOps: https://github.com/tahamajs/NeuralOps
- Licencia NeuralOps: https://github.com/tahamajs/NeuralOps/blob/main/LICENSE
- Organización Hoosha AI en Hugging Face: https://huggingface.co/Hooshaai
