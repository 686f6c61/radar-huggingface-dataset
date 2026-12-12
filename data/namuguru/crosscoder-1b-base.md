# namuguru/crosscoder-1b-base

## Resumen

Crosscoder-1b-base es un crosscoder (también denominado sparse autoencoder entre capas) publicado por el usuario namuguru en Hugging Face. Un crosscoder es una herramienta de interpretabilidad mecanicista que aprende representaciones dispersas compartidas entre las activaciones internas de dos o más modelos, o entre dos checkpoints del mismo modelo, con el objetivo de identificar qué características latentes son comunes y cuáles divergen. A diferencia de un modelo generativo, este artefacto no produce texto: se entrena sobre activaciones extraídas de modelos base para descomponerlas en un diccionario de features interpretables.

El nombre del repositorio sugiere un tamaño de aproximadamente 1000 millones de parámetros en el crosscoder, y los tags indican un enfoque orientado al estudio de dinámicas de entrenamiento (training-dynamics), es decir, comparar cómo evolucionan las representaciones internas a lo largo de un entrenamiento o entre modelos relacionados. El repositorio ocupa 4,8 GB y está asociado a un dataset propio, namuguru/canopy-crosscoder, que presumiblemente contiene las activaciones o los datos de entrenamiento utilizados.

La relevancia de este tipo de artefactos es creciente en el campo de la interpretabilidad: permiten auditar modelos de lenguaje a nivel de feature, detectar representaciones espurias, comparar modelos de distinta escala y estudiar la estabilidad de características durante el entrenamiento. No obstante, la información pública disponible sobre este repositorio concreto es muy limitada: no hay model card descriptiva accesible, cero descargas y el acceso está restringido (gated).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Crosscoder (sparse autoencoder entre capas); detalles de capas y anchura no disponibles |
| Parametros totales | Aproximadamente 1000 millones (inferido del nombre "1b"; cifra exacta no disponible) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible (no es un modelo de contexto; opera sobre activaciones) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (no genera texto) |
| Licencia | other (términos personalizados; requiere aceptar condiciones en Hugging Face) |
| Formato de pesos | No disponible (repo de 4,8 GB; probablemente safetensors, sin confirmar) |

## Arquitectura y entrenamiento

La arquitectura corresponde a un crosscoder, una variante de sparse autoencoder diseñada para operar sobre activaciones de dos fuentes simultáneamente. En lugar de reconstruir las activaciones de una única capa de un único modelo, el crosscoder aprende un diccionario compartido de features y codificadores/decodificadores específicos por fuente, de modo que cada feature puede clasificarse como compartida entre ambas fuentes o exclusiva de una de ellas. El tag training-dynamics indica que el caso de uso previsto es comparar representaciones entre checkpoints o entre modelos, y no solo entre modelos distintos.

No se dispone de información sobre el número de tokens de activación utilizados en el entrenamiento, la composición del dataset namuguru/canopy-crosscoder, la función de pérdida exacta (L1 sobre activaciones, pérdida de reconstrucción, regularización de dispersión), ni si se aplicaron técnicas como feature resampling o dead-feature resampling. Tampoco hay datos sobre la capa o capas de los modelos fuente de los que se extrajeron las activaciones, ni sobre la tasa de dispersión (L0) objetivo. Toda esta información se considera no disponible.

## Capacidades

- Extracción de features dispersas a partir de activaciones internas de modelos de lenguaje.
- Identificación de features compartidas y exclusivas entre dos fuentes de activaciones (modelos o checkpoints).
- Análisis de dinámicas de entrenamiento: seguimiento de la evolución de features a lo largo de checkpoints.
- Soporte para estudios de interpretabilidad mecanicista (circuitos, features monossemánticas, superposition).
- No soporta generación de texto, tool calling, agentes ni razonamiento multi-step: es un artefacto de análisis, no un modelo generativo.
- Capacidades multilingües: no aplica directamente; depende de los modelos fuente sobre los que se entrenó.
- No dispone de modo thinking, visión ni audio.

## Casos de uso

