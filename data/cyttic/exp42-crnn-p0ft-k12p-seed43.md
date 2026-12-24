# cyttic/exp42-crnn-p0ft-k12p-seed43

## Resumen

`exp42-crnn-p0ft-k12p-seed43` es el resultado de un experimento de reconocimiento automático de texto manuscrito (HTR, *Handwritten Text Recognition*) sobre el dataset Pinkas, un corpus de registros manuscritos históricos en hebreo, desarrollado por el autor `cyttic` dentro de la serie de experimentos `exp42`. Se trata de un modelo CRNN (red neuronal convolucional recurrente) con capa de salida CTC, ajustado con fine-tuning a partir del checkpoint `cyttic/exp42-crnn-p0pre-human10bi-hhdgeom-llmgen-50k`, con semilla 43 y entrenado sobre 326 líneas reales del dataset Pinkas distribuidas en 12 páginas de adaptación.

El modelo resuelve una tarea muy específica: la transcripción línea a línea de documentos manuscritos del corpus Pinkas, con una métrica de referencia publicada por el autor de CER 0,2170 y WER 0,6501 sobre tres páginas de validación (108 líneas, con estiramiento de contraste y decodificación greedy). Es relevante ahora no por su tamaño —apenas 5,33 millones de parámetros— sino como ejemplo de un flujo de adaptación de bajo coste a un dominio documental concreto, con un pipeline de evaluación reproducible (se incluyen `results.json`, `dev_predictions.tsv` y el log de entrenamiento en el repositorio).

Su alcance es experimental y muy acotado: no es un modelo de propósito general, no tiene capacidades de generación de texto libre ni de razonamiento, y su licencia CC-BY-NC-SA-4.0 restringe el uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CRNN (convolucional recurrente) con salida CTC |
| Parametros totales | 5.329.926 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de transcripción línea a línea, sin contexto de texto libre) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponibles en metadatos; tarea orientada a manuscritos hebreos del corpus Pinkas |
| Licencia | CC-BY-NC-SA-4.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura es una CRNN con decodificación CTC, el esquema clásico de HTR: una pila de capas convolucionales extrae representaciones de la imagen de la línea manuscrita, una o varias capas recurrentes (LSTM/GRU, aunque el detalle no está especificado en la información disponible) modelan la secuencia y una capa lineal proyecta a las clases de caracteres, cuyo alineamiento con la transcripción se aprende mediante CTC. El número de capas recurrentes, la dimensión oculta y la resolución de entrada no se detallan en el README.

El entrenamiento corresponde a un fine-tuning sobre el checkpoint base `exp42-crnn-p0pre-human10bi-hhdgeom-llmgen-50k` (denominación que sugiere un preentrenamiento con datos humanos y datos generados por LLM, aunque la composición exacta no está disponible). El ajuste usa 326 líneas reales del dataset Pinkas de 12 páginas de adaptación, con semilla 43. No se menciona uso de RLHF ni DPO. La búsqueda web no ha proporcionado información adicional sobre la innovación técnica del sistema.

## Capacidades

- Reconocimiento de texto manuscrito (HTR) a nivel de línea sobre imágenes preprocesadas del corpus Pinkas.
- Transcripción con decodificación greedy y decodificación CTC sobre la salida de la red.
- Evaluación reproducible mediante las métricas CER y WER (0,2170 y 0,6501 en el conjunto de desarrollo).
- Adaptación ligera a un dominio documental concreto mediante fine-tuning con pocas líneas (326).
- No soporta generación de texto libre, razonamiento, código ni matemáticas.
- No soporta tool calling, function calling ni uso como agente.
- No hay indicios de capacidades multilingües, visión general, audio, modo thinking ni etiquetas think en la model card.

## Casos de uso

- Digitalización de archivos de registro manuscritos (libros de cuentas, actas de comunidad): el modelo puede integrarse en pipelines de OCR/HTR para transcribir líneas individuales recortadas de páginas escaneadas, con preprocesado de contraste como el descrito en la evaluación.
- Preservación patrimonial en bibliotecas y archivos: uso en proyectos de digitalización de fondo documental hebreo histórico donde el presupuesto no permite modelos de reconocimiento comerciales o de gran escala.
- Evaluación e investigación en HTR: el repositorio incluye `dev_predictions.tsv` y `results.json`, lo que permite reproducir la métrica y comparar variantes del fine-tuning con distintas semillas o volúmenes de datos de adaptación.
- Generación de pseudoetiquetas para autoetiquetado: con un CER de 0,2170, las salidas pueden usarse como propuestas iniciales que un revisor humano corrige de forma más rápida que una transcripción manual completa.
- Búsqueda y acceso sobre texto histórico: una vez transcritas las líneas, el texto puede indexarse para búsqueda por palabras clave en corpora manuscritos, por ejemplo localizando nombres o fechas.
- Análisis estadístico de corpus documentales: la transcripción línea a línea facilita cuantificar densidad léxica, variabilidad caligráfica o evolución ortográfica a lo largo de un archivo documental.

