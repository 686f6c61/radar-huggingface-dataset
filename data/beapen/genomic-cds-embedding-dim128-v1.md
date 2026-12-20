# beapen/genomic-cds-embedding-dim128-v1

## Resumen

`beapen/genomic-cds-embedding-dim128-v1` es un modelo de embeddings genomicos desarrollado por Bell Eapen (DHTI / nuchange.ca) que transforma secuencias de ADN codificante (CDS) humanas en vectores densos L2-normalizados de 128 dimensiones. Se construye sobre un transformer encoder compacto de 2 capas y 4 cabezas de atencion, con un tamano de capa oculta de 256 y aproximadamente 1,6 millones de parametros totales, entrenado mediante aprendizaje contrastivo (instance discrimination) sobre transcritos codificantes de GENCODE v50 ensamblados en GRCh38.

Su rasgo diferencial es el uso del Genomic Tokenizer, un tokenizador biologico que opera a nivel de codon (26 tokens: 20 aminoacidos codificados por tripletes de nucleotidos mas tokens especiales como CLS, SEP, BOS, MASK, PAD y UNK). Esta compresion reduce la complejidad del espacio de representacion, por lo que el autor sostiene que la variante de 128 dimensiones puede rendir igual o mejor que variantes mas grandes (dim256 y dim512) para tareas de similitud entre CDS.

El modelo es relevante para pipelines bioinformaticos e investigacion traslacional en salud: priorizacion de genes en enfermedades raras, anotacion funcional de variantes, construccion de grafos de conocimiento gen-enfermedad e integracion multimodal con datos clinicos. Su licencia Apache 2.0 y su reducido coste computacional lo hacen facilmente desplegable en entornos de investigacion, aunque no cuenta con validacion clinica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (2 capas, 4 cabezas de atencion) |
| Parametros totales | ~1,6 millones (1.617.856 segun metadatos del Hub) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 2048 tokens (~6144 nucleotidos) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ingles (metadato de la model card; el dominio real es secuencia genomica, no texto natural) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria PyTorch, con codigo personalizado) |

## Arquitectura y entrenamiento

El modelo es un transformer encoder de 2 capas y 4 cabezas de atencion con tamano de capa oculta de 256, que produce un vector de embedding de 128 dimensiones L2-normalizado. La entrada se tokeniza con el Genomic Tokenizer, que convierte cada codon (triplete de nucleotidos) en uno de los 20 tokens de aminoacido, mas 6 tokens especiales, para un vocabulario total de 26 tokens. La longitud maxima de secuencia es de 2048 tokens, lo que equivale a aproximadamente 6144 nucleotidos.

El entrenamiento se realizo con objetivo de aprendizaje contrastivo (instance discrimination) sobre aproximadamente 17.000 transcritos codificantes de proteinas humanos de GENCODE v50, ensamblados sobre GRCh38. El preprocesado incluyo extraccion de CDS desde anotaciones GTF, reconstruccion de secuencias desde el genoma de referencia y control de calidad con verificacion de codones de inicio y parada y validacion del marco de lectura. El framework declarado es PyTorch 2.5.1.

## Capacidades

- Generacion de embeddings densos de 128 dimensiones, L2-normalizados, para secuencias CDS humanas.
- Similitud semantica entre secuencias codificantes a nivel de codon (no de nucleotido individual).
- Procesamiento por lotes con padding automatico mediante el tokenizador incluido.
- Integracion con el ecosistema Transformers (`AutoModel` / `AutoTokenizer` con `trust_remote_code=True`).
- Uso como encoder dentro de pipelines bioinformaticos personalizados (no es un modelo generativo).
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso.
- No dispone de modo de razonamiento (thinking) ni capacidades multimodales de vision o audio.

## Casos de uso

