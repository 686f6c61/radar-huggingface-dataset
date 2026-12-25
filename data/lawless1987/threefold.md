# Lawless1987/threefold

## Resumen

Threefold (L-lens) es un aparato experimental de observabilidad y trazabilidad para IA publicado por el usuario Lawless1987 en Hugging Face bajo licencia Apache 2.0. No es un modelo de lenguaje entrenado, sino un conjunto de herramientas y artefactos que enlazan tres elementos bajo una misma identidad de tarea (`task_id`): mediciones mecanicistas obtenidas con el Jacobian Lens (JLens) de Anthropic, una memoria estructurada persistente (Covenant) y un registro de ejecución append-only (Tombstone). El repositorio no contiene pesos de modelo; el sujeto de observación por defecto es GPT-2 small (`openai-community/gpt2`), ejecutado sin modificaciones a través de la librería upstream `anthropics/jacobian-lens`.

El problema que aborda es la ausencia de trazabilidad verificable en flujos de agentes: cada tarea completada dispara obligatoriamente las tres patas (Tombstone, Covenant y Lens) y falla si alguna no se ejecuta o si los artefactos no coinciden entre sí (`triad/verify_triad.py`). La capa L-lens consume una captura de JLens, calcula hashes SHA-256 de las matrices crudas, deriva resúmenes y empaqueta todo en `llens.json`. Es relevante en el contexto de interpretabilidad mecanicista reproducible, ya que permite comparar la readout del Jacobian Lens frente al logit-lens vanilla y frente a los logits finales del modelo en cada capa y posición de token.

La ficha del repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y no declara pipeline, idiomas ni parámetros de modelo. Toda la información disponible proviene de la model card y de los enlaces que esta cita.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No aplica: es un framework de observabilidad, no un modelo. El sujeto por defecto es GPT-2 small (transformer decoder-only) |
| Parametros totales | No disponible (el repositorio no contiene pesos) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | No aplica; artefactos en JSON, `.npz` (NumPy) y `.pt` (lente JLens) |

## Arquitectura y entrenamiento

Threefold no entrena ningún modelo. Su arquitectura de software se organiza en tres patas ligadas por un `task_id` común: Tombstone (registro append-only en `tombstone/tombstone.md` o `$TOMBSTONE_LOG`, con notas que incluyen `task_id`, `jlens_capture_sha256` y `llens_sha256`), Covenant (memorias estructuradas gestionadas por `ai_memory_system` del proyecto `LAWLESS1987/covenant`, con entradas `task-<id>`, `jlens-<id>` y `llens-<id>` bajo `AI_MEMORY_ROOT`) y Lens. No existe ruta de degradación: si una pata falla o las tres no concuerdan, la tríada se considera fallida. La autoobservación no es una pata de la tríada.

La pata Lens ejecuta el Jacobian Lens de Anthropic (`jlens.JacobianLens.apply`) mediante `jlens_snapshot.py` y produce `runs/<id>/jlens_snapshot.json`, `jlens_raw.npz`, `jlens_vocab.json` y `llens.json`. La técnica upstream transporta linealmente un vector del residual stream en la capa `l` y una posición de token al espacio de la capa final mediante el Jacobiano medio entrada-salida `J_l = E[∂h_final/∂h_l]` ajustado sobre un corpus de texto, y decodifica el resultado con el unembedding del propio modelo. La captura lee todas las capas ajustadas (las 11 capas 0–10 de GPT-2 small, más la capa 11 de salida) y todas las posiciones de token, guardando el top 10 de tokens por celda (posición, capa) para tres readouts: Jacobian-lens, logit-lens vanilla y logits finales del modelo. El `.npz` contiene únicamente valores copiados de las salidas upstream con `torch.topk`; los hashes de tensores completos (aproximadamente 24 MB por capa con 120 tokens) se almacenan en la sección separada `llens_capture_time`.

## Capacidades

- Auditoría reproducible de mediciones mecanicistas mediante hashes SHA-256 de cada array crudo, de cada tensor completo y del vocabulario.
- Comparación directa entre el Jacobian Lens, el logit-lens vanilla y los logits finales del modelo en las mismas celdas (capa, posición).
- Registro append-only de ejecuciones con sellado de tiempo UTC, duración de carga del modelo, tiempos de `apply_jacobian` y `apply_baseline`, y entorno de ejecución (Python, Torch, Transformers, NumPy, plataforma, número de hilos y semilla).
- Persistencia de memorias estructuradas a través de Covenant, enlazadas al `task_id` y a los digestos de las mediciones.
- Verificación de integridad de la tríada mediante `triad/verify_triad.py`.
- Soporte de inspección de tokens decodificados vía `python llens.py show`, que imprime la vista de tokenizador de los ids (etiquetada explícitamente como vista de tokenizador y no como medición).
- No dispone de generación de texto, tool calling, agentes ni capacidades multilingües propias, por ser un framework de observabilidad.

