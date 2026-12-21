# Hooshaai/bert-comp-drone-compressor-sst2

## Resumen

`bert-comp-drone-compressor-sst2` es un checkpoint de clasificación de sentimiento en inglés derivado de `google-bert/bert-base-uncased`, publicado por el usuario Hooshaai dentro del proyecto NeuralOps. El modelo parte de un BERT-Base afinado en GLUE SST-2 (91,63 % de accuracy en validación) y se somete a una compresión física mediante el motor `DRONECompressor`, una técnica de descomposición SVD de bajo rango con ponderación identidad (equivalente a una SVD data-independent) que reduce el número de parámetros del encoder.

El checkpoint empaquetado corresponde al rango `k=256`, con 100.058.882 parámetros frente a los 109.483.778 del BERT-Base original: una reducción del 8,61 % y un ratio de compresión físico de 1,094x. Tras la compresión, el modelo mantiene un 90,94 % de accuracy en SST-2 (una caída de 0,69 puntos respecto al profesor) sin necesidad de aplicar LoRA healing, ya que la degradación queda por debajo del umbral del 2 % que NeuralOps utiliza para activar recuperación.

Su relevancia es fundamentalmente metodológica: sirve como referencia reproducible de compresión de modelos con pérdida mínima de precisión, y como ejemplo de integración del ecosistema NeuralOps con Hugging Face Hub. No es un modelo de propósito general, sino un clasificador binario de sentimiento para textos en inglés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT-Base (transformer encoder, 12 capas, dimensión oculta 768), comprimido con SVD de bajo rango (`drone_compressor`, rango k=256) |
| Parametros totales | 100.058.882 (modelo comprimido); 109.483.778 en el BERT-Base original |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (heredada de BERT-Base, típicamente 512 tokens, no confirmado en la model card) |
| Tipos de cuantizacion | No disponible (el checkpoint se distribuye en `pytorch_model.bin`, sin variantes GGUF ni cuantizadas) |
| Idiomas soportados | Inglés (`en`) |
| Licencia | MIT |
| Formato de pesos | PyTorch (`pytorch_model.bin`), con `config.json`, `compression_summary.json` y assets del tokenizador `bert-base-uncased` |

## Arquitectura y entrenamiento

La arquitectura subyacente es un BERT-Base estándar: 12 capas de transformer encoder con atención multi-cabeza, dimensión oculta de 768 y 109.483.778 parámetros en su forma original. Sobre esa base se aplica el compresor `DRONECompressor` de la familia `low_rank` de NeuralOps, que realiza una SVD data-aware con ponderación identidad (es decir, una SVD clásica independiente de los datos) y adapta el rango de las matrices factorizadas. El checkpoint publicado usa rango `k=256`, lo que reduce los parámetros a 100.058.882.

El proceso de evaluación se realizó físicamente en una NVIDIA GeForce RTX 3090 (24 GB) sobre el split de validación de GLUE SST-2 (872 muestras), comparando cuatro rangos (k=256, 128, 64 y 32). NeuralOps aplica LoRA healing (r=8, 50 pasos, lr=2e-4, presupuesto de 45 s) cuando la compresión zero-shot degrada la accuracy más de 2 puntos con un ratio de reducción superior a 1,10x. En el caso de k=256 no fue necesario: la accuracy zero-shot (90,94 %) iguala a la final. El modelo base fue afinado previamente en GLUE SST-2, alcanzando un 91,63 % de accuracy como profesor.

## Capacidades

- Clasificación binaria de sentimiento en inglés (etiquetas 0 = negativo, 1 = positivo) sobre textos de una sola frase o párrafo corto.
- Inferencia de texto estándar mediante `BertForSequenceClassification` de Transformers, con logits de dos clases.
- Compatible con el ecosistema NeuralOps (`neuralops.hub.load_surgeried_model`) para carga en una línea desde el Hub.
- Reconstrucción reproducible del grafo comprimido mediante `compress_model` y carga del state dict serializado.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso, visión, audio ni modo thinking.
- Capacidad multilingüe limitada al inglés, al heredar el vocabulario `bert-base-uncased`.

## Casos de uso

- Análisis de opiniones en productos o reseñas: el modelo clasifica reseñas cortas en inglés como positivas o negativas con un 90,94 % de accuracy en SST-2, adecuado para pipelines de monitorización de satisfacción donde se prioriza el coste computacional sobre la precisión máxima.
- Moderación de comentarios en foros o redes: filtrado preliminar de mensajes con carga negativa antes de escalar a revisión humana, aprovechando la reducción de parámetros para desplegar en instancias modestas.
- Enrutamiento de tickets de soporte: clasificación rápida de la tonalidad del cliente para dirigir quejas a colas prioritarias, usando el modelo como primer eslabón de un pipeline de triaje.
- Benchmark de técnicas de compresión: referencia reproducible para comparar `drone_compressor` frente a otros métodos (AASVD, cuantización, poda) sobre una tarea estándar como SST-2, con telemetría completa en `compression_summary.json`.
- Investigación en eficiencia de modelos: base para estudiar el compromiso entre ratio de compresión y precisión en la curva Pareto k=256/128/64/32 publicada por NeuralOps.
- Integración en entornos con recursos limitados: al reducir parámetros un 8,6 % respecto a BERT-Base, permite servir el clasificador en GPUs consumer o CPU con menor huella de memoria, manteniendo precisión casi idéntica al profesor.
- Docencia y experimentación con NeuralOps: ejemplo funcional del flujo `compress_model` + carga de state dict, útil para reproducir el pipeline de compresión y healing en laboratorio.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (no verificados):

