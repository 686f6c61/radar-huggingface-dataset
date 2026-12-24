# cagataydev/microduck-arena-hammer

## Resumen

Hammer es una política de control entrenada para la competición de simulación MicroDuck Arena, concretamente en la modalidad de "tug of war" (tira y afloja) entre dos robots tipo pato. Lo desarrolla el usuario independiente cagataydev y se distribuye como un modelo ONNX de política robótica (pipeline `robotics`) que se ejecuta dentro del evaluador oficial de la Arena de Pollen Robotics. El modelo resuelve un problema de control continuo: generar comandos de articulaciones a 50 Hz para arrastrar al rival hacia el foso con una sincronización fina de cambio de postura.

La relevancia del modelo es acotada y muy específica: se trata de un export de competición destinado exclusivamente a entornos simulados, no validado para robots físicos. La política es feed-forward, no tiene acceso ni al seed, ni al bando, ni al estado del oponente, y recibe un vector de entrada de 61 valores para producir 14 objetivos de articulación. Su resultado oficial en la Arena es de 152,890 cm con 5/5 victorias por foso, y en pruebas posteriores sobre 256 y 512 inicios nuevos mantiene tasas de victoria muy altas pero con algunos fallos registrados.

Su interés técnico reside en la metodología de entrenamiento (búsqueda evolutiva sobre MuJoCo partiendo de una política de referencia) y en servir como ejemplo reproducible de políticas de control compactas exportadas a ONNX dentro de un framework de benchmarking robótico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible. Política feed-forward de control robótico; entrada de 61 valores, salida de 14 objetivos de articulación a 50 Hz |
| Parametros totales | No disponible |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No aplica (política de control, no modelo de lenguaje) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No aplica (modelo de robótica no lingüístico) |
| Licencia | No disponible |
| Formato de pesos | ONNX (`policy.onnx`) |

## Arquitectura y entrenamiento

La política es feed-forward y controla tanto el inicio como ambos bandos, sin entradas para el seed, el lado o el estado del oponente. Recibe un vector de 61 valores y emite 14 objetivos de articulación a 50 Hz. El entrenamiento partió de la referencia T20-500 de Pollen Robotics y del controlador anterior Counterpull del mismo autor, conservando su retroalimentación de balance y optimizando los objetivos de patas y cuello mediante búsqueda evolutiva en MuJoCo. El comando anterior de giro de cabeza actúa como señal de fase continua.

La optimización usó inicios aleatorios independientes y un reloj acortado, con cribado de finalistas en inicios separados y selección final por la puntuación de Linux en cinco inicios entre los candidatos que además ganaron 13 comprobaciones extra. El propio autor advierte de que ese proceso de selección puede sobreestimar las ganancias. La validación separada juega 32 inicios no vistos desde ambos lados con el reloj completo de 45 segundos y registró 64/64 victorias por foso con una media de 146,186 cm. De las 13 comprobaciones extra en Linux, 13 fueron victorias por foso y 0 por marcador. Los movimientos exportados pueden implicar inclinaciones profundas y contacto con el suelo.

## Capacidades

- Control de locomoción y tracción en simulación para la modalidad tug of war de MicroDuck Arena.
- Generación de 14 objetivos articulares a 50 Hz a partir de un vector de 61 sensores.
- Comportamiento de estirada rápida combinado con un cambio de postura sincronizado cuando el oponente se acerca al foso.
- Política única que cubre todos los inicios y ambos bandos sin conocer el lado ni el seed.
- Señal de fase continua derivada del comando previo de giro de cabeza.
- Ejecución en el evaluador oficial de la Arena (Python 3.12, runner versión 5) y mediante la CLI del checkout de la Arena.
- No aplica: generación de texto, visión, tool calling, capacidades multilingües ni razonamiento en varios pasos.

## Casos de uso

