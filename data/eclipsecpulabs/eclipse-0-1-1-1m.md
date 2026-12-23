# EclipseCPULabs/Eclipse-0.1-1.1M

## Resumen

Eclipse-0.1-1.1M es un modelo de lenguaje de tipo decoder-only Transformer de 1,13 millones de parámetros, desarrollado por EclipseCPULabs (en la model card el autor se identifica como "useruser2"). Se trata de un experimento de entrenamiento de un SLM (small language model) extremadamente reducido, entrenado íntegramente en CPU en unos 10 minutos sobre el dataset HuggingFaceTB/cosmopedia-100k. Es relevante como caso de estudio de los límites prácticos del preentrenamiento a escala mínima y como ejemplo reproducible de un pipeline completo (tokenizer BPE, arquitectura, entrenamiento y publicación) ejecutable sin GPU.

El modelo emplea una arquitectura Transformer causal con 3 capas, dimensión oculta de 128, 4 cabezas de atención y una longitud máxima de contexto de 128 tokens. El vocabulario es de 4.096 tokens con tokenizador Byte-Level BPE y los pesos están en FP32. Con ese presupuesto de parámetros y de contexto, el modelo no produce texto coherente: el propio autor lo describe como "very dumb" y advierte que no se recomienda para conocimiento. Su valor es, por tanto, didáctico y experimental, no de producción.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Decoder-only Transformer (causal multi-head self-attention) |
| Parámetros totales | 1,13 M (1.130.000 aproximadamente) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | 128 tokens (`max_position_embeddings`) |
| Tipos de cuantización | no disponible (pesos publicados en FP32) |
| Idiomas soportados | no disponible (entrenado sobre cosmopedia-100k, mayoritariamente inglés) |
| Licencia | Apache 2.0 |
| Formato de pesos | PyTorch `best_model.pt` (state_dict), más `config.json` y `tokenizer.json` |

Parámetros adicionales de arquitectura:

| Parámetro | Valor |
|---|---|
| `vocab_size` | 4.096 |
| `hidden_size` | 128 |
| `intermediate_size` | 512 |
| `num_hidden_layers` | 3 |
| `num_attention_heads` | 4 |
| `head_dim` | 32 |
| `hidden_act` | GELU |
| `dropout` | 0,1 |
| Normalización | Pre-LayerNorm |
| Embeddings posicionales | absolutos aprendidos |
| Weight tying | sí |
| Tokenizador | Byte-Level BPE |
| Precisión | FP32 |

## Arquitectura y entrenamiento

La arquitectura es un Transformer decoder-only estándar: atención causal multi-cabeza con 4 cabezas de 32 dimensiones, 3 capas, MLP con activación GELU y dimensión intermedia 512, normalización Pre-LayerNorm y embeddings posicionales absolutos aprendidos. Se aplica weight tying entre la embedding de entrada y la proyección de salida, lo que reduce el número de parámetros. El contexto máximo es de 128 tokens y el vocabulario de 4.096 tokens con tokenizador Byte-Level BPE.

El entrenamiento se realizó sobre el dataset HuggingFaceTB/cosmopedia-100k, ejecutado únicamente en CPU en aproximadamente 10 minutos según la model card. No se documentan el número de tokens procesados, la composición del dataset, la receta de optimización ni si hubo fases de ajuste (SFT, RLHF o DPO). Tampoco se describe ninguna innovación técnica en inferencia (decodificación especulativa, atención lineal, etc.). El autor indica que continuará iterando y apunta a una versión posterior, Eclipse-0.2-1.1M.

## Capacidades

- Generación de texto autoregresiva con decodificación por muestreo (temperatura y top-k configurables en el código de inferencia).
- Capacidad de continuación de prompts cortos, limitada a un máximo de 128 tokens de contexto.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- Capacidades multilingües: no disponibles; el entrenamiento con cosmopedia-100k es mayoritariamente en inglés.
- No se documentan capacidades de visión, audio, modo thinking ni etiquetas think.
- El propio autor advierte que el modelo no genera frases coherentes, por lo que las capacidades generativas reales son marginales.

## Casos de uso

