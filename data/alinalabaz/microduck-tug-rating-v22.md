# alinalabaz/microduck-tug-rating-v22

## Resumen

microduck-tug-rating-v22 es una política de control para robótica simulada publicada por el usuario alinalabaz en Hugging Face, etiquetada como participantes en la competición Tug of War de la Microduck Arena, un entorno de simulación del ecosistema Microduck impulsado por Pollen Robotics. El modelo resuelve una tarea muy concreta: el juego del "tirón" (tug of war) entre dos patos virtuales, donde la política debe maximizar la distancia de arrastre del pato rival antes de que este caiga a la fosa.

El artefacto es un único fichero ONNX con 61 observaciones de entrada y 14 acciones de salida. Se compone de dos mecanismos diferenciados: cinco "tapes" (secuencias) de acciones en bucle abierto para los cinco combates de rating conocidos, identificados a partir de los ángulos articulares de la pose inicial, y una red neuronal de cuatro capas afinada mediante aprendizaje por refuerzo que actúa en cualquier otro combate, incluidos los de copa, donde la semilla es aleatoria y ningún tape llega a dispararse.

Su relevancia es acotada pero clara dentro del nicho: es un ejemplo de destilación iterativa y búsqueda local cooperativa entre varios autores sobre un banco de evaluación común, con una puntuación de rating de 169,005517 cm. No es una política para robots reales y su uso queda restringido a simulación y benchmarking dentro de la Microduck Arena.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal de 4 capas (perceptrón multicapa) exportada a ONNX, con normalizador de observaciones; 61 entradas y 14 salidas |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (política de control de un paso: observación actual a acción) |
| Tipos de cuantizacion | no disponible (el artefacto se distribuye en ONNX) |
| Idiomas soportados | no aplica (modelo de robótica, sin texto) |
| Licencia | no disponible |
| Formato de pesos | ONNX |
| Librería | microduck |
| Pipeline | robotics |
| Tamaño del repo | 0,0 GB (pesos no disponibles en el espacio de metadatos) |
| Descargas | 0 |
| Likes | 0 |

## Arquitectura y entrenamiento

La política combina dos componentes. Para los cinco combates de rating (semillas 1 a 5), el modelo mantiene cinco secuencias de acciones en bucle abierto que reconoce a partir de los ángulos articulares de la pose inicial y reproduce en función de la acción emitida en el paso anterior. Para cualquier otro combate, y en particular los de copa, opera la red neuronal: cuatro capas cuyo punto de partida es rumezhak/microduck-tug-cup7-tug14-search-own en la revisión 916771bdb7e9273f943ec581f8b6783e2aa2d125 (capas ocultas y escala de observación procedentes de DenRakEiw/microduck-songkran-duck-tug14, con la última capa y la media del normalizador reajustadas por rumezhak).

El entrenamiento de la red consistió en siete ejecuciones consecutivas de aprendizaje por refuerzo contra el campo de la copa, con un desplazamiento máximo de cualquier peso de 0,088 y un cambio típico de 0,01; el normalizador de observaciones quedó intacto respecto al punto de partida. Los tapes de rating proceden de grabaciones de entradas de DenRakEiw y jrubiosainz, y sobre cada uno se aplicó una búsqueda local estocástica que modifica unas pocas acciones cerca del final del combate y conserva el cambio si mejora la puntuación del evaluador de la Arena; las ganancias declaradas van de 0,00000 a 0,00014 cm (una puntuación de rating es un número de 32 bits que avanza en pasos de 0,000006 cm). La información disponible no detalla hiperparámetros, número de episodios ni composición del conjunto de entrenamiento.

## Capacidades

