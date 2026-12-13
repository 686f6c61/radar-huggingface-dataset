# HITzyx/harness-vla-pi05-real

## Resumen

Harness VLA es un checkpoint de un modelo de visión-lenguaje-acción (VLA) construido sobre pi0.5, la arquitectura de robótica de Physical Intelligence, e incrementado con un registro de memoria textual ("scheme C") que el modelo consulta durante la inferencia. Lo desarrolla el usuario HITzyx y se distribuye en Hugging Face como un paquete de inferencia completo: parámetros, tokenizador, estadísticas de normalización y el código de política y despliegue con el que fue entrenado.

El modelo resuelve el problema de control robótico a partir de instrucciones en lenguaje natural e imágenes de cámara, incorporando una memoria textual que le permite mantener contexto entre pasos de una tarea manipulativa. El checkpoint final corresponde a 10.000 pasos de optimizador con batch global de 128 (4 dispositivos x 32) sobre 48.609 filas de datos de robot real, con una pérdida final de entrenamiento de 0,0041.

Es relevante porque combina tres piezas poco habituales en un mismo repositorio: un VLA basado en pi0.5, un tracker de objetos construido sobre SAM 3 de Meta y un bucle de despliegue listo para robot real. Ahora bien, el propio autor advierte de que el checkpoint no se ha evaluado todavía en un robot físico, por lo que debe tratarse como material de investigación y no como un sistema validado en producción.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VLA basada en pi0.5 con registro de memoria textual ("scheme C") |
| Parametros totales | no disponible (pesos de inferencia de unos 13,4 GB) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (solo se publican pesos completos en `params/`) |
| Idiomas soportados | no disponible |
| Licencia | no disponible para el modelo; los pesos de SAM 3 se redistribuyen bajo SAM License (`tracker/LICENSE_SAM.txt`) |
| Formato de pesos | parámetros de inferencia propietarios del framework openpi en `params/`; no se indica safetensors ni GGUF |
| Tamano del repositorio | 15,9 GB |
| Pasos de optimizador | 10.000 (checkpoint final) |
| Batch global de entrenamiento | 128 (4 dispositivos x 32) |
| Filas de entrenamiento | 48.609 |
| Pérdida final de entrenamiento | 0,0041 |

## Arquitectura y entrenamiento

El modelo parte de pi0.5, un VLA que combina un backbone de visión-lenguaje con un cabezal de acciones para control robótico, y le añade un registro de memoria en texto que el policy consulta en cada paso. El repositorio incluye el código fuente con el que se entrenó (`source/`, con `policy.py` como punto de entrada para inferencia), lo que permite reconstruir el pipeline exacto. El entrenamiento se realizó sobre 48.609 filas de datos de robot real durante 10.000 pasos de optimizador con batch global de 128 repartido en 4 dispositivos de 32.

No se especifican en la información disponible el número de tokens de entrenamiento, la composición del dataset, ni si hubo etapas de RLHF o DPO. El checkpoint ha superado la comprobación de recarga y validación posterior al entrenamiento (`reload_proof.json`, `COMPLETE.json`), pero no incluye el estado del optimizador (`train_state/`), por lo que sirve únicamente para inferencia y no para reanudar el entrenamiento. La integridad del paquete se verifica mediante hashes SHA-256 encadenados entre `metadata.json` y `COMPLETE.json`.

## Capacidades

- Control robótico guiado por lenguaje: genera acciones a partir de instrucciones en lenguaje natural e imágenes de cámara, siguiendo el paradigma visión-lenguaje-acción de pi0.5.
- Memoria textual entre pasos: el registro de memoria ("scheme C") permite al modelo retener información de la tarea a lo largo de la ejecución, algo que los VLA sin memoria no hacen de forma explícita.
- Seguimiento de objetos: incluye un tracker de bol construido sobre SAM 3 (`real_tracker.py`) que segmenta y sigue objetos relevantes durante la manipulación.
- Despliegue en robot real: el paquete incorpora el bucle de despliegue (`real_deploy.py`) y los scripts de etiquetado de datos.
- Inferencia autocontenida: los parámetros completos, el tokenizador y las estadísticas de normalización viajan con el checkpoint, de modo que la inferencia no depende de artefactos externos salvo el checkout de openpi.
- Capacidades multilingües, tool calling, agentes multi-paso, matemáticas o generación de código: no disponibles en la información proporcionada.

