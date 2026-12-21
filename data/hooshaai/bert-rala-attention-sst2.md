# Hooshaai/bert-rala-attention-sst2

## Resumen

`bert-rala-attention-sst2` es un checkpoint de clasificación de sentimiento en inglés derivado de `bert-base-uncased` (110 M de parámetros) en el que las doce capas de atención softmax cuadrática originales se han sustituido por el mecanismo `rala_attention`, de complejidad subcuadrática, implementado en la librería NeuralOps. El modelo se ha ajustado y destilado sobre la tarea SST-2 del benchmark GLUE y se publica únicamente con los pesos de atención y la cabeza de clasificación en formato FP16 (`attention_weights.safetensors`, unos 55 MB), de modo que los pesos congelados del BERT base se cargan en tiempo de ejecución desde el repositorio original.

El interés del modelo es experimental: sirve como referencia reproducible de cómo una atención subcuadrática ($O(N)$ o $O(N \log N)$) puede aproximarse a la atención cuadrática estándar mediante destilación de representaciones en caché, sin necesidad de mantener el modelo profesor en VRAM durante el entrenamiento. El proceso completo se ejecutó en una única RTX 3090 de 24 GB en 49,3 segundos y 211 pasos de optimización, con un pico de 8714 MB de VRAM y una tasa efectiva de 35 035 tokens por segundo.

La relevancia actual es doble: por un lado, demuestra una metodología de destilación de bajo coste para arquitecturas de atención eficiente; por otro, cuantifica el coste de precisión de ese cambio (77,52 % de accuracy en SST-2 frente al 91,63 % del BERT base profesor), lo que permite valorar si el ahorro computacional compensa en cargas de trabajo reales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT-base con atención `rala_attention` subcuadrática en las 12 capas (sustituye a la MHA softmax cuadrática) |
| Parametros totales | 110 M (heredados de `bert-base-uncased`); el repositorio solo almacena los parámetros de atención y la cabeza de clasificación |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible (el modelo base BERT admite 512 tokens; la model card no especifica el contexto efectivo tras el cambio de atención) |
| Tipos de cuantizacion | No disponible (los pesos publicados están en FP16) |
| Idiomas soportados | Inglés (`en`) |
| Licencia | MIT |
| Formato de pesos | `safetensors` en FP16 (`attention_weights.safetensors`, ~55 MB); requiere `trust_remote_code=True` y la librería `neuralops` |

## Arquitectura y entrenamiento

El modelo parte de `google-bert/bert-base-uncased`, un transformer encoder de 12 capas y 110 M de parámetros, y reemplaza en todas ellas el bloque de atención multi-cabeza estándar por `rala_attention`, que reduce la complejidad operativa de $O(N^2)$ a $O(N)$ o $O(N \log N)$. Los pesos base permanecen congelados y se inicializan desde el repositorio de BERT; el repositorio publica solo el adaptador de atención y la cabeza de clasificación, lo que explica el tamaño de descarga de ~55 MB frente a los ~450 MB del checkpoint completo.

El entrenamiento sigue el protocolo de destilación de representaciones en caché de NeuralOps: primero se alinea el subespacio oculto del estudiante con las representaciones del profesor (etapa 1) y después se optimiza la divergencia KL sobre logits junto con la entropía cruzada de la tarea (etapa 2). Como las representaciones del profesor se cachean offline, no se reserva VRAM para el modelo profesor. La ejecución se llevó a cabo en un clúster HPC Sharif sobre una NVIDIA GeForce RTX 3090 (Ampere, Tensor Cores activos): 211 pasos de optimización, 49,3 segundos de duración total, 35 035,4 tokens/s de throughput efectivo y 8714 MB de VRAM pico.

## Capacidades

- Clasificación binaria de sentimiento en inglés (etiquetas 0 = negativo, 1 = positivo) sobre secuencias de texto.
- Extracción de logits por secuencia mediante `AutoModelForSequenceClassification` con `trust_remote_code=True`.
- Carga modular a través de la API de NeuralOps (`load_pretrained_bert` y `load_surgeried_model`), que reconstruye el modelo base y aplica los pesos de atención destilados.
- Atención subcuadrática que reduce el coste computacional frente a la atención cuadrática de BERT, relevante para secuencias largas.
- Integración con el ecosistema Hugging Face Transformers (`pipeline_tag: text-classification`).
- No dispone de generación de texto, razonamiento multi-paso, tool calling, capacidades de agente, visión ni audio: es un encoder de clasificación, no un modelo generativo.

## Casos de uso

- Análisis de sentimiento de reseñas de producto o comentarios de usuarios: el modelo devuelve directamente una etiqueta binaria por secuencia, adecuado para pipelines de moderación o monitorización de opinión donde no se necesita generación.
- Clasificación de tickets de soporte en inglés: al ser un encoder de 110 M de parámetros, la inferencia es barata y puede procesar lotes grandes en CPU o en una GPU consumer.
- Filtrado de comentarios en foros o redes: la ventana de atención subcuadrática permite procesar documentos más largos que un clasificador basado en atención cuadrática con el mismo presupuesto de cómputo.
- Investigación en atención eficiente: sirve como punto de partida reproducible para comparar mecanismos subcuadráticos frente a la MHA de BERT bajo el mismo protocolo de destilación.
- Benchmark de destilación de representaciones: el par de métricas pre-KD (72,59 %) y post-KD (77,52 %) permite evaluar la eficacia del protocolo NeuralOps en nuevas tareas GLUE.
- Prototipado docente o de laboratorio: el tamaño reducido del repositorio (~55 MB) y el entrenamiento en una sola RTX 3090 facilitan reproducir el experimento en entornos con recursos limitados.
- Componente base para ajuste fino posterior en tareas de clasificación de secuencias en inglés, siempre que se acepte la pérdida de precisión frente al BERT original.

