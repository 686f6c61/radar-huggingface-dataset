# cometadata/citation-parsing-qwen3-4b-multilingual

## Resumen

El COMET Multilingual Citation Parser es un modelo de 4.022 millones de parámetros derivado de Qwen/Qwen3-4B mediante ajuste fino con LoRA, desarrollado por cometadata. Su tarea es especializada y acotada: convertir cadenas de referencia bibliográfica en bruto, redactadas en más de 15 idiomas y 6 sistemas de escritura, en un objeto JSON canónico alineado con el esquema JATS. Resuelve un problema clásico en infraestructuras de publicación científica (OJS, repositorios, agregadores) donde los parsers basados en reglas o en CRF fallan ante referencias no anglosajonas o con formatos heterogéneos.

El modelo opera en modo no-thinking (enable_thinking=False) y se entrenó sobre 4.944 ejemplos validados de citas de Open Journal Systems y PubMed Central, sin solapamiento de hosts ni revistas con los conjuntos de test. La relevancia actual reside en que supera a GROBID-CRF en todos los estratos evaluados, con una ganancia media de 14,8 puntos en OJS multilingüe y una puntuación de 0,9845 en PMC, manteniendo una tasa de JSON válido del 100 % en el conjunto PMC.

Con licencia Apache 2.0 y pesos en safetensors, está pensado para despliegue en producción con vLLM, con un throughput declarado de aproximadamente 285.000 citas por GPU-hora en una H100 de 80 GB.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3), ajuste fino LoRA fusionado |
| Parámetros totales | 4.022.468.096 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (el ejemplo de uso fija max_model_len=2048) |
| Tipos de cuantización | no disponible (pesos publicados en safetensors, presumiblemente bf16) |
| Idiomas soportados | en, es, pt, id, ru, ar, zh, pl, uk, fr, de, tr (más de 15 idiomas y 6 sistemas de escritura según la model card) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |
| Modelo base | Qwen/Qwen3-4B |
| Tamaño del repositorio | 8,1 GB |
| Pipeline | text-generation |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-4B, un transformer decoder-only de 4.022 millones de parámetros, y se ajusta mediante LoRA con r=32, alpha=64, dropout de 0,05 aplicado a todas las proyecciones lineales, durante 3 épocas con learning rate 2e-4 y scheduler coseno en bf16. Se usa pérdida solo sobre los tokens del asistente (assistant-only loss) y los adaptadores se fusionan en pesos independientes para el despliegue. El entrenamiento se ejecuta con enable_thinking=False, de modo que el modelo no genera etiquetas think ni cadenas de razonamiento intermedias.

Los datos de entrenamiento suman 4.944 ejemplos: 1.457 citas multilingües de OJS (procedentes de 563 hosts, con peso doble) y 2.030 citas de PMC, todas validadas como "certain" por un proceso de verificación con Gemini 4 Hydrogen. No hay solapamiento de hosts ni de revistas entre entrenamiento y los dos conjuntos de test, lo que refuerza la validez de la evaluación. La innovación principal no es arquitectónica sino de dominio: la conversión directa de referencias en bruto a JSON alineado con JATS, con un prompt de sistema que fija el esquema de salida y elimina la necesidad de post-procesado.

## Capacidades

- Parseo de referencias bibliográficas en bruto a JSON estructurado con claves authors, collab, article_title, source, year, volume, issue, fpage, lpage, doi, pmid y publication_type.
- Manejo de 6 sistemas de escritura: latino ASCII, latino extendido, cirílico, árabe, CJK y griego/otros.
- Clasificación de publication_type en 8 clases: journal, book, chapter, confproc, preprint, web, data y other.
- Extracción de autores humanos con separación de apellido y nombre, exclusión de marcadores como "et al." o "dkk.", y tratamiento de monónimos.
- Soporte de autores institucionales o de grupo mediante el campo collab.
- Salida JSON estricta sin vallas Markdown ni comentarios, con una tasa de JSON válido del 100 % en el conjunto PMC.
- Generación de texto conversacional heredada del modelo base, aunque el ajuste está orientado a la tarea de parseo.
- No se documenta soporte de tool calling, function calling, agentes multi-paso, visión ni audio.

