# beapen/genomic-cds-embedding-dim512-v1

## Resumen

Genomic-cds-embedding-dim512-v1 es un modelo de embeddings especializado en secuencias de ADN codificante (CDS, coding sequences) humanas, desarrollado por Bell Eapen (beapen) en el marco del proyecto GTEmbed. A diferencia de los modelos de lenguaje genómicos convencionales que operan a nivel de nucleótido, este modelo emplea un tokenizador genómico que trabaja a nivel de codón: cada token representa una tripleta de nucleótidos que codifica un aminoácido concreto, reduciendo el vocabulario a solo 26 tokens. El modelo transforma cada secuencia CDS en un vector denso de 512 dimensiones L2-normalizado, útil para tareas de similitud, agrupamiento y búsqueda semántica entre genes.

Arquitectónicamente es un transformer encoder compacto de 4 capas y 8 cabezas de atención, con tamaño oculto de 512 y 12.879.488 parámetros totales según los pesos en safetensors (la model card indica ~10M y ~4M en distintas secciones, lo que supone una inconsistencia documental del autor). Se entrenó con aprendizaje contrastivo (instance discrimination) sobre aproximadamente 17.000 transcritos codificantes de GENCODE v50 sobre el ensamblado GRCh38, con verificación de codón de inicio/parada y validación del marco de lectura.

Su relevancia actual reside en la creciente demanda de representaciones vectoriales de secuencias biológicas para integrarlas en pipelines clínicos y bioinformáticos (priorización de genes, anotación de variantes, grafos de conocimiento gen-enfermedad). El modelo es deliberadamente estrecho: el propio autor advierte que fuera del dominio CDS humano puede sufrir colapso de embeddings y pérdida de poder discriminativo. La licencia Apache 2.0 y su reducido tamaño (0,1 GB) facilitan su despliegue en entornos de investigación con recursos limitados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (4 capas, 8 cabezas de atencion) |
| Parametros totales | 12.879.488 (segun safetensors); la model card indica ~10M y ~4M en secciones distintas |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 2048 tokens (~6144 nucleotidos) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; no se documentan variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | en (etiqueta de la model card; el dominio real es secuencia genomica, no lenguaje natural) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (libreria pytorch, custom_code) |

## Arquitectura y entrenamiento

El modelo es un transformer encoder de 4 capas con 8 cabezas de atención y dimensión oculta de 512, que produce embeddings de 512 dimensiones L2-normalizados. La innovación principal no está en la arquitectura, sino en la tokenización: el Genomic Tokenizer opera a nivel de codón, de modo que cada token corresponde a una tripleta de nucleótidos que codifica uno de los 20 aminoácidos, más 6 tokens especiales ([CLS], [SEP], [BOS], [MASK], [PAD], [UNK]), totalizando un vocabulario de 26 tokens. Esta compresión biológica reduce drásticamente el espacio de representación y, según el autor, permite que variantes de menor dimensión (dim128) rindan igual o mejor que las grandes.

El entrenamiento emplea aprendizaje contrastivo con objetivo de discriminación de instancias sobre secuencias CDS humanas extraídas de GENCODE v50 (ensamblado GRCh38), en torno a 17.000 transcritos codificantes, con control de calidad basado en verificación de codones de inicio y parada y validación del marco de lectura. No se documentan en la información disponible detalles sobre número total de tokens de entrenamiento, composición exacta del dataset, uso de RLHF/DPO ni técnicas de decodificación especulativa. El modelo forma parte de una familia con variantes dim128 (~1M parámetros, 2 capas, oculto 256) y dim256 (~2M, 2 capas, 256), siendo dim128 la recomendada por el autor.

## Capacidades

- Generación de embeddings densos de 512 dimensiones L2-normalizados para secuencias CDS humanas, aptos para similitud coseno y búsqueda vectorial.
- Procesamiento por lotes (batch) de secuencias con padding automático mediante el tokenizador genómico.
- Representación a nivel de codón/aminoácido, lo que captura señal biológica en el plano proteico en lugar del nivel de nucleótido.
- Codificación de secuencias de hasta 2048 tokens (~6144 nucleótidos), suficiente para la mayoría de CDS humanos.
- Integración con el ecosistema Hugging Face Transformers mediante AutoModel/AutoTokenizer con `trust_remote_code=True`.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso, visión, audio ni modo thinking: es un modelo de representación (embedding), no generativo.
- Capacidad multilingüe no aplicable: el dominio es secuencia genómica, no lenguaje natural.

## Casos de uso

