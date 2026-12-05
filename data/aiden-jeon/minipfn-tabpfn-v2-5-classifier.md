# aiden-jeon/minipfn-tabpfn-v2-5-classifier

## Resumen

minipfn TabPFN-2.5 classifier es una reimplementación desde cero del clasificador TabPFN-2.5, un modelo fundacional para datos tabulares basado en prior-data-fitted networks (PFN). Lo desarrolla el usuario independiente aiden-jeon y aplica a su propia reimplementación de TabPFN v2 los cuatro cambios arquitectónicos que describe el informe de TabPFN-2.5 (arXiv:2511.08667, 2025), entrenando después sobre el prior abierto de TabICL. No se trata del checkpoint oficial de TabPFN-2.5 ni usa código o pesos oficiales.

El modelo resuelve clasificación tabular en contexto (in-context learning): recibe un conjunto de entrenamiento y filas nuevas en el mismo contexto y predice sin ajuste de parámetros. Tiene 14.335.306 parámetros, arquitectura cell_transformer con 24 capas, contexto de hasta 8.192 filas de entrenamiento y hasta 500 características, y licencia Apache 2.0. Es relevante porque ofrece una alternativa reproducible y de pesos abiertos a los modelos tabulares fundacionales propietarios, con resultados que igualan o superan al TabPFN v2 de referencia en la mayoría de los conjuntos del benchmark AMLB.

El checkpoint publicado es el resultado de la etapa de tablas largas (500k pasos de prior-fitting más 20k pasos adicionales), con un ROC AUC medio de 0,9343 en los 29 conjuntos AMLB del paper de TabPFN v2.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | cell_transformer (Transformer con atención alternada entre características y entre filas) |
| Parametros totales | 14.335.306 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | hasta 8.192 filas de entrenamiento y hasta 500 características (entrenado); sin límite de contexto en tokens |
| Tipos de cuantizacion | no disponible (pesos en safetensors; no se documentan cuantizaciones) |
| Idiomas soportados | no disponible (modelo tabular, no lingüístico) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (librería pytorch) |

## Arquitectura y entrenamiento

La arquitectura parte del Transformer de TabPFN v2 con cuatro modificaciones de TabPFN-2.5: 24 capas (frente a 12 en v2), cada token agrupa 3 características (frente a 2), 64 filas aprendidas de "pensamiento" (thinking rows) colocadas antes de las filas de entrenamiento a las que atiende cada fila, y dimensión de embedding 192 con 6 cabezas, MLP de 4× el embedding y post-LayerNorm sin parámetros afines. Cada capa ejecuta atención primero entre características y luego entre filas. El autor indica que el informe no publica el ancho del modelo, los detalles del prior ni la receta de entrenamiento, por lo que esas decisiones son propias.

El entrenamiento tiene dos etapas con lote de 64 tablas, bf16 y gradient clipping 1.0. La primera, de 500k pasos, usa el prior SCM de grafos de TabICL con las reglas de tamaño de tabla de TabPFN v2: 1–2.048 filas de entrenamiento más 128 de validación, 1–160 características, menos de 75.000 celdas y valores ausentes en el 30% de las tablas, con Adam a lr 2e-4 y QK-clip τ=3000 desde el paso 100k. La segunda etapa, de 20k pasos, parte de esos pesos y escala a tablas largas: filas log-uniformes entre 512 y 8.192, hasta 500 características y menos de 400.000 celdas. El cómputo total fue de aproximadamente 810 horas de H100. La inferencia usa un ensemble de 4 miembros con barajado de características y clases, columna identificadora aleatoria, alternancia entre cuantiles más componentes SVD y escalado robusto con soft clipping, one-hot para categóricas de hasta 20 categorías y temperatura softmax de 0,9.

## Capacidades

- Clasificación tabular en contexto sin ajuste de parámetros (hasta 10 clases).
- Manejo de cualquier número de características y filas dentro de los límites de entrenamiento (hasta 500 características y 8.192 filas).
- Soporte de valores ausentes (entrenado con un 30% de tablas con datos faltantes).
- Codificación automática de variables categóricas de hasta 20 categorías mediante one-hot.
- Ensemble interno de 4 miembros con preprocesado diferenciado por miembro.
- No soporta tool calling, agentes, generación de texto, visión ni audio: es un modelo exclusivamente tabular.

## Casos de uso

