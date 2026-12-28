# jrubiosainz/microduck-tug-r974-7c7898f3

## Resumen

`jrubiosainz/microduck-tug-r974-7c7898f3` es una política de control para robótica simulada, publicada en Hugging Face por el usuario `jrubiosainz`, que compite en la modalidad Tug of War (tirar de la cuerda) de la Microduck Arena de Pollen Robotics. No se trata de un modelo de lenguaje: es una red neuronal pequeña (policy) que genera acciones de control para un robot Microduck simulado en MuJoCo, exportada en formato ONNX y consumida mediante la librería `microduck`.

El modelo es un *remix* o fusión (merge) de hasta veinte políticas base publicadas por otros autores (alinalabaz, DenRakEiw, rumezhak, GinDuck y alexhegit), combinadas con una búsqueda propia del autor que ajusta un pequeño número de acciones al final de cada combate ("bout"). Los resultados declarados son distancias medias de 169,719869 cm sobre cinco semillas de la modalidad *rating*, con un máximo de 170,30799 cm en la semilla 4 y un mínimo de 169,23400 cm en la semilla 2.

Es relevante en el ecosistema de robótica open source porque ilustra una práctica emergente: la evolución y mezcla comunitaria de políticas de control sobre un banco de pruebas común (Microduck Arena), con verificación reproducible en dos procesos independientes del runner de la Arena. El autor advierte explícitamente de que es una política solo para simulación y no un controlador válido para un robot físico.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (red neuronal de política; inferencia vía ONNX Runtime) |
| Parametros totales | No disponible |
| Parametros activos | No disponible (no es un modelo MoE) |
| Longitud de contexto | No aplica (no es un modelo de lenguaje) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (salida de acciones continuas de control, no texto) |
| Licencia | No disponible |
| Formato de pesos | ONNX (según tag `onnx` y ejecución con ONNX Runtime 1.24.4) |

Otros datos técnicos disponibles: biblioteca `microduck`, pipeline `robotics`, tags `microduck`, `microduck-policy`, `microduck-arena`, `robotics`, `onnx`. El SHA-256 de la política es `7c789f38bbb77046ea1936711d22d0ae055b6da1bb569133624b3b091382412` (citado en la model card como `7c789f38...`; véase la sección de enlaces para el valor exacto). El tamaño del repositorio aparece como 0.0 GB y las descargas y likes son 0 en el momento de la consulta.

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura de la red (capas, número de parámetros, tipo de red). Por los metadatos (tags `microduck-policy`, `onnx`), se trata de una política neuronal que recibe el estado de la simulación y emite valores de acción continuos (en la model card se menciona "10 action values adjusted by our search" en la semilla 5). La inferencia se ejecuta con ONNX Runtime sobre MuJoCo, en el entorno de la Microduck Arena.

El proceso de construcción es una fusión de políticas (*merge*) seguida de búsqueda local. Cada bout de la modalidad *rating* parte del mejor bout publicado para esa semilla (identificado en la tabla de la model card) y el autor aplica una búsqueda que modifica un puñado de acciones cerca del final del episodio; si el resultado mejora la distancia, se conserva. Las primeras 26 acciones de cada bout no se tocan. La procedencia es acumulativa: por ejemplo, `tug-rating-v123` de alinalabaz es la base de la semilla 1, `tug-rating-v66` la de la semilla 2, `tug-r967-b7ba011a` de jrubiosainz la de la semilla 3 (sin cambios), `tug-rating-v116` la de la semilla 4 y `tug-rating-v150` la de la semilla 5. Los bouts de copa (cup) usan la red de `microduck-tug-cup8-a66-g66-centre`, a su vez basada en la cadena `alinalabaz/microduck-tug-cup8` → `rumezhak/tug-cup7-tug14-search-own` → `DenRakEiw/songkran-duck-tug14`.

No hay información sobre número de parámetros, dataset de entrenamiento original, número de tokens de simulación ni sobre uso de RLHF/DPO (no aplicable). Tampoco se mencionan innovaciones como decodificación especulativa o attention linear.

## Capacidades

