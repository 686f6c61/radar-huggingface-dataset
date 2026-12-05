# beapen/genomic-cds-embedding-dim256-v1

## Resumen

El modelo `beapen/genomic-cds-embedding-dim256-v1` es un codificador transformer de pequeno tamano disenado para generar embeddings de secuencias de ADN codificante (CDS, coding sequences) humanas. Lo desarrolla Bell Eapen en el marco del proyecto DHTI y la libreria `gtembed`, y forma parte de una familia de tres variantes (dim128, dim256 y dim512) que comparten arquitectura y tokenizador pero difieren en la dimension de salida. Con 1.651.008 parametros reales y una dimension de embedding de 256, es un modelo orientado a prototipado rapido y experimentacion en bioinformatica, no a produccion clinica.

La innovacion central es el tokenizador genomico: en lugar de tokenizar nucleotido a nucleotido, opera a nivel de codon (3 nucleotidos), con un vocabulario de solo 26 tokens que representa los 20 aminoacidos mas tokens especiales. Esto comprime drasticamente la longitud efectiva de las secuencias y reduce la complejidad del espacio de representacion. Segun el autor, esta compresion biologica puede hacer que variantes mas pequenas (dim128) superen a las grandes en calidad de embedding.

El modelo se entrena con aprendizaje contrastivo (instance discrimination) sobre aproximadamente 17.000 transcritos codificantes de GENCODE v50 sobre el ensamblado GRCh38. Su relevancia actual es acotada pero concreta: ofrece una pieza ligera y de licencia permisiva (Apache 2.0) para integrar senales genomicas en pipelines multimodales con datos clinicos, priorizacion de genes en enfermedades raras o construccion de grafos de conocimiento gen-enfermedad, siempre en fase de investigacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder, 2 capas, 4 cabezas de atencion |
| Parametros totales | 1.651.008 (~1,65 M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 2048 tokens (~6144 nucleotidos) |
| Tipos de cuantizacion | no disponible (pesos safetensors en fp32 por defecto; el modelo es lo bastante pequeno para no requerir cuantizacion) |
| Idiomas soportados | en (etiqueta de la model card); en la practica procesa secuencias de ADN, no lenguaje natural |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria pytorch, requiere `trust_remote_code=True`) |

## Arquitectura y entrenamiento

El modelo es un transformer encoder compacto: 2 capas, 4 cabezas de atencion, hidden size de 256 y dimension de embedding de 256, con salida L2-normalizada. El vocabulario es de 26 tokens mediante el Genomic Tokenizer, que mapea cada codon a un aminoacido (mas los tokens `[CLS]`, `[SEP]`, `[BOS]`, `[MASK]`, `[PAD]` y `[UNK]`). La secuencia maxima es de 2048 tokens, lo que equivale a unos 6144 nucleotidos dado el caracter trinucleotidico de cada token.

El entrenamiento usa aprendizaje contrastivo con objetivo de discriminacion de instancias sobre el dataset GENCODE v50 de secuencias CDS humanas (ensamblado GRCh38), con unas 17.000 transcripciones codificantes. El preprocesamiento incluye extraccion del CDS desde anotaciones GTF, reconstruccion de secuencias sobre el genoma GRCh38 y control de calidad con verificacion de codones de inicio/parada y validacion del marco de lectura. No se documentan en la informacion disponible fases de RLHF o DPO, ni el numero exacto de tokens de entrenamiento ni la composicion detallada del dataset mas alla de la fuente GENCODE.

## Capacidades

- Generacion de embeddings densos de 256 dimensiones para secuencias CDS humanas, con normalizacion L2.
- Procesamiento por lotes con padding automatico mediante el tokenizador genomico.
- Representacion a nivel de codon, lo que captura senal a nivel de aminoacido en lugar de nucleotido.
- Similitud semantica entre secuencias codificantes para tareas de agrupamiento o recuperacion en el dominio genomico.
- Integracion con el ecosistema Transformers mediante `AutoModel` y `AutoTokenizer` con `trust_remote_code=True`.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso: es un modelo de embedding, no generativo.
- No tiene capacidades de vision, audio ni modo de razonamiento (thinking mode).
- Capacidad multilingue limitada al dominio: procesa ADN, no lenguaje natural; la etiqueta `en` es administrativa.

## Casos de uso

