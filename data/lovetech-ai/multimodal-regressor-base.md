# lovetech-ai/multimodal-regressor-base

## Resumen

`lovetech-ai/multimodal-regressor-base` es un encoder multimodal de 162,27 M de parámetros desarrollado por LoveTech AI, especializado en regresión tabular continua sobre tablas que combinan texto libre, variables numéricas y variables categóricas. Pertenece a la familia de encoders multimodales `A6_tri_k64` de LoveTech AI, que comparte arquitectura y API (`MultimodalTablePreprocessor`) con sus variantes clasificadoras de 35,7 M a 417,1 M de parámetros.

El modelo está ramificado de `multimodal-classifier-base` mediante un ajuste de 1.200 pasos que combina destilación HL-Gauss de 64 bins con distribuciones suaves OOF de LightGBM, orientado a objetivos continuos (precios, presupuestos, duraciones, demanda, scores de riesgo). Frente a un híbrido GBDT declara una mejora de +6,2 R² en N=1.000 y +10,5 R² en N=500.

Su relevancia actual radica en que ofrece un encoder multimodal nativo con soporte de hasta 7.991 tokens de texto y K ≤ 64 columnas tabulares nativas, licencia Apache-2.0 y un throughput declarado de 685 documentos/s en GPU (L=512, K=16), lo que lo sitúa como alternativa de producción a pipelines GBDT + TF-IDF sobre tablas reales con texto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `A6_tri_k64`: encoder transformer con `TriViewNumEncoder` (PLE-32 + sin/cos/sign-log10 + valor legible a 3 cifras significativas), splice en capas 11/22, Tabular Skip y FiLM; compresor Perceiver para K > 64 |
| Parametros totales | 162.265.180 (162,27 M) |
| Parametros activos | No aplica (arquitectura densa, no MoE) |
| Longitud de contexto | Hasta 7.991 tokens de texto con atención global completa; hasta K ≤ 64 columnas tabulares nativas (Perceiver si K > 64) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 (atribución requerida mediante fichero NOTICE) |
| Formato de pesos | safetensors (librería transformers, con custom_code) |

Metadatos adicionales del Hub: tamaño del repositorio 0,6 GB; 649 MB en fp32 y 325 MB en bf16 según la model card; 27 descargas y 0 likes; pipeline declarado `tabular-regression`.

## Arquitectura y entrenamiento

La arquitectura `A6_tri_k64` combina un backbone transformer de 162,27 M de parámetros con tres componentes diferenciales. En primer lugar, el `TriViewNumEncoder` codifica cada variable numérica desde tres vistas simultáneas: embeddings PLE-32, transformaciones sinusoidales (sin/cos/sign-log10) y el valor en formato legible de 3 cifras significativas. En segundo lugar, se aplican mecanismos de fusión entre texto y tabla mediante splice en las capas 11 y 22, conexiones de salto tabulares (`Tabular Skip`) y modulación FiLM. En tercer lugar, la cabeza de salida emplea regresión por distribución de 64 bins HL-Gauss, lo que permite entrenar objetivos continuos con pérdidas de clasificación multibin y permite también tareas binarias, multiclase, ordinales y multietiqueta.

No se dispone de datos sobre el volumen o composición del dataset de entrenamiento del backbone. La model card sí indica que el modelo se ramificó de `multimodal-classifier-base` y entrenó durante 1.200 pasos en una fase de *cooldown* para objetivos continuos, combinando la pérdida HL-Gauss de 64 bins con distribuciones suaves OOF de LightGBM a 4 pliegues y pesos mayores en las pérdidas numéricas de tipo MFM, ColSwap y Panel-CF. Tampoco se indica en la información disponible si hubo RLHF o DPO (no aplica habitualmente en este tipo de encoders discriminativos). La model card declara 0 datasets de entrenamiento no comerciales.

## Capacidades

- Generación de predicciones continuas mediante regresión de 64 bins HL-Gauss (precios, presupuestos, duraciones, daños, demanda, scores de riesgo).
- Clasificación binaria, multiclase, ordinal y multietiqueta en la misma arquitectura.
- Procesamiento conjunto de texto libre, variables numéricas y variables categóricas en una sola pasada.
- Modo `K = 0` de texto puro, compatible con escenarios sin columnas tabulares.
- Contexto de texto de hasta 7.991 tokens con atención global completa.
- Hasta 64 columnas tabulares nativas; compresión Perceiver para tablas más anchas.
- Codificación numérica en tres vistas (PLE-32, sin/cos/sign-log10 y valor legible).
- Capacidades multilingües: solo inglés.
- No dispone de tool calling, capacidades de agente, visión ni audio según la información disponible.

