# liminalplanes/uloc

## Resumen

uloc (Unified Ladder of Causation) es un modelo fundacional tabular de 52,1 millones de parámetros desarrollado por liminalplanes, publicado como preview v0.5.0 bajo licencia Apache 2.0. No es un modelo de lenguaje: es un transformer axial 2D entrenado para resolver, en un único forward pass sobre cualquier tabla numérica (n × d), las tres categorías de la jerarquía causal de Pearl (asociación, intervención y contrafactual) además del descubrimiento de grafos causales. El modelo se distribuye como safetensors en fp32 (208,2 MB) junto con código de inferencia sin dependencias de entrenamiento.

El problema que aborda es la inferencia causal sobre datos observacionales tabulares sin reentrenamiento por tarea: estimación de efectos causales medios y condicionales (ATE, CATE, ATT), curvas dosis-respuesta, contrafactuales a nivel de unidad y descubrimiento de estructura causal con confundidores ocultos. La innovación arquitectónica clave es una atención por filas de coste estrictamente O(d · k), sin tensores O(d²), que le permite escalar hasta d = 1.000 columnas en un solo paso.

Es relevante ahora porque propone un enfoque zero-shot para causalidad tabular, un área donde tradicionalmente cada dataset requiere un método específico (DoubleML, causal forests, TARNet, etc.). El modelo es un preview no apto para producción y su ecosistema es muy incipiente (0 descargas en el momento de la consulta), por lo que debe evaluarse con cautela.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer axial 2D (atención por filas, O(d · k), sin tensores O(d²)) |
| Parametros totales | 52.052.452 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible como ventana de tokens; opera sobre tablas n × d con d escalable a 1.000+ y n_ctx de referencia 96 en los benchmarks |
| Tipos de cuantizacion | no disponible (pesos publicados en fp32) |
| Idiomas soportados | no disponible (modelo numérico tabular, no lingüístico) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (fp32, 208,2 MB) |

## Arquitectura y entrenamiento

uloc es un transformer axial bidimensional que trata la tabla como una rejilla de filas y columnas, aplicando atención por filas con coste lineal en el número de columnas. Esta elección evita la matriz de atención cuadrática y permite procesar tablas anchas (hasta d = 1.000) manteniendo latencias manejables. El modelo integra en una sola pasada cuatro cabeceras funcionales: predicción/imputación distribucional (rung 1), estimación de efectos interválicos con intervalos de identificación parcial al 90 % (rung 2), contrafactuales a nivel de unidad mediante filas gemelas factuales con sesgo de misma unidad (rung 3) y descubrimiento de aristas dirigidas y confundidores ocultos mediante momentos bilineales entre filas, pooling de shifts interválicos y refinamiento triangular disperso.

La model card no detalla el volumen de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO (no aplica en un modelo tabular). Sí menciona que el checkpoint se evalúa sin fine-tuning específico por tarea y que soporta fusión de datos observacionales e interválicos mediante el argumento `interventions=`. La versión publicada es un preview no productivo (v0.5.0) exportado para evaluación temprana de la comunidad.

## Capacidades

- Predicción distribucional e imputación sobre tablas numéricas (rung 1: asociación).
- Estimación de efectos causales: ATE, CATE, ATT y curvas dosis-respuesta con tratamientos binarios o continuos (rung 2).
- Intervalos de identificación parcial honestos al 90 % para estimaciones causales.
- Fusión de datos observacionales e interválicos mediante máscara booleana de celdas do() conocidas.
- Contrafactuales a nivel de unidad mediante abducción sobre filas factuales gemelas (rung 3).
- Descubrimiento causal: aristas dirigidas (a -> b) y confundidores ocultos (a <-> b).
- Operación zero-shot sobre cualquier tabla numérica sin reentrenamiento.
- Escalado a d = 1.000 columnas con atención lineal por filas.
- No soporta tool calling, agentes, visión, audio ni capacidades lingüísticas: es un modelo estrictamente numérico-tabular.

## Casos de uso

