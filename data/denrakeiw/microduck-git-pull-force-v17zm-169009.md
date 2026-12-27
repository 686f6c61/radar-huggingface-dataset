# DenRakEiw/microduck-git-pull-force-v17zm-169009

## Resumen

microduck-git-pull-force-v17zm-169009 es una política de control para el robot bípedo de bajo coste microduck (Pollen Robotics), empaquetada en un único archivo ONNX junto con su manifiesto de política. El modelo lo publica el usuario DenRakEiw y deriva por ajuste fino (finetune) de `jrubiosainz/microduck-tug-r187-35f36e4a`, dentro de una cadena colaborativa de iteraciones entre varios autores (alinalabaz, jrubiosainz, DenRakEiw y GinDuck) sobre el mismo entorno de simulación de "tug of war".

El objetivo declarado es ejecutar una marcha perpetua que alimente una ranura de política del demonio `robotctl`, con observaciones de 61 dimensiones y 14 acciones a 50 Hz. El archivo contiene dos partes: una red de "cup" entrenada por self-play para disputar los combates de copa y cinco cintas de acción fijas para los combates de rating, reconstruidas a partir de búsquedas locales sobre políticas previas.

Es relevante como ejemplo de entrenamiento por refuerzo (RL) aplicado a robótica de bajo coste y de un ecosistema de políticas encadenadas por fusión y búsqueda local, donde cada versión registra su linaje de forma explícita. El autor advierte que es solo de simulación y no está pensado para un robot real.

## Especificaciones tecnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | No disponible (política de RL exportada a ONNX; espacio de observación de 61 dimensiones y de acción de 14 dimensiones a 50 Hz) |
| Parámetros totales | No disponible |
| Parámetros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible (política de control continuo; no aplica contexto de texto) |
| Tipos de cuantización | No disponible (exportación ONNX; no se documenta cuantización) |
| Idiomas soportados | No disponible (no es un modelo de lenguaje) |
| Licencia | No disponible |
| Formato de pesos | ONNX (`policy.onnx`) + `manifest.json` (esquema 2 del manifiesto de políticas de microduck) |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura de la red neuronal (capas, número de parámetros ni tipo de módulo). Se describe como una política "perpetua" que corre de forma continua sobre el microduck, con observaciones crudas normalizadas mediante un normalizador incluido en el propio `policy.onnx`. El control se ejecuta a 50 Hz con 61 entradas de observación y 14 salidas de acción.

El entrenamiento sigue un pipeline propio de RL: el repositorio `pollen-robotics/microduck_rl`, rama `denrakeiw-070`, commit `6c0b5d452`, con la nota de que el export se realizó desde un checkout con cambios sin confirmar. La red de copa se entrenó por self-play y se promedió a partir de checkpoints propios. Las cinco cintas de rating son acciones fijas obtenidas alternando búsquedas de jrubiosainz, alinalabaz y el autor, con mejoras locales muy pequeñas sobre versiones anteriores (por ejemplo, 169.07082 cm, 169.07068 cm, 169.07048 cm, 169.46935 cm y 168.55801 cm para distintos seeds). No se documenta composición del dataset, número de tokens (no aplica), RLHF ni DPO.

## Capacidades

- Control de locomoción continua a 50 Hz para el robot bípedo microduck con 61 observaciones y 14 acciones.
- Ejecución de una política perpetua de marcha ("tug of war") cargada en una ranura de política.
- Disputa de combates de copa mediante una red de "cup" entrenada por self-play y promediada.
- Suministro de cinco cintas de acción fijas para los combates de rating (seeds 1 a 5).
- Normalización de observaciones integrada en el ONNX, por lo que acepta observaciones en bruto.
- Compatibilidad con el demonio `robotctl` mediante `robotctl policy load <slot> ...`.
- No incluye generation de texto, visión, audio, tool calling, agentes ni capacidades multilingües.

## Casos de uso

