# ing-gdp-ai/connectome-wmh-gnn-rmdcp-gdp

## Resumen

`connectome-wmh-gnn-rmdcp-gdp` es una red neuronal de grafos (GNN) desarrollada por Giovanni Del Papa bajo la organizacion `ing-gdp-ai`, disenada para modelar la leucoencefalopatia vascular cronica (WMH) y la enfermedad de pequenos vasos cerebrales (CSVD) como un degrado continuo de la conductancia de los haces del conectoma estructural, en lugar de como un simple volumen lesional. El modelo actua como un surrogate rapido que predice cuatro metricas estructurales globales del grafo degradado: variacion porcentual de la eficiencia global, de la longitud caracteristica de camino, de la resistencia efectiva de Kirchhoff y de la conectividad algebraica lambda-2.

Tecnicamente es una GNN edge-weighted con 232.524 parametros que combina tres capas `GINEConv` con un bloque RMDCP (Convergencia-Divergencia Progresiva) y un readout de attention, mean y max pooling. Trabaja sobre el atlas probabilistico MultiConn scale1 (Lausanne 2018: 95 ROI, 2.907 arcos en espacio MNI152NLin2009aSym) y se distribuye como ensemble de 5 folds en formato PyTorch. Su relevancia radica en que ofrece una alternativa interpretable y computacionalmente barata frente a la evaluacion exacta de metricas de red sobre grafos degradados, con un R² superior a 0,987 en los cuatro objetivos estructurales.

Es importante senalar que se trata de un modelo exclusivamente de investigacion, no clinico, y que el propio autor reporta de forma transparente resultados negativos en la validacion clinica exploratoria sobre NIHSS.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Graph Neural Network edge-weighted (3 x GINEConv, K=3) con bloque RMDCP y readout multi-pooling |
| Parametros totales | 232.524 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no es un modelo de lenguaje; opera sobre grafos de 95 nodos y 5.814 arcos dirigidos) |
| Tipos de cuantizacion | no disponible (pesos PyTorch en precision de entrenamiento) |
| Idiomas soportados | it, en (documentacion y model card) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | PyTorch (`.pt`) |

## Arquitectura y entrenamiento

La arquitectura recibe 95 nodos con 16 features cada uno y 5.814 arcos dirigidos con 6 features. Procesa el grafo mediante tres capas `GINEConv` con conexiones residuales, LayerNorm, activacion GELU y dropout de 0,15. A continuacion aplica el bloque RMDCP, que combina una fase de divergencia (difusion `P(alpha)^r` para r = 1..3 con pesos gamma_r aprendidos) y una fase de convergencia (gate y proyeccion de 128 a 64 dimensiones). El readout final concatena attention, mean y max pooling (192 dimensiones) y pasa por un MLP de 192 a 64 a 4 salidas.

El entrenamiento se realizo sobre ATLAS R3.0: 1.445 sujetos multiplicados por 5 valores de alpha (0,2; 0,4; 0,6; 0,8; 1,0), lo que da 7.225 grafos, con validacion cruzada de 5 folds sobre sujetos (seed 42). Se usaron 40 epocas, batch 64, optimizador AdamW (lr 1,2e-3, weight decay 1e-4), cosine annealing hasta 1e-5, perdida Smooth L1 (beta = 0,25) sobre objetivos estandarizados y gradient clipping de 2,0, todo sobre una NVIDIA RTX 4080 Laptop de 12 GB. La cabeza clinica exploratoria se ajusto sobre SOOP (ds004889): 197 sujetos con NIHSS (84 con enfermedad de pequenos vasos y 113 sin ella), con objetivo log(1+NIHSS).

## Capacidades

- Prediccion de cuatro metricas estructurales globales del conectoma degradado: delta E_glob, delta L_char, delta R_eff y delta lambda-2.
- Modelado del degrado de conductancia de haces segun la ley `c_e(alpha) = c_e^0 * (1 - alpha * L_e)`, con L_e como solapamiento entre lesion y haz.
- Inferencia rapida como surrogate de calculos exactos sobre el grafo degradado.
- Ensemble de 5 folds para las cuatro salidas estructurales.
- Cabeza clinica exploratoria para prediccion de NIHSS (rendimiento limitado, ver limitaciones).
- Procesamiento de grafos dirigidos con features de nodo y de arco.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multimodales.

## Casos de uso

- Investigacion en neuroimagen sobre CSVD: el modelo permite estimar rapidamente el impacto de una lesion sobre metricas globales del conectoma sin recalcular el grafo degradado completo, gracias a su naturaleza de surrogate con R² superior a 0,987 en los cuatro objetivos.
- Analisis de sensibilidad al parametro alpha: con 5 valores de alpha en entrenamiento (0,2 a 1,0) y validacion sobre 7.225 grafos, se puede explorar como varia la eficiencia global y la resistencia de Kirchhoff ante distintos grados de atenuacion de conductancia.
- Generacion de features para modelos posteriores: las cuatro metricas predichas pueden servir como variables de entrada en pipelines de analisis estadistico o de aprendizaje automatico sobre cohortes de pacientes con WMH.
- Validacion de hipotesis mecanisticas: el bloque RMDCP y la ablacion publicada permiten estudiar si la difusion y la convergencia sobre el grafo aportan valor frente a una GNN pura o a un MLP escalar, especialmente en lambda-2 (R² 0,99478 frente a 0,57163 del MLP).
- Prototipado rapido en entornos con recursos limitados: con 232.524 parametros y entrenamiento realizado en una GPU de 12 GB, el modelo es viable en estaciones de trabajo modestas para experimentos exploratorios.
- Reproducibilidad de articulos: el repositorio incluye scripts de inferencia (`inference.py`), definicion de arquitectura (`model_gnn_rmdcp.py`), configuracion y figuras de curvas de entrenamiento, validacion y ablacion, lo que facilita replicar los resultados publicados en Zenodo.
- Evaluacion de la cabeza clinica NIHSS en cohortes de investigacion: aunque con correlacion moderada en la cohorte completa (Spearman rho aproximadamente 0,42), puede usarse como linea base exploratoria en estudios sobre SOOP.

