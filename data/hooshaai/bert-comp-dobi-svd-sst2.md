# Hooshaai/bert-comp-dobi-svd-sst2

## Resumen

`Hooshaai/bert-comp-dobi-svd-sst2` es un checkpoint de BERT-Base comprimido físicamente mediante la técnica `dobi_svd` (familia `dobi_factory`) de la librería NeuralOps, y posteriormente reparado con LoRA (*LoRA healing*) para clasificación de sentimiento en GLUE SST-2. Parte de `google-bert/bert-base-uncased` (109.483.778 parámetros, 12 capas, dimensión oculta D=768) y se reduce a 35.170.562 parámetros, lo que supone una compresión física de 3,11x (-67,9 % de parámetros) con rango seleccionado k=64.

El modelo es relevante como ejemplo reproducible de compresión de transformers con recuperación de precisión mediante adaptadores LoRA de bajo rango (r=8, 50 pasos, lr=2e-4, presupuesto de 45 s en una RTX 3090). No obstante, la precisión final en validación SST-2 es de 64,22 %, frente al 91,63 % del modelo profesor sin comprimir, lo que lo sitúa muy por debajo de un clasificador de sentimiento útil en producción y lo convierte en una pieza de investigación sobre el compromiso compresión-rendimiento más que en un modelo desplegable.

El repositorio incluye el state dict comprimido (`pytorch_model.bin`), la configuración con metadatos de compresión y un resumen de telemetría (`compression_summary.json`) con la evaluación Pareto en los rangos k=256, 128, 64 y 32.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT-Base (transformer encoder, 12 capas, D=768), comprimido con SVD `dobi_svd` |
| Parametros totales | 35.170.562 (reducción del 67,88 % respecto a los 109.483.778 del BERT-Base original) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (heredada de BERT-Base, no especificada en la model card) |
| Tipos de cuantizacion | No disponible (la compresión es por SVD de bajo rango, no cuantización) |
| Idiomas soportados | Inglés (`en`) |
| Licencia | MIT |
| Formato de pesos | `pytorch_model.bin` (state dict comprimido con factores de bajo rango y adaptadores LoRA integrados); repo de 0,1 GB |
| Rango de compresión (k) | 64 (checkpoint serializado) |
| Modelo base | `google-bert/bert-base-uncased` |
| Librería | `neuralops` |
| Pipeline | `text-classification` |

## Arquitectura y entrenamiento

La arquitectura subyacente es BERT-Base uncased: un transformer encoder de 12 capas con dimensión oculta 768 y 109.483.778 parámetros. Sobre ese modelo ajustado a GLUE SST-2 se aplica una compresión SVD de bajo rango mediante el compresor `dobi_svd` (clase `dobi_factory`, familia `svd`), que factoriza las matrices de pesos en factores de rango k. El checkpoint publicado corresponde a k=64, con 35.170.562 parámetros y una ratio de compresión física de 3,113x.

Tras la compresión en zero-shot, la precisión en SST-2 cae a 51,38 %. NeuralOps aplica entonces *LoRA healing* (r=8, 50 pasos, lr=2e-4, 45 s de presupuesto) cuando la caída supera el 2,0 % con una reducción mayor de 1,10x, lo que eleva la precisión a 64,22 %. La evaluación Pareto se realizó físicamente en una NVIDIA GeForce RTX 3090 (24 GB) sobre el split de validación de GLUE SST-2 (872 muestras). No se especifican en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO (en un clasificador BERT no aplica).

## Capacidades

- Clasificación de sentimiento binaria (0 = negativo, 1 = positivo) para texto en inglés, en el dominio de reseñas de GLUE SST-2.
- Generación de texto: no (es un modelo de clasificación de secuencias, no causal).
- Razonamiento, código y matemáticas: no disponibles como capacidades del modelo.
- Tool calling / function calling: no soportado.
- Agentes y razonamiento multi-paso: no soportado.
- Capacidades multilingües: no, solo inglés (`bert-base-uncased`).
- Capacidades especiales: checkpoint comprimido con factores de bajo rango y adaptadores LoRA integrados; requiere reconstruir la topología NeuralOps antes de cargar los pesos.

## Casos de uso

- Investigación en compresión de modelos: el checkpoint sirve como referencia reproducible para medir el compromiso entre ratio de compresión (3,11x) y precisión en SST-2, comparando los rangos k=256, 128, 64 y 32 documentados en `compression_summary.json`.
- Validación de pipelines NeuralOps: permite probar la API `load_surgeried_model` y el flujo `compress_model` + `load_state_dict(strict=False)` en un entorno controlado con un modelo pequeño (35 M de parámetros, repo de 0,1 GB).
- Prototipado de clasificación de sentimiento en entornos con recursos muy limitados: al ocupar 67,2 MB en disco, cabe en CPU y en GPUs de gama baja, aunque con la precisión reducida del 64,22 %.
- Docencia y experimentación sobre LoRA healing: el caso muestra cómo un adaptador r=8 de 50 pasos recupera 12,84 puntos porcentuales frente al zero-shot (51,38 % → 64,22 %).
- Benchmarking de infraestructura de inferencia: útil para medir latencia y throughput de BERT comprimido en RTX 3090 o GPUs consumer, dado el tamaño reducido del modelo.
- Estudio de la relación rango-precision: los cuatro puntos Pareto (k=256, 128, 64, 32) permiten trazar curvas de rendimiento frente a compresión, con precisiones curadas de 50,92 %, 50,92 %, 64,22 % y 65,83 % respectivamente.

