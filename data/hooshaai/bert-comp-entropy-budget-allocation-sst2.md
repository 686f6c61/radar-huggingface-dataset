# Hooshaai/bert-comp-entropy-budget-allocation-sst2

## Resumen

`Hooshaai/bert-comp-entropy-budget-allocation-sst2` es un checkpoint de clasificacion de sentimiento en ingles derivado de `google-bert/bert-base-uncased` (109.483.778 parametros, 12 capas, dimension oculta 768) y ajustado sobre GLUE SST-2. Ha sido comprimido fisicamente con el motor `EntropyBudgetCompressor` de la libreria NeuralOps, que asigna rangos de forma global mediante entropia de activaciones blanqueadas, y posteriormente "curado" con adaptadores LoRA de rango 8. El checkpoint publicado corresponde al rango de compromiso `k=128`, con 45.792.002 parametros, una reduccion del 58,17 % y una ratio de compresion fisica de 2,391x.

El modelo resuelve una tarea acotada: clasificacion binaria de sentimiento (0 = negativo, 1 = positivo) sobre texto en ingles. Su interes no esta en el rendimiento absoluto, sino en que documenta de forma reproducible el compromiso entre ratio de compresion y exactitud en un transformer estandar: parte de una linea base docente del 91,63 % en SST-2 y llega al 75,92 % tras compresion y recuperacion LoRA, con una caida de paridad de 15,71 puntos. Es un artefacto de investigacion sobre compresion de modelos, no un modelo listo para produccion.

La ficha se basa en la model card del autor, en las etiquetas de Hugging Face y en el model-index declarado. No hay articulo cientifico ni resultados de terceros disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT-base (transformer encoder), 12 capas, D=768, con topologia comprimida por SVD y asignacion de rango por presupuesto de entropia |
| Parametros totales | 45.792.002 en el checkpoint comprimido (109.483.778 en el modelo base sin comprimir) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el modelo base BERT-base admite 512 tokens) |
| Tipos de cuantizacion | no disponible; el repo distribuye pesos en `pytorch_model.bin` (float, sin cuantizacion declarada) |
| Idiomas soportados | ingles (`en`) |
| Licencia | MIT |
| Formato de pesos | `pytorch_model.bin` (state dict comprimido con factores de bajo rango y adaptadores LoRA integrados), `config.json`, `compression_summary.json`, activos de tokenizador `bert-base-uncased` |
| Tarea | Clasificacion de texto, 2 etiquetas (sentimiento) |
| Libreria | `neuralops` |
| Tamano del repo | 0,1 GB |
| Rango de compresion (`k`) | 128 (checkpoint publicado) |

## Arquitectura y entrenamiento

El modelo parte de `google-bert/bert-base-uncased`, un transformer encoder de 12 capas y 768 dimensiones de ocultacion, preentrenado por Google y afinado posteriormente sobre GLUE SST-2. Sobre esa base, NeuralOps aplica `EntropyBudgetCompressor` (familia `svd`), un operador que asigna rangos de truncamiento de forma global entre capas segun la entropia de las activaciones blanqueadas, en lugar de aplicar un rango uniforme. El resultado se serializa con el rango `k=128`.

El proceso de recuperacion documentado consiste en: compresion fisica, evaluacion zero-shot sobre la particion de validacion de SST-2 (872 muestras) y, cuando la caida de exactitud supera 2,0 puntos con una reduccion mayor que 1,10x, aplicacion de LoRA de rango `r=8` durante 50 pasos con `lr=2e-4` y un presupuesto de 45 segundos. La evaluacion se realizo en una NVIDIA GeForce RTX 3090 de 24 GB. No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO.

La tabla multi-rango publicada por el autor muestra un comportamiento no monotono relevante: `k=256` (ratio 1,63x, 67.034.882 parametros) obtiene 49,08 % tras LoRA, `k=128` (ratio 2,39x) alcanza 75,92 %, `k=64` (ratio 3,11x) se queda en 50,92 % y `k=32` (ratio 3,67x) tambien en 50,92 %. Es decir, solo el punto `k=128` se recupera de forma apreciable; los demas quedan cerca del azar en una tarea binaria.

## Capacidades

- Clasificacion binaria de sentimiento en ingles (positivo/negativo) sobre textos cortos, el caso de uso para el que fue afinado.
- Inferencia de una sola pasada con `BertForSequenceClassification`; no genera texto.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no, solo ingles.
- Capacidades especiales: ninguna declarada (sin vision, audio ni modo de razonamiento). El checkpoint incluye adaptadores LoRA de recuperacion integrados en el state dict.

## Casos de uso

- Analisis de resenas de producto en ingles: el modelo clasifica polaridad positiva o negativa en una pasada de encoder, adecuado para lotes grandes donde el coste por inferencia importa mas que la precision maxima.
- Filtrado de comentarios en foros o redes: preetiquetado rapido de mensajes en ingles para priorizar revision humana, aprovechando el menor tamano del checkpoint (45,8 M de parametros frente a 109,5 M).
- Investigacion en compresion de modelos: el repositorio incluye `compression_summary.json` con telemetria de los rangos `k=256, 128, 64, 32`, util como punto de comparacion reproducible para nuevos metodos de truncamiento SVD.
- Docencia y experimentacion: ejemplo completo y autocontenido de un pipeline de compresion mas recuperacion LoRA sobre un transformer estandar, con codigo de reconstruccion en la model card.
- Validacion de pipelines de despliegue: por su tamano reducido sirve para probar integraciones de `neuralops` y transformers en entornos con GPU de gama media.
- Clasificacion de encuestas abiertas en ingles: etiquetado de respuestas cortas de satisfaccion (NPS, feedback) en escenarios donde el 75,92 % de exactitud es suficiente para agregados estadisticos, no para decisiones individuales.

