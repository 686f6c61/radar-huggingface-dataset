# ai-for-data/inpriora

## Resumen

Inpriora es un modelo fundacional para datos tabulares desarrollado por Ant Group, disenado tanto para clasificacion como para regresion. A diferencia de los modelos de lenguaje, Inpriora no genera texto: aprende en contexto (in-context learning) sobre tablas, de modo que `fit` prepara el contexto de entrenamiento y `predict` o `predict_proba` ejecutan pasadas hacia delante sin actualizaciones de gradiente. El modelo se entrena integramente con datos sinteticos.

La relevancia de Inpriora reside en su enfoque para el aprendizaje tabular sin reentrenamiento: codifica las celdas con caracteristicas de Fourier adaptativas y aplica un ranking dentro de cada columna del contexto, capturando tanto patrones numericos como el orden relativo de los valores. Su arquitectura ICL de doble rama procesa las filas de contexto y de consulta con proyecciones de atencion separadas, permitiendo que cada una retenga la informacion adecuada a su rol.

El repositorio incluye dos checkpoints independientes, uno para clasificacion (118,03 M de parametros) y otro para regresion (121,11 M de parametros), ambos en formato safetensors y bajo licencia Apache 2.0. En la evaluacion oficial de TabArena, Inpriora se situa en el frente de Pareto tanto en Elo como en improvability frente al tiempo de inferencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con ICL de doble rama y atencion separada para contexto y consulta |
| Parametros totales | 118,03 M (clasificador) / 121,11 M (regresor) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo tabular, no linguistico) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

Inpriora es un modelo fundacional tabular con aprendizaje en contexto. Cada celda se codifica mediante caracteristicas de Fourier adaptativas y se rankea dentro de su columna de contexto, de forma que el modelo combina informacion numerica absoluta con el orden relativo de los valores. La arquitectura emplea dos ramas ICL con proyecciones de atencion independientes: una procesa las filas de contexto (entrenamiento) y otra las filas de consulta (prediccion), lo que permite a cada rama especializarse en su funcion.

El entrenamiento se realizo integramente sobre datos sinteticos, segun indica la model card. No se especifican en la informacion disponible el numero de tokens, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO (no aplicables en este dominio). La innovacion principal es el esquema de inferencia sin gradientes: `fit` prepara el contexto y `predict`/`predict_proba` ejecutan pasadas hacia delante, lo que elimina el reentrenamiento por tarea.

## Capacidades

- Clasificacion tabular: el checkpoint `classifier/` genera predicciones de clase y probabilidades via `predict` y `predict_proba`.
- Regresion tabular: el checkpoint `regressor/` estima valores continuos.
- Aprendizaje en contexto: no requiere ajuste fino ni actualizacion de pesos para nuevas tareas.
- Codificacion de caracteristicas numericas mediante Fourier adaptativo y ranking por columna.
- Procesamiento diferenciado de contexto y consulta gracias a la arquitectura de doble rama.
- Integracion con el ecosistema scikit-learn mediante las clases `InprioraClassifier` e `InprioraRegressor`.
- Soporte de aceleracion Triton en el paquete de inferencia (`inpriora[triton]`).
- No dispone de capacidades de generacion de texto, codigo, vision, audio, tool calling ni agentes.

## Casos de uso

- Prediccion de riesgo crediticio: el clasificador puede estimar probabilidades de impago sobre tablas de clientes con multiples variables numericas, usando `fit` sobre el historico y `predict_proba` sobre nuevos registros sin reentrenar.
- Scoring de clientes en banca y seguros: el regresor permite estimar primas o limites de credito a partir de datos tabulares historicos, aprovechando el aprendizaje en contexto para adaptarse a cada cartera.
- Deteccion de fraude transaccional: clasificacion binaria sobre caracteristicas tabulares de transacciones, con la ventaja de que el modelo no necesita ajuste por cada nuevo conjunto de datos.
- Prediccion de churn: clasificacion sobre tablas de clientes con variables de uso y facturacion, integrable en pipelines de scikit-learn existentes.
- Analitica de mantenimiento predictivo: regresion sobre lecturas de sensores y variables operativas para estimar vida util o tiempo hasta fallo.
- Prototipado rapido en ciencia de datos: al no requerir entrenamiento por tarea, sirve como baseline inmediato en competiciones y exploraciones sobre datasets tabulares.
- Evaluacion de modelos en entornos con recursos limitados: con ~120 M de parametros y pesos en safetensors, se puede desplegar en infraestructura modesta frente a alternativas de mayor tamano.

