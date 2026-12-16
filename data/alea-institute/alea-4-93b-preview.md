# alea-institute/alea-4.93b-preview

## Resumen

ALEA 4.93B preview es un modelo de lenguaje denso de tipo base desarrollado por alea-institute, derivado de su modelo previo ALEA 2.5B preview. La innovación principal es una expansión de profundidad sobre la arquitectura OLMo2: cada uno de los 64 bloques transformer originales se duplica inmediatamente después de sí mismo, dando como resultado 128 bloques y 4.933.289.472 parámetros totales.

El entrenamiento arranca desde el primer token del curriculum foundations de ALEA mix v1.1 SW32K, con una ventana de contexto de 4.096 tokens y un batch global de 1.048.576 posiciones. Los pesos base se inicializan desde el run nativo de ALEA 2.5B en el step 16.768, y el nuevo run reproduce el prefijo de fase 0 de 5.214B tokens desde el token cero.

Se trata de una preview de investigación en fase temprana: el propio autor indica que el comportamiento de entrenamiento y las comparativas de benchmarks están pendientes. Los checkpoints publicados están pensados para cargarse con Transformers estándar y se organizan en ramas por step (`step-1000`, `step-2000`, etc.) más una rama separada para la actualización final.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso OLMo2 con expansión de profundidad (duplicación de bloques) |
| Parametros totales | 4.933.289.472 (4,93B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 4.096 tokens |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Inglés (en) |
| Licencia | No disponible |
| Formato de pesos | No disponible (compatible con Transformers estándar) |

## Arquitectura y entrenamiento

El modelo parte de la arquitectura OLMo2 y aplica una técnica de expansión de profundidad: los 64 bloques transformer del modelo base ALEA 2.5B se repiten consecutivamente, produciendo 128 bloques. Esta duplicación eleva el recuento de parámetros hasta 4.933.289.472. Los pesos se inicializan desde el run nativo de ALEA 2.5B en el step 16.768, y el entrenamiento continuado reproduce el prefijo de fase 0 de 5.214B tokens del curriculum ALEA mix v1.1 SW32K desde el token cero.

El run utiliza una longitud de contexto de 4.096 tokens y un batch global de 1.048.576 posiciones. Los step counts del repositorio se refieren a actualizaciones del modelo expandido (no del modelo original). El dataset de entrenamiento es `alea-institute/alea-mix-v1.1-sw32k`. No se dispone de información sobre composición detallada del dataset, uso de RLHF/DPO ni otras innovaciones técnicas más allá de la expansión de profundidad.

## Capacidades

- Generación de texto en inglés como modelo base (no instruido ni ajustado con RLHF).
- Razonamiento y continuación de texto derivados del preentrenamiento, sin garantías de comportamiento alineado.
- Capacidad de servir como punto de partida para fine-tuning posterior (continual pretraining).
- Soporte de tool calling: no disponible (modelo base sin ajuste instructivo).
- Soporte de agentes y razonamiento multi-step: no disponible de forma nativa.
- Capacidades multilingües: limitadas al inglés según la metadata del modelo.
- Capacidades especiales (thinking mode, visión, audio): no disponibles.

## Casos de uso

- Investigación en expansión de profundidad: el modelo sirve como caso de estudio para evaluar cómo la duplicación de bloques transformer afecta al rendimiento frente al modelo original de 2.5B, con checkpoints intermedios por step que permiten analizar la dinámica de entrenamiento.
- Continual pretraining experimental: investigadores pueden reanudar el entrenamiento desde los checkpoints publicados (`step-1000`, `step-2000`, etc.) para estudiar curvas de pérdida y estabilidad en modelos expandidos en profundidad.
- Base para fine-tuning específico de dominio: al ser un modelo base en inglés, puede adaptarse con SFT a tareas concretas (clasificación, extracción, resumen) partiendo de un modelo de ~4,9B parámetros con contexto de 4.096 tokens.
- Evaluación comparativa de arquitecturas OLMo2: permite comparar el comportamiento de un OLMo2 expandido en profundidad frente a variantes de distinto tamaño dentro de la familia ALEA.
- Reproducción de experimentos de curriculum: el uso del dataset `alea-mix-v1.1-sw32k` con reproducción del prefijo de fase 0 facilita replicar y auditar el pipeline de entrenamiento.
- Benchmarking de eficiencia de inferencia: útil para medir coste de latencia y memoria de un modelo denso de 128 bloques frente a alternativas de tamaño similar con menos profundidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El propio autor indica que las comparativas de benchmarks están pendientes.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial. Como referencia orientativa para un modelo denso de ~4,93B parámetros en fp16, se requerirían aproximadamente 10 GB de VRAM solo para pesos; en cuantización de 8 bits, en torno a 5-6 GB; en 4 bits, alrededor de 3 GB. Estas cifras son estimaciones generales y no proceden de la documentación del modelo.
- GPU recomendadas: no disponible en la información proporcionada.
- Encaje en GPU de consumo: no confirmado por el autor; por tamaño, un modelo de ~4,9B en cuantización de 8 o 4 bits podría caber en GPUs de consumo con 8-16 GB de VRAM, pero no hay validación oficial.
- Opciones de despliegue: el modelo está pensado para cargarse con Transformers estándar. No se mencionan integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| ALEA 4.93B preview | 4,93B (denso, 128 bloques) | 4.096 tokens | No disponible | Hugging Face (alea-institute) |
| ALEA 2.5B preview (modelo base) | ~2,5B (denso, 64 bloques) | No disponible | No disponible | Hugging Face (alea-institute) |
| Alternativas de ~5B en la familia OLMo2 | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos de rendimiento comparativo entre ALEA 4.93B preview y otras alternativas, ya que el autor no ha publicado benchmarks.

## Limitaciones y advertencias

- Modelo base sin ajuste instructivo: no está alineado para seguir instrucciones ni para uso conversacional directo.
- Estado de preview de investigación: el comportamiento de entrenamiento y las comparativas están pendientes según el propio autor.
- Contexto limitado a 4.096 tokens, inferior a muchos modelos contemporáneos.
- Soporte exclusivo de inglés según la metadata.
- Licencia no disponible: no se puede confirmar si el uso comercial está permitido; conviene contactar con alea-institute antes de desplegarlo en producción.
- Riesgo de alucinación propio de un modelo base sin RLHF.
- Sin datos publicados de benchmarks, sesgos o evaluaciones de seguridad.
- Los checkpoints por step pueden no estar completamente convergidos.

## Enlaces

- Hugging Face: https://huggingface.co/alea-institute/alea-4.93b-preview
- Dataset de entrenamiento: https://huggingface.co/datasets/alea-institute/alea-mix-v1.1-sw32k
- Modelo base: https://huggingface.co/alea-institute/alea-2.5b-preview
- Resultados de búsqueda web: sin enlaces relevantes al modelo (los resultados corresponden a entidades homónimas sin relación: aleaoffice.com, mathalea.fr, aleaonline.com).
