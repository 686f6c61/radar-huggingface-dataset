# namuguru/graft-1b-skew

## Resumen

Graft-1b-skew es un artefacto de investigación publicado por el usuario namuguru en Hugging Face, etiquetado como crosscoder y sparse-autoencoder dentro del ámbito de la interpretabilidad de modelos y el análisis de dinámicas de entrenamiento. No se trata de un modelo generativo de lenguaje al uso, sino de un componente derivado (un crosscoder entrenado sobre representaciones internas de un modelo base de aproximadamente 1B de parámetros, a juzgar por el nombre) cuyo propósito es descomponer y comparar activaciones entre modelos o checkpoints para estudiar cómo evolucionan las features durante el entrenamiento.

El repositorio tiene un tamaño de 4,8 GB, lo que es coherente con un conjunto de pesos de crosscoder de tamaño medio, no con un LLM completo de 1B en precisión completa. Está asociado al dataset `namuguru/canopy-crosscoder`, lo que sugiere que fue entrenado sobre activaciones recolectadas en ese corpus. La licencia figura como "other" y el acceso está restringido (gated), por lo que es necesario aceptar condiciones en la plataforma antes de descargarlo.

Su relevancia es acotada pero específica: para investigadores que trabajan en interpretabilidad mecanicista, los crosscoders son una herramienta clave para alinear features entre modelos y detectar conceptos compartidos o divergentes. La ficha se limita a los datos públicos disponibles, que son escasos: no hay model card descriptiva, ni pipeline declarado, ni idiomas indicados, ni métricas publicadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Crosscoder / sparse autoencoder (según tags; detalles no disponibles) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (no es un modelo generativo) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | other (acceso restringido, requiere aceptar condiciones) |
| Formato de pesos | no disponible (repo de 4,8 GB; probablemente safetensors, sin confirmar) |

## Arquitectura y entrenamiento

La información pública solo permite afirmar que se trata de un crosscoder, una variante de sparse autoencoder diseñada para entrenar simultáneamente sobre activaciones de dos o más modelos (o checkpoints) y factorizar las representaciones en features latentes compartidas y específicas de cada modelo. El tag `training-dynamics` apunta a que el objetivo del artefacto es estudiar la evolución de features a lo largo del entrenamiento, probablemente comparando checkpoints tempranos y tardíos del modelo base de 1B referido en el nombre.

No se dispone de datos sobre el número de tokens de entrenamiento del crosscoder, la capa o capas del modelo base sobre las que se extrajeron activaciones, la dimensionalidad latente, el coeficiente de esparsidad (L1) utilizado, ni si hubo ajuste fino posterior. Tampoco se documenta la composición del dataset `namuguru/canopy-crosscoder` más allá de su existencia. Cualquier afirmación adicional sobre el proceso de entrenamiento sería especulativa.

## Capacidades

- Extracción y descomposición de features latentes a partir de activaciones internas de un modelo base de aproximadamente 1B de parámetros.
- Análisis comparativo de representaciones entre checkpoints o modelos (crosscoder), orientado a dinámicas de entrenamiento.
- Soporte para estudios de interpretabilidad mecanicista: identificación de features compartidas frente a específicas.
- No es un modelo generativo: no produce texto, no razona, no genera código ni matemáticas.
- Sin soporte de tool calling ni de function calling.
- Sin capacidades de agente ni de razonamiento multi-paso.
- Sin capacidades multilingües declaradas (no aplica como modelo de lenguaje).
- Sin modo thinking, visión ni audio.

## Casos de uso