- Priorización de genes en diagnóstico de enfermedades raras: generar embeddings de CDS de genes candidatos y calcular similitud con genes ya asociados a una patología para ordenar la lista de sospechosos en un pipeline de investigación.
- Anotación funcional de variantes noveles: comparar la representación de una secuencia CDS con variante frente a la referencia y detectar desplazamientos en el espacio de embeddings que sugieran alteración funcional.
- Construcción de grafos de conocimiento gen-enfermedad: usar los vectores como nodos en un grafo donde las aristas se establecen por proximidad coseno, facilitando la recuperación de relaciones gen-fenotipo.
- Búsqueda semántica de secuencias en bases de datos genómicas: indexar embeddings en un motor vectorial (FAISS, Qdrant) para recuperar genes funcionalmente similares sin alineamiento BLAST.
- Integración multimodal con datos clínicos: combinar el embedding génico con variables clínicas tabulares en modelos predictivos de investigación traslacional, tal como sugiere el autor.
- Agrupamiento no supervisado de familias génicas: clusterizar transcritos CDS por similitud de embeddings para explorar agrupaciones funcionales en estudios exploratorios.
- Filtrado y deduplicación de secuencias en curación de datasets: detectar CDS redundantes o casi idénticos en pipelines de control de calidad de datos genómicos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32 (12,9M parámetros ocupan ~52 MB en fp32, ~26 MB en fp16); con overhead de activaciones y batch, un entorno de 1-2 GB es suficiente.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4060, RTX 4090); también funciona en CPU para lotes moderados.
- Cabe holgadamente en GPU consumer e incluso en entornos integrados con poca memoria.
- Opciones de despliegue: PyTorch nativo con Transformers (`trust_remote_code=True`); no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (el modelo no es generativo, por lo que estos servidores de inferencia no son aplicables directamente). Para búsqueda vectorial, encaja en FAISS o Qdrant.
- Latencia y throughput estimados: no disponibles en la información proporcionada; por el tamaño del modelo se espera procesamiento de miles de secuencias por segundo en GPU moderna, pero no hay cifras oficiales.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| beapen/genomic-cds-embedding-dim512-v1 | 12,9M | 2048 tokens (~6144 nt) | Embedding CDS humano a nivel de codón | apache-2.0 | Hugging Face |
| beapen/genomic-cds-embedding-dim128-v1 (misma familia) | ~1M | 2048 tokens | Embedding CDS, variante eficiente recomendada por el autor | apache-2.0 | Hugging Face |
| beapen/genomic-cds-embedding-dim256-v1 (misma familia) | ~2M | 2048 tokens | Embedding CDS, variante intermedia | apache-2.0 | Hugging Face |
| Modelos de embedding genómico de nucleótido (p. ej. DNABERT-2, Nucleotide Transformer) | 100M-2,5B | 512-12.000 nt | Embedding a nivel de nucleótido, multiespecie | variable (MIT, Apache, otras) | Hugging Face |

La comparación con modelos de nucleótido es orientativa: este modelo se limita a CDS humano y a tokenización por codón, mientras que los modelos de nucleótido cubren genoma completo y múltiples especies con mayor coste computacional. No se dispone de comparaciones de rendimiento publicadas entre ellos en la información disponible.

## Limitaciones y advertencias

- Sesgo de dominio: solo se entrenó con genes codificantes humanos de GENCODE v50 (GRCh38); no cubre regiones reguladoras, secuencias no codificantes ni otras especies.
- Riesgo de colapso de embeddings: el propio autor advierte que en tareas de similitud generalistas o fuera del dominio CDS el modelo puede exhibir colapso de representación y baja capacidad discriminativa.
- Longitud limitada: el contexto máximo de 2048 tokens equivale a ~6144 nucleótidos, insuficiente para CDS muy largos o secuencias genómicas completas.
- Inconsistencia documental: la model card declara ~10M y ~4M parámetros en secciones distintas, mientras que los pesos safetensors suman 12.879.488; conviene verificar el tamaño real antes de planificar recursos.
- No validado clínicamente: el modelo es de investigación y no está aprobado para uso clínico, diagnóstico ni atención al paciente.
- Licencia Apache 2.0: permite uso comercial, pero el autor restringe explícitamente el uso a investigación y aplicaciones traslacionales; el uso clínico queda fuera del alcance previsto.
- Ausencia de benchmarks: no hay métricas publicadas que permitan comparar su calidad frente a alternativas, lo que dificulta la selección objetiva en producción.
- Requiere `trust_remote_code=True` y el paquete `genomic-tokenizer`, lo que añade dependencia de código de terceros y riesgo de seguridad en la cadena de suministro.
- Idiomas: la etiqueta "en" es engañosa; el modelo no procesa lenguaje natural, solo secuencia genómica.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/beapen/genomic-cds-embedding-dim512-v1
- Repositorio GTEmbed: https://github.com/dermatologist/gtembed
- Tokenizador genómico: https://github.com/dermatologist/genomic-tokenizer
- Proyecto DHTI: https://github.com/dermatologist/dhti
- Web del autor: https://nuchange.ca
