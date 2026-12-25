# DenRakEiw/microduck-quacktum-leap-v1-0809

## Resumen

Microduck-quacktum-leap-v1-0809 es una política de control para el robot bípedo de código abierto microduck (Pollen Robotics), empaquetada como modelo ONNX y publicada por el usuario DenRakEiw. No es un modelo de lenguaje: se trata de un policy network de dimensiones reducidas (61 observaciones de entrada, 14 acciones de salida, frecuencia de control de 50 Hz) entrenado mediante aprendizaje por refuerzo para la tarea de sprint en el simulador Arena.

El modelo es un remix del checkpoint rumezhak/microduck-sprint-composite-v6 y su relevancia es muy acotada: funciona como entrada de competición en el simulador Arena, con un tiempo medio declarado de 0,809 s (0,810; 0,810; 0,810; 0,810; 0,805 s para los seeds 1 a 5). El autor advierte explícitamente de que el modelo es solo para simulación y no debe usarse en un robot real.

Técnicamente, la entrada combina cinco "action tapes" fijas (una por seed oficial) seleccionadas a partir de la pose inicial, refinadas con CMA-ES, recocido simulado y programación lineal secuencial sobre los últimos 20 pasos de cada trayectoria. El repositorio de Hugging Face ocupa 0,0 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Política de aprendizaje por refuerzo (red neuronal de control) para robot bípedo; arquitectura interna no disponible |
| Parametros totales | No disponible |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (no es un modelo de lenguaje) |
| Tipos de cuantizacion | No disponible (pesos exportados en ONNX) |
| Idiomas soportados | No aplica (modelo de robótica, no lingüístico) |
| Licencia | No disponible |
| Formato de pesos | ONNX (policy.onnx) + manifest.json con esquema 2 de manifest de políticas de microduck |
| Espacio de observacion | 61 dimensiones |
| Espacio de accion | 14 acciones |
| Frecuencia de control | 50 Hz |
| Tipo de política | Perpetua (se ejecuta hasta recibir orden de parada) |
| Modelo base | rumezhak/microduck-sprint-composite-v6 (finetune/remix) |
| Librería | microduck |

## Arquitectura y entrenamiento

El modelo es una política de control para el microduck que recibe 61 observaciones en crudo (el normalizador está embebido en policy.onnx) y emite 14 acciones a 50 Hz. La arquitectura interna exacta de la red no se documenta en la información disponible. Funcionalmente, el checkpoint contiene cinco secuencias de acción fijas, una por cada seed oficial, seleccionadas según la pose inicial; desde cualquier otra pose inicial se delega en una red más antigua del mismo autor (songkran-duck_6027) que ejecuta una marcha.

El entrenamiento se basa en el repositorio pollen-robotics/microduck_rl (rama denrakeiw-070, commit 6c0b5d452), exportado desde un checkout con cambios sin confirmar. Las trayectorias parten de runs públicos de jrubiosainz, alinalabaz, GinDuck y rumezhak, y se refinan mediante búsqueda propia sobre una réplica exacta del evaluador de Arena: CMA-ES por etapas para el seed 3 (persiguiendo el run de sprint-composite-v6 de 0,815 s), recocido simulado sobre los últimos pasos y un programa lineal secuencial que ajusta simultáneamente los valores de los últimos 20 pasos manteniendo cada contacto y tope articular dentro de su paso de 5 ms, hasta llegar a 0,810 s. Antes de la búsqueda, las acciones se recortan al límite del motor. El autor indica que el código y las revisiones de la búsqueda se realizaron con agentes de IA.

## Capacidades

- Control locomotor bípedo especializado en la tarea de sprint del simulador Arena de microduck.
- Política perpetua: se ejecuta de forma continua hasta recibir orden de parada, sin horizonte fijo.
- Selección de trayectoria según la pose inicial: cinco tapes fijas (una por seed oficial) más una marcha de respaldo desde poses no reconocidas.
- Interfaz de despliegue estandarizada mediante manifest.json (esquema 2) y policy.onnx con normalizador integrado.
- Carga directa en el robot mediante el comando robotctl policy load.
- Sin capacidades de lenguaje, visión, audio, tool calling ni razonamiento multi-paso: no es un modelo generativo de texto.

## Casos de uso

