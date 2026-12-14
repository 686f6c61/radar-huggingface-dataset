# molecularmodelinglab/SALSA

## Resumen

SALSA (Semantically-Aware Latent Space Autoencoder) es un modelo de embedding molecular desarrollado por el Molecular Modeling Lab (molecularmodelinglab) y presentado en AAAI 2024. No es un modelo de lenguaje generativo, sino un autoencoder orientado a la representacion latente de moleculas codificadas en formato SMILES, con el objetivo de producir embeddings quimicamente significativos y conscientes de la estructura (GED-aware, es decir, sensibles a la distancia de edicion de grafos). Resuelve el problema de obtener representaciones vectoriales de moleculas que preserven relaciones estructurales y semanticas utiles para tareas de quimioinformatica, como busqueda de similitud, agrupamiento o generacion de mutantes.

El modelo se distribuye como un paquete de Python instalable (`salsa-lit`) que expone tres operaciones principales: mutacion de datasets moleculares, entrenamiento (`cook_salsa`) e inferencia de embeddings (`serve_salsa`). El repositorio de Hugging Face ocupa 1.3 GB y esta publicado bajo licencia MIT. La informacion disponible no detalla el numero de parametros, la longitud de contexto ni la arquitectura interna mas alla de su naturaleza de autoencoder.

Es relevante para investigadores que necesitan embeddings moleculares reutilizables en pipelines de descubrimiento de farmacos o analisis de espacios quimicos, aunque su adopcion es todavia muy baja (0 descargas, 0 likes en el momento de la consulta) y la documentacion publica es escasa fuera de la model card y el repositorio de GitHub.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Autoencoder (Semantically-Aware Latent Space Autoencoder) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo orientado a SMILES, no a lenguaje natural) |
| Licencia | MIT |
| Formato de pesos | no disponible (repo de 1.3 GB; la model card no especifica safetensors ni GGUF) |

## Arquitectura y entrenamiento

SALSA es un autoencoder disenado para operar sobre representaciones de moleculas en formato SMILES. Su caracteristica distintiva, segun el titulo del paper (Semantically-Aware Latent Space Autoencoder), es que el espacio latente se entrena para ser consciente de la distancia de edicion de grafos (GED-aware), de modo que moleculas estructuralmente proximas quedan proximas en el espacio latente. La model card no detalla el numero de capas, dimension del latente, funcion de perdida concreta ni el volumen de datos de entrenamiento.

El flujo de trabajo documentado incluye una etapa de mutacion de datasets (`mutate_dataset`), que genera variantes de moleculas para aumentar la cobertura del entrenamiento, seguida del entrenamiento del autoencoder (`cook_salsa`) y de la generacion de embeddings (`serve_salsa`). No se menciona el uso de RLHF, DPO ni tecnicas de alineacion, algo esperable en un modelo no generativo. Tampoco se especifica la composicion del dataset de entrenamiento ni el numero de tokens o moleculas procesadas.

## Capacidades

- Generacion de embeddings moleculares a partir de SMILES, con sensibilidad a la estructura del grafo molecular (GED-aware).
- Mutacion de datasets moleculares para aumentar la diversidad estructural antes del entrenamiento.
- Entrenamiento y reentrenamiento del autoencoder sobre datasets propios en formato parquet o CSV.
- Inferencia por lotes para producir ficheros de embeddings y SMILES asociados.
- Interfaz de linea de comandos (`salsa-lit`) y API de Python (`mutate_dataset`, `cook_salsa`, `serve_salsa`).
- Soporte de visualizacion opcional mediante el extra `viz` (plotting y UMAP).
- No se documentan capacidades de generacion de texto, razonamiento, codigo, vision, tool calling ni agentes.

## Casos de uso

- Busqueda de similitud molecular: los embeddings GED-aware permiten recuperar moleculas estructuralmente cercanas a una consulta, util en cribado virtual de compuestos.
- Agrupamiento de espacios quimicos: agrupar grandes librerias de SMILES por similitud estructural para priorizar subconjuntos en experimentacion.
- Aumento de datos en pipelines de quimioinformatica: la etapa de mutacion genera variantes de moleculas que amplian la cobertura del entrenamiento de modelos posteriores.
- Entrenamiento de modelos predictivos aguas abajo: usar los embeddings como features de entrada para modelos de propiedad (ADMET, toxicidad, solubilidad).
- Analisis de diversidad de librerias: cuantificar la cobertura estructural de una coleccion de compuestos antes de una campana de cribado.
- Reproducibilidad de experimentos: el flujo CLI permite reentrenar y regenerar embeddings de forma determinista sobre datasets en parquet, facilitando la replicacion de estudios publicados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el tamano del repo (1.3 GB) sugiere que la inferencia puede ejecutarse en GPU de consumo, pero no se confirma.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no confirmada en la informacion proporcionada.
- Opciones de despliegue: paquete Python `salsa-lit` instalable via pip; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no aplica a un autoencoder molecular).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables ni datos de rendimiento que permitan una comparacion rigurosa.

## Limitaciones y advertencias

- Documentacion publica escasa: la model card no detalla parametros, arquitectura interna, datos de entrenamiento ni metricas, lo que dificulta evaluar su calidad antes de adoptarlo.
- Adopcion practicamente nula en el momento de la consulta (0 descargas, 0 likes), sin evidencia de uso en produccion.
- Modelo especializado en quimioinformatica: no es un modelo de lenguaje y no debe emplearse para tareas de NLP, generacion de texto o razonamiento general.
- Riesgo de sesgo derivado de la composicion del dataset de entrenamiento, que no se documenta; los embeddings pueden infrarepresentar regiones del espacio quimico poco cubiertas.
- Dependencia de la calidad de los SMILES de entrada: moleculas mal canonizadas o invalidas pueden degradar los embeddings.
- Licencia MIT: permite uso comercial y modificacion, pero conviene revisar las dependencias del paquete y el paper para obligaciones de citacion academica.
- No se documentan limitaciones de contexto ni de idioma porque el modelo no opera sobre lenguaje natural.

## Enlaces

- Hugging Face: https://huggingface.co/molecularmodelinglab/SALSA
- Paper (AAAI 2024): https://doi.org/10.1609/aaai.v38i12.29221
- Repositorio GitHub: https://github.com/molecularmodelinglab/SALSA.git
- Cita: Kirchoff, K. E., Maxfield, T., Tropsha, A., & Gomez, S. M. (2024). SALSA: Semantically-Aware Latent Space Autoencoder. Proceedings of the AAAI Conference on Artificial Intelligence, 38(12), 13211-13219.
