# artha-agastya/indonesian-sentiment-analysis-v1

## Resumen

`artha-agastya/indonesian-sentiment-analysis-v1` es un checkpoint de clasificación de sentimiento en indonesio publicado por el autor individual artha-agastya (I Made Artha Agastya) el 25 de diciembre de 2026. Según la model card, se trata de la exportación a ONNX (opset 14) del modelo base IndoBERT-base con una cabeza de clasificación de tres etiquetas (negativo, neutro, positivo), orientada a despliegue en dispositivos edge. El repositorio se publica bajo licencia MIT y está etiquetado con los tags `onnx`, `safetensors`, `bert`, `sentiment-analysis`, `indonesian`, `edge` y `text-classification`.

El punto crítico que el propio autor advierte en la model card es que el modelo **no ha sido ajustado (fine-tuned) para clasificación de sentimiento**: la cabeza clasificadora está inicializada aleatoriamente, por lo que su rendimiento real es cercano al azar con tres clases (accuracy 0,402 y macro F1 0,394 declarados). Es, por tanto, una plantilla de despliegue y un pipeline reproducible (ONNX Runtime, servidor FastAPI y Docker) más que un clasificador listo para producción.

Su relevancia ahora es limitada pero concreta: sirve como esqueleto de referencia para quien necesite montar una tubería de inferencia ONNX ligera para texto en indonesio sobre IndoBERT-base, con el paso de fine-tuning pendiente. El repositorio ocupa 1,0 GB e incluye pesos en `safetensors` además del `model.onnx` (unos 498 MB según la model card).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT (IndoBERT-base), encoder transformer con cabeza de clasificación de 3 clases |
| Parametros totales | 124.443.651 (metadatos del Hub); la model card indica "~110M" |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la model card; el ejemplo de uso trunca a 128 tokens, consistente con el máximo nativo de BERT (512) |
| Tipos de cuantizacion | no disponible (se exporta a ONNX en precisión estándar; no se documentan variantes cuantizadas) |
| Idiomas soportados | indonesio (`id`) |
| Licencia | MIT |
| Formato de pesos | `safetensors` y ONNX (opset 14) |

## Arquitectura y entrenamiento

La arquitectura es la de IndoBERT-base, un transformer encoder de la familia BERT con vocabulario y preentrenamiento en indonesio, exportado de PyTorch a ONNX con opset 14. Según la model card, el tamaño de fichero del artefacto ONNX es de aproximadamente 498 MB y el modelo tiene del orden de 110 millones de parámetros; los metadatos del Hub reportan 124.443.651 parámetros de pesos completos. La cabeza de clasificación produce tres logits correspondientes a las etiquetas `negative` (0), `neutral` (1) y `positive` (2).

No se documenta ningún proceso de entrenamiento o ajuste adicional por parte del autor: la model card indica explícitamente que el checkpoint es el modelo base IndoBERT exportado a ONNX, **sin fine-tuning** en clasificación de sentimiento, y que la cabeza clasificadora está inicializada de forma aleatoria. No hay información sobre número de tokens de entrenamiento, composición del corpus, RLHF/DPO ni innovaciones técnicas (decodificación especulativa, atención lineal, etc.). El pipeline de uso documentado emplea ONNX Runtime con `input_ids` y `attention_mask` y una softmax sobre la salida.

## Capacidades

- Clasificación de texto en indonesio en tres clases de sentimiento (negativo, neutro, positivo) mediante una cabeza lineal sobre representaciones de IndoBERT-base.
- Inferencia vía ONNX Runtime con entradas `input_ids` y `attention_mask`; la salida es un vector de logits de tres elementos.
- Integración con Hugging Face Hub (`huggingface_hub` / `huggingface-cli`) para descarga del `model.onnx` y del tokenizador.
- Servidor de inferencia FastAPI incluido en el repositorio GitHub, con endpoint `POST /predict` que recibe `{"text": ...}`.
- Contenedor Docker provisto (`Dockerfile`) para despliegue autocontenido en el puerto 8001.
- Empaquetado como extra instalable (`pip install -e ".[inference]"`) en el repositorio del autor.
- No dispone de tool calling, function calling, capacidades de agente, razonamiento multi-paso, visión, audio ni modo de razonamiento explícito.

## Casos de uso

- **Punto de partida para un clasificador de sentimiento en indonesio**: el checkpoint sirve como base para hacer fine-tuning sobre un corpus etiquetado de reseñas o redes sociales en indonesio, dado que la cabeza ya está inicializada aleatoriamente y el encoder aporta representaciones preentrenadas en ese idioma.
- **Despliegue edge con ONNX Runtime**: el artefacto `model.onnx` (≈498 MB) se ejecuta con ONNX Runtime en CPU o en aceleradores modestos, sin dependencia de PyTorch en tiempo de inferencia, lo que encaja en dispositivos con recursos limitados una vez ajustado el modelo.
- **Microservicio de análisis de opiniones en FastAPI**: el repositorio incluye `python -m inference.server --port 8001` con un endpoint `POST /predict`, lo que permite levantar un servicio HTTP de clasificación de sentimiento en local o en un contenedor Docker.
- **Análisis de reseñas de producto en comercio electrónico**: una vez fine-tuneado, el modelo puede clasificar comentarios de compradores en indonesio (por ejemplo, "Produk ini sangat bagus dan berkualitas tinggi") en positivo, neutro o negativo para alimentar paneles de reputación.
- **Monitorización de redes sociales en indonesio**: integrado en un pipeline de ingesta, el clasificador permitiría etiquetar automáticamente menciones y quejas con baja latencia en CPU mediante ONNX.
- **Filtrado previo de tickets de soporte**: el modelo puede actuar como primera etapa de triaje en un sistema de atención al cliente en indonesio, derivando los mensajes negativos a revisión humana.
- **Referencia reproducible de exportación PyTorch → ONNX**: el repositorio documenta el flujo completo (descarga de ficheros, tokenizador, sesión ONNX, Docker), por lo que sirve como plantilla para exportar otros modelos BERT a ONNX.

