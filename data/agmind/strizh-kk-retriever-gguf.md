# AGmind/strizh-kk-retriever-GGUF

## Resumen

strizh-kk-retriever-GGUF es la version cuantizada en formato GGUF de strizh-kk-retriever, un modelo de recuperacion (retrieval) y similitud de frases orientado al kazajo desarrollado por AGmind. Con 25.342.080 parametros y una dimension de embedding de 384, esta pensado para busqueda semantica y RAG (retrieval-augmented generation) en kazajo, incluyendo texto en kazajo escrito solo con letras rusas (sin los caracteres ә, ғ, қ, ң, ө, ұ, ү, һ, і). Se distribuye principalmente para su uso con llama.cpp mediante el pipeline de embeddings.

El problema que resuelve es especifico: la mayoria de los modelos multilingues pequenos rinden mal con el kazajo cuando se transcribe a caracteres rusos por falta de teclado o por costumbre de escritura. Esta version GGUF facilita el despliegue local sin GPU, ya que el archivo Q8_0 ocupa 29 MB y ejecuta bytes y pesos en CPU. Segun la model card, en 900 preguntas de Belebele el Q8_0 obtuvo la respuesta correcta en primera posicion en 643 casos con letras kazajas y en 583 casos con las mismas preguntas escritas solo en letras rusas.

Es relevante ahora por su enfoque practico de despliegue: prescinde de cuantizaciones mas agresivas (Q5_0 y Q4_0 apenas ahorran 2-3 MB sobre Q8_0), documenta los fallos del conversor de llama.cpp para encoder BERT con tokenizador XLM-RoBERTa y recomendado explicitamente el archivo Q8_0 para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | encoder BERT con tokenizador de XLM-RoBERTa (base: AGmind/strizh-kk-retriever) |
| Parametros totales | 25.342.080 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens (maximo de lectura del modelo) |
| Tipos de cuantizacion | Q8_0 y F16 (no se ofrecen Q5_0 ni Q4_0 por ahorro marginal) |
| Idiomas soportados | kk (kazajo) y ru (ruso) |
| Licencia | MIT |
| Formato de pesos | GGUF para llama.cpp (tambien existe el repositorio de pesos originales) |

## Arquitectura y entrenamiento

El modelo es un encoder BERT con el tokenizador de XLM-RoBERTa, de 25,342 millones de parametros y 384 dimensiones de embedding. La model card indica que el entrenamiento se detalla en la model card original del modelo base (AGmind/strizh-kk-retriever), pero no se aportan en la informacion disponible detalles sobre el numero de tokens, la composicion del dataset ni si hubo RLHF o DPO. La arquitectura produce embeddings con mean pooling, que el archivo GGUF lleva configurado por defecto.

Una innovacion destacable es su capacidad para manejar kazajo escrito exclusivamente con letras rusas, un caso frecuente en entornos de teclado y comunicacion informal. La cuantizacion se realizo con el conversor de llama.cpp, con la salvedad documentada de que el conversor oficial no sabe manejar correctamente el BERT con tokenizador XLM-RoBERTa salvo con la denominacion `XLMRobertaModel` y `pad_token_id` 0, lo que corta una fila de la tabla de posiciones; el script propio `to_gguf.py` de AGmind evita ese fallo y `check_gguf.py` permite comparar el GGUF con los pesos originales.

## Capacidades

- Generacion de embeddings de frases y textos para similitud semantica y retrieval (pipeline `sentence-similarity`).
- Recuperacion de pasajes: calculo de relevancia entre consultas y fragmentos documentales.
- Soporte de prefijos `query: ` y `passage: ` (escritos manualmente, con espacio y dos puntos, porque llama.cpp no los anade).
- Manejo de kazajo con alfabeto kazajo completo y kazajo escrito solo con letras rusas.
- Delimitacion de longitud: el modelo lee hasta 512 tokens; llama.cpp rechaza textos mas largos.
- Sin soporte de tool calling, function calling, agentes, vision, audio ni modo de razonamiento extendido (es un encoder de embeddings, no un generador).

## Casos de uso

- Busqueda semantica local en kazajo: indexar documentos de una organizacion y desplegar el retriever con `llama-server --embedding` en CPU; sirve para intranets y sistemas sin GPU donde el kazajo es idioma principal.
- RAG en aplicaciones con presupuesto de hardware bajo: 29 MB en Q8_0 permiten integrar el retriever en un contenedor pequeño, con la ventaja de funcionar en entornos con documentos que se escriben sin caracteres kazajos.
- Atencion al cliente en banca o administracion publica: emparejar consultas de ciudadanos (frecuentemente tecleadas en letras rusas) con articulos de ayuda o normativa, gracias a la tolerancia a esa variacion ortografica.
- Clasificacion y deduplicacion de titulares o quejas: similitud entre textos cortos para agrupar incidencias repetidas, combinando `query:` y `passage:` segun el flujo.
- Control de calidad de traducciones kazajo-ruso: comparar frases originales y traducidas mediante coseno para detectar omisiones o cambios de significado.
- Construccion de un vector store offline: generar embeddings con llama.cpp y almacenarlos en FAISS o similares, manteniendo el indice dentro de una instalacion sin conexion.
- Preprocesado de datasets: normalizar y emparejar variantes ortograficas del kazajo (con o sin caracteres especiales) en corpus, usando las puntuaciones de similitud del modelo.

## Benchmarks y rendimiento

