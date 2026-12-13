# flintglass/PrismDiff-Small

## Resumen

PrismDiff-Small es un codificador de 140 millones de parámetros derivado de jhu-clsp/mmBERT-small, afinado por Flintglass Labs para una tarea muy concreta: la revisión automática de pull requests a partir del diff de Git y la categorización de bugs en ocho clases. El modelo no genera texto, sino que clasifica secuencias y devuelve una etiqueta entre nueve posibles (aprobación limpia más ocho tipos de defecto), lo que lo convierte en una pieza de infraestructura para pipelines de CI/CD en lugar de un asistente conversacional.

La arquitectura subyacente es ModernBERT en su variante multilingüe pequeña, con 140.645.001 parámetros y una ventana de contexto que hereda del modelo base. Se distribuye en dos formatos de pesos con paridad numérica verificada: safetensors para PyTorch y un ONNX FP32 con una diferencia máxima absoluta de 7,00e-06 frente a PyTorch. El autor descarta explícitamente la cuantización INT8 dinámica porque degradaba la precisión sobre el conjunto de test completo de 1.000 diffs.

Su relevancia práctica está en la relación coste/rendimiento: según la model card, supera a modelos frontera de decenas de miles de millones de parámetros en su propio benchmark sintético de pares contrafactuales, con una precisión por pares del 79,60 % frente al 53,80 % de Gemma-4-31B-IT o el 47,00 % de GPT-OSS-120B. Es un modelo de nicho, entrenado sobre datos 100 % sintéticos, por lo que sus cifras deben leerse con cautela respecto a su generalización a código real.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | ModernBERT (encoder transformer bidireccional), base jhu-clsp/mmBERT-small |
| Parámetros totales | 140.645.001 |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible en la información proporcionada |
| Tipos de cuantización | FP32 (PyTorch y ONNX); INT8 dinámico probado y descartado por pérdida de precisión; no se publican otros formatos |
| Idiomas soportados | en, multilingual |
| Licencia | Apache-2.0 para el afinado; pesos base bajo MIT (JHU-CLSP), con aviso de copyright preservado en LICENSE-mmBERT y NOTICE |
| Formato de pesos | safetensors, ONNX (onnx/model.onnx, 563,1 MB) |
| Pipeline | text-classification (AutoModelForSequenceClassification, num_labels=9) |
| Tamaño del repositorio | 1,2 GB |
| Etiquetas de salida | 0 APPROVE; 1 off_by_one_boundary; 2 null_empty_edge_case; 3 security_auth_bypass; 4 state_mutation_aliasing; 5 numerical_rounding_overflow; 6 ordering_tiebreak_logic; 7 error_handling_swallow; 8 expiry_window_logic |

## Arquitectura y entrenamiento

El modelo parte de mmBERT-small, un encoder ModernBERT multilingüe de 140M de parámetros, y se afina como clasificador de secuencias estándar con nueve etiquetas. Al ser un encoder bidireccional y no un modelo generativo, no emplea decodificación autorregresiva ni modos de razonamiento extendido; la salida es directamente una distribución sobre las nueve clases. No se documentan en la información disponible detalles sobre el número total de tokens de entrenamiento, la composición exacta del corpus más allá de su origen sintético, ni si se aplicaron técnicas de RLHF o DPO (poco probables en un clasificador de este tipo).

El conjunto de datos es flintglass/PrismDiff-Hard-Corpus, descrito como diffs de pull request contrafactuales 100 % sintéticos, verificados por ejecución y distribuidos en 14 dominios de entrenamiento. La partición de test (hard_test) contiene 500 pares contrafactuales que equivalen a 1.000 diffs, cubriendo 4 dominios no vistos. La síntesis se realizó con una pipeline de doble modelo (openai/gpt-oss-120b y google/gemma-4-26b-a4b-it) bajo licencia Apache-2.0. El checkpoint seleccionado es el de la época 5 y el umbral de decisión 0,2 se eligió sobre validation.jsonl (300 pares en 2 dominios disjuntos), con una precisión por pares de validación del 77,33 %. La innovación destacable no es arquitectónica sino de empaquetado: la paridad exacta FP32 entre PyTorch y ONNX permite desplegar en onnxruntime sin código personalizado y sin deriva numérica apreciable.

