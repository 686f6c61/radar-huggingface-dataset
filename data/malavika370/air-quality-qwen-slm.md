# Malavika370/air-quality-qwen-slm

## Resumen

Air Quality Small Language Model (SLM) es un modelo de lenguaje de tipo decoder-only desarrollado por Malavika370 como proyecto de investigación académica. El modelo se presenta como una arquitectura inspirada en Qwen3, pero con pesos inicializados aleatoriamente: únicamente el tokenizer de Qwen2.5-0.5B es preentrenado. Su propósito es la predicción de series temporales de calidad del aire mediante generación de texto, concretamente la conversión de mediciones históricas de una estación de monitorización italiana en secuencias textuales.

El modelo es extremadamente pequeño: 20.200.960 parámetros totales, dimensión oculta de 128, 4 capas transformer, 4 cabezas de atención y una longitud de contexto de solo 256 tokens. Incorpora componentes estándar en modelos modernos como RoPE, RMSNorm, normalización QK, Grouped Query Attention (con 2 KV heads), SwiGLU, atención causal y embeddings atados.

Es relevante únicamente como artefacto de investigación educativa sobre entrenamiento de SLMs y tokenización de series temporales. No es un modelo de propósito general: sus propios resultados muestran colapso en la predicción numérica y un rendimiento inferior al baseline de persistencia. No debe confundirse con un modelo de lenguaje funcional para tareas de NLP.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (inspirada en Qwen3) con RoPE, RMSNorm, QK norm, GQA, SwiGLU, atención causal, embeddings atados |
| Parametros totales | 20.200.960 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 256 tokens |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en (inglés) |
| Licencia | MIT |
| Formato de pesos | model_state_dict.pt (PyTorch), config.json, tokenizer.json, chat_template.jinja |
| Dimension oculta | 128 |
| Capas transformer | 4 |
| Cabezas de atencion | 4 |
| KV heads | 2 |
| Dimension de cabeza | 32 |
| Dimension feed-forward | 384 |
| Tamano de vocabulario | 151665 |
| Tamano del repo | 0.3 GB |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only de 4 capas con dimensión oculta 128 y feed-forward de 384. Usa Grouped Query Attention con 4 cabezas de consulta y 2 KV heads, RoPE para codificación posicional, RMSNorm junto con normalización QK, activación SwiGLU y embeddings atados entre entrada y salida. El tokenizer es el de Qwen2.5-0.5B (vocabulario de 151.665 tokens), pero los pesos del modelo se inicializaron aleatoriamente; solo el tokenizer está preentrenado.

El entrenamiento se realizó en PyTorch con optimizador AdamW, learning rate con warmup y decaimiento coseno, weight decay de 0.01 y gradient clipping de 1.0, durante 1000 pasos. El mejor checkpoint fue el paso 980, seleccionado por validation loss. Los datos provienen del dataset Air Quality Time-Series (mediciones históricas de una estación italiana), con ordenación cronológica, tratamiento de valores faltantes, eliminación de la variable NMHC(GT), imputación por mediana calculada solo sobre el conjunto de entrenamiento, StandardScaler ajustado únicamente con datos de train, conversión a texto, tokenización y caché binaria de tokens. No se reporta uso de RLHF, DPO ni ajuste por instrucciones.

## Capacidades

- Generación de texto autoregresiva limitada a la continuación de secuencias numéricas de series temporales de calidad del aire.
- Predicción de valores futuros de contaminantes a partir de contexto textualizado (con resultados pobres, ver benchmarks).
- No dispone de capacidad demostrada de razonamiento, código, matemáticas avanzadas ni visión.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- Multilingüe: no; solo inglés según la model card.
- No se documenta modo thinking, visión ni audio.
- Incluye chat_template.jinja, pero no hay evidencia de que el modelo haya sido ajustado para seguir instrucciones conversacionales.

## Casos de uso

