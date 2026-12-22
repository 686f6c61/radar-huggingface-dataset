# BigRatz/p07-looped-vision-transformers

## Resumen

El repositorio `BigRatz/p07-looped-vision-transformers` no contiene un modelo entrenado, sino los artefactos de diagnóstico de la fase 0 del experimento EXP-031, titulado "Recurrent depth on a DINOv3 backbone for COCO detection". El autor, BigRatz, publica los resultados de una prueba de tolerancia a la profundidad recurrente (recirculación de bloques del backbone) sobre un detector DEIMv2 con backbone DINOv3 ViT-S+/16, evaluado en COCO 2017 val2017 (5.000 imágenes) con inferencia en fp32 sobre una RTX Pro 6000 de 96 GB.

El resultado principal es negativo: el detector no tolera la recirculación de los bloques 8-11 de DINOv3 bajo ninguna de las compuertas (gates) probadas. La línea base `R1_baseline` obtuvo 57,81 AP (a 0,01 AP de la referencia publicada de 57,8), mientras que las celdas de tratamiento perdieron entre 16,88 y 52,62 AP. Bajo la regla pre-registrada del PLAN, el veredicto es "collapse" y la compuerta de la fase 1 no se supera, por lo que no se inició el piloto de entrenamiento.

La relevancia de este repositorio es metodológica: documenta un fallo de reproducibilidad en el script de evaluación (comparación de AP fraccional frente a umbrales en puntos de AP, que invierte el veredicto en `summary.json`) y deja trazabilidad completa de la decisión corregida en `phase0_decision.json`. No hay pesos publicados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Detector DEIMv2 con backbone DINOv3 ViT-S+/16 (transformer de visión); se experimenta con profundidad recurrente recirculando los bloques 8-11 |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de visión, no de lenguaje) |
| Tipos de cuantizacion | no disponible; la evaluación se realizó en fp32 |
| Idiomas soportados | no disponible (tarea de detección de objetos, sin componente lingüístico) |
| Licencia | other (licencia DEIMv2 para el checkpoint base; licencia DINOv3 para el backbone) |
| Formato de pesos | no se publican pesos; solo artefactos JSON, Markdown y logs en `exp031/phase0/` |

## Arquitectura y entrenamiento

El experimento parte del checkpoint base `Intellindust/DEIMv2_DINOv3_X_COCO`, un detector DEIMv2 cuyo backbone es un DINOv3 ViT-S+/16. La hipótesis de EXP-031 es evaluar si el detector tolera profundidad recurrente, es decir, recircular los bloques 8-11 del backbone DINOv3 durante la inferencia. No se realizó entrenamiento: la fase 0 es únicamente de inferencia y la fase 1 (piloto de entrenamiento) no llegó a iniciarse porque la compuerta de la fase 0 colapsó.

Los datos de evaluación son COCO 2017 val2017 (5.000 imágenes, anotaciones CC BY 4.0). La instantánea congelada es `snapshot-20261203-105516` (MANIFEST verificado 33/33). La evaluación se ejecutó en una molab RTX Pro 6000 de 96 GB en fp32. Se incluyó un control de mecanismo, `R4_U200_first`, que recoge tras la pasada 0 y es idéntico byte a byte a la línea base, por lo que no constituye evidencia de tolerancia al bucle.

## Capacidades

- Detección de objetos sobre imágenes COCO (clase única de tarea: object detection).
- Evaluación diagnóstica de tolerancia a profundidad recurrente mediante barrido de compuertas.
- Registro de procedencia completo: ajustes de bucle, tiempos y trazas de deriva en `meta/*.meta.json`, más `progress.json`, `eval.log` y `sweep.log`.
- Verificación de integridad de la instantánea mediante MANIFEST.
- No incluye generación de texto, razonamiento, código, matemáticas, visión generativa, tool calling, agentes ni capacidades multilingües.

## Casos de uso

