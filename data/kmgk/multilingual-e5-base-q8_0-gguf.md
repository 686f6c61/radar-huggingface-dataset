# kmgk/multilingual-e5-base-Q8_0-GGUF

## Resumen
`kmgk/multilingual-e5-base-Q8_0-GGUF` es una conversion no oficial a GGUF de 8 bits del modelo de embeddings `intfloat/multilingual-e5-base`, preparada para su uso directo con llama.cpp y servidores compatibles con la API de OpenAI. Se trata de un modelo encoder tipo BERT de 277,45 millones de parametros que transforma texto en vectores densos de 768 dimensiones, pensado para tareas de recuperacion de informacion, similitud semantica y busqueda multilingue.

Su relevancia practica radica en que permite ejecutar el modelo de embeddings de E5 en el ecosistema llama.cpp sin dependencias de PyTorch, con un unico fichero de 303 MB en cuantizacion Q8_0 y exponerlo mediante `llama-server` con el endpoint `/v1/embeddings`. La conversion no introduce entrenamiento adicional: los pesos proceden de la revision `d128750597153bb5987e10b1c3493a34e5a4502a` del modelo original, convertidos con llama.cpp v1.2.0 y ajustando el convertidor a la combinacion de arquitectura BertModel y tokenizador XLM-RoBERTa que usa el modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder transformer tipo BERT (BertModel) con tokenizador XLM-RoBERTa |
| Parametros totales | 277.451.520 |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 512 tokens por texto (incluyendo prefijo y 2 tokens especiales) |
| Tipos de cuantizacion | Q8_0 (algunos tensores permanecen en F32 o F16) |
| Idiomas soportados | Multilingue |
| Licencia | MIT |
| Formato de pesos | GGUF (fichero `e5-base-q8_0.gguf`, 303 MB) |

Datos adicionales del repositorio: SHA-256 del fichero `eb27e64afe3e239e2027e1bc7c208b9d93e96cec2c45de2b7e15253d216d8c3d`, tamano del repo 0,3 GB, pipeline declarado `feature-extraction` y compatibilidad con endpoints.

## Arquitectura y entrenamiento
El modelo es un encoder transformer de tipo BERT con 277,45 millones de parametros y salida de embeddings de 768 dimensiones. El modelo base emplea el tokenizador de XLM-RoBERTa, lo que obliga a modificar el comportamiento del convertidor de llama.cpp en la conversion: el script indicado en la model card sustituye `BertModel.set_vocab` por `_xlmroberta_set_vocab` antes de llamar a `main()`. No se aplico entrenamiento, ajuste fino ni destilacion posterior; la conversion solo transforma a GGUF y cuantiza a Q8_0 los pesos originales.

La model card de esta conversion no documenta el detalle de los datos de entrenamiento del modelo base (numero de tokens, composicion del corpus, uso de RLHF o DPO), que debe consultarse en la ficha de `intfloat/multilingual-e5-base`. Si queda documentado en esta ficha el protocolo de uso de E5: cada texto debe comenzar por `query: ` o `passage: `, con espacio incluido, usandose `query: ` para consultas de busqueda y `passage: ` para documentos indexados. La capa de pooling recomendada es la media (`--pooling mean`), junto con `--embeddings` en `llama-server`.

## Capacidades
- Generacion de embeddings de 768 dimensiones para cualquier texto de hasta 512 tokens, con pooling por media.
- Recuperacion de informacion y busqueda semantica multilingue mediante similitud entre la consulta (`query: `) y los pasajes (`passage: `).
- Servido como servidor HTTP con la API de embeddings de OpenAI (`/v1/embeddings` en el puerto 8080 en el ejemplo de la model card).
- Ejecucion en llama.cpp sin dependencias de PyTorch, a partir de un unico fichero GGUF de 303 MB.
- Compatibilidad con endpoints declarada en los metadatos del repositorio y con el pipeline `feature-extraction`.
- No dispone de capacidad de generacion de texto, tool calling, agentes, razonamiento multi-paso, vision ni audio: es exclusivamente un modelo de representacion textual.