## Benchmarks y rendimiento

Validacion cruzada 5-fold out-of-fold sobre ATLAS R3.0 (7.225 grafos):

| Objetivo | MAE | RMSE | R² | Pearson r | Spearman rho |
|---|---:|---:|---:|---:|---:|
| delta E_glob (%) | 0,720 | 1,035 | 0,99203 | 0,99608 | 0,99567 |
| delta L_char (%) | 0,993 | 1,843 | 0,98750 | 0,99389 | 0,99394 |
| delta R_eff (%) | 0,382 | 0,660 | 0,99440 | 0,99729 | 0,99658 |
| delta lambda-2 (%) | 0,234 | 0,505 | 0,99478 | 0,99742 | 0,96619 |

Ablacion (MAE sobre delta E_glob):

| Variante | MAE |
|---|---:|
| GNN + RMDCP | 0,720 |
| Solo GNN | 0,765 |
| Solo RMDCP | 0,980 |
| MLP escalar | 1,432 |

Cabeza clinica NIHSS sobre SOOP (exploratoria): correlacion moderada en la cohorte completa (Spearman rho aproximadamente 0,42; fine-tuning desde ATLAS: 0,426, IC 95% [0,290; 0,537]), sin correlacion en el subgrupo con enfermedad de pequenos vasos (rho = 0,045, IC 95% [-0,186; 0,277], n = 84).

Caso Indice A (anonimizado): en el regimen alpha entre 0,2 y 0,4, la eficiencia global ponderada varia entre -6,27% y -12,52%.

## Requisitos de hardware

- VRAM estimada para inferencia: muy reducida dado el tamano del modelo (232.524 parametros, menos de 1 MB en pesos); el cuello de botella es la memoria para construir los tensores del grafo (95 nodos y 5.814 arcos dirigidos), no los pesos.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; el autor entreno en una NVIDIA RTX 4080 Laptop de 12 GB, pero la inferencia cabe en GPUs muy inferiores.
- Cabe en GPU consumer: si, en practicamente cualquier GPU consumer actual e incluso en CPU para inferencia puntual.
- Opciones de despliegue: PyTorch nativo mediante `inference.py` del repositorio; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo de grafos).
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| connectome-wmh-gnn-rmdcp-gdp | 232.524 | Grafo de 95 nodos y 5.814 arcos dirigidos | R² entre 0,98750 y 0,99478 en 4 objetivos estructurales | CC-BY-4.0 | Hugging Face |
| GNN sin bloque RMDCP (ablacion del autor) | no disponible | Mismo grafo | MAE 0,765 en delta E_glob | no disponible | Solo en el articulo |
| RMDCP sin GNN (ablacion del autor) | no disponible | Mismo grafo | MAE 0,980 en delta E_glob | no disponible | Solo en el articulo |
| MLP escalar (ablacion del autor) | no disponible | Features escalares | MAE 1,432 en delta E_glob; R² 0,57163 en lambda-2 | no disponible | Solo en el articulo |

No se dispone de informacion sobre modelos externos comparables de la misma categoria (GNN para conectoma y WMH) en la documentacion proporcionada.

## Limitaciones y advertencias

- Modelo exclusivamente de investigacion: no es un dispositivo medico y no debe usarse para diagnostico, pronostico ni decisiones terapeuticas.
- Los objetivos son funciones deterministas del grafo lesionado: un R² elevado indica que la red reproduce bien metricas estructurales, no que prediga resultados clinicos.
- En alpha = 0 la red predice -2,14% en lugar de 0, porque alpha = 0 no estaba en el entrenamiento (extrapolacion); los valores exactos siguen siendo la referencia.
- Sin correlacion clinica en el subgrupo con enfermedad de pequenos vasos (rho = 0,045), segun reporta el propio autor.
- El conectoma normativo MultiConn scale1 y el tractograma dTOR-985 no se redistribuyen en el repositorio y deben obtenerse de las fuentes originales.
- El bloque RMDCP aporta una mejora pequena frente a la GNN sola (MAE 0,720 frente a 0,765 en delta E_glob); el guadagno neto relevante es frente al MLP escalar, especialmente en lambda-2.
- No se incluyen datos individuales, imagenes de RM ni ficheros DICOM/NIfTI en el repositorio.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y un tamano de 0.0 GB, lo que sugiere que los pesos pueden no estar disponibles o el repositorio estar vacio; conviene verificarlo antes de usarlo en produccion.
- Licencia CC-BY-4.0: permite uso comercial con atribucion, pero las restricciones de uso clinico derivan del aviso del autor, no de la licencia.

## Enlaces

- Hugging Face: https://huggingface.co/ing-gdp-ai/connectome-wmh-gnn-rmdcp-gdp
- Articulo publicado en Zenodo: mencionado en la model card, sin URL directa disponible en la informacion proporcionada.
- Conjunto de datos SOOP (ds004889): mencionado en la model card, sin URL directa disponible en la informacion proporcionada.
- Atlas ATLAS R3.0: mencionado en la model card, sin URL directa disponible en la informacion proporcionada.
- Conectoma MultiConn scale1 (Lausanne 2018) y tractograma dTOR-985: mencionados, sin URL directa disponible en la informacion proporcionada.
