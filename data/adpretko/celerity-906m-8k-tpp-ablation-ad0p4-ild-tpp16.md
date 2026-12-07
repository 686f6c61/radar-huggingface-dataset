# adpretko/celerity-906m-8k-tpp-ablation-ad0p4-ild-tpp16

## Resumen

Celerity 906M 8K es un checkpoint de investigación de la familia Celerity, entrenado por Cerebras y convertido a formato Hugging Face por el usuario adpretko. Se trata de un modelo de lenguaje de aproximadamente 906 millones de parámetros con una longitud de contexto máxima de 8192 tokens, diseñado como parte de una ablación sobre la técnica TPP (tokens per parameter) y sobre la programación de attention dropout. El identificador del checkpoint, `ad0.4_ild_tpp16`, indica un endpoint de attention dropout de 0.4 con escalado lineal por capa y un objetivo nominal de 16 tokens por parámetro.

El modelo se entrenó sobre CommonPile, un corpus de datos abiertos, aumentado con un pool TPP de 103 mil millones de tokens globalmente mezclado. El entrenamiento se realizó en 4 sistemas CSX de Cerebras durante 24 588 pasos, cubriendo aproximadamente 14 500 millones de tokens. Emplea embeddings posicionales ALiBi en lugar de posiciones aprendidas o RoPE, lo que facilita la extrapolación a secuencias largas.

Su relevancia es fundamentalmente experimental: al ser un checkpoint de ablación con cero descargas y sin model card orientada a producción, su interés reside en el estudio de la interacción entre dropout de atención, escalado por capas y la relación tokens/parámetro, más que en su uso como modelo listo para despliegue. La licencia no está especificada en la información disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only con embeddings posicionales ALiBi (familia Celerity, Cerebras) |
| Parametros totales | Aproximadamente 906 millones (según nombre del modelo; no confirmado en la model card) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 8192 tokens |
| Tipos de cuantizacion | No disponible (pesos en precisión de entrenamiento; no se documentan variantes GGUF/INT8/INT4) |
| Idiomas soportados | No disponible (entrenado sobre CommonPile, mayoritariamente inglés) |
| Licencia | No disponible |
| Formato de pesos | Pesos PyTorch (`pytorch`, `custom_code`); requiere `trust_remote_code=True` |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Celerity de Cerebras, un transformer decoder-only con embeddings posicionales ALiBi y una programación de dropout de atención dependiente de la capa. En este checkpoint concreto, el endpoint de attention dropout es 0.4 con escalado lineal por capa, lo que significa que las tasas de dropout no son uniformes sino que siguen una progresión lineal entre capas hasta alcanzar 0.4. El dropout se desactiva con `model.eval()`, por lo que no afecta a la inferencia en evaluación. No hay dropout residual, stochastic depth ni LayerDrop.

El entrenamiento utilizó CommonPile aumentado con un pool TPP de 103 mil millones de tokens globalmente mezclado, con posible repetición limitada en la porción de Pressbooks. Se ejecutaron 24 588 pasos con un batch global de 72, una tasa de aprendizaje pico de 0.15, weight decay de 0.00139 y un tau_ema de 0.195, sobre 4 sistemas CSX de Cerebras. El total de tokens de entrenamiento asciende a 14 502 592 512, lo que corresponde a un ratio nominal de 16 tokens por parámetro. El runtime de origen fue cbcore 2.6.0 y la conversión se realizó con el commit `0e3d5d375695293479df9d2a3717f05f71a345b4`. No se documenta en la información disponible el uso de RLHF, DPO ni otras fases de alineación posteriores al preentrenamiento.

## Capacidades

- Generación de texto autoregresiva en inglés (dominio principal del corpus CommonPile).
- Razonamiento y respuesta a instrucciones básicas derivadas del preentrenamiento, sin ajuste fino documentado.
- Procesamiento de secuencias largas de hasta 8192 tokens gracias a ALiBi.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso explícito.
- No se documenta capacidad multilingüe más allá de lo que el corpus de entrenamiento pueda contener.
- No se documenta modo de razonamiento (thinking), visión ni audio.
- Capacidad de servir como checkpoint base para experimentos de ablación e investigación sobre entrenamiento.

## Casos de uso

