# cansucavuldak/IZ-Turkish-AML-Intelligence-Benchmark

## Resumen

IZ es un benchmark de investigacion, no un modelo generativo entrenado. Lo publica Cansu Cavuldak como investigadora independiente y evalua la fiabilidad de modelos de lenguaje en la deteccion de blanqueo de capitales (AML) sobre transacciones sinteticas en turco. El repositorio contiene el pipeline experimental, los resultados, las figuras y el manuscrito asociado, con un modelo tabular LightGBM como referencia y varios LLM de Qwen2.5 como objeto de estudio.

La version v2 (noviembre de 2026) reejecuta el pipeline completo en un unico cuaderno con 30 caracteristicas, validacion temporal y un benchmark de LLM equilibrado (100 casos AML y 400 normales) con intervalos de confianza bootstrap al 95 %. El hallazgo principal es que los LLM pequenos (Qwen2.5-3B y 7B Instruct) son detectores AML debiles por si solos: alcanzan una precision media (AP) de 0,30-0,33 frente a 0,93 del LightGBM, y cuando se les proporciona la puntuacion del modelo tabular tienden a reflejarla (sesgo de automatizacion) sin aportar senal adicional.

El interes actual del recurso es metodologico: propone una forma reproducible de auditar consistencia de decisiones y fiabilidad de explicaciones generadas por LLM en un dominio regulado, con salidas JSON estructuradas y deteccion automatica de numeros no fundamentados. El tamano del repositorio es de 0,0 GB, lo que sugiere que los artefactos pesados no estan alojados en el propio Hub.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No aplica (benchmark de evaluacion); incluye baseline LightGBM y evaluacion de Qwen2.5-3B/7B-Instruct |
| Parametros totales | No disponible (no es un modelo unico; los LLM evaluados son Qwen2.5-3B y Qwen2.5-7B) |
| Parametros activos | No aplica |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 4-bit para los LLM evaluados |
| Idiomas soportados | Turco (tr) |
| Licencia | other |
| Formato de pesos | No disponible (el repo no aloja pesos; contiene artefactos de evaluacion en Markdown, PNG y PDF) |

## Arquitectura y entrenamiento

El repositorio no define una arquitectura de red neuronal propia. El componente predictivo principal es un modelo de gradient boosting (LightGBM) entrenado sobre 30 caracteristicas derivadas de transacciones sinteticas del dataset IBM AML, con particion cronologica 70/15/15 y umbral de alerta fijado en validacion para un presupuesto del 1 % de alertas. Las caracteristicas nuevas de la v2 capturan tipologias AML concretas: pass-through (entrada y salida rapida de fondos), fan-in hacia receptores, fan-out hacia receptores nuevos y montos normalizados a USD.

Sobre ese baseline se evaluan Qwen2.5-3B-Instruct y Qwen2.5-7B-Instruct en cuantizacion 4-bit con decodificacion determinista y salida JSON con una puntuacion de riesgo de 0 a 100. Se comparan dos modos: solo datos y con la puntuacion LightGBM mas los principales drivers SHAP incluidos en el prompt. El conjunto de prueba del benchmark LLM son 500 transferencias del periodo de test muestreadas de forma independiente de las puntuaciones del modelo (100 AML, 400 normales). No se documenta entrenamiento por RLHF ni ajuste fino de los LLM; se usan tal cual en inferencia.

## Capacidades

- Evaluacion de deteccion AML sobre transacciones sinteticas en turco con modelo tabular LightGBM.
- Benchmark de LLM en dos modos (solo datos y con puntuacion del modelo tabular mas drivers SHAP).
- Salida JSON estructurada con puntuacion de riesgo 0-100 y decision binaria.
- Auditoria de consistencia decision-puntuacion (99,6-100 % de consistencia en v2 frente a 10,8 % de decisiones contradictorias en v1 con texto libre).
- Deteccion automatica de numeros no presentes en la entrada dentro de las justificaciones (0-12,5 % en v2).
- Analisis de intervalos de confianza bootstrap al 95 % para AP, precision y recall.
- Prueba automatica de fuga de datos (leakage) por fuerza bruta (300 transferencias x 4 caracteristicas, 0 discrepancias).
- No incluye capacidades de vision, audio, tool calling ni agentes; el alcance es exclusivamente evaluacion AML en turco.

