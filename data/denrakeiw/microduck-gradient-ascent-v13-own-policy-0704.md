# DenRakEiw/microduck-gradient-ascent-v13-own-policy-0704

## Resumen

microduck-gradient-ascent-v13-own-policy-0704 es una política de locomoción para el robot bípedo microduck de Pollen Robotics, publicada por el usuario DenRakEiw como participante en la Arena de dicho proyecto. No es un modelo de lenguaje: es una red neuronal pequeña (dos capas ocultas de 256 neuronas) que mapea observaciones de 61 dimensiones a 14 acciones a 50 Hz y genera una marcha continua ("perpetual"), pensada para cargarse en una ranura de política del robot mediante `robotctl policy load`.

El modelo deriva por fine-tuning de `dafrost22/microduck-rosscomp-hill-get-your-own-policy`, al que se añaden como entradas altura, velocidad y distancia, y se entrenó después con PPO en una réplica GPU de la física de la Arena, usando como referencia de ritmo las políticas de jrubiosainz. Se presenta como entrada de Arena basada en grabaciones de las cinco salidas oficiales, con marcas de 0,704 s, y declara explícitamente que es solo para simulación y no para un robot real.

Su relevancia es anecdótica y muy acotada: ejemplifica el ecosistema de entrenamiento de políticas de código abierto para microduck, pero el repositorio no contiene pesos entrenados (el archivo exportado es un `policy.onnx` que reproduce las cinco carreras grabadas reconocidas por pose inicial), tiene 0 descargas, 0 likes, tamaño de repositorio de 0,0 GB y carece de licencia e idiomas declarados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal feed-forward de 2 capas ocultas de 256 neuronas (política RL para control continuo; no es un transformer) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica; entrada de 61 dimensiones, salida de 14 acciones a 50 Hz |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de robotica, sin capacidad linguistica) |
| Licencia | no disponible |
| Formato de pesos | ONNX (`policy.onnx`), con normalizador de observaciones embebido, y `manifest.json` con esquema 2 del manifiesto de políticas de microduck |

## Arquitectura y entrenamiento

La política es una red más pequeña que la de su modelo base, con dos capas ocultas de 256 neuronas, que recibe 61 dimensiones de observación y emite 14 acciones a 50 Hz. Frente al modelo base añade altura, velocidad y distancia como entradas. Primero aprendió a caminar imitando la red incluida en `dafrost22/microduck-rosscomp-hill-get-your-own-policy` y después se entrenó para velocidad con PPO en una copia GPU de la física de la Arena; el ritmo (distancia sobre tiempo) de tres políticas de jrubiosainz se usó solo como referencia, sin reutilizar acciones grabadas de ellas. Tampoco se usan grabaciones de dafrost22.

El detalle crítico es que la red entrenada no está en el archivo publicado: la Arena no proporciona a las entradas la altura, velocidad y distancia que la red necesita, de modo que el archivo reproduce las cinco carreras grabadas sobre las salidas oficiales, reconocidas por pose inicial, y para cualquier otra salida recurre a una red anterior del autor (`songkran-duck_6027`). El entrenamiento está asociado al repo `pollen-robotics/microduck_rl`, rama `denrakeiw-070`, commit `6c0b5d452`, exportado desde un checkout con cambios sin commitear. El autor indica que el código se escribió con agentes de IA.

## Capacidades

- Generación de una marcha continua (perpetual) para la política: se ejecuta hasta que se le indica lo contrario.
- Control bípedo con observación de 61 dimensiones y 14 acciones a 50 Hz.
- Reproducción de las cinco carreras grabadas en las salidas oficiales de la Arena, identificadas por pose inicial.
- Fallback a la red antigua `songkran-duck_6027` en salidas distintas de las oficiales.
- Carga directa como ranura de política del robot mediante `robotctl`.
- Sin capacidades de generación de texto, razonamiento, código, visión, audio, tool calling ni multilingüismo.

## Casos de uso

- Reproducción de los resultados de la Arena: cargar la política en una ranura y verificar que se reproducen las cinco carreras reconocidas por pose inicial, útil para auditar entradas de la competición.
- Entrenamiento por destilación como docente: el autor invita explícitamente a usar la política como profesor sin condiciones para entrenar políticas propias sobre el robot simulado.
- Referencia de ritmo para búsqueda de políticas: servir como base de comparación de velocidad (distancia sobre tiempo) en experimentos de PPO sobre la física del microduck.
- Integración en simulador: emplear `policy.onnx` con el manifiesto para pruebas de carga de políticas en el daemon de microduck.
- Remezcla o edición de las carreras grabadas: el autor permite pulir, editar o empalmar sus grabaciones, con la regla informal de bautizar el resultado como "DenRakEiw's Unpaid Intern".
- Prueba de compatibilidad del esquema de manifiestos: validar el cumplimiento del esquema 2 de `docs/policy-manifest.md` con un ejemplo real.
- Exploración educativa de flujos RL en robótica: caso de estudio de un pipeline (imitar marcha, luego optimizar velocidad con PPO) reproducible en rama `denrakeiw-070` de `pollen-robotics/microduck_rl`.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. el autor solo cita una marca propia de 0,704 s para el conjunto de cinco salidas oficiales, sin tabla comparativa ni protocolo detallado en la información proporcionada.

