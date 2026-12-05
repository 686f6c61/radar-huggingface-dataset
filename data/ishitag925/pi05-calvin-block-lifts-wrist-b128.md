# ishitag925/pi05-calvin-block-lifts-wrist-b128

## Resumen

π₀.₅ CALVIN wrist-only block lifts es un ajuste fino (fine-tune) de pesos completos del checkpoint oficial `pi05_base` de OpenPI, desarrollado por el usuario ishitag925. El modelo está especializado en una tarea concreta de manipulación robótica dentro del entorno CALVIN: recoger un bloque (rojo, azul o rosa) de la mesa a partir de una instrucción en lenguaje natural, usando únicamente la cámara de muñeca. Se publica como un modelo de robótica (pipeline `robotics`) con el objetivo de servir como política de control visuomotor entrenada sobre el dataset CALVIN Block Lifts (90).

El modelo parte de la familia π₀.₅ de Physical Intelligence, una arquitectura de política visuolingüística-acción (visión-lenguaje-acción) que combina percepción visual, comprensión de instrucciones y generación de comandos motores. La entrada es la imagen RGB de la muñeca izquierda, la pose del punto central de herramienta de CALVIN, el comando del gripper y la instrucción de lenguaje; la salida es un *chunk* de 50 pasos de acción con siete canales de acciones cartesianas relativas normalizadas más el comando binario del gripper.

Es relevante porque demuestra el flujo de trabajo de ajuste fino de OpenPI sobre un *benchmark* estándar de manipulación (CALVIN) con una configuración mínima de sensores (solo muñeca), lo que reduce el coste de hardware y simplifica el despliegue. El entrenamiento usó batch global 128 y decaimiento coseno de 5e-4 a 5e-5, con checkpoints publicados cada 1.000 pasos de optimizador.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Política visuolingüística-acción (visión-lenguaje-acción) basada en π₀.₅ (OpenPI); no se detalla la arquitectura interna en la información disponible |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (las instrucciones de entrenamiento están en inglés) |
| Licencia | no disponible |
| Formato de pesos | no disponible (se mencionan pesos completos y estadísticas de normalización en `assets/`) |

## Arquitectura y entrenamiento

El modelo es un ajuste fino de pesos completos del checkpoint `pi05_base` de OpenPI, la implementación abierta de la familia π₀.₅. La política toma como entrada la imagen RGB de la muñeca izquierda (los otros dos slots de cámara deben enmascararse u omitirse), la pose del punto central de herramienta de CALVIN, el comando del gripper y la instrucción de lenguaje. La salida es un *chunk* de 50 pasos de acción; los primeros siete canales contienen acciones cartesianas relativas normalizadas de CALVIN y el comando binario del gripper. Para usar las predicciones hay que aplicar las estadísticas de normalización de `assets/` y el adaptador de acciones de CALVIN.

El entrenamiento se realizó sobre el dataset CALVIN Block Lifts (90) con batch global 128 y un esquema de decaimiento coseno del learning rate de 5e-4 a 5e-5. Se publican checkpoints de inferencia cada 1.000 pasos de optimizador; el autor indica consultar `latest.json` una vez subidos y verificados los pesos. Las tres instrucciones cubiertas son "Pick up the red block from the table.", "Pick up the blue block from the table." y "Pick up the pink block from the table.".

## Capacidades

- Generación de acciones motoras de manipulación robótica: produce *chunks* de 50 pasos de acción cartesiana relativa más comando de gripper.
- Comprensión de instrucciones en lenguaje natural para seleccionar el objeto a recoger (bloque rojo, azul o rosa).
- Percepción visual monocular mediante cámara de muñeca (configuración *wrist-only*).
- Condicionamiento en pose del punto central de herramienta y estado del gripper.
- Ejecución de una tarea acotada de *pick* dentro del entorno CALVIN Block Lifts.
- No se documentan capacidades de tool calling, agentes multi-paso, visión general, audio ni modo de razonamiento.

## Casos de uso

- Investigación en manipulación robótica con CALVIN: usar el modelo como política de referencia para reproducir la tarea de recoger bloques y comparar configuraciones de sensores (solo muñeca frente a multi-cámara) en el *benchmark* CALVIN.
- Evaluación de ajuste fino de OpenPI: servir como ejemplo reproducible de *fine-tune* de `pi05_base` con un dataset pequeño (90 episodios) y un esquema de LR documentado, útil para estudiar estabilidad y convergencia.
- Despliegue en robots con hardware mínimo: al requerir solo una cámara de muñeca, es adecuado para plataformas con espacio o presupuesto limitado de sensores, reduciendo calibración y coste.
- Base para *transfer learning*: partir de este checkpoint especializado en *pick* de bloques para adaptarlo a otras tareas de recogida con datasets propios.
- Docencia y divulgación: ilustrar el pipeline completo de OpenPI (entrada multimodal, normalización, adaptador de acciones) en cursos de robótica y aprendizaje por imitación.
- Pruebas de integración de políticas visuomotoras: validar *chunks* de acción de 50 pasos y el adaptador de acciones de CALVIN en un *stack* de control antes de escalar a tareas más complejas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible (no se publican parámetros totales ni cuantizaciones).
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: el modelo se enmarca en OpenPI y el ecosistema LeRobot (modelo base `lerobot/pi05_base`); no se detallan en la información disponible otras opciones como vLLM, llama.cpp, Ollama o TGI, que además no son el *stack* habitual para políticas visuomotoras.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| π₀.₅ CALVIN wrist-only block lifts (este) | no disponible | no disponible | Pick de bloques en CALVIN, solo muñeca | no disponible | Hugging Face (`ishitag925/pi05-calvin-block-lifts-wrist-b128`) |
| `lerobot/pi05_base` (modelo base) | no disponible | no disponible | Política visuolingüística-acción general | no disponible | Hugging Face |
| Otras políticas para CALVIN | no disponible | no disponible | Manipulación en CALVIN | no disponible | no disponible |

No se dispone de datos de rendimiento ni de especificaciones detalladas de los modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- Tarea muy acotada: solo cubre tres instrucciones de recogida de bloques (rojo, azul, rosa); no generaliza a otras tareas sin reentrenamiento.
- Configuración de sensores restrictiva: requiere enmascarar u omitir los otros dos slots de cámara; un uso incorrecto de las entradas degradará el rendimiento.
- Dependencia del adaptador de acciones y de las estadísticas de normalización de `assets/`: omitirlos produce acciones incorrectas.
- Licencia no especificada: no se puede confirmar el uso comercial; conviene verificar la licencia del modelo base `lerobot/pi05_base` antes de producción.
- Idiomas: las instrucciones de entrenamiento están en inglés; no hay evidencia de soporte multilingüe.
- Riesgo de alucinación y sesgos: no documentados; al ser un modelo de control motor, el fallo se manifiesta como acciones erróneas o inseguras, por lo que se recomienda supervisión y límites de seguridad en el robot.
- Madurez: 0 descargas y 0 *likes* en el momento de la consulta; los pesos pueden no estar verificados (el autor remite a `latest.json`), por lo que la reproducibilidad no está garantizada.
- Sin benchmarks publicados: no hay evidencia cuantitativa de éxito en CALVIN.

## Enlaces

- Hugging Face: https://huggingface.co/ishitag925/pi05-calvin-block-lifts-wrist-b128
- Dataset: https://huggingface.co/datasets/ishitag925/calvin-block-lifts-90
- Modelo base: https://huggingface.co/lerobot/pi05_base
