# Nanite-Labs/nanites-kogumo-nano-tabular-classification

## Resumen

Kogumo nano (classification) es un modelo fundacional tabular a escala nano desarrollado por Nanite-Labs, derivado de KumoTabular de NVIDIA (arXiv:2611.23001). Resuelve tareas de clasificación multiclase sobre datos tabulares mediante aprendizaje en contexto (ICL): un codificador de tabla comprime cada fila en un embedding y un transformer ICL predice las probabilidades de clase de las filas sin etiquetar a partir de filas de contexto etiquetadas, en un único pase hacia delante y sin entrenamiento por dataset.

Con 2.185.886 parámetros, es la contraparte de clasificación del modelo hermano `nanites-kogumo-nano-tabular` (regresión, 99 cuantiles). Su relevancia radica en que ofrece inferencia de clasificación tabular sin ajuste fino, con tiempos de ajuste por split de 0,3-1,0 s, y licencia Apache-2.0 tanto en código como en pesos. Está preentrenado exclusivamente con tablas sintéticas generadas a partir de un prior de modelo causal estructural reducido.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Codificador de tabla con 3 etapas intercaladas (inducing 64, F16, K3 readout) + transformer ICL de 192 de ancho, 6 capas y 6 cabezas; embeddings de celda con Fourier agrupado (grupos de 3 columnas); atencion LogScale |
| Parametros totales | 2.185.886 (2,19 M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Hasta 4096 filas de contexto (protocolo de benchmark); columnas: <=32 en preentrenamiento, receta de inferencia con tope de 100 columnas por estimador |
| Tipos de cuantizacion | No disponible (checkpoints en float32; `model.safetensors` es espejo exacto en float32 de `model.pt`) |
| Idiomas soportados | No disponible (modelo tabular, no de lenguaje) |
| Licencia | Apache-2.0 (codigo y pesos) |
| Formato de pesos | `model.pt` (checkpoint de etapa 2), `model.safetensors` (espejo float32), `stage1.pt` (checkpoint de etapa 1) |

## Arquitectura y entrenamiento

La arquitectura combina un codificador de tabla con tres etapas intercaladas (inducing 64, F16 y K3 readout) que emplea embeddings de celda con Fourier agrupado en grupos de 3 columnas, atención de columnas inducida intercalada con atención de filas y escalado de atención sensible a la longitud (LogScale). Sobre ese codificador se apoya un transformer ICL de 192 de ancho, 6 capas y 6 cabezas, seguido de una cabeza clasificadora de dos capas con 10 logits. Un envoltorio ECOC por encima de la cabeza cubre K > 10 clases en inferencia, aunque no está activo en TabArena (cuyos conjuntos tienen K <= 10) y no ha sido evaluado en benchmarks.

El preentrenamiento consta de dos etapas sobre muestras frescas del prior sintético (modelo causal estructural adaptado a clasificación, con K ~ Uniform{2..10}, 2-32 columnas): la etapa 1 usa 512 filas, 40K pasos x 64 tablas y lr 3e-4 con decaimiento coseno; la etapa 2 usa 256-4096 filas, 10K pasos, lr 4e-5 y aumentos de realismo y valores ausentes activados. La pérdida es entropía cruzada con enmascaramiento de clases presentes (las clases ausentes del contexto se enmascaran, ya que los identificadores de etiqueta no tienen significado entre tablas). Se emplean los optimizadores Muon y AdamW. Los últimos 3.000 pasos de la etapa 1 se completaron con LR residual tras un fallo del host, reanudando desde el checkpoint del paso 37.000.

## Capacidades

- Clasificación tabular multiclase en contexto (ICL): predice probabilidades de clase para filas sin etiquetar a partir de filas de contexto etiquetadas, sin entrenamiento por dataset.
- Soporte nativo de K <= 10 clases; cobertura de K > 10 mediante envoltorio ECOC (no evaluado en benchmarks).
- Manejo de tablas con valores ausentes (aumentos de missingness aplicados en la etapa 2).
- Aprendizaje en contexto con hasta 4096 filas de contexto.
- Modo multiestimador (`num_estimators=4`) para promediar predicciones.
- No soporta generación de texto, código, visión ni tool calling (es un modelo tabular, no de lenguaje).
- Idiomas: no disponible (no aplica a un modelo tabular).

## Casos de uso

- Puntuación de riesgo crediticio en producción: el modelo clasifica solicitudes en clases de riesgo usando un contexto de filas históricas etiquetadas, sin reentrenar; su ventana de hasta 4096 filas de contexto permite incluir un histórico representativo reciente.
- Triaje clínico tabular: clasificación de pacientes en categorías (por ejemplo, grupos de transfusión sanguínea) con datos tabulares y valores ausentes, aprovechando los aumentos de missingness del preentrenamiento.
- Detección de fraude en transacciones: clasificación binaria o multiclase de transacciones nuevas a partir de un contexto de transacciones etiquetadas, con latencia de ajuste de 0,3-1,0 s por split.
- Clasificación de calidad industrial (por ejemplo, conjuntos tipo anneal): asignación de lotes a categorías de defecto o calidad directamente desde una tabla de referencia etiquetada.
- Segmentación de clientes en marketing: clasificación de clientes nuevos en segmentos (K <= 10) usando un contexto de clientes etiquetados, útil en escenarios donde no se dispone de tiempo para entrenar modelos específicos.
- Prototipado rápido en investigación tabular: evaluación de pipelines de clasificación sin ajuste fino, con un coste de cómputo de 2,19 M de parámetros apto para portátil con GPU.
- Enrutamiento de tickets o incidencias: clasificación de registros tabulares (prioridad, categoría) en un máximo de 10 clases con un único pase hacia delante.

## Benchmarks y rendimiento

Piloto de validación de TabArena (clasificación): 3 datasets, 30 splits cada uno. Protocolo: contexto limitado a 4096 filas, <=100 columnas por estimador, 4 estimadores; RF = valores por defecto de AutoGluon RandomForest sobre los mismos splits.

| Dataset | Metrica | kogumo-nano-cls | RF (defaults) | Splits ganados |
|---|---|---:|---:|---:|
| anneal (K=5) | log loss | 0.0307 ± 0.0160 | 0.0461 ± 0.0095 | 28/30 |
| MIC (K=8) | log loss | 0.4390 ± 0.0183 | 0.5121 ± 0.0321 | 30/30 |
| blood-transfusion (K=2) | ROC AUC | ≈0.751 (1−AUC 0.2490) | ≈0.682 (0.3180) | 30/30 |

Total: 88/90 splits emparejados frente a RF. Tiempo de ajuste por split: 0,3-1,0 s (medido con un segundo trabajo de entrenamiento compartiendo GPU de portátil; solo indicativo). La ejecución completa de TabArena de clasificación con 38 datasets (y la línea base del clasificador Kumo-Small de NVIDIA) está pendiente.

## Requisitos de hardware

- VRAM estimada: muy baja por el tamaño del modelo (2,19 M de parámetros en float32, menos de 10 MB de pesos); el consumo dominante proviene del tamaño del contexto tabular (hasta 4096 filas de contexto y <=100 columnas por estimador).
- GPU recomendadas: cualquier GPU consumer con suficiente memoria para el contexto; el autor reporta ejecuciones en GDDR de portátil. No se especifican modelos concretos (A100, H100, RTX 4090) en la información disponible.
- Cabe en GPU consumer: sí, por tamaño de modelo; la memoria efectiva depende de la longitud del contexto y del número de estimadores.
- Opciones de despliegue: librería `kogumo` (`kogumo.NanoKumoTabular.from_pretrained`), PyTorch (`model.pt` o `model.safetensors`) y el ecosistema `sdm` (`sdm.TableTensors`). No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican directamente a un modelo tabular).
- Latencia y throughput: tiempo de ajuste por split de 0,3-1,0 s en GPU de portátil compartida (indicativo). No se publican cifras de latencia por fila ni throughput.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Kogumo nano (classification) | 2,19 M | Hasta 4096 filas de contexto | 88/90 splits vs RF en piloto TabArena (3 datasets) | Apache-2.0 | Hugging Face (`Nanite-Labs`) |
| KumoTabular (NVIDIA, upstream) | No disponible en la información | No disponible en la información | No disponible | OpenMDW-1.1 (pesos upstream no redistribuidos) | No disponible en la información |
| nanites-kogumo-nano-tabular (hermano, regresión) | No disponible en la información | No disponible en la información | No disponible | Apache-2.0 | Hugging Face (`Nanite-Labs`) |
| AutoGluon RandomForest (línea base) | No aplica (modelo arbóreo) | No aplica | Referencia del piloto: 2/90 splits ganados frente a kogumo-nano-cls | Apache-2.0 (AutoGluon) | Disponible vía AutoGluon |

