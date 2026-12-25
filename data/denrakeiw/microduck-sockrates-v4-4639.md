# DenRakEiw/microduck-sockrates-v4-4639

## Resumen

`microduck-sockrates-v4-4639` es una politica de control por refuerzo para el robot bipedo de bajo coste microduck de Pollen Robotics (61 dimensiones de observacion, 14 acciones, control a 50 Hz). Lo publica el usuario DenRakEiw como entrada de la Arena de la competicion "sock heist", derivada por finetune de `rumezhak/microduck-sock-heist-composite-v19` (semillas 2 y 4) y de `rumezhak/microduck-sock-heist-composite-v18` (semillas 1, 3 y 5). No es un modelo de lenguaje: es un controlador de locomotion exportado a ONNX con un `manifest.json` compatible con el esquema 2 del manifiesto de politicas del daemon.

El modelo resuelve una tarea muy concreta: reproducir cinco cintas de acciones fijas (una por semilla oficial) que completan el recorrido de la Arena en 4.515, 4.960, 4.545, 4.520 y 4.655 s (media 4.639 s). La mejora respecto a v3 se obtuvo con recocido simulado y busqueda CMA-ES por etapas sobre una replica exacta del evaluador de la Arena, con una tecnica de clamping previo de acciones al limite del motor para que la busqueda no quede bloqueada por saturaciones.

Es relevante ahora porque muestra un patron emergente de ingenieria de politicas de robots: modelos de control pequenos, exportados a ONNX, con metadatos estandarizados para su carga en el robot, y optimizacion de tiempos de forma agresiva y verificable. El propio autor advierte que es una entrada de simulacion y no debe usarse en un robot real.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (politica de RL para robot, exportada a ONNX; no se detalla red ni numero de capas) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible; entorno de control a 50 Hz con observacion de 61 dimensiones |
| Tipos de cuantizacion | no disponible (pesos en ONNX; no se indican variantes cuantizadas) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | no disponible |
| Formato de pesos | ONNX (`policy.onnx`) + `manifest.json` (esquema 2 del manifiesto de politicas de microduck) |

## Arquitectura y entrenamiento

No se detalla la arquitectura interna de la red politica en la informacion disponible. Se sabe que consume observaciones raw de 61 dimensiones y emite 14 acciones a 50 Hz, y que el normalizador de observaciones esta incluido en `policy.onnx`, de modo que el robot debe alimentar observaciones sin preprocesar. El modelo se exporta desde el repositorio `pollen-robotics/microduck_rl`, rama `denrakeiw-070`, commit `6c0b5d452`, con cambios locales sin confirmar en el checkout de exportacion.

El entrenamiento real de la politica base corresponde a los modelos `rumezhak/microduck-sock-heist-composite-v19` y `v18`. Sobre esas bases, DenRakEiw aplica una busqueda sobre los pasos finales de cinco cintas de acciones fijas (una por semilla oficial) usando una replica exacta del evaluador de la Arena: CMA-ES por etapas que persigue su propia ejecucion ligeramente por delante, busqueda de los ultimos pasos en funcion del tiempo de finalizacion, busqueda por patrones y, desde v2, recocido simulado. Un truco central es hacer clamping de cada accion al borde del limite del motor antes de buscar; como muchas acciones de estas cintas piden mas de lo que los motores pueden dar, el clamping deja la ejecucion bit-identica pero desbloquea la mejora de valores. v4 es una ejecucion mas larga de la misma busqueda que v3, y mejora las semillas 1, 4 y 5 en uno, uno y tres ticks respectivamente.

## Capacidades

- Control de locomocion del robot microduck mediante politica perpetua (ejecuta indefinidamente hasta que se le indique lo contrario), cargada en un slot de politica.
- Reproduccion determinista de cinco cintas de acciones, reconocidas por la pose inicial: una por cada semilla oficial de la Arena.
- Ejecucion de la tarea "sock heist" con tiempos de 4.515 s (semilla 1), 4.960 s (semilla 2), 4.545 s (semilla 3), 4.520 s (semilla 4) y 4.655 s (semilla 5), media 4.639 s.
- Arranque de sprint (idea heredada de las tarjetas de rumezhak) y salida temprana del semaforo rojo.
- Fallback: desde cualquier otra pose inicial, la red antigua propia `songkran-duck_6027` camina.
- Inferencia en ONNX en el robot, con normalizador integrado en el grafo.
- No dispone de: generacion de texto, tool calling, agentes, capacidades multilingues, vision ni audio.

## Casos de uso

- Evaluacion reproducible en la Arena de microduck: cargar el modelo en un slot y verificar los tiempos declarados por semilla como referencia de comparacion frente a otras entradas.
- Benchmark de tecnicas de optimizacion de cintas de acciones: servir de linea base para medir si nuevas busquedas (CMA-ES, recocido simulado, busqueda por patrones) mejoran tiempos de una politica dada.
- Investigacion sobre clamping de acciones saturadas: caso de estudio de como el limite fisico de los motores oculta gradientes en la busqueda y como el clamping al borde del limite repone mejora sin alterar el recorrido.
- Estudios de robustez de politicas perpetuas: esta politica solo reconoce la pose inicial de las semillas oficiales; el fallback a `songkran-duck_6027` documenta un patron hibrido de politica especializada mas politica generalista.
- Infraestructura de gestion de politicas de robot: como ejemplo reproducible de empaquetado ONNX + `manifest.json` esquema 2 y carga mediante `robotctl policy load <slot> ...`.
- Comparacion entre sesiones de busqueda: la genealogia v1 a v4 con sus ganancias en ticks por semilla permite estudiar rendimientos decrecientes en la optimizacion de tiempos.
- Replicacion del pipeline de remezcla: partir de `microduck-sock-heist-composite-v19` o `v18` y aplicar el mismo procedimiento sobre una replica del evaluador (solo para competicion o simulacion).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. Los unicos datos de rendimiento son los tiempos de finalizacion por semilla en la Arena:

| Semilla | Tiempo de finalizacion (s) |
|---|---|
| 1 | 4.515 |
| 2 | 4.960 |
| 3 | 4.545 |
| 4 | 4.520 |
| 5 | 4.655 |
| Media | 4.639 |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el tamano del repo figura como 0.0 GB, lo que indicaria un artefacto muy pequeno compatible con ejecucion en el propio robot.
- GPU recomendadas: no disponibles; el modelo es una politica de control a 50 Hz y no se documentan requisitos de aceleracion.
- Cabe en GPU consumer: previsiblemente si, dado el tamano del artefacto, aunque no hay datos oficiales.
- Opciones de despliegue: runtime ONNX; carga en el robot mediante `sudo robotctl policy load <slot> DenRakEiw/microduck-sockrates-v4-4639`; exportacion desde `pollen-robotics/microduck_rl` (rama `denrakeiw-070`, commit `6c0b5d452`). No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican).
- Latencia y throughput estimados: no disponibles; el unico dato temporal es el periodo de control de 50 Hz.

## Comparativa con modelos similares

| Modelo | Tipo | Origen | Tiempo / rendimiento | Licencia |
|---|---|---|---|---|
| DenRakEiw/microduck-sockrates-v4-4639 | Politica RL ONNX para microduck | Finetune de rumezhak composite v19 y v18 + busqueda | Media 4.639 s en cinco semillas | no disponible |
| rumezhak/microduck-sock-heist-composite-v19 | Politica RL para microduck | Modelo base de semillas 2 y 4 | no disponible | no disponible |
| rumezhak/microduck-sock-heist-composite-v18 | Politica RL para microduck | Modelo base de semillas 1, 3 y 5 | no disponible | no disponible |
| DenRakEiw/microduck-sockrates v1, v2, v3 | Versiones anteriores de la misma familia | Remezclas sucesivas | v4 mejora v3 en 1, 1 y 3 ticks en semillas 1, 4 y 5 | no disponible |
| alinalabaz/sock-heist-tape-v7 y v8 | Politicas remezcla de las v1 y v2 | Remezclas de DenRakEiw | no disponible | no disponible |
| GinDuck/gin-sock-d24 | Politica RL para microduck | Referencia citada por el autor | no disponible | no disponible |
| DenRakEiw/songkran-duck_6027 | Politica generalista de caminado | Red propia antigua | Fallback desde poses iniciales no reconocidas | no disponible |

## Limitaciones y advertencias

- Es una entrada de competicion en simulacion: el propio autor indica explicitamente "simulation only, not for a real robot". No debe cargarse en un robot fisico.
- Memoria de cinco cintas fijas: solo funciona desde las poses iniciales de las cinco semillas oficiales; fuera de esas condiciones delega en `songkran-duck_6027`, cuya calidad no se cuantifica aqui.
- No generaliza: no es una politica aprendida para resolver la tarea, sino una optimizacion de cintas de acciones reconocidas por pose de inicio; cualquier cambio en el entorno o en la fisica invalida el resultado.
- La optimizacion se hizo sobre una replica exacta del evaluador de la Arena; diferencias de simulacion o de calibracion del motor pueden degradar o romper los tiempos declarados.
- Acciones saturadas: muchas acciones de las cintas piden mas de lo que los motores pueden dar; el comportamiento depende del clamping al limite del motor descrito por el autor.
- Licencia no disponible: no se puede asumir uso comercial ni redistribucion sin consultar al autor.
- El modelo deriva de modelos de terceros y cita contribuciones de multiples autores (rumezhak, bp-tsuji, HlibPlakhtii, lphatnguyen, jrubiosainz, a1rb4Ck, alinalabaz, GinDuck); el propio autor pide abrir una discusion si algun autor se opone, lo que indica un estado de atribucion abierto.
- La exportacion se hizo desde un checkout con cambios sin confirmar, lo que reduce la trazabilidad exacta del artefacto.
- Sin informacion de idiomas, parametros ni benchmarks: no es un modelo de lenguaje y no debe evaluarse con la bateria habitual de LLM.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/DenRakEiw/microduck-sockrates-v4-4639
- Modelo base (semillas 2 y 4): https://huggingface.co/rumezhak/microduck-sock-heist-composite-v19
- Modelo base (semillas 1, 3 y 5): https://huggingface.co/rumezhak/microduck-sock-heist-composite-v18
- Proyecto microduck: https://github.com/pollen-robotics/microduck
- Repositorio de entrenamiento RL: `pollen-robotics/microduck_rl`, rama `denrakeiw-070`, commit `6c0b5d452`
- Documentacion del manifiesto de politicas: `docs/policy-manifest.md` en el repositorio del daemon (no se ha facilitado URL)
