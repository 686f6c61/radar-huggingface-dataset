# Hooshaai/bert-svd-attention-sst2

## Resumen

`bert-svd-attention-sst2` es un checkpoint experimental publicado por Hooshaai (también referenciado en la model card como `tahamajs`) que sustituye los bloques de atención softmax cuadrática de `bert-base-uncased` por un mecanismo denominado `svd_attention`, implementado en la librería NeuralOps. El modelo está especializado en clasificación binaria de sentimiento sobre la tarea SST-2 del benchmark GLUE y se distribuye como un conjunto modular de pesos de atención y cabeza de clasificación en FP16 (~55 MB), que se reconstruyen sobre los pesos congelados de BERT-Base al cargarse.

El interés técnico reside en el objetivo de reducir la complejidad operativa de la atención de O(N²) a O(N) o O(N log N) mediante una aproximación de subespacio basada en SVD, junto con un protocolo de destilación con caché offline de representaciones que evita mantener el modelo profesor en VRAM. La evaluación publicada es, sin embargo, muy limitada: el modelo alcanza un 50,80 % de accuracy en la validación de SST-2 frente al 91,63 % del BERT-Base profesor, lo que lo sitúa en un régimen prácticamente aleatorio para una tarea binaria.

Se trata, por tanto, de una pieza de investigación y de infraestructura (un "probe" subcuadrático dentro de un zoo de atenciones) más que de un modelo listo para producción. Su relevancia actual es metodológica: documenta el coste de fidelidad de reemplazar la atención estándar por una aproximación de bajo rango y sirve como referencia reproducible para experimentos de destilación con presupuesto de VRAM reducido.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder BERT-Base con atención `svd_attention` (aproximación subcuadrática basada en SVD) en las 12 capas |
| Parametros totales | 110 M (base `bert-base-uncased`); el repositorio solo almacena los pesos de atención y la cabeza de clasificación (~55 MB en FP16) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la información proporcionada (el modelo base `bert-base-uncased` admite 512 tokens) |
| Tipos de cuantizacion | No disponible; los pesos se publican en FP16 (`attention_only_fp16`) |
| Idiomas soportados | Inglés (`en`) |
| Licencia | MIT |
| Formato de pesos | `safetensors` (`attention_weights.safetensors`), carga con `trust_remote_code=True` y código remoto `modeling_neuralops_bert.py` |

## Arquitectura y entrenamiento

El modelo parte de `bert-base-uncased` (12 capas, 110 M de parámetros) y reemplaza en todas las capas el bloque de Multi-Head Attention softmax por `svd_attention`, un mecanismo que proyecta la atención en un subespacio de rango reducido mediante descomposición en valores singulares. La model card declara una complejidad efectiva O(N) o O(N log N) frente a la O(N²) de la atención estándar, aunque no se aportan detalles formales del algoritmo ni del rango utilizado. Los pesos base de BERT permanecen congelados y se inicializan desde el Hub en tiempo de carga; el repositorio solo contiene los parámetros de atención destilados y la cabeza de clasificación.

El entrenamiento sigue el "NeuralOps Cached Representation Distillation Protocol", con alineamiento de representaciones offline (sin asignar VRAM al profesor) en dos etapas: alineamiento de estados ocultos en subespacio y, después, destilación por KL de logits combinada con entropía cruzada de la tarea. La ejecución física se realizó en una NVIDIA GeForce RTX 3090 de 24 GB, con 185 pasos de optimización, 51,3 s de duración total, un throughput efectivo de 29 559,2 tokens/s y un pico de VRAM de 8 013 MB. No se especifica el número de tokens de entrenamiento ni la composición exacta del dataset más allá de GLUE/SST-2.

## Capacidades

- Clasificación binaria de sentimiento (positivo/negativo) sobre texto en inglés, con salida de logits de dos clases.
- Razonamiento de secuencia corta propio de un encoder BERT-Base; no es un modelo generativo.
- No dispone de soporte de tool calling ni de function calling.
- No dispone de capacidades de agente ni de razonamiento multi-paso.
- Capacidad multilingüe limitada al inglés.
- No incluye modo de razonamiento extendido, visión, audio ni otras modalidades.
- Carga modular: los pesos de atención se aplican sobre el modelo base congelado mediante código remoto, lo que permite inspeccionar y sustituir únicamente el mecanismo de atención.

## Casos de uso

