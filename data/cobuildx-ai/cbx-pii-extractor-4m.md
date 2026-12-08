# CobuildX-AI/cbx-pii-extractor-4M

## Resumen

cbx-pii-extractor-4M es un modelo de clasificación de tokens (token classification) especializado en la detección y extracción de información personal identificable (PII) en textos en inglés. Lo desarrolla CobuildX-AI y forma parte de una familia de cuatro tamaños (4M, 17M, 32M y 68M) que comparten arquitectura y esquema de etiquetas. El modelo devuelve, para cada valor sensible detectado, su posición exacta (inicio y fin) y una de 18 etiquetas posibles, lo que permite construir pipelines de redacción o anonimización sin post-procesado heurístico.

La versión 4M es la más pequeña y rápida de la familia: 4.060.709 parámetros reales (unos 16 MB), con un tiempo de inferencia de aproximadamente 26 ms por cada 1.000 tokens en CPU y 5 ms en GPU. Está construida como una versión destilada del modelo de 17M, al que se le han eliminado capas y reducido el vocabulario, y se ha reentrenado con destilación de conocimiento desde el modelo de 68M. El resultado es un modelo de despliegue extremadamente ligero, apto para entornos con recursos limitados o para filtrar grandes volúmenes de texto en tiempo casi real.

Su relevancia actual radica en que ofrece un equilibrio poco habitual entre tamaño (4M de parámetros) y precisión en una tarea crítica para cumplimiento normativo (RGPD, HIPAA, etc.). Aunque no alcanza la precisión de sus hermanos mayores en mensajes de chat, supera a alternativas mucho más pesadas como Presidio con spaCy en varios benchmarks públicos y mantiene una tasa de falsos positivos muy baja (0,08 valores por cada 1.000 caracteres en texto sin PII).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo ModernBERT (atención completa y local alternada), destilada del modelo de 17M |
| Parametros totales | 4.060.709 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 7.999 tokens (lectura en una sola pasada; textos más largos se dividen automáticamente) |
| Tipos de cuantizacion | No disponible (se distribuye en safetensors y ONNX; no se detallan cuantizaciones) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, ONNX (model.onnx) |

## Arquitectura y entrenamiento

El modelo es un transformer encoder de tipo ModernBERT con una mezcla de atención completa y local. Para reducir el tamaño desde el modelo base de 17M, se conservaron 4 de sus 7 capas (las capas 0, 2, 4 y 6), manteniendo así la alternancia entre atención completa y local. El vocabulario se recortó de 50.368 a 16.000 tokens, seleccionando los más frecuentes en los datos de entrenamiento; los términos raros se dividen en subpalabras, por lo que cualquier texto puede procesarse, pero es obligatorio usar el tokenizer incluido en el repositorio y no el de Ettin. Además, la tabla de embeddings se comprime: cada token se almacena como 112 números que se expanden a 256 mediante una matriz compartida, lo que requiere cargar el modelo con el script `pii.py` del repositorio (la carga con `AutoModel` estándar no funciona).

El entrenamiento se realizó sobre los mismos datos que la versión 0.2 del modelo de 17M, combinando aprendizaje supervisado a partir de las etiquetas y destilación de conocimiento desde las predicciones del modelo de 68M. No se especifica el número exacto de tokens de entrenamiento ni la composición detallada del dataset, aunque se menciona que los benchmarks de evaluación (Privacy-Bench y PII-TRACE) nunca se usaron durante el entrenamiento. La versión actual es v0.3, que puede fijarse con `--revision v0.3`.

## Capacidades

- Detección y extracción de PII en texto en inglés con 18 etiquetas: PERSON, DATE_OF_BIRTH, EMAIL, PHONE, ADDRESS, BANK_ACCOUNT, PAYMENT_CARD, CUSTOMER_ID, NATIONAL_ID, PASSPORT, TAX_ID, DRIVERS_LICENSE, USERNAME, URL, IP_ADDRESS, SECRET, EMPLOYEE_ID y PATIENT_ID.
- Devuelve posiciones exactas (start/end) y etiqueta para cada valor, lo que facilita la redacción selectiva.
- Función de redacción integrada (`redact()`) que sustituye cada valor por su etiqueta o por una plantilla personalizada.
- Filtrado por etiquetas: permite limitar la extracción a un subconjunto de categorías (`labels=["PERSON", "EMAIL"]`).
- Manejo de textos largos mediante división automática en fragmentos de hasta 7.999 tokens.
- Inferencia en CPU y GPU, con soporte para ONNX Runtime (versión 1.23 o superior) que acelera textos cortos en CPU (2,4 ms frente a 3,8 ms para 128 tokens con 8 hilos).
- No soporta tool calling, agentes ni razonamiento multi-paso; es un modelo puramente extractivo.
- Capacidad multilingüe limitada al inglés.

