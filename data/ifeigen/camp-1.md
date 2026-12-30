# ifeigen/camp-1

## Resumen

CaMP-1 (Cancer Metastasis Predictor 1) es un transformer de biomarcadores multi-ómicos de 25.639.986 parámetros desarrollado por Immanuel A. Garibaldi (ORCID 0009-0007-9210-6599) para predecir riesgo de metástasis y colonización de órganos a partir de perfiles moleculares de pacientes oncológicos. Se distribuye bajo licencia AGPL-3.0 y está diseñado exclusivamente para investigación, sin validación clínica.

El modelo se evaluó en un benchmark pre-registrado de 8 modelos sobre 18 cohortes públicas de oncología, con 34.618 perfiles tokenizados (34.130 pacientes y 488 líneas celulares preclínicas). Incluye un backbone preentrenado de forma auto-supervisada de 24.750.124 parámetros, un ensamble supervisado de 5 semillas para supervivencia y una cabeza congelada de organotropismo de 889.862 parámetros. La latencia en CPU para un paciente individual es de 151,06 ms.

Su relevancia radica sobre todo en la transparencia metodológica: el autor publica explícitamente resultados negativos (8 de 9 hipótesis de superioridad falsadas y 1 parcial-inconclusa). CaMP-1 alcanza una calibración destacable (ECE 0,0116-0,0274) pero rinde por debajo de baselines tabulares como LightGBM y TabPFN v2 en varias tareas, y cae cerca del azar (AUC 0,4824) en cohortes externas de microarray sin datos clínicos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (codificador de biomarcadores multi-ómicos) |
| Parametros totales | 25.639.986 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no es un modelo de lenguaje natural) |
| Licencia | AGPL-3.0 |
| Formato de pesos | PyTorch (.pt) |
| Backbone preentrenado | 24.750.124 parametros (`checkpoints/6A-2_core_ssl.pt`) |
| Cabeza de organotropismo | 889.862 parametros (`checkpoints/6B-tropism-s{0..4}_tropism_frozen.pt`) |
| Checkpoint unfused-trunk | 25.639.986 parametros (`checkpoints/6B-tropism-forked_tropism_forked.pt`) |
| Tamano del repo | 1.2 GB |
| Latencia CPU (1 paciente) | 151.06 ms |

## Arquitectura y entrenamiento

CaMP-1 sigue una arquitectura transformer orientada a datos multi-ómicos: perfiles moleculares tokenizados que se procesan como secuencias para producir predicciones de supervivencia y colonización de órganos. El backbone se preentrenó de forma auto-supervisada durante 100 épocas sobre 17.387 perfiles de las cohortes SCAN-B, TCGA, METABRIC y CPTAC-2, superando el colapso de representación (eRank ratio 0,968-0,980).

Sobre ese backbone se entrenaron tres cabezas: supervivencia (5 semillas, cohortes permisivas), organotropismo con tronco congelado (5 semillas, datos de MSK-MET bajo CC BY 4.0) y una ablación de tronco sin congelar (checkpoint fork del fold 0). El paquete incluye `repro.json` con un manifiesto SHA-256 de reproducibilidad y `camp1_parity_latency_report.json` con un informe de paridad con `strict=True` y latencia en CPU. No se informa del número de tokens de entrenamiento ni del uso de RLHF o DPO.

## Capacidades

- Predicción de riesgo de metástasis a partir de perfiles multi-ómicos de pacientes oncológicos.
- Predicción de colonización de órganos concretos (organotropismo) en tareas específicas sobre MSK-MET.
- Estimación de supervivencia supervisada mediante ensamble de 5 semillas.
- Calibración probabilística fina (ECE 0,0116-0,0274 en la tarea de riesgo metastásico).
- Inferencia en CPU con latencia de 151,06 ms por paciente.
- No soporta generación de texto, tool calling, agentes ni capacidades multimodales: el modelo no es de lenguaje natural.

## Casos de uso

