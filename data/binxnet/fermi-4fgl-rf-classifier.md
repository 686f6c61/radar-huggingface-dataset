# BinxNet/fermi-4fgl-rf-classifier

## Resumen

fermi-4fgl-rf-classifier es un clasificador tabular de bosque aleatorio (Random Forest) desarrollado por BinxNet para la clasificación de fuentes de rayos gamma del catálogo Fermi-LAT 4FGL-DR4 de la NASA. El modelo distingue entre tres clases de fuentes astronómicas: blazares, púlsares y otras fuentes confirmadas. No es un modelo de lenguaje ni una red neuronal profunda: se trata de un conjunto de 300 árboles de decisión entrenados con scikit-learn sobre características espectrales y multi-longitud de onda.

La versión 2.0.0 corrige dos problemas metodológicos importantes de versiones anteriores. Por un lado, elimina la fuga de información del catálogo asociada a la categoría espectral `PLSuperExpCutoff`, que en 4FGL-DR4 se asigna casi exclusivamente a púlsares ya confirmados (269 de 320 púlsares frente a 0 de 2.563 fuentes no asociadas), lo que introducía un sesgo de confirmación. Por otro, incorpora una clase `Other` con 246 fuentes confirmadas que no son ni blazares ni púlsares, evitando forzar todas las fuentes sobre un eje binario blazar-púlsar.

El modelo se distribuye en formatos `.skops` (deserialización segura de scikit-learn sin riesgo de ejecución de código vía pickle) y `.onnx` (grafos `TreeEnsembleClassifier` estables en runtime que emiten arrays float32 de probabilidades). Está pensado para flujos de trabajo de astrofísica que necesitan clasificar fuentes no asociadas del catálogo Fermi con probabilidades calibradas, sin depender de un stack de aprendizaje profundo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Random Forest (scikit-learn), 300 árboles, `max_depth=10`, `min_samples_leaf=4`, `class_weight="balanced"` |
| Parametros totales | no disponible (modelo basado en árboles; no aplica el concepto de parámetros neuronales) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (entrada tabular fija de 6, 20 o 21 características según variante) |
| Tipos de cuantizacion | no aplica (los árboles no se cuantizan; se exportan a skops y ONNX) |
| Idiomas soportados | en (metadatos y documentación en inglés; la tarea no es lingüística) |
| Licencia | MIT |
| Formato de pesos | `.skops` (skops.io) y `.onnx` (skl2onnx, `zipmap=False`) |

## Arquitectura y entrenamiento

El modelo es un ensamblado de bosque aleatorio con 300 árboles, profundidad máxima 10, mínimo de 4 muestras por hoja y ponderación de clases balanceada. Se entrenan seis variantes en total: tres modelos de tres clases (blazar, púlsar, other) y tres binarios (blazar, púlsar), cada uno con 6, 20 o 21 características. La variante insignia es `rf_3class_mw_21feat`, con 21 características que combinan 6 variables de rayos gamma (curvatura espectral, índice espectral, flujo, significancia, variabilidad, etc.), 6 de radio, 5 de infrarrojo medio (AllWISE) y 4 de rayos X.

Los datos de entrenamiento proceden del catálogo público NASA Fermi-LAT 4FGL-DR4 y de contrapartidas multi-longitud de onda armonizadas en profundidad (radio, AllWISE y rayos X). El conjunto de tres clases contiene 4.499 fuentes confirmadas (3.933 blazares, 320 púlsares y 246 other), mientras que el binario usa 4.253 fuentes (3.933 blazares y 320 púlsares). Se excluyen 132 coincidencias espaciales `spp` no confirmadas. La evaluación se realiza con `StratifiedKFold(n_splits=5, shuffle=True, random_state=42)` y predicciones out-of-fold. Como control de fuga espacial se emplea un desplazamiento de ascensión recta de +1,0° que actúa como nulo.

