# Da24b048/enzyme-retrieval-bert

## Resumen

Enzyme-retrieval-bert es un modelo de recuperación de enzimas publicado por el usuario Da24b048 en Hugging Face, etiquetado con los tags `leak-curber` y `enzyme`. La model card describe un sistema de recuperación de reacciones a códigos EC (Enzyme Commission): dado un texto de reacción química, predice la clase EC correspondiente. Se trata de un ensemble de modelos BERT de reacciones (`rxnfp` reaction BERTs) afinados, cuantizados a int8 para ejecución en CPU, combinados con un clasificador kNN sobre fingerprints de reacción TF-IDF.

El modelo resuelve la tarea de anotación automática de enzimas a partir de reacciones químicas, un problema relevante en bioinformática y química computacional para la curación de bases de datos metabólicas. El repositorio ocupa 1.0 GB y no presenta descargas ni likes en el momento de la consulta. La información pública disponible es muy escasa: no se especifican parámetros, arquitectura detallada ni licencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Ensemble de reaction BERTs (rxnfp) afinados + kNN sobre TF-IDF reaction fingerprints |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | int8 (inferencia en CPU) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | no disponible (repositorio de 1.0 GB; no se detalla el formato) |

## Arquitectura y entrenamiento

La model card indica que se trata de un ensemble de modelos BERT de reacciones basados en `rxnfp` (reaction fingerprints), afinados para la tarea de mapear reacciones a códigos EC. Cada modelo emplea mean pooling y dispone de cabezales auxiliares L1/L2/L3 (los tres niveles jerárquicos de la clasificación EC). El entrenamiento utiliza objetivos multi-EC suaves (soft multi-EC targets) y aumento de datos mediante permutación de reactivos y productos (reactant/product shuffle augmentation). Las reacciones se usan tal cual, sin canonicalización.

El sistema se completa con un componente kNN sobre fingerprints de reacción TF-IDF, que se combina (blend) con las predicciones de los BERTs. La inferencia se ejecuta en CPU con cuantización int8, lo que sugiere un diseño orientado a despliegue ligero. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicó RLHF o DPO.

## Capacidades

- Clasificación de reacciones químicas en códigos EC (niveles L1, L2 y L3).
- Recuperación de enzimas a partir de texto de reacción (reaction -> EC).
- Manejo de objetivos multi-EC (una reacción puede asociarse a varias clases EC).
- Robustez parcial frente a variaciones en el orden de reactivos y productos gracias al aumento de datos por permutación.
- Inferencia en CPU mediante cuantización int8.
- Combinación con recuperación kNN sobre fingerprints TF-IDF para complementar las predicciones del BERT.
- No se documentan capacidades de generación de texto libre, tool calling, agentes, visión ni audio.

## Casos de uso

- Anotación automática de bases de datos metabólicas: dado un conjunto de reacciones químicas en texto, el modelo asigna códigos EC candidatos para acelerar la curación manual de entradas en bases como KEGG o MetaCyc.
- Predicción de función enzimática en pipelines de descubrimiento: al caracterizar una reacción desconocida, el modelo propone las clases EC más probables para priorizar validación experimental.
- Enriquecimiento de datasets de reacciones para aprendizaje automático: el modelo puede etiquetar reacciones no anotadas y generar conjuntos de entrenamiento ampliados para modelos posteriores.
- Filtrado y control de calidad en repositorios de reacciones: comparar la etiqueta EC existente con la predicción del ensemble para detectar anotaciones erróneas o inconsistentes.
- Despliegue en entornos con recursos limitados: gracias a la cuantización int8 y la inferencia en CPU, el modelo puede ejecutarse en servidores sin GPU dentro de un pipeline de procesamiento por lotes.
- Integración en herramientas de búsqueda de enzimas: el componente kNN sobre fingerprints TF-IDF permite recuperar reacciones similares y sus EC asociados, útil en interfaces de consulta para químicos.
- Clasificación jerárquica de reacciones: los cabezales L1/L2/L3 permiten obtener predicciones a distintos niveles de granularidad de la taxonomía EC según la confianza disponible.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica en el modo documentado, ya que la model card indica inferencia en CPU con cuantización int8; no se especifica el consumo de RAM.
- GPU recomendadas: no disponible; el diseño declarado es para CPU.
- Cabe en consumer GPU: no disponible; el despliegue documentado es en CPU.
- Opciones de despliegue: la model card indica el comando `python /app/predict.py --input INPUT --output OUTPUT`; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| enzyme-retrieval-bert | no disponible | no disponible | reaction -> EC | no disponible | Hugging Face (repo de 1.0 GB) |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de información sobre modelos comparables en la documentación proporcionada.

## Limitaciones y advertencias

- La información pública es mínima: no se documentan parámetros, licencia, idiomas ni formato de pesos, lo que dificulta evaluar su idoneidad para producción.
- Las reacciones se usan sin canonicalización, por lo que la calidad de las predicciones puede depender de la representación textual de entrada.
- Al ser un ensemble con componente kNN, el comportamiento fuera de la distribución de reacciones de entrenamiento no está documentado.
- No se especifican sesgos conocidos ni tasas de alucinación o error; al ser un clasificador, el riesgo principal es la asignación incorrecta de códigos EC.
- La licencia no está indicada, por lo que no se puede confirmar si el uso comercial está permitido.
- El repositorio no presenta descargas ni likes, lo que sugiere que no ha sido validado por la comunidad.
- No hay benchmarks publicados que permitan comparar su rendimiento con alternativas.
- La cuantización int8 puede introducir pérdida de precisión respecto a los modelos originales en punto flotante, aunque no se cuantifica dicha pérdida.

## Enlaces

- Hugging Face: https://huggingface.co/Da24b048/enzyme-retrieval-bert