- Análisis de precios y elasticidad: usar `dose_response("price", "revenue", values=[...])` para estimar cómo varía la facturación ante distintos niveles de precio, aprovechando los intervalos de identificación parcial al 90 % para cuantificar la incertidumbre antes de tomar decisiones comerciales.
- Evaluación de campañas de descuento: `ate("discount", "revenue", t1=1.0, t0=0.0)` y `cate` segmentado por variables observadas permiten estimar el efecto incremental de un descuento y detectar segmentos donde no compensa aplicarlo.
- Fusión de ensayos clínicos y datos observacionales: el argumento `interventions=` permite combinar un RCT pequeño con registros observacionales; en el benchmark LaLonde el error del ATT cae de 5.018 a 3.180 dólares al añadir 40 filas experimentales.
- Descubrimiento de estructura en datos biológicos: `discover(threshold=0.5)` sobre redes de proteínas o expresión génica para proponer aristas causales y confundidores ocultos antes de diseñar experimentos de validación (con F1 modesto en Sachs, 0,231 a umbral 0,50).
- Atribución y análisis de marketing mix: modelar ventas frente a inversión en canales con `predict` e `intervene` para separar asociación de causalidad y priorizar presupuesto por canal.
- Análisis contrafactual individual en scoring de riesgo: `counterfactual(row, target, do=...)` sobre una fila concreta para responder preguntas del tipo "¿qué habría pasado con este cliente si hubiera recibido el tratamiento?", útil en churn y crédito.
- Auditoría de modelos predictivos: usar el descubrimiento causal para verificar si las variables usadas por un modelo predictivo son causas plausibles o meros correlatos, reduciendo riesgo de decisiones basadas en confundidores.

## Benchmarks y rendimiento

Resultados zero-shot del checkpoint único, sin fine-tuning por tarea, según la model card:

| Benchmark | Tarea / rung | Resultado |
|---|---|---|
| IHDP Clinical (10 reps) | R2 ATE / CATE / R3 CF | ATE MAE 0,961 (cobertura 100 % al 90 %); CATE sqrtPEHE 5,067; R3 CF RMSE 4,435 |
| LaLonde Data Fusion (verdad +1.794 $; naive -15.205 $) | R2 ATT fusion (k = 0 → 80 filas RCT) | Error ATT 5.018 $ → 4.184 $ → 3.180 $ → 3.431 $; cobertura 4/4 al 90 %; anchura IC 27,1k $ → 24,8k $ |
| Law School Admissions (N=2000, d=4, 2-fold OOS) | R1 / R2 / R3 / grafo | MSE obs 0,890; MSE int 0,961; MSE CF 0,109; AUROC adyacencia 0,829 |
| Amazon Sales (N=365, d=8, 5-fold OOS) | R1 / R2 / R3 | MSE obs 0,076; MSE int 1,107; MSE CF 1,180 |
| Tuebingen Cause-Effect Pairs (102 pares reales) | Orientación bivariante | 60,2 % ponderado; 58,8 % sin ponderar (azar 50 %) |
| Sachs 11-protein network (n=1000) | Descubrimiento biológico | F1 0,231 a umbral 0,50 (P=0,38, SHD=20); AUROC 0,533 |
| OOD Random Fourier SEMs (n=256/1024, 30 SEMs) | R3 CF y descubrimiento ADMG | MSE CF 0,644/0,596; AUROC adyacencia 0,913/0,945 |

Descubrimiento de grafos en CausalArena (submuestra de 720 tablas, 120 por split, n ≤ 1000):

| Split | F1 @0,50 (P/R) | F1 @0,25 (P/R) | AUROC |
|---|---|---|---|
| synthetic obs | 0,575 (0,80/0,47) | 0,611 (0,69/0,57) | 0,872 |
| synthetic obs_int | 0,578 (0,80/0,47) | 0,591 (0,66/0,56) | 0,867 |
| semantic obs | 0,456 (0,71/0,34) | 0,518 (0,58/0,48) | 0,839 |
| semantic obs_int | 0,481 (0,75/0,36) | 0,533 (0,61/0,49) | 0,841 |
| formula obs | 0,401 (0,61/0,31) | 0,467 (0,47/0,48) | 0,824 |
| formula obs_int | 0,465 (0,66/0,37) | 0,498 (0,51/0,50) | 0,829 |
| Overall (n=720) | 0,493 (0,72/0,39) | 0,536 (0,59/0,51) | 0,845 |

Escalado zero-shot en dimensiones (n_ctx = 96, Apple MPS):

