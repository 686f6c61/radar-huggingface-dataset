# egolearn/babycl-resnext50-walkingtours-supcon-seed1337

## Resumen

BabyCL on WalkingTours es un modelo de extraccion de caracteristicas visuales basado en una red ResNeXt-50, desarrollado por la organizacion EgoLearn. Aprende representaciones de imagen mediante aprendizaje autosupervisado combinando discriminacion de instancias con NT-Xent y aprendizaje contrastivo supervisado (SupCon) a nivel de segmento global. El modelo esta disenado para investigacion sobre representaciones aprendidas a partir de experiencia visual egocentrica, y no dispone de codificador de texto.

El export contiene los pesos y los metadatos de construccion necesarios para cargar el modelo en el framework EgoLearn. Con aproximadamente 32 millones de parametros y un repositorio de 0,1 GB, es un modelo compacto orientado a extraccion de caracteristicas, no a generacion. Su relevancia radica en el estudio de representaciones visuales obtenidas de flujos de datos en streaming (WalkingTours) con tecnicas contrastivas, un area de investigacion activa en vision egocentrica y aprendizaje continuo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ResNeXt-50 (red convolucional) |
| Parametros totales | 31.965.376 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de vision, sin contexto textual) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de vision, sin codificador de texto) |
| Licencia | no disponible |
| Formato de pesos | safetensors (acompanado de model.json y checksums.sha256) |

## Arquitectura y entrenamiento

El modelo emplea una columna vertebral ResNeXt-50 que produce caracteristicas de imagen, junto con una cabeza de proyeccion de segmento separada que genera embeddings de 128 dimensiones. El entrenamiento combina dos objetivos: discriminacion de instancias con perdida NT-Xent y aprendizaje contrastivo supervisado (SupCon) a nivel de segmento global, con temperatura de 0,2. Cada perdida activa tiene un peso de 0,5.

El entrenamiento se realizo sobre el conjunto WalkingTours con semilla 1337, siguiendo el orden de flujo seleccionado, con replay y ocho actualizaciones remuestreadas por segmento admitido. El checkpoint guardado corresponde al paso de optimizador 3.616. La exportacion excluye fotogramas de entrenamiento, transcripciones, vocabulario, estado del optimizador y buffers de replay.

## Capacidades

- Extraccion de caracteristicas de imagen mediante ResNeXt-50.
- Generacion de embeddings de segmento de 128 dimensiones a traves de la cabeza de proyeccion.
- Aprendizaje de representaciones autosupervisado (NT-Xent) y contrastivo supervisado (SupCon).
- Procesamiento de flujos de datos en streaming con mecanismo de replay.
- No dispone de codificador de texto ni de capacidades de generacion de texto.
- No realiza clasificacion semantica de objetos: la cabeza de proyeccion no predice clases.

## Casos de uso

- Investigacion en representaciones visuales egocentricas: el modelo sirve como extractor de caracteristicas para estudiar como se forman representaciones a partir de experiencia visual en primera persona, comparando distintas semillas y configuraciones de entrenamiento.
- Aprendizaje continuo y en streaming: su entrenamiento con replay y actualizaciones remuestreadas por segmento lo hace adecuado para experimentos sobre olvido catastrofico y retencion de conocimiento en flujos de datos secuenciales.
- Evaluacion de metodos contrastivos: permite comparar NT-Xent frente a SupCon en tareas de recuperacion de imagenes o agrupamiento, usando los embeddings de 128 dimensiones como entrada para clasificadores lineales o metricas de similitud.
- Extraccion de caracteristicas para tareas downstream: las caracteristicas de imagen pueden alimentar clasificadores, detectores o sistemas de recuperacion en pipelines de vision por computador.
- Reproducibilidad experimental: al incluir semilla, procedencia y checksums SHA-256, el export facilita la replicacion de experimentos en entornos de investigacion.
- Analisis de segmentacion de video egocentrico: los embeddings de segmento permiten agrupar y comparar segmentos de un recorrido (WalkingTours) para tareas de resumen o recuperacion de momentos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica que solo se reporta validacion de exportacion: todos los tensores exportados coinciden con el checkpoint fuente, contienen valores finitos y cargan con la arquitectura registrada. Una pasada forward sobre una imagen sintetica produce caracteristicas de imagen y proyecciones de segmento finitas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con ~32 millones de parametros en precision completa (fp32) el modelo ocupa aproximadamente 128 MB de pesos, por lo que cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con al menos ~1 GB de VRAM es suficiente; no se requieren aceleradores de datacenter (A100, H100) para inferencia.
- Cabe en GPU consumer: si, practicamente en cualquier GPU moderna (RTX 3060, RTX 4090, etc.) e incluso en CPU.
- Opciones de despliegue: carga mediante el framework EgoLearn (`load_model`), con Python 3.12 o superior y la extra `train` instalada. No se documentan integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables de la misma categoria ni datos de rendimiento que permitan establecer una comparativa cuantitativa.

## Limitaciones y advertencias

- El modelo no tiene codificador de texto y no genera texto; es exclusivamente un extractor de caracteristicas visuales.
- La cabeza de proyeccion de segmento no predice clases semanticas de objetos; no debe usarse como clasificador.
- No se han publicado puntuaciones de benchmarks, por lo que no hay evidencia cuantitativa de rendimiento frente a alternativas.
- La licencia no esta disponible; antes de cualquier uso comercial debe verificarse con el autor.
- El export excluye datos de entrenamiento, transcripciones, vocabulario, estado del optimizador y buffers de replay, lo que limita la reproduccion completa del entrenamiento.
- El modelo esta orientado a investigacion; su uso en produccion requeriria validacion adicional.
- Se recomienda registrar el commit del repositorio al usar los pesos en experimentos, segun indica la model card.
- Riesgo de sesgos: no disponible; depende de la composicion del conjunto WalkingTours, no detallada en la informacion proporcionada.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/egolearn/babycl-resnext50-walkingtours-supcon-seed1337
- Organizacion EgoLearn: https://huggingface.co/egolearn
