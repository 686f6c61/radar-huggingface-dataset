# hedwigai/citeparse-150m

## Resumen

citeparse-150m es un modelo de clasificación de tokens (token-classification) especializado en el análisis sintáctico de referencias bibliográficas. Lo desarrolla hedwigai y se construye a partir del encoder jhu-clsp/ettin-encoder-150m, un transformer de tipo encoder con 149,6 millones de parámetros. Su tarea concreta es etiquetar las partes de una cadena de referencia (autores, título, contenedor, fecha, volumen, número, páginas, DOI y ocho campos más) para que la librería citeparse las convierta en CSL-JSON o BibTeX.

El modelo resuelve un problema muy concreto en el flujo de gestión bibliográfica: la extracción estructurada de metadatos a partir de referencias en texto plano, una alternativa ligera a GROBID. Frente a la aproximación clásica basada en CRF de GROBID 0.8.1, citeparse-150m mejora la proporción de referencias completamente correctas (83,4 % frente a 71,1 %) sobre un conjunto de 700 referencias reales de Crossref no vistas en entrenamiento.

Es relevante ahora porque ofrece un parser de referencias con licencia Apache-2.0, ejecutable en CPU a unas 20 referencias por segundo con 8 hilos, y con un tamaño de repo de solo 0,6 GB. Eso lo hace viable en pipelines de ingestión documental, gestores de bibliografía y herramientas de revisión sistemática sin depender de infraestructura pesada ni de servicios externos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (ModernBERT, base jhu-clsp/ettin-encoder-150m) |
| Parametros totales | 149.630.241 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos safetensors en fp32/bf16 segun el repo base) |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un encoder transformer de la familia ModernBERT, inicializado desde jhu-clsp/ettin-encoder-150m y afinado como clasificador de tokens con esquema BIO sobre 16 etiquetas. La salida es una secuencia de etiquetas por token que la librería citeparse agrupa en campos estructurados (autores, título, contenedor, fecha, volumen, número, páginas, DOI y ocho más) y serializa a CSL-JSON o BibTeX.

El entrenamiento consistió en dos épocas de clasificación de tokens BIO. Los datos combinan el corpus de citas de GROBID (licencia Apache-2.0), al que se le eliminaron sus ficheros de evaluación y toda referencia que apareciera en ellos, con registros de Crossref (CC0) redactados en 11 estilos de cita e introduciendo ruido de tecleo. El código de entrenamiento está publicado en el repositorio github.com/un-seen/citeparse (carpeta train). No se documenta en la información disponible el uso de RLHF, DPO ni otras técnicas de alineación, algo esperable en un modelo de etiquetado.

## Capacidades

- Etiquetado de campos de una referencia bibliográfica: autores, título, contenedor, fecha, volumen, número, páginas, DOI y ocho campos adicionales (16 etiquetas BIO en total).
- Conversión de las etiquetas a CSL-JSON y BibTeX mediante la librería citeparse.
- Procesamiento de referencias en 11 estilos de cita distintos, incluyendo variantes con ruido de tecleo gracias al entrenamiento con datos aumentados.
- Ejecución en CPU con throughput aproximado de 20 referencias por segundo con 8 hilos.
- Integración con el ecosistema transformers y con el pipeline de token-classification.
- No soporta tool calling, agentes, visión, audio ni modo de razonamiento: es un modelo de etiquetado, no generativo.
- Capacidad multilingüe limitada al inglés: entrenado sobre estilos de cita en inglés.

## Casos de uso

- Ingestión de bibliografías en gestores de referencias: dado un fichero de referencias en texto plano, citeparse-150m etiqueta cada campo y la librería lo serializa a CSL-JSON, lo que permite importar bibliografías a Zotero, Mendeley o similares sin intervención manual.
- Revisión sistemática y meta-análisis: extraer metadatos estructurados de las listas de referencias de cientos de artículos descargados en PDF o texto, con un throughput de unas 20 referencias por segundo en CPU que permite procesar corpus grandes en minutos.
- Alternativa ligera a GROBID en pipelines de publicación: sustituir un servicio Java pesado por un modelo de 150 M de parámetros y 0,6 GB de repo, manteniendo una precisión superior en referencias de Crossref (83,4 % de referencias completamente correctas frente a 71,1 %).
- Enriquecimiento de repositorios institucionales: parsear las referencias de trabajos depositados para generar registros BibTeX y alimentar índices de citas internos.
- Construcción de bases de datos de citas: extraer DOI y metadatos de referencias para resolverlas contra Crossref y construir grafos de citación.
- Herramientas de edición académica: validar y normalizar las referencias de un manuscrito antes de enviarlo a una revista, detectando campos mal formados o incompletos.
- Procesamiento por lotes en entornos sin GPU: al ejecutarse en CPU con buen rendimiento, encaja en servidores modestos o en pipelines serverless donde no hay aceleradores disponibles.

