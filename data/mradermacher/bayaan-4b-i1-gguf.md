# mradermacher/Bayaan-4B-i1-GGUF

## Resumen

Bayaan-4B-i1-GGUF es la coleccion de cuantizaciones GGUF generadas por mradermacher a partir del modelo base Asadbuilds/Bayaan-4B, un modelo bilingue urdu-ingles de 4.022.468.096 parametros (aproximadamente 4B) construido sobre la arquitectura Qwen3. El modelo esta orientado a tareas conversacionales y al tratamiento del urdu, incluyendo la escritura nastaliq, un nicho poco cubierto por los modelos abiertos habituales. El dataset asociado es Asadbuilds/GanjinaUrdu.

La relevancia practica de este repositorio es que permite ejecutar el modelo en hardware modesto mediante llama.cpp y derivados (Ollama, LM Studio, etc.), con cuantizaciones que van desde 1,2 GB (IQ1_S) hasta 3,4 GB (Q6_K). Las cuantizaciones i1 emplean ficheros imatrix para preservar mejor la calidad en niveles bajos de bits, lo que resulta especialmente util en un modelo de 4B con vocabulario no latino.

La licencia es Apache 2.0, lo que facilita el uso comercial y la redistribucion, siempre con las atribuciones correspondientes. Los datos de arquitectura interna, contexto y entrenamiento del modelo base no estan disponibles en la informacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3 (transformer, segun la etiqueta `qwen3` del modelo base) |
| Parametros totales | 4.022.468.096 (~4B) |
| Parametros activos | no disponible (no consta que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF i1 (imatrix): IQ1_S, IQ1_M, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, Q2_K_S, Q2_K, IQ3_XXS, IQ3_XS, Q3_K_S, IQ3_S, IQ3_M, Q3_K_M, Q3_K_L, IQ4_XS, Q4_0, IQ4_NL, Q4_K_S, Q4_K_M, Q4_1, Q5_K_S, Q5_K_M, Q6_K |
| Idiomas soportados | urdu (ur), ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizado); el modelo base se distribuye en formato transformers |
| Tamano del repositorio | 48,0 GB (incluye todas las variantes) |
| Cuantizacion mas pequena | 1,2 GB (IQ1_S, IQ1_M) |
| Cuantizacion recomendada | 2,6 GB (Q4_K_M) |
| Cuantizacion de mayor calidad | 3,4 GB (Q6_K) |

## Arquitectura y entrenamiento

El modelo base Asadbuilds/Bayaan-4B deriva de la familia Qwen3, segun la etiqueta `qwen3` presente en los metadatos. Se trata, por tanto, de una arquitectura transformer de aproximadamente 4.022 millones de parametros, bilingue urdu-ingles y ajustada para uso conversacional. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

El repositorio que nos ocupa no es el modelo original, sino la cuantizacion del mismo realizada por mradermacher con el metodo i1, que utiliza ficheros imatrix (importance matrix) para calcular pesos de importancia por tensor antes de cuantizar. Este enfoque reduce la perdida de perplejidad en cuantizaciones de baja precision (IQ2, IQ3) en comparacion con las cuantizaciones estaticas. Existe tambien una version de cuantizaciones estaticas en mradermacher/Bayaan-4B-GGUF. El dataset de referencia es Asadbuilds/GanjinaUrdu, orientado al urdu.

## Capacidades

- Generacion de texto conversacional en urdu e ingles.
- Soporte de escritura urdu en estilo nastaliq (etiqueta `nastaliq`), lo que implica manejo de caracteres no latinos y direccion de escritura de derecha a izquierda.
- Capacidad bilingue urdu-ingles, con cambio de idioma dentro de la misma conversacion.
- Generacion de texto general, razonamiento y codigo heredados de la base Qwen3 (no verificados en la informacion disponible).
- Uso mediante endpoints compatibles (etiqueta `endpoints_compatible`).
- No se documenta soporte de tool calling, function calling, agentes, vision, audio ni modo de razonamiento explicito (etiquetas think) en la informacion disponible.

## Casos de uso

