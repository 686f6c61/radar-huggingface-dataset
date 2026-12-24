# DenRakEiw/microduck-songkran-duck-sprint-0816

## Resumen

DenRakEiw/microduck-songkran-duck-sprint-0816 es una politica de control para el robot bipedo microduck de Pollen Robotics, distribuida como modelo ONNX con 61 dimensiones de observacion y 14 acciones a 50 Hz. No es un modelo de lenguaje: es una politica de aprendizaje por refuerzo que ejecuta una marcha perpetua ("sprint") sobre el robot simulado. Lo publica el usuario DenRakEiw como entrada de arena, derivada por fine-tuning de jrubiosainz/microduck-sprint-d18.

El modelo es fundamentalmente un remix: para las semillas oficiales 2 y 5 reproduce sin cambios la politica base de jrubiosainz; para las semillas 1 y 4 reproduce la cinta de alinalabaz/microduck-sprint-tape-v4 (procedente de rumezhak/microduck-sprint-composite-v3 y Daviw/microduck-sprint-2m-remix). Solo la semilla 3 es un entrenamiento propio: un tracker de horizonte deslizante que hace al pato seguir el movimiento de la ejecucion de la semilla 5, refinado con busqueda propia. Los tiempos obtenidos son 0,810, 0,810, 0,840, 0,810 y 0,810 s (media 0,816 s), por debajo del mejor publice de la semilla 3 (0,815 s).

Su relevancia es limitada y acotada al ecosistema microduck: el autor declara explicitamente que es solo simulacion y no apto para un robot real, y que se trata de un trabajo en curso. El repositorio ocupa 0,0 GB, no tiene descargas ni likes, y no se publican datos de entrenamiento, licencia ni idiomas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Politica de control por aprendizaje por refuerzo, exportada a ONNX; arquitectura interna no disponible |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no aplica (politica reactiva; ventana de observacion de 61 dimensiones) |
| Tipos de cuantizacion | no disponible; se distribuye como policy.onnx |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | no disponible |
| Formato de pesos | ONNX (policy.onnx) y manifest.json segun el esquema 2 del manifiesto de politicas microduck |
| Frecuencia de control | 50 Hz |
| Dimension de observacion | 61 |
| Dimension de accion | 14 |
| Modelo base | jrubiosainz/microduck-sprint-d18 |
| Region | us |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna de la red (capas, tipo de transformer o MLP, numero de parametros). Lo que si especifica es la interfaz: una politica perpetua que recibe 61 valores de observacion y emite 14 acciones a 50 Hz, con el normalizador de observaciones integrado dentro de policy.onnx, de modo que se alimentan observaciones en bruto. El manifest.json sigue el esquema 2 del manifiesto de politicas microduck documentado en docs/policy-manifest.md del repositorio del daemon.

El entrenamiento se realizo con el repositorio pollen-robotics/microduck_rl, rama denrakeiw-070, commit 6c0b5d452, exportado desde un checkout con cambios sin confirmar. La parte propia del autor es un entrenamiento para la semilla 3 basado en un tracker de horizonte deslizante que imita la trayectoria de la ejecucion de la semilla 5, seguido de una busqueda propia. Las demas semillas son reproduccion literal de politicas de terceros. La idea del tracking procede de la tarjeta de rumezhak/hill-remix-leader5. No se informa del numero de episodios, tokens, pasos de entrenamiento ni de si hubo etapas de recompensa o optimizacion adicional.

## Capacidades

- Marcha perpetua ("sprint") del robot bipedo microduck en simulacion, ejecutada hasta que se detiene externamente.
- Carga como slot de politica mediante el comando `sudo robotctl policy load <slot> DenRakEiw/microduck-songkran-duck-sprint-0816`.
- Normalizacion de observaciones integrada en policy.onnx: acepta observaciones crudas de 61 dimensiones.
- Cinco cintas de accion fijas, una por semilla oficial, reconocidas a partir de la pose inicial.
- Semillas 2 y 5: replay sin cambios de jrubiosainz/microduck-sprint-d18.
- Semillas 1 y 4: replay sin cambios de la cinta de alinalabaz/microduck-sprint-tape-v4.
- Semilla 3: trayectoria propia de 0,840 s.
- Desde cualquier otra pose inicial, recurre a la red anterior del autor, songkran-duck_6027, que camina.
- No dispone de generacion de texto, razonamiento, codigo, vision, audio, tool calling, capacidades multilingues ni modo de razonamiento.

## Casos de uso

- Evaluacion comparativa en arena de simulacion: la politica sirve para medir tiempos de sprint en las cinco semillas oficiales (0,810 a 0,840 s), permitiendo comparar directamente contra jrubiosainz/microduck-sprint-d18, alinalabaz/microduck-sprint-tape-v4 y rumezhak/microduck-sprint-composite-v3 en las mismas condiciones.
- Arranque rapido de una politica de marcha en el sandbox microduck: con un unico comando robotctl y observaciones crudas, se obtiene un gait perpetuo sin necesidad de entrenar ni de ajustar normalizadores.
- Pruebas de integracion del daemon y del formato de manifiesto: al seguir el esquema 2 de manifest.json, sirve para validar el cargador de politicas y las interfaces de observacion y accion de 61 y 14 dimensiones a 50 Hz.
- Reproduccion de experimentos de imitacion: la semilla 3 documenta el enfoque de tracker de horizonte deslizante; puede usarse como referencia para validar implementaciones propias de receding-horizon tracking en tareas de locomocion.
- Linea base para fine-tuning posterior: al estar publicada como modelo base relacional de fine-tuning y con el repositorio microduck_rl accesible, un desarrollador puede partir de esta politica para introducir mejoras de velocidad sobre la semilla 3.
- Analisis de comportamiento desde poses alternativas: permite observar el comportamiento fallback de songkran-duck_6027 frente a las cintas fijas, util para estudiar robustez ante condiciones iniciales no cubiertas.

