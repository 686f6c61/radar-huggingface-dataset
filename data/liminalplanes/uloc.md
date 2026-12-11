# liminalplanes/uloc

## Resumen

uloc (Unified Ladder of Causation) es un modelo fundacional tabular de 52,1 millones de parametros desarrollado por liminalplanes, disenado para resolver de forma zero-shot las tres capas de la escalera de causalidad de Pearl (asociacion, intervencion y contrafactual) mas el descubrimiento de grafos causales, todo en un unico pase forward sobre tablas numericas o de tipo mixto. Frente a los enfoques clasicos de inferencia causal, que requieren pipelines especificos por tarea, uloc unifica prediccion distribucional, estimacion de efectos de tratamiento (ATE, CATE, ATT, dosis-respuesta), contrafactuales a nivel de unidad y descubrimiento de DAG en una sola API.

La version publicada es v0.8.0 (Preview), explicitamente no apta para produccion, con pesos en fp32 de 208,2 MB y licencia Apache 2.0. El modelo se entreno exclusivamente con SCM sinteticos, tablas reales auditadas y ensayos controlados aleatorizados reales, sin fine-tuning especifico por tarea. Su relevancia actual radica en que ofrece estimaciones causales con intervalos de identificacion parcial al 90% e integracion de datos observacionales e interventivos, capacidades historicamente reservadas a metodos estadisticos ad hoc.

La arquitectura es un Axial Transformer 2D con atencion por filas de coste estrictamente O(d·k), lo que evita tensores O(d²) y le permite escalar a tablas con mas de 1.000 columnas. No procesa texto ni imagenes: su dominio es exclusivamente tabular.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Axial Transformer 2D (atencion por filas, O(d·k)) |
| Parametros totales | 52.052.452 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (escala a d = 1.000+ columnas) |
| Tipos de cuantizacion | no disponible (pesos publicados en fp32) |
| Idiomas soportados | no aplica (modelo tabular, no linguistico) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (fp32, 208,2 MB) |
| Libreria | uloc (propia) |
| Version | v0.8.0 (Preview, no produccion) |
| Tamano del repo | 0,8 GB |

## Arquitectura y entrenamiento

uloc es un Axial Transformer 2D que trata una tabla `n × d` como una cuadricula: aplica atencion a lo largo del eje de filas con coste O(d·k) y evita por completo tensores cuadraticos en el numero de columnas, lo que le permite manejar tablas anchas (d > 1.000) sin explosion de memoria. El motor (`ULoCEngine`) activa automaticamente en `fit()` el cache KV de contexto, la codificacion de variables categoricas y booleanas, y un ensembling de test-time mediante Bayesian Model Averaging con `n_ens=4` y simetria de cambio de signo (configurable a `n_ens=1` para velocidad en un solo pase). El descubrimiento de grafos usa decodificacion DAG Bayes-optima en dos etapas.

El checkpoint publicado (`uloc_v30_clean.pt`) se entreno exclusivamente con SCM sinteticos, tablas reales de uso comercial auditadas y RCT reales, sin fine-tuning posterior por tarea. La model card no detalla el numero de tokens ni la composicion exacta del dataset, ni si hubo RLHF o DPO (no procede en un modelo tabular). Entre las innovaciones destacables estan la fusion de datos observacionales e interventivos mediante el parametro `interventions=`, los intervalos de identificacion parcial al 90% y el sesgo de unidad factual (`same_unit_bias`) para el razonamiento contrafactual a nivel de fila.

## Capacidades

- Capa 1 (asociacion): prediccion distribucional e imputacion mediante `predict(target, observe=...)`.
- Capa 2 (intervencion): `intervene`, `ate`, `cate`, `att` y `dose_response` para `do()` simple o multiple, con tratamientos continuos o binarios.
- Intervalos de identificacion parcial al 90% para efectos causales.
- Fusion de datos observacionales e interventivos (`interventions=` con mascara booleana de celdas `do()` conocidas).
- Capa 3 (contrafactual): `counterfactual(row, target, do=...)` con abduction a nivel de unidad sobre filas gemelas factuales.
- Descubrimiento causal: `discover()` devuelve aristas dirigidas (`a -> b`) y confusores ocultos (`a <-> b`) con decodificacion DAG Bayes-optima.
- Soporte de tablas numericas y de tipo mixto (numericas, categoricas y booleanas).
- No soporta tool calling, agentes, vision, audio ni generacion de lenguaje: es un modelo tabular puro.