- Investigación sobre atenciones subcuadráticas: el checkpoint sirve como línea base reproducible para medir la pérdida de accuracy al sustituir la atención softmax por una aproximación SVD en un encoder estándar, con un coste de descarga de solo ~55 MB.
- Experimentos de destilación con VRAM limitada: el protocolo de caché offline de representaciones permite reproducir la destilación en una única GPU de consumo (RTX 3090, 8 GB de pico) sin mantener el profesor cargado.
- Evaluación de infraestructura NeuralOps: útil para validar el flujo de carga modular (`load_pretrained_bert`, `load_surgeried_model`) y el código remoto antes de integrarlo en pipelines propios.
- Análisis de calibración de logits: la model card reporta entropía cruzada de validación (0,7065), lo que permite estudiar el efecto de la aproximación de bajo rango sobre la confianza de las predicciones.
- Docencia y divulgación: ejemplo compacto de cómo se serializa un adaptador de atención y se recompone sobre un backbone congelado, adecuado para explicar destilación y atención eficiente.
- Filtrado de sentimiento a gran escala en entornos con restricciones de memoria: solo si se acepta la precisión reducida del modelo; en la práctica, no es apto para decisiones de negocio sin un modelo de mayor calidad.

## Benchmarks y rendimiento

Evaluación publicada en la model card sobre el split de validación de GLUE SST-2 (872 muestras de clasificación binaria):

| Metrica | Profesor (`bert-base-uncased`) | Estudiante pre-KD (`svd_attention`) | Estudiante post-KD | Delta |
|---|---|---|---|---|
| Accuracy SST-2 | 91,63 % | 48,85 % | 50,80 % | +1,95 % |
| Entropía cruzada de validación | 0,2428 | No calibrada | 0,7065 | Convergida |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: ~55 MB de pesos de atención en FP16 más los ~440 MB de `bert-base-uncased` congelado que se descargan al cargar; en la práctica, menos de 2 GB en FP32 con overhead de runtime.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; el entrenamiento se realizó en una RTX 3090 de 24 GB con un pico de 8 013 MB.
- Cabe holgadamente en GPU de consumo: GTX 1660, RTX 3060, RTX 4090, etc.
- Opciones de despliegue: `transformers` con `AutoModelForSequenceClassification` y `trust_remote_code=True`; API de NeuralOps (`load_pretrained_bert`, `load_surgeried_model`). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: durante el entrenamiento se registraron 29 559,2 tokens/s en una RTX 3090; no se publican cifras de latencia de inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | SST-2 accuracy | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `Hooshaai/bert-svd-attention-sst2` | 110 M (55 MB de pesos de atención) | No disponible (base: 512) | 50,80 % | MIT | Hugging Face, código remoto |
| `google-bert/bert-base-uncased` (profesor) | 110 M | 512 | 91,63 % (referencia de la model card) | Apache 2.0 | Hugging Face |
| `textattack/bert-base-uncased-SST-2` | 110 M | 512 | No disponible en la información proporcionada | Apache 2.0 | Hugging Face |

La comparativa muestra que el checkpoint subcuadrático está muy por debajo del profesor en la tarea objetivo; cualquier alternativa BERT fine-tuned en SST-2 sería preferible para uso real. No se dispone de datos de otros modelos con atención subcuadrática comparables en la información proporcionada.

## Limitaciones y advertencias

- Rendimiento muy bajo: 50,80 % de accuracy en una tarea binaria equivale prácticamente a azar; no debe usarse en producción para clasificación de sentimiento.
- El modelo es un "probe" de investigación; la propia model card lo etiqueta como `Subquadratic Probe`.
- Requiere `trust_remote_code=True` y ejecuta código remoto (`modeling_neuralops_bert.py`), lo que implica revisar el código antes de cargarlo en entornos sensibles.
- Dependencia de la librería NeuralOps y de los pesos congelados de `bert-base-uncased` descargados en tiempo de carga; no es un checkpoint autocontenido.
- Solo inglés; no hay soporte multilingüe.
- No se documentan sesgos específicos, pero hereda los del corpus y el modelo base.
- Riesgo de alucinación no aplica directamente al ser un clasificador, pero la calibración de logits es pobre (entropía cruzada de 0,7065).
- Licencia MIT permisiva para uso comercial, aunque la calidad del modelo desaconseja cualquier uso productivo.
- No se especifican detalles del rango SVD, la longitud de contexto efectiva tras la aproximación ni el dataset de destilación completo.

## Enlaces

- Hugging Face: https://huggingface.co/Hooshaai/bert-svd-attention-sst2
- Organización en Hugging Face: https://huggingface.co/Hooshaai
- Repositorio NeuralOps: https://github.com/tahamajs/NeuralOps
- Licencia NeuralOps: https://github.com/tahamajs/NeuralOps/blob/main/LICENSE
- GitHub de Hoosha AI: https://github.com/Hooshaai
- Blog de investigación: https://hooshaai.substack.com/
- Modelo base: https://huggingface.co/bert-base-uncased