## Casos de uso

- Auditoria de fiabilidad de LLM en cumplimiento normativo: usar el pipeline para medir si un LLM produce decisiones consistentes con su propia puntuacion de riesgo antes de integrarlo en un flujo de revision de operaciones sospechosas.
- Evaluacion de sesgo de automatizacion: comparar el comportamiento del LLM con y sin la puntuacion del modelo tabular para detectar si el modelo se limita a replicar la senal recibida en lugar de aportar analisis propio.
- Investigacion academica en NLP financiero en turco: reutilizar el diseno experimental (particion temporal, intervalos bootstrap, muestra equilibrada) como plantilla para estudios similares en otros idiomas.
- Desarrollo de sistemas hibridos: emplear los resultados publicados (AP 0,935 del hibrido frente a 0,934 del LightGBM solo) como evidencia de que la combinacion no aporta ganancia significativa y evitar invertir en esa via sin validacion previa.
- Validacion de salidas estructuradas: usar el esquema JSON y la metrica de consistencia decision-puntuacion como referencia para disenar prompts en produccion que reduzcan contradicciones.
- Deteccion de alucinaciones numericas: aplicar la tecnica de coincidencia automatica de numeros en justificaciones para filtrar explicaciones que citan cifras no presentes en la entrada.
- Formacion y docencia: utilizar el manuscrito y las figuras como material didactico sobre limitaciones de LLM en dominios regulados.

## Benchmarks y rendimiento

Modelo tabular (conjunto de test: 115.924 transferencias, 1.395 AML; umbral para 1 % de alertas):

| Modelo | ROC-AUC [IC 95 %] | AP [IC 95 %] | Recall @1 % alertas | Precision @1 % alertas |
|---|---|---|---|---|
| v1 baseline (7 caracteristicas) | 0,925 [0,920-0,931] | 0,396 [0,373-0,422] | 0,424 | 0,329 |
| v2 (30 caracteristicas, ajustado) | 0,982 [0,979-0,984] | 0,783 [0,761-0,801] | 0,778 | 0,513 |

Benchmark LLM (500 transferencias: 100 AML, 400 normales; baseline aleatorio AP = 0,20):

| Sistema | AP [IC 95 %] | Precision | Recall | AML perdidos por LightGBM que el LLM detecto |
|---|---|---|---|---|
| LightGBM v2 | 0,934 [0,897-0,964] | 0,963 | 0,78 | — |
| Qwen2.5-3B, solo datos | 0,334 [0,263-0,409] | 0,462 | 0,48 | 5 / 22 |
| Qwen2.5-7B, solo datos | 0,296 [0,235-0,370] | 0,494 | 0,40 | 2 / 22 |
| Qwen2.5-3B, con puntuacion LightGBM | 0,800 [0,730-0,861] | 0,974 | 0,76 | 0 / 22 |
| Qwen2.5-7B, con puntuacion LightGBM | 0,760 [0,684-0,827] | 1,000 | 0,68 | 0 / 22 |
| Hibrido LightGBM + Qwen2.5-7B (media de rangos) | 0,935 [0,899-0,964] | — | — | — |

Resultados de la version v1 (subconjunto seleccionado con solo 5 casos AML positivos; no comparables directamente con el baseline): precision LLM 5,56 %, recall 20,00 %, 54 de 500 decisiones contradictorias (10,8 %), 311 explicaciones marcadas examinadas.

## Requisitos de hardware

