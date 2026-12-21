# Hooshaai/bert-comp-swift-svd-sst2

## Resumen

`bert-comp-swift-svd-sst2` es un checkpoint de BERT-Base (`google-bert/bert-base-uncased`) afinado en GLUE SST-2 y posteriormente comprimido mediante la técnica `swift_svd` del motor `SwiftSVDCompressor` de la librería NeuralOps, seguido de un proceso de recuperación con LoRA. Lo publica el usuario Hooshaai en Hugging Face y su propósito es demostrar el compromiso entre ratio de compresión física y precisión downstream en un modelo de clasificación de sentimiento en inglés.

El checkpoint serializado corresponde al rango `k=256`, con 67.034.882 parámetros frente a los 109.483.778 del BERT-Base original (reducción del 38,77 %, ratio de compresión física de 1,633x). La precisión declarada en la validación de GLUE SST-2 es del 75,80 %, frente al 91,63 % del modelo profesor sin comprimir, lo que supone una pérdida de paridad de 15,83 puntos.

Su relevancia es metodológica más que de rendimiento: documenta una evaluación Pareto multi-rango (`k=256, 128, 64, 32`) con métricas antes y después del "healing" LoRA, lo que permite evaluar empíricamente cuánta precisión se sacrifica al aplicar compresión SVD truncada sobre un transformer pequeño.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT-Base (transformer encoder bidireccional), 12 capas, dimensión oculta D=768 |
| Parametros totales | 67.034.882 (comprimido, k=256); base original 109.483.778 |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible en la información proporcionada (el modelo base BERT-Base usa 512 tokens, pero la ficha no lo declara) |
| Tipos de cuantizacion | no disponible; el artefacto se distribuye en `pytorch_model.bin` (float32/float16 no especificado) |
| Idiomas soportados | inglés (`en`) |
| Licencia | MIT |
| Formato de pesos | `pytorch_model.bin` (state dict serializado de PyTorch); tokenizer en `vocab.txt`, `tokenizer.json`, `tokenizer_config.json` |

## Arquitectura y entrenamiento

El modelo parte de `google-bert/bert-base-uncased`, un encoder transformer de 12 capas y 768 dimensiones de ocultación, afinado para clasificación de secuencias con 2 etiquetas (sentimiento negativo/positivo) sobre GLUE SST-2. Sobre ese checkpoint se aplica `SwiftSVDCompressor`, descrito por el autor como una SVD truncada cerrada y rápida con distribución de valores singulares de raíz cuadrada simétrica, registrada bajo la clave `swift_svd` en `COMPRESSOR_REGISTRY`.

El pipeline de compresión evalúa cuatro rangos (`k=256, 128, 64, 32`) y, cuando la compresión zero-shot degrada la precisión más de 2,0 puntos con una reducción superior a 1,10x, aplica un "healing" con LoRA de rango `r=8` durante 50 pasos con tasa de aprendizaje 2e-4 y un presupuesto de 45 segundos. Los adaptadores LoRA y los factores de bajo rango quedan integrados en el state dict serializado. La evaluación se realizó físicamente en una NVIDIA GeForce RTX 3090 (24 GB) sobre el split de validación de SST-2 (872 muestras).

## Capacidades

- Clasificación de sentimiento binaria en inglés (tarea GLUE SST-2), con salida de logits para 2 clases.
- Inferencia sobre texto corto en inglés con el tokenizador `bert-base-uncased` estándar.
- No soporta generación de texto: es un encoder de clasificación, no un modelo causal.
- No hay soporte declarado de tool calling, function calling, agentes ni razonamiento multi-paso.
- No hay capacidades multimodales (visión, audio) ni modo "thinking".
- Capacidad multilingüe limitada al inglés, según el campo `language: en`.

## Casos de uso

- Análisis de sentimiento en reseñas de producto o comentarios de usuarios en inglés: el modelo devuelve una etiqueta binaria por secuencia, adecuado para pipelines de moderación o agregación de opiniones donde se prioriza el tamaño reducido del checkpoint (67 M de parámetros).
- Clasificación por lotes en entornos con recursos limitados: al ocupar un 38,8 % menos de parámetros que BERT-Base, permite servir la tarea en GPUs consumer o incluso en CPU con latencias aceptables para volúmenes moderados.
- Investigación sobre compresión de modelos: el repositorio incluye `compression_summary.json` con telemetría de los cuatro rangos evaluados, útil como referencia reproducible para comparar técnicas de SVD truncada frente a otras alternativas.
- Prototipado de pipelines de NLP con la API de NeuralOps: el script de carga en una línea (`load_surgeried_model`) facilita integrar el checkpoint en experimentos de la librería sin reconstruir manualmente la topología comprimida.
- Evaluación de la relación compresión-precisión en entornos académicos: los datos de paridad frente al profesor (91,63 % vs 75,80 %) sirven para calibrar expectativas sobre cuánta degradación aceptar en producción.
- Filtrado previo de contenido en inglés en sistemas de ingestión de datos: como clasificador ligero, puede etiquetar grandes volúmenes de texto antes de pasarlos a modelos mayores, reduciendo coste computacional.

## Benchmarks y rendimiento

Datos declarados por el autor en el `model-index` de la model card (no verificados):