## Benchmarks y rendimiento

Evaluación sobre el split de validación de GLUE SST-2 (872 muestras de clasificación binaria):

| Metrica | Profesor (`bert-base-uncased`) | Estudiante pre-KD (`rala_attention`) | Modelo destilado post-KD | Delta |
|---|---:|---:|---:|---:|
| Accuracy GLUE SST-2 | 91,63 % | 72,59 % | 77,52 % | +4,93 % |
| Entropía cruzada de validación | 0,2428 | No calibrada | 0,5185 | Convergida |

Telemetría de entrenamiento (clúster HPC Sharif, RTX 3090 24 GB):

| Metrica | Valor |
|---|---|
| Duración del entrenamiento | 49,3 s |
| Pasos de optimización | 211 |
| Throughput efectivo | 35 035,4 tokens/s |
| VRAM pico | 8714 MB |

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo completo en FP32 ocupa aproximadamente 440 MB (110 M de parámetros); en FP16, unos 220 MB. Los pesos descargados del repositorio son solo ~55 MB, pero la reconstrucción carga el BERT base congelado.
- GPU recomendadas: cualquier GPU con al menos 1 GB de VRAM es suficiente; el entrenamiento original se realizó en una NVIDIA GeForce RTX 3090 de 24 GB con un pico de 8714 MB.
- Cabe en GPU consumer: sí, en cualquier tarjeta moderna (GTX 1650, RTX 3060, RTX 4090) e incluso en CPU para inferencia por lotes pequeños.
- Opciones de despliegue: Hugging Face Transformers con `trust_remote_code=True`, la API de NeuralOps (`load_pretrained_bert`, `load_surgeried_model`) y, en general, cualquier runtime que soporte safetensors y código personalizado. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, ya que el modelo requiere el módulo `modeling_neuralops_bert.py`.
- Latencia y throughput: no se han publicado mediciones de latencia de inferencia; el único dato de throughput disponible es el del entrenamiento (35 035,4 tokens/s en RTX 3090).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | SST-2 accuracy | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `bert-rala-attention-sst2` | 110 M (solo atención publicada) | No disponible (base 512) | 77,52 % | MIT | Hugging Face, requiere `neuralops` |
| `bert-base-uncased` (profesor) | 110 M | 512 | 91,63 % (en esta evaluación) | Apache 2.0 | Hugging Face, Transformers estándar |
| `distilbert-base-uncased-finetuned-sst-2-english` | 66 M | 512 | No disponible en la información proporcionada | Apache 2.0 | Hugging Face, Transformers estándar |

La comparación directa con el profesor muestra una pérdida de 14,11 puntos porcentuales de accuracy a cambio de una atención de complejidad subcuadrática. Frente a DistilBERT no hay datos de benchmark en la información disponible para establecer una comparación cuantitativa.

## Limitaciones y advertencias

- Pérdida de precisión significativa: 77,52 % frente al 91,63 % del BERT base en SST-2, lo que lo hace inadecuado para producción sin un ajuste fino adicional o sin aceptar ese margen de error.
- Solo inglés: la model card declara únicamente `en`; no hay evaluación multilingüe.
- Tarea única: está ajustado exclusivamente a clasificación binaria de sentimiento en SST-2; no generaliza a otras tareas sin reentrenamiento.
- Dependencia de código remoto: requiere `trust_remote_code=True` y la librería `neuralops`, lo que introduce riesgo de seguridad y de mantenimiento si el repositorio cambia.
- Pesos incompletos por diseño: el repositorio no contiene el modelo completo; la carga depende de que `bert-base-uncased` siga disponible en Hugging Face.
- Riesgo de alucinación no aplicable en el sentido generativo, pero sí de clasificaciones erróneas en dominios distintos al de las reseñas de SST-2 (sesgo de dominio).
- Sin datos publicados sobre sesgos demográficos, robustez ante adversariales ni comportamiento con secuencias cercanas al límite de contexto.
- Licencia MIT: permite uso comercial, pero el código de NeuralOps y el modelo base BERT tienen sus propias licencias que deben verificarse por separado.
- El identificador del repositorio en la model card (`tahamajs/bert-rala-attention-sst2`) no coincide con el ID de Hugging Face (`Hooshaai/bert-rala-attention-sst2`); conviene verificar cuál es la referencia canónica antes de integrarlo.

## Enlaces

- Hugging Face: https://huggingface.co/Hooshaai/bert-rala-attention-sst2
- Organización Hoosha AI en Hugging Face: https://huggingface.co/Hooshaai
- GitHub de Hoosha AI: https://github.com/Hooshaai
- Repositorio NeuralOps: https://github.com/tahamajs/NeuralOps
- Blog de investigación: https://hooshaai.substack.com/
- Modelo base: https://huggingface.co/bert-base-uncased
- Dataset GLUE: https://huggingface.co/datasets/glue
- Dataset SST-2: https://huggingface.co/datasets/sst2
