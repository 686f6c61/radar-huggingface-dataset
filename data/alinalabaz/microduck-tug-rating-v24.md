# alinalabaz/microduck-tug-rating-v24

## Resumen

`alinalabaz/microduck-tug-rating-v24` es una política de control entrenada para la modalidad Tug of War de la Microduck Arena, una competición de simulación organizada en torno a robots tipo Microduck (plataforma de bajo coste de Pollen Robotics). El modelo lo publica el usuario `alinalabaz` y se distribuye como un único fichero ONNX con 61 observaciones de entrada y 14 acciones de salida, etiquetado con el pipeline `robotics` y la librería `microduck`.

El artefacto es un híbrido: por un lado, contiene cinco "tapes" de acciones en lazo abierto que replican las cinco rondas de rating (semillas 1 a 5) grabadas a partir de `jrubiosainz/microduck-tug-r26-ef18844f` y refinadas con búsqueda local estocástica; por otro, contiene una red neuronal de cuatro capas afinada con PPO contra el campo de la copa, que se activa en cualquier ronda que no sea de rating (incluidas todas las de copa, que arrancan de semillas aleatorias secretas).

Su relevancia es acotada pero clara para quien sigue la arena: obtiene una puntuación de rating de 169,005697 cm, ligeramente por encima de la entrada líder previa (`tug-r26 search remix`, 169,005677 cm) y de la versión anterior del propio autor (`tug-r23`, 169,005541 cm). No es un controlador para robot real: la propia model card lo declara explícitamente como simulación.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Red neuronal de 4 capas (perceptrón) exportada a ONNX; política de control con memoria de la acción previa |
| Parámetros totales | No disponible (el repositorio ocupa 0.0 GB según Hugging Face) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (entrada fija de 61 observaciones, salida de 14 acciones) |
| Tipos de cuantización | No disponible |
| Idiomas soportados | No disponible (modelo de control robótico, no de lenguaje) |
| Licencia | No disponible |
| Formato de pesos | ONNX (fichero único) |

## Arquitectura y entrenamiento

La política es un una red de cuatro capas que mapea 61 observaciones del entorno a 14 acciones. El punto de partida de la red es `rumezhak/microduck-tug-cup7-tug14-search-own` (revisión `916771bdb7e9273f943ec581f8b6783e2aa2d125`), que a su vez deriva de `DenRakEiw/microduck-songkran-duck-tug14` (revisión `b4d99d68`, capas ocultas y escala de observación) con la última capa y la media del normalizador reajustadas por `rumezhak`. Sobre ese punto de partida, `alinalabaz` ejecutó siete rondas consecutivas de ajuste fino con PPO en el entorno de entrenamiento de Tug of War de los organizadores; el cambio máximo en cualquier peso fue de 0,088 y el típico de 0,01, y el normalizador de observaciones quedó intacto.

El componente de rating es distinto: cinco tapes en lazo abierto, uno por semilla, grabados a partir de `jrubiosainz/microduck-tug-r26-ef18844f@f8fc91bc` (run `01MAQPXKPSFKPBK1DC6G27`, publicado el 2026-12-25T23:00:04Z) y refinados con búsqueda local estocástica sobre el evaluador de la Arena, que modifica unas pocas acciones cerca del final de la ronda y conserva el cambio si la puntuación sube. Como la puntuación es un entero de 32 bits, los incrementos mínimos son de 0,000006 cm. La política reconoce el inicio de una ronda de rating por los ángulos articulares de la pose inicial y reproduce el tape correspondiente, usando como clave la acción emitida en el paso anterior. En las rondas de copa, que arrancan de semillas aleatorias secretas, ningún tape se dispara y actúa siempre la red.

## Capacidades

- Control robótico en simulación para la modalidad Tug of War de Microduck Arena: tracción coordinada del robot contra un oponente.
- Ejecución de secuencias de acción en lazo abierto memorizadas (cinco tapes de rating, uno por semilla).
- Política reactiva entrenada con RL para rondas de copa con semillas aleatorias no vistas durante el desarrollo.
- Inferencia en un único fichero ONNX con entrada fija de 61 dimensiones y salida de 14 dimensiones.
- Sin capacidades de lenguaje, visión, tool calling ni razonamiento multi-paso: no es un modelo de propósito general.

## Casos de uso

- Participación en la Microduck Arena (Tug of War): el modelo está pensado para subirse como entrada de la competición en el Space `pollen-robotics/microduck-arena`, donde se evalúa en las rondas de rating y de copa.
- Reproducción de resultados de rating: los cinco tapes permiten reproducir puntuaciones concretas por semilla (169,05416 cm en semilla 1, 169,12669 cm en semilla 2, 168,82380 cm en semilla 3, 169,46701 cm en semilla 4 y 168,55683 cm en semilla 5), útil para auditar evaluaciones de otros participantes.
- Investigación en búsqueda local sobre políticas: el método descrito (perturbar acciones al final de la ronda y aceptar mejoras sobre el evaluador de la Arena) sirve como caso de estudio de optimización de recompensa en entornos con puntuaciones discretas de 32 bits.
- Estudio de ajuste fino con PPO sobre políticas de control pequeñas: el modelo documenta con precisión el punto de partida, el número de iteraciones (siete) y la magnitud de los cambios de pesos, lo que facilita analizar la estabilidad del entrenamiento.
- Reutilización del componente de red en rondas con semilla oculta: cualquier ronda de copa donde los tapes no apliquen puede beneficiarse de la red afinada contra el campo de la copa.
- Comparación de estrategias entre participantes: los tapes compartidos con las entradas `git-pull-force` de DenRakEiw permiten aislar el efecto de la red frente al de los tapes en el rendimiento final.

