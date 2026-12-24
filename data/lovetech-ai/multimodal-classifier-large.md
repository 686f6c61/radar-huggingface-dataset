# lovetech-ai/multimodal-classifier-large

## Resumen

`lovetech-ai/multimodal-classifier-large` es un encoder multimodal de 417 millones de parámetros desarrollado por LoveTech AI que unifica texto libre, variables numéricas y variables categóricas en una única pasada de extremo a extremo. Resuelve la clasificación tabular (binaria, multiclase, ordinal y multietiqueta) y la regresión continua, tareas que tradicionalmente requieren dos pipelines separados: un modelo de lenguaje para las columnas de texto y un modelo de gradient boosting para las columnas numéricas y categóricas.

El modelo emplea la arquitectura propietaria `A6_tri_k64`, con un `TriViewNumEncoder` que codifica cada valor numérico desde tres vistas (PLE-32, sin/cos/sign-log10 y representación legible a 3 cifras significativas), empalme en las capas 14 y 28, saltos tabulares y condicionamiento FiLM. Admite hasta 7.991 tokens de texto con atención global completa y hasta 64 columnas nativas mediante compresión tipo Perceiver.

Su relevancia actual radica en que supera en 25 de 29 tablas no vistas a LightGBM (9 de 9 en regresión) y en 24 de 29 a LightGBM+TF-IDF, según declara el autor, todo bajo licencia Apache-2.0 y con 0 conjuntos de datos de entrenamiento no comerciales. El repositorio ocupa 1,7 GB y se distribuye en formato safetensors para transformers.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `A6_tri_k64`: encoder multimodal de texto y tabla; `TriViewNumEncoder` (PLE-32 + sin/cos/sign-log10 + valor legible a 3 cifras significativas) con empalme en capas 14 y 28, saltos tabulares y FiLM; Perceiver para compresion cuando K > 64 |
| Parametros totales | 417.075.036 (417,08 M) |
| Parametros activos | No es MoE: los 417,08 M están activos en cada inferencia (`1.668 MB` en fp32, `834 MB` en bf16) |
| Longitud de contexto | Hasta 7.991 tokens de texto con atención global completa (100 %); hasta K ≤ 64 columnas nativas, con compresión Perceiver por encima de 64 |
| Tipos de cuantizacion | No disponible en la información proporcionada (pesos publicados en safetensors; el autor menciona fp32 y bf16 como referencia) |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Apache-2.0 (atribución obligatoria mediante el archivo `NOTICE`) |
| Formato de pesos | safetensors (librería transformers, `custom_code`) |

## Arquitectura y entrenamiento

El modelo es un encoder multimodal, no un decoder generativo. La pieza diferencial es el `TriViewNumEncoder`, que representa cada valor numérico simultáneamente mediante codificación posicional por expansión de características (PLE-32), transformaciones sinusoidal y logarítmica con signo (sin/cos/sign-log10) y una cadena legible de 3 cifras significativas. Estas vistas se fusionan en las capas 14 y 28 del backbone mediante empalme (`splice`), combinadas con saltos tabulares y modulación FiLM entre modalidades. El modo `K = 0` permite operar como un clasificador de texto puro sin columnas tabulares.

Según la model card, el entrenamiento cubrió 549 "mundos" reales y sintéticos contrafactuales con permisos comerciales, con un total de 3,08 millones de filas. Tras el entrenamiento principal se aplicó un ajuste de enfriamiento (`cooldown`) de 800 pasos orientado a regresión y razonamiento entre modalidades. La regresión continua se formula como una predicción de distribución de 64 bins mediante HL-Gauss. No se menciona el uso de RLHF ni DPO, lo cual es coherente con un encoder supervisado y no generativo.

## Capacidades

- Clasificación tabular en cinco tipos de tarea: binaria, multiclase, ordinal, multietiqueta y regresión continua (64 bins HL-Gauss).
- Fusión nativa de texto libre, variables numéricas y variables categóricas en una sola pasada de extremo a extremo.
- Modo de texto puro (`K = 0`) cuando la tabla no aporta columnas.
- Contexto de texto largo: hasta 7.991 tokens con atención global completa, adecuado para descripciones extensas o campos concatenados.
- Ancho de tabla nativo de hasta 64 columnas, ampliable mediante compresión Perceiver.
- Razonamiento de interacciones 2x2 entre modalidades: el autor reporta una habilidad de interacción de 58,79 en clasificación y 85,92 en regresión en su diagnóstico contrafactual.
- Predicción múltiple simultánea de etiquetas en tareas multietiqueta.
- No se describe soporte de tool calling, function calling, agentes, visión por imagen ni audio.

## Casos de uso

