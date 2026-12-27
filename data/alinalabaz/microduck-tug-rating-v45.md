# alinalabaz/microduck-tug-rating-v45

## Resumen
`alinalabaz/microduck-tug-rating-v45` es una política neuronal para el juego de "tirar de la cuerda" (Tug of War) de la Microduck Arena, un entorno de simulación robótica de Pollen Robotics. Lo publica el usuario alinalabaz como un archivo ONNX único con 61 observaciones de entrada y 14 acciones de salida, pensado exclusivamente para la simulación y no como controlador de un robot real. Es un remix que combina cinco cintas de acciones previamente publicadas por DenRakEiw y jrubiosainz con una red neuronal afinada por refuerzo.

El modelo resuelve dos regímenes de uso distintos: en los cinco combates de rating, reconoce la pose inicial y reproduce la cinta de acciones correspondiente; en el resto de combates (todos los de copa), ejecuta la red neuronal afinada desde el primer paso. La red parte de `rumezhak/microduck-tug-cup7-tug14-search-own`, a su vez derivada de `DenRakEiw/microduck-songkran-duck-tug14`, y ha pasado por siete rondas secuenciales de ajuste por refuerzo, con cambios de peso máximos de 0,088 y cambios típicos de 0,01, sin tocar el normalizador de observaciones.

Su relevancia es de nicho: se trata de una entrada de ranking para la Microduck Arena, con una puntuación de 169,007223 cm, que supera ligeramente a `tug-rating-v44` (169,007034 cm) y a la entrada líder previa de jrubiosainz, `tug-r106 search remix` (169,007171 cm). El repositorio está vacío (0,0 GB), no tiene descargas, ni likes, ni licencia, ni idiomas declarados.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal de cuatro capas en formato ONNX, 61 observaciones de entrada y 14 acciones de salida (no se especifica tipo de capa) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (política de decisión por paso, sin contexto textual) |
| Tipos de cuantizacion | no disponible (se distribuye en ONNX) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | ONNX (archivo único) |

## Arquitectura y entrenamiento
El modelo es una red de cuatro capas exportada a ONNX que recibe 61 observaciones y emite 14 acciones. Sobre ella se superpone un mecanismo de reconocimiento de pose inicial: si detecta el inicio de un combate de rating por los ángulos articulares de la pose de partida, reproduce la cinta de acciones asociada a ese semilla, indexada por la acción emitida en el paso anterior. Para cualquier otro combate (todos los de copa, que parten de una semilla aleatoria secreta), no se activa ninguna cinta y actúa la red neuronal desde el primer paso.

El entrenamiento combina dos fuentes. Las cinco cintas de rating provienen de reproducciones de combates publicados por terceros: semilla 1 de `DenRakEiw/microduck-git-pull-force-v17u-169007@e367ed8d`, semillas 2 y 4 de `jrubiosainz/microduck-tug-r106-119bd6f7@c2ac8758`, semilla 3 de `jrubiosainz/microduck-tug-r27-8ad6477d@09609730` y semilla 5 de `jrubiosainz/microduck-tug-r79-c0ff0158@9dbd36d5`. La red de copa parte de `rumezhak/microduck-tug-cup7-tug14-search-own@916771bd` y se ajusta con siete ejecuciones de aprendizaje por refuerzo contra el campo de la copa, con cambios de pesos acotados a 0,088 como máximo.

## Capacidades
- Control de política en simulación robótica: mapea 61 observaciones en 14 acciones discretas o continuas de actuación.
- Reconocimiento de pose inicial y reproducción determinista de cintas de acciones para cinco semillas de rating concretas.
- Ajuste de precisión en la tarea de tirar de la cuerda en la Microduck Arena, con resultado de 169,007223 cm.
- Ejecución desde el primer paso en combates de copa sin conocimiento previo del inicio.
- No es un modelo de lenguaje: no genera texto, no razona en lenguaje natural, no soporta tool calling ni agentes.
- No dispone de capacidades multilingües, visión, audio ni modo de razonamiento.