## Casos de uso

- Analisis de campanas de marketing: estimar el ATE y el CATE de un descuento sobre los ingresos con `ate("discount", "revenue", t1=1.0, t0=0.0)` y segmentar por `cate(...)` para decidir a que segmentos aplicar la promocion.
- Optimizacion de precios: usar `dose_response("price", "revenue", values=[...])` para trazar la curva dosis-respuesta del precio y fijar el punto de maximizacion con intervalos de confianza.
- Evaluacion de politicas publicas con RCT: fusionar datos observacionales con un piloto aleatorizado mediante `interventions=` para corregir el sesgo de seleccion, como demuestra el caso LaLonde.
- Analisis de supervivencia y salud: estimar efectos de tratamiento en cohortes clinicas (tipo IHDP) con ATE, CATE y contrafactuales por paciente, aprovechando los intervalos de identificacion parcial.
- Descubrimiento de redes biologicas: aplicar `discover()` sobre datos de expresion (tipo Sachs, 11 proteinas) para recuperar aristas dirigidas y confusores ocultos en un solo pase.
- Contrafactuales a nivel de cliente: reescribir la fila de un cliente concreto con `counterfactual(row=42, target="revenue", do={"discount": 1.0})` para escenarios what-if individuales.
- Analisis de admissions y scoring: modelar relaciones causales en datos tabulares de admisiones (tipo Law School) con prediccion, intervencion y grafo en una sola API.
- Auditoria de sesgo en pipelines de datos: usar el grafo descubierto para identificar confusores ocultos antes de desplegar un modelo predictivo.

## Benchmarks y rendimiento

Resultados del checkpoint unico `uloc_v30_clean.pt` sin fine-tuning, con `n_ens=4` + sign-flip por defecto salvo donde se indique.

| Benchmark | Tarea / capa | Resultado |
|---|---|---|
| LaLonde Data Fusion (NSW + PSID, verdad +$1.794, naive -$15.205) | Capa 2 ATT/ATE con k = 0, 20, 40, 80 filas RCT | ATT err $1.764 / $1.241 / $141 / $256; ATE err $4.982 / $2.147 / $378 / $264; 8/8 cobertura CI 90% |
| Sachs 11 proteinas (n=1000) | Descubrimiento biologico | F1 @0.25 = 0.385 (SHD=16); F1 DAG @f1 = 0.385 (P=0.62); AUROC 0.754 |
| IHDP clinico (10 repeticiones) | Capa 2 ATE/CATE, capa 3 CF | ATE MAE 0.603 (100% cobertura CI 90%); CATE sqrtPEHE 4.412; RMSE CF 4.696 |
| Tuebingen Cause-Effect Pairs (102 pares reales) | Orientacion bivariante | 71,2% ponderado; 64,7% sin ponderar (azar 50%) |
| Law School Admissions (N=2000, d=4, 2-fold OOS) | Capas 1/2/3 + grafo | MSE obs 0.879; MSE int 0.938; MSE CF 0.039; AUROC adj 0.886 |
| Amazon Sales (N=365, d=8, 5-fold OOS) | Capas 1/2/3 + grafo | MSE obs 0.076; MSE int 0.992; MSE CF 0.933; AUROC adj 0.662 |
| OOD Random Fourier SEMs (n=256/1024, 30 SEMs) | Capa 1, CF y ADMG | MSE obs 0.676/0.814; MSE CF 0.666/0.589; AUROC adj 0.935/0.965; AUROC conf 0.788/0.726 |
| Linear IV (n=1024, confusor oculto U) | Capas 1/2/3 + grafo | Obs -0.942 (exacto -0.957); Int +0.841 (exacto +0.861); CF +1.108 (exacto +1.250); 4/4 aristas verdaderas orientadas |

Descubrimiento de grafos en CausalArena (submuestra de 480 tablas, 80 por split, n ≤ 1000, `n_ens=1`):