| Metrica | Valor |
|---|---|
| GLUE SST-2 Validation Accuracy (checkpoint publicado, k=256 con LoRA) | 75,80 % |
| GLUE SST-2 Validation Accuracy (profesor sin comprimir) | 91,63 % |
| Paridad frente al profesor | -15,83 % |
| Zero-shot (k=256, sin LoRA) | 59,52 % |

Evaluación Pareto multi-rango declarada por el autor (split de validación SST-2, 872 muestras, RTX 3090):

| Rango (k) | Ratio fisico | Parametros comprimidos (reduccion) | Zero-Shot Acc | Healed Acc | Paridad vs profesor (91,63 %) |
|:---:|:---:|---:|---:|---:|---:|
| 256 (publicado) | 1,63x | 67.034.882 (-38,8 %) | 59,52 % | 75,80 % (LoRA) | -15,83 % |
| 128 | 2,39x | 45.792.002 (-58,2 %) | 52,41 % | 61,47 % (LoRA) | -30,16 % |
| 64 | 3,11x | 35.170.562 (-67,9 %) | 51,38 % | 50,92 % (LoRA) | -40,71 % |
| 32 | 3,67x | 29.859.842 (-72,7 %) | 50,00 % | 68,12 % (LoRA) | -23,51 % |

## Requisitos de hardware

- VRAM estimada para inferencia: al tratarse de un checkpoint de 67 M de parámetros, el peso en float32 ocupa aproximadamente 268 MB y en float16 unos 134 MB; el repositorio completo ocupa 0,1 GB.
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de VRAM libre es suficiente; el autor realizó la evaluación en una NVIDIA GeForce RTX 3090 (24 GB), pero el modelo cabe holgadamente en GPUs consumer como RTX 3060, RTX 4090 o incluso iGPU con suficiente memoria compartida.
- Cabe en GPU consumer: sí, en prácticamente cualquier GPU moderna; también es viable en CPU para inferencia por lotes.
- Opciones de despliegue: la carga está documentada mediante la librería NeuralOps (`neuralops.hub.load_surgeried_model` o reconstrucción manual con `compress_model` + `load_state_dict`); no hay soporte declarado para vLLM, llama.cpp, Ollama ni TGI, al no distribuirse en GGUF ni en formato compatible con esos motores.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | SST-2 Acc | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| bert-comp-swift-svd-sst2 (k=256) | 67,0 M (comprimido) | no disponible | 75,80 % | MIT | Hugging Face (NeuralOps) |
| google-bert/bert-base-uncased (profesor) | 109,5 M | 512 tokens (BERT-Base estándar) | 91,63 % (según el autor) | Apache 2.0 | Hugging Face |
| BERT-Base afinado estándar en SST-2 | ~109 M | 512 tokens | ~92-93 % (referencia habitual de la literatura) | Apache 2.0 | Hugging Face |

El checkpoint comprimido sacrifica aproximadamente 16 puntos de precisión frente al profesor a cambio de un 38,8 % menos de parámetros. Para producción real, un BERT-Base afinado sin comprimir ofrece mejor precisión con un coste de memoria todavía modesto; el valor de este modelo reside en la demostración reproducible del método de compresión.

## Limitaciones y advertencias

- Pérdida de precisión significativa: 75,80 % frente al 91,63 % del profesor, una caída de 15,83 puntos que lo hace poco adecuado para producción sensible a la exactitud.
- El resultado de 75,80 % está marcado como `verified: false` en el `model-index`; no hay verificación independiente.
- Solo inglés: el campo de idioma declara únicamente `en`; el rendimiento en otros idiomas no está evaluado.
- Sesgos: al derivar de `bert-base-uncased` entrenado con datos web, hereda los sesgos del corpus original; no se documentan análisis de sesgo específicos.
- Riesgo de alucinación: limitado al ser un clasificador, pero puede producir etiquetas erróneas en textos ambiguos, sarcásticos o de dominio especializado.
- Restricciones de licencia: MIT, permisiva para uso comercial, aunque la licencia del modelo base (Apache 2.0) también debe respetarse.
- Dependencia de la librería NeuralOps: la carga requiere reconstruir la topología comprimida con `compress_model` antes de aplicar el state dict; no es un checkpoint estándar de `transformers` cargable directamente con `AutoModelForSequenceClassification.from_pretrained`.
- Repositorio con muy poca tracción (49 descargas, 0 likes) y creado en noviembre de 2026; no hay evidencia de mantenimiento continuado.
- El README menciona el repositorio `tahamajs/bert-comp-swift-svd-sst2` mientras que el ID publicado es `Hooshaai/bert-comp-swift-svd-sst2`; conviene verificar la correspondencia antes de usar los scripts de ejemplo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Hooshaai/bert-comp-swift-svd-sst2
- Modelo base: https://huggingface.co/google-bert/bert-base-uncased
- Librería NeuralOps (GitHub): https://github.com/tahamajs/NeuralOps
- Implementación de SwiftSVDCompressor: https://github.com/tahamajs/NeuralOps/blob/main/neuralops/compression/svd/swift_svd.py
- Licencia MIT de NeuralOps: https://github.com/tahamajs/NeuralOps/blob/main/LICENSE
- Dataset GLUE (SST-2): https://huggingface.co/datasets/nyu-mll/glue
