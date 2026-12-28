# DenRakEiw/microduck-sockrates-v18-remix-4455

## Resumen

`DenRakEiw/microduck-sockrates-v18-remix-4455` es una política de control entrenada por refuerzo para el robot bípedo de bajo coste microduck, publicado por el usuario DenRakEiw en Hugging Face. El modelo resuelve el problema de generar una marcha perpetua (locomoción continua a 50 Hz) a partir de observaciones de 61 dimensiones y 14 acciones de control, empaquetada como un archivo ONNX con el normalizador de observaciones integrado.

No es un modelo de lenguaje: es una política de robótica derivada por ajuste fino (finetune) de `jrubiosainz/microduck-sock-heist-relay85-remix-aa66ea62`. Su relevancia es de nicho: sirve como entrada de arena y referencia en una cadena de remixes comunitarios que optimizan tiempos de recorrido para cinco semillas oficiales, con un tiempo declarado de 4,455 s. El autor indica explícitamente que es solo para simulación y no para un robot real.

El repositorio tiene un tamaño de 0,0 GB, 0 descargas y 0 likes en el momento de la consulta, y no declara licencia ni idiomas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Política de control por refuerzo exportada a ONNX (red neuronal; topología interna no disponible) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible; la política opera en bucle a 50 Hz con observaciones de 61 dimensiones |
| Tipos de cuantizacion | no disponible (se distribuye un `policy.onnx`; no se documentan variantes cuantizadas) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | no disponible |
| Formato de pesos | ONNX (`policy.onnx`) más `manifest.json`, esquema 2 del manifiesto de políticas de microduck |

## Arquitectura y entrenamiento

La política consumes observaciones de 61 dimensiones y produce 14 acciones a 50 Hz en modo perpetuo: se ejecuta en bucle hasta que se le indica lo contrario, como una marcha cargada en un slot de política del demonio `robotctl`. El normalizador de observaciones está integrado en `policy.onnx`, por lo que deben alimentarse observaciones en bruto. No se detalla la arquitectura interna de la red (capas, activaciones ni tamaño).

El entrenamiento se realizó con el repositorio `pollen-robotics/microduck_rl`, rama `denrakeiw-070`, commit `6c0b5d452`, y el autor advierte de que el export se hizo desde un checkout con cambios sin confirmar. En lugar de una búsqueda de política puramente desde cero, la ficha describe un "remix": cinco cintas de acciones fijas, una por semilla oficial, reconocidas a partir de la pose inicial. La mayor parte del comportamiento procede de trabajos previos de la comunidad: los cinco recorridos parten de `jrubiosainz/microduck-sock-heist-relay85-remix-aa66ea62` (4,456 s), y la cadena de ascendencia incluye `rumezhak/microduck-sock-heist-composite-v21` (4,480 s), `alinalabaz/microduck-sock-heist-tape-v15` y `dafrost22/microduck-rosscomp-shuffle-v1`. El único cambio propio declarado es una mejora de la semilla 4, de 4,435 s a 4,430 s; el resto de recorridos se ajustaron como mucho ligeramente sin cambiar los tiempos oficiales. Para poses iniciales distintas a las cinco reconocidas, la política recurre a una red antigua propia, `songkran-duck_6027`. El autor señala que el código se escribió con agentes de IA.

## Capacidades

- Locomoción bípeda perpetua a 50 Hz sobre el robot microduck en entorno de simulación.
- Correspondencia entre observación (61 dimensiones) y acción (14 dimensiones) mediante un único archivo ONNX con normalización integrada.
- Ejecución de cinco cintas de acciones fijas, una por semilla oficial, seleccionadas a partir de la pose inicial.
- Recuperación a una política de reserva (`songkran-duck_6027`) cuando la pose inicial no coincide con ninguna de las cinco reconocidas.
- Carga en el demonio del robot con `robotctl policy load <slot>` y manifiesto conforme al esquema 2.
- Tiempos declarados por semilla: semilla 1 4,280 s; semilla 2 4,765 s; semilla 3 4,335 s; semilla 4 4,430 s; semilla 5 4,465 s.
- No soporta generación de texto, razonamiento, código, visión, tool calling, agentes ni capacidades multilingües.

## Casos de uso

- Benchmark comunitario de locomoción en la arena "sock heist": la política se carga en un slot y se compara su tiempo de recorrido (4,455 s) con el de las entradas rivales de la misma cadena de remixes.
- Reproducción de tiempos en simulación: al reconocer la pose inicial y reproducir la cinta correspondiente, permite verificar de forma determinista los tiempos oficiales por semilla en un entorno controlado.
- Punto de partida para nuevos remixes: su linaje documentado (relay85, relay81, relay67, relay75, relay61, relay10, composite v21, tape v15) sirve como base para ajustes de política posteriores.
- Validación de la tubería `pollen-robotics/microduck_rl`: el modelo exportado desde la rama `denrakeiw-070` permite comprobar el flujo de exportación a ONNX y la conformidad con el esquema 2 del manifiesto.
- Pruebas del demonio `robotctl`: sirve como política de ejemplo para probar la carga de slots y la gestión de manifiestos en el daemon.
- Integración en experimentos de aprendizaje por refuerzo sobre el robot microduck: al ser un `.onnx` pequeño con observación y acción fijas, encaja como política preentrenada de referencia en comparaciones de genotipo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La ficha solo documenta tiempos de recorrido por semilla en la arena de simulación:

