# DenRakEiw/microduck-sockrates-v2-4648

## Resumen

Microduck-sockrates-v2-4648 es una política de control robótico publicada por el usuario DenRakEiw dentro del ecosistema `microduck` de Pollen Robotics (la microcucabot/robot bípedo de código abierto de la compañía). No es un modelo de lenguaje: es una política de aprendizaje por refuerzo que genera acciones motoras a 50 Hz para el robot microduck, a partir de observaciones de 61 dimensiones y con 14 salidas de acción.

La política es un *remix* (fine-tuning) de `rumezhak/microduck-sock-heist-composite-v19`, y su uso declarado es exclusivamente una entrada para la arena de competición de microduck ("Arena entry, simulation only, not for a real robot"). No es una política general: contiene cinco cintas de acción fijas, una por cada semilla oficial, reconocidas a partir de la pose inicial, y su tiempo medio declarado es de 4,648 s (tiempos por semilla: 4,530 / 4,965 / 4,545 / 4,525 / 4,675 s).

Es relevante únicamente como caso de estudio de optimización de políticas RL sobre un evaluador réplica exacto (búsqueda CMA-ES por etapas, ajuste de pasos finales en tiempo de llegada y *pattern search*), no como modelo de propósito general. El repositorio de Hugging Face figura con 0,0 GB de tamaño, lo que indica que los artefactos no están realmente alojados o son invisibles para el recolector.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Política RL (red neuronal) exportada a ONNX; arquitectura interna no disponible. Entrada: 61-D de observación, salida: 14 acciones, 50 Hz |
| Parametros totales | No disponible |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No aplica (no es un modelo de contexto; política reactiva continua) |
| Tipos de cuantizacion | No disponible; artefacto principal en ONNX (`policy.onnx`) con normalizador de observación integrado |
| Idiomas soportados | No aplica (modelo de control robótico) |
| Licencia | No disponible (la model card no declara licencia y remite a discusión con autores citados) |
| Formato de pesos | ONNX (`policy.onnx`) + `manifest.json` (esquema 2 del manifiesto de políticas de microduck) |

## Arquitectura y entrenamiento

La model card describe el artefacto como una política "**perpetua**" para microduck (61-D de observación, 14 acciones, 50 Hz) que se ejecuta en bucle hasta recibir una orden; internamente la arquitectura concreta del MLP o red recurrente no se especifica, y la capa de normalización de observaciones está *baked-in* al propio `policy.onnx`, de modo que se alimentan observaciones en bruto.

El entrenamiento no es un preentrenamiento clásico: los cinco tramos declarados son *cintas de acción fija* optimizadas sobre una **réplica exacta del evaluador de la Arena**. La receta declarada combina: (a) un CMA-ES por etapas que "persigue" la propia trayectoria con un adelanto creciente a lo largo de todo el retorno (mejora introducida respecto a v1 para las semillas 1 y 5); (b) una búsqueda sobre los últimos pasos penalizando/cortando en tiempo de llegada; y (c) una búsqueda de patrones (*pattern search*). Un detalle técnico notable es el *clamping* previo de cada acción al borde del límite de los motores: la card afirma que eso deja la ejecución "bit-idéntica" y vuelve optimizables valores que de otro modo saturaban. Las semillas 2 y 4 parten de `microduck-sock-heist-composite-v19` y las 1, 3 y 5 de `microduck-sock-heist-composite-v18`. La ejecución desde cualquier otra pose inicial recae en una red anterior del mismo autor, `songkran-duck_6027`.

Entrenamiento ejecutado en el repositorio `pollen-robotics/microduck_rl`, rama `denrakeiw-070`, commit `6c0b5d452`, exportado desde un *checkout* con cambios sin confirmar.

## Capacidades

- Control de locomoción bípeda a 50 Hz con observación de 61 dimensiones y acción de 14 dimensiones para el robot microduck.
- Ejecución de cinco cintas de acción optimizadas, una por semilla oficial, seleccionadas automáticamente a partir de la pose inicial.
- Política perpetua: mantiene el bucle de control hasta ser detenida; se carga en una *slot* de política mediante `robotctl policy load`.
- Normalización de observación integrada en el ONNX, sin preprocesado externo.
- No dispone de tool calling, agentes, razonamiento multi-paso, capacidades multilingües, visión ni audio.
- Resto de tareas (razonamiento, código, matemáticas): fuera del ámbito del modelo.

## Casos de uso