## Casos de uso
- Entrada de ranking en la Microduck Arena: usar el modelo como participante en los combates de rating para obtener una puntuación oficial de 169,007223 cm y comparar contra otras entradas publicadas.
- Participación en combates de copa: el modelo actúa como política de copa desde el primer paso, ignorando las cintas, en enfrentamientos con semilla aleatoria.
- Investigación de aprendizaje por refuerzo en robótica simulada: sirve como punto de partida o referencia para estudios de fine-tuning por RL iterativo sobre redes de cuatro capas.
- Benchmark de metajuego de remixes: permite trazar la cadena de linajes entre entradas de la arena (DenRakEiw, jrubiosainz, rumezhak) y evaluar cuánto aporta cada ronda de ajuste.
- Replicación de políticas deterministas: el mecanismo de cintas indexadas por acción previa permite reproducir exactamente trayectorias registradas en combates concretos.
- Educación y divulgación sobre políticas de control en entornos simulados de bajo coste: el archivo ONNX único y la ausencia de dependencias pesadas facilitan la inspección y la ejecución en entornos de demostración.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible. Los únicos datos cuantitativos son las puntuaciones de combate de rating por semilla y la puntuación global:

| Semilla de rating | Resultado |
|---|---|
| Semilla 1 | 169,05867 cm |
| Semilla 2 | 169,12681 cm |
| Semilla 3 | 168,82380 cm |
| Semilla 4 | 169,46883 cm |
| Semilla 5 | 168,55799 cm |
| Global | 169,007223 cm |

## Requisitos de hardware
- VRAM estimada: no disponible; el repo ocupa 0,0 GB y el archivo ONNX es muy pequeño, por lo que la inferencia cabe holgadamente en cualquier GPU consumer y probablemente en CPU.
- GPU recomendadas: no disponible; por el tamaño del modelo, cualquier GPU con soporte de ONNX Runtime es suficiente.
- Cabe en GPU consumer: sí, previsiblemente en cualquier GPU consumer (los requisitos exactos no están publicados).
- Opciones de despliegue: ONNX Runtime; el entorno de simulación de la Microduck Arena.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares
| Modelo | Contexto / entrada | Resultado | Licencia | Disponibilidad |
|---|---|---|---|---|
| `alinalabaz/microduck-tug-rating-v45` | 61 obs -> 14 acciones | 169,007223 cm | no disponible | pública en Hugging Face |
| `alinalabaz/microduck-tug-rating-v44` | 61 obs -> 14 acciones | 169,007034 cm | no disponible | pública en Hugging Face |
| `jrubiosainz/microduck-tug-r106-119bd6f7` (search remix) | 61 obs -> 14 acciones | 169,007171 cm | no disponible | pública en Hugging Face |
| `rumezhak/microduck-tug-cup7-tug14-search-own` | 61 obs -> 14 acciones | no disponible | no disponible | pública en Hugging Face |

## Limitaciones y advertencias
- Solo para simulación: la propia model card indica que no es un controlador para un robot real.
- No tiene licencia declarada, lo que impide determinar condiciones de uso comercial o redistribución.
- No se declaran idiomas ni tipo de cuantización, y el repositorio está vacío (0,0 GB), por lo que el archivo ONNX no está disponible en el espacio público del repo.
- Su rendimiento en combates de rating depende de la coincidencia exacta de la pose inicial; fuera de las cinco semillas registradas, no hay cintas y actúa la red de copa.
- La red de copa solo se ha afinado contra el campo de copa de la arena y no hay validación fuera de ese entorno.
- No hay datos de sesgos, robustez ni comportamiento en escenarios no simulados.
- La puntuación global del modelo, creatividad y grado de dependencia de las cintas de terceros (DenRakEiw, jrubiosainz, rumezhak) no son evaluables con la información disponible.

## Enlaces
- Hugging Face del modelo: https://huggingface.co/alinalabaz/microduck-tug-rating-v45
- Microduck Arena (Space de Pollen Robotics): https://huggingface.co/spaces/pollen-robotics/microduck-arena
- Modelo base rumezhak: https://huggingface.co/rumezhak/microduck-tug-cup7-tug14-search-own
- Modelo base jrubiosainz: https://huggingface.co/jrubiosainz/microduck-tug-r106-119bd6f7
- Modelo base DenRakEiw: https://huggingface.co/DenRakEiw/microduck-git-pull-force-v17u-169007
- Modelo base DenRakEiw (v17k): https://huggingface.co/DenRakEiw/microduck-git-pull-force-v17k-169006
- Modelo base jrubiosainz (r79): https://huggingface.co/jrubiosainz/microduck-tug-r79-c0ff0158
- Modelo base jrubiosainz (r27): https://huggingface.co/jrubiosainz/microduck-tug-r27-8ad6477d