## Benchmarks y rendimiento

| Semilla | Tiempo (s) | Origen en el remix |
|---|---|---|
| 1 | 0,810 | alinalabaz/microduck-sprint-tape-v4 (sin cambios) |
| 2 | 0,810 | jrubiosainz/microduck-sprint-d18 (sin cambios) |
| 3 | 0,840 | Entrenamiento propio (tracker de horizonte deslizante + busqueda) |
| 4 | 0,810 | alinalabaz/microduck-sprint-tape-v4 (sin cambios) |
| 5 | 0,810 | jrubiosainz/microduck-sprint-d18 (sin cambios) |
| Media | 0,816 | — |

Referencia y limitacion publicada en la propia model card: el mejor publico en la semilla 3 marca 0,815 s, frente a los 0,840 s de esta entrada. No se han publicado resultados de benchmarks adicionales como MMLU, HumanEval o GSM8K en la informacion disponible.

## Requisitos de hardware

- Al ser una politica ONNX de 61 entradas y 14 salidas a 50 Hz, las demandas de computo son minimas y cabe en cualquier CPU o GPU consumer; no se publica la VRAM estimada ni el tamano exacto de policy.onnx (el repositorio figura con 0,0 GB).
- No se recomiendan GPU especificas (A100, H100, RTX 4090, etc.) porque la model card no proporciona datos de despliegue.
- Despliegue previsto: el daemon robotctl de Pollen Robotics para microduck, con carga de politicas por slot. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a una politica de control de robot.
- Latencia y throughput estimados: no disponibles, mas alla de la frecuencia nominal de control de 50 Hz.

## Comparativa con modelos similares

| Modelo | Tipo | Tiempos por semilla (s) | Licencia | Disponibilidad |
|---|---|---|---|---|
| DenRakEiw/microduck-songkran-duck-sprint-0816 | Politica ONNX (microduck) | 0,810 / 0,810 / 0,840 / 0,810 / 0,810 (media 0,816) | no disponible | Hugging Face, 0 descargas, 0 likes |
| jrubiosainz/microduck-sprint-d18 | Politica (microduck), modelo base | Replay tipico de las semillas 2 y 5 | no disponible | Hugging Face |
| alinalabaz/microduck-sprint-tape-v4 | Politica (microduck) | Replay tipico de las semillas 1 y 4 | no disponible | Hugging Face |
| rumezhak/microduck-sprint-composite-v3 | Politica (microduck) | no disponible | no disponible | Hugging Face |
| Daviw/microduck-sprint-2m-remix | Politica (microduck) | no disponible | no disponible | Hugging Face |

La comparativa se limita al ecosistema microduck porque se trata de una politica encajada en la interfaz de 61 observaciones y 14 acciones de ese robot; no existen alternativas generalistas comparables para esa interfaz. Los datos de parametros, contexto y rendimiento de los competidores no figuran en la informacion disponible.

## Limitaciones y advertencias

- Declarada explicitamente como arena entry y solo simulacion: no debe cargarse en un robot real.
- Trabajo en curso y en gran parte un remix: tres de las cinco semillas reproducen politicas ajenas sin cambios, por lo que el merito tecnico propio se reduce al entrenamiento de la semilla 3.
- La semilla 3 (0,840 s) es mas lenta que el mejor publico (0,815 s); no supone una mejora en esa semilla.
- Funcionamiento dependiente de la pose inicial: las cintas se reconocen a partir de la pose de arranque y, ante cualquier otra, se cede a la red anterior songkran-duck_6027.
- Fuga de observaciones y acciones fijas por semilla: puede caracterizarse como replay de cinta y no como una politica robusta de proposito general.
- Licencia no disponible: no hay permiso explicito de uso comercial ni atribucion clara mas alla de las menciones a jrubiosainz, alinalabaz, rumezhak, Daviw, bp-tsuji, HlibPlakhtii y otros autores citados en sus tarjetas; el autor pide abrir una discusion si algun autor lo solicita.
- Reproductibilidad incompleta: el propio autor indica que el modelo se exporto desde un checkout con cambios sin confirmar en la rama denrakeiw-070, commit 6c0b5d452.
- No es un modelo de lenguaje: no tiene capacidades de texto, multilingues ni sesgos linguisticos evaluables; los sesgos de comportamiento fisico en simulacion no se han documentado.
- Riesgo de sobreajuste a las condiciones de simulacion de microduck y a la tolerancia del simulador frente a la dinamica real.
- Sin datos de rendimiento estadisticamente robustos: dos cifras decimales por semilla y una unica media; no se informan varianzas ni numero de evaluaciones.
- Cero descargas y cero likes en el momento de la publicacion; ausencia de comunidad que haya validado la politica.

## Enlaces

- Hugging Face: https://huggingface.co/DenRakEiw/microduck-songkran-duck-sprint-0816
- Modelo base: https://huggingface.co/jrubiosainz/microduck-sprint-d18
- Cinta de las semillas 1 y 4: https://huggingface.co/alinalabaz/microduck-sprint-tape-v4
- Origen de la cinta: https://huggingface.co/rumezhak/microduck-sprint-composite-v3
- Origen de la cinta: https://huggingface.co/Daviw/microduck-sprint-2m-remix
- Repositorio del robot microduck: https://github.com/pollen-robotics/microduck
- Repositorio de entrenamiento: https://github.com/pollen-robotics/microduck_rl
- Documentacion del manifiesto de politicas: docs/policy-manifest.md en el repositorio del daemon
