# lawful-good-project/norm-change-ru-v52-kev-08b-e2b

## Resumen

Norm Change RU v5.2 — Kev-0.8B E2b es un adaptador LoRA con cabeza de predicción ("pointer head") entrenado sobre el modelo base Qwen/Qwen3.5-0.8B-Base, desarrollado por lawful-good-project. Resuelve una tarea muy concreta de NLP jurídico en ruso: predecir si una norma legal concreta será modificada o complementada en los próximos 12 meses, a partir de un estado estructurado de 20 campos que describe la norma (fechas, jerarquía, artículo, posición, historial de ediciones, texto de la norma, etc.).

No es un checkpoint estándar de `AutoModelForSequenceClassification`: requiere el paquete Kev (arquitectura Kev 1.0) para cargarse y ejecutarse. El adaptador se entrenó sobre el delta de jaredpalmer/kev-0.8b con el conjunto de datos Kev-native v2 (32.000 filas de entrenamiento: 24k regionales y 8k federales), durante 1 época y 4.000 pasos de optimizador en una única GPU Tesla T4 de Kaggle (22.350 s, unas 6,21 h).

Su relevancia es metodológica más que de producto: documenta un experimento de ajuste fino con evaluación rigurosa (bootstrap por clúster de documentos, B=300) que mejora de forma clara el rendimiento zero-shot del modelo base en la tarea, con una ganancia media de AP ponderada de +0,1030 (IC 95 % [+0,0715, +0,1391]). Es un modelo de investigación, no apto para producción ni asesoramiento legal.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen/Qwen3.5-0.8B-Base) con adaptador LoRA y cabeza de puntero Kev |
| Parametros totales | No disponible (modelo base de 0,8B; el adaptador LoRA ocupa 0,1 GB en el repo) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 2.048 tokens en carga de entrenamiento (estados observados hasta 1.658 tokens; `norm_text` limitado a 4.095 tokens Qwen) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ruso (ru) |
| Licencia | Otra: `research-use-norm-change-ru-v52-kev-e2b` (solo investigación) |
| Formato de pesos | safetensors (adaptador LoRA) + `head.pt` (cabeza de puntero Kev) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-0.8B-Base (revisión `dc7cdfe2ee4154fa7e30f5b51ca41bfa40174e68`) y se construye como un adaptador LoRA (revisión `bf75a6a8848ea6960ff2ed108d9ed44c2941174f` de jaredpalmer/kev-0.8b) más una cabeza de puntero propia de Kev (`head.pt`). La entrada no es texto libre, sino un objeto `state` en JSON con 20 campos (`snapshot_date`, `horizon_end`, `horizon_months`, `segment`, `region`, `level`, `branch`, `kind`, `doc_date`, `doc_number`, `article_no`, `point_no`, `position`, `siblings`, `age_months`, `editions`, `edges_in_doc`, `hist_events`, `hist_last_event`, `norm_text`) y una pregunta fija en inglés sobre si la norma cambiará en los próximos 12 meses. El modelo devuelve una probabilidad softmax de dos opciones (true/false) para la pregunta `change` de tipo `noul`.

El entrenamiento usó el dataset `lawful-good-project/norm-change-ru-v52-kev-native` (32.000 filas de entrenamiento, 24k regionales y 8k federales, con fracciones de etiqueta naturales de 0,1193 y 0,0625 respectivamente). Se ejecutó 1 época y 4.000 pasos de optimizador en 22.350 s sobre una Tesla T4; una segunda T4 calculó en paralelo la línea base zero-shot. La evaluación usó 10.000 ejemplos por rol y segmento (primeros 10k de los ficheros SRS v2) con bootstrap pareado por clúster de documentos (B=300). No se menciona RLHF ni DPO; la innovación técnica destacable es el esquema de calibración Platt por segmento (coeficientes `coef`/`intercept` distintos para regional y federal) y la cabeza de puntero Kev sobre el modelo base.

## Capacidades

- Clasificación binaria de cambio normativo: predice si una norma legal rusa será modificada o complementada en una ventana de 12 meses.
- Razonamiento sobre metadatos jurídicos estructurados: fechas de instantánea y horizonte, jerarquía, rama, tipo de documento, posición entre hermanos, antigüedad, número de ediciones e historial de eventos.
- Procesamiento de texto normativo ruso de hasta ~1.658 tokens observados (límite de contexto configurado en 2.048).
- Salida probabilística calibrable por segmento (regional/federal) mediante escalado de Platt.
- Soporte de dos segmentos diferenciados: regional y federal, con métricas y calibración específicas.
- No dispone de tool calling, function calling, modo thinking, visión, audio ni capacidades de agente; es un modelo de decisión puntual, no un generador conversacional.
- Multilingüismo: solo ruso para el contenido normativo (la pregunta de instrucción está fijada en inglés).

## Casos de uso

- Priorización de revisión normativa en asesorías jurídicas: el modelo puntúa normas candidatas con probabilidad de cambio a 12 meses, permitiendo ordenar por riesgo y concentrar la revisión humana en el 10 % superior (P@10 % de 0,3516 en regional y 0,1319 en federal).
- Monitorización regulatoria automatizada: integrado en un pipeline que extrae el estado estructurado de cada norma y consulta al modelo para generar alertas tempranas de posible modificación.
- Investigación académica en NLP jurídico: línea base reproducible para experimentos de predicción de cambio normativo, con métricas AP, ROC, Brier y ECE documentadas y bootstrap por clúster.
- Estudio de calibración de modelos de decisión: el checkpoint incluye coeficientes Platt por segmento y métricas ECE(10), útil para investigar calibración en clasificación jurídica.
- Análisis de impacto legislativo: estimar qué proporción de normas de un corpus regional o federal tiene alta probabilidad de cambio en el horizonte de 12 meses.
- Evaluación comparativa de adaptadores LoRA: el repo incluye `train.py`, `eval_kev.py`, `experiment_design.json` y `TECH_REPORT.md`, lo que permite reproducir y comparar con ruBERT-base o ensembles (resultados E1 y tiny2 v4 documentados).
- Filtrado previo en sistemas de gestión documental: descartar normas con baja probabilidad de cambio para reducir el volumen de revisión manual.