| Split | F1 @0.50 (P/R) | F1 @0.25 (P/R) | F1 DAG @f1 (P/R) | AUROC |
|---|---|---|---|---|
| synthetic obs | 0.589 (0.86/0.47) | 0.630 (0.75/0.57) | 0.620 (0.81/0.53) | 0.873 |
| synthetic obs_int | 0.586 (0.84/0.47) | 0.611 (0.72/0.56) | 0.603 (0.78/0.52) | 0.868 |
| semantic obs | 0.454 (0.77/0.33) | 0.523 (0.62/0.47) | 0.518 (0.67/0.43) | 0.842 |
| semantic obs_int | 0.481 (0.79/0.36) | 0.540 (0.64/0.48) | 0.527 (0.68/0.44) | 0.850 |
| formula obs | 0.402 (0.65/0.30) | 0.483 (0.52/0.47) | 0.461 (0.55/0.41) | 0.826 |
| formula obs_int | 0.469 (0.70/0.36) | 0.535 (0.58/0.51) | 0.513 (0.61/0.45) | 0.834 |
| Overall (n=480) | 0.497 (0.77/0.38) | 0.553 (0.64/0.51) | 0.541 (0.68/0.46) | 0.849 |

## Requisitos de hardware

- Pesos fp32 de 208,2 MB: inferencia posible en CPU y en cualquier GPU consumer con mas de 2 GB de VRAM.
- GPU recomendadas: no se especifican en la model card; por tamano, cabe holgadamente en RTX 3060, RTX 4090, A100 y H100.
- Cabe en GPU consumer: si, sin cuantizacion, dado el reducido tamano del checkpoint.
- Opciones de despliegue: la libreria propia `uloc` (`pip install "git+https://huggingface.co/liminalplanes/uloc"`); no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. El coste de atencion es O(d·k) por filas; `n_ens=1` reduce el coste frente al ensembling por defecto de `n_ens=4`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / alcance | Enfoque | Licencia |
|---|---|---|---|---|
| uloc v0.8.0 | 52,1 M | Tablas d = 1.000+, 3 capas + grafo | Axial Transformer 2D zero-shot | Apache 2.0 |
| DoWhy (Microsoft) | no aplica (framework) | No aplica | Biblioteca de inferencia causal clasica | MIT |
| CausalML (Uber) | no aplica (framework) | No aplica | Meta-learners y uplift modeling | Apache 2.0 |
| EconML (Microsoft) | no aplica (framework) | No aplica | Estimacion heterogenea de efectos | MIT |

No se dispone de datos de benchmarks comparativos directos con otros modelos fundacionales tabulares en la informacion proporcionada; la comparativa se limita a frameworks de inferencia causal clasicos, que no son modelos neuronales y requieren especificacion manual del grafo y del estimador.

## Limitaciones y advertencias

- Version Preview (v0.8.0): los pesos estan explicitamente marcados como no aptos para produccion, solo para pruebas tempranas y evaluacion comunitaria.
- Riesgo de alucinacion causal: el descubrimiento de grafos puede devolver aristas espurias; los F1 en CausalArena oscilan entre 0,40 y 0,63 segun el split, con recall limitado.
- Dependencia de supuestos: los intervalos de identificacion parcial y los contrafactuales asumen supuestos de identificacion que la model card no detalla exhaustivamente.
- Dominio restringido a datos tabulares: no procesa texto, imagenes ni audio; no soporta tool calling ni agentes.
- Idiomas: no aplica; no hay capacidades linguisticas que evaluar.
- Licencia Apache 2.0: permite uso comercial, pero el estado Preview desaconseja su despliegue en produccion sin validacion propia.
- Sin datos publicados sobre sesgos, robustez ante valores faltantes extremos ni comportamiento con d muy superior a 1.000.
- La evaluacion en CausalArena se realizo sobre una submuestra de 480 tablas (80 por split) y no sobre las 6.000 del release completo.

## Enlaces

- Hugging Face: https://huggingface.co/liminalplanes/uloc
- Instalacion: `pip install "git+https://huggingface.co/liminalplanes/uloc@v0.8.0"`
- No se han encontrado en la informacion disponible enlaces adicionales a papers, blogs, repositorios o demos.