- Evaluación reproductiva de políticas de competición: el paquete incluye `policy.onnx`, `manifest.json`, `evaluation.json`, `SHA256SUMS`, `official.json`, `frozen.json` y `paired.json`, lo que permite reproducir la puntuación oficial y las pruebas de 256 inicios con la CLI `uv run arena score policy.onnx --event tug-of-war`.
- Punto de partida para optimización evolutiva en MuJoCo: sirve como semilla o línea base al optimizar patas y cuello sobre las referencias T20-500 y Counterpull para generar nuevos controladores competidores.
- Estudio de selección de candidatos y sobreajuste en búsqueda evolutiva: al mostrar el autor que la selección con cinco inicios puede sobreestimar las ganancias, el modelo es útil como caso de estudio sobre sesgo de selección y necesidad de validaciones separadas.
- Benchmark de estabilidad y fallos raros: los resultados del autor (253/256 victorias por foso y dos ensayos con fallo a −200 cm en un conjunto, y 2 reinicios del simulador en el otro) permiten estudiar la tasa de fallos raros de una política determinista en inicios no vistos.
- Reproducción de competiciones de la MicroDuck Arena: cargando el modelo en el Space `pollen-robotics/microduck-arena` se puede revivir el combate en el fragmento `#/r/01MABAG9HS6AKNE75HXWTG` y compararlo con Counterpull sobre los mismos inicios.
- Análisis de locomoción y contacto en simulación: el modelo permite estudiar cómo una política feed-forward sin observación del oponente logra tracción con inclinaciones profundas y contacto con el suelo, inspeccionando `race.mp4` y `replay.mp4`.
- Integración como ejemplo de export ONNX de bajo coste: al no requerir GPU potente ni pesos lingüísticos, sirve como prueba de humo de pipelines ONNX de control en entornos de CI o de laboratorio.

## Benchmarks y rendimiento

Resultados publicados por el autor (los únicos disponibles; no son comparables con benchmarks de modelos de lenguaje):

| Modelo | Arena | Victorias por foso | Mediana en éxitos | Media en todos los inicios |
|---|---:|---:|---:|---:|
| Counterpull (frozen, 256 inicios) | 147,459 cm | 256/256 | 145,527 cm | 144,835 cm |
| Hammer (frozen, 256 inicios) | 152,890 cm | 256/256 | 149,314 cm | 147,536 cm |
| Counterpull (256 inicios nuevos) | 147,459 cm | 256/256 | 145,506 cm | 144,814 cm |
| Hammer (256 inicios nuevos) | 152,890 cm | 253/256 | 149,929 cm | 144,384 cm |

Otros resultados reportados: puntuación oficial en Linux de 152,890 cm con 5/5 victorias por foso (lados alternando entre los cinco combates); validación separada de 64/64 victorias por foso con media de 146,186 cm; en los 256 inicios nuevos, dos ensayos puntuados como fallos a −200 cm cada uno; 13/13 victorias por foso en las 13 comprobaciones extra de Linux. Todos los resultados se obtuvieron con Arena 0.7.0, runner 5, sobre Linux x86-64, con las políticas congeladas antes de las pruebas. No se han publicado resultados de benchmarks en la información disponible más allá de estos datos de simulación.

## Requisitos de hardware

- VRAM estimada: no disponible. El repositorio ocupa 0,0 GB y la política se exporta como ONNX con 61 entradas y 14 salidas, por lo que la inferencia es extremadamente ligera y no requiere aceleración.
- GPU recomendadas: no disponible; el autor no especifica hardware. La evaluación se ejecutó en Linux x86-64 con Arena 0.7.0 y runner 5.
- Cabe en cualquier GPU de consumo (y previsiblemente en CPU), aunque no se publican cifras de requisitos ni de consumo de memoria.
- Opciones de despliegue: export ONNX ejecutable con el evaluador de la Arena (Python 3.12, runner 5) y la CLI del checkout (`uv run arena score policy.onnx --event tug-of-war`). El motor de simulación es MuJoCo según la descripción del entrenamiento. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no son aplicables a este tipo de política.
- Latencia y throughput: no disponible. Se conoce únicamente la frecuencia de los comandos de la política, 50 Hz, y el reloj de competición de 45 segundos. Para carreras, la CLI busca velocidades de comando y puede seleccionar un ajuste distinto.

## Comparativa con modelos similares

