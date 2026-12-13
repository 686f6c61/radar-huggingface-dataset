# btschia/llm-assignment1

## Resumen

`btschia/llm-assignment1` es un repositorio de Hugging Face publicado por el usuario btschia que contiene la entrega de un trabajo de curso sobre modelos de lenguaje. No se trata de un modelo preentrenado listo para uso general, sino de un paquete de artefactos de entrenamiento: dos modelos PyTorch personalizados (denominados "baseline" y "variant"), cada uno con su código fuente Python asociado, pesos guardados en formato `.pt` y scripts de generación y evaluación. El tamaño total del repositorio es de 0,2 GB, lo que sugiere modelos de escala reducida orientados a un entorno académico.

La model card describe únicamente el procedimiento para ejecutar los scripts incluidos (`tools.py generate` y `tools.py evaluate`) y advierte de que es necesario usar el entorno del curso con PyTorch y las dependencias del tokenizador, recogidas en `environment.txt`. No se proporciona información sobre arquitectura, número de parámetros, datos de entrenamiento ni resultados de evaluación. El repositorio incluye además una carpeta `tests/` con pruebas del estudiante y un `manifest.json` que debe preservarse junto con el SHA del commit en el Hub.

Por su naturaleza, este repositorio no es comparable a un modelo open source de producción: carece de licencia declarada, de idiomas soportados, de pipeline definido y de cualquier documentación técnica más allá de las instrucciones de ejecución. Su relevancia es exclusivamente académica y debe evaluarse como material de curso, no como un modelo para integrar en aplicaciones reales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelos PyTorch personalizados, sin especificar) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | `.pt` (PyTorch), con código fuente Python asociado |

## Arquitectura y entrenamiento

La informacion disponible no especifica la arquitectura interna de los modelos. La model card indica unicamente que se trata de "custom PyTorch models" con dos variantes, "baseline" y "variant", cada una con su propio codigo fuente Python guardado por separado. Los pesos se almacenan como `baseline/best.pt` y `variant/best.pt`, lo que sugiere un entrenamiento con seleccion de checkpoint por mejor metrica, aunque no se detalla cual es esa metrica.

No se proporcionan datos sobre el numero de tokens de entrenamiento, la composicion del dataset, el uso de RLHF/DPO ni innovaciones tecnicas como decodificacion especulativa o atencion lineal. La referencia a `environment.txt` como registro de los paquetes de entrenamiento es el unico indicio sobre el stack utilizado. Cualquier afirmacion adicional sobre el entrenamiento seria especulativa.

## Capacidades

- Generacion de texto: los scripts `tools.py generate` permiten generar texto a partir de un prompt y un numero de tokens, con soporte para ejecucion en CPU (`--device cpu`).
- Evaluacion: los scripts `tools.py evaluate` permiten evaluar el modelo sobre un texto de evaluacion suministrado externamente (`--text EVAL_TEXT`).
- Ejecucion local: el paquete esta disenado para ejecutarse desde el directorio del paquete con el entorno del curso.
- No se documenta soporte de tool calling, function calling, agentes, razonamiento multi-paso, capacidades multilingues, vision, audio ni modo de pensamiento.
- No se documentan capacidades especiales mas alla de la generacion y evaluacion basicas descritas.

## Casos de uso

- Reproduccion de resultados academicos: el paquete permite regenerar salidas de los modelos baseline y variant con los mismos comandos documentados, util para verificar la entrega de un trabajo de curso.
- Comparacion baseline vs. variant: al disponer de dos checkpoints separados con el mismo interfaz de linea de comandos, se pueden contrastar sus salidas sobre el mismo prompt y el mismo texto de evaluacion.
- Evaluacion controlada en CPU: los comandos admiten `--device cpu`, lo que facilita ejecutar pruebas en maquinas sin GPU dentro de un laboratorio docente.
- Docencia sobre entrenamiento de LLM: el codigo fuente Python incluido sirve como material didactico para estudiar como se implementa un modelo de lenguaje desde cero en PyTorch.
- Verificacion de integridad de la entrega: la presencia de `manifest.json`, el SHA del commit y la carpeta `tests/` permite comprobar que los artefactos no han sido alterados.
- Pruebas unitarias del estudiante: la carpeta `tests/` puede ejecutarse para validar el comportamiento del codigo entregado antes de su evaluacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible; el tamano del repositorio (0,2 GB) sugiere que los pesos caben holgadamente en memoria de cualquier GPU consumer, pero no se confirma el numero de parametros.
- GPU recomendadas: no disponibles; los comandos documentados usan `--device cpu`, por lo que la ejecucion en CPU es el modo previsto.
- Compatibilidad con GPU consumer: probable por el tamano del paquete, pero no confirmada por el autor.
- Opciones de despliegue: ejecucion directa con Python y PyTorch segun los comandos de la model card; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. El repositorio es una entrega de curso con modelos PyTorch personalizados sin especificaciones publicas, por lo que no se puede establecer una comparacion rigurosa con modelos open source de la misma categoria.

## Limitaciones y advertencias

- Ausencia total de licencia declarada: no se puede asumir permiso para uso comercial ni para redistribucion.
- La model card advierte explicitamente de que solo se ejecute codigo en el que se confie ("Only run source you trust"), lo que implica que el paquete contiene scripts ejecutables no auditados.
- Requiere el entorno completo del curso, incluidas dependencias de PyTorch y tokenizador recogidas en `environment.txt`; fuera de ese entorno el codigo puede no funcionar.
- No se documentan sesgos conocidos, riesgo de alucinacion ni limitaciones de contexto o idioma, lo que impide evaluar su comportamiento en produccion.
- El texto de evaluacion debe suministrarse externamente, de modo que la evaluacion no es autocontenida.
- El `manifest.json` y el SHA del commit del Hub deben preservarse; alterarlos puede invalidar la entrega.
- No apto para uso en produccion: es material academico sin garantias de calidad, soporte ni mantenimiento.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/btschia/llm-assignment1
