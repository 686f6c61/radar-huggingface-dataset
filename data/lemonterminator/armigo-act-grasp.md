# LemonTerminator/armigo-act-grasp

## Resumen

Armigo ACT grasp policy (r1) es una política de robótica basada en Action Chunking Transformer (ACT) desarrollada por LemonTerminator. Su tarea es específica: agarrar y levantar un ladrillo de juguete con un brazo robótico simulado SO-101 dentro de un entorno de simulación. El modelo se entrenó mediante imitación de un profesor programado (scripted teacher) y después se ajustó con GRPO (Group Relative Policy Optimization) en simulación.

Con 51.994.294 parámetros (aproximadamente 52 M) y pesos completos publicados en formato safetensors, el modelo no emplea LoRA ni adaptadores: se distribuyen los pesos íntegros. La entrada combina RGB superior (416 × 512), profundidad codificada superior (416 × 512), RGB de muñeca (480 × 640), un vector de estado de 38 valores y un prior de agarre. La salida son chunks de 100 objetivos articulares de seis valores a 30 Hz, más una predicción de fin de segmento.

Su relevancia radica en que demuestra un flujo completo de entrenamiento por imitación más refinamiento con RL en simulación para una tarea de manipulación concreta, con resultados medidos en tres motores físicos (MuJoCo, Isaac con contacto blando e Isaac con contacto rígido) y comparación frente a la política programada de referencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Action Chunking Transformer (ACT) |
| Parametros totales | 51.994.294 (aproximadamente 52 M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (no es un modelo de lenguaje; procesa observaciones por paso) |
| Tipos de cuantizacion | No disponible (pesos completos en safetensors) |
| Idiomas soportados | No disponible (modelo de robótica, sin capacidades lingüísticas) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (model.safetensors, normalizer.safetensors) |

## Arquitectura y entrenamiento

El modelo es un Action Chunking Transformer (ACT), una arquitectura de transformer orientada a imitación en robótica que predice bloques de acciones futuras (chunks) en lugar de una sola acción por paso. En este caso, cada chunk contiene 100 objetivos articulares de seis valores a 30 Hz, junto con una predicción de fin de segmento. La entrada es multimodal: dos cámaras RGB (superior y de muñeca), un mapa de profundidad codificado de la vista superior, un vector de estado de 38 valores y un prior de agarre.

El entrenamiento se realizó en dos fases: primero imitación de un profesor programado (scripted teacher) y después ajuste fino con GRPO en simulación. Los pesos se entrenaron completos, sin LoRA, y se publican íntegros. El repositorio incluye el contrato de entrada y modelo (`vla_config.json`) y los ficheros de normalización de estado y acción (`normalizer.json`, `normalizer.safetensors`). No se especifica en la información disponible el número de tokens, la composición del dataset ni detalles adicionales del proceso de RL.

## Capacidades

- Política de manipulación robótica para agarre y levantamiento de un ladrillo de juguete con un brazo SO-101 simulado.
- Predicción de chunks de acciones: 100 objetivos articulares de seis valores a 30 Hz por inferencia.
- Predicción de fin de segmento para delimitar la duración de la maniobra.
- Procesamiento multimodal de observaciones: RGB superior, profundidad codificada superior, RGB de muñeca, estado de 38 valores y prior de agarre.
- Integración con el wrapper Armigo mediante `digital_twin_armigo.vla.models.load_vla_checkpoint(<folder>)`, no con el cargador estándar de LeRobot.
- No dispone de capacidades de generación de texto, razonamiento, código, matemáticas, visión general, tool calling ni agentes.
- No dispone de capacidades multilingües.

## Casos de uso

- Evaluación de políticas de agarre en simulación: el modelo permite comparar el rendimiento de una política aprendida frente a una política programada en tres motores físicos (MuJoCo, Isaac con contacto blando e Isaac con contacto rígido), usando las métricas de éxito al primer intento sobre 400 layouts sellados por celda.
- Estudio de robustez ante errores en el prior de agarre: los resultados publicados incluyen celdas con offset fijo y con offset cambiante, lo que permite analizar cómo degrada la política cuando la posición de entrada no es exacta.
- Integración en un bucle de clasificación simulado: el modelo sustituye al agarre programado dentro de un pipeline completo de sorting, donde se midió una caída de éxito estricto del 98,0 % al 95,2 % en 800 episodios.
- Línea base para experimentos de imitación más RL: al publicar pesos completos (sin LoRA) y el contrato de entrada, sirve como punto de partida reproducible para probar variantes de ACT o de GRPO en la misma tarea.
- Desarrollo de políticas complementarias: dado que este modelo solo agarra y levanta, puede combinarse con otra política o con el script para la fase de colocación del ladrillo.
- Validación de pipelines de carga personalizados: el checkpoint requiere el wrapper Armigo, por lo que es útil para probar y depurar flujos de carga de checkpoints LeRobot modificados antes de trasladarlos a robots reales.
- Investigación en transferencia sim-a-real: aunque el modelo es solo de simulación, su estructura y métricas sirven como referencia para diseñar experimentos de transferencia a un SO-101 físico.

## Benchmarks y rendimiento

Resultados publicados en la model card: éxito de agarre al primer intento sobre 400 layouts sellados por celda. Las celdas "Offset" añaden un error fijo o cambiante al prior de agarre.

| Motor | Sin offset: ACT / script | Offset fijo: ACT / script | Offset cambiante: ACT / script |
|---|---:|---:|---:|
| MuJoCo | 386 / 394 | 385 / 319 | 384 / 316 |
| Isaac, contacto blando | 378 / 393 | 376 / 361 | 375 / 378 |
| Isaac, contacto rígido | 377 / 387 | 371 / 305 | 373 / 319 |

En el bucle completo de clasificación, sustituir el agarre programado por esta política redujo el éxito estricto del 98,0 % al 95,2 % (800 episodios). Según el autor, el script es mejor cuando su entrada de posición es exacta, mientras que la política resiste mejor en la mayoría de celdas con offset.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. Con aproximadamente 52 M de parámetros en safetensors, el peso en memoria es del orden de 200 MB en precisión completa, aunque no se especifica la precisión de los pesos ni el consumo real de inferencia.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: carga mediante el wrapper Armigo (`digital_twin_armigo.vla.models.load_vla_checkpoint(<folder>)`); no se indica compatibilidad con vLLM, llama.cpp, Ollama ni TGI, que no son aplicables a este tipo de modelo.
- Latencia y throughput estimados: no disponible. La salida se define a 30 Hz (chunks de 100 objetivos articulares), pero no se publican medidas de latencia.

## Comparativa con modelos similares

No se han publicado comparativas con otros modelos en la información disponible. La única referencia de comparación es la política programada (scripted teacher) incluida en los benchmarks anteriores.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Armigo ACT grasp policy (r1) | 51.994.294 | No aplica | Ver tabla de benchmarks | Apache-2.0 | Hugging Face y GitHub |
| Política programada (script) | No aplica | No aplica | Ver tabla de benchmarks | Apache-2.0 (código) | GitHub |

## Limitaciones y advertencias

- Solo simulación: todos los datos de entrenamiento y prueba son renderizados; el bucle completo de clasificación no se ha ejecutado en un robot real.
- Alcance funcional limitado: el modelo solo agarra y levanta; la colocación del ladrillo debe hacerla otra política o el script.
- No se publican los logs por episodio de las pruebas en bucle cerrado.
- No dispone de capacidades de lenguaje, visión general, código ni agentes; no debe evaluarse como modelo de propósito general.
- El checkpoint no funciona con el cargador estándar de LeRobot: requiere el wrapper Armigo, lo que añade una dependencia de código externo.
- El rendimiento depende del prior de agarre: con offset fijo o cambiante, los resultados varían respecto al escenario sin offset.
- No se especifican sesgos, riesgos de alucinación ni limitaciones de idioma porque el modelo no procesa texto.
- Licencia Apache-2.0: permite uso comercial con las obligaciones de atribución y aviso correspondientes.

## Enlaces

- Hugging Face: https://huggingface.co/LemonTerminator/armigo-act-grasp
- Demo y write-up: https://lemonterminator.github.io/Armigo/
- Código (GitHub): https://github.com/Lemonterminator/Armigo/tree/0e48e364e836308510df40f7b3a0f412b4d4a0e3
- Instrucciones para ejecutar las políticas aprendidas: https://github.com/Lemonterminator/Armigo#run-the-learned-policies
