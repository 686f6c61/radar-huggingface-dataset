# DenRakEiw/microduck-sockrates-v1-4660

## Resumen

microduck-sockrates-v1-4660 es una política de control para el robot bípedo microduck desarrollada por el usuario DenRakEiw y publicada en Hugging Face bajo el ecosistema de robótica de Pollen Robotics. Se trata de un fine-tune derivado de rumezhak/microduck-sock-heist-composite-v19 que implementa una estrategia de "arena" basada en cinco cintas de acción fijas (una por cada semilla oficial) reconocidas a partir de la pose de inicio, más una red auxiliar heredada para el resto de poses.

El modelo resuelve un problema muy acotado: un recorrido de tipo "sock heist" en simulación con un tiempo medio de 4,660 s (4,545 / 4,965 / 4,545 / 4,525 / 4,720 s según semilla). Es relevante dentro de la comunidad microduck porque muestra cómo, partiendo de políticas entrenadas con refuerzo, se pueden pulir rutinas concretas con búsqueda directa (CMA-ES por etapas y pattern search) sobre una réplica exacta del evaluador. Las entradas son observaciones de 61 dimensiones y las salidas, 14 acciones a 50 Hz.

La model card advierte explícitamente de que se trata de un modelo orientado a simulación y no a un robot real. El repositorio ocupa 0,0 GB y no se ha publicado información sobre licencia, idiomas ni métricas de benchmarks.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Política de control para robot bípedo microduck (observación 61-D, acción 14-D, 50 Hz); topología de red no detallada en la model card |
| Parametros totales | No disponible |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No aplica; política perpetua que se ejecuta en bucle hasta ser interrumpida |
| Tipos de cuantizacion | No disponible; se distribuye en ONNX |
| Idiomas soportados | No disponible (no es un modelo de lenguaje) |
| Licencia | No disponible |
| Formato de pesos | ONNX (`policy.onnx`) más `manifest.json` con esquema 2 del manifiesto de políticas microduck |
| Entrada / salida | 61 observaciones crudas / 14 acciones a 50 Hz; normalizador embebido en `policy.onnx` |
| Modelo base | rumezhak/microduck-sock-heist-composite-v19 (relación: finetune) |
| Pipeline | robotics |
| Librería | microduck |
| Repositorio | pollen-robotics/microduck_rl, rama `denrakeiw-070`, commit `6c0b5d452` |

## Arquitectura y entrenamiento

La política se exporta en un único `policy.onnx` que incluye el normalizador de observaciones, de modo que la entrada al modelo son las 61 dimensiones crudas de observación del microduck y la salida son sus 14 acciones. No se detalla en la model card el tamaño ni la topología de la red. La tarjeta describe el modelo como una política perpetua cargada en un slot de política del daemon `robotctl`.

El entrenamiento combina varias fuentes. Las semillas 2 y 4 parten de rumezhak/microduck-sock-heist-composite-v19, mientras que las semillas 1, 3 y 5 parten de rumezhak/microduck-sock-heist-composite-v18. Sobre cada una se construye una cinta de acciones fija y se optimiza con búsqueda directa en tres etapas: un CMA-ES escalonado que persigue la ejecución propia ligeramente adelantada, una búsqueda de los últimos pasos sobre el tiempo de finalización y un pattern search. La innovación principal de esta versión es el *clamp* previo de cada acción al borde del límite motor: como la mayoría de acciones ya pedían más de lo que los motores pueden dar, recortar al límite deja la ejecución bit-idéntica y vuelve a hacer sensibles al optimizador los valores que antes no tenían efecto. La idea apareció a raíz de una revisión externa de otro agente de IA.

Para poses de inicio distintas a las cinco semillas oficiales, el modelo recurre a una red más antigua (songkran-duck_6027) que actúa como respaldo. Las ideas de "perseguir la propia ejecución" y de abandonar antes la luz roja provienen de las tarjetas de rumezhak; la búsqueda de los finales se inspiró en GinDuck/gin-sock-d24, aunque no se usan acciones de ese modelo. La exportación se hizo desde un checkout con cambios sin confirmar.

## Capacidades

- Control de locomoción del robot microduck en simulación, ejecutando una política perpetua en bucle a 50 Hz.
- Reconocimiento de la pose de inicio para seleccionar una de cinco cintas de acción (una por semilla oficial).
- Ejecución de un recorrido de tipo "sock heist" con tiempos de entre 4,525 y 4,965 s según la semilla (media 4,660 s).
- Respaldo automático a la red songkran-duck_6027 cuando la pose de inicio no coincide con ninguna de las cinco oficiales.
- Carga directa mediante `robotctl policy load <slot> DenRakEiw/microduck-sockrates-v1-4660`.
- Integración con el esquema 2 del manifiesto de políticas microduck (`manifest.json`).
- No dispone de generación de texto, razonamiento, código, visión, audio, tool calling ni capacidades multilingües: es un controlador motor, no un modelo de lenguaje.

## Casos de uso