| Modelo | Dataset | Split | Metrica | Valor |
|---|---|---|---|---|
| bert-comp-drone-compressor-sst2 (k=256) | GLUE SST-2 | validation | Accuracy | 90,94 % |
| BERT-Base profesor (referencia) | GLUE SST-2 | validation | Accuracy | 91,63 % |

Evaluación multi-rango del autor (872 muestras, RTX 3090):

| Rango (k) | Ratio fisico | Parametros comprimidos (reduccion) | Accuracy zero-shot | Accuracy con LoRA healing | Diferencia vs profesor (91,63 %) |
|:---:|:---:|---:|---:|---:|---:|
| 256 (checkpoint publicado) | 1,09x | 100.058.882 (-8,6 %) | 90,94 % | 90,94 % | -0,69 % |
| 128 | 1,21x | 90.615.554 (-17,2 %) | 80,50 % | 86,47 % (LoRA) | -5,16 % |
| 64 | 1,27x | 85.893.890 (-21,5 %) | 66,17 % | 80,28 % (LoRA) | -11,35 % |
| 32 | 1,31x | 83.533.058 (-23,7 %) | 56,88 % | 79,13 % (LoRA) | -12,50 % |

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,4-0,5 GB en FP32 (100 M de parámetros) y en torno a 0,2 GB en FP16; el repositorio ocupa 0,2 GB en disco.
- GPU recomendadas: cualquier GPU con al menos 1 GB de VRAM es suficiente; el autor evaluó en NVIDIA GeForce RTX 3090 (24 GB) por comodidad, no por necesidad.
- Cabe en GPU consumer: sí, en cualquier tarjeta moderna (GTX 1050 Ti, RTX 2060, RTX 3060, RTX 4090) e incluso en CPU con latencias de milisegundos por muestra.
- Opciones de despliegue: PyTorch + Transformers con reconstrucción del grafo vía `neuralops.core.compression_pipeline.compress_model`; carga directa con `neuralops.hub.load_surgeried_model`; exportación a ONNX o TorchScript posible aunque no documentada. No se distribuyen pesos GGUF, por lo que llama.cpp y Ollama requerirían conversión manual.
- Latencia y throughput estimados: no disponibles en la información proporcionada; el autor menciona un presupuesto de 45 s para el LoRA healing, no cifras de inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | SST-2 Acc | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| bert-comp-drone-compressor-sst2 | 100,06 M (comprimido) | No disponible (heredado de BERT-Base) | 90,94 % (declarado) | MIT | Hugging Face (Hooshaai) |
| google-bert/bert-base-uncased (profesor) | 109,48 M | 512 tokens | 91,63 % (referencia del autor) | Apache 2.0 | Hugging Face (Google) |
| BERT-Base afinado en SST-2 (referencia estándar) | 109,48 M | 512 tokens | ~92-93 % (cifras públicas habituales) | Apache 2.0 | Hugging Face |
| RoBERTa-Base afinado en SST-2 | 124,65 M | 512 tokens | ~94-95 % (cifras públicas habituales) | MIT | Hugging Face |

La ventaja de este checkpoint es la reducción de parámetros con pérdida mínima (0,69 puntos frente a su profesor), a costa de una precisión inferior a la de clasificadores más grandes como RoBERTa-Base. Las cifras de los modelos comparables son aproximadas y no provienen de la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: hereda los sesgos de `bert-base-uncased` y del corpus de SST-2 (reseñas de películas), por lo que puede generalizar mal a dominios distintos (redes sociales, soporte técnico, texto formal).
- Riesgo de alucinación: no aplica en sentido generativo, pero sí puede producir clasificaciones erróneas confiadas en textos ambiguos, sarcásticos o con negación compleja.
- Limitaciones de contexto e idioma: solo inglés; la longitud máxima de contexto no está documentada explícitamente en la model card y se asume la de BERT-Base (512 tokens).
- Restricciones de licencia: MIT, permisiva para uso comercial con atribución; el enlace de licencia apunta al repositorio NeuralOps en GitHub.
- Caveats para producción: el checkpoint requiere reconstruir el grafo comprimido con `compress_model` antes de cargar el state dict (`strict=False`), por lo que no funciona con un `from_pretrained` directo de Transformers; la accuracy de 90,94 % está declarada por el autor y marcada como `verified: false`.
- El repositorio tiene muy baja adopción (64 descargas, 0 likes) y fue creado en noviembre de 2026; no hay validación independiente de los resultados.
- El código de ejemplo de la model card referencia el repo `tahamajs/bert-comp-drone-compressor-sst2`, distinto del ID publicado (`Hooshaai/bert-comp-drone-compressor-sst2`), lo que puede causar errores al copiar el snippet tal cual.

## Enlaces

- Hugging Face: https://huggingface.co/Hooshaai/bert-comp-drone-compressor-sst2
- Modelo base: https://huggingface.co/google-bert/bert-base-uncased
- Repositorio NeuralOps: https://github.com/tahamajs/NeuralOps
- Implementación del compresor: https://github.com/tahamajs/NeuralOps/blob/main/neuralops/compression/low_rank/drone_compressor.py
- Licencia: https://github.com/tahamajs/NeuralOps/blob/main/LICENSE
- Dataset GLUE SST-2: https://huggingface.co/datasets/nyu-mll/glue
