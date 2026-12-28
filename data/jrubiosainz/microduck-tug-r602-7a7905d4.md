# jrubiosainz/microduck-tug-r602-7a7905d4

## Resumen

`microduck-tug-r602-7a7905d4` es una política de control para robótica simulada publicada por el usuario `jrubiosainz` en Hugging Face, desarrollada dentro del ecosistema Microduck y entregada como entrada para la competición Tug of War de la Microduck Arena, un espacio gestionado por Pollen Robotics. El modelo resuelve una tarea concreta y acotada: generar secuencias de acciones de control que hagan que un robot simulado de tipo Microduck gane un pulso de tracción contra otro robot en el simulador MuJoCo.

Se trata de un modelo de política del tipo «remix» construido mediante merge de hasta 19 checkpoints previos de otros autores (`alinalabaz`, `DenRakEiw`, `rumezhak`, `alexhegit` y el propio autor), no de un modelo de lenguaje. La ficha oficial indica que la política se distribuye en formato ONNX con librería `microduck`, que el tamaño del repositorio es de 0,0 GB según Hugging Face y que no se han declarado parámetros totales, contexto ni idiomas porque no aplican a esta tipología de modelo.

Su relevancia es acotada pero instructiva: muestra un patrón de trabajo donde una búsqueda local modifica un pequeño número de acciones al final de cada episodio (las primeras 26 acciones no se tocan) y solo conserva los cambios si mejoran la puntuación al re-ejecutar el episodio en el código propio de la Arena. El resultado reportado es una media de 169,179525 cm a lo largo de cinco episodios de rating evaluados con distintas semillas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (política de control para simulación, formato ONNX; no se describe la red interna) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de política, no de lenguaje) |
| Tipos de cuantizacion | no disponible (pesos en ONNX; el autor cita ONNX Runtime 1.24.4 en la evaluación) |
| Idiomas soportados | no aplica (salida de acciones de control, no texto) |
| Licencia | no disponible para el modelo; el código de origen de `alexhegit` es Apache-2.0 y el resto de fuentes no declara licencia |
| Formato de pesos | ONNX |

Datos adicionales relevantes: el pipeline declarado es `robotics`, la librería es `microduck`, el SHA-256 de la política es `7a7905d447f3ec1ced7bccca8f66b564f1ba8b7a9b466e0ad4f1b0c1b6a7b880` y el tamaño del repositorio figura como 0,0 GB. La relación con los modelos base es `merge`, con 19 checkpoints listados entre paréntesis en los metadatos.

## Arquitectura y entrenamiento

La información disponible no describe la arquitectura interna de la red neuronal (número de capas, tipo de capa, dimensión de observación o de acción). Lo que sí se documenta es el proceso de construcción: la política es un merge de 19 checkpoints procedentes de cinco autores distintos, y para los episodios de rating (semillas 1 a 5) cada episodio parte del mejor episodio publicado para esa semilla concreta y aplica una búsqueda propia del autor. Para el resto de episodios, incluidos todos los de copa, la política utilizada es la de `microduck-tug-cup8-a66-g66-centre`, ajuste fino de `alinalabaz` sobre `rumezhak/microduck-tug-cup7-tug14-search-own`, a su vez construido sobre `DenRakEiw/songkran-duck-tug14`, con un ajuste adicional del autor.

El procedimiento de búsqueda descrito es una optimización local sobre secuencias de acciones: se modifican unas pocas acciones cerca del final de un episodio, se re-ejecuta el episodio completo sobre el código de la Arena y se conserva el cambio solo si la puntuación resultante es mayor. Las primeras 26 acciones de cada episodio permanecen intactas. Se reporta que dos procesos Linux x86_64 independientes sobre el runner 5 de la Arena (numpy 2.4.1, MuJoCo 3.10.0, ONNX Runtime 1.24.4) produjeron los mismos cinco resultados y la misma traza, lo cual queda respaldado por `x86-replay-receipt.json`. No se mencionan RLHF, DPO, número de tokens, dataset de entrenamiento ni innovaciones como decodificación especulativa, dado que no aplican a este tipo de política.

## Capacidades

