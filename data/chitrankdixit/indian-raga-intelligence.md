# ChitrankDixit/indian-raga-intelligence

## Resumen

Indian Raga Intelligence es un conjunto de checkpoints de clasificación de audio desarrollado por ChitrankDixit para el reconocimiento de 10 ragas de música clásica hindustaní (Bageshree, Bhairav, Bhairavi, Bhoopali, DarbariKanada, Deshkar, Kafi, Malkauns, Todi y Yaman), además de análisis de similitud melódica entre géneros. No es un modelo de lenguaje generativo, sino un sistema de music information retrieval (MIR) compuesto por clasificadores ligeros (SVM con kernel RBF y cabezas MLP) que operan sobre características musicales derivadas de tono y sobre embeddings del modelo auto-supervisado MERT-v1-95M.

El sistema ofrece cuatro modos de inferencia complementarios: un baseline SVM sobre 35 dimensiones de características relativas al tono (Sa), un modo de transferencia con MERT congelado (embeddings de 1536 dimensiones), un modo híbrido de fusión tardía que combina ambas representaciones y alcanza el mejor rendimiento (Macro-F1 de 0,7400 y accuracy de 0,7667 en el split de test), y modos musicológicos avanzados (desambiguación de ragas con la misma escala mediante contornos de f0 y DTW de *pakad*, similitud entre géneros con abstención calibrada, y seguimiento de tala y laya).

Es relevante ahora porque demuestra cómo combinar características musicales explícitas e invariantes al tono con embeddings profundos auto-supervisados permite superar ampliamente a cualquiera de las dos aproximaciones por separado en una tarea especializada y de bajos recursos, con checkpoints de menos de 2 MB que caben en CPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Ensemble de clasificadores: SVM RBF sobre características de tono (35-dim) + MLP sobre embeddings MERT-v1-95M congelado (1536-dim) + fusión tardía MLP (192 -> 96 -> 10) |
| Parametros totales | No disponible (checkpoints de 0,14 MB a 1,65 MB; el backbone MERT-v1-95M de 95M parámetros se usa congelado) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (clasificación de audio; segmentos de 10 s a 24 kHz en el modo MERT) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (etiqueta de idioma `en` en la model card; la tarea es clasificación de audio) |
| Licencia | MIT |
| Formato de pesos | `.joblib` (scikit-learn) y `.pt` (PyTorch) |

## Arquitectura y entrenamiento

El sistema se compone de tres checkpoints principales. El baseline (`baseline_svm.joblib`, 0,14 MB) extrae un vector de 35 dimensiones normalizado respecto al tono (12 dimensiones de distribución de clases de tono relativas a Shadja/Sa, 12 dimensiones de chroma CQT, 7 dimensiones espectrales/dinámicas y 4 dimensiones de saliencia melódica y ratio de voz), lo escala con `StandardScaler` y lo clasifica con un `SVC` de kernel RBF. El modo MERT congelado (`mert_frozen_hindustani_model.pt`, 1,65 MB) usa `m-a-p/MERT-v1-95M` congelado sobre segmentos de 10 s a 24 kHz, con pooling temporal `mean_max_concat` (1536 dimensiones) y una cabeza `MERTClassifierHead` (LayerNorm -> Linear(1536, 128) -> GELU -> Dropout(0.2) -> Linear(128, 10)). El modo híbrido (`hybrid_hindustani_model.pt` y `hybrid_raga_model.pt`, 0,85 MB cada uno) fusiona tardíamente las 35 dimensiones musicales con las 1536 dimensiones de MERT mediante una MLP de 192 -> 96 -> 10.

El entrenamiento se realizó sobre el dataset `neerajaabhyankar/hindustani-raag-small`, con un split de 360 grabaciones de entrenamiento y 30 de test, separado por grupos de grabación/fuente. No se dispone de información sobre número de tokens, composición detallada del dataset, ni uso de RLHF/DPO (no aplica a una tarea de clasificación). Una innovación destacable es la combinación de invarianza al tono (características relativas a Sa) con textura acústica profunda (MERT), que corrige la limitación de MERT de agrupar por separado la misma raga interpretada en diferentes alturas de Sa.

## Capacidades

- Clasificación de audio en 10 clases de raga hindustaní: Bageshree, Bhairav, Bhairavi, Bhoopali, DarbariKanada, Deshkar, Kafi, Malkauns, Todi y Yaman.
- Extracción de características musicales invariantes al tono (pitch class distribution relativa a Sa, chroma CQT, saliencia melódica).
- Embeddings profundos de audio mediante MERT-v1-95M congelado.
- Fusión tardía de características musicales explícitas y embeddings profundos.
- Desambiguación secuencial de ragas con la misma escala (p. ej. Bhoopali vs. Deshkar) mediante contornos continuos de f0, transiciones de swara 12x12 y matching DTW de *pakad*.
- Similitud melódica entre géneros con afinidad de Bhattacharyya frente a centroides empíricos de raga.
- Abstención calibrada en audio sin tono o atonal (flatness espectral > 0,15, ratio de voz < 0,15, score pico < 0,40).
- Seguimiento de ritmo tala y laya con exportación a MIDI/notación.
- Modo de inferencia en tiempo real mediante streaming de micrófono en la aplicación FastAPI.