La model card aporta resultados propios de recuperacion sobre Belebele (488 pasajes no usados en entrenamiento), contando cuantas de 900 preguntas tienen el pasaje correcto en primera posicion:

| Archivo | Tamano | Letras kazajas | Solo letras rusas |
|---|---:|---:|---:|
| strizh-kk-retriever.Q8_0.gguf | 29 MB | 643 | 583 |
| strizh-kk-retriever.F16.gguf | 52 MB | 643 | 578 |
| pesos originales | 51 MB | 643 | 578 |

La similitud coseno minima entre los vectores del GGUF y los originales se redondea a 1.0000 en F16 y a 0.9996 en Q8_0. Las cifras de la model card principal provienen de una ejecucion en GPU, donde los pesos originales obtuvieron 644 y 579. El autor declara que el modelo es mas debil que bge-m3 en la model card principal y remite a esa ficha y al informe de agmind.ai para la comparacion completa; no se aportan en la informacion disponible otros benchmarks (MMLU, HumanEval, GSM8K, etc.), que no son aplicables a este tipo de modelo.

## Requisitos de hardware

- VRAM o RAM para inferencia: 29 MB en Q8_0 y 52 MB en F16, mas la memoria del contexto configurado; con `-c 4096 -np 8` cada una de las ocho peticiones concurrentes recibe 512 tokens.
- Cabe en cualquier CPU y en GPU consumer de gama muy baja, incluida una GPU integrada o un Raspberry Pi de ultima generacion segun el autor.
- GPU recomendadas: no se indican; el caso documentado es CPU (todas las cifras de la tabla de archivos se midieron en procesador con llama.cpp, build `1f1e6cb`).
- Opciones de despliegue: llama.cpp (`llama-server` con `--embedding -c 4096 -b 4096 -ub 4096 -np 8 --port 8080`), con endpoint compatible `/v1/embeddings`. Tambien puede usarse en cualquier runtime que consuma GGUF con soporte de embeddings.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato GGUF |
|---|---|---|---|---|---|
| strizh-kk-retriever | 25,34 M | 512 tokens | kk, ru | MIT | si (Q8_0, F16) |
| strizh-ru-retriever-GGUF | no disponible | no disponible | ru | no disponible (repositorio de AGmind) | si (Q8_0, F16) |
| bge-m3 | no disponible en la informacion proporcionada | no disponible | multilingue (segun el autor, mas fuerte en su comparacion) | no disponible | no disponible |

El autor compara explicitamente strizh-kk-retriever con bge-m3 y senala que el modelo kazajo es mas debil, sin cifras concretas en la informacion disponible. Existe tambien el modelo hermano strizh-ru-retriever-GGUF, de 384 dimensiones como este, del que la model card indica que sus Q5_0 y Q4_0 apenas ahorran 2-3 MB respecto al Q8_0 de 29 MB.

## Limitaciones y advertencias

- Es un encoder de embeddings, no un modelo generativo: no responde preguntas ni produce texto, solo calcula vectores.
- Ventana fija de 512 tokens: llama.cpp rechaza entradas mas largas, por lo que los documentos deben trocearse en pasajes.
- Qualidad inferior a bge-m3 segun el propio autor; no se recomienda como unico retriever en entornos multilingues amplios.
- Dependencia de prefijos manuales: `query: ` y `passage: ` deben escribirse con el espacio incluido; llama.cpp no los anade y omitirlos degrada los resultados.
- Riesgo de conversion incorrecta si se convierte con el conversor oficial de llama.cpp: el BERT con tokenizador XLM-RoBERTa mal configurado produce vectores ligeramente erroneos sin error visible; el autor proporciona `to_gguf.py` y `check_gguf.py`, y consta un PR abierto (35696) en llama.cpp a 26 de diciembre de 2026.
- Uso limitado a kazajo y ruso: no se documenta soporte de otros idiomas.
- Licencia MIT sin restricciones para uso comercial, obligando solo a la atribucion.
- Repositorio recien creado (26 de diciembre de 2026) con 0 descargas y 0 likes: validacion externa escasa.

## Enlaces

- [Hugging Face: AGmind/strizh-kk-retriever-GGUF](https://huggingface.co/AGmind/strizh-kk-retriever-GGUF)
- [Modelo base: AGmind/strizh-kk-retriever](https://huggingface.co/AGmind/strizh-kk-retriever)
- [Modelo hermano: AGmind/strizh-ru-retriever-GGUF](https://huggingface.co/AGmind/strizh-ru-retriever-GGUF)
- [Informe comparativo en agmind.ai (ru)](https://agmind.ai/ru/reports/kazakh-embedding-model/)
- [Sitio de AGmind](https://agmind.ai)
- [Script de conversion to_gguf.py](https://github.com/botAGI/AGmind-ML/blob/main/strizh-any-language/to_gguf.py)
- [Script de verificacion check_gguf.py](https://github.com/botAGI/AGmind-ML/blob/main/strizh-any-language/check_gguf.py)
- [PR de llama.cpp sobre el tokenizador XLM-RoBERTa](https://github.com/ggml-org/llama.cpp/pull/35696)
- [Informe sobre GGUF de multilingual-e5-small en llama.cpp](https://agmind.ai/reports/multilingual-e5-small-gguf-llama-cpp/)
- [Repositorio de llama.cpp](https://github.com/ggml-org/llama.cpp)
- [Dataset Belebele](https://huggingface.co/datasets/facebook/belebele)
