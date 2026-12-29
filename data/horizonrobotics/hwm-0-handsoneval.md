# HorizonRobotics/HWM-0-HandsOnEval

## Resumen
HWM-0-HandsOnEval es un paquete de registros de evaluación del modelo HWM-0 HandsOn, publicado por HorizonRobotics en Hugging Face. No es un modelo entrenado en sentido estricto: se trata de un archivo de evidencias con los resultados de ejecutar el checkpoint HWM-0 HandsOn sobre el evaluador multi-tarea HandsOn v1.0, desarrollado por TsinghuaC3I.

El paquete contiene 32 shards en formato tar.zst con 6.063 intentos distribuidos en 6.052 candidatos. El evaluador puntuó 5.800 trials y rechazó 252 resets antes de la ejecución de la política. Cada intento incluye manifiestos de suite y candidatos, logs de consola, registros de resultados, trazas de acciones y tres vídeos por cada trial puntuado.

Su relevancia radica en que constituye la evidencia reproducible del rendimiento de HWM-0 HandsOn en robótica: 42,96% de tasa task-macro en Core-50 y 0,75% en Transfer-16, con una tasa global de 32,73%. Los datos permiten verificar los resultados ejecutando el evaluador fijado y el checkpoint público.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible para el paquete de evaluación. El checkpoint HWM-0 HandsOn asociado usa Safetensors con 1.790 tensores BF16 |
| Parametros totales | No disponible |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible. El checkpoint evaluado está en BF16 |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | Los registros se distribuyen en 32 shards `shard-*.tar.zst`; el checkpoint HWM-0 HandsOn asociado está en Safetensors |

## Arquitectura y entrenamiento
La información disponible no describe la arquitectura interna del modelo HWM-0 HandsOn. El paquete documenta únicamente la evaluación: el checkpoint evaluado se serializa en BF16 con 1.790 tensores, y el SHA-256 del archivo PyTorch original (`checkpoint/model.pt`) es `566840050bce19b4bf7c6249bb470f8812e2dac75a6a238e0ca50dfee91fc2d0`. La exportación a Safetensors reproduce el SHA-256 `c2530156221d8e653506c70b90093ab990cf6b85dbaa88175a2bbd7be4e41178`.

En cuanto al entrenamiento, no se aportan datos sobre tokens, composición del dataset ni técnicas de alineación (RLHF/DPO). La evaluación se realizó con una transformación de cámara fija derivada del entrenamiento, aplicada idéntica en todas las tareas, y con reinicio del flujo de semillas del sampler en cada conexión: semilla `41701 + i` para la petición `i`, empezando en cero. Para reproducir este flujo en el adaptador público es necesario aplicar el parche `historical-sampling.patch` sobre el commit `d0739f1fdc507442478c8bf772707b29ddfbc414` de HWM.

## Capacidades
- El paquete permite reproducir y verificar los resultados de HWM-0 HandsOn en el evaluador HandsOn v1.0.
- Incluye registros completos de cada intento, con reintentos, para auditoría experimental.
- Proporciona manifiestos de suite y candidatos, logs de consola, registros de resultados y trazas de acciones.
- Incluye tres vídeos por cada trial puntuado como evidencia visual.
- Los registros de resultados de candidatos son idénticos byte a byte a la salida del evaluador.
- Permite reconstruir el flujo de muestreo original mediante el parche de muestreo histórico.
- No se documentan capacidades del modelo (texto, visión, audio, tool calling, agentes) en la información disponible.

