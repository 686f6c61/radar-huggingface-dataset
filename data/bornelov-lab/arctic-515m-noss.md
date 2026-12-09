# Bornelov-lab/ARCTIC-515M-noSS

## Resumen

ARCTIC-515M-noSS es un modelo de lenguaje de codones (codon language model) para secuencias codificantes (CDS) de eucariotas, desarrollado por el grupo Bornelov-lab. Se trata de un encoder basado en la arquitectura ModernBERT con 515 millones de parametros, preentrenado mediante prediccion enmascarada de codones sobre aproximadamente 34 millones de CDS de RefSeq. Su proposito es aprender representaciones densas de secuencias codificantes que capturen el uso de codones y otros sesgos genomicos, permitiendo tareas posteriores de clasificacion, regresion y exploracion biologica.

La variante "noSS" se distingue de ARCTIC-515M en que no incorpora el token especial `SSS` que marca sitios de splicing, por lo que esta pensada para trabajar exclusivamente con secuencias codificantes continuas. El modelo procesa hasta 2.046 codones de entrada y emplea un vocabulario reducido de 64 codones mas cinco tokens especiales (`[PAD]`, `[UNK]`, `[CLS]`, `[SEP]`, `[MASK]`).

Es relevante para investigadores en genomica computacional que necesiten embeddings de CDS de alta calidad sin depender de alineamientos multiples ni de caracteristicas manuales, y se distribuye bajo licencia Apache 2.0 con pesos en formato safetensors.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT encoder (28 capas, hidden size 1.280, 20 cabezas de atencion) |
| Parametros totales | 515.603.269 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | hasta 2.046 codones |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no aplica (modelo de secuencias genomicas, no de lenguaje natural) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

ARCTIC-515M-noSS es un encoder transformer ModernBERT de 28 capas con dimension oculta de 1.280 y 20 cabezas de atencion. ModernBERT incorpora innovaciones como atencion con rotaciones posicionales (RoPE), alternancia entre atencion global y local, y capas sin sesgo, orientadas a mayor eficiencia en contextos largos. En este caso, la entrada no son tokens de texto sino codones: el vocabulario consta de los 64 codones posibles mas los tokens especiales habituales.

El preentrenamiento se realizo mediante prediccion enmascarada de codones (masked codon prediction) sobre unos 34 millones de CDS de RefSeq, lo que obliga al modelo a aprender dependencias contextuales dentro de la secuencia codificante, incluido el sesgo de uso de codones. No se dispone de informacion sobre el numero total de tokens de entrenamiento, la composicion exacta del dataset, ni si se aplicaron fases de ajuste fino supervisado o preferencias (RLHF/DPO). El articulo esta en preparacion segun la model card.

## Capacidades

- Generacion de embeddings densos por secuencia CDS, un vector por secuencia, util para representacion y busqueda.
- Prediccion enmascarada de codones, heredada del objetivo de preentrenamiento.
- Extraccion de caracteristicas para tareas de probing (clasificacion y regresion sobre CDS).
- Procesamiento de secuencias de hasta 2.046 codones.
- Soporte de entrada en formato CSV o FASTA mediante el script `inference/embed.py` del repositorio.
- Ejecucion en CPU o GPU (parametro `device` en `load_model_and_tokenizer`).
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso: es un modelo especifico de genomica, no un LLM de proposito general.
- No dispone de capacidades multilingues ni de vision, audio o thinking mode.

## Casos de uso

