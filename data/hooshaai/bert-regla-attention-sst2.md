# Hooshaai/bert-regla-attention-sst2

## Resumen

`bert-regla-attention-sst2` es un checkpoint de clasificación de sentimiento binaria derivado de `google-bert/bert-base-uncased` en el que los 12 bloques de atención softmax cuadrática estándar han sido sustituidos por el mecanismo `regla_attention` de la librería NeuralOps. Lo publica el autor Hooshaai (Mohammad Taha Majlesi) como parte de su "Subquadratic Attention Zoo" sobre el benchmark GLUE, con la tarea SST-2 como objetivo de evaluación.

El modelo combina la columna vertebral de BERT-Base (110 millones de parámetros) con pesos de atención y cabeza de clasificación destilados mediante el protocolo NeuralOps Cached Representation Distillation, que reutiliza representaciones del profesor en caché para evitar cargar el modelo docente en VRAM durante el entrenamiento. El resultado se serializa en un archivo `attention_weights.safetensors` de aproximadamente 55 MB en FP16, muy por debajo de los ~450 MB del BERT-Base completo.

Su interés es fundamentalmente de investigación: demuestra un flujo de sustitución modular de atención en un transformer estándar y publica métricas de destilación (66,51 % de precisión en SST-2 frente al 91,63 % del profesor), lo que evidencia la brecha de calidad que aún queda por cerrar en este tipo de variantes subcuadráticas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder tipo BERT-Base con atención `regla_attention` (complejidad subcuadrática, O(N) o O(N log N) declarada) |
| Parametros totales | 110 M (arquitectura base BERT-Base); pesos nuevos/adaptados: atención y cabeza de clasificación en ~55 MB FP16 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (heredada de BERT-Base, 512 tokens en la práctica; no se declara explícitamente) |
| Tipos de cuantizacion | FP16 (formato nativo del checkpoint); no se declaran otras cuantizaciones |
| Idiomas soportados | Inglés (`en`) |
| Licencia | MIT |
| Formato de pesos | `safetensors` (`attention_weights.safetensors`, FP16, ~55 MB) + código remoto `modeling_neuralops_bert.py` |
| Libreria | `neuralops` (también compatible con `transformers` con `trust_remote_code=True`) |
| Tarea / pipeline | `text-classification` (clasificación binaria de sentimiento, SST-2) |
| Modelo base | `google-bert/bert-base-uncased` |
| Dataset de evaluación | GLUE / SST-2 (872 muestras de validación) |
| Fecha de creacion / actualizacion | 2026-11-09 / 2026-12-19 |

## Arquitectura y entrenamiento

Se parte de BERT-Base (12 capas, embedding de 768 dimensiones, 12 cabezas en la configuración original) y se reemplaza la atención softmax por `regla_attention`, mecanismo que el autor presenta como de complejidad efectiva O(N) o O(N log N). El resto de los pesos base permanecen congelados y se cargan desde `bert-base-uncased` en tiempo de carga mediante el módulo remoto `modeling_neuralops_bert.py`; únicamente se almacenan los pesos de atención adaptados y la cabeza de clasificación. No se describe una modificación de la dimensión oculta, del número de capas ni del tokenizador, por lo que el checkpoint se comporta como un clasificador de secuencias a nivel de segmento.

El entrenamiento se realizó con el protocolo NeuralOps Cached Representation Distillation, en dos fases: alineamiento de subespacio oculto (Stage 1) y después destilación por divergencia KL de logits más entropía cruzada de la tarea (Stage 2). La ejecución física se llevó a cabo en una NVIDIA GeForce RTX 3090 de 24 GB, con un pico de VRAM de 7227 MB, un tiempo total de 77,1 segundos, un único paso de optimización declarado y un throughput de 106,2 tokens por segundo. No se especifican el número de tokens de entrenamiento, la composición detallada del dataset más allá de SST-2/GLUE, ni si se emplearon técnicas de RLHF o DPO (no aplicables a un clasificador de este tipo).

## Capacidades