- Evaluación comparativa en la arena simulada: cargar el modelo y medir el tiempo medio de los cinco recorridos (4,660 s) frente a otras políticas publicadas del ecosistema microduck.
- Validación de la metodología de *clamp* de acciones: reproducir la observación de que, con acciones saturadas, pequeñas variaciones no cambian la ejecución, y comprobar cómo el recorte al borde motor restaura la sensibilidad del optimizador.
- Base para nuevos fine-tunes: usar las cinco cintas de acción (4,545 / 4,965 / 4,545 / 4,525 / 4,720 s) como inicialización de búsquedas CMA-ES o pattern search posteriores.
- Benchmarking de búsqueda directa sobre réplicas de evaluador: comparar la eficacia relativa de CMA-ES escalonado con persecución propio-adelantado y pattern search sobre las últimas fases de la ejecución.
- Integración en el daemon `robotctl` como slot de política dentro de una rutina de competición en simulación.
- Estudio de generalización frente a poses de inicio: verificar el comportamiento del respaldo songkran-duck_6027 frente a las cinco semillas oficiales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card únicamente reporta tiempos de finalización por semilla en la arena simulada:

| Semilla | Tiempo (s) |
|---|---|
| 1 | 4,545 |
| 2 | 4,965 |
| 3 | 4,545 |
| 4 | 4,525 |
| 5 | 4,720 |
| Media | 4,660 |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; la política se exporta en ONNX y se ejecuta a 50 Hz sobre una máquina que soporte el daemon `robotctl` y, presumiblemente, el simulador de microduck. El tamaño del fichero `policy.onnx` no se detalla, aunque el repo ocupa 0,0 GB.
- GPU recomendadas: no disponible en la model card.
- Ejecución en GPU de consumo: no disponible; al ser una política pequeña de control a 50 Hz es razonable ejecutarla en CPU, pero no hay confirmación en la documentación.
- Opciones de despliegue: `robotctl policy load <slot> DenRakEiw/microduck-sockrates-v1-4660`, con ONNX Runtime bajo el daemon microduck; no se documentan despliegues en vLLM, llama.cpp, Ollama ni TGI (no son aplicables).
- Latencia y throughput: el control opera a 50 Hz; no se publican cifras de latencia por inferencia ni throughput medidos.

## Comparativa con modelos similares

| Modelo | Relación | Contexto / uso | Rendimiento | Licencia |
|---|---|---|---|---|
| DenRakEiw/microduck-sockrates-v1-4660 | Modelo actual | Política perpetua de 61-D a 14-D a 50 Hz; arena sock heist en simulación | Media 4,660 s en las cinco semillas | No disponible |
| rumezhak/microduck-sock-heist-composite-v19 | Modelo base en semillas 2 y 4 | Política de arena simil | No disponible | No disponible |
| rumezhak/microduck-sock-heist-composite-v18 | Modelo base en semillas 1, 3 y 5 | Política de arena simil | No disponible | No disponible |
| GinDuck/gin-sock-d24 | Inspiración para la búsqueda de finales | Política de arena | No disponible | No disponible |
| songkran-duck_6027 | Red de respaldo para poses no cubiertas | Política de locomoción | No disponible | No disponible |

## Limitaciones y advertencias

- Uso exclusivamente en simulación: la propia model card indica "simulation only, not for a real robot".
- No es un modelo de lenguaje: las etiquetas de idiomas aparecen como "no disponibles" porque la noción de idioma no aplica a una política de control motor.
- Licencia no declarada: no hay información sobre condiciones de uso comercial o redistribución; conviene contactar con el autor antes de reutilizarla.
- Esencialmente es un conjunto de cinco cintas fijas: fuera de las poses de inicio consideradas, delega en songkran-duck_6027, cuya política también está limitada a condiciones similares.
- Las modificaciones de acciones individuales pueden ser inefectivas salvo que se recorten al límite motor; asumir lo contrario produce diagnósticos erróneos.
- La exportación se realizó desde un checkout con cambios sin confirmar, lo que compromete la reproducibilidad exacta del ONNX respecto al commit indicado.
- No se han publicado métricas de robustez ante perturbaciones, ni comparaciones formales con políticas rivales más allá de los propios tiempos.
- El modelo depende de contribuciones de terceros (bp-tsuji, HlibPlakhtii, lphatnguyen, jrubiosainz, a1rb4Ck y rumezhak); la propia tarjeta invita a abrir una discusión si algún autor objeta.

## Enlaces

- Página del modelo en Hugging Face: https://huggingface.co/DenRakEiw/microduck-sockrates-v1-4660
- Modelo base: https://huggingface.co/rumezhak/microduck-sock-heist-composite-v19
- Repositorio del robot microduck: https://github.com/pollen-robotics/microduck
- Repositorio de entrenamiento RL: `pollen-robotics/microduck_rl`, rama `denrakeiw-070`, commit `6c0b5d452`
- Documentación del manifiesto de políticas: `docs/policy-manifest.md` en el repositorio del daemon (no se proporciona URL directa en la información disponible)