- Evaluación de políticas en la arena de microduck: la política sirve como entrada de competición en simulación; el evaluador ejecuta las cintas y mide el tiempo de llegada por semilla.
- Análisis de optimización basada en búsqueda: servir como referencia reproducible de una receta CMA-ES + *pattern search* sobre un evaluador réplica, útil para estudiar convergencia de metas de tiempo.
- Estudio de saturación de actuadores: el caso del *clamping* al límite motor demuestra cómo acciones saturadas bloquean el gradiente de búsqueda y cómo recuperar sensibilidad.
- Integración en el *daemon* `robotctl`: la política ocupa una *slot* y se invoca desde el `manifest.json` con esquema 2, útil para probar el flujo de carga de políticas en el ecosistema microduck.
- Reutilización como punto de partida (*baseline*) para nuevas semillas: las cintas optimizadas pueden servir de inicialización para posteriores búsquedas en la misma arena.
- Referencia de *remix* de políticas: demuestra el patrón de police heredada (composite v18/v19) más red de respaldo para poses no reconocidas.

## Benchmarks y rendimiento

| Semilla | Tiempo (s) |
|---|---|
| 1 | 4,530 |
| 2 | 4,965 |
| 3 | 4,545 |
| 4 | 4,525 |
| 5 | 4,675 |
| Media | 4,648 |

La card declara que las cintas de v2 son más rápidas que las de v1, y que la búsqueda con adelanto creciente en la persecución de la propia trayectoria mejoró las semillas 1 y 5. No se ofrecen comparativas numéricas con otras políticas publicadas ni métricas de otro tipo. No se han publicado resultados de benchmarks fuera de estos tiempos por semilla.

## Requisitos de hardware

- No aplica VRAM estándar: el artefacto es una política ONNX de tamaño no declarado; el repositorio figura con 0,0 GB.
- Ejecución prevista en el propio robot (microduck) a 50 Hz; el cómputo es irrelevante en magnitud para GPUs de consumo.
- GPUs recomendadas: no disponibles; cualquier CPU o GPU capaz de ejecutar ONNX en tiempo real a 50 Hz debería bastar.
- Cabe en GPU de consumo: sí, con toda probabilidad, aunque el dato no se especifica.
- Opciones de despliegue: `robotctl policy load <slot> DenRakEiw/microduck-sockrates-v2-4648` sobre el *daemon* de microduck; en tiempo de ejecución se usa ONNX Runtime.
- Latencia y throughput estimados: no disponibles; el requisito declarado es ejecutar a 50 Hz.

## Comparativa con modelos similares

| Modelo | Tipo | Origen | Dato clave | Licencia |
|---|---|---|---|---|
| microduck-sockrates-v2-4648 | Política RL (remix) | DenRakEiw | Tiempo medio 4,648 s; 5 cintas | No disponible |
| microduck-sock-heist-composite-v19 | Política RL (base) | rumezhak | Base de las semillas 2 y 4 | No disponible |
| microduck-sock-heist-composite-v18 | Política RL (base) | rumezhak | Base de las semillas 1, 3 y 5 | No disponible |
| gin-sock-d24 | Política RL | GinDuck | Inspiró la búsqueda de finales; sus acciones no se usan | No disponible |
| songkran-duck_6027 | Política RL | DenRakEiw | Camina desde poses de inicio no reconocidas | No disponible |

La comparativa de tiempos entre las políticas base y v2 no está publicada de forma agregada, solo la afirmación de mejora respecto a v1.

## Limitaciones y advertencias

- Uso declarado **solo en simulación**, no para un robot real ("simulation only, not for a real robot").
- Política especializada: las cintas son válidas solo para las cinco poses iniciales reconocidas; fuera de esas poses cae a `songkran-duck_6027`.
- No es un modelo general: no genera texto, no razona, no usa herramientas ni agentes.
- Licencia no declarada: no hay autorización explícita de uso comercial; la card remite a abrir una discusión si algún autor objeto.
- Tamaño del repo 0,0 GB: los artefactos pueden no estar replicados y la descarga puede fallar.
- Entrenamiento exportado desde un *checkout* con cambios sin confirmar, lo que dificulta la reproducibilidad exacta.
- Dependencias de crédito: la card cita a rumezhak, bp-tsuji, HlibPlakhtii, lphatnguyen, jrubiosainz y a1rb4Ck como autores de componentes (arranque de sprint, etc.).
- Riesgo de alucinación: no aplica en el sentido de LLM; sí existe el riesgo de que la política no reconozca la pose inicial y ejecute la red de respaldo con un rendimiento inferior.

## Enlaces

- Hugging Face: https://huggingface.co/DenRakEiw/microduck-sockrates-v2-4648
- Modelo base: https://huggingface.co/rumezhak/microduck-sock-heist-composite-v19
- Modelo base (semillas 1, 3, 5): https://huggingface.co/rumezhak/microduck-sock-heist-composite-v18
- Repositorio microduck: https://github.com/pollen-robotics/microduck
- Repositorio de entrenamiento RL: `pollen-robotics/microduck_rl`, rama `denrakeiw-070`, commit `6c0b5d452` (referencia en la card, sin URL directa)
- Documentación del manifiesto: `docs/policy-manifest.md` en el repositorio del *daemon* (sin URL directa)