La innovación metodológica principal es la eliminación de la fuga del catálogo `is_plec` y la incorporación de la clase `Other`, que permiten evaluar fuentes no etiquetadas de forma honesta sobre curvatura espectral, pendiente, variabilidad, flujo, significancia y contrapartidas multi-longitud de onda. El control de cielo desplazado confirma ausencia de fuga espacial o de catálogo (ROC-AUC del nulo de 0,9742 frente a 0,9880 del modelo real).

## Capacidades

- Clasificación tabular de fuentes de rayos gamma en tres clases: blazar, púlsar y other.
- Clasificación binaria blazar frente a púlsar para flujos de trabajo más simples.
- Emisión de probabilidades calibradas por clase: `[P(blazar), P(pulsar), P(other)]` en el modelo de tres clases y `[P(blazar), P(pulsar)]` en el binario.
- Inferencia portable vía ONNX Runtime sin necesidad de instalar scikit-learn.
- Carga segura mediante skops.io con auditoría de tipos no confiables, sin riesgo de ejecución de código pickle.
- Umbrales de probabilidad configurables (por ejemplo, ≥ 0,60 o ≥ 0,70) para ajustar precisión frente a cobertura en fuentes no asociadas.
- Variantes con y sin características de cielo (`sky_blind`) para escenarios en los que no se dispone de posición.
- No soporta tool calling, agentes, razonamiento multi-paso, visión, audio ni generación de texto: es un clasificador tabular puro.

## Casos de uso

- Clasificación de fuentes no asociadas del catálogo Fermi-LAT: aplicar el modelo de tres clases sobre las fuentes `unassociated` del 4FGL-DR4 para priorizar candidatos a blazar, púlsar u other antes de observaciones de seguimiento. A umbral ≥ 0,70 el modelo insignia asigna 452 fuentes no asociadas como blazar con 98,9 % de precisión.
- Selección de candidatos a púlsar para búsquedas de púlsar dirigidas: usar la probabilidad OvR de púlsar (ROC-AUC 0,9790) para ordenar fuentes no asociadas y reducir el número de búsquedas ciega en radiotelescopios u observatorios de rayos X.
- Triaje en pipelines de catálogo: integrar el ONNX en un pipeline de procesamiento que consuma el catálogo 4FGL-DR4 y emita clasificaciones probabilísticas por fuente, sin dependencia de scikit-learn en producción.
- Estudios de población de blazares: emplear las probabilidades de blazar (PR-AUC 0,9916) para construir muestras estadísticamente puras de blazares y estimar funciones de luminosidad o distribuciones de índice espectral.
- Validación cruzada con contrapartidas multi-longitud de onda: usar la variante `sky_blind` de 20 características cuando la posición no esté disponible o se quiera evitar cualquier dependencia de coordenadas, con ROC-AUC macro de 0,9346.
- Análisis de sensibilidad de características: comparar las variantes de 6, 20 y 21 características para cuantificar cuánto aporta cada bloque (rayos gamma, radio, WISE, rayos X) a la separación de clases en un estudio astrofísico concreto.
- Docencia y reproducibilidad: servir como ejemplo de clasificador tabular con control de fuga explícito, útil en cursos de astroestadística o de machine learning aplicado a catálogos astronómicos.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (métricas out-of-fold de 5 pliegues, no verificadas de forma independiente).

| Modelo | Características | ROC-AUC macro | ROC-AUC OvR (Blz / Psr / Oth) | PR-AUC (Blz / Psr / Oth) |
|---|---|---|---|---|
| `rf_3class_gamma_6feat` | 6 | 0,8729 | 0,9122 / 0,9651 / 0,7415 | 0,9820 / 0,6859 / 0,2682 |
| `rf_3class_mw_21feat` (insignia) | 21 | 0,9369 | 0,9554 / 0,9790 / 0,8763 | 0,9916 / 0,8023 / 0,5023 |
| `rf_3class_mw_sky_blind_20feat` | 20 | 0,9346 | 0,9538 / 0,9786 / 0,8715 | 0,9912 / 0,7999 / 0,4887 |