## Benchmarks y rendimiento

Resultados declarados por el autor en el model-index (no verificados, `verified: false`) y en la model card. Dataset: GLUE SST-2, particion de validacion (872 muestras).

| Modelo / configuracion | Ratio de compresion | Parametros | Exactitud SST-2 val. |
|---|---|---|---|
| Docente sin comprimir (`bert-base-uncased` afinado) | 1,00x | 109.483.778 | 91,63 % |
| `k=256` + LoRA | 1,63x | 67.034.882 | 49,08 % |
| `k=128` + LoRA (checkpoint publicado) | 2,39x | 45.792.002 | 75,92 % |
| `k=64` + LoRA | 3,11x | 35.170.562 | 50,92 % |
| `k=32` + LoRA | 3,67x | 29.859.842 | 50,92 % |

Datos adicionales del checkpoint `k=128`: exactitud zero-shot 52,41 %, caida de paridad frente al docente 15,71 puntos. No hay resultados de MMLU, HumanEval ni GSM8K, que no aplican a un modelo de clasificacion de sentimiento.

## Requisitos de hardware

- VRAM estimada para inferencia: menos de 1 GB en float32 para 45,8 M de parametros (aproximadamente 183 MB de pesos mas activaciones y tokenizador); en la practica cabe en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; el autor evaluo en una NVIDIA GeForce RTX 3090 de 24 GB, pero es sobredimensionada para este checkpoint.
- Cabe en GPU consumer: si, incluidas GTX 1650, RTX 3060, RTX 4060 y similares; tambien en CPU.
- Opciones de despliegue: la model card documenta carga via `neuralops` (`compress_model` + `load_state_dict`) y la API `neuralops.hub.load_surgeried_model`. No se documentan exportaciones a GGUF, ONNX, vLLM, TGI ni Ollama, y el checkpoint no es directamente cargable con `AutoModel` sin reconstruir antes la topologia comprimida.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Exactitud SST-2 val. | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `Hooshaai/bert-comp-entropy-budget-allocation-sst2` (k=128) | 45,8 M | no disponible | 75,92 % (autor) | MIT | Hugging Face, requiere `neuralops` |
| `google-bert/bert-base-uncased` afinado en SST-2 (docente de referencia) | 109,5 M | 512 tokens | 91,63 % (autor) | Apache 2.0 | Hugging Face, transformers |
| `distilbert-base-uncased` afinado en SST-2 | 66 M | 512 tokens | no disponible en la informacion proporcionada | Apache 2.0 | Hugging Face, transformers |
| `roberta-base` afinado en SST-2 | 125 M | 512 tokens | no disponible en la informacion proporcionada | MIT | Hugging Face, transformers |

La comparativa es aproximada: solo el docente y el checkpoint comprimido tienen cifras en la informacion disponible. DistilBERT es el competidor natural en la franja de 45-70 M de parametros, pero no se han proporcionado sus resultados para contrastar.

## Limitaciones y advertencias

- Caida de rendimiento severa: 75,92 % frente al 91,63 % del docente, una perdida de 15,71 puntos. En una tarea binaria, el azar es 50 %, por lo que el margen real es de unos 26 puntos.
- Fragilidad de la configuracion: los rangos `k=256`, `k=64` y `k=32` quedan en 49-51 %, practicamente al azar; solo `k=128` se recupera. No hay garantia de que la receta LoRA generalice a otros datasets o tareas.
- No es directamente compatible con `transformers`: hay que reconstruir la topologia comprimida con `neuralops` antes de cargar el state dict (`strict=False`), lo que anade una dependencia externa y riesgo de desalineacion de claves.
- Solo ingles y solo clasificacion de sentimiento binaria; no admite generacion, razonamiento ni tool calling.
- Sesgos: hereda los del corpus de preentrenamiento de `bert-base-uncased` y del dominio de resenas de SST-2; no se han publicado analisis de sesgo ni evaluaciones de robustez.
- Riesgo de alucinacion no aplica en sentido generativo, pero si hay riesgo de clasificaciones erroneas confiadas en textos fuera de dominio (sarcasmo, negaciones complejas, dominios tecnicos).
- Licencia MIT permite uso comercial, pero el estado degradado del modelo lo desaconseja en produccion sin una evaluacion propia en el dominio objetivo.
- Los benchmarks declarados estan marcados como no verificados (`verified: false`) y proceden unicamente del autor.
- El repo ocupa 0,1 GB y tiene muy poca traccion (57 descargas, 1 like), sin evidencia de mantenimiento ni soporte.

## Enlaces

- Hugging Face: https://huggingface.co/Hooshaai/bert-comp-entropy-budget-allocation-sst2
- Repositorio NeuralOps: https://github.com/tahamajs/NeuralOps
- Implementacion del compresor: https://github.com/tahamajs/NeuralOps/blob/main/neuralops/compression/svd/entropy_budget_allocation.py
- Licencia: https://github.com/tahamajs/NeuralOps/blob/main/LICENSE
- Modelo base: https://huggingface.co/google-bert/bert-base-uncased
- Dataset: https://huggingface.co/datasets/nyu-mll/glue
