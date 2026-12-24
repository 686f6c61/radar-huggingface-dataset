# cyttic/exp42-crnn-p3ft-pinkasadapt

## Resumen

`exp42-crnn-p3ft-pinkasadapt` es un modelo de reconocimiento óptico de caracteres (OCR) basado en una red neuronal convolucional recurrente (CRNN) con decodificación CTC, desarrollado por el autor `cyttic` en el marco del proyecto experimental exp42. El modelo está especializado en la transcripción de líneas de texto manuscrito del corpus Pinkas, un conjunto de documentos históricos anotados procedentes de la colección *The Pinkas Dataset* (Rabaev, Kurar Barakat y El-Sana, Zenodo 2019).

Se trata de un ajuste fino (*fine-tuning*) del modelo previo `cyttic/exp42-crnn-p3pre-pinkasglyph-llmgen-50k` (seed 42), entrenado sobre 564 líneas reales de Pinkas procedentes de 18 páginas de adaptación. Con aproximadamente 5,33 millones de parámetros, es un modelo ligero orientado a la transcripción línea a línea, no a generación de texto general.

Su relevancia es acotada pero concreta: cubre un caso de uso de digitalización de patrimonio documental histórico con métricas publicadas de forma explícita (CER 0,1223 y WER 0,4265 sobre un conjunto de desarrollo de 3 páginas y 108 líneas). No obstante, la información pública disponible es muy limitada: no se documentan detalles de arquitectura interna, datos de entrenamiento desglosados, benchmarks comparativos ni requisitos de hardware.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CRNN (red convolucional recurrente) con decodificacion CTC; detalles internos no disponibles |
| Parametros totales | 5.329.926 |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible (modelo de transcripcion de lineas, no de lenguaje con contexto) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantizaciones GGUF/ONNX no publicadas) |
| Idiomas soportados | no disponibles en metadatos; el corpus Pinkas es de manuscritos historicos (cabe esperar hebreo y/o arabe segun el dataset, pero no se confirma en la ficha) |
| Licencia | CC-BY-NC-SA-4.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura es una CRNN con decodificación CTC, el esquema clásico para OCR de líneas de texto: capas convolucionales para extraer características visuales, seguidas de una componente recurrente que modela la secuencia y una cabeza CTC que evita la necesidad de alineaciones carácter a carácter. El modelo se obtiene por ajuste fino del checkpoint `cyttic/exp42-crnn-p3pre-pinkasglyph-llmgen-50k` con seed 42.

El entrenamiento de este ajuste utiliza 564 líneas reales de Pinkas extraídas de 18 páginas de adaptación. Los datos provienen del Pinkas Dataset (Rabaev, Kurar Barakat y El-Sana, Zenodo 2019, CC-BY-4.0). No se documenta el número total de tokens, la composición detallada del dataset, ni si se aplicaron técnicas de refuerzo (RLHF, DPO) o aumentación de datos. Tampoco se describe si hay innovaciones técnicas como decodificación especulativa o atención lineal; en una CRNN-CTC no son de esperar en el sentido habitual de los LLM. El repositorio incluye `results.json`, `dev_predictions.tsv` y el log de entrenamiento como artefactos de trazabilidad.

## Capacidades

- Transcripción de líneas de texto manuscrito del corpus Pinkas mediante decodificación CTC greedy.
- Reconocimiento de texto a nivel de carácter y de palabra sobre imágenes de líneas, evaluado con CER y WER.
- Funciona con entradas en escala de grises con estirado de contraste (*contrast-stretched*), según el protocolo de evaluación declarado.
- No se documentan capacidades de generación de texto libre, razonamiento, código, matemáticas ni visión más allá del OCR de líneas.
- No se documenta soporte de tool calling, function calling, agentes ni razonamiento multi-paso.
- Capacidades multilingües: no disponibles; no se declara el conjunto de idiomas soportado en la ficha.
- No se declara thinking mode, audio ni otras capacidades especiales.

## Casos de uso

- Digitalización de archivos históricos con manuscritos de estilo Pinkas: el modelo transcribe líneas de forma automática, lo que permite convertir registros comunitarios históricos en texto plano indexable para búsqueda y estudio académico.
- Investigación en reconocimiento de escritura manuscrita histórica: sirve como línea base reproducible (con `results.json` y `dev_predictions.tsv` publicados) para comparar arquitecturas CRNN-CTC en corpus históricos.
- Procesamiento por lotes de imágenes escaneadas: al ser un modelo de 5,3 millones de parámetros, puede ejecutarse en CPU o en GPU de gama baja para procesar grandes volúmenes de líneas sin requisitos de infraestructura elevados.
- Etiquetado asistido para anotadores humanos: las predicciones greedy del modelo pueden usarse como preanotación que un revisor corrige, reduciendo el coste de curar nuevos conjuntos de datos.
- Experimentos de adaptación de dominio: el propio repositorio ilustra un flujo de *fine-tuning* sobre líneas reales a partir de un checkpoint previo, reutilizable para transferir el modelo a otras colecciones manuscritas.
- Prototipado de pipelines OCR en entornos educativos o de bajo presupuesto: su tamaño reducido permite integrarlo en scripts locales con la librería `transformers` o con un runtime ONNX, si se exporta.
- Evaluación de degradación por contraste: el protocolo declarado (estirado de contraste) lo hace útil como referencia para medir la sensibilidad de CRNN-CTC a condiciones de imagen variables.