- Docencia y divulgación sobre LLM: sirve para explicar de forma práctica las componentes de un Transformer (tokenizador BPE, embeddings, atención causal, weight tying) con un modelo que se entrena en minutos en CPU y cuyos pesos se inspeccionan fácilmente.
- Reproducción de pipelines de entrenamiento: permite validar de extremo a extremo un flujo de datos, tokenización, entrenamiento y publicación en Hugging Face sin requerir GPU.
- Pruebas de infraestructura de inferencia: útil como modelo de juguete para verificar scripts de carga de pesos (`torch.load`), tokenización y generación antes de pasar a modelos mayores.
- Validación de tokenizadores propios: el tokenizador Byte-Level BPE de 4.096 tokens y el `tokenizer.json` publicado permiten probar integraciones con la librería `tokenizers`.
- Experimentos de scaling laws a escala mínima: comparar curvas de pérdida y calidad con variaciones de tamaño (por ejemplo, la versión 0.2) para ilustrar el efecto del número de parámetros y de tokens de entrenamiento.
- Benchmark educativo de evaluación: el propio autor reporta resultados en ARC-Easy, lo que permite mostrar a estudiantes cómo se mide un modelo con `lm-evaluation-harness` y por qué las métricas cercanas al azar indican falta de capacidad.

## Benchmarks y rendimiento

Resultados publicados en la model card:

| Tarea | Métrica | Valor |
|---|---|---|
| arc_easy | acc | 0,2538 |
| arc_easy | acc_norm | 0,2723 |

No se han publicado resultados de benchmarks adicionales en la información disponible. Los valores de ARC-Easy están próximos al nivel de azar para una tarea de opción múltiple de cuatro opciones (0,25), lo que es consistente con la advertencia del autor sobre la falta de coherencia del modelo.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 10 MB en FP32 para los pesos (1,13 M de parámetros a 4 bytes), más el overhead del runtime de PyTorch; cabe holgadamente en cualquier GPU consumer y en CPU.
- GPU recomendadas: no se requiere GPU; el modelo está diseñado para ejecutarse en CPU. Cualquier GPU consumer (por ejemplo, RTX 3060 o superior) es sobrada.
- Cabe en GPU consumer: sí, en cualquier GPU con más de 1 GB de VRAM, e incluso en CPU sin aceleración.
- Opciones de despliegue: el código de la model card usa PyTorch y la librería `tokenizers` con carga manual del `state_dict` (`best_model.pt`). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, y el formato de pesos no es GGUF ni safetensors.
- Latencia y throughput estimados: no disponibles; por el tamaño (1,13 M de parámetros) y el contexto de 128 tokens, la inferencia en CPU es del orden de milisegundos por token, aunque no hay mediciones publicadas.

## Comparativa con modelos similares

No se han publicado comparativas con otros modelos en la información disponible. Como referencia cualitativa de la categoría de SLM de escala mínima, se puede situar frente a modelos como GPT-2 pequeño (124 M de parámetros), SmolLM-135M o TinyStories-1M, todos ellos con presupuestos de parámetros y datos muy superiores; sin embargo, no hay datos de benchmark del modelo en la información proporcionada que permitan una comparación numérica rigurosa.

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Eclipse-0.1-1.1M | 1,13 M | 128 | Apache 2.0 | Hugging Face (EclipseCPULabs) |
| Alternativas de la categoría | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El autor indica explícitamente que el modelo no puede generar frases coherentes y que no se recomienda para conocimiento. Los ejemplos de la model card muestran salidas con palabras inventadas y gramática rota.
- Riesgo de alucinación: máximo, dado que el modelo no tiene capacidad de almacenar ni recuperar conocimiento fiable; cualquier salida debe tratarse como texto aleatorio.
- Contexto muy limitado: 128 tokens, insuficiente para tareas de diálogo multi-turno o documentos.
- Idiomas: no se documenta soporte multilingüe; el entrenamiento con cosmopedia-100k es mayoritariamente en inglés.
- Licencia: Apache 2.0, permisiva para uso comercial, pero el modelo no es apto para producción por su calidad.
- Formato de pesos: `best_model.pt` (state_dict de PyTorch) y no safetensors ni GGUF, lo que requiere código de carga manual y limita la compatibilidad con servidores de inferencia estándar.
- No se documentan sesgos específicos, pero al estar entrenado con un subconjunto pequeño de cosmopedia-100k, puede reflejar los sesgos del dataset de origen.
- El repositorio tiene un tamaño de 0,0 GB y muy pocas descargas (47) y likes (1), lo que indica un proyecto experimental sin validación comunitaria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/EclipseCPULabs/Eclipse-0.1-1.1M
- Dataset de entrenamiento: https://huggingface.co/datasets/HuggingFaceTB/cosmopedia-100k
- Versión posterior mencionada en la model card: Useruser2statsaltalt/Eclipse-0.2-1.1M (referencia en la model card; no se ha verificado el enlace)
