# Fazmaj/ModerTraen

## Resumen

ModerTraen es un modelo de clasificación de texto especializado en ciberseguridad, concretamente en la detección binaria de intrusiones en red. Se trata de un fine-tuning de `answerdotai/ModernBERT-base` realizado por el autor Fazmaj, que clasifica flujos de red (network flows) como benignos o maliciosos. El modelo recibe como entrada características extraídas por CICFlowMeter serializadas como pares `nombre=valor` ordenados, y devuelve una etiqueta binaria.

La relevancia del modelo radica en su enfoque: en lugar de usar un clasificador tabular tradicional, aprovecha un transformer encoder (ModernBERT) para procesar la representación textual de las características de flujo de red. Esto permite capturar interacciones complejas entre características que un modelo lineal o de árboles podría pasar por alto. Con 149,6 millones de parámetros y una ventana de contexto de 256 tokens, está diseñado para ser ligero y desplegable en entornos de producción con requisitos de latencia moderados.

El modelo se entrenó sobre una combinación de siete conjuntos de datos de referencia en detección de intrusiones (CIC-IDS2017, CSE-CIC-IDS2018, CIC-DDoS2019, entre otros), cubriendo 64 tipos de ataque distintos. Su licencia Apache 2.0 facilita la integración en productos comerciales, aunque las limitaciones documentadas por el autor sobre la naturaleza sintética de los datos de entrenamiento son un caveat importante para despliegues en tráfico real.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (transformer encoder con atención bidireccional y RoPE) |
| Parametros totales | 149.606.402 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 256 tokens (max_len de entrenamiento) |
| Tipos de cuantizacion | no disponible (pesos en safetensors, cuantización posible vía herramientas estándar) |
| Idiomas soportados | no disponible (la entrada son pares nombre=valor de características de red, no lenguaje natural) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

ModerTraen se basa en ModernBERT-base, un transformer encoder que incorpora innovaciones como atención con rotary positional embeddings (RoPE), alternancia entre atención local y global, y un preentrenamiento sobre 2 billones de tokens de código y texto. El fine-tuning realizado por Fazmaj adapta este backbone para la tarea de clasificación binaria de flujos de red, tratando cada flujo como una secuencia de pares `nombre=valor` ordenados alfabéticamente y canonicalizados mediante una función `canon()` y un diccionario de abreviaturas definido en `pcap_config.json`.

El entrenamiento se realizó durante 1 época con una tasa de aprendizaje de 5e-05, batch de 32 por GPU, longitud máxima de 256 tokens y entropía cruzada con pesos de clase para compensar el desbalance entre benignos y maliciosos. Los datos provienen de siete conjuntos: CIC-DDoS2019, CIC-DoS2017, CIC-IDS2017, CIC-IDS-Collection, CSE-CIC-IDS2018, IDS-Intrusion-CSV y Network-Intrusion-Dataset, con un split aleatorio de 124.889 filas de entrenamiento, 20.246 de validación y 111.265 de test, cubriendo 64 tipos de ataque. No se menciona uso de RLHF ni DPO; es un fine-tuning supervisado estándar.

## Capacidades

- Clasificación binaria de flujos de red: distingue entre tráfico benigno y malicioso a partir de características de CICFlowMeter.
- Detección de una amplia variedad de ataques: el modelo fue entrenado sobre 64 tipos de ataque, incluyendo DDoS, DoS (Hulk, Slowloris, GoldenEye, Rudy), fuerza bruta (SSH, FTP, web), escaneos de puertos, inyección SQL, XSS, Heartbleed, botnets, infiltración y ataques web lentos.
- Procesamiento de entradas estructuradas como texto: acepta filas CSV/Parquet serializadas en formato `nombre=valor` ordenado, lo que facilita la integración con pipelines de extracción de características existentes.
- Umbral de decisión ajustable: el autor documenta un umbral desplegado de 0,99 (frente al 0,198 ajustado en validación) para reducir falsas alarmas en producción.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso; es un clasificador puro.
- No tiene capacidades multilingües en el sentido tradicional, ya que su entrada no es lenguaje natural.
- No dispone de modo thinking ni capacidades de visión o audio.

