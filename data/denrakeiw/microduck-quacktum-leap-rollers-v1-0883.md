# DenRakEiw/microduck-quacktum-leap-rollers-v1-0883

## Resumen

`microduck-quacktum-leap-rollers-v1-0883` es una política de control para el robot microduck de Pollen Robotics, orientada a la locomoción con ruedas ("rollers") en el entorno de simulación Arena. No es un modelo de lenguaje: se trata de una política de aprendizaje por refuerzo que recibe observaciones de 61 dimensiones y emite 14 acciones a 50 Hz, empaquetada en formato ONNX como gait perpetuo para un slot de política del daemon `robotctl`.

El modelo es un finetune de `jrubiosainz/microduck-roller-d18` y funciona esencialmente como un remix de cinco cintas de acción fijas, una por cada semilla oficial de la Arena, reconocidas a partir de la pose inicial. Los tiempos obtenidos son 0,885 s, 0,875 s, 0,885 s, 0,890 s y 0,880 s según semilla, con una media de 0,883 s. Las mejoras sobre los modelos públicos son inferiores a un tick de 5 ms, por lo que todas las salidas terminan en el mismo tick que sus originales.

Su relevancia es acotada: es un artefacto de trabajo en curso publicado por un autor individual (DenRakEiw), con cero descargas y cero likes en el momento de la consulta, y con un aviso explícito del propio autor de que está destinado solo a simulación, no a un robot real. Resulta útil como ejemplo del ecosistema de políticas microduck y de cómo se construyen remixes sobre runs públicos, pero no como componente listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Política neuronal de control para robot (red de locomoción; arquitectura concreta no disponible) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica; observación de 61 dimensiones por paso a 50 Hz |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no aplica (modelo de robótica, sin capacidades lingüísticas) |
| Licencia | no disponible |
| Formato de pesos | ONNX (`policy.onnx`) y `manifest.json` con esquema 2 del manifiesto de políticas de microduck |

## Arquitectura y entrenamiento

La ficha técnica del autor no describe la arquitectura interna. Se sabe que la política consume observaciones de 61 dimensiones y produce 14 acciones a 50 Hz, que es la interfaz estándar del microduck sobre ruedas, y que el normalizador de observaciones está incorporado dentro de `policy.onnx`, de modo que la entrada debe ser la observación en bruto.

El entrenamiento se realizó en la rama `denrakeiw-070` (commit `6c0b5d452`) del repositorio `pollen-robotics/microduck_rl`, según el autor exportado desde un checkout con cambios sin confirmar. El proceso combina runs públicos de aprendizaje por refuerzo (semillas 1, 2, 4 y 5 de `jrubiosainz/microduck-roller-d18` y runs relacionados de rumezhak y GinDuck; semilla 3 de `alinalabaz/microduck-roller-tape-v2`) con un ajuste posterior mediante búsqueda de patrones sobre una réplica exacta del evaluador de la Arena. En esa búsqueda, cada acción se acota primero al borde de lo que pueden dar los motores, lo que deja la ejecución idéntica bit a bit, y después se refinan los valores. Las ganancias son inferiores a un tick de 5 ms. Para cualquier otra pose inicial fuera de las cinco semillas, se activa una red de marcha anterior del autor que no fue entrenada con ruedas.

## Capacidades

- Control de locomoción del microduck con ruedas en el simulador Arena, con cinco cintas de acción fijas reconocidas por la pose de inicio.
- Política perpetua: se ejecuta de forma continua hasta que se le indica lo contrario, integrada como gait en un slot de política.
- Ejecución determinista y de bajo coste en formato ONNX, con el normalizador de observaciones incluido.
- Interfaz de 61-D de observación y 14 acciones a 50 Hz compatible con el daemon `robotctl`.
- Sin capacidades de generación de texto, razonamiento, código, visión ni audio.
- Sin soporte de tool calling, agentes ni razonamiento multi-paso.

## Casos de uso

