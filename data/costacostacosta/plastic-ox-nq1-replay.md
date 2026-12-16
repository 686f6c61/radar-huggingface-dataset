# CostaCostaCosta/plastic-ox-nq1-replay

## Resumen

`plastic-ox-nq1-replay` es un modelo de aprendizaje por refuerzo (policy) de 1.011.355 parámetros con arquitectura causal recurrente (esquema `gen3-causal-v2-hidden-power`), destilado de la política Nidoqueen v8 10752 mediante repeticiones de combate (replay) de Silph OU. Lo desarrolla el usuario CostaCostaCosta y su propósito es controlar los entrenadores de combates individuales en el ROM hack Pokémon Plastic Ox, ejecutándose de forma nativa en Game Boy Advance.

El modelo no es un LLM generativo: es una política entrenada para tomar decisiones de combate Pokémon de tercera generación (Gen 3 singles), con pesos exportados en INT8 que se integran directamente en la ROM. Su relevancia radica en demostrar que una policy de ~1M de parámetros puede ejecutarse en hardware GBA con un runtime en C mínimo, y en servir como caso de estudio de destilación de políticas de Showdown hacia plataformas con restricciones severas de memoria y cómputo.

El repositorio no contiene modelo de lenguaje, tokenizador ni idiomas soportados; su pipeline en Hugging Face es `reinforcement-learning`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Causal recurrente (esquema `gen3-causal-v2-hidden-power`) |
| Parametros totales | 1.011.355 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (secuencia de observaciones del combate; no se especifica) |
| Tipos de cuantizacion | INT8 (export nativo) y PyTorch checkpoint en precisión original |
| Idiomas soportados | No disponible (no es un modelo de lenguaje) |
| Licencia | other |
| Formato de pesos | PyTorch (`.pt`), INT8 binario (`student-int8.bin`), tensores INT8 alineados (`weights.bin` para la ROM) |

## Arquitectura y entrenamiento

El modelo es una política causal recurrente de 1.011.355 parámetros con esquema `gen3-causal-v2-hidden-power`, diseñada para procesar observaciones del estado de combate Gen 3 y producir acciones de entrenador. Se destiló de la política Nidoqueen v8 10752 usando repeticiones de combates Silph OU como datos de entrenamiento. El forward pass nativo se implementa en `runtime.c`/`runtime.h`/`nonlinear.inc` dentro de Plastic Ox (`plastic_ox/battle/metamon/`), con un script `verify.py` que compara la implementación nativa contra la referencia en Python.

El entrenamiento se apoya en el framework metamon (UT-Austin-RPL) y en Pokémon Showdown como entorno de simulación, con versiones fijadas en `references.lock.json`. El checkpoint principal es `student-0001500.pt`, acompañado de `run.json` (configuración) y `metrics.jsonl` (métricas de entrenamiento). No se especifican en la información disponible el número total de tokens/pasos, la composición exacta del dataset de replay, ni si se aplicaron técnicas de RLHF o DPO (no aplicables a este dominio).

## Capacidades

- Toma de decisiones de combate Pokémon Gen 3 singles (selección de movimiento y cambio).
- Ejecución nativa en Game Boy Advance mediante runtime en C con pesos INT8.
- Exportación a INT8 para despliegue con restricciones de memoria.
- Verificación de equivalencia numérica entre runtime nativo y referencia Python (`verify.py`).
- Integración con Pokémon Showdown para evaluación y entrenamiento adicional.
- No soporta generación de texto, tool calling, agentes, visión, audio ni capacidades multilingües.

## Casos de uso