## Casos de uso

- Detección de intrusiones en red en tiempo real: el modelo puede integrarse en un pipeline que extraiga características de flujo con CICFlowMeter y las serialice para que ModerTraen clasifique cada flujo como benigno o malicioso. Su tamaño (149M parámetros) permite inferencia en CPU o GPU modesta con latencia baja, adecuado para monitorización continua.
- Filtrado de falsos positivos en sistemas SIEM: con un umbral de 0,99, el modelo reduce falsas alarmas a un 0,13% según las pruebas del autor, lo que lo hace útil como segunda capa de verificación sobre alertas generadas por reglas heurísticas o firmas.
- Análisis forense de capturas PCAP: tras extraer flujos de un PCAP con CICFlowMeter, el modelo puede clasificar automáticamente cada flujo y priorizar la investigación de aquellos marcados como maliciosos, acelerando el triaje en incidentes.
- Clasificación de tráfico en entornos de laboratorio y pruebas de penetración: útil para validar que las herramientas de ataque generan tráfico detectable y para calibrar sensores de IDS en entornos controlados.
- Enriquecimiento de datasets de seguridad: el modelo puede etiquetar flujos no etiquetados en conjuntos de datos de red, facilitando la creación de corpus de entrenamiento para otros modelos o para validación de reglas.
- Monitorización de tráfico en entornos cloud y contenedores: integrado en un sidecar o en un pipeline de observabilidad, puede clasificar flujos este-oeste y norte-sur, ayudando a detectar movimiento lateral o exfiltración, siempre que las características de flujo sean compatibles con CICFlowMeter.
- Detección de ataques de fuerza bruta y escaneos: el modelo muestra recall superior al 99,9% en ataques como SSH Bruteforce, PortScan y DDoS LOIC HTTP, lo que lo hace adecuado para alertar sobre estos patrones en entornos expuestos.

## Benchmarks y rendimiento

Resultados en test (split aleatorio, umbral 0,198 ajustado en validación):

| Metrica | Benigno | Malicioso | Global |
|---|---|---|---|
| Precision | 0,9202 | 0,9901 | 0,9712 (weighted) |
| Recall | 0,9737 | 0,9688 | 0,9701 (weighted) |
| F1-score | 0,9462 | 0,9793 | 0,9704 (weighted) |
| Accuracy | — | — | 0,9701 |
| ROC-AUC | — | — | 0,9948 |

Resultados con umbral desplegado de 0,99 sobre 50.000 filas de CIC-IDS-Collection: falsa alarma 0,13%, precision 0,995, recall 94,9% (99,3% excluyendo Infiltración). El modelo es más débil en DoS lento y ataques web.

Detección por tipo de ataque (selección, umbral 0,198):

| Tipo de ataque | n | Detectado (%) | Prob. media |
|---|---|---|---|
| Infilteration | 3000 | 21,10 | 0,18 |
| Heartbleed | 4 | 50,00 | 0,48 |
| WebDDoS | 10 | 70,00 | 0,53 |
| Infiltration | 14 | 71,43 | 0,54 |
| UDPLag | 6 | 83,33 | 0,84 |
| Portmap | 81 | 87,65 | 0,86 |
| Brute Force Web | 220 | 92,73 | 0,92 |
| SQL Injection | 32 | 96,88 | 0,95 |
| DoS Slowbody | 116 | 98,28 | 0,98 |
| DoS Slowread | 528 | 98,30 | 0,96 |
| Botnet | 3000 | 99,53 | 0,99 |
| DoS Hulk | 3000 | 99,70 | 1,00 |
| PortScan | 3000 | 99,97 | 1,00 |
| DDoS LOIC HTTP | 3000 | 100,00 | 1,00 |
| SSH Bruteforce | 3000 | 100,00 | 1,00 |