## Benchmarks y rendimiento

Los datos declarados por el autor en el `model-index` de la model card corresponden al modelo sin ajustar (cabeza clasificadora inicializada aleatoriamente) y están marcados como `verified: false`:

| Metrica | Valor | Dataset | Verificado |
|---|---|---|---|
| Macro F1 | 0,394 | Base IndoBERT (unfine-tuned) | No |
| Accuracy | 0,402 | Base IndoBERT (unfine-tuned) | No |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible. El propio autor indica que la accuracy base en tareas de sentimiento en indonesio es baja (~40 %) precisamente porque la cabeza no está entrenada.

## Requisitos de hardware

- **VRAM estimada para inferencia**: no disponible como medición; con 124.443.651 parámetros en FP32 el peso ronda los 0,5 GB, y el artefacto ONNX declarado ocupa unos 498 MB. La memoria de trabajo depende de la longitud de secuencia y del tamaño de batch (el ejemplo usa `max_length=128`).
- **GPU recomendadas**: no se documentan. Por tamaño, el modelo cabe con holgura en cualquier GPU consumer con 2-4 GB de VRAM disponible (por ejemplo, RTX 3060, RTX 4060, RTX 4090), así como en GPU de datacenter (A100, H100) donde estaría infrautilizada.
- **Cabe en consumer GPU**: sí, con las reservas anteriores sobre el hecho de que el modelo no está ajustado.
- **Opciones de despliegue**: ONNX Runtime (documentado en la model card), servidor FastAPI del repositorio del autor y contenedor Docker (`docker build -t indonesian-sentiment-edge:latest -f Dockerfile .`). No se mencionan vLLM, llama.cpp, Ollama ni TGI, que además no son el vehículo natural para un encoder de clasificación.
- **Latencia y throughput estimados**: no disponibles; no se publican mediciones.

## Comparativa con modelos similares

No hay datos de rendimiento publicados para este checkpoint que permitan una comparación numérica honesta; la tabla recoge únicamente los datos disponibles de cada modelo y marca los huecos.

| Modelo | Parametros | Contexto | Licencia | Estado del ajuste | Disponibilidad |
|---|---|---|---|---|---|
| artha-agastya/indonesian-sentiment-analysis-v1 | 124.443.651 (Hub) | no disponible (ejemplo a 128 tokens) | MIT | Sin fine-tuning (cabeza aleatoria) | Hugging Face |
| IndoBERT-base (modelo base de referencia) | ~110M (según model card) | no disponible en esta ficha | no disponible | Preentrenamiento en indonesio | Hugging Face |
| Otros clasificadores de sentimiento en indonesio | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa cuantitativa frente a alternativas de la misma categoría se considera no disponible con la información proporcionada.

## Limitaciones y advertencias

- **El modelo no está ajustado para la tarea**: la model card advierte explícitamente de que la cabeza clasificadora está inicializada aleatoriamente. Con accuracy 0,402 y macro F1 0,394 sobre tres clases, el rendimiento es cercano a una asignación aleatoria; no debe usarse en producción sin entrenamiento previo.
- **Métricas no verificadas**: los resultados del `model-index` figuran con `verified: false` y corresponden al modelo base sin ajustar, no a un clasificador de sentimiento entrenado.
- **Sesgos**: no hay documentación sobre sesgos, dominios de entrenamiento ni cobertura dialectal del indonesio.
- **Riesgo de alucinación**: no aplica en el sentido generativo (es un clasificador), pero sí hay riesgo de etiquetas erróneas sistemáticas derivadas de la cabeza aleatoria.
- **Limitaciones de idioma y contexto**: el modelo solo está destinado a indonesio (`id`); no hay datos sobre el límite efectivo de contexto ni sobre el comportamiento con textos largos (el ejemplo trunca a 128 tokens).
- **Restricciones de licencia**: licencia MIT, permisiva para uso comercial, pero sujeta a la licencia del modelo base IndoBERT del que deriva; debe verificarse la compatibilidad de esa licencia antes de un despliegue comercial.
- **Tamaño del repositorio**: 1,0 GB para un modelo de ~110-124 M de parámetros, lo que sugiere ficheros duplicados (pesos `safetensors` y `model.onnx`); conviene descargar solo los artefactos necesarios con `huggingface-cli download`.
- **Caveat de producción**: el par de métricas declarado (~0,40) no justifica ningún sistema automatizado de decisión; cualquier uso real exige fine-tuning con datos propios y evaluación independiente.
- **Recuento de parámetros inconsistente**: los metadatos del Hub indican 124.443.651 parámetros mientras la model card declara "~110M"; conviene comprobarlo al cargar los pesos.

## Enlaces

- Hugging Face: https://huggingface.co/artha-agastya/indonesian-sentiment-analysis-v1
- Repositorio GitHub (servidor de inferencia y Docker): https://github.com/arthaAgastya/indonesian-sentiment-edge