- Generación de secuencias de acciones de control (trayectoria de la política) para el robot Microduck en el simulador MuJoCo, orientadas a la tarea Tug of War.
- Comportamiento por episodio de rating (semillas 1 a 5) y por episodio de copa, con scores publicados por semilla.
- Ejecución reproducible en CPU sobre Linux x86_64 con ONNX Runtime y numpy, sin necesidad de GPU según el propio material de evidencia.
- Integración con el código y el runner de la Microduck Arena (espacio `pollen-robotics/microduck-arena`), que realiza la evaluación oficial.
- No dispone de generación de texto, razonamiento simbólico, código, matemáticas, visión, audio ni capacidades multilingües.
- No dispone de tool calling, function calling ni soporte de agentes multi-paso.
- No dispone de modo de razonamiento ni etiquetas think.

## Casos de uso

- Evaluación como entrada en la Microduck Arena: la política se ejecuta dentro del runner oficial de la Arena para obtener los centímetros de tracción logrados contra las políticas rivales, lo que permite compararla con las entradas publicadas en las mismas condiciones de MuJoCo 3.10.0 y ONNX Runtime 1.24.4.
- Investigación en optimización local de trayectorias: el método descrito (ajustar solo unas pocas acciones finales, re-ejecutar, aceptar si mejora) sirve como caso práctico para estudiar optimizaciones por búsqueda local sobre políticas ya entrenadas, con un baseline explícito por semilla.
- Reproducción de resultados en entornos reproducibles: el repositorio incluye el SHA-256 y un recibo de replay cruzado entre dos procesos Linux x86_64, útil para construir pipelines de integración que validen reproducibilidad de políticas ONNX.
- Práctica docente sobre merges y linajes de modelos: la ficha declara 19 checkpoints base y `base_model_relation: merge`, lo que permite ilustrar problemas reales de atribución y trazabilidad en modelos derivados.
- Análisis de atribución y licencias en modelos comunitarios: el modelo documenta explícitamente que varias fuentes no declaran licencia y que solo el trabajo de `alexhegit` es Apache-2.0, lo que sirve como caso de estudio sobre riesgos legales en remixes.
- Reutilización del procedimiento de búsqueda en otras tareas de control simulado (por ejemplo, otras pruebas de la Arena): la metodología no depende del modelo sino de la evaluación en MuJoCo y del bucle de aceptación por puntuación.

## Benchmarks y rendimiento

Resultados de los episodios de rating publicados en la model card (distancia en coches de tracción, en centímetros):

| Semilla | Puntuación (cm) | Punto de partida | Aportación de la búsqueda |
|---|---|---|---|
| 1 | 169,71250 | `alinalabaz/tug-rating-v88` con 169,19082 cm | +0,521678 cm |
| 2 | 169,21842 | `alinalabaz/tug-rating-v66` con 169,13251 cm | +0,085908 cm |
| 3 | 168,93792 | `alinalabaz/tug-rating-v88` con 168,93774 cm | +0,000173 cm |
| 4 | 169,47051 | `DenRakEiw/git-pull-force-v17zm-169009` con 169,46935 cm | +0,001156 cm |
| 5 | 168,55829 | `alinalabaz/tug-rating-v94` con 168,55829 cm | 0 cm; 41 valores de acción ajustados |

Media de los cinco episodios de rating: 169,179525 cm.

No se han publicado resultados de benchmarks de tipo MMLU, HumanEval, GSM8K u otros en la información disponible, ni comparativas numéricas frente a políticas distintas de las citadas como punto de partida.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma cuantificada; el tamaño de repositorio declarado es 0,0 GB y la evaluación reportada se ejecutó en CPU sobre Linux x86_64.
- GPU recomendadas: no aplica según la evidencia del autor, que ejecutó la validación con numpy 2.4.1, MuJoCo 3.10.0 y ONNX Runtime 1.24.4 en dos procesos Linux x86_64.
- Compatibilidad con GPU de consumo: no es un requisito; el propio autor documenta ejecución en CPU.
- Opciones de despliegue: ONNX Runtime (versión 1.24.4 empleada en la validación) dentro del runner de la Microduck Arena; el simulador MuJoCo 3.10.0 se requiere para reproducir los episodios.
- Latencia y throughput: no disponibles de forma numérica en la información proporcionada; solo se documenta que dos procesos independientes obtuvieron los mismos resultados y la misma traza.

## Comparativa con modelos similares

