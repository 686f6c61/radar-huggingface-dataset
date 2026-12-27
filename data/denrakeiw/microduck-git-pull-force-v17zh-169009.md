# DenRakEiw/microduck-git-pull-force-v17zh-169009

## Resumen

microduck-git-pull-force-v17zh-169009 es una política de control (policy) para el robot cuadrúpedo microduck de Pollen Robotics, publicada por el usuario DenRakEiw. No es un modelo de lenguaje: se trata de una red neuronal pequeña entrenada mediante aprendizaje por refuerzo (self-play) que genera una marcha perpetua a 50 Hz a partir de observaciones de 61 dimensiones y produce 14 acciones de control articular.

El modelo se distribuye en formato ONNX con el normalizador de observaciones ya integrado en `policy.onnx` y un `manifest.json` conforme al esquema 2 del daemon de microduck. Es un finetune/remix de jrubiosainz/microduck-tug-r164-9ed1f945: la parte de red (copa Tug of War) proviene de checkpoints propios promediados, mientras que los cinco bouts de rating son cintas de acciones fijas construidas a partir de búsquedas locales encadenadas entre varios autores (jrubiosainz, alinalabaz y DenRakEiw), con valores de distancia que van de 168,55801 cm a 169,46933 cm según el seed.

Su relevancia es acotada: se trata de un artefacto de simulación, explícitamente marcado como no apto para un robot real, con 0 descargas y 0 likes en el momento de la consulta y un tamaño de repositorio de 0,0 GB. Resulta útil como ejemplo de trabajo colaborativo iterativo sobre políticas de RL para robótica y para reproducir experimentos de Tug of War dentro del ecosistema microduck.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal de política para control robótico (detalles de capas no disponibles); exportada a ONNX |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (no es un modelo de secuencia; entrada de 61-D y salida de 14 acciones a 50 Hz) |
| Tipos de cuantizacion | no disponible (formato ONNX sin cuantización declarada) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | no disponible |
| Formato de pesos | ONNX (`policy.onnx`) + `manifest.json` (esquema 2 del microduck policy manifest) |

## Arquitectura y entrenamiento

La política recibe observaciones de 61 dimensiones a 50 Hz y emite 14 acciones, con ejecución perpetua hasta que se le indique lo contrario. El pipeline declarado es `robotics` y la librería es `microduck`; el normalizador de observaciones está embebido en el propio `policy.onnx`, por lo que debe alimentarse con observaciones en bruto.

El entrenamiento se realizó en el repositorio `pollen-robotics/microduck_rl`, rama `denrakeiw-070`, commit `6c0b5d452`, exportado desde un checkout con cambios sin confirmar. La red de copa (Tug of War) se entrenó por self-play y se promedió a partir de checkpoints propios. Los cinco bouts de rating son cintas de acciones fijas obtenidas por búsqueda local encadenada: cada versión parte del bout de un modelo anterior (de jrubiosainz, alinalabaz o del propio DenRakEiw) y lo mejora ligeramente. Los bouts usados provienen de autores y modelos encadenados en una genealogía larga (v20 a v49 de alinalabaz, r26 a r164 de jrubiosainz y las versiones v17a a v17zf propias), sin reutilizar las redes de esas entradas. Los valores de distancia asociados a cada seed son 169,06943 cm (seed 1), 169,12681 cm (seed 2), 168,82381 cm (seed 3), 169,46933 cm (seed 4) y 168,55801 cm (seed 5).

## Capacidades

- Generación de una marcha perpetua a 50 Hz para el robot microduck (61-D de observación, 14 acciones).
- Control reactivo en simulación dentro del entorno de Tug of War (copa y bouts de rating).
- Integración con el daemon mediante `robotctl policy load <slot> <modelo>`.
- Reproducción de cintas de acciones fijas para las pruebas de rating.
- Ejecución continua sin condición de terminación: la política corre hasta que se le ordene detenerla.
- No dispone de capacidades de lenguaje, visión, tool calling, agentes ni razonamiento multi-paso.

## Casos de uso

- **Evaluación de la política en simulación**: cargar el modelo en el simulador de microduck para medir la distancia alcanzada en los cinco bouts de rating y comparar con las versiones anteriores de la cadena. Es adecuado porque los bouts y distancias están documentados en la model card.
- **Despliegue sobre policy slot en el robot físico (solo con las precauciones indicadas)**: usar `sudo robotctl policy load <slot> DenRakEiw/microduck-git-pull-force-v17zh-169009` para probar la marcha perpetua en hardware. El autor advierte explícitamente de que está pensado solo para simulación, por lo que este uso requiere validación adicional.
- **Punto de partida para nuevas iteraciones de búsqueda local**: tomar los bouts y la red de copa como semilla para una nueva ronda de búsqueda local y generar una versión posterior de la cadena. Es habitual en esta familia ver mejoras de fracciones de milímetro por iteración.
- **Reproducción de experimentos de self-play**: utilizar la red de copa promediada como línea base para comparar estrategias de entrenamiento por self-play en el repo `pollen-robotics/microduck_rl`.
- **Análisis de dinámicas de marcha y carga en Tug of War**: registrar observaciones (61-D) y acciones (14) a 50 Hz durante los bouts para estudiar estabilidad y esfuerzos en simulación.
- **Estudio de cadenas colaborativas de mejora entre modelos**: la genealogía documentada (jrubiosainz, alinalabaz y DenRakEiw) permite trazar cómo se propagan mejoras entre autores y cuantificar la contribución de cada búsqueda local.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandarizados en la información disponible. La única métrica reportada por el autor son las distancias de cada bout de rating en la simulación de Tug of War:

| Seed | Boute remixado | Distancia reportada |
|---|---|---|
| 1 | Derivado de jrubiosainz/microduck-tug-r164-9ed1f945 (169,06707 cm) y mejorado por búsqueda local propia | 169,06943 cm |
| 2 | git-pull-force-v17v-169007 | 169,12681 cm |
| 3 | jrubiosainz/microduck-tug-r134-d7d8e28d, sin cambios | 168,82381 cm |
| 4 | Derivado de alinalabaz/microduck-tug-rating-v49 (169,46931 cm) | 169,46933 cm |
| 5 | alinalabaz/microduck-tug-rating-v49, sin cambios | 168,55801 cm |

No se dispone de comparativas cuantitativas frente a modelos de control externos.

## Requisitos de hardware

- VRAM estimada: no disponible; el tamaño del repo es de 0,0 GB, por lo que cabe holgadamente en memoria de CPU y GPU.
- GPU recomendadas: no se especifican; al ser un modelo ONNX minúsculo, cualquier GPU integrada o acelerador es suficiente.
- Cabe en GPU de consumo: sí, sin duda, al ser un modelo de control de milímetros de distancia en simulación.
- Opciones de despliegue: ejecución directa vía ONNX Runtime, o mediante el daemon de microduck con `robotctl policy load <slot> ...` y el `manifest.json` en esquema 2.
- Latencia y throughput: la política está diseñada para 50 Hz (20 ms por paso). No se reportan valores de latencia real en hardware.

## Comparativa con modelos similares

| Modelo | Tipo | Origen | Métrica reportada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DenRakEiw/microduck-git-pull-force-v17zh-169009 | Política RL ONNX (microduck) | Finetune de jrubiosainz/microduck-tug-r164-9ed1f945 | 168,55801 - 169,46933 cm según seed | no disponible | Hugging Face (0 descargas) |
| jrubiosainz/microduck-tug-r164-9ed1f945 | Política RL (microduck) | — | 169,06707 cm (referenciado en la card) | no disponible | Hugging Face |
| alinalabaz/microduck-tug-rating-v49 | Política RL (microduck) | — | 169,46931 / 168,55801 cm (referenciados en la card) | no disponible | Hugging Face |
| DenRakEiw/microduck-git-pull-force-v17v-169007 | Política RL (microduck) | — | 169,12681 cm (versión anterior usada como seed 2) | no disponible | Hugging Face |

Las diferencias entre iteraciones de esta familia son del orden de milésimas de milímetro, por lo que no hay una ventaja dominante clara; la elección depende del seed y del escenario de simulación.

## Limitaciones y advertencias

- El autor indica explícitamente que es solo para simulación y **no para un robot real**; el uso en hardware físico queda bajo responsabilidad del operador.
- Licencia no declarada: no puede asumirse uso comercial sin contactar con el autor.
- El modelo depende de una cadena de bouts de terceros (jrubiosainz, alinalabaz); el autor pide abrir una discusión si algún autor original se opone.
- Los bouts de rating son cintas de acciones fijas, no redes generalizables, lo que limita la adaptación a escenarios distintos de los bouts documentados.
- La primera versión del modelo está en fecha de creación 2026-12-27 y sin descargas ni likes, por lo que no hay validación externa ni evidencia de robustez más allá de las cifras de la card.
- No hay información sobre sesgos de comportamiento, fallos de marcha en condiciones no documentadas ni sobre estabilidad fuera de las condiciones de entrenamiento.
- El entrenamiento se exportó desde un checkout con cambios sin confirmar (commit 6c0b5d452), lo que complica la reproducción exacta del resultado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/DenRakEiw/microduck-git-pull-force-v17zh-169009
- Modelo base: https://huggingface.co/jrubiosainz/microduck-tug-r164-9ed1f945
- Repositorio microduck: https://github.com/pollen-robotics/microduck
- Repositorio de entrenamiento RL: https://github.com/pollen-robotics/microduck_rl (rama `denrakeiw-070`, commit `6c0b5d452`)
- Bouts y modelos mencionados en la card: https://huggingface.co/alinalabaz/microduck-tug-rating-v49 , https://huggingface.co/jrubiosainz/microduck-tug-r134-d7d8e28d , https://huggingface.co/DenRakEiw/microduck-git-pull-force-v17v-169007
