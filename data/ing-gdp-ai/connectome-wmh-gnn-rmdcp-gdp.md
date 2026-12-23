# ing-gdp-ai/connectome-wmh-gnn-rmdcp-gdp

## Resumen

Connectome WMH — GNN + RMDCP (GDP) es un modelo de red neuronal de grafos (GNN) desarrollado por Giovanni Del Papa bajo la organizacion `ing-gdp-ai`, disenado para modelar la gliosis vascular cronica y las hiperintensidades de la sustancia blanca (WMH) como un proceso de degradacion continuo de la conductancia de los fasciculos del conectoma estructural, en lugar de como una simple medicion volumetrica de la lesion. El modelo actua como un surrogato rapido que predice cuatro metricas estructurales globales del grafo degradado: variacion porcentual de la eficiencia global, de la longitud caracteristica de camino, de la resistencia efectiva de Kirchhoff y de la conectividad algebraica lambda-2.

El modelo opera sobre el atlas probabilistico MultiConn scale1 (Lausanne 2018, 95 ROI, 2.907 aristas en espacio MNI152NLin2009aSym) y aplica una ley de atenuacion `c_e(alpha) = c_e^0 * (1 - alpha * L_e)` donde `L_e` representa la superposicion entre lesion y fasciculo. Con 232.524 parametros, es un modelo ligero orientado exclusivamente a investigacion en neuroimagen, no a uso clinico. Su relevancia radica en ofrecer una alternativa interpretable y computacionalmente eficiente frente a metricas de volumen lesional, con validacion cruzada a 5 folds sobre 7.225 grafos derivados de ATLAS R3.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GNN edge-weighted con 3 capas GINEConv (K=3) y bloque RMDCP |
| Parametros totales | 232.524 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de grafos, no de texto) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | italiano, ingles |
| Licencia | CC-BY-4.0 |
| Formato de pesos | PyTorch (.pt) |

## Arquitectura y entrenamiento

La arquitectura consta de tres capas `GINEConv` con conexiones residuales, LayerNorm, activacion GELU y dropout de 0,15. La entrada son 95 nodos con 16 caracteristicas cada uno y 5.814 aristas dirigidas con 6 caracteristicas. Tras las capas GNN se aplica el bloque RMDCP (Convergencia-Divergencia Progresiva), que combina una fase de divergencia mediante difusion `P(alpha)^r` para r=1..3 con pesos gamma_r aprendidos, y una fase de convergencia con gate y proyeccion 128 a 64. El readout combina attention, mean y max pooling (192 dimensiones) seguido de un MLP 192-64-4 que produce las cuatro predicciones.

El entrenamiento se realizo sobre ATLAS R3.0: 1.445 sujetos multiplicados por 5 valores de alpha (0,2; 0,4; 0,6; 0,8; 1,0), totalizando 7.225 grafos, con validacion cruzada a 5 folds agrupada por sujeto (seed 42). Se emplearon 40 epocas, batch 64, optimizador AdamW (lr 1,2e-3, weight decay 1e-4), cosine annealing hasta 1e-5, perdida Smooth L1 (beta 0,25) sobre objetivos estandarizados y gradient clipping de 2,0. El hardware de entrenamiento fue una NVIDIA RTX 4080 Laptop de 12 GB. Existe ademas una cabeza clinica exploratoria entrenada con fine-tuning sobre SOOP (ds004889, 197 sujetos, 84 con enfermedad de pequenos vasos) para predecir log(1+NIHSS).

## Capacidades

- Prediccion de cuatro metricas estructurales globales del conectoma degradado: delta E_glob, delta L_char, delta R_eff y delta lambda-2.
- Inferencia sobre grafos con 95 nodos y 2.907 aristas (5.814 aristas dirigidas).
- Ensemble de 5 folds para las cuatro salidas estructurales.
- Cabeza clinica exploratoria para estimacion de NIHSS (con correlacion limitada, ver limitaciones).
- Modo de comparacion con calculo exacto (`--exact`) frente a la prediccion del surrogato.
- Script de inferencia con modo `--demo` para prueba sintetica.
- Capacidades multilingues limitadas a documentacion en italiano e ingles; no es un modelo de lenguaje.

## Casos de uso

- Investigacion en neuroimagen de enfermedad de pequenos vasos cerebrales: el modelo permite estimar rapidamente el impacto estructural de una lesion WMH sobre el conectoma sin recalcular metricas de grafo completas, acelerando estudios de cohorte con miles de sujetos.
- Analisis de sensibilidad a la atenuacion: al evaluar distintos valores de alpha (0,2 a 1,0) sobre el mismo conectoma, los investigadores pueden estudiar como varia la eficiencia global y la conectividad algebraica en funcion de la severidad lesional simulada.
- Generacion de datos sinteticos para validacion de pipelines: el modelo puede actuar como oraculo rapido para comprobar implementaciones de metricas de grafo (eficiencia global, longitud caracteristica, resistencia de Kirchhoff, lambda-2) en grafos degradados.
- Estudio de la relacion lesion-conectoma en cohortes ATLAS: con 95 ROI y 2.907 aristas, permite caracterizar patrones de degradacion en estudios poblacionales de envejecimiento cerebral.
- Comparacion metodologica frente a MLP escalar: el modelo sirve como referencia para demostrar las ventajas de representar la lesion sobre la topologia del grafo frente a descriptores agregados (R2 de 0,99478 frente a 0,57163 en lambda-2).
- Exploracion de biomarcadores estructurales en SOOP: la cabeza clinica permite analizar la asociacion entre degradacion del conectoma y NIHSS, aunque con las cautelas descritas en limitaciones.
- Docencia y reproduccion cientifica: el repositorio incluye figuras de curvas de entrenamiento, validacion y ablacion, util para ilustrar el diseno de GNN sobre conectomas.

