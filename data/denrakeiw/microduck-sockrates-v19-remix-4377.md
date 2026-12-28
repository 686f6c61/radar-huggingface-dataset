# DenRakEiw/microduck-sockrates-v19-remix-4377

## Resumen

Microduck-sockrates-v19-remix-4377 es una política de control para el robot cuadrúpedo de código abierto microduck (pollen-robotics), publicada por el usuario DenRakEiw en Hugging Face. No es un modelo de lenguaje: se trata de un modelo de aprendizaje por refuerzo exportado a ONNX que, a partir de una observación de 61 dimensiones, genera 14 acciones de control a 50 Hz para ejecutar una marcha perpetua ("sockrates v19 remix") en el robot. El modelo se presenta como entrada de arena de simulación y el propio autor advierte de que no está destinado a un robot real.

Técnicamente es un remix de la política jrubiosainz/microduck-sock-heist-relay98-remix-2e60e8b8 (finetune sobre ella), que a su vez encadena contribuciones de rumezhak, alinalabaz, dafrost22 y otros autores. La pieza distintiva de esta versión es la codificación de cinco "cintas de acción" fijas, una por cada semilla oficial, reconocidas a partir de la pose inicial; según la model card, el tiempo declarado es de 4,377 s, con mejoras marginales (de 5 a 10 ms) sobre la política base en algunas semillas.

Su relevancia es muy acotada: se trata de un artefacto experimental de una competición de simulación dentro del ecosistema microduck. El repo tiene 0 GB de tamaño declarado, 0 descargas y 0 likes en el momento de la consulta, y la model card no documenta arquitectura de red, hiperparámetros del entrenamiento, licencia ni resultados de benchmarks.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal para política de control (REINFORCEMENT LEARNING); arquitectura concreta no disponible |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no aplica (entrada fija de observación de 61 dimensiones por paso) |
| Tipos de cuantizacion | ONNX (sin cuantizaciones documentadas) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | no disponible |
| Formato de pesos | ONNX (`policy.onnx`) acompañado de `manifest.json` (schema 2 de microduck policy manifest) |

## Arquitectura y entrenamiento

La información disponible indica únicamente que el modelo es una política de aprendizaje por refuerzo para microduck, con una interfaz de 61 observaciones de entrada y 14 acciones de salida a 50 Hz, con el normalizador de observaciones integrado en `policy.onnx` (se le pasan observaciones en crudo). No se documenta el tipo de red, el número de capas, el número de parámetros ni la función de recompensa.

El entrenamiento se realizó con el repositorio `pollen-robotics/microduck_rl`, rama `denrakeiw-070`, commit `6c0b5d452`, con cambios sin confirmar en el checkout de exportación. El modelo es un finetune de jrubiosainz/microduck-sock-heist-relay98-remix-2e60e8b8, y la mayor parte del rendimiento procede de esa cadena de remixes: jrubiosainz añadió una segunda pierna ejecutada por una política propia, y rumezhak aportó las primeras piernas, la carrera dentro del círculo y las segundas piernas. En esta versión, DenRakEiw fija cinco cintas de acción (una por semilla oficial) que se seleccionan por reconocimiento de la pose inicial. La model card reconoce que el código se escribió con agentes de IA. No se indica si hubo RLHF, DPO ni ninguna otra técnica de alineación.

## Capacidades

- Control locomotor de un robot cuadrúpedo microduck: 61-D de observación, 14 acciones, 50 Hz.
- Política perpetua: se ejecuta de forma continua hasta recibir una orden de parada.
- Selección de trayectoria por reconocimiento de pose inicial entre cinco cintas de acción fijas (una por semilla oficial), con tiempos declarados de 4,377 s.
- Inferencia en ONNX con normalizador de observación embebido.
- Sin capacidades de lenguaje, razonamiento, código, visión, audio, tool calling ni agentes: no son aplicables a este tipo de modelo.
- Multilingüismo: no disponible (no aplica).

## Casos de uso

