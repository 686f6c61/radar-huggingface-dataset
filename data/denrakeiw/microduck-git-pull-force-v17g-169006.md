# DenRakEiw/microduck-git-pull-force-v17g-169006

## Resumen

`DenRakEiw/microduck-git-pull-force-v17g-169006` es una política de control para el robot bípedo de código abierto microduck (Pollen Robotics), concebida para la tarea de "tug of war" (tirar de la cuerda) en simulación. Se distribuye como un fichero ONNX autocontenido que combina dos componentes: una red de política ("cup network") entrenada mediante self-play y un conjunto de cinco "rating bouts" fijados como cintas de acciones. El modelo es un fine-tuning declarado de `alinalabaz/microduck-tug-rating-v29`.

La observación del entorno es de 61 dimensiones con 14 acciones a 50 Hz, y el modelo funciona como una política perpetua: ejecuta una marcha continua hasta que se le indica lo contrario. Su relevancia es acotada pero concreta: forma parte de una cadena colaborativa de iteraciones (v17b, v17c, v17f, v17g) en la que varios autores refinan remotamente cintas de acciones y políticas mediante búsqueda local, documentando cada mejora en centímetros de desplazamiento (por ejemplo, 169,05695 cm frente a 169,05690 cm en el seed 1).

El autor advierte explícitamente de que el modelo es solo para simulación y no debe desplegarse en un robot físico. El repositorio ocupa 0,0 GB, no tiene descargas ni likes en el momento de la consulta y carece de licencia e idiomas declarados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal para control robótico (detalles de capas no disponibles); exportada como ONNX con normalizador de observaciones embebido |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica; política reactiva perpetua con observación de 61 dimensiones y 14 acciones a 50 Hz |
| Tipos de cuantizacion | no disponible (exportación ONNX; no se documentan variantes cuantizadas) |
| Idiomas soportados | no disponible (política de control, sin interfaz de lenguaje natural) |
| Licencia | no disponible |
| Formato de pesos | ONNX (`policy.onnx`) y `manifest.json` conforme al esquema 2 del manifiesto de políticas de microduck |

## Arquitectura y entrenamiento

La ficha del autor describe dos componentes empaquetados en un único fichero: por un lado, la red de política "cup network", entrenada por el propio autor mediante self-play y promediada a partir de sus propios checkpoints, que juega todos los "cup bouts"; por otro, cinco "rating bouts" de acciones fijas que son un remix de cintas provenientes de `alinalabaz/microduck-tug-rating-v29` y de otros modelos de la cadena (v17b, v17c, v17f, rating-v25, rating-v27, así como contribuciones de `jrubiosainz` como r26, r27, r31, cup7 y cup8). Las cintas fueron mejoradas por búsqueda local de forma iterativa entre `jrubiosainz`, `alinalabaz` y el autor.

El entrenamiento se realizó con el repositorio `pollen-robotics/microduck_rl`, rama `denrakeiw-070`, commit `6c0b5d452`, exportado desde un checkout con cambios sin confirmar. El autor indica que no se reutiliza ninguna red de las entradas previas mencionadas, solo sus cintas de acciones. No se documentan número de tokens, composición de datos, ventana de contexto, algoritmo de RL concreto (PPO, SAC, etc.) ni uso de RLHF/DPO; tampoco se especifica la arquitectura interna más allá de ser una red ONNX con normalización de entrada integrada.

## Capacidades

- Control motor continuo: genera 14 acciones a 50 Hz a partir de observaciones brutas de 61 dimensiones, con el normalizador incorporado en `policy.onnx`.
- Política perpetua: mantiene una marcha indefinida hasta recibir una orden de parada o cambio de política.
- Ejecución de tareas de "tug of war" en simulación: compite en "cup bouts" mediante la red entrenada y en "rating bouts" mediante cintas de acciones precomputadas.
- Instalación en el robot mediante el comando `robotctl policy load <slot> DenRakEiw/microduck-git-pull-force-v17g-169006`.
- No soporta tool calling, ni razonamiento multi-paso, ni capacidades multilingües, ni visión, ni audio: es una política de control pura.
- No se documentan modos "thinking" ni etiquetas think.

## Casos de uso

- Entrenamiento en simulación de marchas para microduck: se carga la política en un entorno simulado para generar trayectorias de referencia y evaluar estrategias de tirón de cuerda antes de entrenar nuevas políticas.
- Generación de datos sintéticos para imitación: las cintas de acciones y los "bouts" sirven como demostraciones para entrenar políticas por imitation learning o para inicializar una búsqueda evolutiva.
- Benchmark interno de la cadena microduck: al documentar cada versión con una métrica en centímetros (169,00669 cm en esta), permite comparar rápidamente mejoras entre checkpoints de distintos autores.
- Base para búsqueda local o metaoptimización: las cintas de acción precomputadas son un punto de partida concreto para refinar mediante optimización de parámetros o búsqueda evolutiva, como ya han hecho los autores previos.
- Validación de infraestructura de despliegue: sirve para probar el comando `robotctl policy load`, el esquema 2 del manifiesto y la carga de ONNX en el daemon de microduck.
- Investigación en políticas perpetuas de locomoción: permite estudiar cómo políticas entrenadas por self-play se comportan al concatenarse con secuencias abiertas y sin condición de terminación.
- Reproducción de resultados y estudio de cadenas de fine-tuning entre autores: al documentar explícitamente las procedencias (v17b, v17c, v17f, r26, r27, r31, etc.), es útil para trazar el linaje de una política y auditar qué cinta proviene de qué experimento.

