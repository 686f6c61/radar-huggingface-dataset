# Dexverse-CSI/DexVerse_single_DexFormer_smolvla_full

## Resumen

DexVerse_single_DexFormer_smolvla_full es una política de manipulación diestra robótica desarrollada por Dexverse-CSI, construida como un fine-tuning completo de SmolVLA sobre las 60 celdas de una mano derecha del benchmark DexVerse (10 tareas x 6 manos). El modelo resuelve el problema de la manipulación diestra entre morfologías (*cross-embodiment*): en lugar de aprender una representación latente específica por mano, DexFormer define ranuras canónicas de dedos mapeadas por nombre y un codificador de historia agnóstico a la morfología, lo que permite ejecutar una única política sobre manos con cinemáticas distintas.

Arquitectura derivada de SmolVLA (un VLA sobre un transformer de visión-lenguaje-acción de tipo SmolLM), con 452.717.321 parámetros totales serializados en safetensors y un tamaño de repositorio de 0,9 GB. Se entrenó durante 20.000 pasos con batch global de 128 y semilla 42, y alcanza una tasa de éxito agregada del 71,1 % (2134/3000 episodios con 50 episodios por celda). Es relevante porque demuestra que una política de manipulación diestra entrenada de forma conjunta sobre seis manos diferentes puede generalizar a disposiciones iniciales nuevas sin aportar el nombre de la mano en la instrucción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VLA derivada de SmolVLA (transformer) con codificador de historia causal de H=5 pasos y ranuras canónicas de dedos (DexFormer) |
| Parametros totales | 452.717.321 |
| Parametros activos | no disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | no disponible (la política consume historia de H=5 pasos de [estado, delta de estado, accion previa]) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (instrucciones en lenguaje natural; el nombre de la mano se excluye de la instruccion) |
| Licencia | no disponible |
| Formato de pesos | safetensors (checkpoint LeRobot `pretrained_model`) |

## Arquitectura y entrenamiento

DexFormer se apoya en SmolVLA y sustituye el token de estado por un codificador de historia agnóstico a la morfología: un transformer causal que procesa H=5 pasos de la tupla [estado, delta de estado, acción previa]. Las articulaciones de los dedos se mapean a ranuras canónicas fijas por nombre (sin latente aprendido), de modo que una misma política puede aplicarse a manos con grados de libertad y estructura diferentes. La cabeza de acción es básica, con un coeficiente de suavizado lambda=0,5 aplicado a las ranuras de dedos, y se incorpora duplicado de muñeca del simulador (simulator wrist x2).

El entrenamiento consistió en un fine-tuning completo de SmolVLA durante 20.000 pasos con batch global de 128 y semilla 42, sobre las 60 celdas de una mano del benchmark DexVerse (10 tareas x 6 manos diestras). No se han publicado detalles sobre composición del dataset, número total de tokens de texto o uso de RLHF/DPO en la información disponible. Las estadísticas de normalización de las tareas, la escala de muñeca y las estadísticas latentes del conjunto de entrenamiento se distribuyen en el directorio `normalization/` del repositorio.

## Capacidades

- Ejecución de políticas de manipulación diestra robótica en 10 tareas del benchmark DexVerse sobre 6 manos derechas distintas.
- Generalización *cross-embodiment*: la misma política actúa sobre manos con morfologías diferentes mediante ranuras canónicas de dedos y codificador de historia agnóstico.
- Condicionamiento por instrucción en lenguaje natural, sin incluir el nombre de la mano en la instrucción.
- Procesamiento de historia temporal de estado y acción (H=5 pasos) para razonamiento multi-paso de corta ventana.
- Control de acciones continuas con cabeza de acción básica y suavizado sobre ranuras de dedos.
- No se ha documentado soporte de tool calling, function calling, visión generalista, audio ni modos de razonamiento extendido en la información disponible.

## Casos de uso

- Evaluación comparativa de políticas cross-embodiment: usar el checkpoint como línea base DexFormer sobre SmolVLA para contrastar con otras variantes en las 60 celdas de DexVerse. Su utilidad radica en que la configuración, semilla y número de pasos están fijados (seed 42, 20k pasos, batch 128), lo que permite reproducir la comparativa.
- Despliegue en simulador para validación de tareas de mano diestra: las tareas RotateKnob se ejecutan con física en CPU y el resto con física en GPU, por lo que puede integrarse en pipelines de evaluación heterogéneos sin cambios de política.
- Prototipado de control diestro sobre un robot nuevo: dado que la política no depende del nombre de la mano y define ranuras canónicas por nombre de dedo, puede adaptarse a una mano diestra con nueva cinemática remapeando sus dedos a las ranuras canónicas y aplicando la normalización publicada.
- Investigación en representaciones de estado para VLA: el codificador de historia H=5 y las ranuras canónicas son componentes aislables para estudiar su efecto sobre la transferencia entre morfologías.
- Generación de trayectorias de referencia para aprendizaje por imitación: las políticas entrenadas sobre 6 manos distintas producen acciones etiquetadas pueden servir para inicializar o filtrar demos en conjuntos propios.
- Integración en bucle de evaluación de LeRobot: el formato de checkpoint es `pretrained_model` de LeRobot con `settings.json` y `CONVENTION.md`, por lo que encaja directamente en herramientas de evaluación basadas en ese ecosistema.