- Control de entrenadores en el ROM hack Plastic Ox: los pesos se incluyen directamente en la ROM (`rom/weights.bin`) y se ejecutan en el GBA sin infraestructura adicional, lo que permite que los entrenadores no jugables tomen decisiones coherentes de combate.
- Evaluación de políticas en Pokémon Showdown: cargando `checkpoint/student-0001500.pt` con el tooling de `distill/` de gabby-and-ty (revisión `40ee9c4`) se pueden medir tasas de victoria frente a políticas de referencia en OU.
- Destilación adicional: el checkpoint PyTorch sirve como punto de partida para seguir destilando desde políticas más fuertes o con nuevos replays Silph OU.
- Integración en un runtime embebido: `runtime.c`/`runtime.h`/`nonlinear.inc` constituyen una implementación de referencia en C que puede portarse a otras plataformas con presupuesto de memoria muy reducido (del orden de kilobytes para los pesos INT8).
- Validación de exportaciones: `verify.py` permite comprobar que una nueva exportación INT8 mantiene la paridad numérica con el checkpoint original antes de hornearla en la ROM.
- Investigación en aprendizaje por refuerzo con entornos de simulación: el par (metamon + Showdown fijado en `references.lock.json`) ofrece un banco reproducible para experimentos de destilación de políticas en juegos de estrategia por turnos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card menciona un documento `DEPLOYMENT_NQ1_REPLAY_20261212.md` con detalles de evaluación y verificación, pero no se incluyen cifras en el repositorio ni en la información proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: despreciable. Con 1.011.355 parámetros en INT8, los pesos ocupan aproximadamente 1 MB; en el GBA se ejecuta en RAM/ROM del cartucho.
- GPU recomendadas: no requiere GPU; puede ejecutarse en CPU o en el propio GBA. Para entrenamiento adicional con metamon/Showdown se recomienda una GPU consumer (RTX 3060 o superior) por comodidad, aunque el tamaño del modelo permite entrenar en CPU.
- Cabe en cualquier GPU consumer y en hardware embebido (GBA, microcontroladores con >1 MB de almacenamiento).
- Opciones de despliegue: runtime C nativo de Plastic Ox (`plastic_ox/battle/metamon/`), referencia Python, y tooling de `distill/` de gabby-and-ty para Showdown. No aplica vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. En GBA la inferencia se ejecuta por turno de combate, por lo que la latencia percibida es la del turno, no la del forward pass.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| plastic-ox-nq1-replay | 1.011.355 | No disponible | No disponible | other | Hugging Face (0 descargas, 0 likes) |
| Política Nidoqueen v8 10752 (origen de la destilación) | No disponible | No disponible | No disponible | No disponible | Referenciada en la model card, no publicada aquí |
| Otras políticas de metamon (UT-Austin-RPL) | No disponible | No disponible | No disponible | Sujeta a la licencia de metamon | Repositorio metamon |

No se dispone de datos comparativos de rendimiento entre estas alternativas en la información proporcionada.

## Limitaciones y advertencias

- Modelo específico de dominio: solo es válido para combates Pokémon Gen 3 singles; no generaliza a otras tareas.
- Licencia `other`: no se detallan los términos; hay que consultar la licencia del repositorio y las de metamon (UT-Austin-RPL) y Pokémon Showdown, que aplican según la model card.
- Dependencia de versiones fijadas: el tooling de entrenamiento requiere gabby-and-ty en la revisión `40ee9c4` y un checkout de Showdown fijado en `references.lock.json`; cambios de versión pueden romper la reproducibilidad.
- Rutas de entrenamiento en `run.json` apuntan a la máquina original del autor, por lo que no son directamente reutilizables.
- El repositorio tiene 0 descargas y 0 likes y un tamaño de 0.0 GB reportado, lo que sugiere que los artefactos pueden no estar efectivamente alojados o son muy pequeños; conviene verificar la integridad con los SHA-256 publicados (`3b00c0cd...` para el checkpoint y `7d5caef9...` para el export INT8).
- No hay información sobre sesgos, tasas de alucinación (no aplica) ni cobertura de idiomas (no aplica).
- El rendimiento real frente a la política docente (Nidoqueen v8 10752) no se cuantifica en la información disponible.

## Enlaces

- Hugging Face: https://huggingface.co/CostaCostaCosta/plastic-ox-nq1-replay
- Repositorio gabby-and-ty (tooling de destilación, revisión `40ee9c4`): no disponible como URL en la información proporcionada
- Proyecto Plastic Ox (runtime C y ROM): no disponible como URL en la información proporcionada
- metamon (UT-Austin-RPL): no disponible como URL en la información proporcionada
- Pokémon Showdown: no disponible como URL en la información proporcionada
- Documento de evaluación `DEPLOYMENT_NQ1_REPLAY_20261212.md`: referenciado en la model card, no enlazado