- Atencion al cliente en urdu: el modelo puede mantener conversaciones multi-turno en urdu e ingles, un caso poco cubierto por modelos abiertos de 4B. La cuantizacion Q4_K_M (2,6 GB) permite desplegarlo en servidores modestos o incluso en portatiles.
- Traduccion y asistencia bilingue urdu-ingles: generacion de respuestas y borradores en ambos idiomas, util en entornos de soporte, educacion o medios donde se mezclan urdu e ingles.
- Procesamiento de texto en escritura nastaliq: normalizacion, resumen o reescritura de documentos en urdu con la grafia nastaliq, aprovechando la especializacion del modelo base en ese idioma.
- Chatbot local en dispositivos con poca VRAM: con cuantizaciones IQ3_S (2,0 GB) o Q4_K_S (2,5 GB) el modelo cabe en GPUs consumer de 4-6 GB y se ejecuta en CPU con llama.cpp u Ollama.
- Prototipado rapido de aplicaciones conversacionales: el formato GGUF y la licencia Apache 2.0 permiten integrar el modelo en pipelines locales sin dependencias de API externas.
- Investigacion sobre modelos multilingues de bajo coste: util como punto de partida para estudiar el comportamiento de cuantizaciones i1 en idiomas no latinos y comparar calidad entre niveles de bits.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: entre 1,5 GB y 4 GB segun cuantizacion (IQ1_S ~1,2 GB de pesos, Q4_K_M ~2,6 GB, Q6_K ~3,4 GB), mas overhead de contexto KV.
- GPU recomendadas: cualquier GPU consumer con 6-8 GB de VRAM (RTX 3060, RTX 4060, RTX 4070) es suficiente para Q4_K_M o Q5_K_M; GPUs de datacenter (A100, H100) no son necesarias para un modelo de 4B.
- Cabe en GPU consumer: si, en practicamente cualquier GPU con 4 GB o mas para cuantizaciones bajas y 6-8 GB para cuantizaciones medias-altas.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, llama-cpp-python y otros motores compatibles con GGUF. No se recomienda vLLM para este repositorio concreto (formato GGUF), aunque el modelo base en transformers podria servirse con TGI o vLLM.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| Bayaan-4B-i1-GGUF (este) | ~4B | no disponible | ur, en | Apache 2.0 | GGUF |
| Asadbuilds/Bayaan-4B (base) | ~4B | no disponible | ur, en | Apache 2.0 | transformers |
| mradermacher/Bayaan-4B-GGUF (estatico) | ~4B | no disponible | ur, en | Apache 2.0 | GGUF |
| Qwen3-4B (familia base) | ~4B | no disponible | multilingue | no disponible | safetensors/GGUF |

No se dispone de datos de rendimiento comparativos en la informacion proporcionada; la comparativa se limita a parametros, formato y licencia.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la informacion disponible; al estar entrenado principalmente con datos en urdu e ingles, el comportamiento en otros idiomas no esta garantizado.
- Riesgo de alucinacion: inherente a los modelos de 4B; no se han publicado evaluaciones de fidelidad.
- Limitaciones de contexto e idioma: el contexto maximo no esta documentado; el soporte se limita a urdu e ingles.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero exige mantener avisos de copyright y atribucion; conviene revisar tambien la licencia del modelo base.
- Caveats para produccion: las cuantizaciones IQ1 e IQ2 tienen calidad muy reducida (el propio autor las etiqueta como "for the desperate" o "very low quality"); para produccion se recomienda Q4_K_M o superior. Las cuantizaciones i1 dependen de la implementacion de llama.cpp y pueden no ser compatibles con todos los motores GGUF.
- El repositorio ocupa 48 GB en total; descargar solo la variante necesaria.
- No se han publicado benchmarks que permitan validar la calidad del modelo base ni el impacto de la cuantizacion.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Bayaan-4B-i1-GGUF
- Modelo base: https://huggingface.co/Asadbuilds/Bayaan-4B
- Cuantizaciones estaticas: https://huggingface.co/mradermacher/Bayaan-4B-GGUF
- Dataset: https://huggingface.co/datasets/Asadbuilds/GanjinaUrdu
- Pagina de descargas del autor: https://hf.tst.eu/model#Bayaan-4B-i1-GGUF
- Guia de uso de GGUF (referencia de TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafica comparativa de cuantizaciones: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones de Artefact2: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
