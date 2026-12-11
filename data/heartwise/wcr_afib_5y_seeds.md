# heartwise/wcr_afib_5y_seeds

## Resumen

`wcr_afib_5y_seeds` es un conjunto de tres replicas de entrenamiento (seeds 3, 4 y 5) del modelo `heartwise/wcr_afib_5y`, desarrollado por el proyecto heartwise. Se trata de un modelo de electrocardiografia (ECG) basado en la arquitectura DeepECG-SSL (WCR v1) cuyo objetivo es predecir la aparicion de fibrilacion auricular (FA) en un horizonte de cinco anos a partir de un registro de ECG. No es un modelo de lenguaje: es un clasificador binario especializado en senales fisiologicas.

El proposito de estas tres copias no es mejorar al modelo original, sino servir de referencia metodologica: al mantener fijos arquitectura, datos y receta de entrenamiento y variar unicamente la semilla aleatoria, permiten cuantificar la variabilidad de las predicciones atribuible exclusivamente al azar del entrenamiento. Es un artefacto relevante para investigadores que necesiten estimar la incertidumbre de modelos clinicos predictivos y para practicas de validacion rigurosa en IA medica.

Cada checkpoint es un fichero fairseq-signals con una unica salida (un logit), entrenado sobre una cohorte de ajuste fino de 469.197 ECG de entrenamiento, 68.545 de validacion y 132.050 de test. El repositorio ocupa 3,3 GB y no incluye pesos en formato safetensors ni GGUF.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DeepECG-SSL (WCR v1), clasificador sobre senal ECG |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (procesa registros de ECG, no texto) |
| Tipos de cuantizacion | no disponible (checkpoints fp16 en formato fairseq-signals) |
| Idiomas soportados | no aplica (modelo sobre senal fisiologica) |
| Licencia | other (sin detalle de terminos en la informacion disponible) |
| Formato de pesos | fairseq-signals (.pt), compatible con `wcr_afib_5y.pt` |

## Arquitectura y entrenamiento

El modelo parte de la base auto-supervisada WCR v1 (`base_ssl.pt`) del proyecto DeepECG-SSL, sobre la que se aplica un ajuste fino supervisado para la tarea binaria de prediccion de FA a cinco anos. El extractor de caracteristicas permanece congelado durante el ajuste fino y solo se entrena la cabeza de clasificacion, con una unica salida logit. El entrenamiento usa perdida focal binaria (alpha 0,25, gamma 2), optimizador Adam con betas (0,9, 0,98), tasa de aprendizaje fija de 5e-5, precision fp16, tamano de lote 128, sin recorte de gradiente y sin warmup. Se selecciona el checkpoint con menor perdida de validacion.