- Estudio de dinámicas de entrenamiento: cargar el crosscoder junto con activaciones de checkpoints tempranos y tardíos del modelo base de 1B para medir qué features emergen, persisten o desaparecen durante el preentrenamiento. Es el caso de uso central implícito en el tag `training-dynamics`.
- Análisis de alineación entre modelos: entrenar o evaluar un crosscoder sobre dos modelos distintos para identificar conceptos representados de forma equivalente y detectar divergencias representacionales antes de transferir técnicas entre ellos.
- Auditoría de features en modelos pequeños: usar el crosscoder para localizar direcciones latentes asociadas a conceptos concretos en un modelo de 1B, útil en pipelines de interpretabilidad con presupuesto de cómputo limitado.
- Investigación de esparsidad: servir como referencia o baseline para comparar métricas de reconstrucción y esparsidad frente a SAEs estándar entrenados sobre el mismo modelo y dataset.
- Docencia y reproducción: material para cursos o talleres de interpretabilidad mecanicista en los que se quiera ilustrar el flujo completo de recolección de activaciones, entrenamiento de crosscoder y análisis de features.
- Detección de cambios tras ajuste fino: comparar activaciones pre y post fine-tuning (por ejemplo, tras SFT o DPO) para cuantificar qué features se modifican, usando el crosscoder como sonda.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con precisión; el repo ocupa 4,8 GB, por lo que los pesos en precisión original podrían caber en GPUs consumer con 8-12 GB de VRAM, pero el requisito real depende de la dimensionalidad del crosscoder y del tamaño de lote de activaciones, ambos no documentados.
- GPU recomendadas: no disponible. Para análisis de activaciones de un modelo de 1B en paralelo, una RTX 4090 (24 GB) o una A100 (40/80 GB) darían margen suficiente, pero es una estimación basada en el tamaño del modelo base, no en datos del autor.
- Cabe en GPU consumer: probablemente sí para el crosscoder en solitario; para el modelo base de 1B en fp16 se requieren al menos 2-3 GB adicionales más memoria para activaciones.
- Opciones de despliegue: no aplica vLLM, llama.cpp, Ollama ni TGI, al no ser un modelo generativo. El uso esperado es mediante scripts de PyTorch cargando los pesos del crosscoder.
- Latencia y throughput: no disponibles; no aplica en el sentido habitual de inferencia de LLM.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Acceso |
|---|---|---|---|---|---|
| namuguru/graft-1b-skew | Crosscoder / SAE | no disponible | no aplica | other | Restringido (gated) |
| SAEs públicos de interpretabilidad (p. ej. releases de Anthropic, OpenAI, EleutherAI) | Sparse autoencoder | Variable según capa y modelo base | no aplica | Variable (MIT, Apache-2.0, otras) | Público en la mayoría de casos |
| Crosscoders de investigación publicados por laboratorios académicos | Crosscoder | Variable | no aplica | Variable | Público o bajo petición |

No se dispone de datos de rendimiento del artefacto que permitan una comparación cuantitativa con alternativas. La comparación se limita a aspectos de disponibilidad y licencia.

## Limitaciones y advertencias

- Información pública mínima: no hay model card, ni descripción de arquitectura, ni métricas de reconstrucción o esparsidad, lo que impide evaluar su calidad técnica sin inspeccionar los pesos.
- Licencia "other" sin texto visible en la información proporcionada: es imprescindible revisar los términos exactos antes de cualquier uso, incluido el académico, y más aún el comercial.
- Acceso restringido (gated): requiere aceptar condiciones en Hugging Face; la disponibilidad puede revocarse.
- No es un modelo de lenguaje: no debe emplearse para generación de texto, razonamiento, código ni tareas de agente.
- Sesgos: no aplica directamente, pero los features aprendidos heredan los sesgos del modelo base y del dataset de activaciones, ambos no documentados.
- Riesgo de alucinación: no aplica como modelo generativo; el riesgo equivalente es interpretar features latentes como conceptos semánticos sin validación causal.
- Sin garantías de mantenimiento: 0 descargas y 0 likes en el momento de la consulta, lo que sugiere un artefacto de investigación personal sin soporte comunitario.
- Fecha de creación futura (2026-12-11) en los metadatos, posiblemente un error de la plataforma o del autor; conviene verificar la integridad del repo antes de usarlo en producción.

## Enlaces

- Hugging Face: https://huggingface.co/namuguru/graft-1b-skew
- Dataset asociado: https://huggingface.co/datasets/namuguru/canopy-crosscoder
- No se han encontrado papers, blogs, repos ni demos adicionales en la información disponible.