## Capacidades

- Clasificación de diffs de Git en nueve categorías: una de aprobación y ocho de defecto (límites off-by-one, casos nulos o vacíos, bypass de autenticación, aliasing con mutación de estado, redondeo y desbordamiento numérico, lógica de desempate en ordenaciones, errores silenciados y lógica de ventanas de expiración).
- Detección binaria de bug frente a diff limpio, con umbral de decisión configurable (0,2 ajustado en validación o 0,5 por defecto).
- Categorización multiclase del tipo de defecto en las ocho clases definidas.
- Soporte multilingüe heredado del modelo base mmBERT, aunque el corpus de afinado está orientado a inglés.
- Ejecución nativa en transformers y onnxruntime sin código adicional.
- No dispone de generación de texto, tool calling, capacidades de agente, visión, audio ni modo de razonamiento extendido: es exclusivamente un clasificador.

## Casos de uso

- Puerta de calidad en CI/CD: integrar el modelo como paso previo al merge que clasifique cada diff entrante y bloquee automáticamente los que caigan en security_auth_bypass o error_handling_swallow, con la ventaja de que el coste por inferencia es mínimo al ser un encoder de 140M y ejecutarse en ONNX.
- Priorización de la cola de revisión: etiquetar los PRs por tipo de defecto para enrutar los de state_mutation_aliasing o numerical_rounding_overflow a revisores especializados, usando la categorización de ocho clases como señal de triaje.
- Pre-filtro antes de un LLM grande: descartar con PrismDiff-Small los diffs claramente limpios (clase APPROVE) y reservar las llamadas a modelos generativos caros solo para los casos dudosos, reduciendo el coste total del pipeline.
- Análisis retrospectivo de repositorios: procesar el historial de commits y clasificar los diffs para construir métricas de qué tipos de bug se concentran en qué módulos o equipos.
- Detección de regresiones en lógica de expiración y caché: la clase expiry_window_logic está pensada para señalar cambios en ventanas de validez, útil en sistemas de tokens, sesiones o TTLs.
- Formación y revisión asistida: usar las etiquetas como sugerencia para revisores junior, mostrando el tipo de defecto detectado junto al diff para orientar la revisión humana.
- Despliegue en entornos con recursos limitados: al caber en CPU con ONNX FP32 y no requerir GPU, puede ejecutarse en runners de CI estándar o en el propio servidor de Git.

## Benchmarks y rendimiento

Resultados sobre PrismDiff-Hard (hard_test, n = 500 pares contrafactuales / 1.000 diffs, 4 dominios no vistos), copiados de la model card:

| Modelo | Precisión por pares ↑ | F1 de bug ↑ | FPR en benignos difíciles ↓ | Recall de bug ↑ | Precisión de categoría 8 clases ↑ |
|---|---:|---:|---:|---:|---:|
| PrismDiff-Small (umbral 0,20, ajustado en validación, 140M) | 79,60 % | 88,68 % | 7,20 % | 85,40 % | 79,80 % |
| PrismDiff-Small (umbral 0,50 por defecto, 140M) | 77,80 % | 87,20 % | 4,00 % | 80,40 % | 75,80 % |
| Gemma-4-31B-IT | 53,80 % | 75,88 % | 26,60 % | 77,40 % | 63,40 % |
| Qwen3.8-27B | 51,80 % | 76,49 % | 35,00 % | 83,60 % | 66,00 % |
| Qwen3.6-35B-A3B | 50,40 % | 74,88 % | 35,00 % | 80,80 % | 63,00 % |
| GPT-OSS-120B | 47,00 % | 74,62 % | 41,80 % | 84,40 % | 63,80 % |
| DeepSeek-V3.2 | 39,20 % | 73,12 % | 53,40 % | 88,40 % | 72,00 % |

