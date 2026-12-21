# cagataydev/microduck-arena-snapback

## Resumen

Snapback es una política de control entrenada para la competición de simulación MicroDuck Arena, modalidad Tug of War (tira y afloja), desarrollada por el usuario cagataydev. Se trata de un controlador que genera comandos motores para un robot bípedo (microduck) con el objetivo de arrastrar al oponente hasta una fosa, ejecutando una retirada rápida con un cambio de postura sincronizado cuando el rival se aproxima al borde. El modelo se distribuye como un grafo ONNX y se ejecuta dentro del runner oficial de la Arena.

El modelo parte de la referencia T20-500 de Pollen Robotics y de una exportación previa del autor (Hammer), y añade un controlador denominado Bow con 24 knots de postura y respuesta a 34 señales físicas, refinado mediante búsqueda evolutiva sobre instantáneas de MuJoCo. No es un modelo de lenguaje: es una política de robótica para simulación, con pipeline `robotics` y librería `microduck`.

Su relevancia radica en el resultado oficial obtenido: 155,896 cm y 5/5 victorias por fosa en los cinco arranques estándar de la Arena, además de un rendimiento validado en 1.024 arranques adicionales (1.017 victorias por fosa) y 256 arranques posteriores al envío (250 victorias por fosa). El repositorio tiene un tamaño de 0,0 GB y no registra descargas ni likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Controlador feed-forward con 24 knots de postura y respuesta a 34 señales físicas, exportado como grafo ONNX |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica; no es un modelo de lenguaje) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no aplica) |
| Licencia | no disponible |
| Formato de pesos | ONNX (`policy.onnx`) |
| Pipeline | robotics |
| Libreria | microduck |
| Tamano del repositorio | 0.0 GB |

## Arquitectura y entrenamiento

Snapback es una política de control feed-forward para el robot microduck en la tarea de tug of war. Cada controlador añade 24 knots de pose y una respuesta separada a 34 señales físicas; el objetivo de giro de cabeza previo actúa como señal de fase continua. La política no recibe como entrada la semilla, el lado, el marcador ni el estado del oponente: todos los arranques usan el mismo controlador feed-forward.

El entrenamiento partió de la referencia T20-500 de Pollen Robotics y de la exportación Hammer del propio autor. Primero se entrenó Bow, un controlador que modifica 20 objetivos de extremidades y cuello en respuesta a la postura medida; después se realizó una segunda búsqueda para refinar el movimiento, comparando cambios motores iguales y opuestos desde los mismos estados iniciales de simulación. La búsqueda evolutiva empleó instantáneas de MuJoCo de arranques aleatorizados, con cribado en arranques separados y reevaluación de los ficheros ONNX desde un reinicio completo en el runner 5 de la Arena. El conjunto de validación usa 32 arranques adicionales en ambos lados con un reloj de 45 segundos.

## Capacidades

- Generación de comandos motores para el robot microduck en la modalidad Tug of War de MicroDuck Arena.
- Ejecución de una retirada rápida con cambio de postura temporizado cuando el oponente se acerca a la fosa.
- Control feed-forward sin entrada de semilla, lado, marcador ni estado del oponente.
- Respuesta a 34 señales físicas y 24 knots de postura.
- Ejecución en el runner 5 de la Arena sobre Linux x86-64, con grafo ONNX.
- No dispone de generación de texto, razonamiento, código, matemáticas, visión, tool calling ni capacidades multilingües.

## Casos de uso

- Competición en MicroDuck Arena: la política se envía como grafo ONNX y se evalúa en los cinco arranques estándar contra el oponente congelado T20-500, donde obtuvo 155,896 cm y 5/5 victorias por fosa.
- Evaluación comparativa de políticas de control: permite reproducir enfrentamientos contra otras políticas enviadas (por ejemplo, alinalabaz) en 1.024 arranques con las mismas semillas, obteniendo métricas de mediana, media con penalizaciones e intervalo bootstrap emparejado.
- Investigación en búsqueda evolutiva para robótica: sirve como caso de estudio de refinamiento de controladores feed-forward mediante cribado en MuJoCo y reevaluación en el runner oficial.
- Validación de robustez en simulación: la política se ha sometido a 192 pruebas de estrés en ARM (189 victorias por fosa, 2 por marcador, 1 falta) y a 128 combates no vistos en Linux (127 victorias por fosa, 1 falta de simulación).
- Análisis de fallos de simulación: el registro de evaluación documenta cambios de tensores y operaciones ONNX añadidas respecto a Hammer, útil para depurar faltas cuando un extremo de cuerda simulado se aleja más de 5 cm de su anclaje.
- Reproducción de resultados oficiales: el repositorio incluye `official.json`, `evaluation.json`, `comparison.json`, `leader-check.json` y `SHA256SUMS` para verificar cada arranque y revisión.

## Benchmarks y rendimiento

