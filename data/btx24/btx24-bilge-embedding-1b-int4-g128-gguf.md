# BTX24/BTX24-Bilge-Embedding-1B-INT4-G128-GGUF

## Resumen

BTX24-Bilge-Embedding-1B-INT4-G128-GGUF es una cuantización independiente del modelo de embeddings BILGEM-AI/Bilge-embedding-1B, desarrollado originalmente por TÜBİTAK BİLGEM (instituto de investigación turco). BTX24 ha comprimido los pesos originales en BF16 a INT4 con escala de grupo de 128 (G128) y los ha convertido al formato GGUF, con el objetivo de permitir búsqueda semántica local en turco dentro de aplicaciones móviles Android e iOS que usan llama.cpp. No se ha realizado ajuste fino sobre el modelo base.

El modelo resuelve el problema del tamaño en disco para despliegues en dispositivos: el fichero GGUF ocupa 685,81 MiB frente a los aproximadamente 2,5 GB del modelo en BF16, manteniendo una similitud coseno media de 0,973990 respecto a la fuente BF16 y de 0,999884 respecto a la referencia G128. Genera vectores de 2048 dimensiones y está pensado para búsqueda semántica y recuperación de documentos en turco, con soporte secundario de inglés.

Es relevante ahora porque demuestra que un modelo de embeddings de 1.268 millones de parámetros puede ejecutarse en un teléfono con llama.cpp usando soporte de tokenizador específico para turco y atención bidireccional (llama-embed), abriendo la puerta a índices de búsqueda semántica completamente locales sin depender de la nube.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (embedding model, atención bidireccional, requiere llama-embed) |
| Parametros totales | 1.268.058.144 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (límite de prueba móvil documentado: 128 tokens) |
| Tipos de cuantizacion | INT4 con escala de grupo G128 (copiada a cuatro bloques Q4_0) |
| Idiomas soportados | turco (tr), inglés (en) |
| Licencia | bilge-community-1.0 (licencia comunitaria, requiere atribución) |
| Formato de pesos | GGUF (INT4 G128); modelo base original en safetensors |
| Dimension de embedding | 2048 |
| Tamano del fichero | 685,81 MiB |
| Modelo base | BILGEM-AI/Bilge-embedding-1B |
| Ajuste fino | no (conversión directa) |
| Pipeline | feature-extraction |

## Arquitectura y entrenamiento

El modelo base Bilge-embedding-1B es un transformer encoder de 1.268 millones de parámetros con atención bidireccional, diseñado para producir embeddings de frase y documento. La conversión de BTX24 no modifica la arquitectura: aplica cuantización de pesos a INT4 con escala de grupo de 128 elementos, que se replica sobre cuatro bloques Q4_0 en el formato GGUF. No se ha realizado ajuste fino ni destilación posterior.

No se dispone de información en la documentación proporcionada sobre el número de tokens de entrenamiento, la composición del dataset, ni si hubo etapas de RLHF, DPO o entrenamiento contrastivo supervisado. La model card del autor de la cuantización se limita a describir el proceso de compresión y validación, no el entrenamiento del modelo base.

La innovación técnica destacable de esta versión es la compatibilidad con llama.cpp (commit bbad387cf9a58ed19722e3a14ea7bdf35331f067) mediante soporte de tokenizador turco y llama-embed para atención bidireccional, lo que permite generar embeddings L2-normalizados en FP32 directamente en dispositivos móviles.

## Capacidades

- Generación de embeddings de texto de 2048 dimensiones para búsqueda semántica y recuperación de documentos.
- Extracción de características (feature-extraction) para similitud entre frases y pasajes.
- Búsqueda semántica en turco con calidad cercana a BF16 (coseno medio 0,973990 respecto a BF16).
- Soporte de inglés como idioma secundario.
- Normalización L2 de los vectores de salida en FP32.
- Uso de prefijo de consulta diferenciado (query prefix) para codificar consultas frente a documentos.
- Ejecución local en Android e iOS mediante llama.cpp.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso: es un modelo de embeddings, no generativo.
- No dispone de modo thinking, visión ni audio.

## Casos de uso

- Búsqueda semántica local en aplicaciones móviles: el modelo permite construir un índice de embeddings de notas o documentos en el propio dispositivo, de modo que el usuario encuentre párrafos por significado aunque no recuerde las palabras exactas, sin enviar datos a la nube.
- Recuperación de documentos en turco para asistentes offline: se codifican los documentos una vez y se compara la consulta codificada con prefijo contra los vectores normalizados mediante producto interno, con un coste de almacenamiento reducido (685,81 MiB de pesos).
- Deduplicación y agrupación de textos: los embeddings permiten calcular similitud entre pasajes para detectar duplicados o agrupar documentos temáticamente en pipelines de procesamiento por lotes.
- Motor de preguntas y respuestas sobre corpus locales: combinado con un generador de texto, actúa como recuperador en un esquema RAG sobre documentación en turco, adecuado por su tamaño reducido y su fidelidad respecto a BF16.
- Filtrado y clasificación por similitud: comparar la consulta con un conjunto de etiquetas o prototipos codificados para asignar categorías a textos entrantes en aplicaciones de moderación o enrutamiento.
- Búsqueda en bases de conocimiento de empresa: desplegar un índice semántico en servidores modestos o en el borde (edge) gracias al reducido tamaño del modelo cuantizado, con latencia aceptable para consultas interactivas.
- Prototipado rápido de sistemas de recuperación: al ser un GGUF compatible con llama.cpp, permite validar la calidad de recuperación antes de invertir en infraestructura mayor.