## Limitaciones y advertencias

- Solo clasificación: K <= 10 de forma nativa; el envoltorio ECOC para K > 10 no está evaluado en benchmarks. Para regresión debe usarse el repo hermano `nanites-kogumo-nano-tabular`.
- Preentrenado con tablas sintéticas iid de <=4096 filas y <=32 columnas, K <= 10; la receta de inferencia limita a 100 columnas por estimador.
- Los cambios de distribución agrupados o temporales quedan fuera del alcance del modelo.
- Evaluación limitada: solo el piloto de 3 datasets de TabArena; las cifras completas de los 38 datasets están pendientes.
- Un único seed de preentrenamiento; las velocidades publicadas son tiempos de reloj de GPU de portátil y solo indicativos.
- Riesgo de alucinación: no aplica en el sentido de generación de texto, pero las probabilidades predichas pueden ser poco fiables fuera de la distribución sintética de preentrenamiento o con contexto insuficiente.
- Sesgos: no se documentan sesgos específicos; al entrenarse con datos sintéticos, el comportamiento sobre datos reales con patrones no representados en el prior causal estructural no está garantizado.
- Restricciones de licencia: Apache-2.0 permite uso comercial; los pesos upstream de KumoTabular (OpenMDW-1.1) no se redistribuyen y el modelo se entrenó desde cero con datos sintéticos. El código del backbone deriva de NVIDIA structured-data-models (Apache-2.0) con avisos conservados.
- En la model card no se mencionan etiquetas think; el modelo no dispone de modo de razonamiento explícito.

## Enlaces

- Hugging Face: https://huggingface.co/Nanite-Labs/nanites-kogumo-nano-tabular-classification
- Repo hermano (regresión): https://huggingface.co/Nanite-Labs/nanites-kogumo-nano-tabular
- Repositorio de código (`kogumo`): https://github.com/frankiethull/kogumo
- Paper de referencia (KumoTabular): arXiv:2611.23001