- Simulación de investigación en RL para microduck: cargar la política en el entorno simulado y reproducir los combates de rating con las cintas fijas para evaluar progresión frente a versiones previas.
- Benchmark interno de políticas: usar las cinco cintas de rating como referencia reproducible y comparar nuevas versiones frente a las distancias registradas (169.06943 cm, 169.07048 cm, etc.).
- Reproducción de linaje de políticas: rastrear qué fuentes (jrubiosainz, alinalabaz, GinDuck) contribuyeron a cada versión, útil para estudiar la evolución de búsquedas locales colaborativas.
- Desarrollo de pipelines de RL con self-play en robótica de bajo coste: usar `pollen-robotics/microduck_rl` (rama `denrakeiw-070`) como base para entrenar nuevas marchas.
- Integración en el demonio `robotctl` en un entorno de banco de pruebas (simulación): probar la carga de políticas y el esquema 2 del manifiesto.
- Educación y demos en simulación: emplear la política como ejemplo de exportación ONNX autocontenida (normalizador incluido) para enseñar despliegue de políticas de RL.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible. El tamaño del repositorio es 0.0 GB y no se documenta el número de parámetros de la red; al ser una política de control de observación de 61 dimensiones y acción de 14, se espera un consumo mínimo, pero no se cuantifica.
- GPU recomendadas: no disponible. No se especifica hardware de entrenamiento ni de inferencia.
- Cabe en GPU de consumo: no confirmado, aunque por la naturaleza de la política y el tamaño cero del repo es probable; no disponible de forma explícita.
- Opciones de despliegue: `robotctl policy load <slot> DenRakEiw/microduck-git-pull-force-v17zm-169009`; ejecución vía ONNX (`policy.onnx`) y manifiesto `manifest.json` (esquema 2). No se documenta vLLM, llama.cpp, Ollama ni TGI (no aplican a una política de robótica).
- Latencia y throughput estimados: no disponibles. El único dato de frecuencia es la operación del control a 50 Hz.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DenRakEiw/microduck-git-pull-force-v17zm-169009 | no disponible | no aplica | no disponible (cintas de rating: 169.07082, 169.46935, 168.55801, 169.12693, 168.82381 cm) | no disponible | ONNX + manifest, repo 0.0 GB |
| jrubiosainz/microduck-tug-r187-35f36e4a | no disponible | no aplica | no disponible | no disponible | Hugging Face |
| alinalabaz/microduck-tug-rating-v55 | no disponible | no aplica | no disponible | no disponible | Hugging Face |
| DenRakEiw/microduck-git-pull-force-v17zk-169009 | no disponible | no aplica | no disponible | no disponible | Hugging Face |

## Limitaciones y advertencias

- El autor indica explícitamente: "Simulation only, not for a real robot". No debe desplegarse en hardware físico.
- Licencia no disponible: no se especifican términos de uso ni restricciones comerciales; riesgo legal para producción.
- Idiomas no disponibles (no aplica, es una política de control).
- El archivo incluye una red de copa (self-play) y cinco cintas de acción fijas (rating), con linaje complejo de múltiples autores; la reproducibilidad exacta puede depender de checkpoints y búsquedas locales no versionados.
- El export se realizó desde un checkout con cambios sin confirmar en la rama `denrakeiw-070` (commit `6c0b5d452`).
- Las cintas de rating se basan en políticas previas de alinalabaz, jrubiosainz y GinDuck; el autor pide que se abra una discussion si algún autor objeta.
- No hay benchmarks, métricas de éxito ni evaluación de robustez publicada.
- Riesgo de alucinación no aplica (no es un modelo de lenguaje), pero sí hay incertidumbre sobre la validez de las distancias de rating sin independencia entre autores.

## Enlaces

- Hugging Face: https://huggingface.co/DenRakEiw/microduck-git-pull-force-v17zm-169009
- Modelo base: https://huggingface.co/jrubiosainz/microduck-tug-r187-35f36e4a
- Repositorio del robot microduck: https://github.com/pollen-robotics/microduck
- Repositorio de RL (rama `denrakeiw-070`, commit `6c0b5d452`): `pollen-robotics/microduck_rl` (no se proporciona URL directa)
- Referencia de esquema de manifiesto: `docs/policy-manifest.md` en el repositorio del demonio (no se proporciona URL directa)