## Casos de uso

- Trazabilidad de flujos de agentes: asigna un `task_id` único a cada tarea completada y obliga a que Tombstone, Covenant y Lens se ejecuten; si los digestos no coinciden, `verify_triad.py` marca la tríada como fallida, permitiendo auditar qué tareas tienen evidencia completa y cuáles no.
- Auditoría de reproducibilidad experimental: al registrar `subject_model.revision` (commit del Hub), `lens.sha256`, `upstream.vcs_commit` y el entorno completo (versiones de Python, Torch, Transformers, semilla), es posible reproducir exactamente una captura de interpretabilidad meses después.
- Comparación metodológica de técnicas de interpretabilidad: la captura incluye de forma simultánea el readout con Jacobian Lens y el baseline de logit-lens en las mismas 11 capas y posiciones, lo que permite medir cuánto aporta el transporte jacobiano frente al simple unembedding.
- Detección de deriva en lentes y corpus: los hashes de `lens.sha256`, `vocab_sha256` y de los arrays crudos permiten alertar si un lente o un tokenizador cambian entre ejecuciones, invalidando comparativas históricas.
- Memoria de largo plazo en pipelines de IA: Covenant almacena entradas `task-<id>`, `jlens-<id>` y `llens-<id>` bajo `AI_MEMORY_ROOT`, de modo que una ejecución futura puede recuperar las mediciones pasadas asociadas a una tarea concreta.
- Forense de decisiones en producción: ante una salida inesperada de un agente, el registro Tombstone más la captura de JLens permiten inspeccionar qué tokens se predisponía a predecir el sujeto GPT-2 small en cada capa ante el texto de la tarea, sin afirmar nada sobre intención o creencias.
- Formación e investigación en interpretabilidad mecanicista: el pipeline (`jlens_snapshot.py`, `llens.py`) sirve como base reproducible para experimentos docentes o artículos, dado que los artefactos son JSON y `.npz` inspeccionables y los digestos permiten verificar resultados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no aplica al framework en sí; depende del sujeto configurado. Con el sujeto por defecto (GPT-2 small, 117 M parámetros), la inferencia y el cálculo de la lente caben holgadamente en VRAM de 4 GB o inferior.
- GPU recomendadas: cualquier GPU con soporte CUDA o incluso CPU para GPT-2 small; no disponible para sujetos mayores por no documentarse.
- Consumer GPU: sí, GPT-2 small cabe en cualquier GPU de gama media o baja; el repositorio no documenta soporte para modelos de mayor tamaño.
- Opciones de despliegue: no se documenta vLLM, llama.cpp, Ollama ni TGI. La ejecución es mediante Python con Torch y Transformers, invocando `jlens_snapshot.py` y `llens.py` directamente.
- Latencia y throughput: el código registra `model_load_s`, `apply_jacobian_s`, `apply_baseline_s` y `total_s` por ejecución, pero no se publican valores concretos. Como referencia de tamaño, la model card cita unos 24 MB por capa de tensores completos con 120 tokens.

## Comparativa con modelos similares

No disponible. Threefold es una herramienta de observabilidad e interpretabilidad, no un modelo de lenguaje, y no se identifican en la información proporcionada proyectos comparables con los mismos tres componentes enlazados por `task_id`. El único referente upstream documentado es `anthropics/jacobian-lens` (Apache 2.0) y `covenant` (`LAWLESS1987/covenant`), que son componentes de Threefold y no alternativas.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no contiene pesos, no genera texto y no debe evaluarse como tal; el repositorio tiene 0 descargas y 0 likes, y no declara pipeline ni idiomas.
- Riesgo de interpretación errónea: el propio autor advierte que la técnica no lee pensamientos, creencias ni intenciones, no detecta consciencia y no establece verdad semántica; cualquier uso que exceda "información predictiva a nivel de capa sobre los estados internos de un modelo sujeto" es una mala interpretación.
- El sujeto no es el agente: por defecto se observa GPT-2 small leyendo el texto de la tarea, no al agente que produjo ese texto; cada captura lo indica en `subject_model.note`. Confundir ambos lleva a conclusiones inválidas.
- La lente JLens enlaza una capa intermedia con la salida del modelo mediante el Jacobiano medio; no es un mapeo exacto ni específico por contexto.
- Almacenamiento: los tensores completos son grandes (aproximadamente 24 MB por capa con 120 tokens) y se descartan tras hashear, por lo que no es posible recomponerlos a posteriori desde el `.npz` (que solo guarda el top 10).
- Degradación nula: el diseño de tríada "todo o nada" hace que la falta de una pata invalide el registro completo, lo que debe contemplarse en pipelines con fallos parciales.
- Licencia Apache 2.0 permite uso comercial del framework, pero el componente upstream JLens pertenece a Anthropic (Apac