- Clasificación de riesgo crediticio con texto y números: combina variables numéricas de solvencia, categorías de producto y notas libres del expediente en una única inferencia, evitando el ensamblaje de un modelo de lenguaje y un GBDT independientes.
- Detección de fraude en transacciones: el modelo consume importes, códigos de comercio y descripciones textuales de forma conjunta; el autor reporta una tasa de aciertos del 25/29 frente a LightGBM en conjuntos no vistos.
- Enrutamiento de tickets de soporte con metadatos: clasificación multiclase de incidencias usando el cuerpo del ticket, la categoría del cliente y la antigüedad del contrato como columnas tabulares, en una pasada con hasta 7.991 tokens de contexto.
- Puntuación de leads (regresión): predicción de valor de conversión como variable continua con campos numéricos, geografía y descripción textual del lead.
- Etiquetado multietiqueta de catálogos de producto: asignación simultánea de varias etiquetas de taxonomía a partir de la descripción textual, el precio, la categoría y el stock.
- Modelos de propensión y forecasting de demanda con notas operativas: regresión continua sobre series de negocio combinando métricas numéricas de histórico con comentarios textuales de incidencias.
- Clasificación ordinal de severidad o prioridad: tareas con etiquetas ordenadas (baja, media, alta, crítica) donde un GBDT requiere tratamiento ad hoc del orden y este encoder lo modela dentro de la formulación de 64 bins.
- Procesamiento por lotes de documentos tabulares en CPU: con 441,9 ms por documento y 2,3 documentos por segundo en CPU a `L=128, K=16`, resulta viable para pipelines offline sin GPU.

## Benchmarks y rendimiento

Los siguientes datos son declarados por el autor del modelo y figuran como no verificados (`verified: false`) en el model-index.

| Benchmark (según el autor) | Metrica | Valor |
|---|---|---|
| LoveTech AI Sealed 31-Table (29 estrictamente no vistas), media 29 tablas (N=1.000, 3 semillas) | custom | 49,02 |
| LoveTech AI Sealed 31-Table, 29 no vistas, clasificación (N=1.000) | F1 | 50,51 |
| LoveTech AI Sealed 31-Table, 29 no vistas, regresión (N=1.000) | R² | 45,69 |
| LoveTech AI Sealed 31-Table, media 29 tablas (N=500, 3 semillas) | custom | 45,02 |
| LoveTech AI Sealed 31-Table, media de las 31 tablas (N=1.000, 3 semillas) | custom | 47,49 |
| 36-World Held-Out Cross-Modal Counterfactual Diagnostic, clasificación | F1 | 88,34 |
| 36-World Held-Out Cross-Modal Counterfactual Diagnostic, habilidad de interacción 2x2 en clasificación | custom | 58,79 |
| 36-World Held-Out Cross-Modal Counterfactual Diagnostic, regresión | R² | 87,07 |
| 36-World Held-Out Cross-Modal Counterfactual Diagnostic, habilidad de interacción 2x2 en regresión | custom | 85,92 |

Tasa de victorias declarada (N=1.000, 29 tablas no vistas): frente a LightGBM, 25/29 (9/9 en regresión); frente a LightGBM+TF-IDF, 24/29; frente a híbrido GBDT con validación cruzada de 4 particiones, 22/29; frente a un modelo solo de texto de 150 M, 20/29. La model card también afirma una mejora de +7,4 puntos frente al híbrido GBDT con validación cruzada y de +9,1 puntos con N=500.

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otras) en la información disponible.

## Requisitos de hardware

- Tamaño en memoria: 1.668 MB en fp32 y 834 MB en bf16, lo que corresponde a una huella de pesos de entre 0,83 y 1,67 GB; el repositorio completo ocupa 1,7 GB.
- GPU recomendadas: el autor reporta datos medidos en una RTX 5090 en bf16. Por tamaño, también cabe con holgura en RTX 4090, A100, H100 y L40S, cargando los pesos en bf16 o fp16.
- GPU de consumo: sí, cabe en cualquier GPU consume con 8 GB o más de VRAM; el cuello de botella en ese rango será el ancho de contexto (hasta 7.991 tokens con atención global cuadrática en el texto).
- Throughput declarado en GPU (K=16, longitud de texto 128/512/2.048, RTX 5090 en bf16): 1.152, 293 y 58,5 documentos por segundo respectivamente.
- Throughput declarado en CPU (K=16, `L=128`): 441,9 ms por documento, equivalente a 2,3 documentos por segundo.
- Opciones de despliegue: `transformers` con `custom_code` y `MultimodalTablePreprocessor` como API de preprocesado. El autor no documenta vLLM, llama.cpp, Ollama ni TGI; al ser un encoder de clasificación y no un modelo generativo, estas herramientas no son la vía natural de despliegue. El modo CPU lo hace apto para microservicios sin acelerador.
- Latencia estimada: dependiente del ancho de tabla y de la longitud de texto; con `K=16` y `L=128` en CPU, 441,9 ms por documento.