No se han publicado comparaciones directas con otros modelos en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 0,6 GB (149,6M parámetros × 4 bytes). En fp16: ~0,3 GB. En int8: ~0,15 GB.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM es suficiente. Una NVIDIA T4, RTX 3060, RTX 4090, A100 o H100 pueden ejecutar el modelo sin problemas; el cuello de botella será el preprocesamiento de características, no el modelo.
- Cabe en cualquier GPU de consumo actual e incluso en CPU: con 149M parámetros, la inferencia en CPU es viable para lotes pequeños, aunque para alto throughput se recomienda GPU.
- Opciones de despliegue: Al ser un modelo de clasificación de texto estándar en safetensors, puede servirse con Hugging Face Transformers, Text Embeddings Inference (TEI), o exportarse a ONNX para inferencia optimizada. No se menciona soporte nativo en vLLM, llama.cpp u Ollama, aunque al ser un encoder (no un modelo generativo) no son las herramientas habituales para este tipo de modelo.
- Latencia y throughput estimados: no disponibles en la información proporcionada. Dado el tamaño y la longitud de contexto (256 tokens), se espera una latencia de milisegundos por lote en GPU moderna, pero no hay cifras oficiales.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. Como referencia cualitativa, se podría comparar con clasificadores tabulares tradicionales (XGBoost, Random Forest) entrenados sobre los mismos datasets, o con otros fine-tunings de ModernBERT para tareas de seguridad, pero no hay datos de rendimiento de esos modelos en la información disponible para establecer una comparación rigurosa.

| Modelo | Parámetros | Contexto | Licencia | Enfoque |
|---|---|---|---|---|
| ModerTraen | 149,6M | 256 tokens | Apache 2.0 | Clasificación binaria de flujos de red con ModernBERT |
| XGBoost / Random Forest (referencia) | no disponible | no aplica | variable | Clasificación tabular sobre características de flujo |
| Otros fine-tunings de ModernBERT para seguridad | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Los datasets CIC son generados en laboratorio; el autor advierte explícitamente que los modelos entrenados sobre ellos suelen degradarse en tráfico real o en otros datasets. Esto es crítico para producción.
- El split aleatorio produce puntuaciones optimistas; el autor recomienda comprobar los resultados con split por dataset antes de confiar en el modelo en otros entornos.
- Rendimiento débil en ataques de DoS lento e infiltración: la detección de Infilteration es solo del 21,10% con el umbral de validación, y el modelo tiene dificultades con ataques web lentos.
- El umbral desplegado de 0,99 reduce falsas alarmas pero también el recall (94,9% frente a 96,88% en test con umbral 0,198), lo que puede dejar pasar ataques sutiles.
- La entrada debe seguir estrictamente el formato de serialización `nombre=valor` ordenado y las características de CICFlowMeter; cualquier desviación en el preprocesamiento puede degradar el rendimiento.
- No hay información sobre sesgos demográficos o de otro tipo, pero al ser un modelo de seguridad, existe riesgo de sesgo hacia patrones específicos de los datasets de entrenamiento.
- Riesgo de alucinación no aplica en el sentido generativo, pero sí existe riesgo de clasificaciones erróneas (falsos positivos y negativos) en tráfico fuera de distribución.
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantías sobre el rendimiento en entornos reales.
- El modelo tiene solo 10 descargas y 0 likes en Hugging Face, lo que indica que no ha sido validado por la comunidad; úsese con precaución en producción.

## Enlaces

- Hugging Face: https://huggingface.co/Fazmaj/ModerTraen
- Modelo base: https://huggingface.co/answerdotai/ModernBERT-base
- Paper de ModernBERT: no disponible en la información proporcionada
- Repositorio o demo: no disponible en la información proporcionada
- Datasets de referencia: CIC-IDS2017, CSE-CIC-IDS2018, CIC-DDoS2019 (enlaces no proporcionados en la información disponible)
