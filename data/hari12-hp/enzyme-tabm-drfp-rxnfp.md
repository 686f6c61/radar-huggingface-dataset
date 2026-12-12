# hari12-hp/enzyme-tabm-drfp-rxnfp

## Resumen

Enzyme-tabm-drfp-rxnfp es un checkpoint de recuperación de enzimas publicado por el usuario hari12-hp en Hugging Face. El modelo resuelve una tarea concreta de química computacional: dado un SMILES de reacción, asignar una etiqueta oficial EC L4 (cuarto nivel de la clasificación enzimática). No se trata de un modelo de lenguaje generativo, sino de un sistema de clasificación/retrieval que combina descriptores de reacción (DRFP) con embeddings de proteína empaquetados (RXNFP) y una cabeza de clasificación basada en TabM.

El repositorio tiene un tamaño de 0,0 GB, lo que indica que los pesos no están realmente alojados o que el artefacto es meramente un puntero a checkpoints externos (`deep__tabm__s42.best.pt` como principal y `drfp__mlp__s42.best.pt` como respaldo). La model card es extremadamente escueta y no documenta arquitectura, datos de entrenamiento, licencia ni idiomas. La relevancia actual es limitada: se trata de un experimento de un autor individual, sin descargas ni interacciones, y con métricas reconocidas como no verificadas por el propio autor.

La información disponible es insuficiente para evaluar el modelo en producción. Esta ficha recoge lo que la model card declara y marca explícitamente como "no disponible" todo aquello que no se ha publicado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (la model card menciona TabM como checkpoint principal y un MLP como respaldo, sobre descriptores DRFP y RXNFP) |
| Parametros totales | No disponible |
| Parametros activos | No aplica (no se declara que sea MoE) |
| Longitud de contexto | No aplica (modelo de clasificación, no generativo) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | Checkpoints PyTorch (`.best.pt`) segun la model card; el repositorio declara 0,0 GB |

## Arquitectura y entrenamiento

La model card describe un pipeline de dos etapas: extracción de características y clasificación. Las características combinan DRFP (descriptor de huella de reacción calculado en CPU) con RXNFP empaquetado y preentrenado. Sobre esas representaciones se aplica un clasificador TabM (checkpoint `deep__tabm__s42.best.pt`), con un MLP sobre DRFP como alternativa de respaldo (`drfp__mlp__s42.best.pt`) en caso de timeout. Existe además un fallback a solo DRFP.

No se documentan el número de tokens de entrenamiento, la composición del dataset, el esquema de etiquetado EC L4 ni si hubo ajuste fino supervisado más allá de lo implícito en los checkpoints. El sufijo `s42` sugiere una semilla fija (42) en los experimentos. No hay información sobre validación, particiones de datos ni prevención de fuga de información entre entrenamiento y test.

## Capacidades

- Clasificación de reacciones químicas: mapea un SMILES de reacción a una única etiqueta EC L4.
- Recuperación de enzimas: la etiqueta `enzyme-retrieval` sugiere uso en tareas de búsqueda o asignación de enzimas.
- Inferencia por lotes mediante CLI: `python /app/predict.py --input /path/to/data.parquet --output /path/to/predictions.jsonl`.
- Ejecución en CPU para el cálculo de DRFP, con fallback a DRFP solo si se agota el tiempo.
- No se declaran capacidades de generación de texto, razonamiento general, código, matemáticas, visión, audio, tool calling ni agentes.
- No se declaran capacidades multilingües.

## Casos de uso

- Anotación automatizada de reacciones enzimáticas: dado un conjunto de reacciones en formato SMILES, el pipeline CLI genera un JSONL con la etiqueta EC L4 predicha, útil para preetiquetar bases de datos de biocatálisis antes de revisión manual.
- Cribado de candidatos enzimáticos: en un proyecto de ingeniería de enzimas, el modelo puede asignar una clase EC a reacciones desconocidas para acotar qué familias enzimáticas considerar.
- Enriquecimiento de datasets de química: integrado en un pipeline de preprocesado en Parquet, permite añadir una columna de clase EC L4 a grandes colecciones de reacciones.
- Prototipado de búsqueda de enzimas: el uso de RXNFP y DRFP facilita experimentar con representaciones de reacción y proteína sin depender de GPU.
- Docencia e investigación en quimioinformática: sirve como ejemplo reproducible de clasificación de reacciones con descriptores clásicos y un clasificador TabM.
- Baseline interno: puede actuar como referencia de comparación frente a modelos de lenguaje químicos o clasificadores más complejos, siempre que se validen sus métricas en el conjunto propio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explícitamente que solo se midieron puntuaciones de desarrollo y que la precisión oficial del leaderboard y el tiempo de CPU están pendientes de verificación.

## Requisitos de hardware

- VRAM estimada: no disponible; el pipeline declara cálculo de DRFP en CPU y no especifica requisitos de GPU.
- GPU recomendadas: no disponibles.
- Compatibilidad con GPU de consumo: no confirmada; al no documentarse el tamaño de los checkpoints, no puede afirmarse que quepa en una RTX 4090 u otra GPU consumer.
- Opciones de despliegue: ejecución mediante el script `predict.py` sobre un entorno con Python y PyTorch; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; la model card menciona un fallback por timeout, lo que sugiere que el tiempo de inferencia es una preocupación, pero no aporta cifras.

## Comparativa con modelos similares

No disponible. La información publicada no permite identificar alternativas comparables con parámetros, contexto, rendimiento o licencia verificables.

## Limitaciones y advertencias

- Licencia no declarada: no puede asumirse uso comercial permitido.
- Métricas sin verificar: el autor reconoce que solo hay puntuaciones de desarrollo y que la precisión en leaderboard está pendiente.
- Repositorio de 0,0 GB: los pesos pueden no estar alojados en Hugging Face, lo que impide reproducir la inferencia solo con el repo.
- Sin documentación de sesgos, datos de entrenamiento ni validación; riesgo desconocido de sobreajuste o fuga de información.
- Salida restringida a una única etiqueta EC L4: no proporciona probabilidades calibradas ni explicaciones según la información disponible.
- Dependencia de descriptores DRFP/RXNFP y del entorno `/app/predict.py`: la portabilidad fuera de ese contenedor no está garantizada.
- Sin soporte declarado de GPU, cuantización ni servidores de inferencia estándar.
- Fecha de creación futura (2026-11-06) en los metadatos: conviene verificar la integridad y procedencia del artefacto antes de usarlo.

## Enlaces

- Hugging Face: https://huggingface.co/hari12-hp/enzyme-tabm-drfp-rxnfp
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la información disponible.