## Benchmarks y rendimiento

La model card indica que, en la evaluacion oficial de TabArena, Inpriora se situa en el frente de Pareto tanto en Elo como en improvability frente al tiempo de inferencia (mediana por cada 1000 muestras entre datasets). No se proporcionan cifras numericas concretas de MMLU, HumanEval, GSM8K ni de benchmarks tabulares estandar en la informacion disponible.

| Benchmark | Resultado |
|---|---|
| TabArena (Elo vs tiempo de inferencia) | En el frente de Pareto (sin cifras publicadas) |
| TabArena (improvability vs tiempo de inferencia) | En el frente de Pareto (sin cifras publicadas) |
| MMLU / HumanEval / GSM8K | no aplicable (modelo tabular) |

## Requisitos de hardware

- VRAM estimada: no disponible de forma oficial; con ~120 M de parametros, los pesos en precision completa ocupan del orden de 0,5 GB por checkpoint (1,0 GB el repositorio completo con ambos).
- GPU recomendadas: no especificadas; por tamano, cabe en GPUs consumer (RTX 3060, RTX 4090) y en aceleradores de datacenter (A100, H100) sin problema.
- Cabe en GPU consumer: si, dado el reducido numero de parametros.
- Opciones de despliegue: paquete oficial `inpriora` (con extra `triton`) instalable desde el repositorio de GitHub; integracion con scikit-learn. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplicables a un modelo tabular).
- Latencia y throughput: no disponibles; la model card referencia graficas de tiempo de inferencia en TabArena sin cifras concretas.

## Comparativa con modelos similares

No se dispone en la informacion proporcionada de datos de modelos tabulares comparables (parametros, contexto, rendimiento o licencia) para establecer una comparativa cuantitativa. La model card unicamente situa a Inpriora en el frente de Pareto de TabArena frente a otros metodos evaluados, sin detallar cuales ni sus metricas.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Inpriora (clasificador) | 118,03 M | no disponible | Apache 2.0 | Hugging Face + GitHub |
| Inpriora (regresor) | 121,11 M | no disponible | Apache 2.0 | Hugging Face + GitHub |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Modelo exclusivamente tabular: no procesa texto, imagenes ni audio, y no dispone de generacion de lenguaje.
- Entrenado integramente con datos sinteticos: el comportamiento sobre distribuciones reales muy alejadas de las sinteticas puede degradarse; no se documentan sesgos especificos.
- Riesgo de predicciones poco calibradas en dominios tabulares atipicos; no se publican estudios de calibracion.
- No se especifican la longitud de contexto soportada ni los limites de tamano de tabla, lo que dificulta planificar su uso en datasets muy anchos o con muchas filas.
- No hay informacion sobre cuantizacion ni sobre rendimiento en precision reducida.
- Licencia Apache 2.0: permite uso comercial, pero conviene conservar la atribucion y revisar el fichero LICENSE del repositorio.
- El proyecto es reciente (creado en noviembre de 2026) y con 0 descargas registradas en el momento de la consulta; la madurez del ecosistema y el soporte a largo plazo son inciertos.
- La evaluacion se limita a TabArena segun la model card; no hay benchmarks independientes publicados en la informacion disponible.

## Enlaces

- Hugging Face: https://huggingface.co/ai-for-data/inpriora
- Repositorio de codigo de inferencia: https://github.com/ai-for-data/inpriora
- Instalacion: `pip install "inpriora[triton] @ git+https://github.com/ai-for-data/inpriora.git"`
- Evaluacion TabArena: referenciada en la model card (graficas `docs/elo_inference_pareto.svg` y `docs/improvability_inference_pareto.svg` en el repositorio)