- **Análisis exploratorio de cohortes genómicas:** CaMP-1 puede ejecutarse sobre perfiles de expresión/ómica de pacientes para obtener estimaciones de riesgo metastásico con calibración probabilística verificada (ECE 0,0116-0,0274), útil en fases tempranas de investigación como componente de análisis secundario.
- **Priorización de genes en estudios in silico:** la caja de herramientas incluye ablaciones de rutas metabólicas y análisis de impacto génico, apropiados para generar hipótesis en ensayos de agentes biológicos antes de validación experimental.
- **Reproducción de resultados en investigación:** el paquete incluye un manifiesto SHA-256 (`repro.json`) y una clase unificada `CaMP1` con verificación de coincidencia de tronco (`verify_trunk_match=True`), lo que facilita la reproducción exacta de experimentos por terceros.
- **Evaluación de modelos tabulares en oncología:** dado que el preprint documenta baselines comparativos (LightGBM, P-NET, NeuralFineGray, TabPFN v2), el conjunto puede emplearse como referencia reproducible al diseñar nuevos benchmarks de supervivencia y metástasis.
- **Análisis de organotropismo en cohorts específicas:** la cabeza de organotropismo carga de forma independiente del backbone, por lo que puede combinarse con otros clasificadores para tareas de colonización órgano-específica cuando los datos se asemejen a MSK-MET.
- **Docencia y estudios metodológicos de HARKing:** el disclosure explícito de resultados falsados convierte al paquete en un caso de estudio útil para formación sobre diseño pre-registrado en bioinformática y sobre por qué las métricas de AUC pooled pueden ser engañosas en datos heterogéneos.

## Benchmarks y rendimiento

Resultados extraídos del preprint del autor (AUC/AUROC salvo indicación):

| Tarea | Datos / Cohortes | CaMP-1 | Baseline destacado |
|---|---|---|---|
| Riesgo metastásico Q1 (5-fold OOF interno, n = 15.448) | METABRIC | 0.6517 | No citado por tarea |
| Riesgo metastásico Q1 | SCAN-B | 0.7202 | No citado por tarea |
| Riesgo metastásico Q1 | TCGA | 0.6656 | LightGBM 0.7412 |
| Riesgo metastásico Q1 (externas GEO microarray, n = 2.985) | 11 cohortes sin datos clínicos | 0.4824 (pooled) | No citado |
| Organotropismo Q2 (MSK-MET, n = 13.085) | 4 órganos core | 0.5345-0.5520 | LightGBM 0.5529-0.5903; TabPFN v2 0.5425-0.5851; LineagePrior 0.5000 |
| Organotropismo Q2 (Strict-LOCO, n = 10.793) | 10 cánceres no vistos | AUROC mediana 0.5245 | No citado |
| Grounding biológico Q3 | Zero-shot MetMap 500 | 0/4 órganos; All-5 rho = 0.152 (q = 0.055) | No disponible |
| Grounding biológico Q3 | Ablación de rutas | 0/71 | No disponible |
| Grounding biológico Q3 | DepMap 24Q4 (n = 409) | 0/17.548 hits génicos (FDR < 0,05) | No disponible |
| Calibración | Riesgo metastásico Q1 | ECE 0,0116-0,0274 | No disponible |
| Colapso de representación | Pretraining SSL (17.387 perfiles) | eRank ratio 0,968-0,980 | No disponible |

Resultado global declarado: 8 de 9 hipótesis de superioridad falsadas, 1 parcial-inconclusa. Surveilliance DCA positiva en 2 de 4 órganos core.

## Requisitos de hardware

- **VRAM para inferencia:** no se proporciona un dato explícito, pero con 25,6 M de parámetros en FP32 el modelo ocupa aproximadamente 100 MB en memoria, y menos en cuantizaciones o medias precisiones (no documentadas).
- **GPU recomendadas:** no indicadas por el autor; cualquier GPU consumer contemporánea (RTX 3060 o superior) resulta sobrada por tamaño. La inferencia por paciente en CPU es viable (151,06 ms según el informe de latencia).
- **Encaje en GPU consumer:** sí, por tamaño de parámetros; no hay benchmarks de throughput en GPU publicados.
- **Opciones de despliegue:** carga directa en PyTorch mediante la clase `CaMP1` del repositorio (`src/models/camp1_transformer.py`) y `huggingface_hub`. No se documenta soporte en vLLM, llama.cpp, Ollama ni TGI (no son aplicables a un modelo de este tipo).
- **Latencia:** 151,06 ms por paciente en CPU, según `camp1_parity_latency_report.json`. No se publica throughput en GPU ni en lotes.