| Metrica | Valor |
|---|---|
| Tiempo declarado | 4,455 s |
| Modelo base (relay85) | 4,456 s |
| Semilla 1 | 4,280 s |
| Semilla 2 | 4,765 s |
| Semilla 3 | 4,335 s |
| Semilla 4 | 4,430 s (mejorada desde 4,435 s) |
| Semilla 5 | 4,465 s |
| Ancestro composite v21 | 4,480 s |

## Requisitos de hardware

- VRAM estimada: no disponible. El repositorio ocupa 0,0 GB y la política es un único `policy.onnx` de tamaño no documentado; la inferencia a 50 Hz depende de la revisión concreta del archivo.
- GPU recomendadas: no disponibles; la ficha no especifica requisitos de inferencia.
- Cabida en GPU de consumo: no disponible.
- Despliegue: carga a través del demonio `robotctl` (`sudo robotctl policy load <slot> DenRakEiw/microduck-sockrates-v18-remix-4455`) o ejecución directa del archiv´onnx con cualquier motor compatible con ONNX. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI, que no son aplicables a este tipo de política.
- Latencia y throughput: la política está pensada para funcionar a 50 Hz de forma continua; no se aportan cifras de latencia ni de throughput.

## Comparativa con modelos similares

| Modelo | Tiempo declarado | Relación con este modelo | Licencia | Disponibilidad |
|---|---|---|---|---|
| `DenRakEiw/microduck-sockrates-v18-remix-4455` | 4,455 s | Este modelo | no disponible | Hugging Face |
| `jrubiosainz/microduck-sock-heist-relay85-remix-aa66ea62` | 4,456 s | Modelo base del que parte | no disponible | Hugging Face |
| `rumezhak/microduck-sock-heist-composite-v21` | 4,480 s | Ancestro en el linaje | no disponible | Hugging Face |
| `DenRakEiw/microduck-sockrates-v17-remix-4466` | 4,765 s (semilla 2) | Versión anterior propia | no disponible | Hugging Face |

El resto de entradas de la cadena (relay81, relay75, relay67, relay61, relay10, tape v15, rosscomp shuffle v1) no declaran tiempos en la información disponible. La comparativa se limita al tiempo de recorrido en la arena; no se publican métricas de robustez, parámetros ni licencias, por lo que no es posible comparar arquitectura ni coste.

## Limitaciones y advertencias

- El autor indica explícitamente que es una entrada de arena, solo para simulación y no para un robot real.
- Depende fuertemente de la pose inicial: las cinco cintas se seleccionan reconociendo la pose de arranque, y fuera de las cinco oficiales recurre a la red antigua `songkran-duck_6027`. Cambios mínimos en la condición inicial pueden degradar el rendimiento.
- La mayor parte del comportamiento no es original: procede de trabajos de rumezhak, jrubiosainz, alinalabaz y dafrost22, y de autores previos como a1rb4Ck, lphatnguyen, bp-tsuji y HlibPlakhtii. El autor pide que se abra una discusión si algún autor se opone, lo que implica una incertidumbre real sobre la cadena de atribución y los derechos de uso.
- Licencia no declarada: no hay autorización explícita de uso comercial ni de redistribución; debe tratarse como restringida a la espera de que el autor la aclare.
- El export se generó desde un checkout con cambios sin confirmar en la rama `denrakeiw-070` (commit `6c0b5d452`), por lo que la reproducibilidad exacta del entrenamiento no está garantizada.
- Riesgo de sobreajuste al entorno de simulación y a las cinco semillas documentadas; no hay evidencia de generalización a otras tareas.
- Metadatos incompletos: sin licencia, sin idiomas, sin tamaño de parámetros y con 0 descargas y 0 likes, lo que impide validar su uso en producción.
- El código se wrote con agentes de IA, según el propio autor; conviene revisar el pipeline antes de reutilizarlo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/DenRakEiw/microduck-sockrates-v18-remix-4455
- Modelo base: https://huggingface.co/jrubiosainz/microduck-sock-heist-relay85-remix-aa66ea62
- Versión anterior propia (Sockrates v17): https://huggingface.co/DenRakEiw/microduck-sockrates-v17-remix-4466
- Repositorio del robot microduck: https://github.com/pollen-robotics/microduck
- Repositorio de entrenamiento RL: `pollen-robotics/microduck_rl`, rama `denrakeiw-070`, commit `6c0b5d452`
- Referencia del manifiesto: `docs/policy-manifest.md` en el repositorio del daemon
