# namuguru/graft-1b-skew-s1235-6k

## Resumen

`namuguru/graft-1b-skew-s1235-6k` es un artefacto de investigación publicado por el usuario namuguru en Hugging Face, etiquetado como crosscoder y sparse-autoencoder dentro del ámbito de la interpretabilidad y el estudio de dinámicas de entrenamiento. No se trata de un modelo de lenguaje generativo, sino de un componente de análisis entrenado sobre el dataset `namuguru/canopy-crosscoder`, cuyo propósito es descomponer representaciones internas de redes neuronales en características dispersas y comparables entre modelos o checkpoints.

El repositorio ocupa 3,5 GB y está sujeto a acceso restringido (gated), lo que exige aceptar condiciones adicionales antes de la descarga. La licencia figura como "other", sin que la información disponible detalle los términos concretos. No se han publicado especificaciones de arquitectura, parámetros, contexto ni idiomas soportados más allá de las etiquetas del repositorio.

Su relevancia es acotada al campo de la interpretabilidad mecanicista: los crosscoders permiten estudiar cómo se organizan y transfieren características entre modelos, y este checkpoint parece orientado a analizar sesgos o asimetrías ("skew") en la dinámica de entrenamiento. Para desarrolladores que buscan un modelo de inferencia, este repositorio no es aplicable.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Crosscoder / sparse autoencoder (según etiquetas del repositorio) |
| Parametros totales | No disponible |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | Other (términos no detallados) |
| Formato de pesos | No disponible (tamaño del repo: 3,5 GB) |

## Arquitectura y entrenamiento

La información disponible únicamente identifica el artefacto como un crosscoder con componente de sparse autoencoder, entrenado sobre el dataset `namuguru/canopy-crosscoder`. Un crosscoder es una variante de autoencoder disperso diseñada para entrenar simultáneamente sobre activaciones de dos o más modelos (o checkpoints), de modo que las características aprendidas sean comparables entre ellos. El sufijo "skew-s1235-6k" sugiere un experimento concreto con un sesgo o asimetría determinada, una semilla (s1235) y probablemente 6.000 pasos o muestras, aunque estos detalles no están confirmados en la información proporcionada.

No se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset, el uso de RLHF o DPO, ni innovaciones técnicas específicas. Al tratarse de un artefacto de interpretabilidad, no cabe esperar un proceso de alineamiento orientado a generación.

## Capacidades

- Análisis de representaciones internas mediante descomposición en características dispersas.
- Comparación de características entre modelos o checkpoints (función propia de un crosscoder).
- Estudio de dinámicas de entrenamiento y posibles sesgos o asimetrías, según el nombre del checkpoint.
- No es un modelo generativo: no se le atribuyen capacidades de generación de texto, razonamiento, código, matemáticas ni visión.
- No hay información sobre soporte de tool calling, agentes o capacidades multilingües.
- No se mencionan modos especiales como thinking mode, visión o audio.

## Casos de uso

- Investigación en interpretabilidad mecanicista: usar el crosscoder para descomponer activaciones de dos modelos y comparar qué características comparten y cuáles son específicas de cada uno.
- Análisis de dinámica de entrenamiento: el sufijo "skew" sugiere estudiar cómo evolucionan las características a lo largo del entrenamiento y detectar asimetrías entre checkpoints.
- Auditoría de sesgos representacionales: identificar direcciones o características asociadas a comportamientos indeseados en las activaciones del modelo analizado.
- Reproducción de experimentos: el identificador incluye una semilla (s1235) y un posible número de pasos (6k), lo que facilita replicar el entrenamiento del crosscoder sobre el dataset `canopy-crosscoder`.
- Docencia y formación: servir como ejemplo práctico de entrenamiento de sparse autoencoders y crosscoders en cursos de interpretabilidad.
- Base para transferencia de características: emplear las características aprendidas para inicializar o guiar análisis en modelos relacionados dentro de la misma familia "canopy".

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El tamaño del repositorio (3,5 GB) sugiere pesos en precisión de 16 bits o inferiores, pero no se especifica el formato ni el número de parámetros.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no confirmada; dependerá del tamaño real del crosscoder, que no se ha publicado.
- Opciones de despliegue: no se indica compatibilidad con vLLM, llama.cpp, Ollama ni TGI; al no ser un modelo generativo, estas herramientas probablemente no sean aplicables.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. No se han identificado en la información proporcionada modelos comparables de la misma categoría (crosscoders o sparse autoencoders) con los que establecer una comparación cuantitativa.

## Limitaciones y advertencias

- Acceso restringido (gated): es necesario aceptar condiciones en Hugging Face antes de descargar el repositorio.
- Licencia "other": los términos de uso comercial no están detallados en la información disponible; conviene revisar el archivo de licencia antes de cualquier uso.
- Ausencia total de especificaciones: no hay datos sobre arquitectura exacta, parámetros, contexto ni formato de pesos, lo que impide evaluar su idoneidad sin inspeccionar el repositorio.
- No es un modelo de lenguaje: no debe utilizarse para tareas de generación, razonamiento o agentes.
- Sesgos: al estar orientado al estudio de "skew", el propio artefacto puede reflejar sesgos del dataset `canopy-crosscoder`; no se documentan análisis de sesgo.
- Riesgo de alucinación: no aplica en el sentido habitual, pero cualquier interpretación de las características aprendidas debe validarse empíricamente.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay evidencia comunitaria de uso ni validación externa.

## Enlaces

- Hugging Face: https://huggingface.co/namuguru/graft-1b-skew-s1235-6k
- Dataset asociado (referenciado en las etiquetas): https://huggingface.co/datasets/namuguru/canopy-crosscoder