## Benchmarks y rendimiento

| Metrica | Valor | Conjunto | Notas |
|---|---|---|---|
| CER | 0,2170 | Dev Pinkas (3 paginas, 108 lineas) | Con estiramiento de contraste y decodificacion greedy |
| WER | 0,6501 | Dev Pinkas (3 paginas, 108 lineas) | Con estiramiento de contraste y decodificacion greedy |

No se han publicado más resultados de benchmarks en la información disponible, ni comparación con otros modelos en el README.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 5,33 millones de parámetros en fp32 los pesos ocupan aproximadamente 21 MB, por lo que el modelo cabe en cualquier GPU consumer y puede ejecutarse incluso en CPU.
- GPU recomendadas: cualquiera; no requiere A100/H100 ni memoria de gran tamaño. Para lotes grandes de líneas de documento, una RTX 4090 o incluso una GPU de gama media acelera el procesado.
- Cabe en GPU consumer: sí, sin restricciones apreciables.
- Opciones de despliegue: no se especifican en la información disponible; al ser un modelo CRNN con pesos safetensors, requeriría un runner compatible con PyTorch y la arquitectura del autor. No hay indicación de soporte en vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No hay datos de otros modelos HTR del corpus Pinkas en la información disponible, ni el README compara con alternativas. Se indica "no disponible" para una comparativa cuantitativa con otros sistemas de reconocimiento de manuscritos (por ejemplo, motores OCR genéricos o modelos como TrOCR o Kraken), dado que no se han facilitado sus resultados sobre el mismo conjunto de desarrollo.

| Modelo | Parametros | Contexto | CER | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| cyttic/exp42-crnn-p0ft-k12p-seed43 | 5,33 M | No disponible | 0,2170 (dev) | CC-BY-NC-SA-4.0 | Hugging Face |
| Otros modelos comparables | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Métrica de retención moderada: CER 0,2170 implica que aproximadamente uno de cada cinco caracteres es incorrecto en el conjunto de desarrollo, y WER 0,6501 sugiere que la mayoría de las palabras presentan algún error. No es apto para transcripción sin revisión humana.
- Evaluación muy limitada: las métricas se obtienen sobre solo 3 páginas y 108 líneas, por lo que la incertidumbre estadística es alta y pueden no generalizar a otras páginas, escribas o condiciones de escaneo.
- Dependencia del preprocesado: los resultados publicados se obtienen con estiramiento de contraste y decodificación greedy; otros preprocesados pueden degradar el rendimiento.
- Licencia CC-BY-NC-SA-4.0: restringe el uso comercial y exige compartir bajo la misma licencia las obras derivadas. No es adecuada para productos comerciales ni para despliegues propietarios.
- Restricciones de datos: el dataset Pinkas es CC-BY-4.0 según el README; el modelo debe citarse junto a Rabaev, Kurar Barakat y El-Sana (*The Pinkas Dataset*, Zenodo 2019).
- Idiomas y dominio: no se declaran idiomas soportados en metadatos; la orientación documentada es a manuscritos hebreos del corpus Pinkas. Su uso en otros alfabetos o dominios no está validado.
- Riesgo de alucinación: en modelos CTC no hay generación libre, pero pueden aparecer caracteres espurios o sustituciones plausibles; conviene aplicar reglas de validación posteriores.
- Mateadata incompleta: el README no detalla arquitectura interna, datos de entrenamiento del checkpoint base ni hiperparámetros, lo que dificulta la reproducibilidad de la adaptación.
- Uso de semilla: el ajuste se realizó con semilla 43, lo que introduce variabilidad frente a otras ejecuciones del mismo pipeline.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cyttic/exp42-crnn-p0ft-k12p-seed43
- Checkpoint base: https://huggingface.co/cyttic/exp42-crnn-p0pre-human10bi-hhdgeom-llmgen-50k
- Dataset Pinkas: Rabaev, Kurar Barakat, El-Sana, *The Pinkas Dataset*, Zenodo 2019 (CC-BY-4.0); no se ha facilitado el enlace directo en la información disponible.
- No se han encontrado otros enlaces (papers, blogs, repositorios, demos) en la información disponible.
