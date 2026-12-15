# mradermacher/Kerberos-26B-A4B-GGUF

## Resumen

Kerberos-26B-A4B-GGUF es la distribucion en formato GGUF del modelo Kerberos-26B-A4B, un modelo de lenguaje de arquitectura MoE (mixture of experts) de aproximadamente 26.000 millones de parametros totales con unos 4.000 millones activos por token, segun indica el sufijo "A4B" del nombre. El modelo original lo desarrolla Naphula, y esta version cuantizada la publica mradermacher, conocido por distribuir cuantizaciones GGUF de modelos open source para su uso con llama.cpp y herramientas compatibles.

El modelo esta orientado a generacion creativa: escritura de ficcion, roleplay, generacion de tramas y sub-tramas, narrativa de terror, romance, ciencia ficcion y suspense, con enfasis en prosa vivida y contenido sin censura (etiquetas "uncensored", "swearing", "dark writing"). Los tags del repositorio mencionan "gemma" y "gemma4" junto con "merge" y "mergekit", lo que sugiere que el modelo base se construyo mediante fusion de modelos de la familia Gemma con tecnicas de mergekit, aunque la model card no detalla la receta exacta.

Su relevancia practica radica en que ofrece una ventana de cuantizaciones muy amplia (desde Q2_K de 10,9 GB hasta Q8_0 de 27,7 GB), lo que permite ejecutarlo en hardware de consumo con cuantizaciones agresivas o en GPUs de gama alta con cuantizaciones de mayor calidad. La licencia Apache 2.0 facilita su uso comercial, aunque la ausencia de documentacion tecnica detallada en la model card limita la evaluacion rigurosa de sus capacidades.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mixture of experts), segun tags "moe" y "moe_della"; familia Gemma segun tags "gemma" y "gemma4"; detalles de capas y atencion no disponibles |
| Parametros totales | 25.971.339.550 (~26B) |
| Parametros activos | ~4B (inferido del sufijo "A4B"; no confirmado en la model card) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0 (estaticas); versiones ponderadas/imatrix en repositorio separado |
| Idiomas soportados | Ingles (tag "language: en") |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizaciones estaticas); el modelo base en transformers previsiblemente en safetensors, no confirmado |

## Arquitectura y entrenamiento

La informacion disponible indica que Kerberos-26B-A4B es un modelo MoE con aproximadamente 26.000 millones de parametros totales y unos 4.000 millones activos por token. Los tags del repositorio incluyen "gemma", "gemma4", "merge", "mergekit", "mergekit-exp", "della" y "moe_della", lo que apunta a un modelo obtenido mediante fusion (merge) de modelos de la familia Gemma con tecnicas experimentales de mergekit, posiblemente combinando expertos o arquitecturas densas para producir un MoE. No se dispone de detalles sobre el numero de capas, dimensiones ocultas, numero de expertos, mecanismo de atencion ni ventana de contexto.

Tampoco hay informacion sobre el proceso de entrenamiento: numero de tokens, composicion del dataset, uso de RLHF, DPO o fine-tuning supervisado. Los tags "uncensored" y "swearing" sugieren que el modelo ha sido ajustado o fusionado para reducir los rechazos y filtros de contenido, orientandolo a escritura creativa sin restricciones, pero no se documenta la metodologia. La model card de esta distribucion GGUF es exclusivamente tecnica sobre las cuantizaciones y no aporta informacion de arquitectura ni entrenamiento del modelo original.

## Capacidades

- Generacion de texto creativo en ingles: ficcion, narrativa, prosa vivida ("vivid prosing", "vivid writing").
- Escritura de generos especificos: terror ("horror", "dark writing"), romance, ciencia ficcion, suspense.
- Roleplay y conversacion multi-turno ("roleplaying", "rp", "conversational").
- Generacion de tramas y sub-tramas ("plot generation", "sub-plot generation").
- Continuacion de escenas ("scene continue").
- Contenido sin censura: el modelo esta etiquetado como "uncensored" y tolera lenguaje soez ("swearing").
- No hay evidencia en la informacion disponible de soporte de tool calling, function calling, agentes, razonamiento multi-paso, vision, audio, modo thinking ni capacidades multilingues mas alla del ingles.

## Casos de uso

