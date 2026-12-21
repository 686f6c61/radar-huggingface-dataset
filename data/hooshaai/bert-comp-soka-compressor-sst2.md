# Hooshaai/bert-comp-soka-compressor-sst2

## Resumen

`bert-comp-soka-compressor-sst2` es un checkpoint de `google-bert/bert-base-uncased` (109,5 millones de parametros, 12 capas, dimension oculta 768) afinado para analisis de sentimiento binario en GLUE SST-2 y posteriormente comprimido mediante el compresor de bajo rango `soka_compressor` (`LowRankCompressor`, variante SoKA: Second-Order Knowledge-Aware Low-Rank Linear Compressor) de la libreria NeuralOps, mantenida por el autor Hooshaai.

El modelo aplica una descomposicion de bajo rango con rango seleccionado k=64, lo que reduce el numero de parametros a 35.165.954 (-67,88 %) y logra una ratio de compresion fisica de 3,113x respecto al BERT-base original. Tras la compresion se aplica un proceso de "LoRA healing" (adaptadores LoRA de rango r=8, 50 pasos, lr=2e-4) para recuperar parte de la precision perdida por el truncamiento de rango.

Es relevante como ejemplo reproducible de compresion agresiva de modelos transformer con recuperacion mediante LoRA, y como referencia de los compromisos entre ratio de compresion y precision downstream: el checkpoint incluido alcanza 73,05 % de accuracy en la particion de validacion de SST-2 (872 muestras), frente al 91,63 % del modelo profesor sin comprimir, una perdida de 18,58 puntos porcentuales. El repositorio ocupa 0,1 GB y se distribuye bajo licencia MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT-base (transformer encoder bidireccional), 12 capas, D=768, comprimido con LowRankCompressor / SoKA |
| Parametros totales | 35.165.954 (comprimido, k=64); base original 109.483.778 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el modelo base BERT-base-uncased admite 512 tokens) |
| Tipos de cuantizacion | no disponible; el checkpoint se serializa en `pytorch_model.bin` (float32/float16 segun el state dict original) |
| Idiomas soportados | en (ingles) |
| Licencia | MIT |
| Formato de pesos | PyTorch (`pytorch_model.bin`) con factores de bajo rango y adaptadores LoRA integrados |

## Arquitectura y entrenamiento

El modelo parte de `google-bert/bert-base-uncased`, un transformer encoder de 12 capas y 768 dimensiones de embedding, afinado previamente en GLUE SST-2 como tarea de clasificacion de secuencias con 2 etiquetas (negativo/positivo). Sobre ese checkpoint se aplica el compresor `soka_compressor` de NeuralOps, que realiza una descomposicion de bajo rango de las matrices lineales con rango k=64. El resultado es un state dict fisicamente reducido a 35.165.954 parametros, con una ratio de compresion de 3,113x.

El proceso de recuperacion ("LoRA healing") se activa cuando la compresion zero-shot degrada la precision en mas de 2,0 puntos porcentuales con una reduccion superior a 1,10x. En ese caso se insertan adaptadores LoRA de rango r=8 y se entrenan durante 50 pasos con lr=2e-4 y un presupuesto de 45 segundos. En la evaluacion multi-rango publicada (k=256, 128, 64, 32) sobre la particion de validacion de SST-2 (872 muestras, RTX 3090 de 24 GB), solo el rango k=64 mejoro de forma sustancial tras el healing: paso de 51,38 % zero-shot a 73,05 %. Los rangos k=256, 128 y 32 quedaron en 50,92 % tras el healing, practicamente al nivel de azar para una tarea binaria. El profesor sin comprimir alcanza 91,63 %.

## Capacidades

- Clasificacion de texto binaria de sentimiento (positivo/negativo) en ingles, entrenada sobre GLUE SST-2.
- Generacion de logits de clasificacion (2 clases) a partir de texto tokenizado con el vocabulario `bert-base-uncased`.
- Inferencia en modo evaluacion (`model.eval()`) con pesos comprimidos y adaptadores LoRA integrados.
- No soporta generacion de texto, tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multimodales (vision, audio).
- Capacidad multilingue limitada al ingles, heredada del modelo base `bert-base-uncased`.
- No dispone de modo de razonamiento ni etiquetas think.

## Casos de uso

- Analisis de sentimiento en resenas de producto en ingles: el modelo clasifica cada resena como positiva o negativa con un coste de inferencia reducido gracias al 67,9 % menos de parametros, adecuado para volúmenes altos en CPU o GPU de gama media.
- Monitorizacion de redes sociales: procesamiento por lotes de menciones y comentarios en ingles para detectar tendencia de opinion, aprovechando el bajo peso del checkpoint (0,1 GB) para despliegues en contenedores pequenos.
- Filtrado previo en pipelines de atencion al cliente: clasificacion rapida de tickets o mensajes entrantes para enrutar los negativos a revision humana y los positivos a respuestas automaticas.
- Investigacion sobre compresion de modelos: el checkpoint sirve como referencia reproducible para comparar tecnicas de descomposicion de bajo rango y LoRA healing frente al BERT-base original (91,63 % vs 73,05 % en SST-2).
- Evaluacion de compromisos precision/tamano en entornos con restricciones de memoria: util para estudiar hasta que punto se puede reducir un clasificador BERT sin perder utilidad practica, dado el rango k=64 como punto Pareto seleccionado.
- Prototipado docente o de laboratorio: el repositorio incluye `compression_summary.json` con telemetria completa de los rangos evaluados, lo que facilita reproducir el experimento en una RTX 3090 o equivalente.

