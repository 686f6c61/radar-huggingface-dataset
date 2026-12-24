# lovetech-ai/multimodal-classifier-tiny

## Resumen
`lovetech-ai/multimodal-classifier-tiny` es un codificador multimodal de 35,68 millones de parámetros desarrollado por LoveTech AI, diseñado para clasificación y regresión sobre datos tabulares que combinan texto libre, variables numéricas y variables categóricas. Forma parte de una familia de cinco codificadores que comparten la misma arquitectura `A6_tri_k64` y la misma API `MultimodalTablePreprocessor`, pensada para cubrir el frente de Pareto entre precisión y velocidad: este modelo es el escalón más pequeño, orientado a inferencia en tiempo real sobre CPU.

Su relevancia radica en que procesa hasta 7.991 tokens de texto con atención global completa junto con hasta 64 columnas nativas, manteniendo un coste de solo 32,9 ms por documento en CPU y 2.493 documentos por segundo en GPU con `L=512, K=16`. Con licencia Apache-2.0 y pesos en `safetensors`, está publicado en Hugging Face con el pipeline `tabular-classification` y soporte exclusivo para inglés.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | `A6_tri_k64`: `TriViewNumEncoder` (`PLE-32` + `sin/cos/sign-log10` + valor legible a 3 cifras significativas), splice en capas 5/10, Tabular Skip y FiLM; encoder transformer con atención global completa |
| Parámetros totales | 35.682.460 (35,68 M) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | Hasta 7.991 tokens de texto (atención global completa) + hasta 64 columnas nativas (compresión Perceiver para `K > 64`) |
| Tipos de cuantización | No disponible (el repo publica fp32 de 143 MB y bf16 de 71 MB según la model card; no se listan formatos cuantizados adicionales) |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Apache-2.0 (atribución requerida mediante el fichero `NOTICE`) |
| Formato de pesos | `safetensors` (requiere `custom_code` en `transformers`) |

## Arquitectura y entrenamiento
El modelo sigue la arquitectura `A6_tri_k64`, un codificador multimodal que representa las variables numéricas mediante tres vistas simultáneas: `PLE-32` (codificación numérica posicional), transformaciones `sin/cos/sign-log10` y el valor legible con tres cifras significativas (`TriViewNumEncoder`). Sobre esa representación se aplica un splice en las capas 5 y 10, un Tabular Skip y condicionamiento FiLM para fusionar texto, números y categorías. El texto se procesa con atención global completa hasta 7.991 tokens y las tablas admiten hasta 64 columnas nativas, con compresión Perceiver por encima de ese umbral.

Según la model card, el entrenamiento emplea destilación ortogonal sobre 549 "mundos" y no utiliza ningún conjunto de datos con restricciones no comerciales. El modelo soporta cinco tipos de tarea: binaria, multiclase, ordinal, multietiqueta y regresión continua (con cuantización en 64 bins mediante HL-Gauss). No se detalla en la información disponible el número total de tokens de entrenamiento, la composición exacta del dataset ni si hubo fases de RLHF o DPO.

## Capacidades
- Clasificación binaria, multiclase, ordinal y multietiqueta sobre tablas con texto, números y categorías.
- Regresión continua mediante cuantización en 64 bins con HL-Gauss.
- Procesamiento conjunto de texto libre (hasta 7.991 tokens) y hasta 64 columnas nativas; columnas adicionales mediante compresión Perceiver.
- Modo `K = 0` de texto puro, sin columnas tabulares.
- Ventana de contexto larga con atención global completa, no aproximada.
- Codificación numérica en tres vistas (`PLE-32`, `sin/cos/sign-log10` y valor legible a tres cifras significativas).
- Inferencia rápida en CPU (32,9 ms por documento a `L=128`).
- Soporte exclusivo de inglés.
- No se documentan capacidades de generación de texto, tool calling, agentes, visión ni audio.

## Casos de uso
- Clasificación de tickets de soporte en tiempo real: el modelo combina el texto libre del ticket con campos numéricos (antigüedad del cliente, importe, número de incidencias previas) y categóricos (plan, región) para asignar categoría y prioridad en unos 33 ms por documento en CPU.
- Scoring de riesgo en servicios serverless: al caber en 71 MB en bf16 y funcionar en CPU, puede desplegarse en workers sin GPU para puntuar solicitudes con texto descriptivo y variables financieras.
- Regresión de precios o valoraciones: la tarea de regresión continua con cuantización HL-Gauss permite estimar valores numéricos a partir de descripciones textuales y atributos tabulares (por ejemplo, tasaciones de inmuebles o de productos de segunda mano).
- Enrutamiento de correo y documentos administrativos: con hasta 7.991 tokens de contexto, puede clasificar documentos largos junto con metadatos estructurados (fecha, departamento, importe) en una sola pasada.
- Moderación y etiquetado multietiqueta a gran escala: el soporte de clasificación multietiqueta y su rendimiento de 2.493 documentos por segundo en GPU lo hacen adecuado para etiquetar corpus masivos con múltiples categorías simultáneas.
- Detección de fraude en transacciones con descripción textual: combinando el texto del comercio o de la nota de la transacción con importes y categorías, el modelo puede usarse como primer filtro de puntuación en un pipeline de fraude.
- Clasificación ordinal de satisfacción (encuestas NPS): la tarea ordinal permite predecir niveles ordenados a partir de comentarios abiertos y campos numéricos como la puntuación previa o la antigüedad.

## Benchmarks y rendimiento
Los siguientes resultados son los declarados por el autor en el `model-index` de la model card y no están verificados (`verified: false`).