## Casos de uso

- Manipulación robótica de laboratorio: el modelo recibe la instrucción en lenguaje natural y la imagen de la escena y emite acciones de control; es adecuado para experimentos de investigación en los que se quiera reproducir el pipeline pi0.5 con memoria textual.
- Seguimiento de objetos en entornos cambiantes: el tracker basado en SAM 3 permite mantener la referencia del objeto manipul ado aunque se mueva o se ocluya parcialmente, lo que resulta útil en tareas de recogida y colocación.
- Tareas de varios pasos con contexto: la memoria textual permite encadenar subtareas (por ejemplo, localizar, agarrar y depositar) sin perder el estado de la tarea entre pasos.
- Reproducción de experimentos: al incluir `source/`, `metadata.json` y `norm_stats.json`, el checkpoint sirve para replicar el entrenamiento y la inferencia en otro laboratorio con openpi.
- Etiquetado y anotación de datos de robot: los scripts de etiquetado incluidos en `real_robot/` pueden reutilizarse para preparar nuevos conjuntos de datos de manipulación.
- Base para evaluación en robot real: es el punto de partida natural para quien quiera ejecutar la validación física que el autor aún no ha realizado, con el bucle `real_deploy.py` como referencia.
- Integración en pipelines de investigación con SAM 3: el wrapper de streaming del tracker permite incorporar segmentación de objetos a otros sistemas robóticos que ya usen el ecosistema de Meta.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El único dato de rendimiento es la pérdida final de entrenamiento (0,0041), que no es comparable con métricas de evaluación estándar.

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos de inferencia ocupan unos 13,4 GB en `params/`, por lo que se necesita al menos esa cantidad de VRAM más el overhead del runtime y del tracker SAM 3; no se especifica la cuantización disponible.
- GPU recomendadas: no disponibles en la información proporcionada; por tamaño de pesos, una GPU con 24 GB o más (RTX 4090, A100, H100) es el punto de partida razonable, aunque el autor no lo confirma.
- ¿Cabe en GPU de consumo? Probablemente en tarjetas de 24 GB o más, pero no está verificado ni documentado.
- Opciones de despliegue: el paquete está diseñado para cargarse con el código incluido (`policy.py`) sobre un checkout de openpi; no se mencionan vLLM, llama.cpp, Ollama ni TGI, que además no aplican a un VLA de este tipo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Harness VLA (pi0.5) | no disponible (13,4 GB de pesos) | no disponible | sin benchmarks publicados | no disponible | Hugging Face (este repo) |
| pi0.5 (Physical Intelligence) | no disponible en esta ficha | no disponible | no disponible | no disponible | no disponible en esta ficha |
| Otros VLA open source (p. ej. OpenVLA) | no disponible en esta ficha | no disponible | no disponible | no disponible | no disponible en esta ficha |

No se dispone de datos verificados de modelos comparables en la información proporcionada; la comparación cuantitativa queda pendiente.

## Limitaciones y advertencias

- El checkpoint no ha sido evaluado en un robot real; el propio autor lo indica explícitamente. Cualquier uso físico es experimental.
- No incluye el estado del optimizador (`train_state/`), por lo que no puede reanudarse el entrenamiento desde este paquete.
- La licencia del modelo no está declarada; solo se especifica la licencia de los pesos de SAM 3 redistribuidos (SAM License). Antes de un uso comercial es imprescindible aclarar la licencia con el autor.
- El proceso de carga exige editar `metadata.json` (campo `openpi_root`) y recalcular el SHA-256 de ese archivo para actualizarlo en `COMPLETE.json`; un error en este paso impide la carga.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin señales de validación por parte de la comunidad.
- No se documentan sesgos, idiomas soportados ni riesgos de alucinación específicos; en un VLA, los fallos se manifiestan como acciones incorrectas sobre el robot, con el riesgo físico que ello conlleva.
- No se dispone de información sobre el dataset de entrenamiento ni sobre la diversidad de escenas, lo que limita la estimación de generalización.

## Enlaces

- Hugging Face: https://huggingface.co/HITzyx/harness-vla-pi05-real
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la información disponible.
