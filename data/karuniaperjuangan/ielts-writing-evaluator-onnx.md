# karuniaperjuangan/ielts-writing-evaluator-onnx

## Resumen

El modelo `ielts-writing-evaluator-onnx` es un regresor multi-cabeza desarrollado por el usuario `karuniaperjuangan` que predice las cuatro bandas oficiales de IELTS Academic Writing (Task Achievement/Task Response, Coherence & Cohesion, Lexical Resource y Grammatical Range & Accuracy) además de la banda global (Overall Band) en una escala de 1,0 a 9,0. Está construido sobre el backbone `Alibaba-NLP/gte-modernbert-base` (149 millones de parámetros, arquitectura ModernBERT con RoPE y GeGLU) y fusiona los estados ocultos del transformer con 16 características lingüísticas deterministas calculadas de forma local.

Su relevancia radica en que está empaquetado en ONNX (opset 17) y cuantizado en 8 bits (`MatMulNBits` con `block_size=32` y `QUInt8` en las operaciones Gather), lo que reduce el tamaño de 598,73 MB en FP32 a 164,34 MB y permite ejecutarlo íntegramente en navegador mediante `onnxruntime-web` con WASM o WebGPU. Está entrenado con datasets públicos de ensayos IELTS (Task 1 y Task 2) y soporta descripciones de gráficos visuales para la tarea 1, emparejándose opcionalmente con `onnx-community/granite-docling-258M-ONNX` para extraer datos de gráficos.

La longitud de contexto es de hasta 768 tokens, suficiente para ensayos completos de Task 1 y Task 2 sin truncamiento. La licencia es Apache 2.0 y el idioma soportado es únicamente inglés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (RoPE + GeGLU) con fusión de 16 características lingüísticas y 5 cabezas de regresión |
| Parametros totales | 149 millones (backbone `Alibaba-NLP/gte-modernbert-base`) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 768 tokens |
| Tipos de cuantizacion | FP32 (598,73 MB) y 8 bits ONNX: `QUInt8` en Gather + weight-only `MatMulNBits` con `block_size=32` (164,34 MB) |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (opset 17, atención eager) |
| Pipeline | text-classification (regresión multi-salida) |
| Entradas | `input_ids: int64[1, L]`, `attention_mask: int64[1, L]`, `features: float32[1, 16]` |
| Salida | `scores: float32[1, 5]` (overall, task, coherence, lexical, grammar) |
| Calibración | Afín, definida en `calibration.json`; redondeo posterior a incrementos de 0,5 bandas |
| Tamano del repositorio | 0,2 GB |

## Arquitectura y entrenamiento

El modelo parte de `Alibaba-NLP/gte-modernbert-base`, un transformer encoder de 149 millones de parámetros con atención RoPE y activaciones GeGLU, capaz de procesar hasta 768 tokens. Sobre ese backbone se aplica un pooling por atención que produce un vector de representación del ensayo, que se concatena con 16 características lingüísticas deterministas (entre ellas `task_number_norm`, `word_count_log`, `min_words_ratio`, `sentence_count_log`, `paragraph_count_norm` y `avg_words_per_sentence`). El vector concatenado se estandariza con los parámetros de `calibration.json` y alimenta cinco cabezas de regresión que predicen las bandas IELTS.

El entrenamiento utiliza tres datasets públicos: `hai2131/IELTS-essays-task-1` (que incluye descripciones de gráficos y diagramas en formato `Visual Data: ...`), `ndtran0101/writing9-ielts-essays` y `chillies/IELTS-writing-task-2-evaluation`. Para la tarea 1, el modelo puede emparejarse en navegador con `onnx-community/granite-docling-258M-ONNX` (o especificaciones estructuradas de gráficos) para verificar localmente cifras y tendencias. La exportación a ONNX se realizó en opset 17 con atención eager para mantener paridad bit a bit con FP32; la cuantización usa `QUInt8` en Gather y `MatMulNBits` de 8 bits con `block_size=32` para preservar las activaciones GeGLU en FP32. No se especifica en la información disponible el número total de tokens de entrenamiento, la composición exacta del dataset ni si se aplicó RLHF o DPO.

## Capacidades

- Regresión multi-indicador de IELTS Academic Writing: predice simultáneamente `overall`, `task`, `coherence`, `lexical` y `grammar` en escala 1,0-9,0.
- Evaluación de Task 1 y Task 2: distingue el tipo de tarea mediante la característica `task_number_norm` y el dataset de entrenamiento.
- Soporte de descripciones visuales para Task 1: acepta texto con hechos de gráficos (`Visual Data: ...`) y puede combinarse con un extractor de documentos ONNX (`granite-docling-258M-ONNX`) para verificar cifras localmente.
- Ejecución en navegador: compatible con `onnxruntime-web` sobre WASM y WebGPU, sin necesidad de backend.
- Inferencia local y offline: el modelo y la calibración caben en 0,2 GB de repositorio.
- Calibración configurable: la salida cruda se transforma con una función afín y se redondea a incrementos de 0,5 bandas.
- No dispone de generación de texto, tool calling, agentes, capacidades multimodales nativas ni soporte multilingüe (solo inglés).