## Casos de uso

- Enriquecimiento de metadatos en plataformas OJS: el modelo convierte las referencias de artículos enviados en JSON canónico, lo que permite poblar índices de citas y exportar a Crossref o JATS sin intervención manual, gracias a su cobertura de hosts no vistos (0,9439 en el test estratificado).
- Migración de repositorios institucionales: procesar lotes de referencias históricas en cirílico, árabe o CJK que los parsers CRF no resuelven, con ganancias de 27,6 a 30,4 puntos frente a GROBID en esos estratos.
- Normalización de bibliografías en revistas multilingües: unificar el formato de listas de referencias redactadas en 12 idiomas declarados antes de la publicación, usando temperature=0,0 para salidas deterministas.
- Extracción de DOI y PMID para resolución de enlaces: el campo doi se emite como DOI desnudo que empieza por "10." y pmid como cadena numérica, lo que facilita la consulta a Crossref y PubMed sin limpieza adicional.
- Clasificación automática de tipos de publicación en bases de datos legales y de archivo: el estrato "Other (Legal/Archival)" alcanza 0,9287 frente a 0,7534 de GROBID, útil en repositorios mixtos.
- Construcción de grafos de citas a escala: con un throughput de unas 285.000 citas por GPU-hora en una H100 con vLLM, es viable reprocesar corpus completos de revistas en pocas horas.
- Validación de calidad editorial: detectar referencias incompletas o mal formadas comparando los campos nulos del JSON generado con las políticas de la revista.

## Benchmarks y rendimiento

Resultados del scorer JATS auditado, independiente del parser. Se excluye la clase publication_type del score compartido para evaluar GROBID-CRF de forma justa.

OJS multilingüe con hosts no vistos (n=485, 196 hosts estrictamente no vistos):

| Estrato | n | GROBID-CRF | PMC-only DR-GRPO | Este modelo | Ganancia vs. GROBID |
|---|---:|---:|---:|---:|---:|
| Overall (estratificado) | 485 | 0,7963 | 0,8699 | 0,9439 | +14,8 pts |
| ASCII-Latin | 175 | 0,8878 | 0,8838 | 0,9535 | +6,6 pts |
| Extended-Latin | 164 | 0,8223 | 0,8956 | 0,9511 | +12,9 pts |
| Cyrillic | 66 | 0,6910 | 0,8353 | 0,9670 | +27,6 pts |
| CJK | 17 | 0,6401 | 0,8288 | 0,9441 | +30,4 pts |
| Arabic | 38 | 0,5664 | 0,7664 | 0,8518 | +28,5 pts |
| Journal | 273 | 0,8115 | 0,9200 | 0,9635 | +15,2 pts |
| Standalone Book | 120 | 0,8156 | 0,8459 | 0,9258 | +11,0 pts |
| Other (Legal/Archival) | 31 | 0,7534 | 0,6542 | 0,9287 | +17,5 pts |
| Book Chapter | 21 | 0,7522 | 0,7547 | 0,9002 | +14,8 pts |
| Web | 23 | 0,6757 | 0,7396 | 0,8769 | +20,1 pts |

Precisión de publication_type en 8 clases (OJS): 93,2 % (frente a 83,5 % previo).

PubMed Central OA con revistas no vistas (n=774):

| Modelo | Score | publication_type acc |
|---|---:|---:|
| GROBID-CRF | 0,8360 | no disponible |
| PMC-only DR-GRPO | 0,9516 | 97,3 % |
| Este modelo | 0,9845 raw / 0,9865 canon | 99,1 % |