## Casos de uso

- **Anonimización de documentos empresariales**: el modelo puede procesar páginas de documentos de negocio (656 páginas anotadas en Privacy-Bench) y redactar nombres, direcciones, cuentas bancarias y números de identificación antes de compartir los documentos con terceros o almacenarlos en repositorios menos seguros.
- **Filtrado de PII en mensajes de chat**: con 5.198 mensajes de chat evaluados en Privacy-Bench, el modelo detecta datos personales en conversaciones de soporte o atención al cliente; aunque su precisión en mensajes es menor (74,3% F1), su velocidad (26 ms por 1.000 tokens en CPU) permite procesar flujos de chat en tiempo real en servidores modestos.
- **Cumplimiento normativo en pipelines de datos**: integrado como paso previo a la ingesta en lagos de datos o sistemas de analítica, el modelo puede marcar o eliminar PII de logs, correos y registros antes de que lleguen a entornos de producción, ayudando a cumplir con RGPD o HIPAA.
- **Redacción de transcripciones y conversaciones**: en herramientas de transcripción de reuniones o llamadas, el modelo puede identificar y sustituir nombres, números de teléfono y direcciones en el texto transcrito, preservando el resto del contenido.
- **Preprocesamiento para modelos de lenguaje**: antes de enviar texto a un LLM externo, este extractor puede redactar la PII, reduciendo el riesgo de fuga de datos y el coste de tokens asociado a información sensible.
- **Detección de secretos en código y configuraciones**: la etiqueta SECRET cubre contraseñas, PINs, códigos de verificación, claves API y tokens; el modelo puede integrarse en hooks de pre-commit o en escáneres de repositorios para alertar sobre credenciales expuestas en texto plano.
- **Enmascaramiento en formularios y bases de datos**: en aplicaciones que reciben datos de usuario, el modelo puede validar y etiquetar campos sensibles (por ejemplo, distinguir un número de pasaporte de un número de teléfono) antes de almacenarlos, facilitando la clasificación automática de datos.

## Benchmarks y rendimiento

Resultados de exact-match span F1 en tres benchmarks públicos nunca usados en entrenamiento. Un valor solo cuenta si su inicio, fin y etiqueta son correctos.

| Modelo | Tamaño | Privacy-Bench docs | Privacy-Bench messages | PII-TRACE | GPU, 1.000 tokens | CPU, 1.000 tokens |
|---|---|---|---|---|---|---|
| cbx-pii-extractor-68M | 68M | 88,1% | 91,7% | 93,2% | 13 ms | 229 ms |
| cbx-pii-extractor-32M | 32M | 88,0% | 87,0% | 93,5% | 8 ms | 78 ms |
| cbx-pii-extractor-17M | 17M | 86,1% | 83,1% | 91,6% | 6 ms | 37 ms |
| **cbx-pii-extractor-4M** | 4M | **82,0%** | **74,3%** | **87,7%** | 5 ms | **26 ms** |
| PII-Tracer | 596M | 86,9% | 82,0% | 92,5% | 160 ms | – |
| GLiNER2-PII | 205M | 80,8% | 86,9% | 66,2% | 91 ms | – |
| Presidio (spaCy lg) | – | 82,4% | 85,8% | 64,7% | – | 85 ms |

En texto sin PII, el modelo marca 0,08 valores falsos por cada 1.000 caracteres, frente a 1,6–3,6 de otros modelos comparados. En PII-TRACE, la mayor parte de la brecha restante corresponde a fechas distintas de la fecha de nacimiento, que el modelo deliberadamente no etiqueta; sin contar fechas, alcanza 92,1% frente al 91,9% de PII-Tracer.

## Requisitos de hardware

