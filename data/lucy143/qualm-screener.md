# lucy143/qualm-screener

## Resumen

Qualm screener es un clasificador tabular basado en LightGBM, desarrollado por el usuario lucy143, que actúa como primera etapa de un sistema de cribado de sepsis en unidades de cuidados intensivos (UCI). El modelo procesa series temporales horarias de constantes vitales y analíticas de pacientes críticos y emite una alarma cuando su puntuación supera 0,50; esa alarma es posteriormente filtrada por un modelo de lenguaje (gpt-oss-20b-sepsis-veto) que decide si mantenerla o silenciarla.

Es una reconstrucción del ganador del PhysioNet/CinC Challenge 2019 (Morrill et al.), con ingeniería de características basada en valores rellenados hacia delante, índice de shock, SOFA parcial, momentos móviles y log-signaturas de caminos de profundidad 3. Su principal aportación es la eliminación de tres atajos que provocaban que el modelo funcionase en un hospital y no en otro: la duración de la estancia en UCI, el recuento de veces que se registra cada variable y las particiones por valores ausentes.

El modelo se distribuye como fichero de texto LightGBM de 1,46 MB junto con un evaluador en NumPy puro, lo que permite su despliegue sin instalar LightGBM. Está marcado explícitamente como resultado de investigación y no como dispositivo médico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LightGBM (gradient boosted decision trees) |
| Parametros totales | no disponible (modelo de árboles; fichero de 1,46 MB) |
| Parametros activos | no aplica |
| Longitud de contexto | no aplica (entrada tabular por hora; ventana de características móviles) |
| Tipos de cuantizacion | no aplica |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | halo-license (Apache 2.0 + Supplemental Terms de White Circle) |
| Formato de pesos | model.txt (formato texto de LightGBM) + meta.json + lgbm_numpy.py |

## Arquitectura y entrenamiento

El modelo es un LightGBM entrenado sobre características tabulares derivadas de series temporales horarias de UCI. Las características incluyen constantes vitales y analíticas rellenadas hacia delante (forward-fill), índice de shock, SOFA parcial, momentos móviles y log-signaturas de caminos de profundidad 3. El objetivo de entrenamiento es predecir cuánto ayudaría una alarma en cada hora, siguiendo el planteamiento del ganador del PhysioNet 2019.

Se entrenó sobre el conjunto del hospital A del PhysioNet/CinC Challenge 2019 (CC BY 4.0; Reyna et al., Critical Care Medicine, 2020) y se evaluó en el hospital B. La innovación técnica principal es la eliminación de tres atajos que no generalizaban entre hospitales: ICULOS y HospAdmTime, los recuentos de frecuencia de registro de cada variable y las particiones por valores ausentes. No se menciona uso de RLHF, DPO ni datos adicionales fuera del challenge.

## Capacidades

- Clasificación tabular binaria horaria: emite una puntuación de riesgo de sepsis por hora; alarma si supera 0,50.
- Procesamiento de series temporales clínicas con relleno hacia delante y características móviles.
- Cálculo de índices clínicos derivados: índice de shock y SOFA parcial.
- Integración con un modelo de lenguaje como etapa de veto (gpt-oss-20b-sepsis-veto) para filtrar alarmas.
- Evaluación sin dependencias de LightGBM mediante lgbm_numpy.py (NumPy puro).
- No soporta tool calling, agentes, visión, audio ni capacidades multilingües; no es un modelo generativo.

## Casos de uso

- Cribado horario de sepsis en UCI: el modelo puntúa cada hora del ingreso y activa una alarma cuando la probabilidad supera 0,50, sirviendo como primera etapa antes del veto por modelo de lenguaje.
- Investigación en generalización entre hospitales: su diseño sin atajos de estancia ni recuentos permite estudiar el rendimiento en un hospital distinto del de entrenamiento (hospital B) con métricas oficiales del challenge.
- Evaluación comparativa de screener clínicos: la tabla de resultados (utilidad 0,1053, sensibilidad 0,3152, 4,84 falsas alarmas por paciente-día) sirve como referencia frente a XGBoost o el port del ganador de 2019.
- Prototipado de sistemas de alerta con doble etapa: combinación del screener con un modelo de lenguaje que revisa el contexto clínico y decide mantener o silenciar la alarma.
- Despliegue ligero en entornos con recursos limitados: el fichero de 1,46 MB y el evaluador en NumPy permiten ejecutar la inferencia sin instalar LightGBM ni GPU.
- Reproducción académica del PhysioNet 2019: el código de construcción de características y puntuación está en el repositorio lucyellu/halo (rama work), facilitando la replicación del pipeline.