## Benchmarks y rendimiento

Resultados publicados en la model card (evaluación sobre 10.000 ejemplos por rol y segmento, bootstrap pareado B=300):

| Metrica | Regional zero-shot | Regional FT | Federal zero-shot | Federal FT |
|---|---:|---:|---:|---:|
| AP ponderada | 0,1405 | 0,3005 | 0,0743 | 0,1204 |
| ROC ponderada | 0,5744 | 0,7772 | 0,5626 | 0,7020 |
| P@10 % ponderada | 0,1541 | 0,3516 | 0,0769 | 0,1319 |
| R@10 % ponderada | 0,1349 | 0,3090 | 0,1215 | 0,2082 |
| Brier ponderado | 0,1010 | 0,0911 | 0,0593 | 0,0580 |
| ECE(10) ponderado | 0,0012 | 0,0180 | 0,0033 | 0,0081 |

Resumen de la mejora: AP media de test de 0,1074 a 0,21045 (ganancia +0,1030); ganancia media bootstrap +0,1035 con IC 95 % [+0,0715, +0,1391]. Desglose: ganancia AP regional +0,1599 (IC [+0,1034, +0,2281]) y federal +0,0462 (IC [+0,0289, +0,0671]). Criterio de éxito primario (ganancia media de AP ponderada > 0,02 e IC inferior > 0): cumplido.

Comparación en el mismo subconjunto de test de 10k (regional/federal AP):

| Modelo | Regional AP | Federal AP |
|---|---:|---:|
| E1 ruBERT-base | 0,3017 | 0,1147 |
| tiny2 v4 | 0,2690 | 0,1088 |
| E1 ensemble | 0,3516 | 0,1386 |
| E2b Kev-0.8B | 0,3005 | 0,1204 |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el modelo base es de 0,8B parámetros y el adaptador ocupa 0,1 GB, por lo que la inferencia cabe holgadamente en GPU consumer, pero no se publica una cifra exacta.
- GPU recomendadas: el entrenamiento se realizó en una Tesla T4 (Kaggle), lo que indica que el modelo funciona en GPUs de gama media; no se especifican recomendaciones de inferencia.
- Cabe en GPU consumer: sí, previsiblemente en cualquier GPU con al menos unos pocos GB de VRAM, dado el tamaño del modelo base (0,8B) y del adaptador (0,1 GB); no se da cifra concreta.
- Opciones de despliegue: exclusivamente mediante el paquete Kev (`LocalPredictor`, `LoadOptions`, `training_context(2048)`), no compatible con vLLM, llama.cpp, Ollama ni TGI de forma estándar.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | AP regional / federal | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Norm Change RU v5.2 Kev-0.8B E2b | 0,8B (base) + LoRA | 2.048 tokens | 0,3005 / 0,1204 | Solo investigación | Hugging Face (requiere Kev) |
| E1 ruBERT-base | No disponible | No disponible | 0,3017 / 0,1147 | No disponible | No disponible |
| tiny2 v4 | No disponible | No disponible | 0,2690 / 0,1088 | No disponible | No disponible |
| E1 ensemble | No disponible | No disponible | 0,3516 / 0,1386 | No disponible | No disponible |

Los tres comparables son resultados internos del mismo proyecto (mencionados en la model card), no modelos públicos con ficha propia en la información disponible. El ensemble E1 obtiene la mejor AP regional y federal, pero el checkpoint E2b es un único adaptador sobre un modelo base de 0,8B.

## Limitaciones y advertencias

- Solo investigación: la licencia `research-use-norm-change-ru-v52-kev-e2b` restringe el uso comercial; no es asesoramiento legal ni está pensado para producción.
- No es un checkpoint estándar: no funciona con `AutoModelForSequenceClassification`; requiere el paquete Kev en una revisión concreta (`9709e57a…`, arquitectura Kev 1.0).
- La calibración Platt es específica por segmento: no aplicar los coeficientes de regional a federal ni viceversa.
- El modelo solo cubre ruso y una tarea binaria de cambio normativo a 12 meses; no generaliza a otras tareas jurídicas.
- Riesgo de alucinación no aplica en el sentido generativo (es un clasificador probabilístico), pero sí existe riesgo de falsos positivos y negativos: P@10 % regional de 0,3516 y federal de 0,1319 implican precisión limitada en la cola superior.
- El ECE(10) empeora tras el ajuste fino (de 0,0012 a 0,0180 en regional y de 0,0033 a 0,0081 en federal), por lo que la calibración debe tratarse con cautela.
- El modelo base Qwen/Qwen3.5-0.8B-Base y el adaptador de partida jaredpalmer/kev-0.8b tienen revisiones fijadas; cambios en esas dependencias pueden romper la reproducibilidad.
- La model card está truncada en la sección de limitaciones ("The core dat…"), por lo que puede haber advertencias adicionales no visibles.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de uso en producción ni de validación externa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/lawful-good-project/norm-change-ru-v52-kev-08b-e2b
- Dataset: https://huggingface.co/datasets/lawful-good-project/norm-change-ru-v52-kev-native
- Paquete Kev: https://github.com/jaredpalmer/kev
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B-Base
- Adaptador de partida: https://huggingface.co/jaredpalmer/kev-0.8b
