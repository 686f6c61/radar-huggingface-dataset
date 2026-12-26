# ing-gdp-ai/connectome-wmh-gnn-rmdcp-gdp

## Resumen

Connectome WMH — GNN + RMDCP (GDP) es una red neuronal de grafos (GNN) desarrollada por Giovanni Del Papa bajo la organizacion `ing-gdp-ai`, orientada a la investigacion en neuroimagen. El modelo aborda un problema concreto de la enfermedad de pequenos vasos cerebrales (CSVD): describir la gliosis vascular cronica y las hiperintensidades de la sustancia blanca (WMH) como un degradado continuo y localizado de la conductancia de los haces del conectoma, en lugar de como un simple volumen lesional.

La arquitectura combina tres capas `GINEConv` con un bloque RMDCP (Convergencia-Divergencia Progresiva, un principio ideado por el autor) y opera sobre un conectoma estructural de 95 ROI y 2.907 aristas (atlas probabilistico `MultiConn scale1`, Lausanne 2018, espacio MNI152NLin2009aSym), con un total de 232.524 parametros. El modelo actua como un surrogate rapido que predice cuatro magnitudes estructurales globales calculadas exactamente sobre el grafo degradado: variacion porcentual de la eficiencia global, de la longitud caracteristica de camino, de la resistencia efectiva de Kirchhoff y de la conectividad algebraica lambda-2.

Su relevancia radica en que sustituye calculos de grafos costosos por inferencia neuronal con una fidelidad muy alta en metricas estructurales (R-cuadrado superior a 0,987 en los cuatro objetivos). Es un modelo de investigacion, no validado clinicamente, con licencia CC-BY-4.0 y disponible en Hugging Face en formato PyTorch.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GNN con 3 capas GINEConv (K=3) con residuo, LayerNorm, GELU y dropout 0,15, mas bloque RMDCP (divergencia y convergencia) |
| Parametros totales | 232.524 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de grafos, no de secuencia) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | italiano, ingles |
| Licencia | CC-BY-4.0 |
| Formato de pesos | PyTorch (`.pt`) |

## Arquitectura y entrenamiento

La entrada del modelo son 95 nodos con 16 caracteristicas cada uno y 5.814 aristas dirigidas con 6 caracteristicas cada una, construidas a partir del conectoma estructural. Sobre esa representacion se aplican tres capas `GINEConv` con conexion residual, normalizacion LayerNorm, activacion GELU y dropout de 0,15. A continuacion, el bloque RMDCP combina un mecanismo de divergencia (difusion mediante la matriz `P(alpha)^r` para r = 1..3 con pesos gamma-r aprendidos) y uno de convergencia (gate y proyeccion de 128 a 64). La lectura final combina attention pooling, mean pooling y max pooling (192 dimensiones) seguida de un MLP 192-64-4 que produce los cuatro objetivos estructurales.

El entrenamiento se realizo sobre ATLAS R3.0: 1.445 sujetos por 5 valores de alpha (0,2; 0,4; 0,6; 0,8; 1,0), lo que suma 7.225 grafos, con validacion cruzada de 5 folds agrupada por sujeto (semilla 42). Se anaden 197 sujetos de SOOP (ds004889, 84 con enfermedad de pequenos vasos y 113 sin ella) para una cabeza clinica exploratoria orientada a log(1+NIHSS). Hiperparametros: 40 epocas, batch 64, AdamW con tasa de aprendizaje 1,2e-3 y weight decay 1e-4, cosine annealing hasta 1e-5, perdida Smooth L1 (beta = 0,25) sobre objetivos estandarizados y gradient clipping de 2,0. El hardware de entrenamiento fue una NVIDIA RTX 4080 Laptop de 12 GB.

## Capacidades

- Prediccion de cuatro metricas estructurales globales del conectoma degradado: variacion porcentual de eficiencia global, de longitud caracteristica de camino, de resistencia efectiva de Kirchhoff y de conectividad algebraica lambda-2.
- Modelado de la degradacion de conductancia de aristas segun la ley `c_e(alpha) = c_e(0) * (1 - alpha * L_e)`, con `L_e` como solapamiento entre lesion y haz.
- Inferencia rapida como surrogate sobre un grafo preconstruido de 95 ROI y 2.907 aristas (5.814 aristas dirigidas).
- Cabeza clinica exploratoria para estimar log(1+NIHSS) entrenada sobre el conjunto SOOP.
- Ejecucion en modo demostracion sintetica (`--demo`) y modo exacto con calculo paralelo sobre el grafo degradado (`--exact`).
- Documentacion bilingue italiano-ingles en la model card.

## Casos de uso

- Investigacion en CSVD: evaluar el impacto estructural de patrones de WMH sinteticos sobre la conectividad cerebral sin recalcular metricas de grafo caras, gracias a la alta fidelidad del surrogate (R-cuadrado por encima de 0,987 en los cuatro objetivos).
- Analisis de sensibilidad al parametro alpha: barridos de valores entre 0,2 y 1,0 para cuantificar cuanto degrada la eficiencia global un patron lesional dado, algo util en estudios de simulacion.
- Herramienta de cribado en pipelines de neuroimagen: integrar el modelo tras la construccion de los tensores de grafo (solapamiento lesion-haz `L_peak` y `L_vol`) para obtener en milisegundos una estimacion de las metricas que de otro modo requeririan calculos exactos.
- Comparacion de atlas y tractografias: al estar parametrizado sobre `MultiConn scale1` y dTOR-985, permite repetir experimentos con atlas alternativos recomputando los tensores de grafo.
- Validacion metodologica: usar la ablacion publicada (GNN+RMDCP frente a solo GNN, solo RMDCP y MLP escalar) como referencia en trabajos sobre surrogate modeling de conectomas.
- Linea base para modelos clinicos: emplear la cabeza NIHSS como punto de partida exploratorio en cohortes con enfermedad de pequenos vasos, teniendo en cuenta la ausencia de correlacion observada en ese subgrupo.
- Docencia y divulgacion: el modo `--demo` permite ejecutar el modelo sin datos reales para verificar la instalacion y comprender el flujo de inferencia.

