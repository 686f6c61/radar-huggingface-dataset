# GinDuck/microduck-gin-roller-r12271100

## Resumen

`microduck-gin-roller-r12271100` es una política de control robótico publicada por el usuario GinDuck bajo el nombre QuackPack Roller r27b, pensada para el robot educativo microduck de Pollen Robotics. No es un modelo de lenguaje: se trata de una política de aprendizaje por refuerzo (reinforcement learning) que controla al robot sobre ruedas (rollers) mediante una observación de 61 dimensiones y 14 acciones a 50 Hz.

El modelo se ha creado recombinando por semillas (seed by seed) ejecuciones públicas de dafrost22 y jrubiosainz, y se distribuye en formato ONNX con un manifiesto que sigue el esquema 2 de microduck. Su relevancia es acotada: es un artefacto experimental sin descargas ni validación externa, y la propia model card advierte de que es solo para simulación.

El repositorio ocupa 0.0 GB según Hugging Face y no declara licencia ni idiomas, por lo que cualquier uso en producción requiere verificar antes los términos y la validez de los pesos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Política de reinforcement learning exportada a ONNX (detalles de red no disponibles) |
| Parametros totales | No disponible |
| Parametros activos | No disponible |
| Longitud de contexto | No aplica (política de control; observación de 61 dimensiones, 14 acciones, 50 Hz) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponibles (no es un modelo de lenguaje) |
| Licencia | No disponible |
| Formato de pesos | ONNX (`policy.onnx`) + `manifest.json` (esquema 2 de microduck) |

## Arquitectura y entrenamiento

La arquitectura exacta de la red no se detalla en la model card: se describe como una "perpetual policy" que recibe una observación de 61 dimensiones y emite 14 acciones a 50 Hz, ejecutándose de forma continua hasta que se detiene. El normalizador de observaciones está embebido dentro de `policy.onnx`, de modo que la entrada debe ser la observación en bruto.

El entrenamiento se realizó con el repositorio `pollen-robotics/microduck_rl`, en la rama `talent-3`, commit `debcfcae0`, exportado desde un checkout con cambios no confirmados. Según la model card, los pesos resultan de recombinar ejecuciones públicas de dafrost22 y jrubiosainz semilla a semilla ("seed by seed"). No se indica número de tokens, pasos de entrenamiento, composición del dataset ni si se aplicó RLHF o DPO (este último no aplica a una política robótica).

## Capacidades

- Control de locomoción del microduck sobre rollers (ruedas) con observación de 61 dimensiones y 14 acciones.
- Ejecución continua ("perpetual"): la política no termina por sí misma hasta que se le indica.
- Integración con el daemon `robotctl` para cargar la política en una ranura (slot).
- Normalización de observaciones incluida en el ONNX.
- Metadatos de despliegue mediante `manifest.json` conforme al esquema 2 del manifiesto de políticas de microduck.
- No aplica: generación de texto, visión, audio, tool calling, razonamiento multi-paso ni capacidades multilingües.

## Casos de uso

- Demostración educativa en el robot microduck: cargar la política en una ranura con `robotctl policy load <slot> GinDuck/microduck-gin-roller-r12271100` para observar una marcha continua sobre rollers durante sesiones de aprendizaje o exhibición.
- Evaluación comparativa de políticas RL en simulación: usar el modelo como candidato adicional frente a las ejecuciones de dafrost22 y jrubiosainz para analizar la diversidad de marchas obtenidas por recombinación de semillas.
- Investigación en locomoción sobre ruedas: servir de punto de partida para estudiar transferencia sim-to-real en un robot de bajo coste con espacio de observación de 61 dimensiones y acciones a 50 Hz.
- Pruebas de integración del stack microduck: validar el cargador de políticas, la ranura de manifiesto (schema 2) y el pipeline ONNX del daemon en entornos de desarrollo.
- Competiciones y seguimiento tipo "Arena race": la model card menciona el seguimiento de carreras y copas con QuackPack en iPhone mediante el enlace a imundo.ch; el modelo podría usarse como participante experimental en dichas pruebas.
- Replicabilidad de entrenamiento: al referenciar `pollen-robotics/microduck_rl` rama `talent-3` commit `debcfcae0`, permite reconstruir el entorno de entrenamiento (aunque el propio autor señala que había cambios sin confirmar).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; al ser una política de control de red pequeña inferida a 50 Hz, se espera un consumo reducido, pero el tamaño del modelo no está publicado.
- GPU recomendadas: no disponibles.
- Cabe en consumer GPU: previsiblemente sí (política ONNX de control), pero no se aportan cifras verificables.
- Opciones de despliegue: ONNX Runtime o el daemon `robotctl` de microduck; no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: no disponibles; el único dato es la frecuencia de control de 50 Hz.

## Comparativa con modelos similares

| Modelo | Tipo | Observación/Acciones | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| GinDuck/microduck-gin-roller-r12271100 | Política RL para microduck sobre rollers | 61-D / 14 a 50 Hz | ONNX + manifest schema 2 | No disponible | Hugging Face, 0 descargas |
| dafrost22 (ejecuciones recombinadas) | Política RL base del microduck | No disponible | No disponible | No disponible | Repositorio público citado en la model card |
| jrubiosainz (ejecuciones recombinadas) | Política RL base del microduck | No disponible | No disponible | No disponible | Repositorio público citado en la model card |

No se dispone de métricas de rendimiento para establecer una comparativa cuantitativa.

## Limitaciones y advertencias

- La model card indica explícitamente "Simulation only": no hay evidencia de validez en hardware real.
- Entrenamiento exportado desde un checkout con cambios no confirmados (commit `debcfcae0` en rama `talent-3`), lo que reduce la reproducibilidad exacta.
- Licencia no declarada: no es posible asumir permisos de uso comercial o redistribución.
- Idiomas no aplicables (no es un modelo de lenguaje).
- Sin descargas ni "likes" al momento de la publicación, por lo que no hay validación de la comunidad.
- El modelo recomibina ejecuciones de terceros; conviene revisar los términos de los repositorios de dafrost22 y jrubiosainz antes de su uso.
- Riesgo de alucinación no aplica; sí aplica riesgo de comportamiento indeseado de control (movimientos inesperados) hasta su validación en banco de pruebas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/GinDuck/microduck-gin-roller-r12271100
- Repositorio microduck: https://github.com/pollen-robotics/microduck
- Repositorio de entrenamiento RL: `pollen-robotics/microduck_rl` (rama `talent-3`, commit `debcfcae0`)
- Aplicación QuackPack (seguimiento en iPhone): https://www.imundo.ch/quackpack/
- Documento de manifiesto de políticas: `docs/policy-manifest.md` en el repositorio del daemon (referenciado en la model card)