## Benchmarks y rendimiento

Resultados publicados en la model card (entrenado en hospital A, evaluado en hospital B):

| Screener | Utilidad hospital B | Sensibilidad | Falsas alarmas / paciente-día |
|---|---|---|---|
| Port del ganador 2019, con tiempo y recuentos | 0,1552 | 0,2968 | 4,92 |
| signature-clean (este modelo) | 0,1053 | 0,3152 | 4,84 |
| XGBoost, solo valores | 0,0753 | 0,2285 | 2,81 |

La utilidad es la puntuación oficial del PhysioNet 2019 (0 = nunca alarmar, 1 = perfecto). El modelo sacrifica parte de la utilidad para eliminar la dependencia de cómo cada hospital solicita las pruebas.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica; es un modelo de árboles tabular de 1,46 MB que se ejecuta en CPU.
- GPU recomendadas: no requerida; puede ejecutarse en CPU convencional.
- Cabe en cualquier GPU consumer (no es necesario) y en entornos sin GPU.
- Opciones de despliegue: LightGBM nativo (cargando model.txt), o lgbm_numpy.py con NumPy puro sin instalar LightGBM.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Tipo | Contexto / entrada | Utilidad hospital B | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qualm screener (signature-clean) | LightGBM tabular | Series horarias UCI | 0,1053 | halo-license | Hugging Face (lucy143) |
| Port del ganador PhysioNet 2019 (con tiempo y recuentos) | Modelo del challenge | Series horarias UCI | 0,1552 | no disponible | Referencia en la model card |
| XGBoost, solo valores | XGBoost tabular | Valores sin tiempo ni recuentos | 0,0753 | no disponible | Referencia en la model card |

No se dispone de comparativas con otros modelos publicados fuera de los incluidos en la model card.

## Limitaciones y advertencias

- Marcado explícitamente como resultado de investigación, no como dispositivo médico; no debe usarse en decisiones clínicas reales.
- Rendimiento modesto: sensibilidad de 0,3152 y 4,84 falsas alarmas por paciente-día en el hospital B, lo que implica una carga considerable de falsos positivos.
- La eliminación de atajos reduce la utilidad (0,1053 frente a 0,1552 del port del ganador), un compromiso deliberado por generalización.
- Sesgos conocidos: entrenado únicamente con datos del hospital A del PhysioNet 2019; el comportamiento en otras poblaciones o sistemas de registro no está caracterizado.
- Riesgo de alucinación: no aplica (no es un modelo generativo), pero la puntuación puede ser errónea ante distribuciones de datos distintas.
- Restricciones de licencia: halo-license (Apache 2.0 más Supplemental Terms de White Circle); conviene revisar el texto completo en LICENSE antes de uso comercial.
- Idiomas soportados: no disponible; no es un modelo de lenguaje.
- Dependencia del pipeline: el screener está pensado para funcionar junto al veto gpt-oss-20b-sepsis-veto; su comportamiento aislado puede diferir del sistema completo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/lucy143/qualm-screener
- Modelo de veto asociado: https://huggingface.co/lucy143/gpt-oss-20b-sepsis-veto
- Repositorio con código de características y puntuación: https://github.com/lucyellu/halo/tree/work (fichero competition/sepsis/judge_eval.py)
- Dataset: PhysioNet/CinC Challenge 2019 (https://physionet.org/content/challenge-2019/)
- Referencia del challenge: Reyna et al., Critical Care Medicine, 2020
- Referencia del ganador: Morrill et al., 2019