- Control robótico en simulación: genera acciones de 14 dimensiones a partir de 61 observaciones del estado articular y de la pose del entorno.
- Reconocimiento de la pose inicial: identifica la semilla de rating a partir de los ángulos articulares de la pose de arranque y selecciona el tape correspondiente.
- Ejecución de tapes en bucle abierto: reproduce cinco secuencias de acciones memorizadas, indexadas por la acción emitida en el paso previo.
- Política generalista para combates no memorizados: la red de cuatro capas actúa desde el primer paso en cualquier combate de copa con semilla aleatoria.
- Sin soporte de tool calling, function calling ni agentes multi-paso: es una política de control de un solo paso, no un modelo de lenguaje.
- Sin capacidades multilingües, de visión ni de audio.
- Sin modo de razonamiento explícito ni decodificación especulativa.

## Casos de uso

- Participación en combates de rating de la Microduck Arena: el modelo reproduce los cinco tapes memorizados y compite con una puntuación declarada de 169,005517 cm, por encima de tug-rating-v21 (169,004768 cm) y del remix de jrubiosainz (169,005356 cm).
- Combates de copa en la Arena: gracias a la red de cuatro capas, la política actúa desde el primer paso en enfrentamientos con semilla aleatoria, donde ningún tape llega a dispararse.
- Línea base para búsqueda local sobre políticas: los cinco tapes sirven como punto de partida reproducible para que otros participantes apliquen búsqueda estocástica sobre las acciones finales del combate.
- Estudio de cadenas de mejora cooperativa: el modelo documenta de forma trazable qué tape proviene de qué entrada (DenRakEiw, jrubiosainz, rumezhak), lo que permite analizar cómo se distribuye la mejora entre autores.
- Evaluación de destilación iterativa de políticas: la red procede de siete rondas de RL partiendo de una política publicada por terceros, un caso de estudio de ajuste fino progresivo con deriva de pesos pequeña (máximo 0,088 por peso).
- Integración en pipelines ONNX de inferencia en simulación: al ser un único fichero ONNX con 61 entradas y 14 salidas, se puede cargar en un runtime ONNX estándar dentro del bucle de evaluación de la Arena.
- Referencia en experimentos de memoria frente a generalización: comparar el comportamiento del tape memorizado con el de la red generalista sobre el mismo entorno.

## Benchmarks y rendimiento

Métricas declaradas por el autor (puntuación de rating en centímetros; no son benchmarks de modelos de lenguaje):

| Entrada | Puntuación (cm) | Fecha / observación |
|---|---|---|
| microduck-tug-rating-v22 (este modelo) | 169,005517 | 2026-12-25 |
| tug-rating-v21 (mismo autor) | 169,004768 | Red subyacente idéntica en el comportamiento de copa |
| jrubiosainz/tug-h five-bout remix | 169,005356 | Líder cuando se construyó esta entrada |

Desglose de los cinco combates de rating:

| Semilla | Puntuación (cm) | Ganancia de búsqueda local | Origen del tape |
|---|---|---|---|
| 1 | 169,05403 | +0,00000 | DenRakEiw/microduck-git-pull-force-v17-169005@4dbe6cac |
| 2 | 169,12659 | +0,00000 | jrubiosainz/microduck-tug-rating-h-27147739@42313abb |
| 3 | 168,82327 | +0,00014 | DenRakEiw/microduck-git-pull-force-v16-169004@d9cf8190 |
| 4 | 169,46693 | +0,00000 | jrubiosainz/microduck-tug-rating-h-27147739@42313abb |
| 5 | 168,55677 | +0,00000 | tug-cup8 del propio autor |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible; el peso del repositorio figura como 0,0 GB en los metadatos y la arquitectura es una red de cuatro capas, por lo que la huella esperada es mínima.
- GPU recomendadas: no disponible; no se especifican requisitos por parte del autor. Por el formato ONNX, la inferencia puede ejecutarse en CPU mediante ONNX Runtime.
- Cabe en GPU de consumo: previsiblemente sí, dado el tamaño reducido de la red, aunque no hay confirmación explícita en la información disponible.
- Opciones de despliegue: runtime ONNX dentro del evaluador de la Microduck Arena y librería microduck. No hay datos sobre integración con vLLM, llama.cpp, Ollama o TGI, que no son aplicables a este tipo de artefacto.
- Latencia y throughput: no disponibles. El autor no publica mediciones de tiempo por paso.