- Investigación educativa sobre entrenamiento de SLMs: sirve como ejemplo reproducible de pipeline completo (tokenización, entrenamiento, evaluación) para estudiantes que quieran entender el ciclo de vida de un modelo decoder-only.
- Estudio de tokenización de series temporales: el modelo permite analizar cómo la conversión de mediciones numéricas a texto afecta al aprendizaje, comparando experimentos con valores crudos y estandarizados.
- Reproducción de experimentos académicos: dado que el repo incluye model.py, config.py y model_state_dict.pt, se puede reproducir el entrenamiento y comparar con los resultados reportados (validation loss 1.2952 en el mejor checkpoint).
- Análisis de colapso en predicción numérica: el fallo documentado (generación de un número reducido de predicciones distintas) es un caso de estudio útil sobre modos degenerados en modelos pequeños.
- Benchmark de baselines de forecasting: permite comparar arquitecturas ligeras frente al baseline de persistencia en series de calidad del aire.
- Prototipado de infraestructura de despliegue: por su tamaño (20M parámetros, 0.3 GB), es útil para probar pipelines de inferencia en entornos con recursos mínimos antes de escalar a modelos mayores.

## Benchmarks y rendimiento

Métricas de forecasting sobre las primeras 100 observaciones secuenciales del conjunto de test:

| Experimento | Validation loss | MAE | RMSE |
|---|---:|---:|---:|
| Valores crudos | 1.0790 | 13.8900 | 33.5921 |
| Valores estandarizados | 1.2952 | 1.4741 | 1.8105 |
| Baseline de persistencia | N/A | 0.7020 | 1.0974 |

El experimento con valores estandarizados mejora al de valores crudos, pero el baseline de persistencia supera a ambos en MAE y RMSE. El autor reporta además colapso en la predicción: el modelo genera solo un número reducido de predicciones numéricas distintas. No se han publicado resultados en benchmarks estándar de NLP (MMLU, HumanEval, GSM8K, etc.).

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32 (20,2M parámetros ≈ 81 MB de pesos), más overhead del runtime; cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de VRAM; una RTX 4090 o A100 está sobredimensionada para este modelo.
- Cabe en GPU consumer: sí, en cualquier modelo con 2 GB o más (GTX 1050, RTX 3050, etc.), e incluso en CPU.
- Opciones de despliegue: al no publicarse pesos en formato GGUF ni safetensors estándar, el despliegue requiere cargar model_state_dict.pt con el model.py y config.py incluidos; no hay integración directa documentada con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles; por el tamaño y contexto de 256 tokens, la latencia esperada es muy baja, pero no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---:|---:|---|---|---|
| Air Quality SLM (Malavika370) | 20,2M | 256 | MIT | Hugging Face | Pesos aleatorios inicializados, solo tokenizer preentrenado; forecasting débil |
| Qwen2.5-0.5B | 0,5B | 32K (aprox.) | Apache 2.0 | Hugging Face | Modelo preentrenado real, uso general; su tokenizer es el usado por este SLM |
| Modelos de forecasting clásicos (p. ej. ARIMA, persistencia) | N/A | N/A | N/A | Librerías estándar | El baseline de persistencia supera a este SLM en MAE y RMSE |

No se dispone de comparaciones con otros SLMs académicos de forecasting de calidad del aire en la información proporcionada.

## Limitaciones y advertencias

- Dataset histórico pequeño: una única estación italiana, lo que limita la generalización.
- Colapso en la predicción numérica: el modelo genera solo un número reducido de valores distintos, lo que indica un modo degenerado de generación.
- Rendimiento inferior al baseline de persistencia en MAE (1,4741 frente a 0,7020) y RMSE (1,8105 frente a 1,0974).
- Pesos inicializados aleatoriamente: el modelo no ha sido preentrenado en texto general, por lo que no tiene capacidades de NLP útiles más allá de la tarea específica.
- Contexto muy corto (256 tokens), insuficiente para la mayoría de aplicaciones prácticas.
- Solo inglés según la model card; no se documenta soporte multilingüe.
- No apto para avisos ambientales en tiempo real, según el propio autor.
- Licencia MIT permite uso comercial, pero el modelo no es funcional para producción en su estado actual.
- No se documentan sesgos específicos, aunque al entrenarse con datos de una sola estación, cualquier uso fuera de ese dominio carece de validez.
- No hay pesos en formatos estándar de despliegue (GGUF, safetensors); requiere código propio para cargar el state dict.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Malavika370/air-quality-qwen-slm
- Dataset de series temporales: https://huggingface.co/datasets/Malavika370/air-quality-time-series
- Tokenizer Qwen2.5-0.5B: https://huggingface.co/Qwen/Qwen2.5-0.5B
- UCI Machine Learning Repository, Air Quality Dataset: https://archive.ics.uci.edu/ml/datasets/Air+Quality
- Documentación de PyTorch: https://pytorch.org/docs/
- Documentación de Hugging Face: https://huggingface.co/docs