- Auditoría de features entre checkpoints: entrenar o cargar el crosscoder sobre activaciones de dos checkpoints de un mismo modelo para identificar qué features emergen, desaparecen o se estabilizan durante el entrenamiento, lo que ayuda a diagnosticar inestabilidades y fases de formación de capacidades.
- Comparación entre modelos de distinta escala: usar el crosscoder para alinear features de un modelo pequeño y uno grande y determinar qué representaciones son universales y cuáles específicas de escala, útil para estudiar transferencia y destilación.
- Detección de features espurias o de atajo: analizar qué features se activan ante datos de sesgo o contaminación y si son compartidas entre modelos, como paso previo a mitigaciones.
- Investigación de superposition: medir cuántas features activas se necesitan para reconstruir activaciones con una pérdida dada, informando sobre la densidad de representaciones en el modelo fuente.
- Análisis de estabilidad de circuitos: combinar el crosscoder con técnicas de attribution para verificar si un circuito identificado en un checkpoint persiste en otro, relevante para interpretabilidad comparada.
- Docencia y reproducción de experimentos de interpretabilidad: servir como artefacto de referencia para cursos o papers que necesiten un crosscoder preentrenado sobre un dataset de activaciones concreto (canopy-crosscoder), evitando reentrenar desde cero.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con aproximadamente 1000 millones de parámetros, en fp16 serían unos 2 GB de pesos; en fp32 unos 4 GB. La VRAM real depende del tamaño de las activaciones de entrada y del lote, no disponibles.
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM debería poder cargar los pesos en fp16; para procesar lotes grandes de activaciones se recomienda A100 o H100.
- Cabe en GPU de consumo: probablemente sí en RTX 3060 12 GB, RTX 4070, RTX 4090, siempre que el lote de activaciones sea moderado; sin confirmar por falta de datos.
- Opciones de despliegue: no se documentan; al ser un artefacto de análisis, lo habitual sería cargarlo con PyTorch o safetensors y ejecutar el forward manualmente. No aplican vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tipo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| namuguru/crosscoder-1b-base | ~1B (inferido) | No aplica | Crosscoder | other (gated) | Restringida |
| Crosscoders de Anthropic (papers) | No disponible | No aplica | Crosscoder | No disponible | No publicados como pesos |
| Sparse autoencoders de código abierto (p. ej. SAELens) | Variable | No aplica | SAE | Variable | Pública |
| Modelos generativos de ~1B (Llama, Qwen) | ~1B | 4k-32k | Transformer | Variable | Pública |

La comparación directa es limitada: no existen muchos crosscoders publicados con pesos abiertos y la información sobre este repositorio concreto es escasa. Los SAE de una sola fuente (SAELens y similares) son la alternativa metodológica más cercana, pero no capturan features compartidas entre dos fuentes.

## Limitaciones y advertencias

- Acceso restringido (gated): es necesario aceptar condiciones en Hugging Face antes de descargar; la licencia "other" puede imponer restricciones adicionales al uso comercial o a la redistribución.
- Ausencia de model card: no hay documentación pública sobre capas fuente, dataset de activaciones, hiperparámetros ni métricas de reconstrucción, lo que dificulta la reproducibilidad.
- Cero descargas y cero likes: no hay evidencia de validación por parte de la comunidad.
- Los crosscoders heredan los sesgos de los modelos fuente; cualquier conclusión sobre features debe interpretarse con cautela.
- Riesgo de features muertas o poco interpretables si el entrenamiento no aplicó resampling; no confirmado.
- No es un modelo generativo: no debe evaluarse con benchmarks de texto (MMLU, HumanEval, GSM8K).
- La fecha de creación indicada (2026-12-11) es futura respecto a la mayoría de referencias; verificar la autenticidad y el estado del repositorio antes de usarlo en producción o investigación.

## Enlaces

- Hugging Face: https://huggingface.co/namuguru/crosscoder-1b-base
- Dataset asociado: https://huggingface.co/datasets/namuguru/canopy-crosscoder
- No se han encontrado papers, blogs, repositorios ni demos adicionales en la información disponible.
