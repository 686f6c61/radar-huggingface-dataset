# DenRakEiw/microduck-git-pull-force-v20-kill-9

## Resumen

`microduck-git-pull-force-v20-kill-9` es una politica de control por redes neuronales para el robot quadrupede de bajo coste microduck (Pollen Robotics), entrenada mediante aprendizaje por refuerzo auto-jugado (self-play) para la tarea de "tug of war" o "git pull --force". El autor, DenRakEiw, la publica como modelo aislado de un agente de control: una red ONNX con normalizador de observaciones integrado que transforma observaciones de 61 dimensiones en 14 acciones a 50 Hz. Se presenta como una entrada de competicion en simulacion, no apta para un robot real.

El modelo pertenece a la libreria `microduck` y se distribuye bajo el pipeline `robotics`, pensado para cargarse en una ranura de politica del daemon `robotctl` del robot. Su valor tecnico principal es que encapsula una politica perpetua y reactiva (sin cintas de acciones predefinidas) entrenada contra oponentes publicados como sparring, incluido `dafrost22/tug-life-v2`, y promediada con la version v18 del propio autor.

La relevancia es acotada: se trata de un experimento comunitario de RL aplicado a robotica de bajo coste, util como referencia metodologica para politicas de control especificas de tarea, pero con informacion muy limitada sobre entrenamiento, metricas y licencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal de politica para control continuo (detalles de capas no disponibles), exportada a ONNX |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (politica reactiva; observacion de 61 dimensiones) |
| Tipos de cuantizacion | no disponible (el artefacto publicado es ONNX) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | ONNX (`policy.onnx`) + `manifest.json` (esquema 2 del manifiesto de politicas de microduck) |

## Arquitectura y entrenamiento

Se describe como una red unica entrenada por self-play y contra oponentes publicados usados como sparring. El autor indica que el modelo final es el promedio al 50 % entre su v18 y una ejecucion corta de entrenamiento adicional que continuo la v18, con `dafrost22/tug-life-v2` como sparring principal. No se copiaron políticas de terceros y no contiene cintas de acciones ("action tapes"): la conducta emerge de la propia red.

La interfaz sigue la del microduck: recibe observaciones en bruto de 61 dimensiones y emite 14 acciones a 50 Hz. El normalizador de observaciones esta incrustado en `policy.onnx`, por lo que no requiere preprocesado externo. El entrenamiento procede del repositorio `pollen-robotics/microduck_rl`, rama `denrakeiw-070`, commit `6c0b5d452`, exportado desde un checkout con cambios sin confirmar. No se aportan detalles sobre numero de episodios, funcion de recompensa, hiperparametros ni datos de simulacion.

## Capacidades

- Generacion de una politica de locomocion/control perpetua para la tarea de tug of war en simulacion.
- Mapeo directo de observaciones del microduck (61 dimensiones) a acciones (14) a 50 Hz.
- Inferencia en formato ONNX, apta para ejecucion en el daemon `robotctl` del robot.
- Comportamiento entrenado por self-play y contra oponentes como sparring, sin cintas de acciones.
- Carga en una ranura de politica mediante `robotctl policy load`.
- No incluye capacidades de texto, codigo, vision, tool calling, agentes ni multilingue.

## Casos de uso

- Evaluacion de competiciones simuladas de tug of war: sirve como contrincante de referencia para comparar nuevas politicas contra un baseline concreto.
- Investigacion en self-play cooperativo/competitivo: permite estudiar como evoluciona una politica que se entrena contra oponentes publicados.
- Prueba de la tuberia de carga de politicas del daemon microduck: validar `robotctl policy load` y el esquema 2 de `manifest.json` en un entorno real o simulado.
- Banchmark de entrenamiento en `microduck_rl`: usar esta configuracion (rama `denrakeiw-070`) como punto de partida reproducible para nuevos experimentos.
- Pruebas de compatibilidad ONNX en robots de bajo coste: verificar que un modelo con normalizador integrado se ejecuta a 50 Hz en el hardware previsto.
- Docencia y demostraciones de RL aplicado a robotica: ejemplo pequeno y autocontenido de politica reactiva para tareas de fuerza y traccion.
- Analisis de robustez frente a oponentes: comparar el rendimiento de la politica contra sparrings como `tug-life-v2`.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible; no se indica numero de parametros. La inferencia de una politica ONNX de acciones/observaciones de baja dimension suele ser muy ligera, pero no hay dato.
- GPU recomendadas: no disponibles; el modelo esta pensado para ejecutarse en el propio robot via daemon `robotctl`, no para un servidor GPU.
- Cabe en GPU consumer: presumiblemente si por el tipo de artefacto, aunque no se ha publicado verificacion.
- Despliegue: `robotctl policy load <slot> DenRakEiw/microduck-git-pull-force-v20-kill-9` sobre el daemon microduck; el artefacto es `policy.onnx` con normalizador integrado. Soporte con vLLM, llama.cpp, Ollama o TGI no aplica (no es un modelo de lenguaje).
- Latencia y throughput: no disponibles; la politica esta disenada para un bucle de control de 50 Hz.

## Comparativa con modelos similares

| Modelo | Tipo | Observaciones / acciones | Licencia | Disponibilidad |
|---|---|---|---|---|
| `DenRakEiw/microduck-git-pull-force-v20-kill-9` | Politica RL ONNX para microduck | 61-D / 14 acciones, 50 Hz | no disponible | Publicado en HF, 0 descargas, 0 likes |
| `dafrost22/tug-life-v2` | Politica sparring mencionada por el autor | no disponible | no disponible | no disponible en la informacion; mencionado como sparring |
| v18 del autor (`git-pull-force-v18`) | Version previa promediada | no disponible | no disponible | no disponible en la informacion |

## Limitaciones y advertencias

- El propio autor indica que es una entrada de simulacion y que no debe usarse en un robot real ("simulation only, not for a real robot").
- La licencia no esta disponible, por lo que no se puede garantizar el uso comercial ni la redistribucion.
- No hay informacion sobre sesgos, idiomas, ni metricas de rendimiento o de robustez.
- El artefacto se exporto desde un checkout con cambios sin confirmar (`6c0b5d452`), lo que reduce la reproducibilidad del entrenamiento.
- El repo reporta un tamano de 0.0 GB y 0 descargas/0 likes, lo que sugiere un artefacto muy ligero y poco validado por la comunidad.
- No contiene cintas de acciones: cualquier comportamiento fuera de la distribucion de entrenamiento dependera de la generalizacion de la red, sin garantias publicadas.
- Politica perpetua (sin condicion de parada): segun el autor, se ejecuta hasta que se le indique lo contrario, lo que exige supervision externa del bucle de control.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/DenRakEiw/microduck-git-pull-force-v20-kill-9
- Repositorio microduck: https://github.com/pollen-robotics/microduck
- Repositorio de entrenamiento RL: `pollen-robotics/microduck_rl` (rama `denrakeiw-070`, commit `6c0b5d452`)
- Esquema del manifiesto de politicas: `docs/policy-manifest.md` en el repositorio del daemon
- Sparring mencionado: `dafrost22/tug-life-v2` (enlace no disponible en la informacion proporcionada)
