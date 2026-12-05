# hedwigai/citeparse-32m

## Resumen

citeparse-32m es un modelo de clasificación de tokens (token classification, esquema BIO) especializado en descomponer cadenas de referencias bibliográficas en sus campos constituyentes: autores, título, contenedor, fecha, volumen, número, páginas, DOI y ocho campos más. Lo desarrolla hedwigai y se construye por fine-tuning del encoder jhu-clsp/ettin-encoder-32m, un transformer encoder de tipo ModernBERT con 32.043.681 parámetros. Es el modelo por defecto del paquete Python citeparse, que convierte esas etiquetas en CSL-JSON o BibTeX.

El modelo resuelve un problema concreto de los pipelines de gestión bibliográfica: la extracción estructurada de metadatos a partir de texto de referencia sin formato, una tarea tradicionalmente cubierta por GROBID. Frente a la aproximación CRF de GROBID 0.8.1, citeparse-32m declara una precisión superior en su conjunto de evaluación (0,939 de campos correctos frente a 0,911; 80,3 % de referencias completamente correctas frente a 71,1 %).

Su relevancia actual reside en el tamaño reducido (32 M de parámetros, repo de 0,3 GB), la licencia Apache-2.0 y la disponibilidad de pesos en safetensors y ONNX, lo que permite ejecución en CPU a unas 118 referencias por segundo con 8 hilos y despliegue en el navegador mediante transformers.js. Está entrenado únicamente para inglés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (ModernBERT, base jhu-clsp/ettin-encoder-32m) con cabeza de clasificación de tokens BIO |
| Parametros totales | 32.043.681 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (se distribuyen pesos safetensors y ONNX; no se documentan cuantizaciones oficiales) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors, ONNX (onnx/model.onnx) |

## Arquitectura y entrenamiento

El modelo parte de jhu-clsp/ettin-encoder-32m, un encoder ModernBERT de 32 M de parámetros, sobre el que se aplica un fine-tuning de clasificación de tokens con esquema BIO sobre 16 etiquetas. La tarea es, por tanto, un etiquetado secuencial de cada token de la cadena de referencia, no una generación libre: el modelo no produce texto, asigna etiquetas que el paquete citeparse posteriormente ensambla en CSL-JSON o BibTeX.

El entrenamiento consistió en dos épocas sobre una combinación de dos fuentes: el corpus de citas de GROBID (licencia Apache-2.0), al que se eliminaron sus ficheros de evaluación y toda referencia que apareciera en ellos, y registros de Crossref (CC0) reescritos en 11 estilos de citación con ruido tipográfico introducido deliberadamente. El código de entrenamiento está publicado en el repositorio github.com/un-seen/citeparse/tree/main/train. No se documenta en la información disponible el uso de RLHF, DPO ni técnicas de decodificación especulativa; no aplican a un modelo de clasificación de tokens.

## Capacidades

- Etiquetado de campos de referencias bibliográficas: autores, título, contenedor (revista o actas), fecha, volumen, número, páginas, DOI y ocho campos adicionales, hasta 16 etiquetas BIO.
- Conversión de las etiquetas a CSL-JSON y BibTeX mediante el paquete citeparse (pip install citeparse; citeparse refs.txt --bibtex).
- Procesamiento de referencias en estilos de citación ingleses, incluyendo variantes generadas con ruido tipográfico.
- Inferencia en CPU con throughput declarado de aproximadamente 118 referencias por segundo con 8 hilos.
- Ejecución en navegador mediante transformers.js con onnx/model.onnx; los logits coinciden con PyTorch con una tolerancia de 1,5e-5.
- No soporta tool calling, function calling, razonamiento multi-paso, agentes, visión ni audio: es un modelo de clasificación de tokens, no un modelo generativo.
- Capacidad multilingüe: no disponible; entrenado solo con estilos en inglés.

## Casos de uso

- Normalización de bibliografías en gestores de referencias: el modelo etiqueta cada línea de referencia y el paquete citeparse la convierte en CSL-JSON, lo que permite migrar listas de referencias en texto plano a formatos estructurados sin intervención manual.
- Generación de BibTeX para proyectos LaTeX: a partir de un fichero refs.txt, la CLI produce entradas BibTeX listas para incluir en un .bib, adecuado por su velocidad en CPU (unas 118 referencias por segundo) para bibliografías de cientos de entradas.
- Alternativa ligera a GROBID en pipelines de extracción documental: con 32 M de parámetros y repo de 0,3 GB, sustituye a un servicio Java pesado en entornos con recursos limitados, manteniendo una precisión declarada de 0,939 en campos.
- Enriquecimiento de repositorios académicos y bases de datos internas: procesar lotes de referencias extraídas de PDFs o páginas web para poblar campos estructurados (DOI, año, revista) y cruzarlos después con Crossref.
- Ejecución en el navegador para herramientas de edición académica: el modelo ONNX corre en transformers.js, lo que permite ofrecer parseo de referencias en el cliente sin enviar el texto a un servidor, útil por privacidad y por latencia.
- Preprocesado en pipelines de minería de literatura científica: etiquetar referencias antes de tareas posteriores de deduplicación, resolución de DOI o análisis de redes de citación, aprovechando que el modelo aísla cada campo por separado.