## Requisitos de hardware

- Inferencia en robot o simulador: carga de un ONNX de red pequeña (dos capas de 256); no se publica tamaño exacto del archivo ni consumo de VRAM, aunque un repositorio de 0,0 GB sugiere un fichero muy ligero.
- GPU recomendadas: no disponible; por el tamaño de la red, cualquier CPU o GPU consumer debería bastar para inferencia, pero no hay datos medidos.
- Cabe en GPU consumer: previsiblemente sí, sin cifras confirmadas.
- Opciones de despliegue: `policy.onnx` con `manifest.json` esquema 2 y el comando `robotctl policy load <slot> DenRakEiw/microduck-gradient-ascent-v13-own-policy-0704`; despliegues con vLLM, llama.cpp o TGI no aplican.
- Latencia y throughput: 50 Hz de ciclo de control como requisito operativo; no hay cifras de latencia o rendimiento publicadas.

## Comparativa con modelos similares

| Modelo | Tipo | Entrada / salida | Relación | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DenRakEiw/microduck-gradient-ascent-v13-own-policy-0704 (este) | Política RL microduck | 61-D a 50 Hz / 14 acciones | Fine-tune de dafrost22 | no disponible | HF, 0 descargas, repo de 0,0 GB |
| dafrost22/microduck-rosscomp-hill-get-your-own-policy | Política RL microduck | 61-D a 50 Hz / 14 acciones | Modelo base del anterior | no disponible | HF |
| jrubiosainz/microduck-hill-d36-own-policy-64d902d3 | Política RL microduck | 61-D a 50 Hz / 14 acciones | Referencia de ritmo, no de acciones | no disponible | HF |
| jrubiosainz/microduck-hill-d46-own-policy-d22fe3a6 | Política RL microduck | 61-D a 50 Hz / 14 acciones | Referencia de ritmo, no de acciones | no disponible | HF |
| jrubiosainz/microduck-hill-d49-own-policy-9e9856ae | Política RL microduck | 61-D a 50 Hz / 14 acciones | Referencia de ritmo, no de acciones | no disponible | HF |

No se dispone de marcas de rendimiento de las alternativas, por lo que la comparación solo puede hacerse por procedencia y formato de publicación.

## Limitaciones y advertencias

- Solo simulación: el autor advierte explícitamente que la entrada es de Arena y no sirve para un robot real.
- No contiene pesos: la red entrenada no está incluida; el archivo reproduce cinco carreras grabadas se reconocen por pose inicial y recurre a `songkran-duck_6027` en cualquier otra salida.
- Entrada limitada por la Arena: la política necesita altura, velocidad y distancia que la Arena no entrega, lo que motivó el esquema de reproducción.
- Licencia no disponible en la ficha de Hugging Face, lo que impide determinar condiciones de uso comercial; las indicaciones del autor ("sin condiciones" como docente, regla de nombre al remezclar) son reglas de honor y no un texto de licencia verificable.
- Sin benchmark público, sin métricas de generalización a salidas no oficiales y sin idiomas declarados.
- Repositorio vacío o prácticamente vacío (0,0 GB, 0 descargas, 0 likes) y exportado desde un checkout con cambios sin commitear: la reproducibilidad exacta del entrenamiento no está garantizada solo con la información del commit.
- Código generado con agentes de IA según el autor: conviene auditar la rama `denrakeiw-070` antes de reintentar el entrenamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/DenRakEiw/microduck-gradient-ascent-v13-own-policy-0704
- Modelo base: https://huggingface.co/dafrost22/microduck-rosscomp-hill-get-your-own-policy
- Política de referencia de ritmo (d36): https://huggingface.co/jrubiosainz/microduck-hill-d36-own-policy-64d902d3
- Política de referencia de ritmo (d46): https://huggingface.co/jrubiosainz/microduck-hill-d46-own-policy-d22fe3a6
- Política de referencia de ritmo (d49): https://huggingface.co/jrubiosainz/microduck-hill-d49-own-policy-9e9856ae
- Proyecto microduck: https://github.com/pollen-robotics/microduck
- Repositorio de entrenamiento RL: `pollen-robotics/microduck_rl`, rama `denrakeiw-070`, commit `6c0b5d452`
- Documentación del manifiesto de políticas: `docs/policy-manifest.md` en el repositorio del daemon (ruta citada en la model card; sin URL directa proporcionada)
- Paper y demostraciones: no disponibles
