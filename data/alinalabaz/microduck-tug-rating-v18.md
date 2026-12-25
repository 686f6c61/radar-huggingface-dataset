# alinalabaz/microduck-tug-rating-v18

## Resumen

`alinalabaz/microduck-tug-rating-v18` es una política de control para robótica simulada publicada en el espacio Microduck Arena, un entorno de competición gestionado por Pollen Robotics. No es un modelo de lenguaje ni un controlador para un robot real: se trata de un único archivo ONNX de 61 observaciones de entrada y 14 acciones de salida, entrenado para la prueba de "Tug of War", en la que dos patos compiten por posición en el marcador.

La ficha describe un "remix" de entradas anteriores: cinco combates de rating se basan en cintas de acciones de entradas de `jrubiosainz` y `DenRakEiw` mejoradas mediante búsqueda local estocástica, mientras que la red subyacente procede de un ajuste por refuerzo (PPO) sobre la política de `rumezhak/microduck-tug-cup7-tug14-search-own`. El autor declara que la red es idéntica, respuesta por respuesta, a la de sus entradas `tug-rating-v17`, `tug-rating-v7` y `tug-rating-v8`.

Su relevancia es acotada: es una entrada de competición con rating de 169,002256 cm, mínimo por encima de otras entradas del mismo autor y de `DenRakEiw`. El repositorio tiene 0 descargas, 0 likes y un tamaño de 0,0 GB, lo que sugiere un artefacto de evaluación más que un modelo reutilizable.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal de 4 capas para control robótico; entrada de 61 observaciones y salida de 14 acciones |
| Parametros totales | No disponible |
| Parametros activos | No disponible |
| Longitud de contexto | No aplica (política de control por pasos, no modelo secuencial) |
| Tipos de cuantizacion | No disponible (formato ONNX) |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | ONNX, con normalizador de observaciones |

## Arquitectura y entrenamiento

La política se distribuye como un único archivo ONNX con 61 entradas de observación y 14 salidas de acción. El comportamiento depende del tipo de combate: en los cinco combates de rating, la política reconoce el inicio a partir de los ángulos articulares de la pose inicial y reproduce una cinta de acciones en lazo abierto, indexada por la acción emitida en el paso anterior. En cualquier otro combate actúa la red afinada desde el primer paso.

El entrenamiento de la red subyacente se hizo con PPO en el entorno oficial `microduck_challenges.tug_of_war`, con una modificación: en lugar del pato de referencia, cada uno de los 4096 combates simulados en paralelo se disputa contra una entrada publicada congelada, redibujada en cada reinicio. Las ponderaciones del muestreo son 3 para `rumezhak/tug-cup7-tug14-search-own`, `jrubiosainz/tug-c7-lastre008-14745683` y `DenRakEiw/songkran-duck-tug14`; 1 para ocho entradas adicionales (`songkran-duck-tug13`, `tug-hc10-aifund`, `tug-p12`, "Tug Norris", `quicksilver-tug-rating-nov18-v2`, `tug-of-war-v2`, `tug-entry-3` y otras); y 0,5 para `greecree/tug-of-war-tug-super-v11` y el pato de referencia. Durante las primeras 40 iteraciones solo aprendió el crítico. La recompensa combina principalmente ganar o perder el combate, los términos de estilo del entorno al 0,3 de su peso y sin penalización por caída. El ajuste movió las cuatro capas con un cambio máximo de 0,015 en cualquier peso y dejó intacto el normalizador de observaciones.

La búsqueda local que generó las cintas de rating parte de la cinta registrada de cada semilla y modifica pocas acciones cerca del final del combate, conservando el cambio si mejora la puntuación en el evaluador de la Arena. Las ganancias declaradas son del orden de 0,00002 a 0,00272 cm.

## Capacidades

- Control robótico simulado en el entorno Tug of War de Microduck Arena: 61 observaciones de entrada y 14 acciones de salida.
- Reconocimiento de la pose inicial para seleccionar y reproducir cintas de acciones en lazo abierto en los cinco combates de rating.
- Ejecución de la política general en el resto de combates, incluidos los de copa, que arrancan con una semilla aleatoria secreta y nunca activan cintas.
- Reproducción determinista de una red afinada con PPO contra un campo de entradas publicadas congeladas.
- No incluye generación de texto, razonamiento, código, matemáticas, visión, audio, tool calling, agentes ni capacidades multilingües.

## Casos de uso

- Evaluación comparativa en Microduck Arena: permite reproducir el comportamiento de `tug-rating-v17` en combates de copa y comparar puntuaciones de rating con otras entradas del mismo autor.
- Investigación de búsqueda local sobre trayectorias: sirve como ejemplo de mejora de cintas abiertas mediante búsqueda estocástica con evaluador externo.
- Estudio de refinamiento con PPO en entornos multiagente: el procedimiento de enfrentar 4096 simulaciones paralelas contra políticas congeladas es replicable en otros entornos de control.
- Reproducción de resultados: al ser una red con pesos idénticos a otras entradas del autor, permite verificar consistencia de evaluación entre versiones.
- Análisis de la influencia del campo de oponentes en el ajuste: la mezcla ponderada de políticas publicadas documenta cómo cambia el comportamiento frente a distintos rivales.
- Docencia sobre evaluación en simulación: el cálculo de los dos decimales de la puntuación y la resolución del marcador (0,000006 cm) ilustran los límites de precisión de los evaluadores.