| Régimen | Latencia | R2m RMSE (cov90) | R3 RMSE (ganancia abducción) | edgeF1 / intDir |
|---|---|---|---|---|
| d = 6 | 39 ms | 0,498 (0,89) | 0,561 (+0,114) | 0,610 / 0,80 |
| d = 32 | 117 ms | 0,319 (0,95) | 0,614 (+0,196) | 0,616 / 0,81 |
| d = 64 | 225 ms | 0,424 (0,86) | 0,466 (+0,444) | 0,574 / 0,96 |
| d = 250 | 904 ms | 0,391 (0,83) | 0,323 (+0,491) | 0,436 / 0,92 |
| d = 1.000 (4× OOD) | 11,3 s | 0,479 (0,92) | 0,304 (+0,381) | 0,715 / 1,00 |
| Fusión confundida (d = 12) | k = 0 → 50 filas int | 0,432 → 0,318 → 0,214 → 0,168 (anchura 90 % 1,19 → 0,96; cov 0,93 → 1,00) | — | — |

## Requisitos de hardware

- VRAM estimada: el checkpoint fp32 ocupa 208,2 MB, por lo que cabe holgadamente en cualquier GPU consumer con más de 1 GB libre; el consumo real depende del tamaño de la tabla (n × d) y de la longitud de contexto configurada (n_ctx = 96 en los benchmarks).
- GPU recomendadas: cualquier GPU con soporte PyTorch y MPS o CUDA; los benchmarks de escalado se ejecutaron en Apple MPS. Para tablas de d = 1.000 y n grande, se recomienda una GPU con al menos 8-16 GB para evitar swap.
- Cabe en GPU consumer: sí, en RTX 3060/4060 y superiores, e incluso en Apple Silicon vía MPS.
- Opciones de despliegue: instalación vía `pip install "git+https://huggingface.co/liminalplanes/uloc"` y uso de `ULoCEngine.from_pretrained`; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no aplica a un modelo tabular).
- Latencia y throughput: 39 ms para d = 6, 117 ms para d = 32, 225 ms para d = 64, 904 ms para d = 250 y 11,3 s para d = 1.000 (4× OOD) en Apple MPS con n_ctx = 96.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto / escala | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| uloc v0.5.0 | Transformer axial tabular causal | 52,1 M | d hasta 1.000+ | Apache 2.0 | Hugging Face (preview) |
| Causal forests / DoubleML | Métodos estadísticos clásicos | no aplica | dependen de d y n | varias (MIT, etc.) | librerías establecidas |
| TARNet / CFRNet | Redes neuronales para efectos causales | típicamente < 1 M | requieren entrenamiento por dataset | MIT | repos de investigación |
| TabPFN | Transformer tabular fundacional (predictivo, no causal) | ~ 11 M (v1) | tablas pequeñas | no comercial en versiones iniciales | Hugging Face |

No se dispone de comparativas directas publicadas entre uloc y estos métodos en la información proporcionada; la comparación es cualitativa por categoría y licencia.

## Limitaciones y advertencias

- Preview no productivo: la model card califica explícitamente los pesos como no aptos para producción, destinados a evaluación temprana.
- Ecosistema incipiente: 0 descargas y 1 like en el momento de la consulta; sin validación independiente de la comunidad.
- Rendimiento modesto en descubrimiento causal real: F1 de 0,231 en Sachs y AUROC de 0,533, cerca del azar; la orientación bivariante en Tuebingen es solo 8-10 puntos por encima del azar.
- Sesgos: al ser un modelo numérico entrenado sobre distribuciones tabulares, puede heredar sesgos de los datasets de entrenamiento (no detallados) y producir estimaciones causales sesgadas si los supuestos de identificación no se cumplen.
- Riesgo de alucinación estructural: el descubrimiento de grafos puede proponer aristas espurias; requiere validación con conocimiento de dominio o experimentos.
- Limitaciones de idioma: no aplica, pero no procesa texto ni variables categóricas no codificadas numéricamente.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el estado de preview y la ausencia de garantías desaconsejan su uso en producción sin validación propia.
- Dependencia de la máscara de intervenciones: la calidad de la fusión observacional-intervalo depende de que `interventions=` refleje correctamente las celdas do() conocidas; una máscara errónea invalida las estimaciones.
- Escalado temporal: a d = 1.000 la latencia sube a 11,3 s por inferencia en MPS, lo que limita su uso interactivo en tablas muy anchas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/liminalplanes/uloc
- Instalación: `pip install "git+https://huggingface.co/liminalplanes/uloc"` (versión etiquetada: `@v0.5.0`)
- No se han encontrado en la información disponible papers, blogs, repositorios adicionales ni demos fuera de la model card de Hugging Face.