- **VRAM estimada**: al tratarse de un modelo de 4M de parámetros (aproximadamente 16 MB en precisión completa), la inferencia requiere menos de 100 MB de VRAM en GPU, incluyendo overhead de activaciones y buffers.
- **GPU recomendadas**: cualquier GPU moderna sirve; el modelo cabe holgadamente en tarjetas de gama baja como GTX 1650, RTX 3050 o incluso iGPU con suficiente memoria compartida. En GPU de gama alta (A100, H100, RTX 4090) el cuello de botella será el lanzamiento de kernels, no la memoria.
- **Consumer GPU**: sí, cabe en cualquier GPU de consumo con al menos 1 GB de VRAM disponible; también funciona en CPU sin GPU.
- **Opciones de despliegue**: el repositorio incluye `pii.py` para PyTorch y `onnx_example.py` para ONNX Runtime (1.23 o superior). No se mencionan integraciones con vLLM, llama.cpp, Ollama o TGI, ya que no es un modelo generativo. La carga debe hacerse con el script propio del repositorio, no con `AutoModel` estándar.
- **Latencia y throughput**: 26 ms por 1.000 tokens en CPU (8 hilos) y 5 ms en GPU. Para textos cortos en CPU, ONNX Runtime reduce la latencia a 2,4 ms por 128 tokens frente a 3,8 ms con PyTorch.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Privacy-Bench docs | Privacy-Bench messages | PII-TRACE | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|---|
| cbx-pii-extractor-4M | 4M | 7.999 | 82,0% | 74,3% | 87,7% | Apache 2.0 | Hugging Face |
| cbx-pii-extractor-17M | 17M | 7.999 | 86,1% | 83,1% | 91,6% | Apache 2.0 | Hugging Face |
| PII-Tracer | 596M | No disponible | 86,9% | 82,0% | 92,5% | No disponible | No disponible |
| GLiNER2-PII | 205M | No disponible | 80,8% | 86,9% | 66,2% | No disponible | No disponible |
| Presidio (spaCy lg) | No disponible | No disponible | 82,4% | 85,8% | 64,7% | No disponible | No disponible |

El modelo de 4M es el más pequeño de la comparativa y el más rápido en CPU (26 ms por 1.000 tokens), con una precisión en documentos que iguala o supera a Presidio y GLiNER2-PII, aunque queda por debajo en mensajes de chat. Frente a su hermano de 17M, sacrifica entre 4 y 9 puntos de F1 a cambio de ser 4 veces más pequeño y aproximadamente 1,4 veces más rápido en CPU.

## Limitaciones y advertencias

- **Solo inglés**: el modelo está entrenado y evaluado únicamente en inglés; su rendimiento en otros idiomas no está garantizado.
- **Precisión en chat**: en mensajes conversacionales, el F1 cae al 74,3%, con la mayor parte del error concentrada en nombres propios en mensajes de chat. Para este caso de uso se recomienda el modelo de 17M o superior.
- **Fechas no cubiertas**: solo se etiqueta DATE_OF_BIRTH; otras fechas (citas, fechas de transacción, etc.) no se detectan deliberadamente, lo que puede ser una limitación en dominios donde todas las fechas son sensibles.
- **Riesgo de alucinación**: al ser un modelo extractivo, no genera texto libre, pero puede producir falsos positivos (0,08 por cada 1.000 caracteres en texto sin PII) y falsos negativos en entidades poco frecuentes o con formatos atípicos.
- **Carga no estándar**: requiere el script `pii.py` del repositorio; la carga con `AutoModel` estándar no funciona debido a la tabla de embeddings comprimida y al tokenizer recortado.
- **ONNX con operador propietario**: el modelo ONNX usa el operador de atención fusionada de ONNX Runtime (`com.microsoft.MultiHeadAttention`), por lo que otros runtimes ONNX pueden no cargarlo.
- **Licencia Apache 2.0**: permite uso comercial sin restricciones adicionales, pero no se ofrece garantía alguna sobre la exactitud de la detección; para aplicaciones críticas de cumplimiento se recomienda validación adicional y posiblemente un modelo de mayor tamaño.
- **Contexto limitado a 7.999 tokens**: aunque los textos más largos se dividen automáticamente, la división puede romper entidades que crucen el límite del fragmento.

## Enlaces

- [Hugging Face: CobuildX-AI/cbx-pii-extractor-4M](https://huggingface.co/CobuildX-AI/cbx-pii-extractor-4M)
- [Modelo base: CobuildX-AI/cbx-pii-extractor-17M](https://huggingface.co/CobuildX-AI/cbx-pii-extractor-17M)
- [Modelo de 32M](https://huggingface.co/CobuildX-AI/cbx-pii-extractor-32M)
- [Modelo de 68M](https://huggingface.co/CobuildX-AI/cbx-pii-extractor-68M)
- [Paper de referencia (arXiv:2507.11412)](https://arxiv.org/abs/2507.11412)
