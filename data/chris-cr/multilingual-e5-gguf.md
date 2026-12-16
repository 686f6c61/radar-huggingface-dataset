# chris-cr/multilingual-e5-gguf

## Resumen

`chris-cr/multilingual-e5-gguf` es una conversion al formato GGUF de los modelos de embeddings multilingues `intfloat/multilingual-e5-small` y `intfloat/multilingual-e5-base`, desarrollados originalmente por Liang Wang, Nan Yang, Xiaolong Huang, Linjun Yang, Rangan Majumder y Furu Wei (Microsoft Research). El repositorio publica dos ficheros cuantizados en Q8_0 destinados a su uso con llama.cpp como motor de embeddings y similitud semantica entre frases.

El problema que resuelve es eminentemente practico: otras conversiones GGUF de `e5-small` asignaban al modelo el vocabulario BERT en ingles en lugar de su vocabulario multilingue XLM-R original, de modo que la mayoria de palabras en lenguas no inglesas acababan mapeadas a `[UNK]`. Esta version conserva el vocabulario original, con una similitud coseno de 0,9999 (small) y 0,9997 (base) frente al modelo PyTorch de referencia.

Es relevante porque permite ejecutar busqueda semantica y RAG multilingue en entornos locales con llama.cpp, sin GPU dedicada ni dependencias de frameworks de Python, manteniendo la fidelidad numerica del modelo original. La arquitectura es un transformer encoder tipo BERT/XLM-R con pooling por media y normalizacion L2 de los vectores resultantes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (BERT/XLM-R) con pooling por media |
| Parametros totales | 277.451.520 (metadatos del Hub, correspondientes a la variante base); la variante small no se detalla por separado |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | Q8_0 (unica cuantizacion publicada) |
| Idiomas soportados | Multilingue (vocabulario XLM-R); la lista concreta de idiomas no esta disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (`multilingual-e5-small-q8_0.gguf`, `multilingual-e5-base-q8_0.gguf`) |

Dimension de los embeddings: 384 para la variante small y 768 para la variante base. Tamano de fichero: 132 MB (small) y 303 MB (base). Tamano total del repositorio: 0,4 GB.

## Arquitectura y entrenamiento

Ambos modelos derivan de la familia multilingual-e5 de intfloat, basada en un encoder transformer con tokenizador y vocabulario XLM-R. El modelo genera un vector por texto mediante pooling por media de las representaciones de los tokens y normalizacion L2. El uso previsto requiere prefijar las consultas con `query: ` y los documentos con `passage: `, tal como indica la model card original.

La conversion se realizo con `convert_hf_to_gguf.py` de llama.cpp, forzando el vocabulario XLM-R en la variante small para corregir el problema de `[UNK]` descrito. Los pesos son identicos a los originales; no hay reentrenamiento ni ajuste fino. La verificacion reportada compara los embeddings GGUF con el modelo PyTorch: similitud coseno de 0,9999 para small y 0,9997 para base, usando el commit `6d0716c` de llama.cpp. Tambien se probo la recuperacion sobre pasajes de Wikipedia en frances. No se dispone de detalles sobre el dataset de entrenamiento original (numero de tokens, composicion, uso de RLHF/DPO) en la informacion proporcionada.

## Capacidades

- Generacion de embeddings de texto multilingues (feature-extraction), no generacion de texto.
- Similitud semantica entre frases y recuperacion de informacion (pipeline `sentence-similarity`).
- Busqueda semantica y construccion de indices vectoriales para RAG.
- Soporte de prefijos `query: ` y `passage: ` para tareas asimetricas de recuperacion.
- Pooling por media y normalizacion L2 configurables en llama.cpp (`--pooling mean --embd-normalize 2`).
- Compatibilidad con endpoints (`endpoints_compatible` en los tags del Hub).
- No dispone de tool calling, agentes, modo thinking, vision ni audio.

## Casos de uso