- Reproducción de experimentos de profundidad recurrente en backbones ViT: el repositorio permite replicar el barrido de compuertas sobre DEIMv2/DINOv3 y comprobar el veredicto de colapso con los artefactos publicados.
- Auditoría metodológica de scripts de evaluación: `phase0_eval.py` y `phase0_decision.json` documentan un error de unidades (AP fraccional frente a puntos de AP) que invierte el veredicto, útil como caso de estudio de control de calidad en pipelines de evaluación.
- Diseño de reglas de decisión pre-registradas (PLAN): el repositorio ejemplifica cómo fijar umbrales en puntos de AP y registrar la aplicación corregida de la regla antes de lanzar una fase de entrenamiento.
- Trazabilidad de experimentos de investigación: los ficheros de procedencia (`progress.json`, `eval.log`, `sweep.log`, MANIFEST 33/33) sirven como plantilla para registrar ejecuciones reproducibles en sandboxes de GPU.
- Análisis de deriva en inferencia con bloques recirculados: las trazas de deriva en `meta/*.meta.json` permiten estudiar cómo se degrada la precisión al aplicar bucles sobre bloques concretos del backbone.
- Referencia para decisiones de "go/no-go" en proyectos de investigación: documenta un caso real en el que la compuerta de fase 0 falla y se cancela el piloto de fase 1, evitando coste de entrenamiento.

## Benchmarks y rendimiento

| Modelo / celda | Conjunto | Metrica | Resultado |
|---|---|---|---|
| R1_baseline (referencia publicada) | COCO 2017 val2017 | AP | 57,8 |
| R1_baseline (medido) | COCO 2017 val2017 | AP | 57,81 |
| Celdas de tratamiento (rango) | COCO 2017 val2017 | AP | pérdida de 16,88 a 52,62 AP |
| R4_U200_first (control de mecanismo) | COCO 2017 val2017 | AP | idéntico byte a byte a la línea base |

Veredicto bajo la regla PLAN: collapse; la compuerta de fase 1 no se supera. Advertencia: val2017 fue el conjunto de selección del barrido, por lo que ninguna celda constituye una estimación insesgada de AP.

## Requisitos de hardware

- Evaluación realizada en una molab RTX Pro 6000 de 96 GB en fp32; no se publican requisitos mínimos.
- VRAM estimada para inferencia: no disponible (no se publican pesos ni tamaño del checkpoint).
- GPU recomendadas: no disponible; el único entorno documentado es RTX Pro 6000 de 96 GB.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: no disponible; no hay pesos publicados, solo artefactos de evaluación.
- Latencia y throughput: no disponible (los tiempos por celda están en `meta/*.meta.json`, pero no se reproducen en la información proporcionada).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento COCO val2017 | Licencia | Disponibilidad de pesos |
|---|---|---|---|---|---|
| BigRatz/p07-looped-vision-transformers (EXP-031) | no disponible | no aplica | 57,81 AP en línea base; colapso en tratamiento | other (DEIMv2 + DINOv3) | No se publican pesos; solo artefactos |
| Intellindust/DEIMv2_DINOv3_X_COCO (checkpoint base) | no disponible | no aplica | 57,8 AP de referencia | DEIMv2 | Checkpoint base referenciado |
| DINOv3 ViT-S+/16 (backbone) | no disponible | no aplica | no disponible | DINOv3 | Backbone referenciado |

No se dispone de datos suficientes para comparar con otras alternativas de la misma categoría (detectores con profundidad recurrente) en la información proporcionada.

## Limitaciones y advertencias

- No se publican pesos: el repositorio es un registro diagnóstico, no un modelo desplegable.
- La línea base y las celdas de tratamiento se evaluaron sobre val2017, que fue el conjunto de selección del barrido; ninguna métrica es una estimación insesgada de AP.
- El campo `summary.json["verdict"]` indica "tolerated" por un error de unidades de 100x en `phase0_eval.py`; el veredicto correcto está en `phase0_decision.json` (collapse).
- El control de mecanismo `R4_U200_first` es idéntico byte a byte a la línea base y no debe interpretarse como evidencia de tolerancia al bucle.
- Los arrays de detección (aproximadamente 0,3 GB) permanecen en el scratch del sandbox molab y no se publican.
- No se ejecutó entrenamiento de fase 1; no hay resultados de piloto.
- Licencia "other" con restricciones heredadas de DEIMv2 y DINOv3; deben revisarse antes de cualquier uso comercial.
- No hay información sobre sesgos, alucinación o cobertura lingüística porque el artefacto no es un modelo de lenguaje.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/BigRatz/p07-looped-vision-transformers
- Checkpoint base referenciado: https://huggingface.co/Intellindust/DEIMv2_DINOv3_X_COCO
- Dataset COCO 2017: https://cocodataset.org/
- No se han encontrado en la información proporcionada enlaces a papers, blogs, repositorios de código ni demos adicionales.