## Casos de uso
- Busqueda semantica en bases de conocimiento multilingues: indexar documentos como `passage: <texto>` y consultar con `query: <pregunta>`; la similitud por coseno sobre los embeddings de 768 dimensiones devuelve los fragmentos mas relevantes en cualquiera de los idiomas soportados.
- RAG (generacion aumentada por recuperacion) en produccion: el modelo actua como retriever en un pipeline que alimenta a un LLM generador, sirviendose del endpoint `/v1/embeddings` de `llama-server` para integrarse sin cambios en clientes compatibles con la API de OpenAI.
- Agrupacion y clasificacion de tickets de soporte: generar embeddings de cada reporte y aplicar clustering o clasificadores ligeros sobre los vectores, aprovechando la cobertura multilingue para consolidar incidencias redactadas en distintos idiomas.
- Deduplicacion y deteccion de contenido cercano: comparar embeddings de articulos, publicaciones o consultas para detectar duplicados semanticos y similaridad antes de indexar o publicar.
- Recomendacion basada en contenido: representar catalogo y perfil del usuario como embeddings y ordenar por similitud coseno, sin necesidad de infraestructura GPU dedicada.
- Evaluacion de calidad de traducciones o reformulaciones: medir la similitud semantica entre texto original y version transformada como metrica automatica en pipelines de evaluacion.
- Filtro de pre-seleccion en motores de busqueda hibridos: combinar BM25 con la recuperacion densa del modelo para reordenar candidatos en la primera fase del ranking.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. La model card de la conversion remite a la ficha del modelo original (`intfloat/multilingual-e5-base`) para los detalles de entrenamiento, evaluacion y citacion.

## Requisitos de hardware
- VRAM estimada para inferencia: alrededor de 0,3 GB por los pesos GGUF Q8_0 (mas los tensores F32/F16 y la sobrecarga del contexto y del servidor), lo que permite ejecutar el modelo en CPU y en GPU de gama baja.
- GPU recomendadas: cualquier GPU con 1-2 GB de VRAM libre es suficiente; el modelo no requiere A100, H100 ni RTX 4090 para un uso normal. Funciona tambien en CPU por su tamano reducido.
- Cabe en GPU de consumo: si, en cualquier RTX de gama media o baja (por ejemplo, RTX 3060 o RTX 4060), y tambien en equipos sin GPU.
- Opciones de despliegue: llama.cpp (`llama-server` con `--embeddings --pooling mean`), Ollama (si esta soportado por la version del servidor, no disponible en la informacion proporcionada), y cualquier servidor compatible con la API de OpenAI que cargue GGUF mediante llama.cpp. vLLM y TGI no se han documentado para este fichero.
- Latencia y throughput estimados: no disponible; dependen del hardware, del batch y de la longitud del texto hasta el limite de 512 tokens.
- Configuracion de ejemplo de la model card: `llama-server -m e5-base-q8_0.gguf --embeddings --pooling mean -np 1 -c 512 -b 512 -ub 512 --port 8080`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Rendimiento | Notas |
|---|---|---|---|---|---|
| `kmgk/multilingual-e5-base-Q8_0-GGUF` | 277,45 M | 512 tokens | MIT | No disponible en la informacion | Conversion GGUF Q8_0 para llama.cpp |
| `intfloat/multilingual-e5-base` (original) | 277,45 M | 512 tokens | MIT | No disponible en la informacion | Pesos originales en formato Hugging Face; el modelo base no documenta benchmarks en esta ficha |
| `intfloat/multilingual-e5-small` | No disponible | No disponible | MIT | No disponible | Variante pequena de la familia E5, no comparada con datos en la informacion |
| `intfloat/multilingual-e5-large` | No disponible | No disponible | MIT | No disponible | Variante grande de la familia E5, no comparada con datos en la informacion |

La comparativa se limita a la familia E5 y a la variante original: no se han proporcionado resultados de benchmarks ni datos de contextos o parametros de las otras variantes en la informacion disponible.

## Limitaciones y advertencias
- Conversion no oficial: no esta afiliada ni respaldada por los autores originales de `intfloat/multilingual-e5-base`.
- Requiere prefijo obligatorio `query: ` o `passage: ` con espacio incluido; omitirlo degrada la calidad de los embeddings.
- Limite estricto de 512 tokens por texto, que incluye el prefijo y los 2 tokens especiales; los textos mas largos deben trocearse.
- No es un modelo generativo: no produce texto, razonamiento, tool calling ni capacidades de vision.
- La model card no documenta sesgos, riesgo de alucinacion ni evaluacion cuantitativa de idiomas; deben evaluarse en el caso concreto de uso antes de produccion.
- Licencia MIT, permisiva para uso comercial, pero la atribucion corresponde a los autores originales del modelo.
- Otros tensores permanecen en F32 o F16 ademas del Q8_0, por lo que el tamano efectivo y el comportamiento de cuantizacion no son homogeneos.
- El modelo no declara soporte oficial con vLLM, TGI ni Ollama en la informacion proporcionada.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/kmgk/multilingual-e5-base-Q8_0-GGUF
- Modelo base: https://huggingface.co/intfloat/multilingual-e5-base
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Fichero GGUF: `e5-base-q8_0.gguf` (303 MB), SHA-256 `eb27e64afe3e239e2027e1bc7c208b9d93e96cec2c45de2b7e15253d216d8c3d`