| Tarea / conjunto | Métrica | Valor |
|---|---|---|
| Sealed 29-Untouched-Table Real-World Multimodal Holdout (13 dominios) | Untouched 29-Table Mean (N=1.000, 3 semillas) | 45,50 |
| Sealed 29-Untouched-Table Real-World Multimodal Holdout | Untouched 29-Table Classification (N=1.000, F1) | 47,12 |
| Sealed 29-Untouched-Table Real-World Multimodal Holdout | Untouched 29-Table Regression R² (N=1.000) | 41,92 |
| Sealed 29-Untouched-Table Real-World Multimodal Holdout | Untouched 29-Table Mean (N=500, 3 semillas) | 42,94 |
| Sealed 31-Table Multimodal Suite | All 31-Table Mean (N=1.000, 3 semillas) | 44,48 |
| 36-World Held-Out Cross-Modal Counterfactual Diagnostic | Classification Test Score (F1) | 77,09 |
| 36-World Held-Out Cross-Modal Counterfactual Diagnostic | Classification 2x2 Interaction Skill | -0,73 |
| 36-World Held-Out Cross-Modal Counterfactual Diagnostic | Regression Test R² | 72,08 |
| 36-World Held-Out Cross-Modal Counterfactual Diagnostic | Regression 2x2 Interaction Skill | 61,49 |

La model card declara además una tasa de victoria frente a `LightGBM` de 27/29 tablas (9/9 en regresión), frente a `LightGBM+TF-IDF` de 27/29, frente a un híbrido GBDT de 4 folds de 20/29 y frente a un modelo de texto de 150 M de 13/29. También reporta paridad con un encoder de texto puro de 150 M en clasificación (0,4550 frente a 0,4556) y una mejora de +3,4 en R² en regresión. No hay resultados de benchmarks estándar como MMLU, HumanEval o GSM8K en la información disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: 143 MB en fp32 y 71 MB en bf16 para los pesos; el consumo total depende del tamaño de lote, la longitud de texto (hasta 7.991 tokens) y el número de columnas.
- GPU recomendadas: la model card reporta 4.890, 2.493 y 581,3 documentos por segundo en una RTX 5090 en bf16 con `K=16` para `L=128`, `L=512` y `L=2048` respectivamente.
- CPU: 32,9 ms por documento (30,4 documentos por segundo) a `L=128, K=16`.
- Cabe en cualquier GPU consumer moderna e incluso en CPU o dispositivos edge, dado su tamaño de 36 M de parámetros.
- Opciones de despliegue: `transformers` con `custom_code` (requiere `trust_remote_code`); la model card no menciona soporte explícito para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: las cifras anteriores son las únicas publicadas por el autor; no hay mediciones independientes.

## Comparativa con modelos similares
La model card incluye una comparativa de la propia familia LoveTech AI, que comparte arquitectura, API y licencia:

| Modelo | Parámetros activos | Sealed 29 (1k / 500) | Cls (1k) | Reg R² (1k) | GPU L=512, K=16 | CPU L=128, K=16 |
|---|---|---|---|---|---|---|
| `multimodal-classifier-large` | 417,1 M | 49,02 / 45,02 | 50,51 | 45,69 | 293 docs/s | 441,9 ms |
| `multimodal-classifier-base` | 162,3 M | 47,54 / 44,13 | 49,53 | 43,13 | 685 docs/s | 202,3 ms |
| `multimodal-classifier-small` | 74,8 M | 47,28 / 43,27 | 49,10 | 43,24 | 1.335 docs/s | 83,6 ms |
| `multimodal-classifier-tiny` | 35,7 M | 45,50 / 42,94 | 47,12 | 41,92 | 2.493 docs/s | 32,9 ms |
| `multimodal-regressor-base` | 162,3 M | 47,41 / 43,87 | 49,03 | 43,82 | 685 docs/s | 202,3 ms |

No se dispone de comparaciones con modelos de terceros en la información proporcionada, salvo las tasas de victoria declaradas frente a `LightGBM`, `LightGBM+TF-IDF` y un encoder de texto de 150 M.

## Limitaciones y advertencias
- El modelo solo está entrenado y documentado para inglés; no hay soporte multilingüe declarado.
- Es un modelo de clasificación y regresión tabular, no un generador de texto: no debe usarse para tareas generativas, agentes o razonamiento multi-paso.
- Todos los resultados del `model-index` están marcados como no verificados por el autor y proceden de conjuntos de evaluación propietarios ("Sealed 31-Table" y "36-World"), lo que dificulta su reproducibilidad.
- La puntuación de "Skill" de interacción 2x2 en clasificación es negativa (-0,73), lo que sugiere limitaciones en la captura de interacciones complejas entre modalidades en ese diagnóstico.
- La licencia Apache-2.0 exige atribución mediante el fichero `NOTICE`; el uso comercial está permitido.
- El repo requiere `custom_code` y `trust_remote_code` en `transformers`, lo que implica ejecutar código del autor al cargar el modelo.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no existe validación externa de la comunidad.
- El repositorio fue creado y actualizado en diciembre de 2026, sin historial de versiones previo.
- Para tablas con más de 64 columnas se aplica compresión Perceiver, cuyas pérdidas de precisión no se cuantifican en la información disponible.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/lovetech-ai/multimodal-classifier-tiny
- `multimodal-classifier-large`: https://huggingface.co/lovetech-ai/multimodal-classifier-large
- `multimodal-classifier-base`: https://huggingface.co/lovetech-ai/multimodal-classifier-base
- `multimodal-classifier-small`: https://huggingface.co/lovetech-ai/multimodal-classifier-small
- `multimodal-regressor-base`: https://huggingface.co/lovetech-ai/multimodal-regressor-base
- Fichero `NOTICE` de atribución: https://huggingface.co/lovetech-ai/multimodal-classifier-tiny/blob/main/NOTICE
- No se han encontrado en la información disponible papers, blogs, repositorios de código ni demos adicionales.