## Benchmarks y rendimiento

Resultados declarados por el autor sobre el conjunto hedwigai/citeparse-wild-700 (700 referencias reales de Crossref, ninguna de sus DOI presente en entrenamiento; GROBID evaluado con la misma regla de DOI):

| Parser | Todos los campos | Referencias totalmente correctas | Título | Contenedor |
|---|---|---|---|---|
| GROBID 0.8.1 (CRF) | 0,911 | 71,1 % | 0,882 | 0,805 |
| citeparse-32m | 0,939 | 80,3 % | 0,921 | 0,858 |
| citeparse-150m | 0,952 | 83,4 % | 0,934 | 0,878 |

El autor advierte de que GROBID supera a este modelo en su propio conjunto de citas reservado: 0,943 frente a 0,882 para citeparse-32m, medido con el scorer de GROBID y sobre citas procedentes de las mismas fuentes que sus datos de entrenamiento. Los valores del model-index (Fields right 0,939; References fully right 0,803) figuran como no verificados.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; con 32 M de parámetros en fp32 los pesos ocupan aproximadamente 128 MB, y en fp16 alrededor de 64 MB. Cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: no se requieren; cualquier GPU con más de 1 GB de memoria es suficiente (RTX 3060, RTX 4090, A100, H100). El modelo está pensado para CPU.
- Cabe en GPU consumer: sí, en todas las GPU consumer actuales e incluso en entornos sin GPU.
- Opciones de despliegue: transformers (PyTorch), ONNX Runtime, transformers.js en navegador, y el paquete citeparse como interfaz de alto nivel. No se documentan integraciones específicas con vLLM, llama.cpp, Ollama o TGI, que no aplican a un modelo de clasificación de tokens.
- Latencia y throughput: aproximadamente 118 referencias por segundo en CPU con 8 hilos, según el autor. No se publican cifras de latencia en GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Enfoque | Referencias totalmente correctas (citeparse-wild-700) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| citeparse-32m | 32 M | Encoder ModernBERT + BIO | 80,3 % | Apache-2.0 | Hugging Face (safetensors, ONNX) |
| citeparse-150m | No disponible | Encoder + BIO (misma familia) | 83,4 % | No disponible en la informacion | Hugging Face |
| GROBID 0.8.1 | No disponible (CRF) | CRF sobre features | 71,1 % | Apache-2.0 (corpus; software con licencia propia) | Servicio Java, github.com/kermitt2/grobid |

citeparse-150m es la variante mayor de la misma familia y mejora a citeparse-32m en todas las métricas declaradas (0,952 de campos frente a 0,939; 83,4 % frente a 80,3 %), a costa de un mayor tamaño. GROBID, referencia del sector, queda por debajo en este conjunto pero supera al modelo en su propio conjunto reservado (0,943 frente a 0,882), según advierte el autor.

## Limitaciones y advertencias

- Entrenado exclusivamente con estilos de citación en inglés; el rendimiento en referencias en otros idiomas o con estilos no representados no está documentado.
- Procesa una referencia por vez: es necesario dividir previamente la bibliografía en líneas antes de pasarla al modelo.
- La abreviatura "et al." se etiqueta como un autor literal, lo que puede requerir postprocesado en la cadena de conversión.
- Riesgo de error en referencias atípicas, incompletas o con ruido tipográfico no cubierto por los 11 estilos de entrenamiento; el 19,7 % de referencias no completamente correctas en el conjunto de evaluación refleja este margen.
- No es un modelo generativo: no razona, no responde preguntas ni soporta tool calling; usarlo fuera de la tarea de etiquetado de referencias no es adecuado.
- Sesgos conocidos: no documentados en la información disponible; al operar sobre metadatos bibliográficos el riesgo de sesgo social es limitado, pero puede heredar sesgos de cobertura de Crossref y GROBID (infrarrepresentación de fuentes no anglófonas).
- Licencia Apache-2.0: permite uso comercial y modificaciones con atribución; el modelo base jhu-clsp/ettin-encoder-32m debe verificarse por separado en cuanto a sus términos.
- Advertencia de evaluación: los resultados del model-index figuran como no verificados y proceden del propio autor; el conjunto de evaluación no es un benchmark independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/hedwigai/citeparse-32m
- Repositorio del paquete y código de entrenamiento: https://github.com/un-seen/citeparse
- Código de entrenamiento: https://github.com/un-seen/citeparse/tree/main/train
- Demo en Spaces: https://huggingface.co/spaces/hedwigai/citeparse
- Dataset de evaluación: https://huggingface.co/datasets/hedwigai/citeparse-wild-700
- Modelo base: https://huggingface.co/jhu-clsp/ettin-encoder-32m
- GROBID: https://github.com/kermitt2/grobid