- Generación de acciones de control para el robot Microduck en la modalidad Tug of War (modalidades *rating* y *cup*) de la Microduck Arena.
- Optimización de trayectorias cortas de tiro, con un ajuste local de acciones al final de cada bout.
- Ejecución reproducible vía ONNX Runtime con MuJoCo (verificada en dos procesos Linux x86_64 independientes del runner 5 de la Arena: numpy 2.4.1, MuJoCo 3.10.0, ONNX Runtime 1.24.4).
- Integración como política en la plataforma de evaluación Microduck Arena (Space de Pollen Robotics).
- No dispone de generación de texto, razonamiento en lenguaje natural, soporte de tool calling, agentes multi-paso, capacidades multilingües, visión, audio ni thinking mode.

## Casos de uso

- Competición en la Microduck Arena (modalidad rating): el modelo se evalúa directamente como política en las cinco semillas de rating, donde declara distancias de 169,23400 a 170,30799 cm (media 169,719869 cm). Es adecuado porque está específicamente construido y verificado contra el runner de esa arena.
- Competición en la modalidad cup: la red de `microduck-tug-cup8-a66-g66-centre` usada por los bouts de copa permite presentar la política a torneos de la arena sin reentrenamiento.
- Reproducción de resultados por terceros: el SHA-256 de la política y el archivo `x86-replay-receipt.json` permiten a un investigador verificar que los cinco resultados se reproducen bit a bit en el entorno declarado, lo cual es útil para estudios de reproducibilidad en evaluación de políticas.
- Investigación en fusión y búsqueda local de políticas: el modelo sirve como caso de estudio de *merge* iterativo (20 políticas base) combinado con búsqueda de acciones al final del episodio; útil para diseñar métodos de refuerzo ligero sobre políticas preexistentes.
- Benchmarking de controladores para robots simulados: se puede comparar en igualdad de condiciones contra las políticas de alinalabaz, DenRakEiw, rumezhak y alexhegit usando el mismo runner y los mismos cinco seeds.
- Educación y divulgación en robótica simulada: el modelo demuestra cómo un usuario puede clonar, fusionar y buscar mejoras sobre políticas comunitarias y verificar el resultado en un banco de pruebas común.

## Benchmarks y rendimiento

Resultados declarados por el autor en la modalidad rating de Microduck Arena (distancia en centímetros; mayor es mejor):

| Semilla | Distancia (cm) | Base en la que se apoya | Incremento de la búsqueda del autor |
|---|---|---|---|
| Seed 1 | 169,71931 | alinalabaz/tug-rating-v123 (169,71912 cm) | +0,000197 cm |
| Seed 2 | 169,23400 | alinalabaz/tug-rating-v66 (169,13251 cm) | +0,101489 cm |
| Seed 3 | 170,01628 | jrubiosainz/tug-r967-b7ba011a (170,01628 cm) | sin cambios |
| Seed 4 | 170,30799 | alinalabaz/tug-rating-v116 (169,47455 cm) | +0,833446 cm |
| Seed 5 | 169,32176 | alinalabaz/tug-rating-v150 (169,32176 cm) | misma puntuación, 10 acciones ajustadas |
| **Media** | **169,719869** | — | — |

No se han publicado en la información disponible resultados de benchmarks estándar de lenguaje (MMLU, HumanEval, GSM8K, etc.), lo cual es coherente con que no se trate de un modelo de lenguaje. Tampoco hay comparación numérica directa contra las políticas base de las que proviene.

## Requisitos de hardware