## Comparativa con modelos similares

Los baselines comparados en el preprint corresponden a modelos tabulares y de supervivencia clásicos aplicados sobre los mismos datos, no a transformers multi-ómicos públicos de los que el autor aporte especificaciones.

| Modelo | Parámetros | Contexto | Rendimiento Q1 (TCGA) | Rendimiento Q2 (MSK-MET, rango) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| CaMP-1 | 25.639.986 | no disponible | 0.6656 | 0.5345-0.5520 | AGPL-3.0 | Hugging Face (ifeigen/camp-1) |
| LightGBM (baseline) | No aplica (gradient boosting) | No aplica | 0.7412 | 0.5529-0.5903 | MIT (referencia) | Librería pública |
| TabPFN v2 (baseline) | no disponible | In-context (no aplica) | No citado | 0.5425-0.5851 | No disponible | No disponible en esta ficha |
| LineagePrior (baseline trivial) | No aplica | No aplica | No aplica | 0.5000 | No disponible | Implementación en el repositorio |
| P-NET / NeuralFineGray | No disponible | No aplica | Superan a CaMP-1 en TCGA (0,7412 LightGBM; datos de P-NET no citados numéricamente) | No disponible | No disponible | Implementación en el repositorio |

## Limitaciones y advertencias

- **Uso clínico restringido:** la model card indica explícitamente "Clinical Scope: Research Use Only. Not validated for clinical decision-making".
- **Rendimiento por debajo de baselines tabulares:** en TCGA, CaMP-1 (0,6656) queda por detrás de LightGBM (0,7412); en MSK-MET queda por detrás de LightGBM y TabPFN v2 en los 4 órganos core, y TabPFN v2 logra DCA positiva en los 4 frente a 2 de CaMP-1.
- **Colapso en cohortes externas:** AUC pooled de 0,4824 en 11 cohortes GEO de microarray sin datos clínicos, prácticamente al azar.
- **Generalización a cánceres no vistos:** mediana de AUROC 0,5245 en Strict-LOCO sobre 10 cánceres no vistos.
- **Falta de grounding biológico:** zero-shot MetMap 500 (0/4 órganos coincidentes; rho total = 0,152, q = 0,055), ablación de rutas 0/71 y DepMap 24Q4 0/17.548 hits génicos a FDR < 0,05.
- **Resultados negativos declarados:** 8 de 9 hipótesis de superioridad falsadas; no debe interpretarse este modelo como una mejora demostrada del estado del arte.
- **Licencia AGPL-3.0:** copyleft fuerte; cualquier uso en red o distribución de derivados obliga a liberar el código bajo la misma licencia. Los pesos de los checkpoints de MSK-MET se declaran bajo CC BY 4.0 y deben tratarse de forma separable.
- **Sin información sobre sesgos demográficos:** no se documentan análisis de equidad ni de sesgo por etnia, sexo o cohorte.
- **Sin contexto, idiomas ni cuantizaciones:** no aplica para un modelo no lingüístico, pero no se publican datos sobre longitud de contexto/ventana de secuencia.
- **Riesgo de sobreestimación en datos propios:** los resultados Q1 positivos principales provienen de 5-fold OOF interno dentro de las mismas cohortes de entrenamiento; la validación externa es la que degrada el rendimiento.

## Enlaces

- Hugging Face: https://huggingface.co/ifeigen/camp-1
- Repositorio de código: https://github.com/ifeigen/camp-1
- Preprint Zenodo (DOI): https://doi.org/10.5281/zenodo.25775465
- ORCID del autor: https://orcid.org/0009-0007-9210-6599