- Escritura de ficcion asistida: el modelo puede generar capitulos, escenas y dialogos en generos como terror, romance o ciencia ficcion, aprovechando su orientacion a prosa vivida y su tolerancia a contenido adulto o sin censura. Es adecuado para autores que necesitan borradores rapidos o continuaciones de escena.
- Roleplay conversacional: con etiquetas como "rp" y "conversational", el modelo puede mantener personajes en conversaciones multi-turno, util en plataformas de roleplay o prototipos de companeros virtuales, siempre que el contexto disponible lo permita (longitud no documentada).
- Generacion de tramas y sub-tramas para guiones o novelas: los tags "plot generation" y "sub-plot generation" indican que el modelo esta afinado para proponer arcos narrativos, giros y subtramas, util en fases de ideacion creativa.
- Continuacion de escenas en pipelines de escritura: "scene continue" sugiere que el modelo puede retomar un texto existente y continuarlo de forma coherente, integrable en editores o herramientas de escritura.
- Prototipado de narrativa interactiva y videojuegos: el modelo puede generar descripciones, dialogos y eventos para juegos de rol o ficcion interactiva, ejecutandose localmente con cuantizaciones Q4_K_M (17,3 GB) en GPUs de consumo de gama alta.
- Generacion de contenido para comunidades creativas: al estar etiquetado como "uncensored", puede emplearse en plataformas donde se requiere ficcion sin filtros, con la advertencia de que el operador debe asumir la responsabilidad sobre el contenido generado.
- Experimentacion con arquitecturas MoE en local: para investigadores que quieran estudiar el comportamiento de un MoE de ~26B con ~4B activos, las cuantizaciones GGUF permiten desplegarlo con llama.cpp sin necesidad de infraestructura de datacenter.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia segun cuantizacion (tamano del archivo GGUF, sin contar overhead de contexto KV cache):
  - Q2_K: 10,9 GB
  - Q3_K_S: 12,6 GB
  - Q3_K_M: 13,7 GB
  - Q3_K_L: 14,2 GB
  - IQ4_XS: 14,6 GB
  - Q4_K_S: 16,0 GB
  - Q4_K_M: 17,3 GB (recomendada por el cuantizador como "fast, recommended")
  - Q5_K_S: 18,6 GB
  - Q5_K_M: 19,7 GB
  - Q6_K: 23,3 GB
  - Q8_0: 27,7 GB
- GPU recomendadas: no hay recomendaciones oficiales en la informacion disponible. Por tamano, Q4_K_M (17,3 GB) encaja en GPUs de 24 GB como RTX 3090/4090; Q8_0 (27,7 GB) requiere GPUs de 32 GB o superiores (A100 40GB, H100, RTX 5090 si estuviera disponible). Cuantizaciones Q2_K a Q3_K_L podrian caber en GPUs de 12-16 GB con margen limitado para el contexto.
- Cabe en GPU de consumo: si, en RTX 3090/4090 con Q4_K_M o inferiores; en GPUs de 12 GB solo con cuantizaciones Q2_K o Q3_K_S y contexto reducido.
- Opciones de despliegue: llama.cpp (formato nativo GGUF), Ollama, LM Studio, y cualquier runtime compatible con GGUF. El tag "endpoints_compatible" sugiere compatibilidad con endpoints de inferencia tipo Hugging Face. No se menciona vLLM ni TGI para esta distribucion GGUF.
- Latencia y throughput estimados: no disponibles. Al ser un MoE con ~4B parametros activos, se espera un throughput superior al de un modelo denso de 26B, pero no hay mediciones publicadas en la informacion proporcionada.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones detalladas de modelos comparables en la informacion proporcionada, por lo que la comparativa cuantitativa no esta disponible. A nivel estructural, el modelo se posiciona como un MoE de ~26B totales y ~4B activos orientado a escritura creativa sin censura, lo que lo acerca a otros MoE de la familia Gemma o a merges creativos de la comunidad, pero sin datos verificables de rendimiento no es posible establecer comparaciones rigurosas.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Kerberos-26B-A4B-GGUF | ~26B totales / ~4B activos | no disponible | Apache 2.0 | GGUF en Hugging Face |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la informacion disponible. Al ser un modelo de escritura creativa sin censura, es probable que reproduzca estereotipos y contenido sensible si no se aplican filtros externos.
- Riesgo de alucinacion: no evaluado en la informacion disponible; en tareas de generacion creativa el riesgo es inherente y debe asumirse.
- Limitaciones de contexto o idioma: solo se declara ingles como idioma soportado; la longitud de contexto no esta documentada, lo que dificulta planificar usos con conversaciones largas o documentos extensos.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo base Naphula/Kerberos-26B-A4B y los modelos fusionados de origen (posiblemente Gemma) podrian tener terminos adicionales que no se detallan en esta model card; conviene revisar la licencia del modelo base antes de uso comercial.
- Caveats para produccion: la model card de esta distribucion no documenta arquitectura, entrenamiento, contexto ni benchmarks; el modelo esta etiquetado como "uncensored" y con "swearing", lo que implica que no aplica filtros de seguridad y el operador debe implementar moderacion propia si el despliegue es publico. La cuantizacion Q3_K_M esta marcada como "lower quality" por el propio cuantizador.
- El repositorio ocupa 187,7 GB en total por incluir todas las cuantizaciones; descargar solo el archivo GGUF deseado.

## Enlaces

- Repositorio Hugging Face (esta distribucion): https://huggingface.co/mradermacher/Kerberos-26B-A4B-GGUF
- Modelo base: https://huggingface.co/Naphula/Kerberos-26B-A4B
- Cuantizaciones ponderadas/imatrix: https://huggingface.co/mradermacher/Kerberos-26B-A4B-i1-GGUF
- Pagina de resumen y descargas del cuantizador: https://hf.tst.eu/model#Kerberos-26B-A4B-GGUF
- Solicitudes de cuantizacion del autor: https://huggingface.co/mradermacher/model_requests
- Grafica comparativa de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Ejemplo de uso de GGUF (README de TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
