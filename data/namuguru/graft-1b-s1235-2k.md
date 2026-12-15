# namuguru/graft-1b-s1235-2k

## Resumen

`namuguru/graft-1b-s1235-2k` es un artefacto de investigación publicado en Hugging Face por el usuario `namuguru`, etiquetado como crosscoder y sparse autoencoder (SAE) orientado a interpretabilidad y dinámica de entrenamiento. No es un modelo de lenguaje generativo al uso, sino un componente de análisis que, por su nomenclatura (`graft-1b`, `s1235`, `2k`), parece corresponder a un crosscoder entrenado sobre representaciones internas de un modelo base de aproximadamente 1.000 millones de parámetros, en un checkpoint o paso concreto (posiblemente el paso 1235) y con una anchura de diccionario de 2.000 características.

El repositorio ocupa 2,3 GB y está asociado al dataset `namuguru/canopy-crosscoder`, lo que sugiere que forma parte de un proyecto más amplio de extracción y comparación de características entre modelos o capas. Su relevancia actual reside en el auge de las técnicas de interpretabilidad mecanicista (SAEs, crosscoders, transcoders) para auditar modelos abiertos, comparar representaciones entre checkpoints y estudiar cómo evolucionan las características durante el entrenamiento.

La información pública disponible es muy limitada: el acceso está restringido (gated), no se declaran idiomas, no hay pipeline asignado y no se han publicado resultados de benchmarks ni una model card descriptiva en los metadatos proporcionados. Esta ficha refleja únicamente lo verificable y marca explícitamente como "no disponible" todo aquello que no consta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Crosscoder / sparse autoencoder (SAE) para interpretabilidad; arquitectura del modelo base subyacente no disponible |
| Parametros totales | no disponible (tamano del repositorio: 2,3 GB) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | other (acceso restringido, requiere aceptar condiciones en Hugging Face) |
| Formato de pesos | no disponible (el tamano del repo sugiere pesos en formato binario estándar de PyTorch/safetensors, pero no se confirma) |

## Arquitectura y entrenamiento

Los tags del repositorio indican explícitamente `crosscoder`, `sparse-autoencoder`, `interpretability` y `training-dynamics`. Un crosscoder es una variante de sparse autoencoder diseñada para entrenar simultáneamente sobre las activaciones de dos o más modelos (o de dos checkpoints del mismo modelo), de modo que las características aprendidas capturen representaciones compartidas y específicas de cada uno. Esto encaja con el sufijo `s1235`, que probablemente identifica un paso de entrenamiento concreto, y con el prefijo `graft-1b`, que apunta a un modelo base de alrededor de 1.000 millones de parámetros.

El sufijo `2k` suele indicar el número de características del diccionario (2.000 latentes) o una ventana de contexto de 2.000 tokens; no se puede determinar cuál de las dos interpretaciones es la correcta con la información disponible. El dataset asociado, `namuguru/canopy-crosscoder`, sugiere que las activaciones de entrenamiento provienen de un proyecto denominado "canopy". No se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset, el uso de RLHF/DPO (irrelevante en un SAE) ni innovaciones técnicas adicionales como decodificación especulativa o atención lineal.

## Capacidades

- Extracción de características interpretables a partir de activaciones internas de un modelo base (presumiblemente de ~1B de parámetros).
- Análisis comparativo de representaciones entre checkpoints o modelos mediante la formulación crosscoder.
- Estudio de dinámica de entrenamiento: seguimiento de la evolución de características a lo largo de pasos de entrenamiento (el sufijo `s1235` apunta a esta funcionalidad).
- No es un modelo generativo: no produce texto, código ni respuestas.
- Soporte de tool calling / function calling: no disponible (no aplica a un SAE).
- Soporte de agentes y razonamiento multi-paso: no disponible (no aplica).
- Capacidades multilingües: no disponibles.
- Capacidades especiales: ninguna declarada más allá del propio análisis de interpretabilidad.

## Casos de uso