## Comparativa con modelos similares

El autor publica una familia de cinco modelos con la misma arquitectura `A6_tri_k64`, la misma API y la misma licencia Apache-2.0.

| Modelo | Parametros activos | Sealed 29 (1k / 500) | Cls (1k) | Reg R² (1k) | GPU `L=512, K=16` | CPU `L=128, K=16` | Enfoque |
|---|---|---|---|---|---|---|---|
| `multimodal-classifier-large` (este modelo) | 417,1 M | 49,02 / 45,02 | 50,51 | 45,69 | 293 docs/s | 441,9 ms | Máxima precisión en GPU |
| `multimodal-classifier-base` | 162,3 M | 47,54 / 44,13 | 49,53 | 43,13 | 685 docs/s | 202,3 ms | Servicio en producción con GPU |
| `multimodal-classifier-small` | 74,8 M | 47,28 / 43,27 | 49,10 | 43,24 | 1.335 docs/s | 83,6 ms | Alto rendimiento y CPU por debajo de 100 ms |
| `multimodal-classifier-tiny` | 35,7 M | 45,50 / 42,94 | 47,12 | 41,92 | 2.493 docs/s | 32,9 ms | Tiempo real en CPU y dispositivos de borde |
| `multimodal-regressor-base` | 162,3 M | 47,41 / 43,87 | 49,03 | 43,82 | 685 docs/s | 202,3 ms | Regresión continua dedicada |

Frente a alternativas externas, la comparación que publica el autor es frente a LightGBM, LightGBM+TF-IDF, un híbrido GBDT con validación cruzada de 4 particiones y un clasificador de texto de 150 M. La tasa de victorias declarada en las 29 tablas no vistas es 25/29, 24/29, 22/29 y 20/29 respectivamente. No se proporcionan números absolutos desglosados de esos competidores en la información disponible.

## Limitaciones y advertencias

- Validación: todos los resultados del model-index figuran como `verified: false`; son cifras declaradas por el autor, no reproducidas de forma independiente.
- Idiomas: el modelo declara únicamente inglés; el rendimiento en texto en castellano u otros idiomas no está evaluado y previsiblemente será inferior.
- Dominio: los benchmarks utilizan conjuntos propietarios del autor ("Sealed 31-Table" y "36 Unseen-Industry Multimodal Counterfactual Worlds") no disponibles públicamente, lo que impide una verificación externa.
- Riesgo de degradación fuera de dominio: la media en las 29 tablas no vistas (49,02) es sustancialmente inferior a la del diagnóstico contrafactual (F1 88,34), lo que indica alta varianza según el tipo de tabla.
- Sin capacidad generativa: es un encoder de clasificación y regresión; no genera texto, no ejecuta tool calling y no sirve como base para agentes conversacionales.
- Código personalizado: los pesos dependen de `custom_code` y de la API `MultimodalTablePreprocessor`; la integración requiere confiar en el código remoto del repositorio.
- Licencia Apache-2.0 con atribución obligatoria mediante el archivo `NOTICE`: cualquier redistribución o derivado debe conservar esa atribución.
- Repositorio nuevo: creado el 23 de diciembre de 2026, con 0 descargas y 0 likes del Hub en el momento de la consulta; no hay evidencia comunitaria de uso en producción.
- Trazabilidad de datos: la afirmación de "0 conjuntos de datos de entrenamiento no comerciales" procede solo del autor y no está acompañada de un desglose auditable en la información disponible.
- Sesgos: no se documenta ningún análisis de sesgo sobre los datos de entrenamiento.

## Enlaces

- [Modelo en Hugging Face: lovetech-ai/multimodal-classifier-large](https://huggingface.co/lovetech-ai/multimodal-classifier-large)
- [lovetech-ai/multimodal-classifier-base](https://huggingface.co/lovetech-ai/multimodal-classifier-base)
- [lovetech-ai/multimodal-classifier-small](https://huggingface.co/lovetech-ai/multimodal-classifier-small)
- [lovetech-ai/multimodal-classifier-tiny](https://huggingface.co/lovetech-ai/multimodal-classifier-tiny)
- [lovetech-ai/multimodal-regressor-base](https://huggingface.co/lovetech-ai/multimodal-regressor-base)
- [Archivo NOTICE del repositorio](https://huggingface.co/lovetech-ai/multimodal-classifier-large/blob/main/NOTICE)
- No se han encontrado en la información proporcionada papers, blogs, repositorios de código ni demos adicionales.