## Benchmarks y rendimiento

Datos publicados en la model card para el conjunto de desarrollo (3 páginas, 108 líneas, estirado de contraste, decodificación greedy):

| Metrica | Valor | Conjunto |
|---|---|---|
| CER | 0,1223 | Dev, 3 paginas, 108 lineas |
| WER | 0,4265 | Dev, 3 paginas, 108 lineas |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible, ni comparaciones numéricas con modelos similares.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita. Con 5,33 millones de parámetros, el peso en fp32 ocupa aproximadamente 21 MB y en fp16 unos 11 MB, por lo que la memoria necesaria es muy reducida independientemente del formato.
- GPU recomendadas: no se especifican; por tamaño, cualquier GPU consumer (incluso integrada) es suficiente. No se requiere A100 ni H100.
- Cabe en GPU consumer: sí, en cualquier GPU consumer actual y previsiblemente también en CPU.
- Opciones de despliegue: no se documentan opciones oficiales (vLLM, llama.cpp, Ollama, TGI). Al publicarse en safetensors, el despliegue previsible pasa por la librería `transformers` u otro runtime compatible; las opciones concretas no están confirmadas en la información disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| cyttic/exp42-crnn-p3ft-pinkasadapt | 5,33 M | no disponible | CER 0,1223 / WER 0,4265 en dev propio | CC-BY-NC-SA-4.0 | Hugging Face (0 descargas, 0 likes) |
| cyttic/exp42-crnn-p3pre-pinkasglyph-llmgen-50k | no disponible | no disponible | no disponible | no disponible | checkpoint base citado en la ficha |
| Otros modelos CRNN-CTC para manuscritos historicos | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparación con alternativas queda limitada por la ausencia de datos públicos en la ficha; no se dispone de métricas de modelos equiparables en el mismo conjunto Pinkas.

## Limitaciones y advertencias

- Licencia CC-BY-NC-SA-4.0: restringe el uso comercial (NC) y exige compartir igual (SA) y atribución (BY); no es apta para productos o servicios comerciales sin permiso adicional.
- Métricas de evaluación sobre solo 3 páginas y 108 líneas de desarrollo: la significación estadística es reducida y el rendimiento en otras páginas o colecciones puede diferir sustancialmente.
- WER de 0,4265: casi la mitad de las palabras presentan errores en el conjunto de desarrollo, por lo que la salida requiere revisión humana en aplicaciones de archivo.
- Dependencia del protocolo de preprocesado (estirado de contraste, recorte por líneas): desviaciones en el preprocesado pueden degradar los resultados.
- Riesgo de alucinación: en un modelo CTC la salida se limita a transcripción visual; no genera texto libre, pero puede cometer errores de identificación de glifos y sustituir caracteres por otros plausibles.
- Idiomas y escritura: la ficha no declara el conjunto de idiomas soportados; el modelo está especializado en el estilo Pinkas y no se garantiza su generalización a otras caligrafías.
- Trazabilidad limitada: no se publican detalles de arquitectura interna, tamaño del dataset de entrenamiento ni hiperparámetros, lo que dificulta la reproducibilidad.
- Popularidad nula en el Hub (0 descargas, 0 likes) y pipeline no definido: el mantenimiento y el soporte de la comunidad no están garantizados.
- El repositorio figura con tamaño 0,0 GB en metadatos del Hub, lo que puede indicar archivos ligeros o metadatos incompletos; conviene verificar los pesos antes de desplegar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cyttic/exp42-crnn-p3ft-pinkasadapt
- Checkpoint base citado: `cyttic/exp42-crnn-p3pre-pinkasglyph-llmgen-50k` (referenciado en la model card; no se proporciona URL directa en la información disponible)
- Dataset Pinkas: Rabaev, Kurar Barakat y El-Sana, *The Pinkas Dataset*, Zenodo 2019 (CC-BY-4.0); no se proporciona URL directa en la información disponible
- No se han encontrado en la búsqueda web papers, blogs, repositorios ni demos adicionales asociados al modelo.