| Modelo | Tipo | Arena | Victorias por foso | Media en todos los inicios | Licencia | Disponibilidad |
|---|---|---:|---:|---:|---|---|
| Hammer | Política ONNX de control (tug of war) | 152,890 cm | 253/256 en conjunto de 256 inicios | 144,384 cm (segundo conjunto) | No disponible | Hugging Face (`cagataydev/microduck-arena-hammer`) |
| Counterpull | Política ONNX de control (tug of war) | 147,459 cm | 256/256 | 144,814 cm (segundo conjunto) | No disponible | Hugging Face (`cagataydev/microduck-arena-counterpull`) |
| T20-500 reference | Política de referencia de Pollen Robotics | No disponible | No disponible | No disponible | No disponible | GitHub `pollen-robotics/microduck-challenges` |
| Built-in reference | Referencia integrada de la Arena | No disponible | No disponible | No disponible | No disponible | Incluida en el evaluador de la Arena |

Hammer supera a Counterpull en la puntuación oficial de la Arena (152,890 frente a 147,459 cm) y en mediana sobre éxitos en ambos conjuntos, pero pierde en la media global del segundo conjunto de 256 inicios nuevos (144,384 frente a 144,814 cm) y presenta dos ensayos con fallo a −200 cm, mientras que Counterpull no registra fallos en ese conjunto. El propio autor señala que Counterpull tuvo la mejor media en todos los inicios en esa prueba.

## Limitaciones y advertencias

- Solo simulación: el autor indica explícitamente que el export es de competición y no ha sido validado para robots físicos; recomienda mantenerlo apartado de robots reales.
- Restricciones de licencia: la licencia no está disponible, por lo que no se puede confirmar el uso comercial ni las condiciones de redistribución.
- No supera de forma consistente a Counterpull: en el conjunto de 256 inicios nuevos la media global de Hammer es inferior y registra fallos puntuales (dos ensayos a −200 cm), de modo que el resultado superior en la Arena no garantiza mejor rendimiento medio.
- Sesgo de selección reconocido por el autor: la selección final entre candidatos mediante la puntuación de cinco inicios en Linux puede sobreestimar las ganancias observadas.
- La nueva muestra de 256 inicios no descarta fallos raros; con 2 reinicios del simulador en el primer conjunto se confirma la presencia de comportamientos anómalos no sistemáticos.
- Determinismo limitado por el entorno: los resultados dependen de la versión del evaluador (Arena 0.7.0, runner 5), el sistema operativo (Linux x86-64) y el conjunto de inicios; las comparaciones entre conjuntos no son directamente acumulables.
- Comportamiento físicamente agresivo: los movimientos exportados pueden incluir inclinaciones profundas y contacto con el suelo, y una victoria por marcador puede producirse incluso después de caer sobre la plataforma, lo que limita su transposición a dinámicas reales.
- Dependencia del comando de giro de cabeza como señal de fase: sin esa señal previa la política no dispone del mismo contexto temporal.
- Ausencia de información de idiomas y de tamaños de parámetros: los campos de idiomas y parámetros figuran como no disponibles, y no se puede estimar complejidad computacional interna más allá de las dimensiones de entrada y salida.
- No es un modelo de lenguaje: no tiene capacidades de texto, código, visión ni razonamiento; su evaluación debe hacerse con las herramientas de la Arena y no con benchmarks estándar de LLM.

## Enlaces

- Hugging Face del modelo: https://huggingface.co/cagataydev/microduck-arena-hammer
- Modelo comparable Counterpull: https://huggingface.co/cagataydev/microduck-arena-counterpull
- Revisión de competición: https://huggingface.co/cagataydev/microduck-arena-hammer/tree/e001c3f2055c7cfaea35af248b058c048f8afb79
- Evaluador/Space de la Arena: https://huggingface.co/spaces/pollen-robotics/microduck-arena
- Resultado oficial en la Arena: https://huggingface.co/spaces/pollen-robotics/microduck-arena#/r/01MABAG9HS6AKNE75HXWTG
- Repositorio de retos MicroDuck: https://github.com/pollen-robotics/microduck-challenges/tree/5cee942d8b434aafd395070facb659034aac3b5e
- Referencia T20-500: https://github.com/pollen-robotics/microduck-challenges/blob/5cee942d8b434aafd395070facb659034aac3b5e/src/microduck_challenges/tug_of_war/reference.onnx
- Ficheros del modelo: `./policy.onnx`, `./manifest.json`, `./evaluation.json`, `./SHA256SUMS`, `./official.json`, `./frozen.json`, `./paired.json`
- Vídeos y material de la model card: `./media/preview.mp4`, `./race.mp4`, `./replay.mp4`, `./film.json`, `./race.jpg`, `./poster.png`
