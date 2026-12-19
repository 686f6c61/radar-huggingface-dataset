# namuguru/graft-maple-1b

## Resumen

`namuguru/graft-maple-1b` es un repositorio alojado en Hugging Face por el usuario `namuguru` que, por sus etiquetas (`crosscoder`, `sparse-autoencoder`, `interpretability`, `training-dynamics`) y su dataset asociado (`namuguru/canopy-crosscoder`), no parece ser un modelo de lenguaje generativo al uso, sino un artefacto orientado a interpretabilidad mecanística: probablemente pesos de un crosscoder o sparse autoencoder entrenado sobre las activaciones de un modelo base de aproximadamente 1.000 millones de parámetros (de ahí el sufijo `1b`). El repositorio ocupa 4,8 GB y está sujeto a acceso restringido (gated), por lo que su descarga requiere aceptar condiciones en Hugging Face.

La relevancia de este tipo de artefactos radica en que permiten descomponer representaciones internas de redes neuronales en características interpretables y estudiar dinámicas de entrenamiento, un área activa en investigación de seguridad y alineamiento. Sin embargo, la información pública disponible es mínima: no se especifica pipeline, idiomas, arquitectura del modelo subyacente ni resultados de evaluación, y la licencia figura como `other` sin detalle de términos.

Dado que el repositorio no documenta especificaciones técnicas del modelo base ni del propio crosscoder, esta ficha refleja únicamente lo verificable en los metadatos y marca explícitamente como "no disponible" todo aquello que no consta.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | No disponible (etiquetas sugieren crosscoder / sparse autoencoder sobre un modelo base de ~1B) |
| Parámetros totales | No disponible (el sufijo `1b` sugiere 1.000 millones en el modelo subyacente, no confirmado) |
| Parámetros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible |
| Idiomas soportados | No disponible |
| Licencia | other (términos no detallados en la información disponible) |
| Formato de pesos | No disponible (tamaño de repo: 4,8 GB) |

## Arquitectura y entrenamiento

No se ha publicado información sobre la arquitectura en la información disponible. Las etiquetas del repositorio (`crosscoder`, `sparse-autoencoder`, `interpretability`, `training-dynamics`) apuntan a que el artefacto es un crosscoder o sparse autoencoder entrenado para analizar representaciones internas de un modelo de lenguaje, y el dataset asociado `namuguru/canopy-crosscoder` sugiere que se empleó un corpus específico de activaciones o textos para su entrenamiento. No consta el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de ajuste como RLHF o DPO.

Tampoco se documentan innovaciones técnicas concretas (decodificación especulativa, atención lineal, etc.) ni detalles sobre el modelo base sobre el que se extrajeron las activaciones. El tamaño del repositorio (4,8 GB) es compatible con pesos de un crosscoder de tamaño medio o con un modelo de ~1B en precisión reducida, pero no permite inferir la arquitectura con rigor.

## Capacidades

- No disponible: el repositorio no documenta capacidades de generación de texto, razonamiento, código, matemáticas ni visión.
- No disponible: no consta soporte de tool calling ni function calling.
- No disponible: no consta soporte de agentes ni razonamiento multi-paso.
- No disponible: no consta soporte multilingüe.
- Por las etiquetas, el artefacto está orientado a interpretabilidad mecanística (análisis de características y dinámicas de entrenamiento), no a inferencia generativa directa.

## Casos de uso

- Análisis de interpretabilidad mecanística: usar el crosscoder para descomponer activaciones de un modelo base de ~1B en características interpretables y estudiar qué representaciones codifica cada capa. Es el uso natural dado el etiquetado del repositorio.
- Estudio de dinámicas de entrenamiento: comparar las características aprendidas en distintos checkpoints para identificar cómo evolucionan las representaciones durante el entrenamiento, aprovechando la etiqueta `training-dynamics`.
- Investigación en seguridad y alineamiento: localizar características asociadas a comportamientos indeseados (sesgo, toxicidad, sycophancy) para auditar el modelo base antes de su despliegue.
- Reproducción de experimentos de sparse autoencoders: servir como referencia o punto de partida para equipos que entrenan sus propios crosscoders sobre modelos de escala similar, comparando hiperparámetros y correlaciones de características.
- Docencia y formación: ilustrar en cursos de interpretabilidad cómo se estructura un crosscoder y cómo se inspeccionan sus características, siempre que se acepten las condiciones de acceso.
- Auditoría de modelos internos: en un entorno corporativo, aplicar el crosscoder a un modelo propio de ~1B para identificar características activas en dominios sensibles (datos personales, código propietario) antes de publicar pesos o desplegar en producción.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible. El tamaño del repositorio (4,8 GB) sugiere que la inferencia o el análisis de características puede requerir del orden de 6-10 GB de VRAM si se carga en FP16, pero no consta confirmación.
- GPU recomendadas: no disponible. Para un artefacto de este tamaño, GPUs consumer como RTX 3090 o RTX 4090 (24 GB) serían suficientes en principio, pero no hay datos publicados que lo confirmen.
- Cabe en GPU consumer: probablemente sí en GPUs de 24 GB, no confirmado.
- Opciones de despliegue: no disponible. No consta compatibilidad con vLLM, llama.cpp, Ollama ni TGI; al tratarse presumiblemente de un crosscoder, el despliegue típico sería mediante scripts de análisis en PyTorch.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No disponible: no se han identificado en la información proporcionada modelos comparables de la misma categoría (crosscoders o sparse autoencoders públicos) con los que establecer una comparación rigurosa.

## Limitaciones y advertencias

- Acceso restringido (gated): la descarga requiere aceptar condiciones en Hugging Face, lo que puede limitar la reproducibilidad y el uso en entornos automatizados.
- Licencia `other` sin términos detallados: no se puede asumir uso comercial libre; es necesario revisar las condiciones del repositorio antes de cualquier despliegue.
- Documentación insuficiente: no constan arquitectura del modelo base, idiomas, contexto ni benchmarks, lo que impide evaluar su idoneidad para producción.
- Riesgo de alucinación: no aplica directamente si el artefacto no es generativo, pero no se puede descartar sin más información.
- Sesgos conocidos: no disponible.
- Limitaciones de contexto o idioma: no disponible.
- Advertencia de producción: por la falta de documentación y el acceso restringido, no se recomienda su uso en pipelines productivos sin una validación previa y sin aclarar los términos de licencia.

## Enlaces

- Hugging Face: https://huggingface.co/namuguru/graft-maple-1b
- Dataset asociado: https://huggingface.co/datasets/namuguru/canopy-crosscoder