## Benchmarks y rendimiento

Resultados declarados por el autor en el model-index (no verificados):

| Tarea | Dataset | Metrica | Valor |
|---|---|---|---|
| Sentiment Classification | GLUE SST-2 (validacion, 872 muestras) | Accuracy | 73,05 % |

Evaluacion multi-rango publicada en la model card (RTX 3090, 24 GB):

| Rango (k) | Ratio fisico | Parametros comprimidos (reduccion) | Accuracy zero-shot | Accuracy tras healing | Diferencia vs profesor (91,63 %) |
|---|---|---|---|---|---|
| 256 | 1,63x | 67.016.450 (-38,8 %) | 59,52 % | 50,92 % (LoRA) | -40,71 % |
| 128 | 2,39x | 45.782.786 (-58,2 %) | 52,41 % | 50,92 % (LoRA) | -40,71 % |
| 64 (checkpoint incluido) | 3,11x | 35.165.954 (-67,9 %) | 51,38 % | 73,05 % (LoRA) | -18,58 % |
| 32 | 3,67x | 29.857.538 (-72,7 %) | 50,00 % | 50,92 % (LoRA) | -40,71 % |

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint comprimido tiene 35,2 millones de parametros; en float32 ocupa aproximadamente 140 MB de pesos, y en float16 unos 70 MB, mas el overhead de activaciones para secuencias de hasta 512 tokens.
- GPU recomendadas: cualquier GPU consumer es suficiente; el autor evaluo en NVIDIA GeForce RTX 3090 (24 GB), pero el modelo cabe holgadamente en tarjetas de 4 GB o menos, e incluso en CPU.
- Cabe en GPU consumer: si, en practicamente cualquier GPU consumer moderna (GTX 1050 Ti, RTX 2060, RTX 3050, RTX 4090, etc.), dado el reducido tamano del checkpoint.
- Opciones de despliegue: el flujo documentado requiere la libreria `neuralops` para reconstruir la topologia comprimida (`compress_model` con `soka_compressor` y rango 64) y cargar el state dict con `load_state_dict(..., strict=False)`. Tambien existe la API universal `neuralops.hub.load_surgeried_model`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada. El healing de LoRA se ejecuta con un presupuesto de 45 segundos y 50 pasos en RTX 3090.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Accuracy SST-2 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `bert-comp-soka-compressor-sst2` (k=64) | 35,2 M (comprimido) | no disponible (base: 512 tokens) | 73,05 % | MIT | Hugging Face (Hooshaai) |
| `google-bert/bert-base-uncased` (profesor, afinado SST-2) | 109,5 M | 512 tokens | 91,63 % (segun el autor) | Apache 2.0 | Hugging Face (Google) |
| `google-bert/bert-base-uncased` (sin afinar) | 109,5 M | 512 tokens | no disponible | Apache 2.0 | Hugging Face (Google) |

No se dispone de datos comparativos con otros modelos comprimidos de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Perdida de precision notable: 73,05 % frente al 91,63 % del profesor en SST-2, una diferencia de 18,58 puntos porcentuales. No es adecuado para produccion si se requiere precision cercana a la del modelo original.
- Los rangos k=256, 128 y 32 colapsan a 50,92 % tras el healing, lo que sugiere inestabilidad del proceso de recuperacion LoRA en esta configuracion; solo k=64 funciona aceptablemente.
- Las metricas del model-index estan marcadas como `verified: false`; los resultados son declarados por el autor y no han sido verificados de forma independiente.
- El modelo solo soporta ingles y clasificacion binaria de sentimiento; no es un modelo de proposito general.
- La carga requiere la libreria `neuralops` y reconstruir la topologia comprimida antes de cargar el state dict con `strict=False`, lo que anade fragilidad al despliegue (dependencia de una libreria no estandar y de la version concreta del compresor).
- Riesgo de alucinacion no aplica en sentido generativo, pero si existe riesgo de clasificaciones erroneas en dominios distintos de resenas (por ejemplo, texto tecnico o ironia), dado el afinado especifico en SST-2.
- Licencia MIT: permite uso comercial sin restricciones, pero el modelo base `bert-base-uncased` de Google tiene licencia Apache 2.0, que debe respetarse igualmente.
- El repositorio tiene 50 descargas y 0 likes en el momento de la consulta; se trata de un checkpoint de investigacion con poca validacion comunitaria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Hooshaai/bert-comp-soka-compressor-sst2
- Modelo base: https://huggingface.co/google-bert/bert-base-uncased
- Libreria NeuralOps (GitHub): https://github.com/tahamajs/NeuralOps
- Implementacion del compresor SoKA: https://github.com/tahamajs/NeuralOps/blob/main/neuralops/compression/low_rank/soka_compressor.py
- Licencia MIT de NeuralOps: https://github.com/tahamajs/NeuralOps/blob/main/LICENSE
- Dataset GLUE SST-2: https://huggingface.co/datasets/nyu-mll/glue