## Comparativa con modelos similares

| Modelo | Relación | Parámetros | Contexto | Rendimiento (rating) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| microduck-tug-rating-v22 | — | no disponible | no aplica | 169,005517 cm | no disponible | Hosting en Hugging Face, 0 descargas |
| tug-rating-v21 (mismo autor) | Predecesor con la misma red | no disponible | no aplica | 169,004768 cm | no disponible | Publicado en Hugging Face |
| jrubiosainz/tug-h five-bout remix | Candidato líder en el momento de la construcción | no disponible | no aplica | 169,005356 cm | no disponible | Publicado en Hugging Face |
| rumezhak/microduck-tug-cup7-tug14-search-own | Punto de partida de la red | no disponible | no aplica | no disponible | no disponible | Publicado en Hugging Face |
| GinDuck "Tug Norris" (2026-12-13) | Puntuación idéntica a jrubiosainz/rocm-2c9884b2 en los cinco combates | no disponible | no aplica | no disponible | no disponible | Publicado en Hugging Face |

## Limitaciones y advertencias

- Uso exclusivamente en simulación: el autor indica explícitamente que no es un controlador para un robot real.
- Licencia no disponible: no se puede confirmar si se permite el uso comercial ni bajo qué condiciones.
- El rendimiento en combates de rating depende íntegramente de tapes memorizados y no de la red; en esos escenarios la política es efectivamente en bucle abierto y no reacciona a perturbaciones inesperadas.
- La red de combate de copa es común a la de tug-rating-v21: en combates de copa el rendimiento es idéntico al de la versión anterior, sin mejora adicional en esa ruta.
- Mejoras marginales: la búsqueda local aporta entre 0,00000 y 0,00014 cm, del orden de una fracción del paso de cuantización de la puntuación (0,000006 cm), mediocre en términos de impacto práctico.
- Datos de entrenamiento y parámetros no documentados: no se conoce el número de episodios, la composición del conjunto ni el coste computacional de las siete ejecuciones de RL.
- Repositorio sin descargas ni likes en el momento de la consulta: no hay evidencia de uso comunitario ni de reproducción independiente de las puntuaciones.
- Riesgo de sobreajuste a la semilla: los tapes han sido optimizados con el propio evaluador de la Arena, por lo que la puntuación puede no generalizar fuera de ese banco de pruebas.
- Ambigüedad declarada por el propio autor sobre la autoría previa de los tapes: "Tug Norris" y rocm-2c9884b2 puntúan igual en los cinco combates y no se sabe cuál fue primero.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alinalabaz/microduck-tug-rating-v22
- Microduck Arena (Space de Pollen Robotics): https://huggingface.co/spaces/pollen-robotics/microduck-arena
- Punto de partida de la red: https://huggingface.co/rumezhak/microduck-tug-cup7-tug14-search-own
- Base de la capa oculta y escala de observación: https://huggingface.co/DenRakEiw/microduck-songkran-duck-tug14
- Entrada DenRakEiw/microduck-git-pull-force-v17-169005: https://huggingface.co/DenRakEiw/microduck-git-pull-force-v17-169005
- Entrada DenRakEiw/microduck-git-pull-force-v16-169004: https://huggingface.co/DenRakEiw/microduck-git-pull-force-v16-169004
- Entrada DenRakEiw/microduck-git-pull-force-rating-v2-169002: https://huggingface.co/DenRakEiw/microduck-git-pull-force-rating-v2-169002
- Entrada jrubiosainz/microduck-tug-rating-h-27147739: https://huggingface.co/jrubiosainz/microduck-tug-rating-h-27147739
- Entrada jrubiosainz/microduck-tug-cup7-rocm-2c9884b2: https://huggingface.co/jrubiosainz/microduck-tug-cup7-rocm-2c9884b2
- Entrada jrubiosainz/microduck-tug-cup7-rocm-5a2c67fd: https://huggingface.co/jrubiosainz/microduck-tug-cup7-rocm-5a2c67fd
