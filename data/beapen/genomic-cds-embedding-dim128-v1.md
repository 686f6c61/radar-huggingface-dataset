# beapen/genomic-cds-embedding-dim128-v1

## Resumen

El modelo `genomic-cds-embedding-dim128-v1` es un codificador de secuencias de ADN desarrollado por Bell Eapen (beapen) que genera embeddings de 128 dimensiones para secuencias codificantes (CDS) de proteínas humanas. Forma parte de la familia `gtembed` y se apoya en el Genomic Tokenizer, un tokenizador biológicamente comprimido que opera a nivel de codón (26 tokens que representan los 20 aminoácidos más tokens especiales), en lugar de trabajar nucleótido a nucleótido.

Con tan solo 1.617.856 parámetros, es un transformer encoder de 2 capas, 4 cabezas de atención y tamaño oculto de 256, entrenado mediante aprendizaje contrastivo (instance discrimination) sobre aproximadamente 17.000 transcritos codificantes de proteínas de GENCODE v50 (ensamblado GRCh38). Su relevancia radica en que demuestra que, gracias a la compresión del tokenizador a nivel de codón, dimensiones de embedding pequeñas pueden igualar o superar a variantes mayores (dim256 y dim512) en eficiencia, lo que lo hace extremadamente ligero para integrarse en pipelines bioinformáticos.

El modelo está pensado para un nicho concreto: genómica clínica y de investigación, como priorización de genes en enfermedades raras, anotación funcional de variantes o construcción de grafos de conocimiento gen-enfermedad. No es un modelo de propósito general y su autor advierte explícitamente de que puede sufrir colapso de embedding en tareas de similitud genérica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (2 capas, 4 cabezas de atención) |
| Parametros totales | 1.617.856 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 2048 tokens (~6144 nucleótidos) |
| Tipos de cuantizacion | No disponible (pesos safetensors en fp32/fp16 según PyTorch) |
| Idiomas soportados | Inglés (metadatos); la entrada es secuencia de ADN |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, PyTorch (custom_code) |
| Dimensión de embedding | 128 (L2-normalizada) |
| Tamaño oculto | 256 |
| Vocabulario | 26 tokens (Genomic Tokenizer, nivel de codón) |
| Biblioteca | PyTorch 2.5.1 / Transformers |

## Arquitectura y entrenamiento

El modelo es un transformer encoder compacto de 2 capas con 4 cabezas de atención y dimensión oculta de 256, que proyecta la representación final a un embedding de 128 dimensiones L2-normalizado. La entrada se tokeniza con el Genomic Tokenizer, que agrupa los nucleótidos en codones (3 bases) y los mapea a 26 tokens: 20 aminoácidos más 6 tokens especiales (`[CLS]`, `[SEP]`, `[BOS]`, `[MASK]`, `[PAD]`, `[UNK]`). Este enfoque reduce la longitud efectiva de la secuencia y alinea la representación con la biología de la traducción proteica.

El entrenamiento emplea aprendizaje contrastivo con objetivo de discriminación de instancias sobre el dataset GENCODE v50 de secuencias CDS humanas (GRCh38), con unas 17.000 transcripciones codificantes. El preprocesado incluyó extracción de CDS desde anotaciones GTF, reconstrucción desde el genoma, y control de calidad con verificación de codones de inicio/parada y validación del marco de lectura. No se documenta en la información disponible el uso de RLHF, DPO ni el número exacto de tokens de entrenamiento.

## Capacidades

- Generación de embeddings densos de 128 dimensiones para secuencias CDS de ADN humano, normalizados L2.
- Codificación a nivel de codón mediante el Genomic Tokenizer, capturando estructura proteica implícita.
- Procesamiento por lotes con padding automático vía AutoTokenizer.
- Similitud semántica entre secuencias codificantes (para tareas dentro de su dominio).
- Integración multimodal con datos clínicos (según el autor).
- Soporte de `trust_remote_code` para carga de código personalizado.
- No soporta tool calling, agentes, visión, audio ni generación de texto libre.

## Casos de uso

