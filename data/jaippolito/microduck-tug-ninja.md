# jaippolito/microduck-tug-ninja

## Resumen

tug-ninja es una política de control motriz entrenada mediante aprendizaje por refuerzo para el robot cuadrúpedo microduck de Pollen Robotics. El modelo no es un modelo de lenguaje ni un transformer generativo: es una política neuronal que mapea observaciones del robot (61 dimensiones) a acciones de control (14 dimensiones) a una frecuencia de 50 Hz, empaquetada en formato ONNX y distribuida con la librería `microduck`.

La política se describe como "perpetua": una vez cargada en una ranura de política del robot, ejecuta una marcha continua ("Push n pull") hasta que se le indique lo contrario. Está pensada para desplegarse directamente sobre el hardware mediante el comando `robotctl policy load`, con la normalización de observaciones integrada dentro del propio fichero `policy.onnx`.

El modelo tiene una relevancia limitada fuera del ecosistema microduck: se trata de un artefacto de investigación en robótica con refuerzo, con 70 descargas y sin métricas publicadas. Su interés reside en ser un ejemplo de política de locomoción lista para ejecutar en un robot de bajo coste, no en capacidades cognitivas o de generación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Política neuronal para control robótico (aprendizaje por refuerzo); topología interna no disponible |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (no es un modelo de lenguaje; observación de 61 dimensiones) |
| Tipos de cuantizacion | no disponible (exportado en ONNX) |
| Idiomas soportados | no aplica (no procesa lenguaje) |
| Licencia | no disponible |
| Formato de pesos | ONNX (`policy.onnx`) y `manifest.json` (esquema 2 del manifiesto de políticas microduck) |
| Dimension de observacion | 61 |
| Dimension de accion | 14 |
| Frecuencia de control | 50 Hz |
| Tamano del repo | 0.0 GB (según Hugging Face; artefacto de muy pequeño tamano) |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna de la red (capas, activaciones, numero de parametros). Se sabe que es una política entrenada con aprendizaje por refuerzo en el repositorio `pollen-robotics/microduck_rl`, rama `dirigo-speed`, commit `a66b846dc`. El autor indica que la exportación se realizó desde un checkout con cambios sin confirmar, lo que implica que el artefacto publicado no es reproducible de forma exacta a partir del commit indicado.

La innovación practica destacable es el empaquetado: la normalización de observaciones esta integrada dentro de `policy.onnx`, de modo que el robot puede alimentar observaciones en bruto sin preprocesado externo. El manifiesto `manifest.json` sigue el esquema 2 documentado en `docs/policy-manifest.md` del repositorio del daemon, lo que permite cargar la política en una ranura mediante `robotctl`. No se especifican numero de tokens, composición del dataset ni uso de RLHF/DPO, ya que no aplican a este tipo de modelo.

## Capacidades

- Locomoción continua del robot microduck mediante una marcha denominada "Push n pull".
- Control reactivo a 50 Hz a partir de observaciones de 61 dimensiones (estado de articulaciones y sensores del robot).
- Ejecución perpetua: la política corre de forma indefinida hasta que se detiene o se sustituye.
- Despliegue directo en hardware mediante `robotctl policy load <slot> jaippolito/microduck-tug-ninja`.
- Inferencia en formato ONNX, apta para runtimes ligeros.
- No soporta tool calling, agentes, razonamiento multi-paso, visión, audio ni capacidades multilingües.

## Casos de uso

- Locomoción de referencia en el robot microduck: cargar la política en una ranura y usar la marcha como comportamiento base para pruebas de hardware y calibración de motores.
- Evaluación de políticas en la Microduck Arena: el autor publica un replay de la ejecución en el escenario "Got a Talent", útil para comparar políticas dentro de la misma arena.
- Base para experimentos de aprendizaje por refuerzo: sirve como punto de partida o linea base al entrenar nuevas marchas en `microduck_rl`.
- Demostraciones educativas de robótica con refuerzo: el modelo ilustra el ciclo completo de entrenamiento, exportación a ONNX y despliegue en un cuadrúpedo de bajo coste.
- Pruebas de integración del daemon `robotctl`: al seguir el esquema 2 del manifiesto, es útil para validar el cargador de políticas y el pipeline de observación/acción.
- Benchmarking de latencia en el robot: con control a 50 Hz, permite medir el rendimiento de inferencia ONNX en el hardware embarcado del microduck.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo incluye un video de replay de la ejecución en la Microduck Arena, sin métricas cuantitativas de recompensa, estabilidad o velocidad de marcha.

## Requisitos de hardware

- VRAM estimada: no disponible; por el tamano del repo (0.0 GB) y la naturaleza de una política de control, el artefacto es muy pequeño y probablemente quepa en CPU.
- GPU recomendadas: no disponibles; no se requiere GPU para inferencia según la información publicada.
- Compatibilidad con GPU de consumo: previsiblemente si, dado el reducido tamano, aunque no se confirma.
- Opciones de despliegue: runtime ONNX sobre el daemon `robotctl` del microduck; también podría ejecutarse con ONNX Runtime en otros entornos, aunque no se documenta.
- Latencia y throughput: control fijado a 50 Hz (periodo de 20 ms por ciclo); no se publican mediciones reales de latencia de inferencia.

## Comparativa con modelos similares

No disponible. No se han identificado en la información proporcionada otras políticas para microduck ni modelos comparables de la misma categoría con datos verificables de parametros, contexto o rendimiento.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no procesa texto, no responde a prompts y no tiene capacidades cognitivas.
- Uso restringido al robot microduck y a su stack (`robotctl`, `microduck_rl`); no es portable a otros robots sin reentrenamiento.
- Licencia no especificada: no hay garantía de uso comercial; conviene contactar con el autor antes de cualquier despliegue productivo.
- Exportado desde un checkout con cambios sin confirmar: la reproducibilidad exacta del entrenamiento no esta garantizada.
- Sin métricas publicadas de robustez, estabilidad o recuperación ante perturbaciones; el comportamiento fuera del entorno de entrenamiento es desconocido.
- Sin información sobre sesgos (no aplica en el sentido habitual) ni sobre alucinación (no genera texto).
- El video de replay es la única evidencia cualitativa del comportamiento; no sustituye a una evaluación cuantitativa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jaippolito/microduck-tug-ninja
- Repositorio del robot microduck: https://github.com/pollen-robotics/microduck
- Repositorio de entrenamiento RL: `pollen-robotics/microduck_rl` (rama `dirigo-speed`, commit `a66b846dc`)
- Replay de la ejecución: https://huggingface.co/jaippolito/microduck-tug-ninja/resolve/main/replay.mp4
- Poster del replay: https://huggingface.co/jaippolito/microduck-tug-ninja/resolve/main/replay-poster.png