- Busqueda semantica multilingue en local: indexar documentos con el prefijo `passage: ` y consultar con `query: `, generando vectores de 384 o 768 dimensiones y calculando similitud coseno sin salir del entorno local.
- RAG sobre corpus en varios idiomas: el vocabulario XLM-R evita la perdida de tokens que sufrian otras conversiones GGUF de e5-small, lo que permite recuperar pasajes en frances, espanol u otros idiomas con fidelidad al modelo original.
- Deduplicacion y agrupacion de textos: comparar embeddings de articulos, tickets o registros para detectar duplicados o clusters tematicos en pipelines de datos.
- Clasificacion zero-shot por similitud: construir prototipos por clase con el prefijo `passage: ` y asignar etiquetas por vecino mas cercano, util cuando no hay datos etiquetados.
- Filtrado de contenido en aplicaciones de moderacion: comparar mensajes entrantes contra una lista de ejemplos de referencia y decidir por umbral de similitud.
- Sistemas de recomendacion basados en contenido: representar items y consultas del usuario en el mismo espacio vectorial para recuperar candidatos relevantes.
- Integracion en pipelines de CI/CD o servicios ligeros: el fichero Q8_0 de 132 MB (small) cabe en contenedores pequenos y se ejecuta con `llama-embedding` sin GPU.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica metrica reportada es la fidelidad de la conversion: similitud coseno de 0,9999 (small) y 0,9997 (base) frente al modelo PyTorch original, y una prueba cualitativa de recuperacion sobre pasajes de Wikipedia en frances. La model card indica que las puntuaciones esperadas entre consulta y pasaje estan en el rango 0,7-1,0, y recomienda comparar el orden relativo mas que el valor absoluto.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; por tamano de fichero, la variante small Q8_0 ocupa 132 MB y la base Q8_0 303 MB en memoria, por lo que la inferencia cabe en CPU y en cualquier GPU con memoria modesta.
- GPU recomendadas: no se especifican; el modelo esta pensado para llama.cpp y puede ejecutarse en CPU. Cualquier GPU consumer (por ejemplo, RTX 3060 o superiores) es mas que suficiente.
- Cabe en GPU consumer: si, con amplio margen, dado el tamano de los ficheros.
- Opciones de despliegue: llama.cpp (`llama-embedding`), y por extension cualquier runtime compatible con GGUF; no se mencionan vLLM, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Dimension | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| chris-cr/multilingual-e5-gguf (small) | no detallado (fichero 132 MB) | 384 | no disponible | MIT | GGUF Q8_0 | Vocabulario XLM-R corregido |
| chris-cr/multilingual-e5-gguf (base) | 277.451.520 (metadatos Hub) | 768 | no disponible | MIT | GGUF Q8_0 | Conversion sin cambios de vocabulario |
| intfloat/multilingual-e5-small | no disponible | 384 | no disponible | MIT | PyTorch/safetensors | Modelo original de referencia |
| intfloat/multilingual-e5-base | no disponible | 768 | no disponible | MIT | PyTorch/safetensors | Modelo original de referencia |

No se dispone de datos de rendimiento comparativo con otros modelos de embeddings (por ejemplo, LaBSE o paraphrase-multilingual-MiniLM) en la informacion proporcionada.

## Limitaciones y advertencias

- Es un modelo de embeddings, no un modelo generativo: no produce texto ni responde preguntas directamente.
- Requiere respetar los prefijos `query: ` y `passage: ` y el pooling por media con normalizacion L2; usarlo de otra forma degrada la calidad de la recuperacion.
- Otras conversiones GGUF de e5-small pueden estar corruptas en cuanto a vocabulario; conviene verificar que el fichero usado conserva el vocabulario XLM-R.
- La cuantizacion Q8_0 introduce una diferencia minima frente al original (similitud 0,9999/0,9997), pero no se han publicado evaluaciones exhaustivas en todos los idiomas.
- La lista concreta de idiomas soportados no esta disponible en el repositorio.
- La licencia MIT se declara segun las model cards originales; conviene revisar el fichero `LICENSE` incluido en el repositorio.
- El autor de la conversion no esta afiliado ni respaldado por los autores originales.
- Riesgo de alucinacion: no aplica en el sentido generativo, pero la similitud coseno puede producir falsos positivos en recuperacion si no se calibra el umbral.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/chris-cr/multilingual-e5-gguf
- Modelo original small: https://huggingface.co/intfloat/multilingual-e5-small
- Modelo original base: https://huggingface.co/intfloat/multilingual-e5-base
- Paper (arXiv): https://arxiv.org/abs/2402.05672
- Pagina del paper en Hugging Face: https://huggingface.co/papers/2402.05672
- Perfil del autor original: https://huggingface.co/intfloat