- Priorizacion de genes en diagnostico de enfermedades raras: el modelo genera embeddings de CDS candidatos que pueden compararse por similitud con genes ya asociados a una patologia, como herramienta de investigacion para acotar listas de variantes.
- Anotacion funcional de variantes noveles: al proyectar la secuencia CDS afectada en el espacio de embeddings, se puede medir su proximidad a genes de funcion conocida y generar hipotesis funcionales.
- Construccion de grafos de conocimiento gen-enfermedad: los embeddings sirven como features de nodos en grafos donde se conectan genes, fenotipos y enfermedades, aprovechando la dimension compacta de 256 para reducir coste computacional.
- Integracion multimodal con datos clinicos: al ser un modelo ligero y de licencia Apache 2.0, se puede concatenar su embedding con representaciones de historiales clinicos o imagenes medicas en pipelines de investigacion traslacional.
- Prototipado rapido en bioinformatica: con menos de 2 M de parametros y salida de 256 dimensiones, permite iterar rapidamente en experimentos de similitud genomica sin infraestructura GPU dedicada.
- Recuperacion de secuencias similares en bases de datos CDS: indexar embeddings de un corpus de transcritos y hacer busqueda por similitud vectorial para encontrar secuencias funcionalmente relacionadas.
- Benchmarking de tokenizadores genomicos: sirve como referencia para comparar el tokenizador a nivel de codon frente a tokenizacion por nucleotido en tareas downstream.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 10 MB en fp32 para los pesos (~1,65 M de parametros), mas el overhead de activaciones y del tokenizador; en la practica cabe en cualquier GPU consumer e incluso en CPU.
- GPU recomendadas: no requiere GPU dedicada; funciona en CPU, en cualquier GPU consumer (GTX 1050, RTX 3060, RTX 4090) y en aceleradores de datacenter (A100, H100) sin aprovechar su capacidad.
- Cabe en GPU consumer: si, en todas, con margen amplio.
- Opciones de despliegue: PyTorch nativo con Transformers (`AutoModel`/`AutoTokenizer`), exportacion a ONNX, integracion en pipelines de `sentence-transformers`-style mediante codigo propio; no se documenta soporte nativo para vLLM, llama.cpp, Ollama o TGI (no son adecuados para un encoder de embedding de este tamano).
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; por el tamano del modelo se espera procesamiento por lotes en CPU en el orden de milisegundos por secuencia, pero no hay datos publicados.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Dimension embedding | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| beapen/genomic-cds-embedding-dim256-v1 | ~1,65 M | 2048 tokens (~6144 nt) | 256 | Apache 2.0 | Hugging Face |
| beapen/genomic-cds-embedding-dim128 (misma familia) | ~1 M | 2048 tokens | 128 | Apache 2.0 | Hugging Face |
| beapen/genomic-cds-embedding-dim512 (misma familia) | ~4 M | 2048 tokens | 512 | Apache 2.0 | Hugging Face |
| Nucleotide Transformer (InstaDeep) | 50 M - 2,5 B | 1000-12 000 nt | 128-2560 | varias (CC-BY-NC, Apache 2.0 segun variante) | Hugging Face |

No se dispone de datos de rendimiento comparativo (benchmarks) entre estas alternativas en la informacion proporcionada. Las variantes de la misma familia comparten tokenizador y datos de entrenamiento, por lo que la comparacion se limita a tamano y dimension de salida. Modelos como Nucleotide Transformer o DNABERT son alternativas de mayor escala y con tokenizacion por nucleotido o k-mer, pero no se dispone de comparacion cuantitativa publicada en esta ficha.

## Limitaciones y advertencias

- Sesgos conocidos: el entrenamiento se limita a genes codificantes de proteina humanos (GENCODE v50, GRCh38), por lo que el modelo no representa regiones regulatorias, secuencias no codificantes ni ADN de otras especies.
- Riesgo de alucinacion: no aplica en el sentido generativo (no produce texto), pero los embeddings pueden no ser discriminativos fuera del dominio previsto; el autor advierte de posible colapso de embedding o perdida de poder discriminativo en tareas genericas de similitud.
- Limitaciones de contexto e idioma: contexto maximo de 2048 tokens (~6144 nucleotidos), insuficiente para transcritos largos; procesa ADN, no lenguaje natural, pese a la etiqueta `en`.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo no esta validado clinicamente y el autor lo restringe explicitamente a investigacion y aplicaciones traslacionales.
- No aprobado para uso clinico: no debe emplearse en atencion al paciente ni en diagnostico; no ha pasado estudios de validacion clinica.
- Caveat de produccion: requiere `trust_remote_code=True` por codigo personalizado, lo que implica auditar el codigo remoto antes de desplegar; el modelo es de prototipado y su calidad puede ser inferior a la de variantes mas grandes o a la dim128 segun el propio autor.
- Verificacion biologica: las interpretaciones deben contrastarse con datos experimentales; el modelo no sustituye validacion wet-lab.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/beapen/genomic-cds-embedding-dim256-v1
- Repositorio gtembed: https://github.com/dermatologist/gtembed
- Tokenizador genomico: https://github.com/dermatologist/genomic-tokenizer
- Proyecto DHTI: https://github.com/dermatologist/dhti
- Sitio del autor: https://nuchange.ca
- Logo DHTI: https://raw.githubusercontent.com/dermatologist/dhti/develop/notes/dhti-logo.jpg