- Priorización de genes en diagnóstico de enfermedades raras: el modelo genera embeddings de CDS de genes candidatos que pueden compararse con genes ya asociados a fenotipos, ayudando a ordenar variantes para revisión en investigación traslacional.
- Anotación funcional de variantes noveles: al codificar la secuencia CDS de referencia y la variante, la distancia en el espacio de embeddings puede señalar cambios funcionales potenciales, como filtro previo a validación experimental.
- Construcción de grafos de conocimiento gen-enfermedad: los embeddings sirven como nodos vectoriales para enlazar genes con fenotipos y literatura en bases de datos biomédicas.
- Búsqueda de similitud entre transcritos: dado su contexto de 2048 tokens (~6144 nucleótidos), permite comparar CDS completas de genes relacionados por familia o función.
- Integración multimodal con registros clínicos electrónicos: el autor plantea combinar los embeddings genómicos con señales clínicas para modelos de predicción de resultados (proyecto DHTI/COPM).
- Filtrado y clustering de secuencias en pipelines bioinformáticos: su tamaño mínimo (~1,6 M parámetros) permite ejecutarlo en CPU o GPUs de gama baja para agrupar miles de CDS por similitud.
- Feature engineering para modelos downstream: los embeddings de 128 dimensiones pueden alimentar clasificadores de patogenicidad o modelos de expresión génica.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye métricas cuantitativas (Recall@k, MRR, etc.) ni comparaciones numéricas con las variantes dim256/dim512, solo una afirmación cualitativa de que dim128 puede superar a las mayores por la compresión del tokenizador.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 100 MB en fp32 (1,6 M parámetros); cabe holgadamente en cualquier GPU consumer e incluso en CPU.
- GPU recomendadas: no requiere GPU dedicada; funciona en CPU, RTX 3060/4090, T4, A100 o superiores sin problema.
- Cabe en GPU consumer: sí, en cualquier tarjeta con más de 1 GB de VRAM (o directamente en CPU).
- Opciones de despliegue: PyTorch nativo con Transformers (`AutoModel`/`AutoTokenizer`), exportación a ONNX o TorchScript; no se documenta soporte en vLLM, llama.cpp, Ollama ni TGI (no aplica a un encoder de embeddings).
- Latencia y throughput: no disponibles en la información proporcionada; por su tamaño, se espera un throughput alto incluso en CPU.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Embedding | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| genomic-cds-embedding-dim128-v1 | ~1,6 M | 2048 tokens | 128 | Apache 2.0 | Hugging Face |
| genomic-cds-embedding-dim256-v1 | ~2 M | 2048 tokens | 256 | Apache 2.0 | Hugging Face |
| genomic-cds-embedding-dim512-v1 | ~4 M | 2048 tokens | 512 | Apache 2.0 | Hugging Face |
| Nucleotide Transformer (InstaDeep) | 50 M – 2,5 B | 1000–12 000 nt | variable | varias (CC-BY-NC / Apache) | Hugging Face |

La comparación con modelos genómicos de propósito general como Nucleotide Transformer es cualitativa: este último opera a nivel de nucleótido y con mayor escala, mientras que genomic-cds-embedding se especializa en CDS humanas con tokenización por codón y un tamaño tres órdenes de magnitud menor.

## Limitaciones y advertencias

- Entrenado solo con genes codificantes de proteínas de GENCODE v50; no cubre regiones reguladoras ni secuencias no codificantes.
- Solo especie humana (ensamblado GRCh38); no generaliza a otras especies.
- Longitud máxima de 2048 tokens (~6144 nucleótidos), lo que limita CDS muy largas.
- El autor advierte de posible colapso de embedding o baja capacidad discriminativa en tareas de similitud genérica fuera de su nicho.
- No validado clínicamente: no debe usarse para atención al paciente ni diagnóstico.
- Riesgo de interpretaciones biológicas erróneas si no se contrastan con datos experimentales.
- Licencia Apache 2.0 permite uso comercial, pero el modelo está pensado para investigación.
- Requiere `trust_remote_code=True`, lo que implica ejecutar código del autor; conviene auditar el repositorio antes de usarlo en producción.
- Idiomas: metadatos en inglés; la entrada es secuencia de ADN, no texto natural.

## Enlaces

- Hugging Face: https://huggingface.co/beapen/genomic-cds-embedding-dim128-v1
- Variante dim256: https://huggingface.co/beapen/genomic-cds-embedding-dim256-v1
- Variante dim512: https://huggingface.co/beapen/genomic-cds-embedding-dim512-v1
- Repositorio gtembed: https://github.com/dermatologist/gtembed
- Genomic Tokenizer (GitHub): https://github.com/dermatologist/genomic-tokenizer
- Paper del Genomic Tokenizer (bioRxiv): https://www.biorxiv.org/content/10.1101/2025.04.02.646836v1
- Proyecto DHTI: https://github.com/dermatologist/dhti
- Web del autor: https://nuchange.ca