## Benchmarks y rendimiento

La ficha del autor no reporta benchmarks estándar de NLP (no aplican a una política de control), pero sí una métrica específica de la tarea:

| Métrica | Valor | Origen |
|---|---|---|
| Desplazamiento total (v17g) | 169,00669 cm | Este modelo |
| Seed 1 | 169,05695 cm | Mejora sobre la cinta de `alinalabaz/microduck-tug-rating-v29` (169,05690 cm) |
| Seed 2 | 169,12675 cm | De `git-pull-force-v17c-169006` |
| Seed 3 | 168,82380 cm | Igual que en `alinalabaz/microduck-tug-rating-v25` |
| Seed 4 | 169,46824 cm | De `jrubiosainz/microduck-tug-r31-42efc183`, sin cambios |
| Seed 5 | 168,55769 cm | Mejora sobre la cinta de `git-pull-force-v17f-169006` (168,55767 cm) |

No se han publicado más resultados de rendimiento ni comparativas detalladas en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible; el repositorio ocupa 0,0 GB y el modelo se distribuye como `policy.onnx`, sin documentar tamaño del fichero ni número de parámetros.
- GPU recomendadas: no disponible. Por el tamaño aparente (0,0 GB), es previsible que quepa en cualquier GPU consumer, pero no hay datos confirmados.
- GPUs consumer: probablemente compatible con cualquier GPU moderna (RTX 3060 o superior) por el tamaño reducido, aunque el autor no lo confirma.
- Despliegue: el método documentado es `robotctl policy load <slot> ...` en el daemon de microduck, con formato ONNX y `manifest.json` según esquema 2.
- Latencia y throughput: no disponibles; el bucle de control opera a 50 Hz (20 ms por paso), por lo que la inferencia debe completarse dentro de ese margen en el dispositivo de destino.

## Comparativa con modelos similares

| Modelo | Relación | Parámetros | Contexto / observación | Licencia |
|---|---|---|---|---|
| `alinalabaz/microduck-tug-rating-v29` | Modelo base del fine-tuning | no disponible | 61-D obs., 14 acciones, 50 Hz (microduck) | no disponible |
| `git-pull-force-v17f-169006` | Versión anterior del autor | no disponible | Idem | no disponible |
| `git-pull-force-v17c-169006` | Versión anterior del autor | no disponible | Idem | no disponible |
| `jrubiosainz/microduck-tug-r31-42efc183` | Contribución colaborativa en la cadena | no disponible | Idem | no disponible |

Los parámetros, licencias y contextos de los modelos comparables no están disponibles en la información proporcionada. La única comparación numérica disponible es el desplazamiento en centímetros recogido en la tabla de benchmarks.

## Limitaciones y advertencias

- El autor restringe explícitamente el uso: "Simulation only, not for a real robot". No debe desplegarse en hardware físico.
- La licencia no está declarada y hay avisos de posible objeción por parte de los autores de las cintas previas ("If any author objects, please open a discussion here"). El uso comercial presenta, por tanto, una incertidumbre legal alta.
- El modelo depende de otros trabajos de la comunidad y su ficha pide a los autores previos que abran una discusión si tienen objeciones, lo que indica que el acuerdo de uso no está cerrado.
- El entrenamiento se exportó desde un checkout con cambios sin confirmar, lo que reduce la reproducibilidad exacta.
- Riesgo de alucinación: no aplica en el sentido de texto, pero sí hay riesgo de comportamiento inesperado fuera del entorno de simulación para el que se entrenó; no se documentan garantías de estabilidad.
- No hay información sobre sesgos, composición del dataset, idiomas ni métricas de robustez.
- El repositorio está vacío o de tamaño nulo (0,0 GB) en el momento de la consulta, sin descargas ni likes, lo que limita la validación por terceros.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/DenRakEiw/microduck-git-pull-force-v17g-169006
- Modelo base: https://huggingface.co/alinalabaz/microduck-tug-rating-v29
- Repositorio del robot microduck: https://github.com/pollen-robotics/microduck
- Repositorio de entrenamiento: `pollen-robotics/microduck_rl`, rama `denrakeiw-070`, commit `6c0b5d452`
- Documentación del manifiesto de políticas: `docs/policy-manifest.md` (en el repositorio del daemon)