## Casos de uso

- Clasificación rápida de ragas en CPU: usar `baseline_svm.joblib` para etiquetar grabaciones en entornos sin GPU (unos 400 MB de RAM, sin descargar MERT), adecuado para ragas con escalas distintivas como Malkauns.
- Análisis musicológico de grabaciones de archivo: el modo híbrido de fusión tardía ofrece la mayor exactitud (accuracy 0,7667) para catalogar colecciones de música clásica hindustaní.
- Desambiguación de ragas con la misma escala: la combinación de contornos de f0, transiciones de swara y DTW de *pakad* permite distinguir pares como Bhoopali y Deshkar que comparten notas pero difieren en fraseo.
- Sistemas de recomendación de música clásica: la similitud melódica entre géneros mediante afinidad de Bhattacharyya permite sugerir ragas relacionadas a partir de una consulta de audio.
- Detección de audio no apto en pipelines de MIR: la abstención calibrada descarta automáticamente audio sin tono o atonal antes de clasificar, evitando falsos positivos.
- Herramienta educativa interactiva: el dashboard FastAPI con inspector de *pakad*, reloj de tala y streaming de micrófono sirve para enseñar estructura de ragas y ciclos rítmicos en tiempo real.
- Transcripción y exportación a MIDI/notación: el seguimiento de tala y laya permite generar partituras o archivos MIDI de interpretaciones, útil para documentación y análisis rítmico.

## Benchmarks y rendimiento

Resultados en el split de test held-out (390 grabaciones, 360 train / 30 test, split por grupos de grabación/fuente):

| Modo / Arquitectura | Representacion de entrada | Macro-F1 | Accuracy | ECE |
|---|---|---|---|---|
| Frozen MERT Head | Embeddings MERT de 1536-dim | 0,3440 | 0,4000 | 0,1794 |
| Baseline Estimator (SVM) | Pitch y chroma relativos al tono, 35-dim | 0,6067 | 0,6000 | 0,2003 |
| Hybrid Late Fusion | 35-dim musical + 1536-dim MERT | 0,7400 | 0,7667 | 0,1808 |

## Requisitos de hardware

- Baseline SVM: aproximadamente 400 MB de RAM en CPU, sin necesidad de descargar MERT; inferencia muy rápida.
- Modo MERT congelado: requiere cargar MERT-v1-95M (95M parámetros) más la cabeza MLP; apto para GPU consumer (RTX 3060 o superior) y también ejecutable en CPU con latencia mayor.
- Modo híbrido: requiere MERT más el extractor de características musicales; misma huella que el modo MERT congelado.
- Checkpoints muy pequeños (0,14 MB a 1,65 MB), por lo que el almacenamiento no es limitante; el cuello de botella es el backbone MERT.
- Opciones de despliegue: aplicación FastAPI + Podman con los checkpoints montados en `/app/artifacts/checkpoints`; los checkpoints `.pt` se pueden cargar con PyTorch y el `.joblib` con scikit-learn.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se han proporcionado datos de modelos comparables en la información disponible. Como referencia interna, los tres modos del propio sistema se comparan entre sí en la tabla de benchmarks: el híbrido supera al baseline SVM en 0,1333 de Macro-F1 y al MERT congelado en 0,3960 de Macro-F1.

## Limitaciones y advertencias

- El dataset de evaluación es muy pequeño (30 grabaciones de test) y carece de metadatos de intérprete, por lo que no se puede verificar aislamiento a nivel de artista y el rendimiento puede no generalizar a grabaciones de otros intérpretes o estilos.
- MERT por sí solo no está normalizado respecto al tono: la misma raga interpretada en diferentes alturas de Sa se agrupa por separado si se usa únicamente el modo MERT.
- El ECE del modo híbrido (0,1808) indica una calibración de probabilidades moderada; conviene aplicar calibración adicional si se usan las probabilidades en producción.
- La abstención calibrada depende de umbrales heurísticos (flatness > 0,15, voiced ratio < 0,15, score pico < 0,40) que pueden requerir ajuste según el dominio de audio.
- La licencia MIT permite uso comercial, pero el backbone MERT-v1-95M tiene su propia licencia que debe verificarse por separado.
- El sistema cubre solo 10 ragas; audio de otras ragas o géneros puede clasificarse erróneamente como una de las 10 clases si no se activa la abstención.
- No hay información sobre sesgos conocidos ni sobre el rendimiento en idiomas o contextos distintos al dataset de entrenamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ChitrankDixit/indian-raga-intelligence
- Dataset de entrenamiento: https://huggingface.co/datasets/neerajaabhyankar/hindustani-raag-small
- Backbone MERT-v1-95M: https://huggingface.co/m-a-p/MERT-v1-95M