| Política | Rol en este modelo | Licencia | Disponibilidad |
|---|---|---|---|
| `alinalabaz/microduck-tug-rating-v88` | Punto de partida de las semillas 1 y 3 | no declarada | Hugging Face |
| `alinalabaz/microduck-tug-rating-v66` | Punto de partida de la semilla 2 | no declarada | Hugging Face |
| `DenRakEiw/microduck-git-pull-force-v17zm-169009` | Punto de partida de la semilla 4 | no declarada | Hugging Face |
| `alinalabaz/microduck-tug-rating-v94` | Punto de partida de la semilla 5 | no declarada | Hugging Face |
| `alexhegit/microduck-tug-rocm` | Fuente incluida en el linaje de merge | Apache-2.0 | Hugging Face |

Comparativa por parámetros y contexto: no disponible, porque ninguna de las políticas comparadas declara número de parámetros ni longitud de contexto. Comparativa de rendimiento detallada frente a políticas rivales distintas de las de punto de partida: no disponible en la información proporcionada.

## Limitaciones y advertencias

- Uso exclusivamente en simulación: la model card indica explícitamente «Simulation only» y «Not a controller for a real robot». No debe desplegarse sobre hardware físico.
- Ámbito muy reducido: la política está entrenada y ajustada específicamente para la tarea Tug of War de Microduck Arena; no se documenta generalización a otras tareas, morfologías u observaciones.
- Evaluación concreta: los resultados publicados corresponden a cinco episodios de rating y a episodios de copa evaluados con la red de `microduck-tug-cup8-a66-g66-centre`; las mejoras aportadas por la búsqueda local son en algunos casos marginales (0,000173 cm en la semilla 3), lo que sugiere que el margen real sobre el baseline ya era pequeño.
- Dependencia de la versión del entorno: los resultados se obtuvieron con versiones específicas (MuJoCo 3.10.0, ONNX Runtime 1.24.4, numpy 2.4.1, runner 5). Cambios de versión pueden alterar la puntuación y la traza.
- Licencias: el modelo no declara licencia propia; la model card advierte de que las fuentes de otros autores no declaran licencia y no se han relicenciado, que solo `alexhegit` es Apache-2.0 y que no se pidió permiso a los autores antes de publicar. Uso comercial en producción: no recomendado sin revisión legal explícita.
- Riesgo de alucinación, sesgos y limitaciones idiomáticas: no aplican en el sentido habitual, ya que no es un modelo de lenguaje; sin embargo, no existe documentación sobre sesgos del comportamiento de la política en episodios fuera de distribución.
- Historial de duplicación y trazabilidad: con 19 checkpoints base y `base_model_relation: merge`, la trazabilidad completa depende del fichero `NOTICE` y de las model cards de las fuentes; cualquier uso en producción debería documentar el linaje con revisión exacta como hace el autor.
- Reproducibilidad: existe un recibo de replay (`x86-replay-receipt.json`) y un SHA-256 de la política; sin ellos, no es posible verificar que el fichero ONNX distribuido coincide con el evaluado.

## Enlaces

- Repositorio del modelo en Hugging Face: https://huggingface.co/jrubiosainz/microduck-tug-r602-7a7905d4
- Espacio de Microduck Arena (Pollen Robotics): https://huggingface.co/spaces/pollen-robotics/microduck-arena
- Fuente citada como punto de partida de las semillas 1 y 3: https://huggingface.co/alinalabaz/microduck-tug-rating-v88
- Fuente citada como punto de partida de la semilla 2: https://huggingface.co/alinalabaz/microduck-tug-rating-v66
- Fuente citada como punto de partida de la semilla 4: https://huggingface.co/DenRakEiw/microduck-git-pull-force-v17zm-169009
- Fuente citada como punto de partida de la semilla 5: https://huggingface.co/alinalabaz/microduck-tug-rating-v94
- Fuente con licencia Apache-2.0 citada en la model card: https://huggingface.co/alexhegit/microduck-tug-rocm
- Fuente del linaje de los episodios de copa: https://huggingface.co/jrubiosainz/microduck-tug-cup8-a66-g66-centre
- Repositorio de `rumezhak` citado como base de la cup8: https://huggingface.co/rumezhak/microduck-tug-cup7-tug14-search-own
- Repositorio de `DenRakEiw` citado como base de la cup7: https://huggingface.co/DenRakEiw/microduck-songkran-duck-tug14
- Ficheros de evidencia citados en la model card (`x86-replay-receipt.json`, `NOTICE`): disponibles en la raíz del repositorio de Hugging Face.