- Clasificación de sentimiento binaria en inglés (polaridad negativa/positiva) sobre secuencias de texto cortas o de longitud moderada.
- Herencia del encoder de BERT-Base: representaciones contextuales bidireccionales con tokenizador WordPiece en minúsculas.
- Sustitución modular de atención: el checkpoint se carga como adaptador de atención sobre BERT-Base, lo que permite experimentar con esquemas subcuadráticos sin reentrenar el encoder completo.
- Integración con el ecosistema Hugging Face mediante `AutoModelForSequenceClassification` con `trust_remote_code=True`, y con la API propia `neuralops.hub`.
- Capacidad de destilación: los pesos publicados incluyen la cabeza de clasificación ajustada a SST-2.
- No soporta generación de texto, tool calling, agentes, visión, audio ni razonamiento multi-paso: es exclusivamente un clasificador.
- Capacidades multilingües: no disponibles; solo inglés.

## Casos de uso

- **Análisis de opiniones en reseñas de producto**: clasificar críticas de comercio electrónico en inglés como positivas o negativas para dashboards de reputación; el modelo es adecuado por su tamaño reducido y su latencia baja al ser un encoder de 110 M de parámetros.
- **Monitorización de menciones en redes sociales**: filtrado en tiempo casi real de publicaciones en inglés para detectar quejas; el footprint de 55 MB de pesos adaptados más BERT-Base lo hace desplegable en CPU con `transformers`.
- **Investigación sobre atención subcuadrática**: servir como referencia reproducible para medir el coste de accuracy de sustituir softmax por `regla_attention` antes de escalar a modelos mayores o a secuencias más largas.
- **Pipeline de destilación como plantilla**: reutilizar el protocolo de representaciones cacheadas (Stage 1 oculto + Stage 2 KL/CE) para destilar otros encoders con recursos de una sola GPU de 24 GB.
- **Componente de clasificación en un sistema mayor**: usar la predicción de sentimiento como señal auxiliar en un pipeline de enrutamiento de tickets o de priorización de incidencias en inglés.
- **Benchmarking de eficiencia**: comparar coste computacional y memoria de `regla_attention` frente a MHA estándar en condiciones idénticas sobre SST-2, aprovechando que el base está congelado y solo cambian los parámetros de atención.
- **Prototipado rápido de clasificadores con atención personalizada**: partir de este checkpoint y ajustar la cabeza de clasificación a otras tareas de sentimiento o etiquetado a nivel de secuencia en inglés.

## Benchmarks y rendimiento

Datos publicados por el autor en la model card sobre el split de validación de GLUE SST-2 (872 muestras binarias):

| Metrica | Profesor (`bert-base-uncased`) | Estudiante pre-KD (`regla_attention`) | Modelo destilado post-KD | Delta |
|---|---:|---:|---:|---:|
| Accuracy GLUE SST-2 | 91,63 % | 66,51 % | 66,51 % | +0,00 % |
| Entropia cruzada de validacion | 0,2428 | no calibrada | 0,5639 | convergida |

Telemetría de entrenamiento declarada (clúster Sharif HPC):

| Metrica | Valor |
|---|---|
| GPU | NVIDIA GeForce RTX 3090 24 GB |
| Duracion del entrenamiento | 77,1 s |
| Pasos de optimizacion | 1 |
| Throughput efectivo | 106,2 tokens/s |
| VRAM pico | 7227 MB |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. La brecha entre el 91,63 % del profesor y el 66,51 % del estudiante debe interpretarse como un resultado de viabilidad, no como un modelo listo para producción.

## Requisitos de hardware