## Benchmarks y rendimiento

| Ronda / métrica | Resultado de este modelo | Referencia |
|---|---|---|
| Rating global | 169,005697 cm | 169,005677 cm (`jrubiosainz/tug-r26 search remix`); 169,005541 cm (`alinalabaz/tug-rating-v23`) |
| Semilla 1 | 169,05416 cm (+0,00009 cm por búsqueda local) | 169,05407 cm en `jrubiosainz/microduck-tug-r26-ef18844f@f8fc91bc` |
| Semilla 2 | 169,12669 cm (+0,00000 cm) | 169,12669 cm en el origen |
| Semilla 3 | 168,82380 cm (+0,00000 cm) | 168,82380 cm en el origen |
| Semilla 4 | 169,46701 cm (+0,00000 cm) | 169,46701 cm en el origen |
| Semilla 5 | 168,55683 cm (+0,00001 cm) | 168,55682 cm en el origen |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible; el modelo no es de lenguaje y la única métrica reportada es la puntuación de rating de la Arena, con resolución de 0,000006 cm.

## Requisitos de hardware

- VRAM estimada: no disponible. El repositorio ocupa 0.0 GB en Hugging Face y el fichero es un único ONNX de una red de cuatro capas con 61 entradas y 14 salidas, por lo que el peso real es mínimo.
- GPU recomendadas: no se especifican. Por el tamaño del artefacto, la inferencia debería funcionar en CPU y en cualquier GPU consumer, aunque la model card no aporta datos de despliegue.
- Cabe en GPU consumer: sí, previsiblemente cualquiera, dado el reducido número de entradas y salidas y la profundidad de cuatro capas, aunque no hay mediciones publicadas.
- Opciones de despliegue: el modelo se distribuye en ONNX y declara la librería `microduck`; el autor no detalla runtime (ONNX Runtime, etc.) ni el evaluador concreto de la Arena más allá de mencionar "the Arena's own evaluator".
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Contexto / entrada | Rating | Licencia | Disponibilidad |
|---|---|---|---|---|
| `alinalabaz/microduck-tug-rating-v24` (este) | 61 obs. → 14 acciones | 169,005697 cm | No disponible | Hugging Face, 0 descargas, 0 likes |
| `jrubiosainz/microduck-tug-r26-ef18844f` | Política Microduck Tug | 169,005677 cm (líder previo del rating) | No disponible | Hugging Face |
| `alinalabaz/microduck-tug-rating-v23` | 61 obs. → 14 acciones | 169,005541 cm | No disponible | Hugging Face |
| `rumezhak/microduck-tug-cup7-tug14-search-own` | Punto de partida de la red | No disponible en esta ficha | No disponible | Hugging Face |
| `DenRakEiw/microduck-songkran-duck-tug14` | Base de las capas ocultas | No disponible en esta ficha | No disponible | Hugging Face |

Otro participante comparable mencionado en la model card es GinDuck con su entrada "Tug Norris" (2026-12-13), que puntúa igual que `jrubiosainz/microduck-tug-cup7-rocm-2c9884b2` hasta cinco decimales en las cinco rondas de rating; su disponibilidad y licencia no se detallan.

## Limitaciones y advertencias

- Solo simulación: la model card advierte explícitamente de que no es un controlador para un robot real.
- Licencia no disponible: no se puede asumir uso comercial ni redistribución; los términos no se especifican.
- Dependencia fuerte de las semillas: el componente de rating son cinco tapes en lazo abierto; fuera de esas cinco poses iniciales no aporta nada y delega en la red.
- La red no es original: procede de `rumezhak/microduck-tug-cup7-tug14-search-own` y, en última instancia, de `DenRakEiw/microduck-songkran-duck-tug14`. Los cambios realizados por `alinalabaz` son pequeños (máximo 0,088 por peso) y las ganancias de rating atribuibles a la búsqueda local están en el orden de 0,00001 a 0,00009 cm, es decir, al nivel de la resolución de la métrica (0,000006 cm).
- Riesgo de sobreajuste al evaluador: la búsqueda local se ejecuta contra el evaluador de la Arena modificando acciones al final de cada ronda; la mejora es marginal y puede no transferir fuera de esas condiciones.
- Origen incierto de algún tape: el autor indica que la entrada "Tug Norris" de GinDuck puntúa igual que `jrubiosainz/microduck-tug-cup7-rocm-2c9884b2` hasta cinco decimales y que desconoce cuál de las dos llegó antes; los tapes se grabaron de los ficheros de `jrubiosainz`.
- Repositorio sin métricas de uso: 0 descargas y 0 likes en el momento de la consulta; no hay evidencias de validación independiente.
- No dispone de idiomas, ventana de contexto ni capacidades de generación: no debe evaluarse como un LLM.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alinalabaz/microduck-tug-rating-v24
- Microduck Arena (Space): https://huggingface.co/spaces/pollen-robotics/microduck-arena
- Punto de partida de la red: https://huggingface.co/rumezhak/microduck-tug-cup7-tug14-search-own
- Base de las capas ocultas: https://huggingface.co/DenRakEiw/microduck-songkran-duck-tug14
- Entrada de rating de referencia: https://huggingface.co/jrubiosainz/microduck-tug-r26-ef18844f
- Versión anterior del autor: https://huggingface.co/alinalabaz/microduck-tug-rating-v23
