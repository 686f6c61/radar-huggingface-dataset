# graziul/tokamark-starter

## Resumen

TokaMark Starter es un repositorio plantilla publicado por el usuario `graziul` en Hugging Face, no un modelo de lenguaje entrenado. Su funcion es servir como punto de partida para participar en la Unofficial TokaMark Leaderboard, una clasificacion no oficial de modelos aplicados al benchmark TokaMark de fisica de plasmas en tokamaks. El repositorio incluye un esqueleto de inferencia (`entrypoint.py`) con la funcion `predict(task, batch)`, scripts de comprobacion local y un contrato de sumision documentado.

El benchmark subyacente, TokaMark (Rousseau et al., 2026), evalua 14 tareas sobre 11.573 disparos de plasma del tokamak MAST. Las tareas cubren prediccion de escalares de equilibrio, contorno del plasma (LCFS), mapa de flujo magnetico 2D, espectrogramas STFT y otros objetivos fisicos. El starter permite prototipar rapidamente en CPU con tareas ligeras y escalar a tareas con ventanas de varios megabytes.

Es relevante ahora porque facilita la participacion reproducible en un benchmark cientifico abierto de fusion, con verificacion de hashes SHA-256, evaluacion en unidades fisicas crudas y evidencia publica en un Space de Hugging Face. No contiene pesos de modelo ni datos de entrenamiento propios.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No aplica (repositorio plantilla, no es un modelo neuronal) |
| Parametros totales | No disponible |
| Parametros activos | No aplica |
| Longitud de contexto | No disponible (ventanas causales por tarea; hasta prefijos de 150 ms y ventanas de 687k-694k floats en el grupo 4) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | No disponible (el repositorio no incluye pesos; el campo `assets` de `submission.json` admite hashes SHA-256 de pesos) |

## Arquitectura y entrenamiento

El repositorio no define una arquitectura de red neuronal. Proporciona un contrato de inferencia con la firma `predict(task: str, batch: dict) -> dict[str, np.ndarray]` y describe dos formatos de entrada: Format 1 (tensores apilados de forma `(n, *channels, T)`) para tareas markovianas de longitud fija y Format 2 (almacenamiento compacto por tramos) para tareas no markovianas de prefijo creciente, donde cada clave puede llegar apilada o como lista de arrays de longitud variable `T_i`. Las entradas incluyen senales de sensores y arrays de actuadores en unidades fisicas crudas (`use_std_scaling=False`), con un corte causal comun `t_0` en todas las 14 tareas.

Para entrenar un modelo real, la documentacion remite al repositorio upstream UKAEA-IBM-STFC-Fusion-FMs/tokamark con `local_flag=False` y `use_std_scaling=False`, de modo que se transmitan solo las senales y disparos del split aleatorio de la tarea desde S3 publico de FAIR-MAST, sin descargar los 565 GB completos. Se advierte de que el grader evalua en unidades fisicas crudas, por lo que cualquier normalizacion interna debe revertirse antes de devolver predicciones.

## Capacidades

- Punto de partida para implementar predicciones en 14 tareas del benchmark TokaMark sobre disparos de MAST.
- Soporte de dos formatos de entrada: tensores apilados y listas de arrays de longitud variable por ventana.
- Manejo de entradas multitasa (4-50 kHz) con ventanas causales y spans de actuadores que cruzan `t_0` hacia la ventana de pronostico.
- Generacion de salidas con formas dictadas por `batch["output_spec"]` por tarea y ventana.
- Comprobacion local sin descarga de datos (`check_local.py`, ejecucion en menos de 2 s) y modo estricto (`--strict`) para validar la sumision.
- Declaracion de tareas y hashes SHA-256 de pesos en `submission.json` y envio mediante el Space `graziul/tokamark-submit`.
- No incluye capacidades de generacion de texto, razonamiento, codigo, vision, audio, tool calling o agentes.

## Casos de uso

