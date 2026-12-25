# MarcinZarkowski/ettin-sec-classifier

## Resumen

`MarcinZarkowski/ettin-sec-classifier` es un clasificador multi-etiqueta de texto en inglés, afinado a partir del encoder `jhu-clsp/ettin-encoder-32m` (arquitectura ModernBERT), que asigna de forma independiente una puntuación sigmoide a cada fragmento de un documento SEC (10-K, 10-Q, 20-F, 40-F, 6-K) para diez categorías temáticas relacionadas con información financiera y operativa: ingresos por segmento, ingresos geográficos, clientes, proveedores, competidores, huella operativa, socios y participaciones, exposición comercial y regulatoria, y sensibilidad a riesgos de mercado.

Su propósito es actuar como filtro rápido: dado un documento extenso troceado en fragmentos, el modelo puntúa cada fragmento y permite seleccionar únicamente los pasajes relevantes antes de enviarlos a un modelo de extracción de mayor tamaño. Con 32 millones de parámetros, licencia MIT y exportación a ONNX con batch y longitud dinámicos, está diseñado para ejecutarse a bajo coste en pipelines de procesamiento masivo de filings.

El modelo se entrenó con unos 37.600 fragmentos etiquetados procedentes de 361 empresas, con separación por hash de compañías entre train, validación y test para evitar fuga de datos. Es relevante ahora porque combina un encoder moderno y compacto con un caso de uso muy concreto (enrutamiento previo de pasajes en análisis financiero automatizado) y publica umbrales por categoría calibrados para un 90 % de recall en validación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (encoder transformer), fine-tuning de `jhu-clsp/ettin-encoder-32m` |
| Parametros totales | 32.034.826 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 2.048 tokens (truncado en entrenamiento e inferencia) |
| Tipos de cuantizacion | no disponible (se distribuye en safetensors y ONNX; no se documentan cuantizaciones específicas) |
| Idiomas soportados | inglés (`en`) |
| Licencia | MIT |
| Formato de pesos | safetensors (raíz) y ONNX (carpeta `onnx/`, opset 17, batch y longitud dinámicos) |

## Arquitectura y entrenamiento

El modelo es un encoder ModernBERT de 32 millones de parámetros, afinado para clasificación multi-etiqueta mediante una cabeza de clasificación con activación sigmoide independiente por cada una de las diez categorías. La entrada se trunca a 2.048 tokens, igual que durante el entrenamiento.

El conjunto de entrenamiento contiene aproximadamente 37.600 fragmentos etiquetados procedentes de 361 empresas. Los pasajes centrales se etiquetan con 1,0 y las menciones secundarias con 0,4, lo que introduce etiquetas suaves en el objetivo. Los pesos positivos se equilibran entre tipos de formulario para que los pasajes de 10-Q, 20-F y 6-K no queden diluidos por los 10-K. Las empresas se dividen por hash en train, validación y test, de modo que ninguna compañía de test aparece en entrenamiento. No se documenta el uso de RLHF ni DPO, algo esperable en un encoder de clasificación.

## Capacidades

- Clasificación multi-etiqueta de fragmentos de documentos SEC en diez categorías: `SEGMENT_REVENUE`, `GEOGRAPHIC_REVENUE`, `PRODUCT_AND_MARKET_REVENUE`, `CUSTOMERS`, `SUPPLIERS_AND_INPUTS`, `COMPETITORS`, `OPERATIONS_FOOTPRINT`, `PARTNERS_AND_OWNERSHIP`, `TRADE_AND_POLICY_EXPOSURE` y `MARKET_RISK_SENSITIVITY`.
- Salida de puntuaciones sigmoide independientes por categoría, con umbrales por etiqueta calibrados en validación para un 90 % de recall.
- Procesamiento de fragmentos de hasta 2.048 tokens; los fragmentos más largos se truncan.
- Exportación ONNX con batch y longitud dinámicos, apta para despliegue en CPU o GPU con runtime ONNX.
- No soporta tool calling, agentes, razonamiento multi-paso, visión, audio ni modo de pensamiento: es un encoder de clasificación, no un modelo generativo.
- Capacidad multilingüe limitada al inglés.

## Casos de uso

- Filtrado previo en pipelines de extracción financiera: el modelo puntúa cada fragmento de un 10-K o 10-Q y solo los pasajes con puntuación alta se envían a un LLM de extracción, reduciendo el coste de inferencia sobre documentos de cientos de páginas.
- Detección de concentración de clientes: la categoría `CUSTOMERS` permite localizar pasajes donde se mencionan clientes concretos o concentraciones de ingresos, útil para análisis de riesgo de contraparte.
- Mapeo de exposición geográfica: `GEOGRAPHIC_REVENUE` y `OPERATIONS_FOOTPRINT` permiten construir un índice de países y emplazamientos mencionados en cada filing para análisis de exposición internacional.
- Seguimiento de riesgos regulatorios y comerciales: `TRADE_AND_POLICY_EXPOSURE` identifica pasajes sobre aranceles, sanciones, controles de exportación y regulación, aunque con el rendimiento más bajo del modelo (AP 0,49).
- Análisis competitivo automatizado: `COMPETITORS` es la categoría con mejor rendimiento (AP 0,86, precisión 0,88) y sirve para extraer menciones de competidores nombrados en secciones de competencia y riesgo.
- Indexación y búsqueda semántica de archivo SEC: etiquetar fragmentos de miles de filings permite construir un índice filtrable por temática para búsquedas posteriores o para alimentar un motor de recuperación.
- Enrutamiento de documentos para revisión humana: con umbrales calibrados al 90 % de recall, el modelo puede priorizar qué pasajes revisa un analista, minimizando falsos negativos en las categorías de mayor interés.