- Competición en el simulador Arena: carga del modelo en un slot de política y ejecución de la tarea de sprint con un tiempo medio declarado de 0,809 s sobre los cinco seeds oficiales.
- Evaluación de reproducción de resultados de RL: el repositorio permite rastrear la genealogía de cada seed (jrubiosainz, alinalabaz, GinDuck, rumezhak) y comparar el rendimiento frente a los runs base.
- Investigación en optimización de trayectorias: los métodos aplicados (CMA-ES, recocido simulado, programación lineal secuencial con restricciones de contacto y límites articulares) sirven como referencia metodológica para refinar políticas existentes.
- Referencia para pipelines de exportación ONNX: el formato policy.onnx + manifest.json de esquema 2 puede usarse como plantilla para empaquetar nuevas políticas en el ecosistema microduck.
- Estudio de robustez condicionada por pose inicial: la combinación de cinco tapes fijas más una política de respaldo permite analizar el impacto de la detección de pose inicial en el rendimiento.
- Integración en pruebas automatizadas del daemon robotctl: el comando de carga de política puede incluirse en tests de integración del stack de control de microduck (entorno de simulación).

## Benchmarks y rendimiento

| Metrica | Resultado |
|---|---|
| Tiempo seed 1 | 0,810 s |
| Tiempo seed 2 | 0,810 s |
| Tiempo seed 3 | 0,810 s |
| Tiempo seed 4 | 0,810 s |
| Tiempo seed 5 | 0,805 s |
| Tiempo medio | 0,809 s |
| Comparativa interna | Igual al mejor run público en seeds 1, 2, 4 y 5; mejora el seed 3 respecto a sprint-composite-v6 (0,815 s) |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible, ya que el modelo no es de lenguaje.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el tamaño del repositorio es de 0,0 GB y el modelo es un policy network ONNX de dimensiones reducidas (61 entradas, 14 salidas), ejecutable en CPU.
- GPU recomendadas: no disponible; no se requiere GPU para la inferencia.
- Compatibilidad con GPU de consumo: sí, previsiblemente en cualquier CPU o GPU, dado el reducido espacio de entrada/salida, aunque no se documenta oficialmente.
- Opciones de despliegue: runtime propio de microduck mediante robotctl policy load; exportación ONNX ejecutable con ONNX Runtime. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican).
- Latencia y throughput estimados: no disponible; la política opera a 50 Hz de frecuencia de control en el bucle del robot.

## Comparativa con modelos similares

| Modelo | Tipo | Contexto / espacio | Rendimiento declarado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DenRakEiw/microduck-quacktum-leap-v1-0809 | Política RL para microduck (ONNX) | 61 obs / 14 acciones | 0,809 s de media en Arena | No disponible | Hugging Face (0 descargas) |
| rumezhak/microduck-sprint-composite-v6 | Política RL para microduck | No disponible | 0,815 s en seed 3 (según esta model card) | No disponible | Hugging Face |
| GinDuck: gin-sprint-r12190614 | Política RL para microduck | No disponible | Mejor run público en varios seeds (según esta model card) | No disponible | Hugging Face |
| jrubiosainz/microduck-sprint-d18 | Política RL para microduck | No disponible | Mejor run público en varios seeds (según esta model card) | No disponible | Hugging Face |

Los datos de rendimiento de los modelos comparables provienen únicamente de la model card de este checkpoint y no se han verificado de forma independiente.

## Limitaciones y advertencias

- El autor indica explícitamente que el modelo es solo para simulación y no debe usarse en un robot real.
- Licencia no disponible: no consta permiso explícito de uso comercial o redistribución.
- El modelo reconoce cinco poses iniciales concretas; desde cualquier otra pose recurre a una red antigua (songkran-duck_6027) que ejecuta una marcha, no un sprint.
- El run del seed 3 cruza la línea con un margen muy pequeño, lo que reduce la tolerancia a perturbaciones.
- El checkpoint se exportó desde un checkout con cambios sin confirmar en la rama denrakeiw-070, lo que dificulta la reproducibilidad exacta del entrenamiento.
- Es un remix de runs públicos de otros autores con búsqueda propia; el autor solicita que se abra una discusión si algún autor original presenta objeción.
- Sin información sobre sesgos, datos de entrenamiento ni validación fuera del evaluador de Arena.
- Rendimiento declarado no verificado de forma independiente (0 descargas, 0 likes en el momento de la consulta).

## Enlaces

- [Hugging Face: DenRakEiw/microduck-quacktum-leap-v1-0809](https://huggingface.co/DenRakEiw/microduck-quacktum-leap-v1-0809)
- [Repositorio microduck (Pollen Robotics)](https://github.com/pollen-robotics/microduck)
- [Modelo base: rumezhak/microduck-sprint-composite-v6](https://huggingface.co/rumezhak/microduck-sprint-composite-v6)
- Repositorio de entrenamiento: pollen-robotics/microduck_rl (rama denrakeiw-070, commit 6c0b5d452), sin URL directa en la información disponible
- Referencias mencionadas en la model card: jrubiosainz/microduck-sprint-d18, GinDuck (gin-sprint-r12190614), alinalabaz/microduck-sprint-tape-v4, sin URL directa en la información disponible
