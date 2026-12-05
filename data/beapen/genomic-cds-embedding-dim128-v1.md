# beapen/genomic-cds-embedding-dim128-v1

## Resumen

GTEmbed dim128 es un modelo de embeddings especializado en secuencias codificantes (CDS) de ADN humano, desarrollado por Bell Eapen bajo el paraguas del proyecto DHTI. Su particularidad es que no tokeniza nucleótidos individuales sino codones: emplea el Genomic Tokenizer, un vocabulario de solo 26 tokens que representa los 20 aminoácidos más tokens especiales. Esto reduce drásticamente la longitud efectiva de las secuencias y el espacio de representación, lo que permite que un modelo muy pequeño (1,6 millones de parámetros) genere vectores densos de 128 dimensiones útiles para tareas de similitud génica.

La arquitectura es un transformer encoder de solo 2 capas con 4 cabezas de atención, tamaño oculto de 256 y salida L2-normalizada de 128 dimensiones. Se entrenó con aprendizaje contrastivo (instance discrimination) sobre aproximadamente 17.000 transcritos codificantes de proteínas de GENCODE v50 sobre el ensamblado GRCh38. El modelo se distribuye en formato safetensors con licencia Apache 2.0 y requiere código personalizado (trust_remote_code) junto con el paquete genomic-tokenizer.

Su relevancia es acotada pero clara: ofrece una alternativa ligera y biológicamente informada para tareas de priorización de genes, anotación funcional de variantes y construcción de grafos de conocimiento gen-enfermedad en entornos de investigación. No es un modelo de propósito general y el propio autor advierte que puede sufrir colapso de embeddings fuera de su dominio previsto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder, 2 capas, 4 cabezas de atencion |
| Parametros totales | 1.617.856 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 2048 tokens (~6144 nucleotidos) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ingles (metadatos y documentacion); el dominio real es secuencia genomica |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (libreria PyTorch) |

## Arquitectura y entrenamiento

El modelo es un transformer encoder compacto con 2 capas y 4 cabezas de atencion, tamaño oculto de 256 y una cabeza de proyeccion que produce embeddings de 128 dimensiones normalizados en L2. La innovacion central no esta en la arquitectura sino en la tokenizacion: el Genomic Tokenizer opera a nivel de codon (3 nucleotidos), de modo que cada token corresponde a un aminoacido. Con un vocabulario de 26 tokens, la secuencia de entrada se comprime aproximadamente un tercio respecto a una tokenizacion por nucleotido, lo que reduce el coste computacional y la complejidad del espacio de representacion.

El entrenamiento emplea aprendizaje contrastivo con objetivo de discriminacion de instancias sobre unas 17.000 transcripciones codificantes de proteinas de GENCODE v50 (ensamblado GRCh38). El preprocesado incluye extraccion de CDS a partir de anotaciones GTF, reconstruccion de secuencias desde el genoma, verificacion de codones de inicio y parada y validacion del marco de lectura. La model card no documenta el numero exacto de tokens de entrenamiento, la composicion detallada del dataset ni si hubo etapas de RLHF o DPO, por lo que esos datos deben considerarse no disponibles.

## Capacidades

- Generacion de embeddings de secuencias CDS humanas: produce un vector de 128 dimensiones L2-normalizado por secuencia.
- Similitud semantica a nivel de codon: al operar sobre aminoacidos, captura senal biologica que la tokenizacion por nucleotido no refleja directamente.
- Procesamiento por lotes con padding automatico mediante el tokenizer incluido.
- Integracion con el ecosistema Transformers (AutoModel, AutoTokenizer) con trust_remote_code.
- No soporta tool calling, function calling ni razonamiento multi-paso: es un modelo de representacion, no generativo.
- No dispone de modo thinking, vision, audio ni capacidades multimodales.
- Capacidad multilingue limitada al ambito genomico; los metadatos estan en ingles.

## Casos de uso