- El repositorio no aloja pesos; los requisitos corresponden a los LLM evaluados (Qwen2.5-3B y 7B en 4-bit) y al baseline LightGBM.
- Qwen2.5-7B-Instruct en 4-bit requiere aproximadamente 5-6 GB de VRAM; Qwen2.5-3B-Instruct en 4-bit, aproximadamente 2,5-3 GB.
- Ambos caben en GPU de consumo: RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4090 24 GB. Para el 7B en precision completa (fp16) se recomienda A100 40 GB o H100 para lotes grandes.
- LightGBM se ejecuta en CPU sin GPU dedicada; el entrenamiento sobre 772.652 transacciones es viable en una maquina de sobremesa.
- Opciones de despliegue para los LLM: llama.cpp, Ollama, vLLM y TGI. Para el baseline tabular, LightGBM nativo o via ONNX.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Recurso | Tipo | Idioma | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| IZ Turkish AML Intelligence Benchmark | Benchmark de evaluacion | Turco | No aplica (evalua Qwen2.5-3B/7B) | No disponible | other | Hugging Face, repo de 0,0 GB |
| Qwen2.5-3B-Instruct | LLM generativo | Multilingue | 3B | 32K (segun model card oficial) | Apache 2.0 (segun model card oficial) | Hugging Face |
| Qwen2.5-7B-Instruct | LLM generativo | Multilingue | 7B | 128K (segun model card oficial) | Apache 2.0 (segun model card oficial) | Hugging Face |
| IBM AML (dataset sintetico) | Dataset | Ingles (sintetico) | No aplica | No aplica | No disponible | Fuente original de las transacciones |

No se identifican en la informacion proporcionada otros benchmarks AML en turco comparables directamente.

## Limitaciones y advertencias

- El dataset IBM AML es sintetico; los resultados no se trasladan directamente a datos bancarios reales.
- El benchmark LLM contiene solo 100 casos AML; las estimaciones puntuales deben leerse junto con sus intervalos de confianza.
- En esta muestra LightGBM genero solo 3 falsas alarmas, por lo que no se puede evaluar de forma fiable el filtrado de falsos positivos por parte del LLM.
- La deteccion de numeros no fundamentados es coincidencia automatica de cifras; no verifica afirmaciones cualitativas.
- El pipeline completo no ha sido reproducido de forma independiente de extremo a extremo.
- La licencia es "other" sin texto de licencia visible en la informacion proporcionada; es necesario consultar el repositorio antes de cualquier uso comercial.
- El modelo esta en estado experimental y el manuscrito es un borrador no publicado.
- Riesgo de sesgo de automatizacion demostrado: con la puntuacion LightGBM en el prompt, los LLM no detectaron ninguno de los 22 casos AML que el modelo tabular paso por alto.
- No se documentan sesgos demograficos ni linguisticos especificos; el alcance es exclusivamente turco.
- El repositorio no contiene pesos de modelo, por lo que no es desplegable como sistema de inferencia por si mismo.

## Enlaces

- Hugging Face: https://huggingface.co/cansucavuldak/IZ-Turkish-AML-Intelligence-Benchmark
- Informe v2: v2/IZ_v2_results.md (dentro del repositorio)
- Artefactos v2: v2/ (dentro del repositorio)
- Manuscrito (PDF): papers/IZ_Turkish_AML_Intelligence_Benchmark_Cansu_Cavuldak_Manuscript.pdf
- Manuscrito (Markdown): papers/IZ_Turkish_AML_Intelligence_Benchmark_Cansu_Cavuldak_Manuscript.md
- Resultados del benchmark: results/benchmark_results.md
- Figura de deteccion: results/iz_detection_results.png
- Figura de fiabilidad de explicaciones: results/iz_explanation_reliability.png
- Figura de inferencia selectiva: results/iz_selective_inference.png
- Curvas precision-recall v1 vs v2: v2/figures/iz_v2_pr_curves.png
- Importancia de caracteristicas (SHAP): v2/figures/iz_v2_shap_importance.png
- Benchmark LLM (AP con IC 95 %): v2/figures/iz_v2_llm_benchmark_ap.png
- Fiabilidad de salida LLM: v2/figures/iz_v2_llm_reliability.png
