# dardan-robotics/gasvid-stationary-queue

## Resumen

GasVid stationary queue es un sistema de clasificacion de video desarrollado por Dardan Robotics, Inc. para la revision automatizada de grabaciones de una camara estacionaria de imagen optica de gas (OGI) de 320 × 240 pixeles. El modelo analiza ventanas de cinco segundos combinando la vista completa del cuadro, una region de equipo y un especialista de movimiento, con el objetivo de priorizar revisiones humanas (human-in-the-loop) en una cola de casos pendientes. El paquete incluye no solo los pesos, sino tambien una logica de decision operativa implementada en `review_gate.py`, utilidades de verificacion y scripts de entrenamiento y evaluacion.

El problema que resuelve es el de filtrar y priorizar avisos sobre emisiones de gas en una instalacion fija con condiciones conocidas, de modo que un revisor humano no tenga que inspeccionar manualmente todas las ventanas de video. El sistema no mide concentracion de gas, no establece condiciones de seguridad y no autoriza movimiento de robots: su alcance es exclusivamente la generacion de referencias a revision.

Es relevante ahora porque introduce una politica de decision mas estricta (acuerdo de tres puntuaciones) que detecta emisiones antes en el calendario respecto de la politica anterior (+15 s frente a +20 s en la grabacion 1472), reduce falsos positivos en flujo bajo a costa de aumentar las revisiones manuales en un caso (de 40 a 41), y documenta explicitamente su caracter exploratorio. El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y el tamano del repo figura como 0.0 GB, por lo que los artefactos de pesos parecen residir en dependencias externas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Ensemble de tres semillas (vista completa, region de equipo y especialista de movimiento) sobre clasificacion de video; detalles internos no disponibles |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | no aplica como contexto de texto; ventanas temporales de 5 segundos consecutivos |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (tarea de vision, sin texto) |
| Licencia | cc-by-4.0 |
| Formato de pesos | PyTorch (`library_name: pytorch`); archivos concretos no disponibles |
| Entrada | Video 320 × 240, camara estacionaria, 10 fps (solo en controles privados) |
| Tarea (pipeline) | video-classification |
| Taman o del repo | 0.0 GB |

## Arquitectura y entrenamiento

La arquitectura no se detalla en la informacion disponible. La model card describe un sistema compuesto por tres puntuaciones: una puntuacion de cuadro completo (*full score*), una puntuacion de region de equipo (*region score*) y una puntuacion de un especialista de movimiento (*motion specialist*). La rama nueva (especialista de movimiento) se entrena con tres semillas sobre 2.303 clips de entrenamiento procedentes de 12 grabaciones, y seis grabaciones de validacion aportan 1.152 ventanas. Los scripts de entrenamiento y evaluacion incluidos son `decode.py`, `cache_drift.py`, `train_local.py`, `freeze.py`, `replay.py`, `pair_edge.py`, `controls.py` y `transfer.py`. Las caches de caracteristicas de las ramas anteriores (vista completa y local) son externas.

La logica operativa reside en `review_gate.py`. Un aviso conjunto (*joint flag*) requiere puntuacion completa ≥ 0,635 y puntuacion local original ≥ 0,785. Una aprobacion aislada provoca revision por desacuerdo; un fallo de calidad exige inspeccion. Un minimo de 0,102 en las tres puntuaciones solicita revision inmediata. La regla heredada de dos de tres permanece activa cuando las puntuaciones completa y local original alcanzan 0,046 simultaneamente en dos de las tres ultimas ventanas validas. El especialista de movimiento tiene un umbral de clasificador independiente de 0,768 y no puede elevar por si solo un aviso conjunto. El suelo numerico de revision se deriva del percentil 95 por condicion de desarrollo (redondeado al alza) de min(full, max(region, motion)) sobre 144 ventanas de flujo bajo. La seleccion se realizo tras inspeccionar fallos, por lo que la politica final se declara exploratoria.

En validacion, el ensemble seleccionado sobre datos de desarrollo omitio 18 de 6.048 reproducciones de nivel alto y cruzo el umbral en 0 de 864 reproducciones de nivel bajo en seis condiciones, incluyendo copias transformadas. En 3.640 observaciones de cinco segundos sin modificar (13 grabaciones; 3.185 de nivel alto y 455 de nivel bajo; referencia nominal de 5,3 g/h), la politica actual produjo 3.134 avisos conjuntos en nivel alto y 41 revisiones manuales (frente a 40 en la anterior), con 0 avisos conjuntos en nivel bajo y 2 revisiones en nivel bajo.