- Priorizacion de genes en diagnostico de enfermedades raras: calcular la similitud coseno entre el embedding de un gen candidato y el de genes ya asociados a una patologia permite ordenar candidatos para revision por parte de genetistas clinicos, siempre como herramienta de investigacion.
- Anotacion funcional de variantes noveles: comparar el embedding de la CDS portadora de la variante con el de la secuencia de referencia y con genes de funcion conocida para inferir posibles efectos funcionales.
- Construccion de grafos de conocimiento gen-enfermedad: usar los embeddings como caracteristicas de nodos en pipelines de link prediction o clustering de genes por funcion.
- Agrupamiento no supervisado de transcritos: agrupar las ~17.000 CDS de GENCODE por similitud de embedding para descubrir familias funcionales o validar anotaciones existentes.
- Recuperacion de genes similares (gene retrieval): indexar los embeddings en una base vectorial y recuperar los genes mas proximos a una consulta para exploracion biologica.
- Integracion multimodal con datos clinicos: combinar el vector genomico con variables clinicas tabulares en modelos predictivos de resultados, tal como propone el proyecto DHTI.
- Filtrado previo en pipelines de analisis genomico: descartar rapidamente candidatos poco plausibles antes de aplicar metodos computacionalmente mas caros como docking o simulacion molecular.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en FP32 dado el tamano de 1,6 millones de parametros; en la practica cabe en cualquier GPU con mas de 2 GB.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090) es sobredimensionada; el modelo funciona tambien en CPU sin problema.
- Cabe en GPU consumer: si, en practicamente cualquier modelo, incluida una GTX 1650 o inferior.
- Opciones de despliegue: PyTorch nativo con Transformers y trust_remote_code; llama.cpp, vLLM, Ollama y TGI no estan documentados para este modelo y su soporte no esta garantizado por el codigo personalizado.
- Latencia y throughput: no disponibles en la informacion proporcionada; por el tamano del modelo se espera un throughput muy alto y latencia de milisegundos en CPU, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Dimension embedding | Licencia | Enfoque |
|---|---|---|---|---|---|
| GTEmbed dim128 | ~1,6 M | 2048 tokens | 128 | Apache 2.0 | Codon-level, CDS humano |
| GTEmbed dim256 | ~2 M | 2048 tokens | 256 | Apache 2.0 | Codon-level, CDS humano |
| GTEmbed dim512 | ~4 M | 2048 tokens | 512 | Apache 2.0 | Codon-level, CDS humano |
| Nucleotide Transformer (InstaDeep) | 50 M - 2,5 B | 1000 - 12 000 nt | variable | Licencias abiertas | Nucleotido-level, multi-especie |

La comparacion con modelos de ADN de proposito general como Nucleotide Transformer o DNABERT debe hacerse con cautela: GTEmbed esta disenado exclusivamente para CDS humano y su tokenizacion por codon no es compatible con los pipelines de esos modelos. No se dispone de datos de rendimiento comparativo publicados.

## Limitaciones y advertencias

- Solo cubre genes codificantes de proteinas de GENCODE v50; no incluye regiones regulatorias ni secuencias no codificantes.
- Restringido a humano (ensamblado GRCh38); no se ha validado en otras especies.
- Longitud maxima de 2048 tokens, equivalente a unos 6144 nucleotidos.
- El propio autor advierte riesgo de colapso de embeddings y perdida de poder discriminativo fuera del dominio previsto.
- No validado clinicamente y explicitamente no aprobado para uso asistencial o diagnostico.
- Riesgo de interpretaciones biologicas erroneas si se usa sin validacion experimental.
- Requiere trust_remote_code, lo que implica ejecutar codigo del autor; conviene auditar el repositorio antes de desplegarlo en produccion.
- La licencia Apache 2.0 permite uso comercial, pero el modelo esta pensado para investigacion y su utilidad comercial fuera de ese ambito es dudosa.
- La model card no documenta sesgos demograficos ni de composicion del dataset mas alla de la fuente GENCODE.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/beapen/genomic-cds-embedding-dim128-v1
- Repositorio GTEmbed: https://github.com/dermatologist/gtembed
- Genomic Tokenizer (GitHub): https://github.com/dermatologist/genomic-tokenizer
- Paper del Genomic Tokenizer (bioRxiv): https://www.biorxiv.org/content/10.1101/2025.04.02.646836v1
- Proyecto DHTI: https://github.com/dermatologist/dhti
- Web del autor: https://nuchange.ca
