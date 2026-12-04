# ezjwg/swedish-grammaticality-modernbert

## Resumen

El modelo `ezjwg/swedish-grammaticality-modernbert` es un clasificador de aceptabilidad gramatical en sueco, obtenido mediante ajuste fino (*fine-tuning*) del encoder `AI-Sweden-Models/ModernBERT-base`. Lo publica el usuario ezjwg en Hugging Face y su función es asignar a una oración una puntuación entre 0 y 1 que indica hasta qué punto se considera gramatical o aceptable. Con 149.605.633 parámetros, se trata de un modelo compacto orientado a una tarea concreta de clasificación de texto, no a generación.

Su relevancia práctica reside en que cubre una necesidad específica del procesamiento del sueco: la corrección gramatical y la detección de errores de aprendices (*learner errors*). Al partir de ModernBERT, un encoder con atención eficiente y ventana de contexto ampliada, el modelo puede procesar oraciones y fragmentos largos sin el coste cuadrático de los transformers clásicos. El checkpoint se entrenó sobre el corpus DaLAJ-GED y se distribuye con licencia Apache 2.0.

Conviene subrayar desde el principio que las puntuaciones son no calibradas y que el propio autor documenta un comportamiento frágil ante cambios mínimos de superficie (por ejemplo, eliminar el punto final puede invertir la preferencia entre un error y su corrección). Es, por tanto, una herramienta útil como señal auxiliar dentro de un pipeline, no un corrector autónomo de producción sin validación adicional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (encoder transformer con atención eficiente), ajustado como clasificador binario de secuencia |
| Parametros totales | 149.605.633 |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada de ModernBERT-base) |
| Tipos de cuantizacion | no disponible; el repo solo publica pesos en safetensors |
| Idiomas soportados | sueco (sv) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento

El modelo es un ModernBERT-base adaptado a clasificación de secuencias: se añade una cabeza de clasificación sobre el encoder preentrenado y se ajusta para producir un logit por entrada, que se transforma en puntuación mediante una sigmoid. El checkpoint base empleado es la revisión `0f57df5ae19c48f1a9ada66b142026c3ac5aae49` de `AI-Sweden-Models/ModernBERT-base`, cuyos pesos conservan la licencia Apache 2.0.

El ajuste fino se realizó sobre el corpus DaLAJ-GED (licencia CC BY 4.0), orientado a la detección de errores gramaticales en textos de aprendices de sueco, partiendo además del repositorio de inicio `nicher92/swedish_correctness_classifier`. La receta de entrenamiento queda registrada en `training_config.json`: semilla 42, época 5 y sin ejemplos sintéticos. La política de puntuación se documenta en `inference_config.json`. No se especifican en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset ni si hubo etapas de RLHF o DPO, algo esperable en un clasificador supervisado de este tipo.

## Capacidades

- Clasificación de aceptabilidad gramatical en sueco: devuelve una puntuación entre 0 y 1 por oración (previa aplicación de sigmoid al logit).
- Detección de errores de aprendices y comparación entre una frase errónea y su corrección.
- Procesamiento de entradas largas mediante el script `predict.py`, que realiza segmentación de oraciones y agregación ponderada por tokens.
- Uso offline: el checkpoint puede colocarse en `models/final/` y ejecutarse con `predict.py`.
- Integración con Transformers y con Text Embeddings Inference (tag `text-embeddings-inference` y `endpoints_compatible`).
- No soporta generación de texto, tool calling, agentes, visión ni audio: es exclusivamente un clasificador.

## Casos de uso