## Casos de uso

- Evaluación automática de ensayos IELTS en plataformas de preparación: el modelo predice las cinco bandas en una sola pasada y permite mostrar al estudiante una retroalimentación desglosada por criterio oficial sin depender de un servicio en la nube.
- Corrección en el navegador para academias y autoaprendizaje: al ejecutarse con `onnxruntime-web` sobre WASM o WebGPU, el ensayo no sale del dispositivo del usuario, lo que reduce costes de servidor y problemas de privacidad.
- Integración en pipelines de corrección masiva: con 164,34 MB en 8 bits y una ventana de 768 tokens, se pueden procesar lotes de ensayos en CPU o GPU de forma económica para calibrar rúbricas o detectar casos atípicos.
- Evaluación de Task 1 con gráficos: combinando el modelo con `granite-docling-258M-ONNX` para extraer cifras y tendencias de un gráfico, se puede comprobar si el ensayo describe correctamente los datos visuales antes de puntuar `task`.
- Filtrado y priorización de ensayos en un LMS: usar la banda `overall` y el indicador `task` para ordenar entregas y dirigir la revisión humana hacia los casos con mayor incertidumbre (por ejemplo, predicciones con diferencia entre indicadores).
- Monitorización de progreso de estudiantes: registrar las cinco bandas a lo largo del tiempo para detectar qué criterio (coherencia, léxico o gramática) mejora o se estanca y ajustar el plan de estudio.
- Investigación sobre scoring automático: el modelo sirve como línea base reproducible en ONNX para comparar técnicas de cuantización o de fusión de características en tareas de regresión de bandas.

## Benchmarks y rendimiento

Validación combinada retenida (2991 ensayos de Task 1 y Task 2):

| Indicador | MAE (bandas) | RMSE | Pearson r | QWK (0,5 banda) | Dentro de ±0,5 | Dentro de ±1,0 |
|---|---:|---:|---:|---:|---:|---:|
| `overall` | 0,648 | 0,901 | 0,818 | 0,805 | 69,2% | 85,7% |
| `task` | 0,898 | 1,201 | 0,663 | 0,628 | 53,6% | 75,1% |
| `coherence` | 0,844 | 1,130 | 0,719 | 0,691 | 55,4% | 77,8% |
| `lexical` | 0,739 | 1,060 | 0,802 | 0,791 | 63,5% | 81,9% |
| `grammar` | 0,842 | 1,263 | 0,798 | 0,791 | 59,9% | 77,8% |
| **Media** | **0,794** | — | **0,760** | **0,741** | — | — |

Desglose de Task 1 (con hechos de gráficos visuales):

| Indicador | MAE (bandas) | RMSE | Pearson r | QWK (0,5 banda) | Dentro de ±0,5 | Dentro de ±1,0 |
|---|---:|---:|---:|---:|---:|---:|
| `overall` | 0,394 | 0,540 | 0,934 | 0,930 | 85,9% | 95,8% |
| `task` | 0,475 | 0,624 | 0,877 | 0,861 | 78,8% | 94,3% |
| `coherence` | 0,486 | 0,637 | 0,924 | 0,919 | 77,3% | 94,7% |
| `lexical` | 0,504 | 0,648 | 0,907 | 0,901 | 77,3% | 95,3% |
| `grammar` | 0,562 | 0,762 | 0,915 | 0,910 | 70,8% | 90,5% |
| **Media** | **0,484** | — | **0,911** | **0,904** | — | — |

Desglose de Task 2:

| Indicador | MAE (bandas) | RMSE | Pearson r | QWK (0,5 banda) | Dentro de ±0,5 | Dentro de ±1,0 |
|---|---:|---:|---:|---:|---:|---:|
| `overall` | 0,775 | 1,035 | 0,758 | 0,738 | 60,8% | 80,7% |
| `task` | 1,110 | 1,404 | 0,579 | 0,531 | 41,0% | 65,5% |
| `coherence` | 1,025 | 1,309 | 0,580 | 0,524 | 44,4% | 69,3% |
| `lexical` | 0,857 | 1,216 | 0,764 | 0,750 | 56,5% | 75,1% |
| `grammar` | 0,983 | 1,451 | 0,742 | 0,733 | 54,4% | 71,4% |
| **Media** | **0,950** | — | **0,685** | **0,655** | — | — |

Evaluación externa fuera de distribución (`chillies/IELTS-writing-task-2-evaluation`, test, 491 muestras):

| Metrica | Valor |
|---|---|
| Overall MAE | 0,7791 bandas |
| Pearson r | 0,7026 |
| QWK | 0,7005 |

Paridad FP32 frente a ONNX de 8 bits (64 ensayos):