- VRAM / memoria: no disponible. La naturaleza de política ONNX de tamaño muy pequeño (el repositorio figura con 0.0 GB) sugiere que la inferencia es ligera, pero no se declara cifra alguna de memoria ni GPU.
- GPU recomendadas: no disponible. La evaluación declarada se ejecutó en CPU Linux x86_64 (runner 5), sin GPU indicada.
- ¿Cabe en GPU de consumo?: altamente probable dada la ausencia de metadatos de parámetros y el tamaño 0.0 GB del repositorio, pero no está confirmado en la información disponible.
- Opciones de despliegue: ONNX Runtime 1.24.4 como motor declarado, junto con MuJoCo 3.10.0 y numpy 2.4.1 en el runner de la Microduck Arena; librería Python `microduck`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Contexto / parámetros | Rendimiento declarado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| jrubiosainz/microduck-tug-r974-7c7898f3 | Política ONNX para Tug of War | No disponible | Media 169,719869 cm en rating (5 semillas) | No disponible | Pública en HF (0 descargas) |
| alinalabaz/microduck-tug-rating-v123 | Política base de la semilla 1 | No disponible | 169,71912 cm (seed 1) | No disponible | Pública en HF (referenciada) |
| alinalabaz/microduck-tug-rating-v116 | Política base de la semilla 4 | No disponible | 169,47455 cm (seed 4) | No disponible | Pública en HF (referenciada) |
| jrubiosainz/microduck-tug-cup8-a66-g66-centre | Política para bouts de copa | No disponible | No disponible | No disponible | Pública en HF (referenciada) |
| alexhegit/microduck-tug-rocm | Política ROCm (Apache-2.0) | No disponible | No disponible | Apache-2.0 | Pública en HF (referenciada) |

La comparativa completa queda limitada por la ausencia de parámetros y métricas públicas de las políticas base; el único número comparable en la información disponible son las distancias en centímetros para las semillas de rating citadas en la model card.

## Limitaciones y advertencias

- Solo simulación: el autor advierte explícitamente que es un modelo para la Microduck Arena y "no un controlador para un robot real". No debe desplegarse en hardware físico.
- Dependencia de un banco de pruebas concreto: los resultados solo son comparables dentro del runner de la Microduck Arena (numpy 2.4.1, MuJoCo 3.10.0, ONNX Runtime 1.24.4); cambios de versión pueden alterar los resultados.
- Licencia ambigua: la mayoría de las políticas fuente declaran no licencia; solo el trabajo de alexhegit es Apache-2.0 y su texto se incluye en `NOTICE`. El autor indica que no se re-licencia nada y que no pidió permiso a los autores originales antes de publicar; si algún autor objeta, hay que abrir una discusión en el repositorio.
- Riesgo de atribución y trazabilidad: el modelo es un *merge* de hasta veinte revisones de políticas ajenas; la calidad de la evidencia depende de que los `NOTICE` y las revisiones citadas coincidan exactamente con las usadas.
- Cero adopción pública: 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de comunidad.
- Sesgos: no disponibles. No aplica riesgo de alucinación en el sentido de modelos de lenguaje.
- Limitaciones de idioma/capacidades: no aplica; no procesa texto.
- Uso comercial: no está declarado; en la práctica, la ausencia de licencias claras en las fuentes y el aviso del autor sobre no re-licenciar convierten el uso comercial en un terreno jurídicamente incierto.
- Reproducibilidad verificada de forma limitada: solo se declara la ejecución de dos procesos Linux x86_64 en el runner de la Arena; no hay informe de verificación en otros sistemas operativos o configuraciones de hardware.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jrubiosainz/microduck-tug-r974-7c7898f3
- Microduck Arena (Pollen Robotics): https://huggingface.co/spaces/pollen-robotics/microduck-arena
- Bases citadas en la model card (repositorios de Hugging Face):
  - https://huggingface.co/jrubiosainz/microduck-tug-cup8-a66-g66-centre
  - https://huggingface.co/alinalabaz/microduck-tug-rating-v123
  - https://huggingface.co/alinalabaz/microduck-tug-rating-v66
  - https://huggingface.co/jrubiosainz/microduck-tug-r967-b7ba011a
  - https://huggingface.co/alinalabaz/microduck-tug-rating-v116
  - https://huggingface.co/alinalabaz/microduck-tug-rating-v150
  - https://huggingface.co/alinalabaz/microduck-tug-cup8
  - https://huggingface.co/rumezhak/microduck-tug-cup7-tug14-search-own
  - https://huggingface.co/DenRakEiw/microduck-songkran-duck-tug14
  - https://huggingface.co/alexhegit/microduck-tug-rocm
- Archivos de evidencia referenciados en la model card: `x86-replay-receipt.json` y `NOTICE` (presentes en el repositorio del modelo).
- SHA-256 declarado de la política: `7c789f38bbb77046ea1936711d22d0ae055b6da1bb569133624b3b091382412`.
