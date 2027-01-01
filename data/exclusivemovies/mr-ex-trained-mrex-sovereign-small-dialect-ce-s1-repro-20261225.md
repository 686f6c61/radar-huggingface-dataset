# ExclusiveMovies/MR-EX-trained-mrex-sovereign-small-dialect-ce-s1-repro-20261225

## Resumen

Este repositorio contiene un artefacto de reproducción de `ExclusiveMoviesOfficial/mrex-sovereign-small-dialect-ce-s1`, un clasificador de dialectos árabes de escala reducida (6,6 millones de parámetros) entrenado por ExclusiveMovies Ltd sobre el corpus ArSarcasm-v2. El modelo se presenta como una reproducción independiente de la model card original del 16 de diciembre de 2026, ejecutada el 25 de diciembre de 2026 con la misma receta declarada por el autor y métricas propias documentadas junto a las cifras originales.

El artefacto resuelve una tarea muy concreta: la identificación de dialecto árabe en publicaciones de Twitter, con una cabeza de clasificación de 5 vías (MSA, egipcio, golfo, levantino y magrebí) que sustituye a la cabeza de 32 vías del módulo original. Se trata de un modelo de escala de prueba ("smoke-scale") entrenado en CPU sobre un único corpus, sin capacidades generativas ni de razonamiento, y cuya relevancia actual reside en la transparencia y trazabilidad del proceso de reproducción.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer minúsculo (`ModelConfig.size_preset("small")`) con tokenizador árabe y cabeza de clasificación de dialectos de 5 vías (sustituye a la de 32 vías original) |
| Parametros totales | 6.638.481 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 64 tokens |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | árabe, en variedades dialectales (MSA, egipcio, golfo, levantino, magrebí) |
| Licencia | Propietaria (`proprietary-exclusive-movies-ltd`); datos de entrenamiento: MIT (ArSarcasm-v2) |
| Formato de pesos | Checkpoint PyTorch (`checkpoint.pt`, 26.580.341 bytes) |

Datos adicionales de configuración: vocab 8.738, dimensión de embedding 256, 4 capas, 8 cabezas de atención.

## Arquitectura y entrenamiento

El modelo es un transformer de escala reducida con configuración del preset "small" del módulo `sovereign_arabic_llm`: 6,6M de parámetros totales, dimensión de embedding de 256, 4 capas, 8 cabezas de atención y ventana de secuencia de 64 tokens. La cabeza de clasificación de dialectos se reduce de 32 vías a 5 vías respecto al módulo original, tal como indica la nota de carga del autor. Todo el entrenamiento se realizó en CPU (una única hebra; el original en Kaggle con 4 hebras y torch 2.11).

La receta de entrenamiento: 4 épocas, batch 32, learning rate 0.001, función de pérdida de entropía cruzada (`ce`), semilla 1, peso de decay 0.01 (valor elegido por esta reproducción al no estar declarado en la receta original), sin warmup, sin gradient clipping, sobre ArSarcasm-v2 (MIT) con split estratificado de 10 % de desarrollo (semilla 13). El punto de selección es la época 4, paso 1412, elegida por mejor `dev macro-F1(3)`. La evaluación se realiza en modo `eval()`. Se reportan diferencias relevantes frente a la card original: el split de desarrollo difiere en una fila (1255 frente a 1254 entradas) por una implementación distinta del split, y el entorno de ejecución (torch 2.16.0+cpu frente a torch 2.11) influye en las métricas base (0.04 de variación reconocida por el autor original).

## Capacidades

- Clasificación de texto árabe en 5 dialectos: árabe estándar moderno (MSA), egipcio, golfo, levantino y magrebí.
- Funciona exclusivamente sobre secuencias cortas (hasta 64 tokens), adecuadas para títulos o fragmentos de tuit.
- No es un modelo generativo: no produce texto, código ni respuestas conversacionales.
- No soporta tool calling, function calling ni razonamiento multi-paso.
- No tiene capacidades multilingües fuera del árabe ni capacidades de visión o audio.
- No dispone de modo "thinking" ni de ningún mecanismo de razonamiento explícito.

## Casos de uso

- **Análisis exploratorio de corpus árabe en redes sociales**: clasificar muestras de tuits del ArSarcasm-v2 para agruparlos por dialecto antes de estudios lingüísticos o sociolingüísticos. Aprovecha el entrenamiento específico sobre este corpus, pero no se recomienda en otros dominios.
- **Filtrado previo de conjuntos de datos para anchado**: usar el clasificador para separar MSA de dialectos y balancear corpus antres de entrenar modelos mayores; su F1 de 0,7767 en MSA lo hace útil para eliminar ruido MSA en subconjuntos mixtos.
- **Reproducibilidad y auditoría de artefactos**: el repositorio documenta cifras de antes y después, curva de desarrollo por época y per-class F1, por lo que sirve como caso de estudio sobre reproducibilidad en modelos pequeños. Uso no predictivo, sino metodológico.
- **Prueba de concepto de pipeline de entrenamiento soberano árabe**: verificar la carga correcta de un checkpoint (`checkpoint.pt`) y la reconstrucción manual de la cabeza de clasificación; integrable como test de humo en CI de un proyecto de modelos árabes propietarios.
- **Clasificación de benchmark de bajo coste**: ideal para validar que un pipeline de inferencia (carga, tokenización, salida) funciona en CPU con 6,6M parámetros y contexto de 64 tokens, antes de escalar a un modelo mayor.
- **Demo pedagógica sobre sesgos de clase minoritaria**: la propia documentación muestra que las clases con 2 y 47 ejemplos en test producen F1 de 0,0; útil para enseñar por qué las métricas per-class deben interpretarse con tamaño de muestra.