## Casos de uso
- Auditoría de resultados de robótica: verificar con `sha256sum --check SHA256SUMS` la integridad de los 32 shards y reproducir la tabla de tasas de éxito del evaluador HandsOn.
- Reproducción de experimentos: ejecutar `python -m handson.evaluation.suite summarize runs/shard-{0..31} --out summary` con el evaluador fijado al commit `1ba76dd1` para regenerar el resumen.
- Análisis de fallos en tareas de manipulación: revisar las trazas de acciones y los vídeos por trial para identificar patrones de error en Core-50 y Transfer-16.
- Estudio de generalización: comparar el 42,96% de Core-50 con el 0,75% de Transfer-16 para caracterizar la brecha de transferencia del modelo.
- Investigación sobre evaluación robótica reproducible: usar los manifiestos y registros byte-idénticos como referencia para validar nuevas implementaciones del evaluador.
- Reentrenamiento o ajuste con datos de evaluación: emplear los registros de intentos y reintentos como fuente para análisis de robustez y selección de candidatos.

## Benchmarks y rendimiento

| Suite | Exitos | Tasa task-macro | IC 95% |
|---|---:|---:|---:|
| Core-50 | 2.148 / 5.000 | 42,96% | 41,90%–44,02% |
| Transfer-16 | 6 / 800 | 0,75% | 0,16%–1,34% |
| Overall | 2.154 / 5.800 | 32,73% | 31,91%–33,54% |

Además, el evaluador puntuó 5.800 trials y rechazó 252 resets antes de la ejecución de la política. No se han publicado otros resultados de benchmarks en la información disponible.

## Requisitos de hardware
- El paquete de evaluación ocupa 57,9 GB en disco y requiere herramientas `zstd`, `tar` y el evaluador HandsOn fijado al commit `1ba76dd1`.
- El checkpoint HWM-0 HandsOn asociado contiene 1.790 tensores en BF16; su tamaño de memoria y VRAM no están documentados en la información disponible.
- No se especifican GPU recomendadas (A100, H100, RTX 4090 u otras) en la información disponible.
- No se indica si el modelo cabe en GPU de consumo en la información disponible.
- Opciones de despliegue documentadas: flujo de inferencia del repositorio HWM (`examples/benchmarks/handson`) y evaluador HandsOn multi-tarea. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- No se publican latencias ni throughput estimados en la información disponible.

## Comparativa con modelos similares
No disponible. La información proporcionada no incluye modelos comparables en la misma categoría de evaluación robótica.

## Limitaciones y advertencias
- HWM-0-HandsOnEval no es un modelo: es un paquete de registros de evaluación; no debe esperarse inferencia directa a partir de él.
- La brecha entre Core-50 (42,96%) y Transfer-16 (0,75%) indica una generalización limitada a tareas de transferencia.
- 252 resets fueron rechazados antes de la ejecución de la política, lo que reduce el conjunto de trials efectivamente puntuados.
- La licencia no está disponible; el uso comercial queda sin garantía explícita.
- Los idiomas soportados no están documentados.
- Los dumps de peticiones y cachés de escena se omiten, según lo permitido por la guía de envío de HandsOn, por lo que la reproducibilidad exacta depende de aplicar el parche de muestreo histórico.
- Los datos se han de verificar con SHA-256; sin la comprobación de `SHA256SUMS`, la integridad de los shards no está garantizada.
- No se documentan sesgos, riesgos de alucinación ni restricciones de producción específicas.

## Enlaces
- Repositorio en Hugging Face: https://huggingface.co/HorizonRobotics/HWM-0-HandsOnEval
- Checkpoint HWM-0 HandsOn: https://huggingface.co/HorizonRobotics/HWM-0-HandsOn/tree/5733906b74b2c46a28b12913b7d7f812b8d8289b
- Evaluador HandsOn (commit 1ba76dd1): https://github.com/TsinghuaC3I/HandsOn/tree/1ba76dd1a4a2f6d1da5dadd276bd398caf9864d7
- Guía de envío de HandsOn: https://github.com/TsinghuaC3I/HandsOn/blob/main/leaderboard/README.md
- Guía de inferencia HWM HandsOn: https://github.com/HorizonRobotics/HWM/tree/d0739f1fdc507442478c8bf772707b29ddfbc414/examples/benchmarks/handson