- Evaluación de políticas en simulación Arena: el modelo reproduce el tiempo objetivo en cada una de las cinco semillas oficiales (media 0,883 s), lo que sirve para verificar el pipeline de evaluación de la plataforma.
- Estudio de remixes sobre políticas públicas: permite analizar cómo el ajuste por búsqueda de patrones impacta en el resultado cuando las ganancias son menores que el tick de simulación.
- Pruebas de integración del daemon `robotctl`: el comando `sudo robotctl policy load <slot> DenRakEiw/microduck-quacktum-leap-rollers-v1-0883` sirve para validar la carga de manifiestos y el formato ONNX en un entorno controlado.
- Benchmark de referencia en pipelines de RL: dado que la política es perpetua y consume observaciones en bruto, puede usarse como línea base en experimentos de control con ruedas dentro del repo `microduck_rl`.
- Análisis de transferencia de pose inicial: al cambiar la pose de arranque se activa la red de marcha anterior, lo que permite estudiar el comportamiento fuera de las semillas entrenadas.
- Documentación docente sobre ecosistemas de modelos abiertos de robótica: el artefacto ejemplifica cómo se publica y versiona una política con manifiesto y ONNX.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El único dato de rendimiento publicado por el autor es el tiempo de cada semilla: 0,885 s, 0,875 s, 0,885 s, 0,890 s y 0,880 s, con media de 0,883 s. El autor indica que cada start termina en el mismo tick que su modelo público de origen.

## Requisitos de hardware

- VRAM estimada: no disponible; el tamaño del repositorio es de 0,0 GB y no se publica el número de parámetros.
- GPU recomendadas: no disponibles; una política de este tamaño debería ejecutarse en CPU, pero no se aportan datos.
- Cabe en GPU de consumo: presumiblemente sí por el reducido tamaño, aunque no hay confirmación en la información proporcionada.
- Opciones de despliegue: carga mediante `robotctl policy load` en el daemon de microduck; ejecución ONNX. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; el ciclo de control es de 50 Hz (tick de 5 ms), pero no se publican mediciones.

## Comparativa con modelos similares

| Modelo | Relación | Parámetros | Contexto / interfaz | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| `DenRakEiw/microduck-quacktum-leap-rollers-v1-0883` | Este modelo | no disponible | 61-D obs / 14 acciones a 50 Hz | Media 0,883 s en cinco semillas | no disponible | Hugging Face, 0 descargas |
| `jrubiosainz/microduck-roller-d18` | Modelo base | no disponible | misma interfaz microduck | Referencia del remix | no disponible | Hugging Face |
| `alinalabaz/microduck-roller-tape-v2` | Fuente de la semilla 3 | no disponible | misma interfaz microduck | no disponible | no disponible | Hugging Face |
| Runs de rumezhak y GinDuck | Fuentes de cintas | no disponible | misma interfaz microduck | no disponible | no disponible | Hugging Face |

## Limitaciones y advertencias

- El autor declara explícitamente que el modelo es solo para simulación y no para un robot real.
- Funciona como un conjunto de cinco cintas fijas reconocidas por la pose inicial; fuera de esas poses recurre a una red de marcha antigua no entrenada con ruedas.
- Las mejoras sobre los modelos públicos son inferiores a un tick de 5 ms, por lo que el valor añadido es marginal.
- La semilla 3 usa a propósito el run de 0,885 s para evitar que la Arena lo cuente como copia de roller-d18.
- Es un trabajo en curso, con licencia e idiomas no disponibles y con un aviso del autor de que atenderá objeciones de los autores de los runs originales.
- No se especifican parámetros, requisitos de hardware, sesgos ni tasas de alucinación; al no ser un modelo de lenguaje, estos conceptos no aplican.
- El entrenamiento se exportó desde un checkout con cambios sin confirmar, lo que dificulta la reproducibilidad exacta.
- Sin descargas ni likes registrados en el momento de la consulta y con fecha de creación y actualización el 2026-12-24, lo que indica un artefacto recién publicado y sin validación externa.

## Enlaces

- Hugging Face: https://huggingface.co/DenRakEiw/microduck-quacktum-leap-rollers-v1-0883
- Modelo base: https://huggingface.co/jrubiosainz/microduck-roller-d18
- Fuente de la semilla 3: https://huggingface.co/alinalabaz/microduck-roller-tape-v2
- Repositorio microduck: https://github.com/pollen-robotics/microduck
- Repositorio de RL: `pollen-robotics/microduck_rl` (rama `denrakeiw-070`, commit `6c0b5d452`)
- Documentación del manifiesto: `docs/policy-manifest.md` en el repositorio del daemon