- Corrección gramatical en herramientas de escritura para aprendices de sueco: el modelo puntúa cada oración y permite ordenar o filtrar candidatos de corrección antes de mostrarlos al usuario.
- Filtrado de calidad en corpus suecos: puntuar oraciones de un corpus y descartar las que caigan por debajo de un umbral, útil para limpiar datos de entrenamiento de otros modelos.
- Evaluación automática de ejercicios de lengua: comparar la producción del estudiante con la corrección de referencia y usar la diferencia de puntuaciones como señal de error.
- Investigación en lingüística de aprendices: generar métricas cuantitativas de aceptabilidad sobre corpus anotados tipo DaLAJ-GED para estudios de adquisición.
- Preprocesado en pipelines de traducción o generación: descartar salidas mal formadas antes de enviarlas a un revisor humano o a un modelo mayor.
- Detección de anomalías en textos generados: oraciones con puntuaciones muy bajas pueden señalar alucinaciones o fallos de fluidez en sistemas que generan sueco.
- Señal auxiliar en sistemas de *reranking*: combinar la puntuación de gramaticalidad con otras métricas para elegir entre varias hipótesis de un sistema de ASR o MT.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: en torno a 0,6 GB de pesos (149,6 M de parámetros); en fp16 aproximadamente 0,3 GB. Con overhead de activaciones, cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; una RTX 3060, RTX 4090 o T4 es más que suficiente. Para lotes grandes, A100 o H100 aportan margen de sobra.
- Cabe en GPU consumer: sí, en prácticamente todas las GPU dedicadas modernas e incluso en CPU para volúmenes moderados.
- Opciones de despliegue: Transformers (carga directa con sigmoid sobre el logit), Text Embeddings Inference (el repo está marcado como compatible), y el script propio `predict.py` para uso offline.
- Latencia y throughput estimados: no disponibles en la información proporcionada; al ser un encoder de ~150 M de parámetros, se espera un throughput alto en GPU, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ezjwg/swedish-grammaticality-modernbert | 149,6 M | no disponible | Clasificación de gramaticalidad (sv) | Apache 2.0 | Hugging Face |
| AI-Sweden-Models/ModernBERT-base | no disponible | no disponible | Encoder base multilingüe/sueco | Apache 2.0 | Hugging Face |
| nicher92/swedish_correctness_classifier (repo de inicio) | no disponible | no disponible | Clasificación de corrección (sv) | sin licencia explícita | GitHub |
| Correctores comerciales (p. ej. LanguageTool para sueco) | no disponible | no disponible | Corrección gramatical | propietaria | SaaS/on-premise |

La comparación cuantitativa de rendimiento no está disponible: no hay benchmarks publicados para este checkpoint ni cifras comparables en la información proporcionada.

## Limitaciones y advertencias

- Puntuaciones no calibradas: el valor 0-1 no debe interpretarse como probabilidad calibrada sin un proceso adicional de calibración.
- Fragilidad ante cambios superficiales: eliminar el punto final de una oración puede invertir la preferencia del modelo entre un error y su corrección, según documenta el propio autor.
- Dilución de errores locales: la media de puntuaciones por oración puede enmascarar errores puntuales y perder contexto entre oraciones.
- Sesgos conocidos: no documentados en la información disponible; al entrenarse sobre DaLAJ-GED, puede heredar los sesgos de ese corpus de aprendices.
- Riesgo de alucinación: no aplica en sentido estricto (no genera texto), pero sí puede producir falsos positivos/negativos en la clasificación.
- Cobertura limitada al sueco: no está entrenado para otros idiomas.
- Licencia: los pesos son Apache 2.0, pero los datos de entrenamiento (DaLAJ-GED) son CC BY 4.0 y el repositorio de inicio no declara licencia explícita; conviene revisar la procedencia antes de un uso comercial.
- Uso en producción: requiere validación con datos propios y, preferiblemente, combinación con otras señales; no debe usarse como corrector autónomo sin supervisión.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ezjwg/swedish-grammaticality-modernbert
- Modelo base: https://huggingface.co/AI-Sweden-Models/ModernBERT-base
- Paper de DaLAJ-GED: https://aclanthology.org/2023.nlp4call-1.11/
- Repositorio de inicio del assignment: https://github.com/nicher92/swedish_correctness_classifier/tree/a3f4f81b16694473f528975f20939e4ca586c88a
