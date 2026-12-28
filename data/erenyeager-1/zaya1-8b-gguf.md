# erenyeager-1/ZAYA1-8B-GGUF

## Resumen

ZAYA1-8B-GGUF es la version cuantizada en formato GGUF del modelo ZAYA1-8B de Zyphra, un modelo de lenguaje conversacional de 8.840.069.624 parametros (segun los metadatos del Hub) orientado a generacion de texto en ingles. Las cuantizaciones estaticas han sido generadas por mradermacher a partir de los pesos originales en formato transformers, y el repositorio lo publica bajo la cuenta de usuario erenyeager-1 con licencia Apache 2.0.

El interes de esta ficha es practico: ofrece una via de despliegue en local mediante llama.cpp, Ollama u otros motores compatibles con GGUF, con ficheros que van desde los 3,7 GB de la cuantizacion Q2_K hasta los 17,9 GB del f16. La ficha del autor no documenta la arquitectura, la longitud de contexto ni los datos de entrenamiento del modelo base, por lo que estos apartados se marcan como no disponibles.

Al tratarse de una republicacion de cuantizaciones ajenas, la informacion tecnica detallada debe consultarse en el repositorio del modelo base Zyphra/ZAYA1-8B. El repositorio tiene un tamano total de 80,7 GB y 0 descargas registradas en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base transformer; detalles no publicados en esta ficha) |
| Parametros totales | 8.840.069.624 (segun metadatos del Hub) |
| Parametros activos | no aplica / no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0 y f16 |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (cuantizaciones estaticas generadas desde pesos transformers) |

Tabla de ficheros GGUF disponibles:

| Fichero | Tipo | Tamano (GB) | Nota |
|---|---|---|---|
| ZAYA1-8B.Q2_K.gguf | Q2_K | 3,7 | — |
| ZAYA1-8B.Q3_K_S.gguf | Q3_K_S | 4,3 | — |
| ZAYA1-8B.Q3_K_M.gguf | Q3_K_M | 4,7 | calidad inferior |
| ZAYA1-8B.Q3_K_L.gguf | Q3_K_L | 5,0 | — |
| ZAYA1-8B.IQ4_XS.gguf | IQ4_XS | 5,2 | — |
| ZAYA1-8B.Q4_K_S.gguf | Q4_K_S | 5,4 | rapido, recomendado |
| ZAYA1-8B.Q4_K_M.gguf | Q4_K_M | 5,7 | rapido, recomendado |
| ZAYA1-8B.Q5_K_S.gguf | Q5_K_S | 6,4 | — |
| ZAYA1-8B.Q5_K_M.gguf | Q5_K_M | 6,6 | — |
| ZAYA1-8B.Q6_K.gguf | Q6_K | 7,5 | muy buena calidad |
| ZAYA1-8B.Q8_0.gguf | Q8_0 | 9,6 | rapido, mejor calidad |
| ZAYA1-8B.f16.gguf | f16 | 17,9 | 16 bpw, sobredimensionado |

## Arquitectura y entrenamiento

La ficha no proporciona informacion sobre la arquitectura interna del modelo base Zyphra/ZAYA1-8B, ni sobre el numero de tokens de entrenamiento, la composicion del dataset o si se aplicaron tecnicas de alineacion como RLHF o DPO. Los metadatos del Hub indican que el modelo base se publica con la libreria transformers y que esta variante es una conversion a GGUF con cuantizacion estatica (quantize_version 2, output_tensor_quantised 1, convert_type hf).

El proceso de cuantizacion se ha realizado sin ficheros de imatrix ponderados: la propia model card indica que no habia cuantizaciones ponderadas por imatrix disponibles en el momento de la publicacion, lo que puede suponer una ligera perdida de calidad en las cuantizaciones de baja precision (especialmente Q2_K y Q3_K) frente a variantes i-quant equivalentes. Las cuantizaciones IQ4_XS y superiores son las opciones recomendadas para uso en produccion.

## Capacidades

- Generacion de texto conversacional en ingles, segun la etiqueta «conversational» del repositorio.
- Compatibilidad con endpoints de inferencia (tag «endpoints_compatible»).
- Ejecucion en local mediante motores compatibles con GGUF (llama.cpp, Ollama y similares).
- Idiomas: unicamente ingles declarado; no se documenta soporte multilingue.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades de vision o audio: no disponibles.
- Modo de razonamiento explicito: no disponible.