## Capacidades

- Clasificacion de video de ventanas consecutivas de cinco segundos en camara estacionaria 320 × 240.
- Deteccion y priorizacion de eventos candidatos (posibles emisiones de gas) mediante tres puntuaciones complementarias.
- Generacion de referencias a revision humana con gestion de casos pendientes: `LiveReview` mantiene casos abiertos hasta que un revisor llama a `acknowledge(track, case)`.
- Evaluacion temporal: los resultados se calculan sobre ventanas consecutivas; discontinuidades de camara, coordenadas, calidad o tiempo limpian la evidencia temporal.
- Control de calidad: un fallo de calidad obliga a inspeccion.
- Soporte de reenvio y verificacion offline con solo PyArrow (`verify.py`).
- Marcado (*joint flag*) separado de la alerta de cuadro completo, que se conserva aparte.
- No dispone de generacion de texto, codigo, matematicas, tool calling ni capacidades multilingues.

## Casos de uso

- Revisión priorizada en planta industrial: el sistema ordena las ventanas de cinco segundos de una camara fija y eleva a un revisor humano solo los casos que superan los umbrales de `review_gate.py`, reduciendo la carga de inspeccion manual sobre miles de ventanas diarias.
- Auditoria de grabaciones historicas: `station.py` permite reprocesar un clip con ventanas consecutivas y parametros de centro y conteo, util para revisar expedientes o reclamaciones posteriores sobre una instalacion concreta.
- Investigacion de emisiones tardias: la evaluacion de `pair_edge.py` y las filas de frontera en `audit/paired.parquet` (78 filas con aviso conjunto) permiten estudiar transiciones de nivel justo antes de cambios programados.
- Verificacion de calidad en produccion: `cache_drift.py` y las comprobaciones de calidad integradas detectan derivas entre el momento de entrenamiento y las grabaciones vivas antes de que un aviso llegue al revisor.
- Experimentacion con datos privados: `controls.py` acepta flujos de camara en cuadro de 320 × 240 en gris a 10 fps ubicados en `private_controls`, permitiendo validar la politica con capturas propias.
- Analisis de desplazamiento de camara (*camera shift*): auditar pares de vistas de una misma prueba industrial (13 pares en una prueba de CSU) para cuantificar diferencias de comportamiento entre vistas, aunque el diagnostico no puede descartar una alerta.
- Integracion en sistemas de supervision con humano en el bucle: una instancia dedicada de `LiveReview` por stream almacena el trabajo pendiente por separado tras reinicios, permitiendo escalar entre varios reproductores de video.

## Benchmarks y rendimiento

| Metrica | Resultado reportado |
|---|---|
| Omitidos en nivel alto (valoracion de desarrollo) | 18 de 6.048 reproducciones |
| Umbral cruzado en nivel bajo (seis condiciones, incl. copias transformadas) | 0 de 864 reproducciones |
| Aviso conjunto en nivel alto (politica actual) | 3.134 de 3.185 observaciones |
| Revision manual en nivel alto (politica actual) | 41 (anterior: 40) |
| Nivel alto sin referencia ni aviso | 10 (anterior: 11) |
| Revision en nivel bajo | 2 |
| Aviso conjunto en nivel bajo | 0 |
| Conflictos de calendario restantes | 10 (3 en 1241 y 7 en 1472, todos en nivel 1) |
| Cambios de descripcion | 6, incluidos 5 adelantos ya cubiertos por persistencia |
| Referencias ejecutadas | 43, agrupadas en 34 grupos consecutivos de la misma camara |
| Filas de frontera con aviso conjunto | 78 |
| Reproducciones alteradas en auditoria | 11.232 sobre 2.808 clips; el ruido añadido elevo las referencias de flujo bajo de 4 a 7 |
| Desplazamiento de camara (13 pares de CSU) | Ambas vistas marcaron las nueve ventanas de emision; en cuatro intervalos posteriores al cierre programado, vista 0 devolvio 4 puntuaciones bajas y vista 1 devolvio 2 avisos y 2 desacuerdos |
| Prueba de aceptacion en CPU | 134 comprobaciones de decision, 104 vistas invalidas y 2 ventanas decodificadas |
| Antelacion de la nueva politica | +15 s frente a +20 s de la anterior en la grabacion 1472; el primer aviso conjunto permanece en +60 s |