Los modelos frontera se evaluaron en modo zero-shot, mientras que PrismDiff-Small fue afinado sobre el corpus. El autor advierte que todas las particiones, aunque disjuntas por dominio e integradas por diffs únicos, provienen de la misma pipeline sintética de doble modelo, por lo que la comparación mide el ajuste al dominio sintético y no necesariamente el rendimiento sobre código real.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo en FP32 ocupa aproximadamente 563 MB en ONNX y un tamaño similar en safetensors; con activaciones y overhead de runtime, menos de 2 GB en cualquier configuración.
- GPU recomendadas: cualquier GPU con al menos 2 GB de memoria sirve; una RTX 4090 o A100 está sobredimensionada para este modelo. Es perfectamente viable en CPU.
- Cabe en cualquier GPU de consumo, incluidas GTX 1650, RTX 3060 o superiores, y también en iGPU con suficiente memoria compartida.
- Opciones de despliegue: transformers (AutoModelForSequenceClassification), onnxruntime (recomendado por la paridad FP32 verificada), y servidores de inferencia compatibles con modelos de clasificación. No se documentan integraciones específicas con vLLM, llama.cpp, Ollama o TGI, que están orientados a modelos generativos.
- Latencia y throughput: no disponibles en la información proporcionada. Al ser un encoder de 140M en FP32, se espera un throughput alto en CPU y muy alto en GPU, pero no se publican cifras medidas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Precisión por pares (benchmark del autor) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PrismDiff-Small | 140M | no disponible | 79,60 % (umbral 0,20) | Apache-2.0 (afinado) + MIT (base) | Hugging Face, ONNX incluido |
| Gemma-4-31B-IT | 31B | no disponible | 53,80 % | no disponible en la información | Hugging Face |
| Qwen3.8-27B | 27B | no disponible | 51,80 % | no disponible en la información | Hugging Face |
| GPT-OSS-120B | 120B (MoE) | no disponible | 47,00 % | no disponible en la información | Hugging Face |

No se han identificado en la información proporcionada clasificadores especializados comparables de tamaño similar (por ejemplo, otros encoders afinados para revisión de diffs), por lo que la comparativa se limita a los modelos frontera usados como baseline por el autor.

## Limitaciones y advertencias

- Sesgo de dominio sintético: el corpus de entrenamiento y test es 100 % sintético y generado por la misma pipeline de dos modelos, lo que puede inflar las métricas y reducir la generalización a código real escrito por humanos.
- Riesgo de falsos negativos en bugs no contemplados: el modelo solo reconoce las ocho categorías definidas; defectos de otro tipo (rendimiento, concurrencia, fugas de memoria) no están cubiertos y probablemente se clasifiquen como APPROVE.
- Falsos positivos en benignos difíciles: incluso con el umbral ajustado, la tasa de falsos positivos es del 7,20 % sobre diffs benignos difíciles, lo que puede generar ruido si se usa como bloqueo automático sin revisión humana.
- Dependencia del umbral: las métricas cambian notablemente entre 0,20 y 0,50; el umbral debe calibrarse sobre el dominio de cada usuario, no adoptarse a ciegas.
- Limitaciones de idioma: aunque el modelo base es multilingüe, el corpus de afinado está orientado a inglés; el rendimiento en diffs con comentarios o identificadores en otros idiomas no está documentado.
- Longitud de contexto: no se especifica en la información disponible, lo que impide garantizar el comportamiento en diffs muy largos; conviene truncar o dividir los diffs extensos.
- Restricciones de licencia: el afinado es Apache-2.0, pero la redistribución de los pesos derivados debe conservar el aviso MIT del modelo base en LICENSE-mmBERT; conviene revisar ambos textos antes de uso comercial.
- Advertencia de producción: al ser un clasificador de una sola etiqueta por secuencia, no proporciona explicaciones ni localización del defecto dentro del diff; debe combinarse con herramientas de revisión para dar contexto al desarrollador.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/flintglass/PrismDiff-Small
- Dataset de entrenamiento: https://huggingface.co/datasets/flintglass/PrismDiff-Hard-Corpus
- Modelo base: https://huggingface.co/jhu-clsp/mmBERT-small
- Repositorio de ModernBERT (referencia arquitectónica): no disponible en la información proporcionada
- Paper de mmBERT: no disponible en la información proporcionada
- Demo o espacio interactivo: no disponible en la información proporcionada
