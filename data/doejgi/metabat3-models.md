# DOEJGI/metabat3-models

## Resumen

MetaBAT3 model assets es un conjunto de pesos ONNX publicado por el DOE Joint Genome Institute (DOEJGI) para MetaBAT3, una herramienta de binning de metagenomas (agrupacion de contigs en genomas candidatos o MAGs). No es un modelo de lenguaje: es un extractor de caracteristicas que genera embeddings neuronales de composicion de secuencia de 512 dimensiones a partir de contigs metagenomicos. El peso canonico de publicacion es `student_v4_104k_int8.onnx`, una exportacion INT8 de 9,5 MB que se distribuye en la raiz del repositorio.

El modelo resuelve un subproblema concreto dentro del pipeline de MetaBAT3: producir representaciones vectoriales de secuencias que el motor (implementado en Rust) utiliza para el sembrado (seeding) y las salvaguardas. La asignacion de bins final no la hace este grafo, sino MetaBAT3 combinando estas filas neuronales con su tokenizer GenomeOcean embebido y una verosimilitud basada en composicion de tetranucleotidos CLR. Es relevante porque sustituye parte de la heuristica clasica de binning por embeddings aprendidos, manteniendo el resto del motor determinista.

El repositorio incluye tambien una exportacion v5 archivada en `experiments/v5/` que el autor declara explicitamente como experimento fallido y no apto para produccion. La documentacion es inusualmente transparente sobre el resultado negativo: en 12 configuraciones C00/A2 los bins cayeron de 85 a 77 y los proxies HQ de CheckM2 de 52 a 49.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal de extraccion de caracteristicas sobre secuencias (detalle arquitectonico no disponible); entrada `token_ids` INT64 y `attention_mask` BOOL, salida `embedding` FLOAT |
| Parametros totales | no disponible (peso INT8 de 9.542.263 bytes; el experimento v5 FP32 ocupa 37.185.862 bytes) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | anchura de secuencia de 1024 en el slot de runtime heredado |
| Tipos de cuantizacion | INT8 (peso de publicacion) y FP32 (solo en el experimento v5 archivado) |
| Idiomas soportados | no aplica (modelo sobre secuencias genomicas, no texto) |
| Licencia | no disponible |
| Formato de pesos | ONNX (ejecutable con ONNX Runtime 1.20, biblioteca dinamica instalada aparte) |
| Dimension del embedding | 512 |
| SHA-256 del peso canonico | `36cb24030922e8bb2245b5adfdb582396b4b3bcb6908fc0239117876cd4f56e9` |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del grafo (numero de capas, tipo de bloque, mecanismo de atencion o dimension oculta). Lo que si se especifica es la interfaz: el grafo de publicacion acepta `token_ids` en INT64 con forma `[batch, seq_len]` y `attention_mask` en BOOL con la misma forma, y devuelve `embedding` en FLOAT con forma `[batch, 512]`. El slot de runtime heredado utiliza una anchura de secuencia de 1024. El nombre del fichero (`student_v4_104k_int8`) sugiere un esquema de destilacion con vocabulario o ventana de 104k, pero el autor no lo confirma en la model card.

No se publican datos sobre el corpus de entrenamiento, el numero de tokens, la composicion del dataset ni si hubo ajuste por refuerzo o preferencias. Tampoco se distribuyen los checkpoints de entrenamiento. La unica innovacion tecnica documentada es de integracion: MetaBAT3 combina estas filas neuronales con su tokenizer GenomeOcean embebido, usando las filas para sembrado y salvaguardas, mientras que la verosimilitud del motor V1 sigue siendo composicion de tetranucleotidos en espacio CLR. El experimento v5 intento una variante «species-lean B-lite» que concentro los embeddings (coseno medio por pares de 0,2533 a 0,3017 y rango efectivo de 152,3 a 90,8) y se descarto.

## Capacidades

- Extraccion de embeddings de composicion de secuencia de 512 dimensiones a partir de contigs metagenomicos.
- Procesamiento por lotes con mascara de atencion, apto para pasar multiples contigs en una sola llamada.
- Integracion como componente de sembrado y salvaguarda dentro del motor MetaBAT3.
- Ejecucion en CPU mediante operaciones INT8 de ONNX Runtime; la disponibilidad de CUDA no garantiza aceleracion en GPU.
- Verificacion de integridad por checksum SHA-256 fijado en el binario Rust de MetaBAT3, que acepta exactamente los cuatro nombres de fichero v4 existentes.
- No soporta generacion de texto, tool calling, razonamiento multi-paso, vision, audio ni capacidades multilingues: no es un modelo generativo.

## Casos de uso

