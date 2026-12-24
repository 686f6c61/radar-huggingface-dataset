# gschottlender/graphmatch-bioactivity-models

## Resumen

GraphMatch Bioactivity es un repositorio de artefactos versionados que contiene checkpoints preentrenados de GraphMatch, una familia de redes neuronales de grafos (GNN) orientada a la prediccion de bioactividad compartida entre pares de moleculas para cribado virtual. Lo desarrolla el autor gschottlender y se distribuye como almacen de modelos y datos de evaluacion congelados para reproducir experimentos de validacion leave-one-protein-out (LOPO) sobre 25 proteinas retenidas.

El modelo no recibe secuencias de proteinas en inferencia: estima si dos ligandos comparten actividad frente a un mismo objetivo a partir de sus grafos moleculares. El repositorio incluye registros de modelos (44 checkpoints individuales elegibles y 10 ensambles de familia), conjuntos de test balanceados 1:1 y desbalanceados 1:100, vectores de prediccion congelados, analisis SHAP y vectores de percentiles de referencia. Ocupa 1,1 GB.

Su relevancia ahora radica en la reproducibilidad: el proyecto separa explicitamente pesos, datos de entrenamiento y conjuntos de evaluacion, y publica hashes de checkpoints para que los resultados del paper puedan regenerarse sin reentrenar. La licencia de los pesos y datos no esta declarada en el repositorio; el codigo fuente del proyecto es MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal de grafos (GNN) sobre grafos moleculares; no disponible el detalle de capas y mecanismo de agregacion |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (entrada basada en grafos moleculares, no en tokens de texto) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no aplica (modelo quimico, sin procesamiento de lenguaje natural) |
| Licencia | no disponible en el repo; el codigo fuente del proyecto es MIT, los pesos y datos heredan las condiciones de las fuentes originales |
| Formato de pesos | Checkpoints empaquetados en `graphmatch-bioactivity-models-v1.tar.gz`; no disponible el formato interno concreto |

## Arquitectura y entrenamiento

GraphMatch se basa en una red neuronal de grafos que opera sobre representaciones de moleculas derivadas de RDKit. El modelo aprende una funcion de puntuacion sobre pares de moleculas para estimar bioactividad compartida, sin acceder a la secuencia de la proteina diana durante la inferencia. El repositorio no detalla el numero de capas, dimensiones de embedding, funcion de agregacion ni el numero de tokens o ejemplos de entrenamiento.

El protocolo de evaluacion es leave-one-protein-out sobre 25 proteinas retenidas: para cada familia y proteina retenida se publica el test 1:1 original y un test ampliado 1:100 con 100 pares negativos putativos por par positivo. Los tests ampliados conservan los pares 1:10 originales y anaden 90 negativos por positivo. Los umbrales almacenados en los checkpoints LOPO se seleccionaron sobre validacion, no sobre las etiquetas de test. Se incluyen ademas controles de truncacion, librerias de casos de estudio, analisis SHAP y vectores de percentiles calculados a partir de 100.000 pares de control por ensamble de familia (con filtro Morgan Tanimoto < 0,40 y muestreo estratificado por objetivo, semilla 10). Los detalles de entrenamiento (funcion de perdida, regimen de optimizacion, composicion del dataset) no estan disponibles en la informacion proporcionada.

## Capacidades

- Prediccion de bioactividad compartida entre pares de moleculas mediante puntuacion de pares sobre grafos moleculares.
- Cribado virtual de librerias quimicas: ranking de candidatos frente a ligandos de referencia catalogados.
- Evaluacion LOPO por familia y proteina retenida, con checkpoints especificos para cada objetivo.
- Puntuacion por percentil relativo respecto a una distribucion de referencia de negativos putativos, mediante `--scoring percentile` en la CLI.
- Ensambles por familia (10 ensambles) que promedian la puntuacion sigmoide por par entre sus miembros.
- Explicabilidad mediante analisis SHAP y oclusion de caracteristicas (descriptores congelados en `shap_analysis/v1`).
- Flujo reproducible de evaluacion (`reproducibility/run_all.py`) que regenera metricas sin reentrenar.
- No soporta generacion de texto, tool calling, agentes, vision ni capacidades multilingues.

## Casos de uso