Precisión a umbral ≥ 0,60 en el modelo insignia: 98,5 % blazar, 80,1 % púlsar, 72,1 % other. A umbral ≥ 0,70: 98,9 % blazar, 86,4 % púlsar, 82,7 % other (700 llamadas totales).

| Modelo binario | Características | ROC-AUC | PR-AUC (púlsar) | Exactitud balanceada (0,50) | Prec / Rec (0,70) |
|---|---|---|---|---|---|
| `rf_binary_gamma_6feat` | 6 | 0,9770 | 0,8556 | 91,4 % | 76,6 % / 78,8 % |
| `rf_binary_mw_21feat` | 21 | 0,9880 | 0,9140 | 94,0 % | 88,1 % / 78,8 % |
| `rf_binary_mw_sky_blind_20feat` | 20 | 0,9885 | 0,9106 | 94,0 % | 88,5 % / 79,7 % |

Control nulo de cielo desplazado +1,0° en RA: ROC-AUC 0,9742 (caída de 0,0028, p = 0,107), lo que respalda la ausencia de fuga espacial. El añadido de contrapartidas multi-longitud de onda eleva el ROC-AUC binario en +0,0110 y el PR-AUC de púlsar en +0,0584 (p < 0,001 en ambos casos).

## Requisitos de hardware

- VRAM: no aplica; el modelo se ejecuta en CPU. El repositorio ocupa aproximadamente 0,1 GB, por lo que el conjunto completo de seis modelos cabe holgadamente en memoria RAM convencional.
- GPU recomendadas: no se requiere GPU. Cualquier CPU moderna sirve para inferencia; una GPU solo tendría sentido si se procesan millones de filas en lote con ONNX Runtime con `CUDAExecutionProvider`.
- Cabe en cualquier equipo consumer: portátil, Raspberry Pi o instancia pequeña de nube.
- Opciones de despliegue: `skops.io` con scikit-learn (carga segura con auditoría de tipos), `onnxruntime` con `CPUExecutionProvider` (sin scikit-learn), o exportación adicional a otros runtimes compatibles con ONNX.
- Latencia y throughput: no disponibles en la información proporcionada; al ser un bosque de 300 árboles de profundidad 10, la inferencia por fila es del orden de microsegundos a milisegundos, pero no se aportan medidas concretas.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. La model card no menciona alternativas de la misma categoría (clasificadores de fuentes Fermi-LAT) ni ofrece comparaciones con otros trabajos. Por tanto, la comparativa se declara no disponible.

## Limitaciones y advertencias

- Sesgos conocidos: aunque la versión 2.0.0 elimina la fuga `is_plec`, persisten sesgos de selección propios del catálogo 4FGL-DR4 (por ejemplo, los púlsares confirmados están sobrerrepresentados en poblaciones brillantes y con curvatura espectral marcada).
- Riesgo de alucinación: no aplica en el sentido de modelos generativos, pero sí existe riesgo de clasificaciones erróneas con alta confianza en fuentes con contrapartidas débiles o ausentes; la clase `Other` tiene PR-AUC de solo 0,5023 en el modelo insignia.
- Limitaciones de contexto o idioma: el modelo es tabular y específico del catálogo Fermi-LAT 4FGL-DR4; no es transferible a otros catálogos sin reentrenamiento. La documentación está en inglés.
- Restricciones de licencia: licencia MIT, permite uso comercial y modificación con atribución; no se identifican restricciones adicionales en la información disponible.
- Caveats para producción: las métricas son out-of-fold declaradas por el autor y no han sido verificadas de forma independiente (`verified: false` en el model-index); conviene revalidar sobre el catálogo vigente antes de usarlo en decisiones científicas. La variante `sky_blind` es preferible cuando se quiera evitar cualquier dependencia de coordenadas. El modelo no sustituye la confirmación observacional de una fuente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/BinxNet/fermi-4fgl-rf-classifier
- Catálogo Fermi-LAT 4FGL-DR4 (NASA): no disponible en la información proporcionada
- Documentación de skops: no disponible en la información proporcionada
- Documentación de skl2onnx / ONNX Runtime: no disponible en la información proporcionada