- Comparación de políticas en la arena microduck: evaluar el tiempo de ejecución de la política frente a la de jrubiosainz (4,380 s) y a rumezhak/microduck-sock-heist-composite-v21 (4,480 s) usando las cinco semillas oficiales.
- Reproducibilidad de experimentos de RL en microduck: cargar la política con `sudo robotctl policy load <slot> DenRakEiw/microduck-sockrates-v19-remix-4377` en un entorno simulado para reproducir los tiempos declarados.
- Estudio de composición de políticas ("policy remixing"): analizar cómo se combinan una política de primera pierna y otra de segunda pierna para reducir el tiempo de una marcha, y cuantificar la ganancia de 50 a 90 ms que introdujo jrubiosainz.
- Punto de partida para finetunes propios: usar `policy.onnx` como base en `pollen-robotics/microduck_rl` para entrenar variantes con nuevas recompensas o nuevas poses iniciales.
- Benchmarking de exportaciones ONNX para robótica de bajo coste: medir latencia de inferencia a 50 Hz (20 ms por paso) en distintas plataformas, dado que el modelo es de tamaño reducido.
- Pruebas de integración del daemon `robotctl` y del esquema de manifiesto (schema 2): validar la carga de políticas, la selección de slots y el formato `manifest.json` en pipelines de CI del daemon.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El único dato de rendimiento que aparece en la model card es el tiempo de ejecución declarado de 4,377 s, por debajo de la política base (4,380 s) y de rumezhak/microduck-sock-heist-composite-v21 (4,480 s). La model card también menciona mejoras internas de 5 ms en las semillas 2, 3 y 4 respecto a versiones previas, pero sin datos de referencia detallados por semilla.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el repo declara 0,0 GB de tamaño, y una política de observación 61-D y acción 14-D a 50 Hz es muy probablemente ejecutable en CPU.
- GPU recomendadas: no disponible. No hay indicaciones del autor sobre GPU; para un modelo ONNX de este tamaño no es previsible que se requiera aceleración gráfica.
- Cabe en GPU de consumo: muy probablemente sí (incluso en CPU), pero no está confirmado en la información disponible.
- Opciones de despliegue: `robotctl policy load <slot> <repo>` según la model card, y ejecución directa con ONNX Runtime. No se documentan vLLM, llama.cpp, Ollama ni TGI (no son aplicables).
- Latencia y throughput estimados: no disponible. El único requisito implícito es sostener 50 Hz (20 ms por paso) en el control del robot.

## Comparativa con modelos similares

| Modelo | Tipo | Tiempo declarado | Relación | Licencia |
|---|---|---|---|---|
| DenRakEiw/microduck-sockrates-v19-remix-4377 | Política RL (ONNX) para microduck | 4,377 s | Finetune sobre relay98 | no disponible |
| jrubiosainz/microduck-sock-heist-relay98-remix-2e60e8b8 | Política RL para microduck | 4,380 s | Base de este modelo | no disponible |
| rumezhak/microduck-sock-heist-composite-v21 | Política RL para microduck | 4,480 s | Antecesor en la cadena | no disponible |
| dafrost22/microduck-rosscomp-sprint-get-your-own-policy | Política RL para microduck | no disponible | Origen de la red base | no disponible |

No hay datos de parámetros, contexto ni benchmarks de rendimiento en la información disponible para ninguna de las alternativas, por lo que la comparación se limita al tiempo de ejecución declarado y a la genealogía de remixes.

## Limitaciones y advertencias

- Uso exclusivo en simulación: la model card indica explícitamente "simulation only, not for a real robot"; no debe desplegarse en hardware físico.
- Comportamiento dependiente de la pose inicial: las cinco cintas de acción fijas se seleccionan reconociendo la pose de inicio; desde cualquier otra pose, la política recurre a una red antigua (`songkran-duck_6027`) cuyo rendimiento no se documenta.
- Las mejoras sobre la política base son marginales (3 ms en el tiempo total, 5 a 10 ms en algunas semillas), y la model card no desglosa el rendimiento por semilla.
- Licencia no disponible: no hay garantía de condiciones de uso comercial ni de redistribución; conviene contactar con el autor antes de cualquier uso.
- Reproducibilidad limitada: el modelo se exportó desde un checkout con cambios sin confirmar (commit `6c0b5d452`, rama `denrakeiw-070`).
- Cadena de autoría larga (rumezhak, jrubiosainz, alinalabaz, dafrost22, a1rb4Ck, lphatnguyen, bp-tsuji, HlibPlakhtii): el autor pide abrir una discusión si algún autor original objeta, lo que introduce un riesgo de retirada del artefacto.
- Ausencia de documentación de arquitectura, entrenamiento y métricas de simulación; no se puede evaluar su robustez, sesgos ni generalización.
- El código se escribió con agentes de IA, según declara el propio autor.

## Enlaces

- Hugging Face: https://huggingface.co/DenRakEiw/microduck-sockrates-v19-remix-4377
- Modelo base: https://huggingface.co/jrubiosainz/microduck-sock-heist-relay98-remix-2e60e8b8
- Antecesor citado: https://huggingface.co/rumezhak/microduck-sock-heist-composite-v21
- Red de origen citada: https://huggingface.co/dafrost22/microduck-rosscomp-sprint-get-your-own-policy
- Repo del robot microduck: https://github.com/pollen-robotics/microduck
- Repo de entrenamiento RL: `pollen-robotics/microduck_rl` (rama `denrakeiw-070`, commit `6c0b5d452`)
