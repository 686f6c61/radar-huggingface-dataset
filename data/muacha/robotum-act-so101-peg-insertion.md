# muacha/robotum-act-so101-peg-insertion

## Resumen

ACT (Action Chunking Transformer) es una política de imitación para robótica desarrollada originalmente por el equipo de LeRobot (Hugging Face) y entrenada aquí por el usuario `muacha` sobre el conjunto de datos `muacha/robotum-sim-so101-peg-insertion`. El modelo resuelve una tarea concreta de manipulación: inserción de una clavija (peg insertion) en simulación, partiendo de 50 episodios de entrenamiento capturados con un robot SO101. Su rasgo diferencial es que se ha entrenado exclusivamente con entradas "embodiment-free": tres cámaras embomask a 320×240 y un estado TCP canónico de 20 dimensiones, lo que permite ejecutar la misma política sobre robots distintos (DK-1 o SO-101) siempre que cada plataforma aplique su propia cinemática inversa.

El modelo tiene 51.646.100 parámetros y se distribuye en safetensors bajo licencia Apache 2.0. Es un modelo pequeño, pensado para inferencia en bucle cerrado a borde de robot, no para generación de texto ni tareas generales. Su relevancia radica en la idea de "embodiment-free": separar la política de la morfología del robot para reutilizar un único checkpoint en varias plataformas.

La información pública disponible es escasa: la model card no incluye tabla de resultados cerrada (la cabecera de la tabla aparece vacía) ni datos de benchmarks estándar. Esta ficha refleja únicamente lo que consta en la información proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ACT (Action Chunking Transformer) sobre LeRobot |
| Parametros totales | 51.646.100 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (política de imitación, no modelo de lenguaje) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de robótica, sin capacidades lingüísticas) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Entradas | 3 cámaras embomask (320×240) + estado TCP canónico de 20 dimensiones |
| Salidas | acciones TCP canónicas: posición + rotación 6D + cierre por brazo |
| Frecuencia de inferencia | ≥10 Hz con 3 cámaras en RTX A3000 (según model card) |
| Tamaño del repo | 0,2 GB |
| Dataset de entrenamiento | muacha/robotum-sim-so101-peg-insertion (50 episodios) |

## Arquitectura y entrenamiento

El modelo es una política ACT (Action Chunking Transformer), la arquitectura de imitación incluida en LeRobot. ACT predice secuencias de acciones (chunks) a partir de observaciones visuales y de estado propioceptivo, lo que reduce el error de acumulación frente a políticas que predicen un único paso. En este caso se entrenó sobre 50 episodios de la tarea de inserción de clavija en simulación, usando exclusivamente las tres cámaras embomask y el estado TCP canónico de 20 dimensiones como entradas.

La innovación declarada es el enfoque "embodiment-free": las observaciones y acciones se expresan en un espacio canónico (TCP) independiente de la morfología del robot, de modo que la misma política puede ejecutarse en DK-1 o SO-101 aplicando la cinemática inversa de cada plataforma. No consta en la información disponible el número de tokens de entrenamiento, la composición detallada del dataset, ni si hubo etapas de RLHF/DPO (no aplicables a un modelo de imitación de este tipo).

## Capacidades

- Manipulación robótica: ejecuta la tarea de inserción de clavija (peg insertion) en simulación.
- Política de imitación en bucle cerrado: consume observaciones visuales y estado TCP y emite acciones canónicas.
- Cross-embodiment: entrenado con entradas y salidas canónicas, ejecutable en DK-1 y SO-101 mediante IK propia.
- Entrada multimodal: tres cámaras embomask a 320×240 más estado TCP de 20 dimensiones.
- Salida de acciones: posición, rotación en representación 6D y cierre por brazo.
- No soporta tool calling, function calling, agentes multi-paso, generación de texto, visión general, audio ni capacidades multilingües: es un modelo específico de robótica.

## Casos de uso

- Inserción de clavija en línea de montaje simulada: el modelo recibe las tres cámaras embomask y el estado TCP y emite acciones canónicas para completar la inserción, adecuado para validar políticas antes de trasladarlas a hardware real.
- Evaluación de políticas cross-embodiment: al predecir acciones TCP canónicas, el mismo checkpoint puede desplegarse en DK-1 o SO-101 aplicando la IK de cada robot, lo que permite comparar el rendimiento de una única política en dos morfologías.
- Generación de datos sintéticos y aumento de dataset: el modelo puede ejecutarse en bucle cerrado en simulación para producir trayectorias adicionales sobre las que entrenar políticas posteriores.
- Prototipado rápido en GPU de portátil: con inferencia a ≥10 Hz en una RTX A3000 y tres cámaras, es viable iterar en un equipo de desarrollo sin clúster dedicado.
- Benchmark interno de manipulación fina: sirve como línea base reproducible para tareas de inserción con tolerancias ajustadas en simulación.
- Integración en pipelines de LeRobot: al usar `library_name: lerobot` y safetensors, se puede cargar con las utilidades de LeRobot y encadenar con el runner de evaluación del repositorio del autor.

## Benchmarks y rendimiento

La model card incluye una tabla de resultados en bucle cerrado ("Closed-loop results (sim, 10 held-out test scenes per robot)") cuya cabecera aparece sin filas de datos en la información proporcionada. No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 51,6 M de parámetros y pesos en safetensors, el modelo es muy ligero y cabe holgadamente en GPUs de consumo.
- GPU de referencia citada por el autor: RTX A3000 (portátil), con la que el pipeline completo (embomask + ACT + IK) corre a ≥10 Hz con 3 cámaras.
- GPU recomendadas: cualquier GPU con suficiente VRAM para las tres cámaras y el modelo; no se especifican modelos concretos más allá de la RTX A3000.
- Cabe en GPU de consumo: sí, por tamaño de parámetros; no se detallan modelos concretos.
- Opciones de despliegue: LeRobot (librería declarada) y el runner de evaluación del repositorio del autor; no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplicables a este tipo de modelo).
- Latencia y throughput: ≥10 Hz en RTX A3000 con 3 cámaras según la model card; no se aportan más cifras.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye resultados ni especificaciones de modelos comparables de la misma categoría (políticas ACT para inserción de clavija o modelos cross-embodiment equivalentes).

## Limitaciones y advertencias

- Entrenado únicamente sobre 50 episodios de una tarea concreta (inserción de clavija) en simulación; no generaliza a otras tareas sin reentrenamiento.
- Los resultados de evaluación en bucle cerrado no están publicados con cifras en la información disponible, por lo que no es posible verificar el éxito real del modelo.
- Depende del pipeline embomask + IK de cada robot; errores en la calibración de cámaras o en la IK degradan la ejecución.
- No es un modelo de lenguaje ni multimodal general: no admite texto, audio ni tool calling.
- No se documentan sesgos, tasas de alucinación ni comportamiento fuera de distribución; al ser un modelo de robótica, el riesgo relevante es el fallo físico en la tarea, no la generación de texto.
- Licencia Apache 2.0: permite uso comercial con atribución, pero el autor no aporta garantías ni datos de robustez en hardware real.
- El repositorio tiene 0 descargas y 0 likes, y fue creado en diciembre de 2026: no hay validación comunitaria ni evidencia de uso externo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/muacha/robotum-act-so101-peg-insertion
- Dataset de entrenamiento: https://huggingface.co/datasets/muacha/robotum-sim-so101-peg-insertion
- Código, evaluación y runner en robot real: https://github.com/muayad-chalabi/robotum-embodiment-free-sim