## Benchmarks y rendimiento

| Métrica | Esta reproducción (2026-12-25) | Card original (2026-12-16) |
|---|---|---|
| Antes (init aleatoria, dev) macro-F1(3) | 0,2481 | 0,1639 |
| Antes (init aleatoria, dev) macro-F1(5) | 0,1593 | 0,1197 |
| Después (test, época seleccionada) macro-F1(3) | 0,4000 | 0,3380 |
| Después (test, época seleccionada) macro-F1(5) | 0,2400 | 0,2028 |
| Época / paso seleccionado | 4 / 1412 | 3 / 1059 |

Per-class F1 en test (3.000 filas), esta reproducción: MSA 0,7767 (n=2323), egipcio 0,2904 (n=306), golfo 0,1330 (n=322), levantino 0,0000 (n=47), magrebí 0,0000 (n=2). El autor aclara explícitamente que las clases levantino y magrebí no son mediciones válidas por tamaño de muestra insuficiente.

Curva de desarrollo (esta reproducción): época 1 (paso 353) dev macro-F1(3) 0,4294; época 2 (706) 0,4223; época 3 (1059) 0,4151; época 4 (1412) 0,4948.

## Requisitos de hardware

- VRAM para inferencia: no requiere GPU; el checkpoint pesa 26,6 MB y puede ejecutarse en CPU con una sola hebra (el entrenamiento se realizó en CPU).
- GPUs recomendadas: no disponible (no se han publicado mediciones en GPU; el modelo es demasiado pequeño para justificar aceleración dedicada).
- Cabe en cualquier GPU consumer y en cualquier placa con en torno a 100 MB libres de memoria; incluso en Raspberry Pi y similares.
- Opciones de despliegue: carga directa con PyTorch mediante `torch.load('checkpoint.pt', map_location='cpu', weights_only=False)` y reconstrucción manual de la cabeza `dialect_head.net[4]` (ver ejemplo de carga en la model card). No hay conversión a GGUF, ONNX ni soporte declarado en vLLM, llama.cpp, Ollama o TGI (no disponible).
- Latencia y throughput: no disponible; no se han publicado mediciones. Dado el tamaño, el entrenamiento y la inferencia caben en un único núcleo sin problemas.

## Comparativa con modelos similares

No se ha identificado en la información disponible ningún modelo comparable de clasificación de dialectos árabes de escala semejante con el que contrastar parámetros, contexto, rendimiento o licencia. El propio autor indica que el módulo original `mrex-sovereign-small-dialect-ce-s1` es el único antecedente directo, y que esta reproducción supera sus cifras en macro-F1(3) y macro-F1(5) (0,4000 frente a 0,3380 y 0,2400 frente a 0,2028), sin que ello implique superioridad en un corpus distinto.

## Limitaciones y advertencias

- **Escala de prueba, no apto para producción**: el autor lo declara explícitamente como un artefacto de humo; el rendimiento real de clasificación dialectal es bajo (macro-F1(5)=0,24).
- **Sesgo de clase extrema**: MSA concentra el 77,4 % de las muestras de test (2.323 de 3.000) y lleva casi todo el F1; egipcio y golfo tienen F1 muy bajos (0,29 y 0,13) y levantino/magrebí tienen 0,0 con 47 y 2 muestras respectivamente, lo que no permite concluir nada sobre estas clases.
- **Dominio limitado**: entrenado exclusivamente sobre ArSarcasm-v2 (tuits), por lo que no se puede extrapolar a noticias, literatura ni otros géneros.
- **Riesgo de sobreajuste al split de ArSarcasm-v2**: los 3.000 registros de test son el split oficial del corpus, no una evaluación independiente; un test real requeriría otro corpus.
- **Ventana de contexto muy corta (64 tokens)**: no puede clasificar documentos largos, y los textos más extensos requieren truncado.
- **Licencia propietaria**: los pesos están bajo licencia `proprietary-exclusive-movies-ltd`; su uso comercial, redistribución o derivación requieren permiso expreso de ExclusiveMovies Ltd. Los datos de entrenamiento sí son MIT, pero eso no exime de la licencia sobre los pesos.
- **Carga no estándar**: la configuración del checkpoint no describe la cabeza de clasificación; un cargador debe reconstruirla manualmente o el `load_state_dict` fallará.
- **Reproducibilidad dependiente del entorno**: las métricas base varían entre entornos (diferencia documentada de 0,04 en el autor original); las comparaciones antes/después solo son válidas dentro del mismo entorno.

## Enlaces

- Hugging Face: https://huggingface.co/ExclusiveMovies/MR-EX-trained-mrex-sovereign-small-dialect-ce-s1-repro-20261225
- Repositorio original referenciado: `ExclusiveMoviesOfficial/mrex-sovereign-small-dialect-ce-s1` (card fechada el 2026-12-16)
- Corpus de entrenamiento: ArSarcasm-v2 (MIT)
- Archivos incluidos en el repositorio: `checkpoint.pt` (sha256 `974f1501a08f2d248a6ddbfaa70df021f638d3bcbb06e315e04d726cc19dc0b4`), `metrics.json`, `before_dev.json`, `RECORD.json`, `load_proof.json`