- Scoring de riesgo crediticio: el modelo puede clasificar solicitudes con cientos de variables y miles de filas en una sola pasada de inferencia, sin reentrenamiento, lo que permite recalibrar el modelo con cada lote de datos nuevos.
- Detección de fraude en transacciones: con hasta 8.192 filas de historial reciente como contexto, clasifica transacciones nuevas en tiempo casi real y se adapta a cambios de distribución sin reentrenar.
- Predicción de abandono de clientes (churn): clasificación binaria sobre tablas de clientes con variables categóricas y numéricas mixtas y valores ausentes, aprovechando el manejo nativo de datos faltantes.
- Triaje clínico o diagnóstico asistido: clasificación multiclase (hasta 10 clases) sobre tablas de variables clínicas, útil en entornos donde no hay suficientes datos para entrenar un modelo supervisado propio.
- Clasificación de calidad industrial: detección de piezas defectuosas a partir de lecturas de sensores tabulares, con despliegue rápido en línea de producción gracias a que no requiere fase de entrenamiento.
- Segmentación de clientes y clasificación de leads: clasificación de prospectos en categorías con tablas de tamaño moderado, integrable en pipelines de datos existentes mediante PyTorch.
- Prototipado rápido en investigación: referencia para estudiar el comportamiento de PFN tabulares y reproducir experimentos con pesos abiertos bajo licencia Apache 2.0.

## Benchmarks y rendimiento

Resultados en los 29 conjuntos de clasificación AMLB del paper de TabPFN v2 (ROC AUC medio sobre 10 folds de OpenML):

| Checkpoint | ROC AUC medio | minipfn v2, mismo paso |
|---|---|---|
| 100k pasos | 0,9191 | 0,9175 |
| 200k pasos | 0,9279 | 0,9225 |
| 300k pasos | 0,9291 | 0,9208 |
| 400k pasos | 0,9322 | 0,9197 |
| 500k pasos | 0,9325 | 0,9238 |
| 500k + tablas largas 10k | 0,9336 | no disponible |
| 500k + tablas largas 20k (este modelo) | 0,9343 | no disponible |
| TabPFN v2 paper | 0,9323 | no disponible |

El modelo iguala o supera al paper en 18 de los 29 conjuntos. Las mayores diferencias negativas son en philippine (5.832 filas × 308 características, −0,015) y credit-g (−0,005); ningún otro conjunto queda más de 0,0025 por debajo. No se han publicado resultados de benchmarks frente a TabPFN-2.5 oficial en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: muy reducida por el tamaño del modelo (14,3 millones de parámetros, unos 57 MB en fp32 y unos 29 MB en bf16); el consumo dominante es el de las activaciones al procesar tablas largas (hasta 8.192 filas × 500 características).
- GPU recomendadas: cualquier GPU con suficiente memoria para las activaciones; H100 o A100 para tablas grandes y lotes múltiples, RTX 4090 para uso general.
- Cabe en GPU de consumo: sí, en cualquier GPU moderna con al menos unos pocos GB de VRAM para tablas de tamaño moderado.
- Opciones de despliegue: PyTorch nativo (librería pytorch); no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI, que no aplican a un modelo tabular.
- Latencia y throughput: no disponibles. El entrenamiento requirió unas 810 horas de H100, pero no se publican cifras de inferencia.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto (filas / características) | ROC AUC AMLB | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| minipfn TabPFN-2.5 classifier | 14,3 M | 8.192 / 500 | 0,9343 | Apache 2.0 | Pesos abiertos en Hugging Face |
| TabPFN v2 (paper) | no disponible | 10.000 / 500 | 0,9323 | no disponible | Pesos oficiales con licencia propia |
| TabPFN-2.5 (oficial) | no disponible | no disponible | no disponible | TABPFN-2.5 License | Pesos oficiales en PriorLabs/TabPFN |
| minipfn TabPFN v2 classifier | no disponible | no disponible | 0,9238 (a 500k pasos) | Apache 2.0 | Pesos abiertos en Hugging Face |

## Limitaciones y advertencias

- No es el checkpoint oficial de TabPFN-2.5: reproduce sus cambios arquitectónicos sobre una implementación propia, con decisiones (ancho, prior, receta) no publicadas por el informe original.
- Límite de 10 clases; no se documenta soporte para regresión.
- Entrenado con hasta 500 características y 8.192 filas; tablas mayores quedan fuera del régimen de entrenamiento.
- El autor documenta 13 colapsos de pérdida durante el entrenamiento, gestionados con retrocesos automáticos; el checkpoint publicado es el estado tras la etapa de tablas largas.
- Riesgo de degradación en dominios alejados del prior sintético de entrenamiento (SCM de TabICL), especialmente con tablas de muchas filas y características (véase la brecha en philippine).
- Licencia Apache 2.0 permite uso comercial, pero el modelo no incluye garantías de rendimiento ni de calibración en producción.
- No apto para tareas de texto, visión o audio; su uso se restringe a datos tabulares.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/aiden-jeon/minipfn-tabpfn-v2-5-classifier
- Repositorio de código: https://github.com/Aiden-Jeon/minipfn
- Paper TabPFN-2.5: https://arxiv.org/abs/2511.08667
- Repositorio oficial TabPFN: https://github.com/PriorLabs/TabPFN
- Prior TabICL: https://github.com/soda-inria/tabicl
- Modelo minipfn TabPFN v2: https://huggingface.co/aiden-jeon/minipfn-tabpfn-v2-classifier