| Metrica | Valor |
|---|---|
| Diferencia absoluta media de puntuación | 0,0324 bandas |
| Diferencia máxima | 0,2137 bandas |
| MAE FP32 | 0,5492 |
| MAE ONNX 8 bits | 0,5452 |

## Requisitos de hardware

- Huella del modelo: 164,34 MB en ONNX de 8 bits (598,73 MB en FP32); el repositorio completo ocupa 0,2 GB.
- VRAM estimada para inferencia: por debajo de 1 GB en la mayoría de configuraciones; el modelo cabe en cualquier GPU de consumo y también en CPU.
- GPU recomendadas: no requiere GPU dedicada. Funciona en CPU y en cualquier GPU integrada o discreta compatible con WebGPU (por ejemplo, RTX 3060 o superior para WebGPU en navegador).
- Cabe en GPU de consumo: sí, en toda la gama actual (GTX 1650, RTX 3050, RTX 4060, RTX 4090), así como en Apple Silicon y en dispositivos móviles con WASM.
- Opciones de despliegue: `onnxruntime-web` (WASM y WebGPU) para navegador; `onnxruntime` para Python/C++ en servidor; `transformers.js` para integración web; no se documentan despliegues con vLLM, TGI, llama.cpp ni Ollama porque el modelo es un encoder ONNX y no un modelo generativo.
- Latencia y throughput: no se han publicado mediciones de latencia o throughput en la información disponible. El tamaño reducido y la ventana de 768 tokens sugieren inferencias de milisegundos a decenas de milisegundos por ensayo en GPU y de decenas a cientos de milisegundos en CPU, pero no hay cifras oficiales.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `karuniaperjuangan/ielts-writing-evaluator-onnx` | 149 M (backbone) | 768 tokens | Regresión multi-indicador IELTS Academic Writing | Apache 2.0 | Hugging Face, ONNX para navegador |
| `Alibaba-NLP/gte-modernbert-base` | 149 M | 8192 tokens | Embeddings de texto general | Apache 2.0 | Hugging Face |
| `onnx-community/granite-docling-258M-ONNX` | 258 M | No disponible | Extracción de documentos y gráficos | No disponible | Hugging Face |
| Otros evaluadores de ensayos IELTS públicos | No disponible | No disponible | Scoring de ensayos | Variable | No disponible |

No se dispone en la información proporcionada de benchmarks comparativos frente a otros evaluadores de IELTS, por lo que no es posible establecer una comparación cuantitativa con alternativas de la misma tarea.

## Limitaciones y advertencias

- Solo soporta inglés: no está entrenado ni validado para otros idiomas.
- Desempeño desigual entre tareas: el MAE medio en Task 2 es de 0,950 bandas frente a 0,484 en Task 1; el indicador `task` en Task 2 tiene un MAE de 1,110 y solo un 41,0% de predicciones dentro de ±0,5 bandas, lo que lo hace poco fiable para corrección automática de alta precisión en esa tarea.
- Riesgo de alucinación en la evaluación: al ser un regresor, puede asignar bandas inconsistentes con el contenido real del ensayo, especialmente en textos atípicos o fuera de la distribución de entrenamiento (el MAE externo en Task 2 sube a 0,7791 bandas).
- Dependencia de la calibración: las salidas crudas requieren aplicar la transformación afín de `calibration.json` y redondear a 0,5 bandas; omitir este paso produce puntuaciones incorrectas.
- Dependencia de las características lingüísticas: las 16 características deterministas deben calcularse de forma idéntica a la del entrenamiento; discrepancias en el conteo de palabras, frases o párrafos degradan la predicción.
- Task 1 requiere contexto visual: para evaluar correctamente la tarea 1 con gráficos es necesario aportar los hechos visuales (`Visual Data: ...`) o emparejar el modelo con un extractor de documentos; sin ellos, el indicador `task` pierde fiabilidad.
- Licencia Apache 2.0: permite uso comercial, pero no se ofrece garantía ni soporte; el autor no documenta sesgos específicos ni auditorías de equidad.
- No es un modelo generativo: no produce explicaciones ni retroalimentación textual; solo devuelve cinco puntuaciones numéricas.
- Fecha de creación del repositorio: 24 de diciembre de 2026, con 0 descargas y 0 likes en el momento de la consulta, lo que indica que no existe validación comunitaria ni mantenimiento demostrado.

## Enlaces

- Hugging Face: https://huggingface.co/karuniaperjuangan/ielts-writing-evaluator-onnx
- Modelo base: https://huggingface.co/Alibaba-NLP/gte-modernbert-base
- Extractor de documentos ONNX: https://huggingface.co/onnx-community/granite-docling-258M-ONNX
- Dataset Task 1: https://huggingface.co/datasets/hai2131/IELTS-essays-task-1
- Dataset de ensayos IELTS: https://huggingface.co/datasets/ndtran0101/writing9-ielts-essays
- Dataset de evaluación Task 2: https://huggingface.co/datasets/chillies/IELTS-writing-task-2-evaluation