## Benchmarks y rendimiento

| Benchmark | Celdas | Episodios | SR |
|---|---|---|---|
| DexVerse single | 60 | 3000 (50 por celda) | 2134/3000 (71,1 %) |

Los datos de partida son disposiciones iniciales nuevas, no las demostraciones de entrenamiento, e idénticas para todas las políticas comparadas. La métrica por celda se distribuye en `eval/metrics.json` del repositorio. RotateKnob se simula con física de CPU y el resto de tareas con física de GPU; los límites de pasos por tarea están recogidos en ese mismo fichero.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. Con 452,7 millones de parámetros y un repositorio de 0,9 GB, el checkpoint en precisión nativa de entrenamiento (probablemente fp32/bf16) ronda el uso de memoria señalado, pero no se documenta la VRAM real de ejecución.
- GPU recomendadas: no disponibles. El benchmark usa física en GPU para todas las tareas salvo RotateKnob, que se ejecuta en CPU, lo que implica el uso de GPU durante la evaluación sin especificar modelo.
- Cabeza en GPU de consumo: no disponible; no se documentan requisitos mínimos ni modelos probados.
- Opciones de despliegue: no se documentan vLLM, llama.cpp, Ollama ni TGI (el modelo no es de generación de texto, sino una política LeRobot). El repositorio está en formato LeRobot `pretrained_model`.
- Latencia y throughput estimados: no disponibles; los datos publicados son de tasa de éxito, con límites de pasos por tarea en `eval/metrics.json`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / historia | Rendimiento | Licencia | Formato |
|---|---|---|---|---|---|
| DexVerse_single_DexFormer_smolvla_full | 452,7 M | H=5 pasos de estado/acción | 71,1 % SR en 60 celdas DexVerse | no disponible | safetensors / LeRobot |
| SmolVLA (base, sin fine-tuning) | no disponible en la informacion | no disponible | no disponible | no disponible | no disponible |
| Métrica de referencia SmolVLA en SmolVLA full fine-tuning | no disponible | no disponible | no publicada en la información disponible | no disponible | no disponible |

No hay en la información proporcionada cifras de la línea base SmolVLA, de la configuración de SmolVLA full fine-tuning sin DexFormer, ni de experimentos con latente aprendido para hacer una comparativa cuantitativa. Las referencias adicionales (espacio de acciones `DexVerse_DexFormer_space_single_right_full`) se enlazan en el repositorio.

## Limitaciones y advertencias

- Licencia no disponible: no se declara término de uso comercial, por lo que no debe asumirse uso comercial sin consulta previa al autor.
- Restricción de dominio: la política solo cubre mano derecha y las 10 tareas de DexVerse; no hay información sobre generalización fuera de ese conjunto o a mano izquierda.
- Dependencia del entorno de simulación: los resultados usan física en CPU para RotateKnob y en GPU para el resto, lo que puede afectar la transferibilidad a hardware real no documentada.
- La instrucción debe formularse sin el nombre de la mano; incluir esa información cambia la distribución de entrada respecto al entrenamiento documentado.
- Tasa de éxito del 71,1 % agregada: implica aproximadamente un 29 % de fallos a nivel medio, con celdas previsiblemente por debajo y por encima; no se publican desgloses en la información disponible.
- Sesgos: no disponibles. Al tratarse de un modelo de control robótico no se documentan sesgos sociales, pero sí existe riesgo de sobreajuste a las 6 manos y a los layouts de la distribución de entrenamiento.
- Alucinación: no aplica en el sentido de generación de texto, pero el modelo puede producir trayectorias plausibles incorrectas; utilícese con límites de pasos y validación física.
- No se han documentado requisitos ni procedimientos de seguridad para ejecución en robot físico.

## Enlaces

- Hugging Face: https://huggingface.co/Dexverse-CSI/DexVerse_single_DexFormer_smolvla_full
- Espacio de acciones: https://huggingface.co/Dexverse-CSI/DexVerse_DexFormer_space_single_right_full
- Ficheros de evaluación y normalización en el repositorio: `eval/metrics.json`, `normalization/`, `settings.json`, `CONVENTION.md`