## Benchmarks y rendimiento

Resultados en test sobre 12.851 fragmentos de 105 empresas no vistas, con umbral 0,5:

| Etiqueta | AP | Precision | Recall |
|---|---|---|---|
| SEGMENT_REVENUE | 0,79 | 0,61 | 0,82 |
| GEOGRAPHIC_REVENUE | 0,83 | 0,68 | 0,80 |
| PRODUCT_AND_MARKET_REVENUE | 0,76 | 0,69 | 0,71 |
| CUSTOMERS | 0,70 | 0,63 | 0,66 |
| SUPPLIERS_AND_INPUTS | 0,70 | 0,50 | 0,77 |
| COMPETITORS | 0,86 | 0,88 | 0,72 |
| OPERATIONS_FOOTPRINT | 0,85 | 0,70 | 0,85 |
| PARTNERS_AND_OWNERSHIP | 0,66 | 0,59 | 0,79 |
| TRADE_AND_POLICY_EXPOSURE | 0,49 | 0,57 | 0,47 |
| MARKET_RISK_SENSITIVITY | 0,79 | 0,76 | 0,72 |

Macro F1 a umbral 0,5: 0,686. El repositorio incluye además un `evaluation.json` con umbrales por categoría elegidos en validación para un 90 % de recall y el informe de test.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo tiene 32 millones de parámetros; en fp32 ocupa aproximadamente 128 MB de pesos y en fp16 unos 64 MB, más el estado de activaciones y el tokenizador. Cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de VRAM libre es suficiente; modelos como RTX 3060, RTX 4090, A100 o H100 no suponen ninguna limitación. También puede ejecutarse en CPU con el export ONNX.
- Cabe en GPU consumer: sí, en cualquier GPU consumer moderna e incluso en equipos sin GPU mediante ONNX Runtime.
- Opciones de despliegue: `transformers` (PyTorch con safetensors), ONNX Runtime (carpeta `onnx/`, opset 17, batch y longitud dinámicos), y servidores de inferencia compatibles con modelos de clasificación de `transformers` como TGI. No se documenta soporte específico de llama.cpp ni Ollama, ya que es un encoder de clasificación y no un modelo generativo.
- Latencia y throughput estimados: no disponibles en la información proporcionada. Dado el tamaño de 32 millones de parámetros y la ventana de 2.048 tokens, el coste por fragmento es bajo, pero no se publican cifras medidas.

## Comparativa con modelos similares

No se han publicado comparativas con otros clasificadores SEC en la información disponible. Como referencia estructural, el modelo base `jhu-clsp/ettin-encoder-32m` comparte arquitectura ModernBERT y tamaño (32 millones de parámetros), pero es un modelo de propósito general sin las diez etiquetas específicas de filings. No se dispone de datos de benchmarks de alternativas como clasificadores basados en DeBERTa o en LLMs afinados para la misma tarea, por lo que la comparativa cuantitativa no está disponible.

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `MarcinZarkowski/ettin-sec-classifier` | 32 M | 2.048 tokens | Clasificación multi-etiqueta de fragmentos SEC (10 etiquetas) | MIT | Hugging Face, safetensors y ONNX |
| `jhu-clsp/ettin-encoder-32m` | 32 M | no disponible | Encoder base ModernBERT de propósito general | no disponible en la información | Hugging Face |
| Alternativas de clasificación SEC | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Rendimiento desigual por categoría: `TRADE_AND_POLICY_EXPOSURE` obtiene AP 0,49 y recall 0,47 a umbral 0,5, muy por debajo del resto; no es fiable como filtro único para esa temática.
- `SUPPLIERS_AND_INPUTS` tiene precisión 0,50 a umbral 0,5, lo que implica una tasa alta de falsos positivos si se usa con ese umbral.
- El modelo solo admite inglés y está entrenado exclusivamente con documentos SEC en inglés; no debe esperarse buen rendimiento en otros idiomas ni en documentos no financieros.
- Los fragmentos de más de 2.048 tokens se truncan, por lo que la información relevante situada al final de un fragmento largo puede perderse.
- Es un clasificador, no un extractor: no genera texto ni extrae valores; su salida son puntuaciones por etiqueta que deben interpretarse con umbrales calibrados.
- Las etiquetas suaves (1,0 para pasajes centrales y 0,4 para menciones secundarias) implican que las puntuaciones no son probabilidades calibradas de presencia binaria; los umbrales por categoría de `evaluation.json` están pensados para 90 % de recall en validación y deben revisarse en el dominio de aplicación.
- El modelo se creó y actualizó en diciembre de 2026 según los metadatos del Hub, con 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de uso en producción ni de validación independiente.
- Licencia MIT: permite uso comercial, modificación y redistribución con atribución y sin garantía; conviene conservar el aviso de copyright.
- Riesgo de sesgo derivado del conjunto de 361 empresas: la distribución de sectores, tamaños y tipos de formulario puede no representar el universo completo de emisores SEC, y el rendimiento puede degradarse en compañías pequeñas o en formularios poco representados.

## Enlaces

- Hugging Face: https://huggingface.co/MarcinZarkowski/ettin-sec-classifier
- Modelo base: https://huggingface.co/jhu-clsp/ettin-encoder-32m
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la información proporcionada.