- Binning de metagenomas de ensamblajes propios: se instala el grafo en `PREFIX/models/` junto a `PREFIX/bin/metabat3` (o se define `METABAT3_PREFIX`) y el motor usa los embeddings para sembrar bins sobre contigs de una comunidad microbiana.
- Reensamblaje y refinamiento de MAGs en estudios de microbioma: el modelo aporta las filas neuronales que complementan la verosimilitud de tetranucleotidos, util cuando la cobertura por si sola no separa linajes con composicion similar.
- Integracion en pipelines de metagenomica reproducibles: el checksum fijado y el nombre de fichero canonico permiten anclar la version del modelo en un entorno controlado y detectar sustituciones accidentales.
- Procesamiento por lotes de contigs en servidores sin GPU: al ser un grafo INT8 de 9,5 MB ejecutable en CPU con ONNX Runtime, encaja en nodos de calculo sin acelerador.
- Extraccion de caracteristicas para analisis downstream: el vector de 512 dimensiones puede reutilizarse para agrupamiento, visualizacion o comparacion de contigs fuera del binning estricto.
- Evaluacion de estrategias de binning en entornos de investigacion: la documentacion del experimento v5 fallido permite reproducir el contraste v4/v5 con las mismas metricas (bins, proxies HQ y MQ de CheckM2, coseno medio por pares, rango efectivo).

## Benchmarks y rendimiento

La model card no publica resultados de benchmarks convencionales (MMLU, HumanEval, GSM8K ni equivalentes). Si incluye metricas del contraste interno entre v4 y v5 sobre 12 configuraciones C00/A2:

| Metrica | v4 (publicacion) | v5 (experimento descartado) |
|---|---:|---:|
| Bins | 85 | 77 |
| Proxies HQ CheckM2 (completitud >=90%, contaminacion <5%) | 52 | 49 |
| Bins con MQ inclusive (completitud >=50%, contaminacion <10%) | 58 | 53 |
| Coseno medio por pares | 0,2533 | 0,3017 |
| Rango efectivo | 152,3 | 90,8 |

El autor advierte que los proxies HQ y MQ son estimaciones de CheckM2, no MAGs cualificados ni genomas unicos recuperados, y que los totales agregan C00 y A2. La comparacion con PacBio mantiene un factor de confusion por version binaria. No se reclama mejora de calidad para ninguno de los dos modelos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el peso canonico ocupa 9,5 MB en disco y el modelo esta pensado para ejecucion en CPU.
- GPU recomendadas: no disponibles; la model card indica que las operaciones INT8 pueden ejecutarse en CPU y que la disponibilidad de CUDA no promete aceleracion en GPU.
- Cabe en cualquier GPU de consumo e incluso en entornos sin GPU, dado el tamano del grafo.
- Opciones de despliegue: ONNX Runtime 1.20 como biblioteca dinamica instalada aparte, invocado desde el binario Rust de MetaBAT3; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de modelo).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MetaBAT3 model assets (v4 INT8) | Extractor de embeddings de contigs | no disponible | secuencia de 1024 | no disponible | ONNX en Hugging Face, 9,5 MB |
| MetaBAT2 | Binning por composicion y cobertura | no aplica (algoritmo) | no aplica | no disponible en esta informacion | Herramienta clasica de referencia |
| GenomeOcean tokenizer | Tokenizador genomico | no disponible | no disponible | no disponible | Embebido en MetaBAT3 |
| v5 B-lite (experimento) | Extractor de embeddings de contigs | no disponible | no disponible | no disponible | Archivado en `experiments/v5/`, no para produccion |

No se dispone de datos publicados de benchmarks comparativos frente a otras herramientas de binning en la informacion proporcionada.

## Limitaciones y advertencias

- El grafo produce embeddings, no bins: no debe interpretarse como un binner autonomo.
- La publicacion no establece pureza, completitud, probabilidades biologicas calibradas ni calidad sobre comunidades no vistas.
- El experimento v5 esta archivado y declarado no apto para produccion; no es un slot de runtime soportado.
- El binario Rust de MetaBAT3 acepta exactamente los cuatro nombres de fichero v4 con checksum fijado, por lo que renombrar o sustituir el peso rompe la integracion.
- Se requiere emparejar ensamblajes, tokenizer y ajustes de ventana; una combinacion incorrecta invalida los resultados.
- La licencia no esta disponible, por lo que el uso comercial no puede verificarse con la informacion publicada.
- No se distribuyen checkpoints de entrenamiento, lo que limita la reproducibilidad del modelo.
- Los proxies de calidad son estimaciones de CheckM2 y no equivalen a MAGs cualificados.
- No hay informacion sobre sesgos, tasas de alucinacion ni cobertura de idiomas porque el modelo no opera sobre texto.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/DOEJGI/metabat3-models
- Descarga directa del peso canonico: https://huggingface.co/DOEJGI/metabat3-models/resolve/main/student_v4_104k_int8.onnx
- Organizacion DOEJGI en Hugging Face: https://huggingface.co/DOEJGI
- Paper, blog, repositorio de codigo y demo: no disponibles en la informacion proporcionada.