## Benchmarks y rendimiento

Los datos disponibles corresponden a la validación interna de BTX24, no a benchmarks estándar publicados.

| Metrica | Resultado |
|---|---|
| Tamano del fichero | 685,81 MiB |
| Dimension del vector | 2048 |
| Limite de prueba movil | 128 tokens |
| Coseno medio vs BF16 | 0,973990 |
| Coseno medio vs referencia G128 | 0,999884 |
| Documento correcto en primera posicion | 6/6 |
| Mismo primer documento que BF16 | 6/6 |
| MRR | 1,0000 |

La model card cita además una medición sobre TQuAD nDCG@10 con 892 consultas: G128 obtuvo 86,2725 frente a 86,4782 de BF16. Esa medición pertenece a la comparativa previa de BTX24 y no se ha repetido en este paquete. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible, ya que no aplican a un modelo de embeddings.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,7 GB para los pesos INT4 G128; el uso real de memoria incluye buffers de contexto y tokenizador, por lo que conviene reservar entre 1 y 1,5 GB.
- GPU recomendadas: no requiere GPU; el modelo está pensado para CPU en dispositivos móviles. En servidor puede ejecutarse en cualquier GPU con al menos 2 GB de VRAM (GTX 1650, RTX 3050 en adelante).
- Cabe en GPU de consumo: sí, en cualquier GPU consumer con 2 GB o más de VRAM, e incluso en CPU.
- Opciones de despliegue: llama.cpp con soporte de llama-embed y tokenizador turco (commit bbad387cf9a58ed19722e3a14ea7bdf35331f067), integración nativa en aplicaciones Android e iOS mediante C++. No se documenta soporte para vLLM, TGI u Ollama en la información disponible.
- Latencia y throughput: no medidos en dispositivo físico. La model card indica explícitamente que la latencia, el pico de RAM y el consumo energético en teléfono no se han medido.
- Límite de prueba móvil documentado: 128 tokens por texto; los documentos más largos deben dividirse.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| BTX24-Bilge-Embedding-1B-INT4-G128-GGUF | 1.268 M | no disponible (prueba móvil 128 tokens) | GGUF INT4 G128 | bilge-community-1.0 | Hugging Face |
| BILGEM-AI/Bilge-embedding-1B (BF16) | 1.268 M | no disponible | safetensors | bilge-community-1.0 | Hugging Face |
| BTX24-Bilge-Embedding-1B-INT4-G128 (referencia) | 1.268 M | no disponible | INT4 G128 | bilge-community-1.0 | Hugging Face |

No se dispone de información sobre otros modelos comparables de embeddings en turco en la documentación proporcionada; los datos de rendimiento comparativo se limitan a las variantes de cuantización del mismo modelo base (G128 frente a BF16: 86,2725 frente a 86,4782 de nDCG@10 en TQuAD).

## Limitaciones y advertencias

- Es un modelo de embeddings, no generativo: no produce texto, no razona y no soporta tool calling ni agentes.
- La licencia bilge-community-1.0 es una licencia comunitaria con requisitos de atribución y marca; debe revisarse el fichero LICENSE antes de cualquier uso comercial.
- El modelo base está orientado principalmente al turco; el rendimiento en otros idiomas, incluido el inglés, puede ser inferior y no está cuantificado.
- La cuantización INT4 introduce una pérdida de fidelidad respecto a BF16 (coseno medio 0,973990), aceptable para búsqueda pero no idéntica al original.
- El límite de prueba documentado es de 128 tokens; los textos más largos deben dividirse, lo que puede degradar la recuperación de pasajes largos.
- La validación se limita a seis consultas sobre ocho documentos: es una prueba de conversión, no una evaluación exhaustiva.
- Riesgo de alucinación no aplica en sentido generativo, pero sí existe riesgo de recuperaciones irrelevantes en dominios alejados de los datos de entrenamiento del modelo base.
- No se han medido latencia, memoria ni consumo energético en dispositivo físico; deben validarse antes de producción.
- Requiere una versión concreta de llama.cpp con soporte de tokenizador turco y llama-embed; versiones sin ese soporte no funcionarán correctamente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/BTX24/BTX24-Bilge-Embedding-1B-INT4-G128-GGUF
- Comparativa de cuantizaciones BTX24: https://huggingface.co/BTX24/BTX24-Bilge-Embedding-1B-INT4-G128
- Modelo base: https://huggingface.co/BILGEM-AI/Bilge-embedding-1B
- Fuente del modelo base (revisión concreta): https://huggingface.co/BILGEM-AI/Bilge-embedding-1B/tree/fe3d333f21dca7dc28d62bffc9d9a8660f2efd16
- Licencia Bilge: https://bilge.gov.tr/license
