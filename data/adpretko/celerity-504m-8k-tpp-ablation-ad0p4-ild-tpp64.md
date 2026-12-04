# adpretko/celerity-504m-8k-tpp-ablation-ad0p4-ild-tpp64

## Resumen

Celerity 504M 8K es un checkpoint de investigación del modelo Celerity, entrenado por Cerebras y publicado en Hugging Face por el usuario adpretko. Se trata de un experimento de ablación centrado en el esquema de atención dropout dependiente de la capa (TPP, con endpoint ad0.4 e interpolación lineal), no de un modelo pensado para uso en producción. El checkpoint concreto corresponde a la ejecución `ad0.4_ild_tpp64` y se distribuye convertido al formato de Hugging Face desde un checkpoint nativo de Cerebras (`checkpoint_36389.mdl`).

El modelo tiene aproximadamente 504 millones de parámetros y una longitud máxima de secuencia de 8192 tokens, con embeddings posicionales de tipo ALiBi. Se entrenó sobre 32 194 658 304 tokens (unos 32,2 mil millones), lo que equivale a 64 tokens por parámetro nominal, usando el dataset CommonPile aumentado con un pool TPP de 103 mil millones de tokens con barajado global. El entrenamiento se realizó sobre 2 sistemas CSX con un batch global de 108 y una tasa de aprendizaje pico de 0,15.

Su relevancia es fundamentalmente metodológica: permite estudiar el efecto de distintas tasas de attention dropout por capa sobre el entrenamiento y la calidad final del modelo. No hay información publicada sobre benchmarks, licencia ni idiomas soportados, y el repositorio no registra descargas ni valoraciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con embeddings posicionales ALiBi (implementación custom `celerity`) |
| Parametros totales | ~504M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 8192 tokens |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | pesos PyTorch (repo de 1,0 GB), requiere `trust_remote_code=True` |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only de ~504M de parámetros con embeddings posicionales ALiBi en lugar de posiciones aprendidas o RoPE, lo que le permite manejar secuencias de hasta 8192 tokens. La innovación principal del checkpoint es el esquema de attention dropout dependiente de la capa: el valor 0,4 es el extremo de una programación lineal de dropout por capa, no una probabilidad uniforme. El dropout se desactiva con `model.eval()` durante la evaluación ordinaria. No se aplican residual dropout, stochastic depth ni LayerDrop (todos a 0,0).

El entrenamiento se realizó sobre 32,2 mil millones de tokens del dataset CommonPile aumentado con un pool TPP de 103 mil millones de tokens con barajado global, con posible repetición limitada en Pressbooks. Se usaron 2 sistemas CSX, batch global de 108, learning rate pico de 0,15, weight decay de 0,001878 y tau_ema de 0,0975, durante 36 389 pasos. El runtime de origen es cbcore 2.6.0. No se documenta el uso de RLHF, DPO ni fases de alineación posteriores al preentrenamiento.

## Capacidades

- Generación de texto autoregresiva propia de un modelo de lenguaje preentrenado.
- Razonamiento y conocimiento general limitados por su escala (504M) y por tratarse de un checkpoint de ablación.
- Capacidad de modelado de contexto largo hasta 8192 tokens gracias a ALiBi.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- Capacidades multilingües: no disponibles (no se especifican idiomas).
- No se documentan modos especiales (thinking, visión, audio).

## Casos de uso

- Investigación sobre attention dropout: el modelo sirve para reproducir y comparar el efecto del endpoint ad0.4 con interpolación lineal frente a otras configuraciones de la misma familia de ablaciones.
- Estudio de escalado tokens/parámetro: al estar entrenado con 64 tokens por parámetro, permite analizar la relación entre presupuesto de cómputo y calidad en modelos de ~500M.
- Experimentos con ALiBi y contexto largo: útil para evaluar degradación de la atención en secuencias cercanas a 8192 tokens en un modelo pequeño.
- Baseline de preentrenamiento: punto de partida para fine-tuning en tareas downstream de investigación (clasificación, generación condicionada) cuando se disponga de licencia.
- Reproducibilidad de infraestructura Cerebras: el checkpoint documenta runtime, commit del conversor y parámetros exactos, lo que facilita replicar pipelines de conversión y entrenamiento.
- Comparación de datasets: al usar CommonPile con un pool TPP barajado, permite estudiar el impacto de la composición y repetición de datos en modelos de escala media.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada en fp16: en torno a 1 GB para los pesos (~504M parámetros), más memoria para activaciones y caché KV.
- VRAM estimada en fp32: aproximadamente 2 GB para los pesos.
- Caché KV a 8192 tokens: varios cientos de MB adicionales según configuración de cabezas y capas (no disponible el detalle exacto).
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060 12 GB, RTX 4090) es suficiente para inferencia en fp16; A100/H100 solo necesarias para entrenamiento o evaluación a gran escala.
- Cabe holgadamente en GPU consumer.
- Opciones de despliegue: requiere `trust_remote_code=True` con la implementación `celerity`; no se documenta soporte en vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Celerity 504M 8K (este) | ~504M | 8192 | no disponible | Hugging Face, código custom |
| Pythia 410M | 410M | 2048 | Apache 2.0 | Hugging Face, transformers estándar |
| GPT-2 medium | 355M | 1024 | MIT | Hugging Face, transformers estándar |
| OPT-350M | 350M | 2048 | OPT-175B license | Hugging Face, transformers estándar |

Frente a estas alternativas, Celerity 504M ofrece mayor contexto (8192 frente a 1024-2048) y un esquema de dropout experimental, pero carece de licencia declarada, benchmarks publicados y soporte en ecosistemas estándar, lo que limita su uso fuera de investigación.

## Limitaciones y advertencias

- Modelo de ablación: no está diseñado ni validado para uso en producción.
- Sin licencia declarada: no se puede asumir permiso para uso comercial.
- Sin benchmarks publicados: no hay evidencia cuantitativa de calidad frente a alternativas.
- Riesgo elevado de alucinación y errores factuales por escala pequeña y ausencia de alineación (RLHF/DPO no documentados).
- Idiomas soportados no especificados; el comportamiento multilingüe es incierto.
- Requiere `trust_remote_code=True`, lo que implica ejecutar código del autor; revisar antes de cargar.
- Posible repetición limitada de datos en Pressbooks durante el entrenamiento, lo que puede afectar a la distribución efectiva del dataset.
- Sin soporte documentado en frameworks de inferencia estándar (vLLM, llama.cpp, TGI), lo que complica el despliegue.
- Cero descargas y cero valoraciones: sin validación por parte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/adpretko/celerity-504m-8k-tpp-ablation-ad0p4-ild-tpp64
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la información disponible.