No se han publicado resultados de benchmarks estandar de vision (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible.
- GPU recomendadas: entrenamiento de la rama nueva sobre CUDA (`train_local.py`). Verificacion offline solo requiere PyArrow y puede ejecutarse en CPU (la prueba de aceptacion en CPU se completo con 134 comprobaciones, 104 vistas invalidas y 2 ventanas decodificadas).
- Idoneidad en GPU de consumo: no disponible.
- Opciones de despliegue: modulo Python con PyTorch, FFmpeg en PATH y Python 3.11 o superior; `LiveReview` para el bucle de revision, `station.py` para procesar un clip y `verify.py` para validacion offline con PyArrow. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no se reportan; el tiempo de calculo se declara desconocido.
- Dependencias externas: medios originales, caches y entorno de desarrollo.

## Comparativa con modelos similares

| Modelo | Tarea | Entrada | Licencia | Disponibilidad |
|---|---|---|---|---|
| GasVid stationary queue (`dardan-robotics/gasvid-stationary-queue`) | Revision de gas optica en camara estacionaria | 320 × 240, ventanas de 5 s | cc-by-4.0 | Publico en Hugging Face (0 descargas, 0 likes) |
| GasVid local motion (`dardan-robotics/gasvid-local-motion`) | Sistema anterior sobre la misma camara | 320 × 240 | cc-by-4.0 | Publico en Hugging Face |
| Alternativas de clasificacion de video genericas | Clasificacion de video | Variable | Variable | No disponible la comparacion concreta |

No se dispone de modelos comparables con las mismas caracteristicas ni de metricas cruzadas. La comparacion directa de rendimiento con alternativas no esta disponible.

## Limitaciones y advertencias

- El sistema no puede medir concentraciones, no establece condiciones seguras y no autoriza movimiento de robots.
- Una puntuacion baja no establece ausencia de gas.
- La politica de decision final se declara exploratoria: se selecciono tras inspeccionar fallos en los datos de desarrollo.
- Los resultados son retrospectivos sobre una instalacion reutilizada; no hay reclamo de precision de campo independiente.
- Las ventanas de frontera (78 filas) comparten grabaciones con las comprobaciones de desarrollo y carecen de comparacion de flujo bajo emparejada.
- En la auditoria con 11.232 reproducciones alteradas (2.808 clips), el ruido añadido elevo las referencias de flujo bajo de 4 a 7, mostrando sensibilidad a perturbaciones de sensor.
- Restan diez conflictos de calendario en nivel 1 (3 en la grabacion 1241 y 7 en la 1472), y no se suprimio ninguna solicitud previa de atencion.
- Las comprobaciones de desplazamiento de camara con vistas 0 y 1 muestran comportamientos divergentes; ese diagnostico no puede descartar una alerta.
- Los IDs pendientes de revision se guardan en memoria del proceso: el trabajo pendiente debe almacenarse por separado para sobrevivir reinicios; se requiere una instancia de `LiveReview` por stream y seguimiento del caso hasta `acknowledge(track, case)`.
- Las observaciones deben ser clips consecutivos de cinco segundos; las discontinuidades de camara, coordenada, calidad o tiempo limpian la evidencia temporal.
- El clon de datos usados en `decode.py` (31 fuentes con hash emparejado), las caches y el entorno de desarrollo son dependencias externas, y el repo figura con 0.0 GB.
- La licencia cc-by-4.0 permite uso comercial con atribucion, pero no esta especificado que el codigo, los datos de entrenamiento o los pesos tengan terminos adicionales.
- Sesgos conocidos: no disponibles.
- Riesgo de alucinacion: no aplica en sentido textual, pero el sistema puede generar falsos positivos y falsos negativos segun los contadores reportados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dardan-robotics/gasvid-stationary-queue
- Dataset de auditoria temporal: https://huggingface.co/datasets/dardan-robotics/gasvid-review-timing
- Sistema anterior: https://huggingface.co/dardan-robotics/gasvid-local-motion