- **VRAM para inferencia**: el checkpoint descargado ocupa ~55 MB en FP16 (solo atención y cabeza), pero al instanciar el modelo se cargan los pesos base de `bert-base-uncased` (~440 MB en FP32, ~220 MB en FP16). Con batch pequeño, la inferencia en FP16 cabe holgadamente en menos de 2 GB de VRAM.
- **GPU recomendadas**: cualquier GPU consumer moderna sirve; el autor entrenó en una RTX 3090 (24 GB, pico 7227 MB). Para inferencia bastan RTX 3060, RTX 4060, RTX 4090 o GPUs de centro de datos como A100/H100 si se requiere alto throughput por lotes.
- **Cabe en GPU consumer**: sí, en modelos como RTX 3050/3060/4060/4070/4080/4090, e incluso en iGPU con suficiente memoria compartida.
- **CPU**: viable; BERT-Base en CPU con FP32 suele procesar decenas de secuencias por segundo por núcleo razonable, aunque no hay cifras publicadas específicas para este checkpoint.
- **Opciones de despliegue**: `transformers` con `trust_remote_code=True` (requiere `neuralops` instalado para el código remoto), `neuralops.hub.load_surgeried_model`, y `neuralops.hub.bert_zoo.load_pretrained_bert`. No hay evidencia de soporte publicado para vLLM, llama.cpp, Ollama o TGI: el formato es safetensors específico con módulo remoto, no GGUF.
- **Latencia y throughput**: solo se reporta el throughput de entrenamiento (106,2 tokens/s en una RTX 3090 con un único paso). No hay mediciones de latencia ni throughput de inferencia publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Accuracy SST-2 | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| `Hooshaai/bert-regla-attention-sst2` | 110 M (base) + ~55 MB de atención/cabeza adaptadas | no disponible (heredado de BERT-Base) | Clasificación binaria de sentimiento en inglés | 66,51 % (validación) | MIT | Hugging Face, con código remoto |
| `google-bert/bert-base-uncased` | 110 M | 512 tokens | Encoder de propósito general (requiere fine-tuning) | 91,63 % como profesor en la comparación del autor | Apache 2.0 | Hugging Face, ampliamente soportado |
| `textattack/bert-base-uncased-SST-2` (referencia de la comunidad) | 110 M | 512 tokens | Clasificación de sentimiento SST-2 | no disponible en la informacion proporcionada | Apache 2.0 (heredada) | Hugging Face |
| `distilbert-base-uncased-finetuned-sst-2-english` | 66 M | 512 tokens | Clasificación de sentimiento SST-2 | no disponible en la informacion proporcionada | Apache 2.0 | Hugging Face, integrado en `transformers` sin código remoto |

La comparación directa en accuracy y contexto frente a los modelos homólogos de la comunidad no es posible con los datos proporcionados: el autor solo reporta el resultado del profesor `bert-base-uncased` en su propio protocolo de evaluación.

## Limitaciones y advertencias

- **Brecha de accuracy muy grande**: 66,51 % en SST-2 frente al 91,63 % del profesor, prácticamente al nivel de un clasificador trivial (50 % es azar en binario; 66,51 % está muy lejos del estado del arte). No es apto para producción sin reentrenamiento.
- **Un solo paso de optimización**: la model card declara "1 step" de entrenamiento con resultado delta +0,00 % tras la fase de KD, lo que sugiere que la etapa de destilación no aportó mejora medible sobre el estudiante pre-KD.
- **Idioma**: solo inglés; cualquier uso con texto en castellano u otros idiomas no está soportado y producirá predicciones sin garantía.
- **Dependencia de código remoto**: requiere `trust_remote_code=True` y el paquete `neuralops`; no hay confirmación de que el módulo se integre con aceleradores de inferencia estándar (vLLM, TGI, ONNX Runtime).
- **Reproducibilidad parcial**: no se documentan hiperparámetros completos, composición de datos ni número de tokens de entrenamiento.
- **Tamaño de evaluación pequeño**: las métricas provienen de 872 muestras de validación de SST-2; la varianza estadística es apreciable y no se reportan intervalos de confianza ni conjunto de test.
- **No apto para generación**: al ser un encoder de clasificación, no ofrece generación de texto, tool calling ni capacidad multilingüe.
- **Licencia**: MIT, permisiva para uso comercial, pero la utilidad práctica queda limitada por el rendimiento.
- **Riesgo de alucinación**: no aplica en sentido generativo, pero sí hay riesgo de predicciones erróneas por la baja precisión del modelo, especialmente en reseñas ambiguas o largas.

## Enlaces

- Hugging Face del modelo: https://huggingface.co/Hooshaai/bert-regla-attention-sst2
- Organización Hoosha AI en Hugging Face: https://huggingface.co/Hooshaai
- GitHub de Hoosha AI: https://github.com/Hooshaai
- Repositorio NeuralOps (citado en la model card): https://github.com/tahamajs/NeuralOps
- Blog de investigación: https://hooshaai.substack.com/
- Modelo base: https://huggingface.co/google-bert/bert-base-uncased
- Dataset GLUE / SST-2: https://huggingface.co/datasets/glue