- Cribado virtual de librerias de compuestos: se puntuan pares formados por un ligando de referencia con actividad conocida y cada compuesto candidato de la libreria, y se ordena por score o percentil para priorizar sintesis. Es adecuado porque el modelo no requiere la estructura de la proteina diana, solo los grafos moleculares.
- Priorizacion de compuestos sin estructura cristalografica resuelta: al no necesitar secuencia de proteina en inferencia, permite explorar objetivos donde solo existe un ligando activo conocido.
- Reproduccion de experimentos del paper: usando el manifiesto `evaluation/v2/manifest.json`, los hashes de checkpoint y `run_all.py` se regeneran las metricas reportadas sin reentrenar, util para revision por pares.
- Analisis de sesgo y trazabilidad de datos: los manifiestos de evaluacion, checksums y vectores congelados permiten auditar exactamente que datos y pesos produjeron cada cifra.
- Calibracion relativa de rankings: con `--scoring percentile` se obtiene la proporcion de scores de referencia estrictamente inferiores al score bruto de un par, util para comparar posiciones de candidatos dentro de una misma libreria.
- Estudios de explicabilidad de modelos quimicos: el paquete SHAP e oclusion permite analizar que descriptores contribuyen a la prediccion, como material de perfilado de comportamiento del modelo.
- Deteccion de falsos positivos putativos: los tests 1:100 permiten medir el comportamiento del modelo frente a un ratio de negativos mucho mayor que el habitual en cribado real.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El repositorio contiene los vectores de prediccion congelados, controles de truncacion y tablas de verificacion necesarios para regenerar las metricas del paper, pero los valores numericos no aparecen en la model card.

## Requisitos de hardware

- VRAM estimada: no disponible. El repositorio pesa 1,1 GB, pero incluye 44 checkpoints individuales, 10 ensambles, conjuntos de evaluacion y analisis SHAP, por lo que el tamano de un checkpoint individual no es deducible.
- GPU recomendadas: no disponibles; al tratarse de una GNN sobre grafos moleculares, la inferencia por lotes pequenos puede ejecutarse en CPU, aunque no hay datos publicados de latencia.
- Encaje en GPU de consumo: no disponible, sin datos de parametros ni de memoria por checkpoint.
- Opciones de despliegue: descarga y ejecucion mediante la CLI `graphmatch-bioactivity` (`predict` y `predict-smi`) del repositorio de GitHub; no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

En la informacion proporcionada solo se menciona GNN-MA como modelo de comparacion, distribuido unicamente como scores de prediccion (no como pesos), y usado en la figura 1 y en la comparativa GNN-MA del paper. No hay datos de parametros, contexto ni licencia para establecer una tabla comparativa.

| Modelo | Tipo | Pesos disponibles | Parametros | Licencia | Datos en la informacion disponible |
|---|---|---|---|---|---|
| GraphMatch Bioactivity | GNN sobre grafos moleculares | Si (checkpoints versionados) | no disponible | no disponible | Repositorio de 1,1 GB con 44 checkpoints y 10 ensambles |
| GNN-MA | no disponible | No (solo scores de prediccion) | no disponible | no disponible | Referenciado como comparacion con GraphMatch-CA sobre 24 objetivos |

## Limitaciones y advertencias

- GraphMatch estima bioactividad compartida de pares de moleculas; no recibe secuencia de proteina durante la inferencia, por lo que no debe interpretarse como un predictor de union directa.
- Los pseudo-negativos, registros de bioactividad y pares derivados heredan los sesgos y restricciones de licencia de las fuentes originales.
- La atencion y la oclusion explican el comportamiento del modelo, pero no constituyen prueba de un farmacoforo ni de un modo de union fisico.
- Los percentiles de los 44 checkpoints individuales se calcularon sobre los negativos putativos de su propio test 1:100 LOPO y son descriptivos: no deben usarse para seleccionar umbrales en ese mismo benchmark.
- El percentil describe rango relativo; no estima probabilidad de union.
- Los umbrales de los checkpoints LOPO se seleccionaron sobre validacion, no sobre etiquetas de test; aplicar los modelos con otros umbrales cambia el punto de operacion y puede inflar metricas.
- El test ampliado 1:100 evalua 100 negativos putativos por positivo; la proporcion de clases se refiere a pares moleculares y puede no reflejar el desbalance real de un cribado.
- Los conjuntos de evaluacion deben mantenerse separados de los datos de entrenamiento; mezclarlos invalida las metricas.
- Licencia de pesos y datos no declarada en el repositorio; consultar la documentacion del proyecto antes de redistribuir o usar comercialmente.
- Se requiere usar el checkpoint cuya familia y proteina retenida coincidan con el conjunto de test.
- La comparativa con GNN-MA solo puede hacerse sobre scores, ya que GNN-MA no se distribuye como pesos.

## Enlaces

- Hugging Face: https://huggingface.co/gschottlender/graphmatch-bioactivity-models
- Repositorio GitHub: https://github.com/gschottlender/graphmatch_bioactivity
- Datasets (CLI del proyecto): `graphmatch-bioactivity datasets list` y `graphmatch-bioactivity datasets download --family PF00069 --protein P28482`
