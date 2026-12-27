# GinDuck/microduck-gin-sprint-r12271400

## Resumen

`GinDuck/microduck-gin-sprint-r12271400` es una política de control robótico perpetua publicada por el usuario GinDuck, empaquetada como `policy.onnx` y pensada para el robot educativo microduck de Pollen Robotics. El modelo recibe observaciones de 61 dimensiones y emite 14 acciones a una frecuencia de control de 50 Hz, lo que lo sitúa como un controlador de locomoción listo para cargarse en una ranura de política del firmware del robot.

La policy se ha obtenido mediante aprendizaje por refuerzo en simulación (entrenamiento "simulation only", sin evidencia de transferencia validada en hardware físico en la información disponible) y se describe como recombinación, semilla a semilla, de ejecuciones públicas del autor jrubiosainz. El repositorio tiene un tamaño reportado de 0.0 GB, cero descargas y cero likes, y la model card asocia el modelo a la página de la competición QuackPack.

Su relevancia actual es limitada pero específica: proporciona un artefacto reproducible, con manifiesto en esquema 2 de microduck y normalizador de observaciones embebido en el ONNX, útil para experimentos de locomoción en robot de bajo coste y para comparar políticas en el circuito de competición QuackPack.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible. Política de aprendizaje por refuerzo exportada a ONNX (microduck) |
| Parametros totales | No disponible |
| Parametros activos | No aplica (no consta que sea MoE) |
| Longitud de contexto | No aplica / no disponible. Ventana de observación de 61 dimensiones por paso, control a 50 Hz |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (no es un modelo de lenguaje) |
| Licencia | No disponible |
| Formato de pesos | ONNX (`policy.onnx`) y `manifest.json` conforme al esquema 2 del manifiesto de políticas microduck |

## Arquitectura y entrenamiento

La model card no describe la topología de red de la política: solo indica el formato de E/S (61 dimensiones de observación de entrada y 14 acciones de salida a 50 Hz) y que el normalizador de observaciones está integrado en `policy.onnx`, de modo que el consumidor debe alimentar observaciones en crudo. No se especifica número de capas, tamaño de capa oculta, tipo de red (MLP, política de actor-crítico, red recurrente) ni número de parámetros.

El entrenamiento se realizó con el repositorio `pollen-robotics/microduck_rl`, rama `talent-3`, commit `debcfcae0`, exportado desde una copia de trabajo con cambios sin confirmar. La model card indica que el modelo procede de la recombinación, semilla a semilla, de ejecuciones públicas de jrubiosainz y que el entrenamiento es exclusivamente en simulación. No se documentan número de pasos, algoritmo de RL, función de recompensa, dominio aleatorizado ni técnicas de sim-a-real.

## Capacidades

- Locomoción perpetua del robot microduck: la política ejecuta una marcha continua hasta recibir orden de parada, cargada en una ranura de política mediante `robotctl`.
- Control en tiempo real a 50 Hz con observación de 61 dimensiones y 14 salidas de acción.
- Inferencia mediante ONNX, con normalizador de observaciones embebido en el propio fichero.
- Compatible con el esquema 2 del manifiesto de políticas del demonio microduck (`docs/policy-manifest.md`).
- No es un modelo de lenguaje: no se documentan capacidades de generación de texto, razonamiento, código, visión, tool calling ni agentes.

## Casos de uso

