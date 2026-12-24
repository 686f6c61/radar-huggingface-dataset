# AlmostNobody/Pronghorn-25M

## Resumen
Pronghorn-25M es un modelo de lenguaje de 25.175.424 parametros entrenado desde cero por el autor independiente AlmostNobody, cuarta version de su serie experimental Pronghorn. Emplea una arquitectura transformer decoder-only de estilo Llama (grouped-query attention, SwiGLU, RMSNorm y embeddings atados) con una ventana de contexto de 1.024 tokens y un vocabulario de 16.384 tokens BPE.

El modelo se entreno sobre 1.500.250.112 tokens de una mezcla 70 % FineWeb-Edu y 30 % Cosmopedia v2, en aproximadamente 3 horas y 42 minutos sobre 2 x Tesla T4 en Kaggle, alcanzando una perdida de validacion final de 3,1110, una perplejidad de 22,44 y 1,015 bits por byte. La innovacion principal es el uso de Muon como optimizador para los pesos matriciales (18.874.368 parametros) combinado con AdamW para el resto (6.301.056 parametros).

Es relevante como referencia reproducible de preentrenamiento a pequena escala: incluye el script de entrenamiento, el log de metricas y los checkpoints intermedios, lo que permite estudiar la dinamica de entrenamiento de un modelo de 25M con recursos muy limitados. No es un modelo de produccion: es un modelo base sin ajuste de instrucciones ni de chat.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only de estilo Llama (grouped-query attention, SwiGLU, RMSNorm, embeddings atados) |
| Parametros totales | 25.175.424 |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 1.024 tokens |
| Tipos de cuantizacion | No disponible (pesos publicados en safetensors; el autor no documenta cuantizaciones) |
| Idiomas soportados | Ingles (en) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento
El modelo tiene 12 capas, tamano oculto de 384, 6 cabezas de consulta y 2 cabezas clave-valor (GQA) con dimension de cabeza de 64, feed-forward SwiGLU de 1.024 y normalizacion RMSNorm. Los embeddings de entrada y la cabeza de salida estan atados (6.291.456 parametros compartidos). El desglose de parametros es: 18.883.584 en las 12 capas (393.216 de atencion y 1.179.648 de feed-forward por capa, mas 768 de normas por capa) y 384 en la norma final.

El preentrenamiento consumio 1.500.250.112 tokens en 15 shards, aproximadamente una epoca, con 5.723 pasos de 262.144 tokens cada uno y 153 pasos de calentamiento. El batch se construyo con 16 micro-batches x 8 de acumulacion x 2 GPU x 1.024 tokens de contexto, en fp16 con GradScaler y `torch.compile` sobre PyTorch 2.11.0 (CUDA 13.0). El optimizador Muon cubre 18.874.368 parametros con LR pico de 2e-2 y AdamW cubre 6.301.056 con LR pico de 2e-3. El throughput fue de aproximadamente 114.000 tokens/s. La evaluacion se realizo cada 250 pasos sobre 1.310.720 tokens y los checkpoints se guardaron cada 500 pasos o 30 minutos.

## Capacidades
- Generacion de texto autoregresiva en ingles, en modo continuacion de prompt (modelo base, no instruct).
- Modelado de lenguaje causal: el autor reporta perdida, perplejidad y bits por byte como metricas de calidad.
- Contexto de 1.024 tokens, adecuado solo para fragmentos cortos.
- No dispone de soporte documentado de tool calling ni de function calling.
- No dispone de soporte documentado de agentes ni de razonamiento multi-paso.
- Capacidad multilingue limitada al ingles segun los metadatos del modelo.
- No hay modo de razonamiento explicito, vision ni audio.

## Casos de uso
- Estudio de dinamicas de preentrenamiento: el repositorio incluye `train.py`, `metrics.jsonl` y checkpoints en los pasos 5.500 y 5.723, lo que permite reproducir la curva de perdida y analizar el efecto de Muon frente a AdamW en modelos pequenos.
- Docencia y formacion en LLM: con 25M de parametros y una arquitectura estandar, sirve para explicar GQA, SwiGLU, RMSNorm y embeddings atados en un modelo que se puede inspeccionar completo.
- Experimentos de tokenizacion: el vocabulario de 16.384 tokens BPE permite comparar tasas de compresion y perplejidad frente a tokenizadores mayores en corpus educativos.
- Base para ajuste fino experimental: al estar bajo licencia MIT y en safetensors, es un punto de partida de bajo coste para probar tecnicas de SFT o DPO en una unica GPU consumer.
- Pruebas de infraestructura de entrenamiento distribuido: el script usa torchrun, fp16 con GradScaler y `torch.compile`, por lo que sirve como banco de pruebas de pipelines multi-GPU con requisitos minimos.
- Generacion de texto de relleno en demos y prototipos: para entornos de prueba donde se necesita un modelo causal ligero que responda en milisegundos sin depender de APIs externas, aceptando la baja calidad factual.
- Investigacion sobre alucinacion en modelos pequenos: los ejemplos publicados por el autor muestran fabricacion de hechos y repeticiones, utiles como caso de estudio controlado.