## Benchmarks y rendimiento

Datos declarados por el autor en el model-index y la model card (no verificados):

| Modelo / rango | Ratio físico | Parámetros comprimidos | Zero-shot Acc | Healed Acc | Paridad vs profesor (91,63 %) |
|---|---:|---:|---:|---:|---:|
| BERT-Base profesor | 1,00x | 109.483.778 | — | 91,63 % | referencia |
| k=256 | 2,39x | 45.792.002 | 52,41 % | 50,92 % | -40,71 % |
| k=128 | 2,39x | 45.792.002 | 52,41 % | 50,92 % | -40,71 % |
| k=64 (publicado) | 3,11x | 35.170.562 | 51,38 % | 64,22 % | -27,41 % |
| k=32 | 3,67x | 29.859.842 | 49,77 % | 65,83 % | -25,80 % |

Métrica principal del checkpoint publicado: GLUE SST-2 Validation Accuracy = 64,22 % (872 muestras, split de validación, RTX 3090). No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en FP32 para 35,17 M de parámetros (aproximadamente 140 MB de pesos), más overhead de activaciones; cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; el autor evaluó en NVIDIA GeForce RTX 3090 (24 GB), pero el modelo es sobredimensionado para ese hardware.
- Cabe en GPU consumer: sí, en RTX 3060, RTX 4060, RTX 4090 y GPUs integradas con suficiente memoria; también en CPU.
- Opciones de despliegue: la model card documenta carga mediante `transformers` (`BertForSequenceClassification`) más la librería `neuralops` (`compress_model` y `load_surgeried_model`). No se documentan exportaciones a vLLM, llama.cpp, Ollama ni TGI; al ser un modelo de clasificación BERT, las opciones habituales serían TorchServe, FastAPI o ONNX Runtime, aunque no están confirmadas en la información disponible.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | SST-2 Acc | Licencia | Disponibilidad |
|---|---:|---|---:|---|---|
| `Hooshaai/bert-comp-dobi-svd-sst2` (k=64) | 35,17 M | No disponible | 64,22 % | MIT | Hugging Face |
| `google-bert/bert-base-uncased` (profesor) | 109,48 M | 512 tokens (estándar BERT) | 91,63 % (según el autor) | Apache 2.0 | Hugging Face |
| `textattack/bert-base-uncased-SST-2` | ~110 M | 512 tokens | ~92 % (referencia habitual de la comunidad) | Apache 2.0 | Hugging Face |
| `distilbert-base-uncased-finetuned-sst-2-english` | ~67 M | 512 tokens | ~91 % (referencia habitual de la comunidad) | Apache 2.0 | Hugging Face |

La comparativa muestra que el checkpoint comprimido sacrifica más de 25 puntos de precisión frente a alternativas destiladas de tamaño similar (DistilBERT, ~67 M) que mantienen precisiones cercanas al 91 %. Por tanto, su interés es metodológico (compresión SVD + LoRA healing), no de rendimiento absoluto.

## Limitaciones y advertencias

- Precisión muy reducida: 64,22 % en SST-2 frente al 91,63 % del profesor; una caída de 27,41 puntos porcentuales la hace inadecuada para producción en clasificación de sentimiento.
- El healing LoRA no es monótono: k=256 y k=128 empeoran tras el healing (52,41 % → 50,92 %), lo que indica inestabilidad del procedimiento de recuperación.
- Solo inglés: el tokenizador y el modelo base son `bert-base-uncased`; no hay soporte multilingüe.
- Dominio restringido: entrenado y evaluado únicamente en reseñas de SST-2; el rendimiento fuera de ese dominio no está medido.
- Riesgo de alucinación: no aplica como generador, pero sí hay riesgo de clasificaciones erróneas sistemáticas por la compresión agresiva.
- Sesgos: no se documentan análisis de sesgo; hereda los sesgos de `bert-base-uncased` y de SST-2.
- Restricciones de licencia: MIT, permite uso comercial; no obstante, la precisión hace desaconsejable su uso en producción.
- Dependencia de la librería `neuralops`: la carga requiere reconstruir la topología comprimida antes de aplicar el state dict; no es un checkpoint estándar de `transformers` cargable directamente con `from_pretrained`.
- Los resultados de benchmarks están declarados por el autor y marcados como no verificados (`verified: false`).
- El repositorio tiene muy poca tracción (115 descargas, 1 like), lo que reduce la validación comunitaria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Hooshaai/bert-comp-dobi-svd-sst2
- Modelo base: https://huggingface.co/google-bert/bert-base-uncased
- Repositorio NeuralOps: https://github.com/tahamajs/NeuralOps
- Implementación del compresor `dobi_svd`: https://github.com/tahamajs/NeuralOps/blob/main/neuralops/compression/svd/dobi_svd.py
- Licencia MIT: https://github.com/tahamajs/NeuralOps/blob/main/LICENSE
- Dataset GLUE SST-2: https://huggingface.co/datasets/nyu-mll/glue