Los datos de ajuste fino son la misma cohorte MHI y la misma particion que el modelo publicado: 469.197 ECG de entrenamiento, 68.545 de validacion y 132.050 de test. La innovacion metodologica de este repositorio no esta en la arquitectura sino en el control experimental: las tres replicas comparten receta y datos, y solo difieren en la semilla. El codigo corresponde a `HeartWise-AI/DeepECG-SSL-finetune` (commit 2e0c621, fusionado como c22fe00), que incluye la correccion de estabilidad de la perdida focal (PR #11) calculada desde los logits; sin esa correccion, la mayoria de semillas dejan de aprender en fases tempranas.

## Capacidades

- Prediccion binaria de fibrilacion auricular en un horizonte de cinco anos a partir de un registro de ECG.
- Salida de un unico logit por registro, interpretable como puntuacion de riesgo tras aplicar una funcion de activacion.
- Generacion de puntuaciones de riesgo continuas que permiten estratificar pacientes en tertiles de riesgo.
- Analisis de variabilidad entre semillas: al disponer de tres replicas, permite estimar la incertidumbre del modelo por entrenamiento.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No tiene capacidades multilingues (no procesa texto).
- No dispone de modo thinking, vision ni audio.

## Casos de uso

- Evaluacion de robustez en investigacion clinica: comparar las predicciones de las tres semillas sobre el mismo conjunto de test para cuantificar cuanto cambia la estratificacion de riesgo por azar del entrenamiento, usando las metricas de acuerdo publicadas (kappa ponderada de 0,63 a 0,70 en tertiles).
- Validacion externa de pipelines de IA medica: servir como referencia para comprobar que una implementacion propia de DeepECG-SSL reproduce los resultados esperados (AUROC en torno a 0,742-0,745) antes de desplegar variantes.
- Estudios de incertidumbre y calibracion: emplear el ensamblado de las tres semillas, cuya media alcanza AUROC 0,753, para analizar si la agregacion reduce la varianza de las predicciones en cohortes clinicas.
- Auditoria de modelos predictivos de FA: usar la variabilidad entre semillas como linea base para decidir si una mejora reportada es significativa o cae dentro del ruido de entrenamiento.
- Docencia y formacion en IA clinica: ilustrar con un caso real el impacto de la semilla aleatoria en modelos de senal fisiologica y la necesidad de replicas.
- Seleccion de modelo en entornos de investigacion: comparar el modelo publicado frente a las replicas para decidir que checkpoint usar como referencia en un estudio longitudinal de cinco anos.

## Benchmarks y rendimiento

Resultados sobre el conjunto de test MHI (132.050 ECG, 15.533 positivos para FA a cinco anos; intervalos de confianza al 95 % por bootstrap a nivel de paciente):

| Modelo | AUROC (IC 95 %) | AUPRC |
|---|---|---|
| wcr_afib_5y publicado | 0,742 (0,731-0,751) | 0,316 |
| Seed 3 | 0,745 (0,733-0,753) | 0,313 |
| Seed 4 | 0,742 (0,731-0,751) | 0,304 |
| Seed 5 | 0,743 (0,731-0,751) | 0,305 |
| Media de seeds 3-5 | 0,753 (0,742-0,762) | 0,327 |

Acuerdo entre pares de modelos (publicado mas las tres semillas, 6 pares):

| Metrica | Rango |
|---|---|
| Correlacion de Spearman | 0,81-0,88 |
| Kappa ponderada en tertiles de riesgo | 0,63-0,70 |
| ECG que cambian de tertil de riesgo | 26 %-32 % |

Los resultados completos estan en `discrimination.csv` y `agreement.csv`, con sumas de verificacion en `SHA256SUMS`.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada; el repositorio ocupa 3,3 GB, lo que sugiere que un checkpoint individual es manejable en GPU de consumo, pero no se confirma el tamano exacto por checkpoint.
- GPU recomendadas: no disponible. Al ser un modelo de senal ECG de un solo paso, es probable que quepa en GPU de consumo tipo RTX 3060 o superiores, pero no hay datos confirmados.
- Cabe en GPU de consumo: probablemente si, sin confirmacion en la informacion disponible.
- Opciones de despliegue: los checkpoints estan en formato fairseq-signals, por lo que requieren el ecosistema fairseq y el codigo de `HeartWise-AI/DeepECG-SSL-finetune`; no hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de modelo).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | AUROC test | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| wcr_afib_5y_seeds (este) | no disponible | no aplica | 0,742-0,745 (semillas); 0,753 (media) | other | Hugging Face |
| heartwise/wcr_afib_5y | no disponible | no aplica | 0,742 | other | Hugging Face |
| Otros modelos de prediccion de FA a partir de ECG | no disponible | no aplica | no disponible | no disponible | no disponible |

La unica comparacion directa disponible es con el modelo original `heartwise/wcr_afib_5y`, del que estas replicas son copias con distinta semilla. No se dispone de datos de otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo de investigacion clinica: no se documenta validacion regulatoria ni uso diagnostico; no debe emplearse para decision clinica sin evaluacion adicional.
- Riesgo de sesgo de cohorte: entrenado sobre una unica cohorte (MHI), sin informacion sobre diversidad demografica ni validacion externa en otras poblaciones.
- Variabilidad entre semillas no trivial: entre el 26 % y el 32 % de los ECG cambian de tertil de riesgo entre pares de modelos, lo que limita la estabilidad de la estratificacion individual.
- AUPRC bajo (0,30-0,33) dada la baja prevalencia de eventos, lo que implica una tasa alta de falsos positivos en cribado.
- Licencia "other" sin terminos detallados en la informacion disponible: es necesario revisar el texto completo de la licencia antes de cualquier uso comercial.
- Formato de pesos especifico (fairseq-signals) que limita la portabilidad y requiere el codigo del proyecto para la inferencia.
- No es un modelo de lenguaje: no procesa texto, no soporta tool calling ni agentes, y no tiene capacidades multilingues.
- Sin datos publicados sobre cuantizacion ni sobre rendimiento en hardware de consumo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/heartwise/wcr_afib_5y_seeds
- Modelo original: https://huggingface.co/heartwise/wcr_afib_5y
- Codigo de ajuste fino: https://github.com/HeartWise-AI/DeepECG-SSL-finetune