## Benchmarks y rendimiento

| Metrica | Paso 250 | Paso 500 | Paso 750 | Paso 5.723 (final) |
|---|---|---|---|---|
| Perdida de entrenamiento | 4,5450 | 3,8561 | 3,6446 | 3,1242 |
| Perdida de validacion | 4,5168 | 3,8319 | 3,6463 | 3,1110 |
| Perplejidad de validacion | 91,55 | 46,15 | 38,33 | 22,44 |
| Bits por byte | 1,473 | 1,250 | 1,189 | 1,015 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. Las unicas metricas reportadas son las de modelado de lenguaje anteriores.

## Requisitos de hardware
- VRAM estimada para inferencia: el modelo tiene 25,2M de parametros, aproximadamente 50 MB en fp16 y unos 100 MB en fp32, mas la cache KV para 1.024 tokens (2 capas KV x 12 capas x 64 dimension x 1.024 x 2 bytes, del orden de unos pocos MB). El repo ocupa 5,1 GB porque incluye checkpoints y el log de entrenamiento, no por el peso del modelo.
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de VRAM libre es suficiente; el autor entreno con 2 x Tesla T4 (16 GB) en Kaggle.
- Cabe en GPU consumer: si, en practicamente cualquier GPU consumer moderna (RTX 3060, RTX 4090, etc.) e incluso en CPU.
- Opciones de despliegue: al ser una arquitectura personalizada (`llama_style_custom`), no se garantiza compatibilidad directa con vLLM, TGI, llama.cpp u Ollama sin adaptar el codigo; el autor indica que se consulte `train.py` para el codigo del modelo. La via directa es PyTorch con `transformers` o carga manual de safetensors.
- Latencia y throughput estimados: no disponible para inferencia; el autor solo reporta ~114.000 tokens/s durante el entrenamiento en 2 x T4.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Pronghorn-25M | 25,2M | 1.024 | MIT | Modelo base experimental, solo ingles, arquitectura custom |
| SmolLM-135M | 135M | 2.048 | Apache 2.0 | Modelo base de Hugging Face, mas grande y con soporte de ecosistema |
| TinyLlama-1.1B | 1,1B | 2.048 | Apache 2.0 | Ordenes de magnitud mayor, con version chat |
| GPT-2 small | 124M | 1.024 | MIT | Referencia clasica de modelo pequeno en ingles |

No se dispone de benchmarks comparativos publicados para Pronghorn-25M, por lo que la comparacion se limita a parametros, contexto y licencia. Pronghorn-25M es aproximadamente 5 veces menor que GPT-2 small y SmolLM-135M, lo que explica su calidad limitada.

## Limitaciones y advertencias
- Modelo base sin ajuste de instrucciones ni de chat: no sigue ordenes de forma fiable.
- Alucinacion alta: los propios ejemplos del autor muestran afirmaciones incorrectas sobre el ciclo del agua y la fotosintesis.
- Tendencia a la repeticion y a la incoherencia en generaciones largas.
- Contexto muy limitado (1.024 tokens), insuficiente para documentos o conversaciones multi-turno extensas.
- Solo ingles; no hay soporte multilingue documentado.
- Arquitectura personalizada (`llama_style_custom`): puede requerir codigo propio para cargar el modelo y no es compatible de serie con servidores de inferencia estandar.
- Licencia MIT: permite uso comercial, pero el modelo no es adecuado para aplicaciones en produccion por su calidad.
- Entrenado con fines de aprendizaje y experimentacion; el autor lo declara explicitamente como no apto para usos importantes.
- Sesgos no evaluados: no hay analisis publicado de sesgos del dataset FineWeb-Edu/Cosmopedia v2.

## Enlaces
- Hugging Face: https://huggingface.co/AlmostNobody/Pronghorn-25M
- Dataset de entrenamiento: https://huggingface.co/datasets/AlmostNobody/FineWeb-Edu-Cosmopedia-v2-1.5B-Tokens-Tokenized-16k-BPE-for-LLM-Pretraining
- FineWeb-Edu (dataset origen): https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu
- Cosmopedia v2 (dataset origen): https://huggingface.co/datasets/HuggingFaceTB/cosmopedia-v2