JSON válido en PMC: 100,0 %.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita. Con 4.022 millones de parámetros, en bf16 los pesos ocupan unos 8 GB, a los que hay que sumar caché KV y overhead del runtime; en cuantización de 8 bits o 4 bits (no documentadas por el autor) el peso baja aproximadamente a 4 GB y 2 GB respectivamente.
- GPU recomendadas: el autor reporta ~285.000 citas/GPU-hora en una H100 80GB con vLLM. El tamaño permite GPUs de menor capacidad, pero no se publican cifras de throughput para ellas.
- GPU de consumo: sí cabe en GPUs consumer con suficiente VRAM para bf16 (por ejemplo, RTX 4090 de 24 GB) o en GPUs de 16 GB con cuantización, aunque no hay datos de rendimiento publicados para esos entornos.
- Opciones de despliegue: vLLM es el runtime documentado en la model card; el tag text-generation-inference y endpoints_compatible sugiere compatibilidad con TGI y endpoints. No se documenta llama.cpp ni Ollama.
- Latencia y throughput: ~285.000 citas por GPU-hora en H100 80GB con vLLM; no se publican latencias por petición.
- El ejemplo de uso fija max_model_len=2048 y max_tokens=512, lo que da una idea del presupuesto de contexto práctico para la tarea.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto | Score OJS (overall) | Score PMC | Licencia |
|---|---|---:|---|---:|---:|---|
| Este modelo (Qwen3-4B + LoRA) | LLM ajustado | 4.022 M | no disponible | 0,9439 | 0,9845 | Apache 2.0 |
| PMC-only DR-GRPO | LLM ajustado (variante previa) | no disponible | no disponible | 0,8699 | 0,9516 | no disponible |
| GROBID-CRF | Parser CRF basado en reglas | no aplica | no aplica | 0,7963 | 0,8360 | open source (GROBID) |

La comparativa se limita a los tres sistemas evaluados en la model card. No se dispone de datos de otros parsers bibliográficos neuronales (por ejemplo, basados en BERT o en modelos generativos de mayor tamaño) para ampliar la tabla.

## Limitaciones y advertencias

- Modelo especializado: está ajustado exclusivamente para parseo de citas; su uso como generador de texto general no está evaluado y probablemente degrade respecto a Qwen3-4B original.
- Riesgo de alucinación en campos ausentes: al forzar una salida JSON completa, puede inventar valores (por ejemplo, un año o un DOI) cuando la referencia en bruto no los contiene; conviene validar contra la cadena original.
- Sesgos de dominio: el entrenamiento procede de OJS y PMC, por lo que la cobertura de estilos de cita de humanidades, editoriales comerciales o normas nacionales no representadas puede ser menor.
- Estrato árabe con menor rendimiento relativo: 0,8518 frente a 0,9439 global, el punto más débil del conjunto OJS.
- Contexto práctico limitado: el ejemplo fija 2048 tokens; referencias muy largas o listas completas en una sola petición pueden truncarse.
- Idiomas: se declaran 12 códigos ISO, aunque la model card afirma más de 15 idiomas; no se detalla la lista completa ni el rendimiento por idioma individual.
- Cuantizaciones no documentadas: el autor no publica versiones GGUF, AWQ ni GPTQ, por lo que el despliegue en entornos con poca VRAM requiere conversión propia.
- Licencia Apache 2.0: permite uso comercial, pero se recomienda revisar las condiciones del modelo base Qwen3-4B, también Apache 2.0.
- Sin datos de benchmarks generales: no hay resultados de MMLU, HumanEval ni GSM8K, lo que impide comparar sus capacidades generales con otros modelos de 4B.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cometadata/citation-parsing-qwen3-4b-multilingual
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B
- GROBID (parser de referencia): https://github.com/kermitt2/grobid
- Esquema JATS: https://jats.nlm.nih.gov/
- Open Journal Systems (OJS): https://pkp.sfu.ca/software/ojs/
- PubMed Central: https://www.ncbi.nlm.nih.gov/pmc/
- vLLM: https://github.com/vllm-project/vllm
- No se han encontrado en la información proporcionada papers, blogs ni demos adicionales del autor.