## Casos de uso

- Asistentes conversacionales en local: el modelo puede desplegarse con llama.cpp u Ollama en equipos sin GPU dedicada usando la cuantizacion Q4_K_S (5,4 GB), lo que permite mantener un chatbot en ingles totalmente offline.
- Prototipado rapido de aplicaciones de chat: la cuantizacion Q4_K_M (5,7 GB) ofrece un equilibrio entre calidad y velocidad adecuado para entornos de desarrollo con GPU de consumo de 8 GB de VRAM.
- Procesamiento por lotes en CPU: con Q3_K_S (4,3 GB) o Q2_K (3,7 GB) el modelo cabe en servidores sin acelerador, util para tareas de generacion de texto en lote donde la latencia no es critica.
- Evaluacion comparativa de cuantizaciones: el repositorio incluye doce variantes desde Q2_K hasta f16, lo que permite medir el impacto de la cuantizacion en perplejidad y calidad de salida sobre un mismo modelo base.
- Integracion en pipelines de inferencia con endpoints compatibles: la etiqueta «endpoints_compatible» indica que puede servirse a traves de servidores de inferencia que acepten pesos GGUF.
- Educacion e investigacion: al estar bajo licencia Apache 2.0, el modelo puede usarse como base para experimentos academicos de ajuste fino o evaluacion sin restricciones comerciales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (pesos + overhead de contexto): aproximadamente 4 GB con Q2_K, 5-6 GB con Q4_K_S/Q4_K_M, 7-8 GB con Q6_K y 10-11 GB con Q8_0; el f16 requiere en torno a 18-20 GB.
- GPU recomendadas: RTX 3060 12 GB, RTX 4070, RTX 4080 o RTX 4090 para cuantizaciones Q4 a Q8; A100 o H100 solo si se requiere f16 o alto throughput.
- Cabe en GPU de consumo: si, en tarjetas con 6 GB o mas para Q4_K_S/Q4_K_M; en tarjetas de 4 GB solo con Q2_K o Q3_K_S y contextos cortos.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, text-generation-webui y cualquier motor compatible con GGUF; vLLM y TGI no consumen GGUF de forma nativa.
- Latencia y throughput estimados: no disponibles (no se han publicado mediciones).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| ZAYA1-8B-GGUF (esta ficha) | 8,84 B | no disponible | Apache 2.0 | GGUF | Cuantizaciones estaticas, solo ingles |
| Zyphra/ZAYA1-8B (modelo base) | 8,84 B | no disponible | Apache 2.0 | safetensors (transformers) | Pesos originales sin cuantizar |
| Alternativas de ~8 B en GGUF | no disponible | no disponible | no disponible | GGUF | No se dispone de datos comparativos en la informacion proporcionada |

No se dispone de datos de benchmarks ni de especificaciones de modelos comparables en la informacion proporcionada, por lo que no es posible establecer una comparativa cuantitativa.

## Limitaciones y advertencias

- Solo se declara soporte de ingles; el rendimiento en castellano u otros idiomas no esta garantizado.
- Al ser una cuantizacion estatica sin imatrix, las variantes Q2_K y Q3_K pueden degradar notablemente la calidad frente a los pesos originales.
- La cuantizacion f16 (17,9 GB) duplica el tamano de Q8_0 sin ventaja practica apreciable en la mayoria de casos.
- No se documentan sesgos conocidos ni tasas de alucinacion; deben evaluarse antes de usar el modelo en produccion.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar los terminos del modelo base Zyphra/ZAYA1-8B por si impone condiciones adicionales.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta: no hay evidencia comunitaria de su calidad ni de su correcto funcionamiento.
- El repositorio ocupa 80,7 GB, lo que implica descargar unicamente el fichero GGUF necesario en lugar del repositorio completo.
- No hay informacion sobre longitud de contexto, lo que impide planificar cargas de trabajo con ventanas largas.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/erenyeager-1/ZAYA1-8B-GGUF
- Modelo base: https://huggingface.co/Zyphra/ZAYA1-8B
- Pagina de cuantizaciones de mradermacher: https://huggingface.co/mradermacher/ZAYA1-8B-GGUF
- Listado de ficheros GGUF: https://hf.tst.eu/model#ZAYA1-8B-GGUF
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafica comparativa de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizacion (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Peticiones de cuantizacion de mradermacher: https://huggingface.co/mradermacher/model_requests