- Investigación sobre programación de dropout de atención: el checkpoint permite comparar el efecto del endpoint 0.4 con escalado lineal frente a otras configuraciones de la misma familia Celerity, midiendo perplejidad y calidad en validación.
- Estudios de escalado tokens/parámetro: al fijar un ratio nominal de 16 TPP, sirve para analizar la relación entre tokens de entrenamiento y capacidad del modelo en el rango de los 900 millones de parámetros.
- Evaluación de ALiBi en contextos de 8K: útil para experimentos que midan degradación de perplejidad a lo largo de la ventana de 8192 tokens frente a modelos con RoPE.
- Reproducción de experimentos de Cerebras: al documentarse runtime, commit de conversión y parámetros de entrenamiento, permite reproducir o auditar el pipeline de entrenamiento y conversión.
- Base para ajuste fino supervisado: al ser un modelo de ~906M con contexto de 8K, puede servir como punto de partida para SFT en tareas específicas en entornos con recursos limitados.
- Generación de texto de dominio general en inglés para prototipos internos, siempre que se asuma la ausencia de alineación y de evaluación de seguridad.
- Benchmarking de infraestructura de inferencia: su tamaño permite probar despliegues en una sola GPU consumer o en vLLM/llama.cpp para medir throughput y latencia en contextos largos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16/BF16: aproximadamente 1.8 GB de pesos más overhead de activaciones y caché KV; en la práctica, alrededor de 2-3 GB para secuencias cortas y más para contextos de 8K.
- VRAM estimada en cuantización INT8: alrededor de 1 GB de pesos; en INT4, alrededor de 0.5 GB (no se distribuyen variantes cuantizadas oficiales).
- GPU recomendadas: cualquier GPU con al menos 4-8 GB de VRAM para FP16 en contextos moderados; A100/H100 no son necesarias para este tamaño, aunque aceleran el throughput.
- Cabe en GPU consumer: sí, en tarjetas como RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4090 24 GB, e incluso en GPUs de 8 GB con cuantización.
- Opciones de despliegue: PyTorch nativo con `trust_remote_code=True` (requerido por el código custom); vLLM, llama.cpp u Ollama no están confirmados para esta arquitectura custom y requerirían conversión previa.
- Latencia y throughput estimados: no disponibles; dependen del backend y de la longitud de contexto.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Celerity 906M 8K (este) | ~906M | 8192 | No disponible | Hugging Face (0 descargas) | Checkpoint de ablación, requiere `trust_remote_code` |
| Cerebras Celerity (checkpoints públicos) | ~900M (familia) | Variable | No disponible | Hugging Face | Misma arquitectura base; comparación directa de ablaciones |
| Modelos decoder-only ~1B (p. ej. TinyLlama, Qwen2.5-0.5B) | 0.5-1.1B | 2K-32K | Apache 2.0 / otras | Amplia | Modelos alineados y con benchmarks publicados; no comparables en ablación pero sí en tamaño |

La comparación cuantitativa de rendimiento no está disponible porque este checkpoint no publica benchmarks. Frente a modelos de tamaño similar con licencia permisiva y benchmarks públicos, la diferencia principal es que este es un artefacto de investigación sin alineación ni evaluación de seguridad documentada.

## Limitaciones y advertencias

- No se especifica licencia: no se puede asumir uso comercial permitido; debe contactarse con el autor o con Cerebras antes de cualquier uso en producción.
- Es un checkpoint de ablación, no un modelo alineado: no ha pasado por RLHF/DPO documentado, por lo que puede generar contenido sesgado, tóxico o incorrecto.
- Riesgo de alucinación elevado al ser un modelo de preentrenamiento sin ajuste a instrucciones.
- Idiomas: el corpus CommonPile es mayoritariamente inglés; el rendimiento en castellano u otros idiomas no está evaluado y probablemente sea limitado.
- Requiere `trust_remote_code=True`, lo que implica ejecutar código del repositorio; debe auditarse antes de cargarlo en entornos sensibles.
- El dropout de atención con endpoint 0.4 es una configuración experimental; su efecto en la calidad final no está cuantificado en la información disponible.
- Sin benchmarks publicados: no hay evidencia de rendimiento frente a alternativas, lo que desaconseja su uso en producción sin evaluación propia.
- Cero descargas y cero likes: no hay validación comunitaria ni reportes de uso.
- La repetición limitada de datos en la porción de Pressbooks puede introducir sesgos de memorización en ese subconjunto.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/adpretko/celerity-906m-8k-tpp-ablation-ad0p4-ild-tpp16
- Cerebras (organización): https://huggingface.co/cerebras
- CommonPile (dataset): no disponible enlace directo en la información proporcionada
- Repositorio cbcore: no disponible enlace directo en la información proporcionada