| Metrica | Snapback | Referencia / comparacion |
|---|---:|---|
| Puntuación oficial (5 arranques estándar) | 155.896 cm | alinalabaz: 169.001 cm |
| Victorias por fosa (5 arranques) | 5/5 | no disponible |
| Victorias por fosa (1.024 arranques) | 1017/1024 | alinalabaz: 1024/1024 |
| Mediana en éxitos (1.024 arranques) | 151.838 cm | alinalabaz: 121.050 cm |
| Media con penalizaciones (1.024 arranques) | 148.545 cm | alinalabaz: 122.168 cm |
| Ganancia media de terreno estimada | +26.377 cm (IC 95% bootstrap emparejado: +24.740 a +27.760 cm) | no disponible |
| Puntuación estándar (256 arranques posteriores) | 155.896 cm | Hammer: 152.890 cm |
| Victorias por fosa (256 arranques) | 250/256 | Hammer: 249/256 |
| Mediana (256 arranques) | 151.884 cm | Hammer: 149.586 cm |
| Media con penalizaciones (256 arranques) | 146.040 cm | Hammer: 142.829 cm |
| Validación separada | 64/64 victorias por fosa, media 150.398 cm | no disponible |
| Comprobaciones extra en Linux | 13 victorias por fosa, 0 por marcador | no disponible |
| Pruebas de estrés ARM (192) | 189 por fosa, 2 por marcador, 1 falta | no disponible |
| Combates no vistos en Linux (128) | 127 por fosa, 0 por marcador, 1 falta; media +147.523 cm | no disponible |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el repositorio ocupa 0,0 GB y el modelo es un grafo ONNX de política de control, por lo que la huella es muy reducida.
- GPU recomendadas: no disponible; el autor ejecuta la evaluación en Linux x86-64 con el runner 5 de la Arena.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: runner 5 de MicroDuck Arena sobre Linux x86-64; ejecución de ONNX en ARM (se reportan pruebas de estrés en ARM).
- Latencia y throughput: no disponibles; el conjunto de validación emplea un reloj de 45 segundos por arranque.

## Comparativa con modelos similares

| Modelo | Tipo | Puntuación oficial | Victorias por fosa (1.024 arranques) | Licencia | Disponibilidad |
|---|---|---:|---:|---|---|
| Snapback (cagataydev) | Política ONNX para Tug of War | 155.896 cm | 1017/1024 | no disponible | Hugging Face, revisión 639b20fc |
| alinalabaz | Política ONNX para Tug of War | 169.001 cm | 1024/1024 | no disponible | Arena de Pollen Robotics |
| Hammer (cagataydev) | Política ONNX para Tug of War | 152.890 cm (256 arranques) | no disponible (249/256 en 256 arranques) | no disponible | Hugging Face, revisión e001c3f2 |
| T20-500 (Pollen Robotics) | Referencia congelada | no disponible | no disponible | no disponible | GitHub de microduck-challenges |

## Limitaciones y advertencias

- Es una política de simulación: no hay evidencia en la información disponible de transferencia a un robot físico.
- El controlador es feed-forward y no recibe semilla, lado, marcador ni estado del oponente, lo que limita su adaptación a rivales distintos del T20-500 congelado.
- La selección por la puntuación de cinco arranques en Linux puede inflar las ganancias aparentes; el autor recomienda validar con arranques adicionales.
- Se han registrado faltas de simulación: en las 192 pruebas de estrés ARM hubo 1 falta y en los 128 combates no vistos en Linux hubo 1 falta, cada una contabilizada como −200 cm en la media. Las faltas se reproducen cuando un extremo de cuerda simulado se aleja más de 5 cm de su anclaje.
- El movimiento puede implicar inclinaciones extremas y contacto con el suelo; un pato puede ganar tras caer sobre la plataforma.
- La licencia no está disponible, por lo que no se puede confirmar el uso comercial.
- No se dispone de información sobre sesgos, alucinación, idiomas ni contexto, al no ser un modelo de lenguaje.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/cagataydev/microduck-arena-snapback
- Política ONNX: https://huggingface.co/cagataydev/microduck-arena-snapback/blob/main/policy.onnx
- Arena de MicroDuck (Space): https://huggingface.co/spaces/pollen-robotics/microduck-arena#/r/01MABEPGAZF1BF9JPHZFJ9
- Arena (dominio directo): https://pollen-robotics-microduck-arena.hf.space/#/r/01MABEPGAZF1BF9JPHZFJ9
- Revisión de competición: https://huggingface.co/cagataydev/microduck-arena-snapback/tree/639b20fc7134bad651c135df75756faa191f59d4
- Exportación Hammer: https://huggingface.co/cagataydev/microduck-arena-hammer/blob/e001c3f2055c7cfaea35af248b058c048f8afb79/policy.onnx
- Referencia T20-500 de Pollen Robotics: https://github.com/pollen-robotics/microduck-challenges/blob/5cee942d8b434aafd395070facb659034aac3b5e/src/microduck_challenges/tug_of_war/reference.onnx
- Ficheros de resultados: `manifest.json`, `official.json`, `evaluation.json`, `comparison.json`, `leader-check.json`, `film.json`, `SHA256SUMS` (en la raíz del repositorio)
- Vídeos: `media/preview.mp4`, `race.mp4`, `replay.mp4` (en el repositorio)