- Auditoría de representaciones internas: cargar el crosscoder junto con las activaciones del modelo base para identificar qué características se activan ante entradas concretas y detectar sesgos o comportamientos indeseados antes de desplegar el modelo.
- Comparación entre checkpoints: usar la formulación crosscoder para medir qué características aparecen, desaparecen o se transforman entre el paso 1235 y otros pasos, lo que permite estudiar la dinámica de entrenamiento y detectar fases de aprendizaje.
- Investigación en interpretabilidad mecanicista: servir como componente reutilizable en pipelines de análisis de circuitos y características, integrable con librerías tipo SAELens o TransformerLens si el formato de pesos es compatible.
- Detección de características específicas de dominio: entrenar o consultar el diccionario para localizar latentes asociados a conceptos concretos (código, matemáticas, entidades) y monitorizar su activación en producción.
- Análisis de transferencia entre modelos: si el crosscoder se entrenó sobre dos modelos distintos, permite estudiar qué representaciones son compartidas y cuáles son idiosincrásicas, útil para decidir destilación o ajuste fino.
- Docencia y reproducción de experimentos: como artefacto de 2,3 GB con acceso gated, puede emplearse en cursos o talleres de interpretabilidad para reproducir la extracción de características sobre un modelo de ~1B.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. Al tratarse de un crosscoder/SAE, las métricas habituales (MMLU, HumanEval, GSM8K) no aplican; en su lugar se usarían métricas propias de SAEs como L0 (número medio de características activas), varianza explicada, pérdida de reconstrucción o fracción de características muertas, ninguna de las cuales consta en los metadatos proporcionados.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita. El repositorio ocupa 2,3 GB, por lo que cargar los pesos del crosscoder requiere al menos ~3 GB de VRAM en precisión nativa; a ello hay que sumar la memoria necesaria para las activaciones del modelo base (~1B de parámetros), que en fp16 ronda los 2-3 GB adicionales.
- GPU recomendadas: no disponibles. Por el tamaño, un crosscoder de este tipo cabría en GPUs consumer como RTX 3090, RTX 4090 o RTX A6000 si se ejecuta junto a un modelo base de ~1B cuantizado; para el modelo base en precisión completa se recomendarían A100 40 GB o H100.
- Cabe en consumer GPU: previsiblemente sí (RTX 3090/4090 con 24 GB) si se combina con el modelo base en fp16 o cuantizado, aunque no hay confirmación oficial.
- Opciones de despliegue: no disponibles. Al no ser un modelo generativo, no aplican vLLM, llama.cpp, Ollama ni TGI; el despliegue típico sería mediante scripts de PyTorch o librerías de interpretabilidad (SAELens, TransformerLens), sin confirmación en la información proporcionada.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de información suficiente para establecer una comparativa rigurosa con otros crosscoders o SAEs publicados (por ejemplo, los del proyecto Gemma Scope, los SAEs de Llama o los crosscoders de Anthropic). La tabla siguiente recoge únicamente los datos verificables de este artefacto y marca como "no disponible" las alternativas, al no haberse proporcionado datos de ellas en la búsqueda.

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| namuguru/graft-1b-s1235-2k | Crosscoder / SAE | no disponible (repo 2,3 GB) | no disponible | other (gated) | Hugging Face, acceso restringido |
| Alternativas de la misma categoría | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Acceso restringido: el repositorio es gated y requiere aceptar condiciones en Hugging Face, lo que limita su uso inmediato y su reproducibilidad.
- Licencia "other": no se especifican los términos exactos; es imprescindible revisar el acuerdo de acceso antes de cualquier uso comercial o redistribución.
- Ausencia de model card descriptiva: no se documentan el modelo base, la capa o capas analizadas, el número de características, el dataset de activaciones ni las métricas de entrenamiento, lo que dificulta la reproducibilidad.
- No es un modelo generativo: no debe emplearse para generación de texto, código, razonamiento ni tareas de visión; cualquier expectativa de ese tipo es un error de uso.
- Ambigüedad en la nomenclatura: `2k` puede referirse al número de características o a una ventana de contexto; `s1235` sugiere un paso de entrenamiento, pero no se confirma.
- Riesgo de alucinación: no aplica en el sentido habitual, pero sí existe riesgo de interpretaciones erróneas de las características extraídas si no se validan con experimentos de activación controlados.
- Sesgos: los sesgos heredados del modelo base subyacente pueden reflejarse en las características aprendidas, pero no se documentan.
- Idiomas: no disponibles; no se puede asumir cobertura multilingüe.
- Sin benchmarks: no hay métricas publicadas de calidad de reconstrucción ni de interpretabilidad, por lo que no se puede evaluar su rendimiento frente a alternativas.

## Enlaces

- Hugging Face: https://huggingface.co/namuguru/graft-1b-s1235-2k
- Dataset asociado: https://huggingface.co/datasets/namuguru/canopy-crosscoder (referenciado en los tags; no se ha verificado su contenido)