## Casos de uso

- Predicción de precios y valoraciones en marketplaces: el encoder procesa el título y descripción del anuncio junto con variables numéricas (superficie, antigüedad) y categóricas (barrio, tipo) para estimar un valor continuo, gracias a la regresión HL-Gauss de 64 bins.
- Estimación de presupuestos y costes en seguros o construcción: se alimentan descripciones textuales de siniestros o partidas junto con importes, plazos y categorías para predecir un coste escalar con alta R² numérica.
- Predicción de demanda y series de negocio: K ≤ 64 columnas numéricas y categóricas más notas textuales permiten estimar volúmenes continuos por producto o periodo.
- Scoring de riesgo en banca o alquiler: combinación de observaciones textuales (informes, incidencias) con metadatos numéricos para producir un score continuo o una clasificación ordinal derivada.
- Predicción de duraciones y tiempos de resolución: tickets de soporte o incidencias con descripción libre y campos tabulares (prioridad, departamento, SLA) para estimar horas de cierre.
- Enriquecimiento de pipelines GBDT existentes: la model card declara que el modelo gana a LightGBM en 25/29 tablas selladas (9/9 en regresión) y a LightGBM+TF-IDF en 23/29, por lo que puede sustituir la cabeza GBDT+TF-IDF manteniendo la API de tablas.
- Servicio de alta concurrencia en GPU: con 685 documentos/s en L=512 y K=16, es viable para apis de scoring en lote o tiempo casi real sobre tablas con texto.
- Despliegue en entornos sin GPU: con 4,9 documentos/s y 202,3 ms/documento en CPU (L=128), puede servir microservicios de bajo volumen o procesos batch nocturnos.

## Benchmarks y rendimiento

Resultados declarados por el autor del modelo (no verificados externamente, `verified: false`):

| Benchmark | Metrica | Valor |
|---|---|---|
| Sealed 29-Untouched-Table Real-World Multimodal Holdout (13 dominios) | Media en 29 tablas no vistas (N=1.000, 3 semillas) | 47,41 |
| Sealed 29-Untouched-Table Real-World Multimodal Holdout | F1 de clasificación (N=1.000) | 49,03 |
| Sealed 29-Untouched-Table Real-World Multimodal Holdout | R² de regresión (N=1.000) | 43,82 |
| Sealed 29-Untouched-Table Real-World Multimodal Holdout | Media en 29 tablas no vistas (N=500, 3 semillas) | 43,87 |
| All 31-Table (`LoveTech AI Sealed 31-Table Multimodal Suite`) | Media en 31 tablas (N=1.000, 3 semillas) | 45,87 |

Tasa de victorias declarada frente a baselines (N=1.000, 29 tablas no vistas):

| Baseline | Victorias de este modelo |
|---|---|
| LightGBM | 25/29 (9/9 en regresión) |
| LightGBM + TF-IDF | 23/29 |
| Híbrido GBDT de 4 pliegues | 19/29 |
| Text-only 150M | 17/29 |

Ganancia declarada frente a híbrido GBDT: +6,2 R² en N=1.000 y +10,5 R² en N=500. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible, dado que el modelo es un encoder discriminativo de tablas y texto, no un modelo generativo.

## Requisitos de hardware

- Peso de los pesos: 649 MB en fp32 y 325 MB en bf16 según la model card; tamaño del repositorio en el Hub 0,6 GB.
- VRAM estimada en inferencia: del orden de 1 a 2 GB en bf16 para lotes pequeños, más el overhead de activaciones según longitud de texto y número de columnas (valor orientativo no confirmado por la documentación disponible).
- GPU soportadas y throughput declarado: RTX 5090 en bf16 con K=16 y 2.608 / 685 / 123,5 documentos/s a L=128 / 512 / 2048 respectivamente. El resto de GPU no se detalla en la información disponible.
- Compatibilidad con GPU de consumo: cabe en cualquier GPU con más de 2 GB de VRAM (por ejemplo, RTX 3060 o superiores); no se especifica compatibilidad con GPU integradas.
- CPU: 202,3 ms/documento (4,9 documentos/s) a L=128 y K=16.
- Opciones de despliegue: librería `transformers` (el repositorio requiere `custom_code`), con API `MultimodalTablePreprocessor`. No se indica soporte explícito de vLLM, llama.cpp, Ollama ni TGI; al no publicarse pesos GGUF, llama.cpp y Ollama no serían utilizables sin conversión.
- Entorno de evaluación declarado: RTX 5090 con bf16; no se detallan versiones de CUDA, drivers ni librerías.