No hay casos de uso fuera de la simulación: el propio autor advierte de que no es un controlador para un robot real.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

No obstante, la model card recoge las puntuaciones de rating de los cinco combates de semilla:

| Semilla | Puntuación (cm) | Origen de la cinta |
|---|---|---|
| 1 | 169,04801 | `jrubiosainz/microduck-tug-cup7-rocm-2c9884b2`, +0,00272 por búsqueda local |
| 2 | 169,12579 | `jrubiosainz/microduck-tug-cup7-rocm-2c9884b2`, +0,00051 por búsqueda local |
| 3 | 168,81929 | `DenRakEiw/microduck-git-pull-force-rating-v2-169002`, +0,00002 |
| 4 | 169,46362 | `DenRakEiw/microduck-git-pull-force-rating-v2-169002`, +0,00000 |
| 5 | 168,55458 | `DenRakEiw/microduck-git-pull-force-rating-v2-169002`, +0,00000 |

Rating total declarado: 169,002256 cm. Para comparar, el autor indica que su `tug-rating-v17` puntúa 169,001940 y la entrada de `DenRakEiw` 169,002161.

## Requisitos de hardware

- VRAM estimada: no disponible; el repositorio ocupa 0,0 GB y la red es pequeña (cuatro capas en ONNX), por lo que cabe con holgura en cualquier GPU consumer.
- GPU recomendadas: no disponible; al tratarse de una política de control con 61 entradas y 14 salidas, el requisito de cómputo es bajo y el cuello de botella es el evaluador de la Arena, no el modelo.
- GPU consumer: sí, cualquier GPU con soporte ONNX Runtime. El autor menciona entradas base entrenadas con ROCm, pero no especifica hardware mínimo.
- Despliegue: ONNX Runtime o el paquete `microduck`; el repositorio se etiqueta con la librería `microduck` y el espacio Microduck Arena.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Entrada | Relacion con esta | Rating declarado | Red | Licencia |
|---|---|---|---|---|
| `alinalabaz/microduck-tug-rating-v17` | Misma red; cintas de rating anteriores | 169,001940 cm | Red PPO del autor | No disponible |
| `DenRakEiw/microduck-git-pull-force-rating-v2-169002` | Fuente de las cintas de semillas 3, 4 y 5 | 169,002161 cm | Del autor DenRakEiw | No disponible |
| `jrubiosainz/microduck-tug-cup7-rocm-2c9884b2` | Fuente de las cintas de semillas 1 y 2 | 169,04529 cm (semilla 1) | Del autor jrubiosainz | No disponible |
| `rumezhak/microduck-tug-cup7-tug14-search-own` | Punto de partida de la red | No disponible en la información | Del autor rumezhak | No disponible |

Todas ellas son entradas de competición de la misma categoría, con arquitecturas de política de control en ONNX y sin licencia publicada.

## Limitaciones y advertencias

- Solo para simulación: la model card declara explícitamente que no es un controlador para un robot real.
- Licencia no disponible: no puede asumirse uso comercial ni redistribución sin consultar con el autor.
- La red es idéntica a la de `tug-rating-v17`, `tug-rating-v7` y `tug-rating-v8`; en combates de copa no ofrecerá ningún cambio respecto a esas entradas.
- Las mejoras de rating son muy pequeñas (entre 0,00000 y 0,00272 cm), dentro de la resolución del marcador (0,000006 cm) en varios casos.
- Dependencia de cintas externas: parte de los resultados procede de cintas de `jrubiosainz` y `DenRakEiw`, y el comportamiento depende de que el evaluador reconozca la pose inicial.
- La partición de los datos de entrenamiento y evaluación no está documentada; no se especifica variabilidad entre semillas ni comportamiento fuera del campo de oponentes usado en PPO.
- 0 descargas y 0 likes en el momento de la consulta: existencia de escasa validación externa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alinalabaz/microduck-tug-rating-v18
- Space de Microduck Arena: https://huggingface.co/spaces/pollen-robotics/microduck-arena
- Punto de partida de la red: https://huggingface.co/rumezhak/microduck-tug-cup7-tug14-search-own
- Modelos base citados: `jrubiosainz/microduck-tug-cup7-rocm-2c9884b2`, `jrubiosainz/microduck-tug-cup7-rocm-5a2c67fd`, `DenRakEiw/microduck-songkran-duck-tug14`, `DenRakEiw/microduck-git-pull-force-rating-v2-169002`
- Paquete de entorno: `microduck_challenges.tug_of_war` (sin URL directa en la información disponible)