## Benchmarks y rendimiento

Validacion cruzada de 5 folds sobre ATLAS R3.0 (out-of-fold, 7.225 grafos):

| Objetivo | MAE | RMSE | R2 | Pearson r | Spearman rho |
|---|---:|---:|---:|---:|---:|
| Variacion de eficiencia global (%) | 0,720 | 1,035 | 0,99203 | 0,99608 | 0,99567 |
| Variacion de longitud caracteristica de camino (%) | 0,993 | 1,843 | 0,98750 | 0,99389 | 0,99394 |
| Variacion de resistencia efectiva de Kirchhoff (%) | 0,382 | 0,660 | 0,99440 | 0,99729 | 0,99658 |
| Variacion de lambda-2 (%) | 0,234 | 0,505 | 0,99478 | 0,99742 | 0,96619 |

Ablacion (MAE sobre la variacion de eficiencia global):

| Variante | MAE |
|---|---:|
| GNN + RMDCP (completo) | 0,720 |
| Solo GNN | 0,765 |
| Solo RMDCP | 0,980 |
| MLP escalar | 1,432 |

El modelo completo es el mejor en todos los objetivos, pero la ventaja frente a la GNN sola es pequena; el salto significativo se observa frente al MLP escalar, especialmente en lambda-2 (R-cuadrado de 0,99478 frente a 0,57163).

Cabeza clinica NIHSS sobre SOOP (exploratoria): Spearman rho aproximadamente 0,42 en la cohorte completa (fine-tuning desde ATLAS: 0,426, IC 95% 0,290-0,537). En el subgrupo con enfermedad de pequenos vasos no se observa correlacion (rho = 0,045, IC 95% -0,186 a 0,277, n = 84). El resultado negativo se documenta de forma transparente.

Caso Indice A (sujeto anonimizado): en el regimen alpha entre 0,2 y 0,4 la eficiencia global ponderada varia entre -6,27 % y -12,52 %.

## Requisitos de hardware

- VRAM estimada para inferencia: muy reducida, dado que el modelo tiene 232.524 parametros; con los tensores del grafo (95 nodos, 5.814 aristas) y un batch por inferencia el consumo es inferior a 1 GB en la practica.
- GPU recomendadas: cualquier GPU con al menos 4-8 GB de VRAM es suficiente; el entrenamiento documentado se realizo con una NVIDIA RTX 4080 Laptop de 12 GB.
- Compatible con GPU consumer: si, practicamente cualquier tarjeta moderna (RTX 3050 o superior) e incluso CPU para inferencia puntual.
- Opciones de despliegue: ejecucion directa con PyTorch mediante `inference.py`; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplican a modelos de grafos).
- Latencia y throughput estimados: no disponible (no se publican mediciones explicitas; el modelo se describe como surrogate rapido frente al calculo exacto sobre el grafo).

## Comparativa con modelos similares

No se han identificado modelos publicos comparables de GNN para prediccion de metricas de conectoma degradado por WMH en la informacion disponible.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Connectome WMH GNN + RMDCP | 232.524 | no aplica | R2 >= 0,987 en 4 metricas estructurales | CC-BY-4.0 | Hugging Face |
| Alternativas GNN para conectomas | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Uso exclusivamente de investigacion: el modelo no es un dispositivo medico y no debe emplearse para diagnostico, pronostico ni decisiones terapeuticas.
- Los objetivos son funciones deterministas del grafo lesionado: un R-cuadrado elevado indica buena reproduccion de metricas estructurales, no capacidad de predecir resultados clinicos.
- En alpha = 0 el modelo predice -2,14 % en lugar de 0, por extrapolacion (ese valor no estaba en el entrenamiento); los valores exactos siguen siendo la referencia.
- No se observa correlacion clinica en el subgrupo con enfermedad de pequenos vasos en la cabeza NIHSS.
- El conectoma normativo `MultiConn scale1` y el tractograma `dTOR-985` no se redistribuyen en el repositorio; deben obtenerse de sus fuentes originales.
- No se incluyen datos individuales, imagenes de RM ni ficheros DICOM/NIfTI en el repositorio.
- No se documentan sesgos conocidos especificos ni riesgo de alucinacion en el sentido habitual de modelos de lenguaje (el modelo no genera texto).
- Dependencia de la calidad y compatibilidad del atlas y la tractografia empleados; los resultados dependen de que los tensores de grafo se construyan con el mismo esquema.
- No se documentan tipos de cuantizacion ni requisitos de despliegue en entornos de produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ing-gdp-ai/connectome-wmh-gnn-rmdcp-gdp
- Articulo publicado en Zenodo: referenciado en la model card (no se proporciona URL directa en la informacion disponible)
- Conjunto de datos SOOP (ds004889): no se proporciona URL directa en la informacion disponible
- Atlas probabilistico `MultiConn scale1` (Lausanne 2018): no se proporciona URL directa en la informacion disponible
- Tractograma `dTOR-985`: no se proporciona URL directa en la informacion disponible
