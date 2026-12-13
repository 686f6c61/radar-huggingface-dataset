# AshWasHereandThere/adikara-2026-likes-v3

## Resumen

adikara-2026-likes-v3 es un checkpoint de inferencia publicado por el usuario AshWasHereandThere para reproducir el envío (`submission.csv`) del trabajo de minería de datos ADIKARA 2026, centrado en la predicción del número de "likes" de tuits. No es un modelo de lenguaje generativo al uso: se trata de un artefacto compuesto por cinco pesos de un backbone BERT indonesio (`indolem/indobertweet-base-uncased`) afinado por fold y varios modelos de gradient boosting (LightGBM) que consumen las representaciones del transformer para producir la predicción final.

El problema que resuelve es una tarea de regresión sobre una métrica de popularidad social, evaluada con RMSLE (error logarítmico cuadrático medio). El repositorio incluye los ficheros necesarios para regenerar las predicciones sin reentrenar, siempre que se ejecute el notebook `AdikaraDM_Final.ipynb` en modo `RUN_MODE = "inference"`. El autor reporta un RMSLE de validación cruzada de 1,3342 (redondeado a entero).

Es relevante como ejemplo reproducible de pipeline híbrido transformer + boosting para una competición académica, y por su empaquetado explícito de artefactos (OOF, semillas, metadatos de calibración). El tamaño del repositorio (2,2 GB) se explica por los cinco checkpoints BERT en precisión completa. El modelo no publica datos de texto ni etiquetas, solo pesos y predicciones agregadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Híbrida: backbone BERT (indobertweet-base-uncased) + cabecera de regresión `LikesNet` + ensemble de modelos LightGBM |
| Parametros totales | no disponible (backbone base BERT, ~110 M en el transformer; total del artefacto no declarado) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (`max_len` se guarda en cada checkpoint pero su valor no se declara en la model card) |
| Tipos de cuantizacion | no disponible (pesos en precisión completa, `bert_fold*.pt`; modelos LightGBM en texto) |
| Idiomas soportados | indonesio (`id`) |
| Licencia | Apache 2.0 |
| Formato de pesos | PyTorch (`bert_fold0.pt` … `bert_fold4.pt`, state dict con claves `state_dict`, `backbone`, `mu_ly`, `sd_ly`, `max_len`, `setting`); LightGBM (`clf_seed*.txt`, `clf2_seed*.txt`, `reg_seed*.txt`); CSV (`bert_oof.csv`, `oof.csv`); JSON (`run_info.json`) |

## Arquitectura y entrenamiento

El pipeline combina un transformer encoder BERT base (`indolem/indobertweet-base-uncased`, preentrenado en indonesio) afinado por separado en cinco folds. Cada checkpoint contiene el state dict de una red `LikesNet` con el backbone y parámetros de normalización de la variable objetivo (`mu_ly`, `sd_ly`), además de la longitud máxima de secuencia y la configuración del experimento. Sobre las representaciones generadas por el BERT (features `bert_z` y `bert_ly`) se entrenan varios modelos LightGBM por semilla: un clasificador de probabilidad de cero likes, un clasificador de magnitud y un regresor directo, cuyo ensemble produce la predicción final.

El entrenamiento se realizó exclusivamente con `train.csv` y `test.csv` facilitados por la organización de ADIKARA 2026, sin datos externos declarados. La métrica de optimización es RMSLE, lo que justifica la transformación logarítmica de la etiqueta (`mu_ly`, `sd_ly`). El repositorio no incluye el texto de los tuits ni las etiquetas, solo los pesos, las predicciones out-of-fold y los metadatos de la ejecución (versiones de librerías, parámetros de calibración, huella de las features de test y MD5 del envío). No se documenta uso de RLHF, DPO ni técnicas de decodificación especulativa, al no tratarse de un modelo generativo.

## Capacidades

- Predicción de popularidad: estima el número de likes de un tuit en indonesio a partir de su texto, mediante regresión sobre representaciones BERT.
- Clasificación auxiliar: el componente `clf` modela la probabilidad de que un tuit reciba cero likes, lo que permite tratar el caso límite de forma separada.
- Regresión calibrada: transformación logarítmica de la etiqueta con normalización por media y desviación (`mu_ly`, `sd_ly`) para optimizar RMSLE.
- Ensemble multi-semilla: los modelos LightGBM por semilla permiten promediar predicciones y reducir varianza.
- Reproducibilidad: la inclusión de `run_info.json` con versiones de librerías, parámetros de calibración y MD5 del envío permite verificar la reproducibilidad del resultado.
- No soporta tool calling, function calling, agentes, visión, audio ni modo de razonamiento extendido.
- Capacidad multilingüe limitada al indonesio; no se declaran otros idiomas.

