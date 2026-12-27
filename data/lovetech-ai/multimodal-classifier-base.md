# lovetech-ai/multimodal-classifier-base

## Resumen

`lovetech-ai/multimodal-classifier-base` es un codificador multimodal de 162,27 millones de parámetros desarrollado por LoveTech AI, diseñado para tareas de clasificación y regresión sobre tablas que combinan texto libre con columnas numéricas y categóricas. No es un modelo generativo: su salida son etiquetas de clase o valores continuos, por lo que encaja en pipelines de clasificación tabular donde antes se combinaban por separado un modelo de texto y un GBDT como LightGBM.

La relevancia del modelo radica en que unifica ambas señales en una sola arquitectura (`A6_tri_k64`) con atención global sobre hasta 7.991 tokens de texto y hasta 64 columnas nativas, manteniendo un coste computacional propio de un modelo de 150 M de parámetros. Su licencia Apache-2.0 y la ausencia declarada de conjuntos de entrenamiento no comerciales lo hacen apto para uso comercial con atribución.

El modelo se distribuye como tier intermedio de una familia de cinco variantes (de `tiny` a `large`) que comparten arquitectura y API (`MultimodalTablePreprocessor`), lo que permite escalar entre velocidad y precisión sin reescribir el código de integración.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `A6_tri_k64` (encoder transformer multimodal con `TriViewNumEncoder`, splice en capas 11/22, tabular skip y FiLM) |
| Parametros totales | 162.265.180 (162,27 M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Hasta 7.991 tokens de texto con atención global completa; hasta 64 columnas nativas (compresión Perceiver para K > 64) |
| Tipos de cuantizacion | fp32 (649 MB) y bf16 (325 MB) en los pesos publicados; no se detallan cuantizaciones GGUF/INT8 en la información disponible |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Apache-2.0 (atribución obligatoria mediante fichero `NOTICE`) |
| Formato de pesos | `safetensors` (repositorio de 0,6 GB) |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura propietaria `A6_tri_k64`, un encoder que procesa texto libre junto con columnas tabulares mediante un componente denominado `TriViewNumEncoder`. Este módulo representa los valores numéricos desde tres vistas complementarias: embeddings posicionales lineales de 32 dimensiones (`PLE-32`), codificaciones trigonométricas (`sin`/`cos`/`sign-log10`) y una representación textual del valor con tres cifras significativas. Las representaciones textuales y numéricas se fusionan mediante splice en las capas 11 y 22 del encoder, con conexiones residuales específicas para tablas (*tabular skip*) y modulación por Features (FiLM) para condicionar la atención en función de las variables tabulares.

El entrenamiento parte de un *warm start* del modelo `lovetech-ai/text-classifier-large` (150 M) y aplica destilación ortogonal desde dos profesores: un profesor neuronal de 417 M (`multimodal-classifier-large`) y un GBDT LightGBM entrenado con validación cruzada de 4 folds en modo OOF, sobre un total de 549 "mundos" sintéticos y reales. Adicionalmente, el modelo se describe como destilado desde el teacher de 417 M junto con el GBDT de 4 folds OOF. No se especifica en la información disponible el número exacto de tokens de entrenamiento, ni si se aplicó RLHF o DPO (no aplicable en un encoder de clasificación).

El modelo soporta cinco tipos de tarea: clasificación binaria, multiclase, ordinal, multilabel y regresión continua mediante discretización en 64 bins con pérdida HL-Gauss. También admite un modo `K = 0` de texto puro, lo que permite sustituir modelos de clasificación de texto sin degradación declarada (mejora de +0,08 F1 respecto a `text-classifier-large`).

## Capacidades

- Clasificación binaria, multiclase, ordinal y multilabel sobre registros que combinan texto libre, variables numéricas y variables categóricas.
- Regresión continua mediante discretización en 64 bins con HL-Gauss.
- Modo de texto puro (`K = 0`) para sustituir clasificadores de texto de la familia 150 M.
- Procesamiento de hasta 7.991 tokens de texto con atención global completa, sin ventana deslizante.
- Soporte nativo de hasta 64 columnas tabulares; compresión Perceiver para tablas más anchas.
- Robustez frente a parafraseo declarada por el autor (caída de 0,0005 en métrica).
- Capacidad de modelar interacciones texto × número, evaluada mediante el diagnóstico contrafactual de 36 mundos (habilidad de interacción 2x2 de 40,23 en clasificación y 73,23 en regresión).
- Idiomas: únicamente inglés.
- No dispone de generación de texto, tool calling, agentes, visión ni audio.

## Casos de uso

- Atención al cliente automatizada con enrutado de tickets: el modelo combina el texto libre de la incidencia con variables tabulares como antigüedad del cliente, importe del pedido o categoría de producto, y clasifica el ticket en departamento o prioridad en una sola pasada, con hasta 7.991 tokens de contexto por caso.
- Puntuación de riesgo crediticio o de fraude: sobre registros con descripción textual (notas del analista, observaciones) más importes, plazos y ratios numéricos, el modelo puede predecir tanto una clase de riesgo como una probabilidad continua mediante regresión con HL-Gauss, integrable en el pipeline de decisión como sustituto de un LightGBM más un clasificador de texto.
- Moderación de contenidos con señales numéricas: clasificación multilabel de publicaciones que incluyen texto largo y metadatos (número de reportes, antigüedad de la cuenta, ratio de interacciones); la atención global sobre 7.991 tokens permite procesar descripciones completas sin truncar.
- Clasificación de productos y catálogo: a partir de título, descripción y atributos numéricos (precio, peso, dimensiones) y categóricos, asignar taxonomías jerárquicas o etiquetas múltiples en modo multilabel.
- Análisis de reclamaciones de seguros: combinar la descripción libre del siniestro con importes, fechas y códigos de póliza para clasificar tipo de siniestro y estimar el importe en regresión, con despliegue en GPU a 2.608 docs/s en modo batch.
- Deduplicación y detección de registros duplicados en bases de datos maestras: el modo de texto puro y la fusión con columnas permiten detectar pares casi idénticos combinando similitud textual y coincidencia numérica.
- Migración de pipelines de clasificación de texto existentes: gracias al modo `K = 0` y a la mejora declarada de +0,08 F1 sobre `text-classifier-large`, se puede sustituir el modelo de texto por este sin modificar la interfaz de entrada.
- Clasificación ordinal para encuestas o satisfacción (NPS): el soporte explícito de tareas ordinales permite predecir la categoría de una escala ordenada combinando el comentario libre del cliente con métricas de uso.

## Benchmarks y rendimiento

Datos declarados por el autor (`verified: false` en el model-index):

| Tarea / conjunto | Metrica | Valor |
|---|---|---|
| Sealed 29-Untouched-Table (13 dominios), media N=1.000, 3 semillas | custom | 47,54 |
| Sealed 29-Untouched-Table, clasificacion N=1.000 | F1 | 49,53 |
| Sealed 29-Untouched-Table, regresion N=1.000 | R² | 43,13 |
| Sealed 29-Untouched-Table, media N=500, 3 semillas | custom | 44,13 |
| All 31-Table, media N=1.000, 3 semillas | custom | 45,93 |
| 36-World Held-Out Cross-Modal Counterfactual, clasificacion | F1 | 82,53 |
| 36-World Held-Out Cross-Modal Counterfactual, interaccion 2x2 clasificacion | custom | 40,23 |
| 36-World Held-Out Cross-Modal Counterfactual, regresion | R² | 78,29 |
| 36-World Held-Out Cross-Modal Counterfactual, interaccion 2x2 regresion | custom | 73,23 |

Win rate declarado sobre 29 tablas no vistas (N=1.000): supera a LightGBM en 24/29 (9/9 en regresión), a LightGBM+TF-IDF en 25/29, al híbrido GBDT de 4 folds en 21/29 y al modelo solo de texto de 150 M en 18/29. Estas cifras son autorreportadas y no constan verificadas de forma independiente.

## Requisitos de hardware

- VRAM estimada: los pesos completos ocupan 649 MB en fp32 y 325 MB en bf16. Con activaciones para texto de hasta 7.991 tokens y K=16, el consumo total en inferencia bf16 se sitúa, de forma estimada, entre 2 y 4 GB de VRAM en la longitud máxima, y por debajo de 1 GB con secuencias cortas (L=128-512).
- GPU recomendadas: el autor reporta medidas en RTX 5090; cabe con holgura en RTX 4090, RTX 3090, L40S, A100 y H100. Cabe en GPUs consumer de gama alta (RTX 4080, RTX 4070 Super) con margen amplio en bf16.
- Despliegue en CPU: sí, el autor indica 202,3 ms/doc (4,9 docs/s) en CPU con L=128 y K=16.
- Throughput GPU declarado (RTX 5090, bf16, K=16): 2.608 docs/s con L=128, 685 docs/s con L=512 y 123,5 docs/s con L=2048.
- Opciones de despliegue: `transformers` es la librería principal. El modelo requiere `custom_code`, por lo que la carga implica `trust_remote_code=True`. No se mencionan adaptadores GGUF, vLLM, TGI ni Ollama en la información proporcionada, lo que limita por ahora su despliegue con servidores de inferencia estándar sin desarrollo propio.
- La API `MultimodalTablePreprocessor` proporcionada por el autor es necesaria para preparar las columnas tabulares antes de la inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Sealed 29 (1k / 500) | Cls F1 (1k) | Reg R² (1k) | GPU L=512, K=16 | CPU L=128, K=16 | Licencia |
|---|---|---|---|---|---|---|---|
| `lovetech-ai/multimodal-classifier-large` | 417,1 M | 49,02 / 45,02 | 50,51 | 45,69 | 293 docs/s | 441,9 ms | Apache-2.0 |
| `lovetech-ai/multimodal-classifier-base` | 162,3 M | 47,54 / 44,13 | 49,53 | 43,13 | 685 docs/s | 202,3 ms | Apache-2.0 |
| `lovetech-ai/multimodal-classifier-small` | 74,8 M | 47,28 / 43,27 | 49,10 | 43,24 | 1.335 docs/s | 83,6 ms | Apache-2.0 |
| `lovetech-ai/multimodal-classifier-tiny` | 35,7 M | 45,50 / 42,94 | 47,12 | 41,92 | 2.493 docs/s | 32,9 ms | Apache-2.0 |

Frente a modelos externos de clasificación tabular mixta (TabPFN, modelos de ensamblado LightGBM+TF-IDF, clasificadores basados en BERT con concatenación de features), el autor reporta un win rate de 24/29 frente a LightGBM y 25/29 frente a LightGBM+TF-IDF, pero no se dispone de comparación numérica directa con esas alternativas en la información proporcionada.

## Limitaciones y advertencias

- El modelo solo admite inglés. La clasificación de texto en español no está soportada por defecto y requeriría adaptación o reentrenamiento.
- Es un modelo discriminativo: no genera texto, no razona secuencias largas de forma autoregresiva ni dispone de tool calling, agentes, visión o audio.
- El límite de 64 columnas nativas implica una compresión mediante Perceiver por encima de ese umbral, con impacto potencial en la precisión que no se cuantifica en la información disponible.
- Todos los benchmarks del model-index están marcados como `verified: false`; son resultados autorreportados sobre conjuntos propietarios de LoveTech AI ("Sealed 31-Table Suite", "36 Unseen-Industry Multimodal Counterfactual Worlds"), sin evaluación independiente pública.
- Requiere `trust_remote_code=True` por usar código personalizado (`lovetech_multimodal_classifier`), lo que implica auditar el código del repositorio antes de ejecutarlo en producción.
- Licencia Apache-2.0 con atribución obligatoria mediante fichero `NOTICE`. El autor declara 0 conjuntos de entrenamiento no comerciales, aunque esta afirmación no es verificable externamente.
- Riesgo de sesgo heredado de los datos de entrenamiento y del destilado desde el modelo de texto base: no se publican análisis de sesgo demográfico ni de subgrupos.
- Riesgo de alucinación entendido como falsos positivos de clasificación en dominios muy alejados de los 549 "mundos" de entrenamiento; la caída de rendimiento fuera de distribución no está documentada.
- El contexto de 7.991 tokens con atención global tiene coste cuadrático; en lotes grandes con textos muy largos el throughput cae a 123,5 docs/s (L=2048).
- Fecha de publicación reciente (diciembre de 2026) y ausencia de ecosistema de terceros (19 descargas, 0 likes en el momento de la consulta): comunidad y soporte mínimos, despliegue en vLLM/TGI/Ollama no documentado.

## Enlaces

- Hugging Face: https://huggingface.co/lovetech-ai/multimodal-classifier-base
- Tier superior: https://huggingface.co/lovetech-ai/multimodal-classifier-large
- Tier inferior: https://huggingface.co/lovetech-ai/multimodal-classifier-small
- Tier inferior: https://huggingface.co/lovetech-ai/multimodal-classifier-tiny
- Modelo base de texto declarado por el autor: https://huggingface.co/lovetech-ai/text-classifier-large
- No se han encontrado papers, blogs, repositorios de código ni demos adicionales en la información proporcionada.