## Comparativa con modelos similares

| Modelo | Params activos | Sealed 29 (1k / 500) | Cls (1k) | Reg R² (1k) | GPU L=512, K=16 | CPU L=128, K=16 | Licencia |
|---|---|---|---|---|---|---|---|
| `multimodal-regressor-base` (este) | 162,3 M | 47,41 / 43,87 | 49,03 | 43,82 | 685 docs/s | 202,3 ms | Apache-2.0 |
| `multimodal-classifier-large` | 417,1 M | 49,02 / 45,02 | 50,51 | 45,69 | 293 docs/s | 441,9 ms | Apache-2.0 |
| `multimodal-classifier-base` | 162,3 M | 47,54 / 44,13 | 49,53 | 43,13 | 685 docs/s | 202,3 ms | Apache-2.0 |
| `multimodal-classifier-small` | 74,8 M | 47,28 / 43,27 | 49,10 | 43,24 | 1.335 docs/s | 83,6 ms | Apache-2.0 |
| `multimodal-classifier-tiny` | 35,7 M | 45,50 / 42,94 | 47,12 | 41,92 | 2.493 docs/s | 32,9 ms | Apache-2.0 |

Frente a los híbridos clásicos, el propio autor declara que este modelo supera a LightGBM en 25/29 tablas, a LightGBM+TF-IDF en 23/29 y al híbrido GBDT de 4 pliegues en 19/29. No se dispone de comparación con encoders tabulares multimodales de otros fabricantes en la información disponible.

## Limitaciones y advertencias

- Todos los resultados de benchmarks están marcados como no verificados (`verified: false`) y proceden de un conjunto de evaluación propio del autor (`LoveTech AI Sealed 31-Table Multimodal Suite`), no de benchmarks independientes.
- Los idiomas soportados se limitan al inglés; el rendimiento en castellano u otros idiomas no está documentado.
- Sesgos conocidos: no se documentan sesgos demográficos, geográficos ni de dominio en la información disponible, aunque el uso en scoring de riesgo sobre datos personales debería auditarse por cuenta del integrador.
- Riesgo de alucinación: al ser un modelo de predicción numérica y clasificación, el riesgo no es de generación inventada sino de sobreconfianza en predicciones fuera de la distribución de entrenamiento; no se aportan métricas de calibración ni intervalos de confianza.
- El repositorio requiere `custom_code` (`lovetech_multimodal_classifier`), lo que obliga a revisar el código importado antes del despliegue en entornos con controles de seguridad.
- Licencia Apache-2.0: permite uso comercial, pero exige atribución a través del fichero `NOTICE`.
- Restricción de anchura: K ≤ 64 columnas tabulares nativas; más columnas requieren el compresor Perceiver, de cuyo impacto en exactitud no se aportan datos.
- No se publican pesos GGUF ni soporte documentado para llama.cpp, Ollama, vLLM o TGI.
- Los benchmarks de la familia (por ejemplo, `multimodal-classifier-large`) muestran mejor R² con más parámetros; para el máximo rendimiento en regresión continua se recomienda revisar esa variante.
- No hay evidencia de versiones cuantizadas (INT8, 4 bits) ni de su degradación de rendimiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/lovetech-ai/multimodal-regressor-base
- Modelo base del que deriva: https://huggingface.co/lovetech-ai/multimodal-classifier-base
- Variante de mayor tamaño: https://huggingface.co/lovetech-ai/multimodal-classifier-large
- Variantes de menor tamaño: https://huggingface.co/lovetech-ai/multimodal-classifier-small y https://huggingface.co/lovetech-ai/multimodal-classifier-tiny
- Modelo solo texto de la familia: https://huggingface.co/lovetech-ai/text-classifier-large
- Fichero de atribución mencionado en la model card: https://huggingface.co/lovetech-ai/multimodal-regressor-base/blob/main/NOTICE
- Organización en Hugging Face: https://huggingface.co/lovetech-ai
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la información disponible.