- Prototipado rapido en CPU de tareas ligeras: empezar por `task_3-1` (0,96 KB/ventana de sensores, 240 floats) o `task_1-1`/`task_1-2` (22,1 KB/ventana, 5.515 floats) para validar el contrato antes de abordar tareas pesadas.
- Participacion en la clasificacion no oficial TokaMark: duplicar el repositorio, implementar `predict` y enviar la declaracion con el SHA de commit de 40 caracteres al Space de sumision.
- Evaluacion reproducible de modelos de prediccion de equilibrio: usar `task_1-1` para predecir 15 escalares de forma, posicion y estabilidad del plasma en ventanas de 4-50 kHz.
- Segmentacion del contorno del plasma: usar `task_1-2` para predecir la frontera LCFS (2 salidas) a partir de senales de sensores y actuadores.
- Reconstruccion del flujo magnetico 2D: usar `task_1-3` para estimar el mapa de flujo psi de 65 x 65 a partir de diagnostico magnetico.
- Analisis de espectrogramas: usar las sondas STFT de `task_4-1` a `task_4-5`, con entradas de forma `(3, 256, T_i)`, para tareas no markovianas de prefijo creciente.
- Verificacion de integridad de envios: incluir hashes SHA-256 de los archivos de pesos en `assets` de `submission.json` y ejecutar `check_local.py --strict` antes de publicar.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El repositorio no contiene un modelo entrenado ni metricas propias; la documentacion cita las tareas y lineas base de Rousseau et al. (2026, arXiv:2602.10132) y Boschi et al. (2026, arXiv:2602.15084) como referencia externa.

## Requisitos de hardware

- VRAM: no disponible, al no incluir el repositorio pesos de modelo.
- Huella de CPU por ventana (float32, 4 B/float): `task_3-1` 0,96 KB (240 floats de sensores; 4,48 KB con actuadores), `task_1-1` y `task_1-2` 22,1 KB (5.515 floats, sin actuadores), grupo 4 entre 2,75 y 2,78 MB por ventana con prefijo minimo de 150 ms (687k-694k floats). La variacion entre tareas es de aproximadamente 2.800x.
- Prueba local: `check_local.py` se ejecuta en menos de 2 s en un entorno de 8 vCPU.
- GPU recomendadas: no disponibles; el flujo documentado se centra en prototipado en CPU.
- Opciones de despliegue: no aplica (no es un modelo desplegable); la sumision se realiza mediante commit en Hugging Face y el Space de sumision.
- Latencia y throughput: no disponibles para inferencia de modelos; solo se documenta el tiempo de la prueba local.

## Comparativa con modelos similares

No disponible. No se han identificado en la informacion proporcionada modelos comparables de la misma categoria (repositorios plantilla para benchmarks de fusion). Como referencia del ecosistema, el repositorio upstream UKAEA-IBM-STFC-Fusion-FMs/tokamark implementa el benchmark y la carga de datos sobre FAIR-MAST, pero no es un modelo de inferencia equivalente.

## Limitaciones y advertencias

- El repositorio no es un modelo entrenado: no contiene pesos, no realiza inferencia util sin implementar `predict` y no tiene metricas propias.
- La clasificacion es no oficial y mantenida de forma independiente por `graziul`; no esta afiliada ni respaldada por los autores de TokaMark (UKAEA, IBM, STFC).
- El grader evalua en unidades fisicas crudas (`use_std_scaling=False`), mientras que el repositorio upstream usa por defecto `use_std_scaling=True`; cualquier normalizacion debe revertirse dentro de `predict`.
- Las tareas del grupo 4 tienen entradas de varios megabytes por ventana y ventanas de longitud variable; un mismo lote en Format 2 puede mezclar claves apiladas y listas, por lo que hay que procesar cada clave de forma independiente.
- El entrenamiento con datos reales requiere acceso a S3 publico de FAIR-MAST; la descarga masiva completa asciende a 565 GB y no es necesaria si se usa transmision selectiva.
- La licencia MIT cubre el codigo del starter; las condiciones de uso de los datos de MAST y de las tareas del benchmark deben consultarse en sus fuentes originales.
- No se dispone de informacion sobre sesgos, alucinacion o cobertura idiomatica, al no tratarse de un modelo de lenguaje.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/graziul/tokamark-starter
- Leaderboard no oficial: https://tokamark-board.graziul.io
- Space de sumision: https://huggingface.co/spaces/graziul/tokamark-submit
- Evidencia publica: https://huggingface.co/spaces/graziul/tokamark-board/tree/main/evidence
- Repositorio upstream TokaMark: https://github.com/UKAEA-IBM-STFC-Fusion-FMs/tokamark
- Paper TokaMark (Rousseau et al., 2026): https://arxiv.org/abs/2602.10132
- Paper Boschi et al., 2026: https://arxiv.org/abs/2602.15084