- Priorizacion de genes en diagnostico de enfermedades raras (herramienta de investigacion): se generan embeddings de los CDS de genes candidatos y se calcula la similitud coseno con genes ya asociados a la enfermedad para ordenar candidatos.
- Anotacion funcional de variantes noveles: se compara el embedding de la CDS mutada frente a la de referencia para detectar desplazamientos en el espacio de representacion que orienten la interpretacion funcional.
- Construccion de grafos de conocimiento gen-enfermedad: los embeddings sirven como nodos vectoriales para busqueda por similitud y agrupamiento de genes con funciones relacionadas.
- Integracion multimodal con datos clinicos: el vector de 128 dimensiones puede concatenarse o alinearse con embeddings de fenotipos clinicos en modelos posteriores de investigacion traslacional.
- Agrupamiento y analisis exploratorio de transcritos codificantes: clustering no supervisado de las ~17.000 CDS de GENCODE v50 usando similitud coseno sobre los embeddings.
- Recuperacion de genes similares en bases de datos internas: indexacion vectorial (por ejemplo, FAISS) para recuperar CDS proximas en el espacio latente ante una consulta.
- Filtrado rapido en pipelines de secuenciacion: descarte o agrupamiento inicial de secuencias codificantes antes de analisis mas costosos, gracias al bajo coste de inferencia del modelo (~1,6 M de parametros).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 100 MB en precision completa (fp32) para ~1,6 M de parametros; aun menor en fp16 o bf16.
- GPU recomendadas: no requiere GPU dedicada; cualquier GPU consumer moderna (RTX 3060, RTX 4090) es sobrada. Funciona en CPU con latencias muy bajas.
- Cabe en cualquier GPU consumer y en entornos sin GPU (CPU, Raspberry Pi, contenedores ligeros).
- Opciones de despliegue: PyTorch nativo con Transformers (`AutoModel` + `AutoTokenizer` con `trust_remote_code=True`), exportacion a ONNX o TorchScript para servir en produccion; no se documenta soporte nativo en vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; por el tamano del modelo se espera inferencia por lotes muy rapida incluso en CPU.

## Comparativa con modelos similares

| Modelo | Parametros | Capas | Hidden | Dim. embedding | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|---|
| beapen/genomic-cds-embedding-dim128-v1 | ~1 M | 2 | 256 | 128 | 2048 tokens | Apache 2.0 | Hugging Face |
| beapen/genomic-cds-embedding-dim256-v1 | ~2 M | 2 | 256 | 256 | 2048 tokens | Apache 2.0 (segun familia) | Hugging Face |
| beapen/genomic-cds-embedding-dim512-v1 | ~4 M | 4 | 512 | 512 | 2048 tokens | Apache 2.0 (segun familia) | Hugging Face |

Los tres modelos comparten tokenizador (Genomic Tokenizer), datos de entrenamiento (GENCODE v50, GRCh38) y objetivo contrastivo. La variante dim128 es la recomendada por el autor por eficiencia; dim256 y dim512 se presentan como variantes de investigacion. No se dispone de benchmarks comparativos publicados entre ellas en la informacion proporcionada.

## Limitaciones y advertencias

- Entrenado unicamente con genes codificantes de proteinas humanos de GENCODE v50 (GRCh38); no generaliza a otras especies ni a secuencias no codificantes.
- No incluye regiones regulatorias ni secuencias no codificantes.
- Longitud maxima de 2048 tokens (~6144 nucleotidos); secuencias mas largas deben truncarse o dividirse.
- El autor advierte que el modelo esta disenado para un conjunto estrecho de aplicaciones centradas en CDS humanos y que, en tareas de similitud genericas, puede sufrir colapso de embeddings o perdida de poder discriminativo.
- No validado clinicamente: no aprobado para uso clinico, diagnostico ni atencion al paciente.
- Riesgo de falsos positivos o interpretaciones erroneas si se usa como unico criterio en priorizacion de genes; debe combinarse con evidencia experimental.
- Requiere `trust_remote_code=True` y el paquete `genomic-tokenizer`, lo que implica ejecutar codigo personalizado del autor.
- Licencia Apache 2.0 permite uso comercial, pero el uso clinico queda explicitamente excluido por el propio autor.
- El campo de idioma "en" en la model card no describe el dominio real (secuencias genomicas); no es un modelo de lenguaje natural.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/beapen/genomic-cds-embedding-dim128-v1
- Variante dim256: https://huggingface.co/beapen/genomic-cds-embedding-dim256-v1
- Variante dim512: https://huggingface.co/beapen/genomic-cds-embedding-dim512-v1
- Repositorio gtembed: https://github.com/dermatologist/gtembed
- Genomic Tokenizer (repositorio): https://github.com/dermatologist/genomic-tokenizer
- Paper del Genomic Tokenizer (bioRxiv): https://www.biorxiv.org/content/10.1101/2025.04.02.646836v1
- Proyecto DHTI: https://github.com/dermatologist/dhti
- Sitio del autor: https://nuchange.ca
- Discusiones comunitarias: https://huggingface.co/beapen/genomic-cds-embedding-dim128-v1/discussions/1