- Locomoción base en el robot microduck: cargar la política en una ranura con `sudo robotctl policy load <slot> GinDuck/microduck-gin-sprint-r12271400` e integrarla como marcha por defecto del robot en experimentos de laboratorio.
- Investigación en RL para robótica de bajo coste: usar la política como línea base en el repositorio `microduck_rl` (rama `talent-3`) para comparar recompensas, semillas y curvas de entrenamiento frente a nuevas políticas.
- Competiciones QuackPack: emplear la marcha como participante en las carreras y copas del circuito descrito en la model card, donde se compara el rendimiento de políticas públicas.
- Banco de pruebas de simulación a hardware: validar el pipeline de exportación ONNX, el formato de manifiesto y el normalizador embebido antes de trasladar una política a un robot físico.
- Docencia y demostraciones de RL aplicado: ejemplo compacto de política cargable por CLI que permite ilustrar el ciclo entrenamiento en simulación, exportación y despliegue en un robot real.
- Evaluación de reproducibilidad: al derivar de ejecuciones públicas de jrubiosainz, sirve para auditar cómo se combinan semillas y qué variabilidad introduce la recombinación entre políticas en las métricas de marcha.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card no incluye métricas de recompensa, velocidad, estabilidad ni tasas de éxito en hardware físico.

## Requisitos de hardware

- VRAM estimada: no disponible; el tamaño del repositorio se reporta como 0.0 GB, lo que sugiere un fichero ONNX de tamaño muy reducido, pero no hay cifra de parámetros.
- GPU recomendadas: no disponibles. Una política de esta escala (observación de 61 dimensiones, 14 acciones, 50 Hz) es compatible con inferencia en CPU.
- Cabe en GPU de consumo: previsiblemente sí en cualquier GPU de consumo e incluso en CPU, aunque el dato no se confirma en la información disponible.
- Opciones de despliegue: ONNX Runtime y el cliente `robotctl` del demonio microduck (`sudo robotctl policy load <slot> ...`). No se documentan soportes de vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de artefacto.
- Latencia y throughput: no disponibles; el único requisito temporal documentado es la frecuencia de control de 50 Hz (20 ms por paso).

## Comparativa con modelos similares

| Modelo | Tipo | Entrada / salida | Contexto o frecuencia | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| GinDuck/microduck-gin-sprint-r12271400 | Política RL ONNX para microduck | 61 observaciones / 14 acciones | 50 Hz | No disponible | Hugging Face, 0 descargas |
| Políticas públicas de jrubiosainz (base declarada) | Políticas RL para microduck | No disponible | No disponible | No disponible | Públicas según la model card |
| Otras políticas microduck en QuackPack | Políticas RL para microduck | No disponible | No disponible | No disponible | Sin datos concretos en la información disponible |

No se dispone de datos de parámetros, contexto ni rendimiento de los modelos comparables, por lo que la comparativa cuantitativa no está disponible.

## Limitaciones y advertencias

- Entrenamiento exclusivamente en simulación; no hay evidencia en la información disponible de validación sim-a-real ni de rendimiento en un microduck físico.
- Licencia no declarada: no puede asumirse uso comercial ni redistribución sin consultar al autor.
- Idoneidad funcional restringida: es una política concreta de marcha para microduck; no es un modelo genérico ni un modelo de lenguaje.
- Procedencia poco trazable: la exportación se hizo desde una copia de trabajo con cambios sin confirmar (commit `debcfcae0`, rama `talent-3`), lo que dificulta reproducir el entrenamiento exacto.
- Recombinación de semillas de terceros (jrubiosainz) sin documentar el método de mezcla ni la función de recompensa; el comportamiento resultante puede degradarse en escenarios fuera de la distribución de entrenamiento.
- Robustez frente a cargas, superficies, batería o desgaste mecánico del robot físico: no evaluada en la información disponible.
- Metadatos incompletos: sin idiomas, sin licencia, sin tamaños ni número de parámetros declarados, con 0 descargas y 0 likes, lo que impide estimar adopción o mantenimiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/GinDuck/microduck-gin-sprint-r12271400
- Repositorio microduck (robot y fragmento de firmware): https://github.com/pollen-robotics/microduck
- Repositorio de entrenamiento RL: `pollen-robotics/microduck_rl`, rama `talent-3`, commit `debcfcae0`
- Documentación del manifiesto de políticas: `docs/policy-manifest.md` en el repositorio del demonio
- Competición y seguimiento QuackPack: https://www.imundo.ch/quackpack/