- Prediccion de expresion proteica a partir de CDS: los embeddings pueden alimentar un regresor que estime niveles de expresion, aprovechando que el modelo ha aprendido sesgos de uso de codones asociados a eficiencia traduccional.
- Clasificacion de genes por funcion o familia: usar los embeddings como entrada a un clasificador ligero (probe) entrenado con etiquetas funcionales, evitando ingenieria manual de caracteristicas.
- Deteccion de CDS anomalos o sinteticos: comparar la distribucion de embeddings de secuencias naturales frente a secuencias generadas o mutadas para identificar patrones atipicos de uso de codones.
- Estudio de sesgo de uso de codones entre especies: proyectar CDS de distintos organismos eucariotas en el espacio de embeddings para analizar agrupamientos y divergencias.
- Busqueda de similitud de secuencias: indexar embeddings de grandes colecciones de CDS para recuperar secuencias funcionalmente proximas sin alineamiento multiple.
- Analisis de variantes sinonimas: evaluar como mutaciones que no cambian la proteina alteran el embedding, lo que puede informar sobre impacto en regulacion traduccional.
- Preentrenamiento como base para ajuste fino en tareas genomicas especificas (por ejemplo, prediccion de estabilidad de mRNA), reutilizando el encoder de 515M.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en precision completa (fp32): aproximadamente 2 GB solo para pesos, mas memoria de activaciones segun el tamano de lote y la longitud de secuencia (hasta 2.046 codones).
- En fp16/bf16: alrededor de 1 GB para pesos, mas activaciones.
- GPU recomendadas: cualquier GPU con al menos 4-8 GB de VRAM para lotes moderados; A100 o H100 para procesar grandes colecciones de CDS en paralelo.
- Cabe en GPU de consumo: si, en tarjetas como RTX 3060, RTX 4060, RTX 4090 y superiores, e incluso en CPU para volumentes pequenos.
- Opciones de despliegue: el repositorio oficial proporciona scripts de inferencia (`inference/embed.py`) y utilidades Python; no se documenta soporte especifico para vLLM, TGI, llama.cpp u Ollama (son frameworks orientados a LLM de texto).
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tipo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ARCTIC-515M-noSS | 515M | 2.046 codones | ModernBERT encoder (codones) | Apache 2.0 | Hugging Face |
| ARCTIC-515M | 515M | 2.046 codones | ModernBERT encoder con token de splicing | Apache 2.0 | Hugging Face |
| Nucleotide Transformer | no disponible en esta ficha | no disponible | Transformer de nucleotidos | no disponible | Hugging Face |
| DNABERT-2 | no disponible en esta ficha | no disponible | Transformer de nucleotidos | no disponible | Hugging Face |

La comparacion con modelos de nucleotidos como Nucleotide Transformer o DNABERT-2 es cualitativa: ARCTIC opera a nivel de codon en lugar de nucleotido, lo que reduce la longitud efectiva de la secuencia y puede capturar mejor el sesgo de uso de codones. No se dispone de datos de rendimiento comparativo en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo especializado en CDS eucariotas: no debe esperarse un buen rendimiento en secuencias no codificantes, genomas procariotas sin validacion previa, ni en texto de lenguaje natural.
- La variante "noSS" no modela sitios de splicing; para CDS con marcadores de splicing debe usarse ARCTIC-515M.
- El articulo esta en preparacion: no hay evaluacion revisada por pares ni benchmarks publicados que permitan estimar su calidad frente a alternativas.
- Posibles sesgos derivados del dataset RefSeq, que sobrerrepresenta organismos modelo y secuencias bien anotadas; el rendimiento puede degradarse en taxones poco representados.
- Riesgo de sobreajuste a patrones de anotacion de RefSeq en tareas de prediccion.
- Licencia Apache 2.0 permite uso comercial, pero conviene revisar la cita requerida del repositorio y las condiciones de los datos de entrenamiento subyacentes.
- Sin informacion sobre cuantizacion ni despliegue en frameworks de alto rendimiento; para produccion a gran escala habria que validar el throughput real.
- No es un modelo generativo de texto: no debe usarse para tareas de conversacion, codigo o razonamiento general.

## Enlaces

- Hugging Face: https://huggingface.co/Bornelov-lab/ARCTIC-515M-noSS
- Variante con sitios de splicing: https://huggingface.co/Bornelov-lab/ARCTIC-515M
- Repositorio de codigo y documentacion: https://github.com/Bornelov-lab/ARCTIC
- Notebooks de ejemplo: https://github.com/Bornelov-lab/ARCTIC/tree/main/examples
- Paper de ModernBERT: https://arxiv.org/abs/2412.13663
