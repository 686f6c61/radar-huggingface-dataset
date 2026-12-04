# adpretko/celerity-504m-8k-tpp-ablation-ad0p8-ild-tpp8

## Resumen

Celerity 504M 8K es un checkpoint de investigación de la familia Celerity, entrenado por Cerebras y convertido al formato de Hugging Face por el usuario adpretko. Se trata de un transformer decoder-only de aproximadamente 504 millones de parámetros con una longitud máxima de secuencia de 8192 tokens, pensado como parte de un experimento de ablación sobre tasas de dropout en la atención. El identificador del checkpoint (`ad0.8_ild_tpp8`) indica una tasa de attention dropout de 0,8 como extremo de una programación lineal por capas, junto con un objetivo de 8 tokens por parámetro.

El modelo emplea embeddings posicionales ALiBi en lugar de posiciones aprendidas o rotatorias, y fue entrenado sobre CommonPile, un corpus de datos abiertos, complementado con un pool de tokens TPP de 103 mil millones de tokens barajado globalmente. El entrenamiento se realizó en dos sistemas CSX de Cerebras durante 10 234 pasos, procesando un total de 4 024 172 544 tokens con un batch global de 48.

Su relevancia es fundamentalmente metodológica: no es un modelo destinado a producción, sino un artefacto de investigación que permite estudiar el efecto de tasas de dropout elevadas en la atención sobre el comportamiento de un transformer de tamaño medio. La model card es explícita sobre su procedencia experimental y no documenta capacidades, benchmarks ni licencia.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Celerity) |
| Parámetros totales | ~504 M (según nombre del checkpoint) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | 8192 tokens |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | PyTorch (repo de 1.0 GB), requiere `trust_remote_code=True` |

Otros datos técnicos documentados: posición mediante ALiBi, residual dropout 0.0, stochastic depth 0.0, LayerDrop 0.0, weight decay 0.0023610103596236826, tau_ema 0.27590872584969106, peak learning rate 0.15, runtime cbcore 2.6.0.

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only con embeddings posicionales ALiBi, lo que le permite extrapolar posiciones más allá de la ventana de entrenamiento de forma relativa a la distancia. La innovación central del checkpoint no está en la arquitectura sino en el régimen de regularización: la tasa de attention dropout de 0,8 es el extremo de una programación lineal dependiente de la capa, no una probabilidad uniforme. Es decir, distintas capas reciben tasas de dropout distintas siguiendo una rampa lineal hasta 0,8. El dropout se desactiva en evaluación con `model.eval()`.

El entrenamiento consumió 4 024 172 544 tokens en 10 234 pasos con batch global de 48, sobre dos sistemas CSX de Cerebras. El dataset es CommonPile, aumentado con un pool TPP de 103 mil millones de tokens barajado globalmente, con posible repetición limitada para Pressbooks. El objetivo nominal es de 8 tokens por parámetro, lo que sitúa el cómputo en el rango de los modelos "compute-optimal" de Chinchilla para este tamaño. No se documenta RLHF, DPO ni fases de alineación posteriores al preentrenamiento.

## Capacidades

- Generación de texto autoregresiva con contexto de hasta 8192 tokens.
- Modelado de lenguaje base; no se documenta ajuste por instrucciones.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no documentadas; el corpus CommonPile es predominantemente inglés.
- Capacidades especiales (visión, audio, thinking mode): no disponibles.
- Al ser un checkpoint de ablación, su función principal es servir de base para estudios comparativos de regularización.

## Casos de uso

- Investigación sobre regularización en atención: comparar este checkpoint (dropout 0,8) con variantes de menor tasa para medir el impacto en pérdida de validación y estabilidad del entrenamiento.
- Estudios de extrapolación posicional con ALiBi: evaluar el comportamiento del modelo en secuencias cercanas a 8192 tokens y más allá, dado que ALiBi está diseñado para generalizar en longitud.
- Reproducibilidad de experimentos Cerebras: el checkpoint incluye metadatos completos (pasos, tokens, hiperparámetros) que permiten replicar curvas de entrenamiento en hardware CSX.
- Baseline para fine-tuning ligero: al ser un modelo de 504 M, cabe en una sola GPU consumer y sirve como punto de partida para tareas downstream de clasificación o generación acotada.
- Análisis de eficiencia tokens/parámetro: el objetivo TPP=8 permite estudiar la relación entre cómputo y calidad en modelos de escala media.
- Docencia y divulgación: modelo pequeño con hiperparámetros documentados, útil para ilustrar cómo se registra la procedencia de un entrenamiento y cómo se convierte un checkpoint entre formatos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: ~2 GB para 504 M de parámetros; en fp16/bf16: ~1 GB; en int8: ~0,5 GB.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para fp16 con contexto largo; RTX 3060, RTX 4090, A100 o H100 son suficientes.
- Cabe holgadamente en GPU consumer (RTX 3060 en adelante), incluso con contexto de 8192 tokens.
- Opciones de despliegue: PyTorch nativo con `trust_remote_code=True`; la conversión a GGUF para llama.cpp u Ollama no está documentada y requeriría trabajo adicional por el código personalizado.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Celerity 504M 8K (este) | ~504 M | 8192 | no disponible | Hugging Face, código custom |
| GPT-2 medium | 355 M | 1024 | MIT | Amplia, ecosistema maduro |
| Pythia 410M | 410 M | 2048 | Apache 2.0 | Amplia, con checkpoints intermedios |
| OPT-350M | 350 M | 2048 | OPT-175B license | Amplia |

La comparación es aproximada: los tres alternativos son modelos de propósito general con licencias claras y ecosistema establecido, mientras que este checkpoint es un artefacto de ablación sin licencia documentada ni benchmarks publicados. En contexto, supera a los tres (8192 frente a 1024-2048), pero esa ventaja no está validada con evaluaciones.

## Limitaciones y advertencias

- Licencia no disponible: no se puede asumir uso comercial sin consultar al autor.
- Sin benchmarks publicados: no hay evidencia de calidad en tareas estándar.
- Es un checkpoint de ablación, no un modelo afinado para instrucciones; el comportamiento en diálogo o seguimiento de instrucciones no está garantizado.
- El attention dropout elevado (hasta 0,8 en algunas capas) puede degradar la calidad respecto a configuraciones estándar; su propósito es experimental.
- Idiomas no documentados; el corpus base (CommonPile) es mayoritariamente inglés.
- Riesgo de alucinación inherente a cualquier modelo de lenguaje base sin alineación.
- Requiere `trust_remote_code=True`, lo que implica ejecutar código del repositorio; revisar antes de usar en entornos sensibles.
- El repo pesa 1.0 GB para 504 M de parámetros, lo que sugiere pesos posiblemente en fp32; verificar antes de desplegar.

## Enlaces

- Hugging Face: https://huggingface.co/adpretko/celerity-504m-8k-tpp-ablation-ad0p8-ild-tpp8
- Cerebras (familia Celerity): no disponible en la información proporcionada
- CommonPile: no disponible en la información proporcionada
- Paper o blog del experimento: no disponible en la información proporcionada