## Benchmarks y rendimiento

Resultados declarados por el autor sobre el conjunto hedwigai/citeparse-wild-700: 700 referencias reales de Crossref, cada una evaluada contra el registro Crossref de la obra citada, sin que ninguno de esos DOI estuviera en entrenamiento. GROBID recibió la misma regla de DOI que citeparse.

| Parser | Todos los campos | Referencias completamente correctas | Título | Contenedor |
|---|---|---|---|---|
| GROBID 0.8.1 (CRF) | 0,911 | 71,1 % | 0,882 | 0,805 |
| citeparse-32m | 0,939 | 80,3 % | 0,921 | 0,858 |
| citeparse-150m | 0,952 | 83,4 % | 0,934 | 0,878 |

El autor advierte de que GROBID gana en su propio conjunto de citas reservado: 0,943 frente a 0,900 de este modelo, medido con el scorer de GROBID y sobre citas procedentes de las mismas fuentes que sus datos de entrenamiento. Velocidad en CPU (8 hilos): aproximadamente 20 referencias por segundo.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 149,6 M de parámetros, en fp32 ocupa aproximadamente 0,6 GB de pesos, y en fp16 alrededor de 0,3 GB, más el overhead de activaciones y tokenizador.
- GPU recomendadas: cualquier GPU con al menos 2 GB de memoria es suficiente; una RTX 3060, RTX 4090, A100 o H100 funcionan sin problema, aunque el modelo está pensado para CPU.
- Cabe en cualquier GPU de consumo e incluso en CPU: el autor reporta unas 20 referencias por segundo con 8 hilos de CPU.
- Opciones de despliegue: transformers (pipeline de token-classification), la CLI de citeparse (`citeparse refs.txt --bibtex --model hedwigai/citeparse-150m`) y, en general, cualquier runtime compatible con safetensors y arquitectura ModernBERT (por ejemplo, servidores de inferencia basados en transformers). No se documenta soporte de llama.cpp, Ollama, vLLM o TGI en la información disponible.
- Latencia y throughput: aproximadamente 20 referencias por segundo en CPU con 8 hilos; no se publican cifras de latencia en GPU.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Referencias completamente correctas (citeparse-wild-700) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| citeparse-150m | 149,6 M | no disponible | 83,4 % | Apache-2.0 | Hugging Face (hedwigai/citeparse-150m) |
| citeparse-32m | no disponible | no disponible | 80,3 % | no disponible | Hugging Face (mismo autor) |
| GROBID 0.8.1 (CRF) | no aplica (basado en CRF) | no aplica | 71,1 % | Apache-2.0 | Repositorio GROBID |

La comparación se limita a estos tres parsers porque son los que el autor evalúa en el mismo conjunto de referencia. GROBID es la alternativa de referencia en la comunidad, con un pipeline Java más pesado; citeparse-32m es la variante pequeña del mismo proyecto, con menor precisión pero presumiblemente menor coste.

## Limitaciones y advertencias

- Entrenado solo con estilos de cita en inglés: el rendimiento en referencias en otros idiomas o con estilos no representados puede degradarse.
- Etiqueta una referencia cada vez: es necesario dividir previamente la bibliografía en líneas o entradas antes de pasarla al modelo.
- El token "et al." se etiqueta como un autor literal, no se expande ni se interpreta como abreviatura.
- Riesgo de alucinación bajo en la acepción generativa (no genera texto libre), pero puede producir etiquetados incorrectos en referencias atípicas, incompletas o con formato muy distinto al de los datos de entrenamiento.
- En el conjunto propio de GROBID, este modelo queda por debajo (0,900 frente a 0,943), lo que sugiere que la ventaja depende del dominio y la fuente de las referencias.
- Los resultados de benchmarks están declarados por el autor y no verificados de forma independiente (campo `verified: false` en el model-index).
- Licencia Apache-2.0: permite uso comercial y modificación, pero conviene revisar las obligaciones de atribución y el aviso de cambios.
- No es un modelo generativo: no sirve para tareas de razonamiento, código, matemáticas, visión ni agentes.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/hedwigai/citeparse-150m
- Repositorio de código: https://github.com/un-seen/citeparse
- Código de entrenamiento: https://github.com/un-seen/citeparse/tree/main/train
- Modelo base: https://huggingface.co/jhu-clsp/ettin-encoder-150m
- Conjunto de evaluación: https://huggingface.co/datasets/hedwigai/citeparse-wild-700
- GROBID (alternativa comparada): https://github.com/kermitt2/grobid