## Benchmarks y rendimiento

Validacion cruzada 5-fold out-of-fold sobre ATLAS R3.0 (7.225 grafos):

| Objetivo | MAE | RMSE | R2 | Pearson r | Spearman rho |
|---|---:|---:|---:|---:|---:|
| delta E_glob (%) | 0,720 | 1,035 | 0,99203 | 0,99608 | 0,99567 |
| delta L_char (%) | 0,993 | 1,843 | 0,98750 | 0,99389 | 0,99394 |
| delta R_eff (%) | 0,382 | 0,660 | 0,99440 | 0,99729 | 0,99658 |
| delta lambda-2 (%) | 0,234 | 0,505 | 0,99478 | 0,99742 | 0,96619 |

Ablacion (MAE en delta E_glob): GNN + RMDCP 0,720; solo GNN 0,765; solo RMDCP 0,980; MLP escalar 1,432.

Cabeza clinica NIHSS sobre SOOP (exploratoria): Spearman rho aproximado de 0,42 en la cohorte completa; fine-tuning desde ATLAS 0,426 (IC 95%: 0,290-0,537); sin correlacion en el subgrupo con enfermedad de pequenos vasos (rho = 0,045, IC 95%: -0,186 a 0,277, n = 84).

Caso Indice A (anonimizado): en el regimen alpha en [0,2; 0,4], la eficiencia global ponderada varia entre -6,27% y -12,52%.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB (modelo de 232.524 parametros, aproximadamente 0,9 MB en float32, mas overhead de grafos).
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; el entrenamiento se realizo en una RTX 4080 Laptop de 12 GB.
- Cabe en GPU consumer: si, desde GPUs de gama baja con 4 GB o incluso en CPU.
- Opciones de despliegue: PyTorch nativo mediante el script `inference.py` incluido en el repositorio; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplicables a un modelo de grafos).
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Connectome WMH GNN + RMDCP (GDP) | 232.524 | no aplica (grafos) | R2 0,987-0,995 en 4 metricas estructurales | CC-BY-4.0 | Hugging Face |
| MLP escalar (ablacion del propio autor) | no disponible | no aplica | MAE 1,432 en delta E_glob; R2 0,57163 en lambda-2 | no disponible | incluido como baseline |
| GNN sin bloque RMDCP (ablacion) | no disponible | no aplica | MAE 0,765 en delta E_glob | no disponible | incluido como baseline |
| Otros modelos GNN de conectoma | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de modelos comparables externos en la informacion proporcionada. Las unicas referencias cuantitativas son las ablaciones internas del propio autor.

## Limitaciones y advertencias

- Uso exclusivamente investigador: el modelo no es un dispositivo medico y no debe emplearse para diagnostico, pronostico ni decisiones terapeuticas.
- Los objetivos son funciones deterministas del grafo lesionado: un R2 elevado indica buena reproduccion de metricas estructurales, no capacidad predictiva de desenlaces clinicos.
- En alpha = 0 el modelo predice -2,14% en lugar de 0, ya que alpha = 0 no estaba en el entrenamiento (extrapolacion); los valores exactos del grafo siguen siendo la referencia.
- La cabeza clinica NIHSS no muestra correlacion en el subgrupo con enfermedad de pequenos vasos (rho = 0,045, n = 84); el autor reporta este resultado negativo de forma transparente.
- El conectoma normativo MultiConn scale1 y el tratograma dTOR-985 no se redistribuyen en el repositorio y deben obtenerse de sus fuentes originales.
- No se incluyen datos individuales, imagenes de RM ni ficheros DICOM/NIfTI en el repositorio; el Caso Indice A esta anonimizado.
- El modelo esta disenado para el atlas MultiConn scale1 (95 ROI, 2.907 aristas); no es directamente transferible a otras parcellaciones sin reentrenamiento.
- La documentacion y los tags se limitan a italiano e ingles; no hay soporte multilingue adicional.
- Licencia CC-BY-4.0: permite uso comercial con atribucion, pero las restricciones de uso clinico prevalecen por la naturaleza del modelo.

## Enlaces

- Hugging Face: https://huggingface.co/ing-gdp-ai/connectome-wmh-gnn-rmdcp-gdp
- Articulo publicado en Zenodo: no disponible como URL directa en la informacion proporcionada
- Repositorio de codigo: incluido en el propio repositorio de Hugging Face (`model_gnn_rmdcp.py`, `inference.py`)
- Conectoma normativo MultiConn scale1 (Lausanne 2018): no disponible como URL directa en la informacion proporcionada
- Tratograma dTOR-985: no disponible como URL directa en la informacion proporcionada
- Dataset ATLAS R3.0: no disponible como URL directa en la informacion proporcionada
- Dataset SOOP (ds004889): no disponible como URL directa en la informacion proporcionada