## Casos de uso

- Reproducción de resultados académicos: ejecutar el notebook en modo `RUN_MODE = "inference"` con los checkpoints publicados para regenerar `submission.csv` y verificar el RMSLE reportado sin reentrenar.
- Análisis de difusión en redes sociales: estimar la popularidad esperada de contenidos en indonesio para priorizar publicación o moderación, usando la predicción de likes como señal proxy de alcance.
- Investigación en predicción de engagement: servir como línea base reproducible para comparar arquitecturas (BERT solo frente a BERT + LightGBM) en tareas de regresión sobre métricas sociales.
- Detección de contenido de bajo engagement: el clasificador de probabilidad de cero likes puede emplearse para filtrar tuits con baja tracción esperada en estudios de muestreo.
- Docencia en minería de datos: el repositorio ejemplifica un pipeline completo con validación cruzada por folds, features OOF y ensemble, útil como material de prácticas.
- Auditoría de artefactos de competición: los ficheros `oof.csv`, `bert_oof.csv` y `run_info.json` permiten auditar la coherencia entre predicciones out-of-fold y el envío final.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| RMSLE de validación cruzada (redondeado a entero) | 1,3342 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible, ni comparaciones con modelos alternativos en la misma tarea.

## Requisitos de hardware

- VRAM estimada: los cinco checkpoints BERT base en precisión completa ocupan aproximadamente 2,2 GB en disco; para inferencia basta cargar un fold a la vez, lo que requiere del orden de 1-2 GB de VRAM según el tamaño de lote.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM es suficiente para el backbone BERT base; una RTX 3060, RTX 4090, A100 o H100 funcionan sin problema, aunque el cuello de botella real es la inferencia LightGBM en CPU.
- Cabe en GPU de consumo: sí, en modelos como GTX 1650, RTX 3050, RTX 4060 o superiores.
- Opciones de despliegue: al no ser un modelo generativo estándar, no aplica vLLM, TGI ni llama.cpp; el despliegue se realiza cargando los `.pt` con PyTorch y los `.txt` con LightGBM dentro del notebook o de un script propio.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Tarea | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| adikara-2026-likes-v3 | Regresión de likes en indonesio | no disponible (backbone BERT base) | no disponible | Apache 2.0 | Hugging Face |
| indolem/indobertweet-base-uncased | Modelo base indonesio (encoder) | ~110 M | no disponible | no disponible en la información | Hugging Face |
| Alternativas de predicción de engagement | no disponible | no disponible | no disponible | no disponible | no disponible |

No se conocen modelos comparables publicados para esta tarea específica en la información disponible.

## Limitaciones y advertencias

- El modelo está especializado en tuits en indonesio; su uso con otros idiomas o dominios producirá predicciones poco fiables.
- Riesgo de alucinación no aplica en sentido generativo, pero sí de sobreajuste a la distribución de `train.csv` de la competición, con posible degradación fuera de ese corpus.
- No se publican datos de texto ni etiquetas, lo que impide auditar sesgos de contenido; pueden persistir sesgos presentes en el corpus original de Indolem y en los tuits de entrenamiento.
- El RMSLE de validación cruzada (1,3342) es elevado en términos absolutos; conviene tratar las predicciones como señal ordinal aproximada, no como recuento exacto de likes.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base `indolem/indobertweet-base-uncased` puede tener condiciones propias que deben verificarse por separado.
- El repositorio depende de un notebook concreto (`AdikaraDM_Final.ipynb`) y de versiones específicas de librerías registradas en `run_info.json`; cambios de versión pueden alterar la reproducibilidad.
- El tamaño de 2,2 GB y la estructura de cinco folds complican el despliegue en entornos con almacenamiento limitado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/AshWasHereandThere/adikara-2026-likes-v3
- Modelo base: https://huggingface.co/indolem/indobertweet-base-uncased
- Artículo de referencia sobre agregadores DEX (resultado de búsqueda no relacionado con el modelo): https://www.nadcab.com/blog/dex-aggregators-working-guide
