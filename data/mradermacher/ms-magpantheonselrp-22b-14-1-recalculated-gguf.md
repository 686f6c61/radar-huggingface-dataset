# mradermacher/MS-MagpantheonselRP-22B-14.1-Recalculated-GGUF

## Resumen

MS-MagpantheonselRP-22B-14.1-Recalculated-GGUF es la version cuantizada en formato GGUF del modelo de fusion MS-MagpantheonselRP-22B-14.1-Recalculated, publicado originalmente por Kaoeiri y convertido por mradermacher. Se trata de un merge de modelos de aproximadamente 22 247 282 688 parametros (unos 22,2B) con orientacion conversacional, generado con mergekit y destinado a inferencia en ingles.

El modelo resultante del merge se distribuye en forma de pesos Transformers en el repositorio base, mientras que este repositorio ofrece doce variantes GGUF estaticas (desde Q2_K de 8,4 GB hasta Q8_0 de 23,7 GB), lo que permite ejecutarlo con llama.cpp, Ollama y otras herramientas compatibles con GGUF sin necesidad de GPU de gran capacidad. El repositorio completo ocupa 151,4 GB y acumula 482 descargas y 0 likes en el momento de la consulta.

Su relevancia practica es la de un modelo conversacional de tamano medio (22B) con opciones de cuantizacion muy agresivas: el Q2_K de 8,4 GB lo hace ejecutable en GPU de consumo con 12 GB de VRAM, mientras que las variantes Q4_K_M (13,4 GB) y Q5_K_M (15,8 GB) ofrecen un equilibrio razonable de calidad y requisitos de memoria. No se dispone de model card del modelo base, por lo que no hay datos sobre arquitectura interna, contexto, entrenamiento ni licencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer; detalles internos (capas, atencion, etc.) no disponibles. Derivado de un merge con mergekit |
| Parametros totales | 22 247 282 688 (~22,2B) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF estaticos: Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0. No hay disponibles cuantizaciones ponderadas ni imatrix del autor en el momento de la consulta |
| Idiomas soportados | Ingles (etiqueta `language: en`) |
| Licencia | No disponible |
| Formato de pesos | GGUF (pesos originales en formato Transformers/Hugging Face en el repositorio base) |

## Arquitectura y entrenamiento

El modelo es el resultado de una fusion (merge) de modelos realizada con mergekit, segun las etiquetas de la model card (`mergekit`, `merge`). El repositorio base, Kaoeiri/MS-MagpantheonselRP-22B-14.1-Recalculated, es el origen de los pesos sin cuantizar; su model card no esta incluida en la informacion proporcionada, por lo que se desconocen los modelos fusionados, el metodo de fusion (SLERP, TIES, DARE, etc.), la arquitectura exacta (numero de capas, dimensiones, tipo de atencion) y la longitud de contexto nativa.

Tampoco se dispone de datos sobre el entrenamiento: numero de tokens, composicion del dataset, uso de RLHF/DPO, ajuste de instrucciones o tecnicas de post-entrenamiento. El sufijo "RP" y la orientacion conversacional del modelo sugieren un ajuste orientado a roleplay o dialogo, pero no hay documentacion que lo confirme ni detalles sobre innovaciones tecnicas, decodificacion especulativa o atencion lineal. Las cuantizaciones GGUF de mradermacher son estaticas (segun el README, sin imatrix disponibles), generadas con el flujo habitual de conversion a formato GGUF e inferencia compatible con llama.cpp.

## Capacidades

- Generacion de texto conversacional en ingles, con el modelo base disenado para tareas de dialogo (tags del Hub: `conversational`, `text-generation`).
- No hay evidencia documentada de capacidades de razonamiento formal, matematicas, generacion de codigo, vision, audio o modo de pensamiento (thinking mode).
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- Multilingue: unicamente se declara ingles en los metadatos; no hay indicacion de soporte para otros idiomas.
- Finetuning de roleplay/conversacion inferido por la nomenclatura (RP) y el uso habitual de estos merges, aunque no confirmado por la model card.

## Casos de uso

- Roleplay y acompanamiento conversacional: el modelo deriva de un merge orientado a RP y se distribuye en GGUF ligeros (Q4_K_M de 13,4 GB), lo que permite ejecutarlo en una GPU de consumo para sesiones de dialogo interactivas con personajes o escenarios ficticios.
- Prototipado de chatbots en local: con la variante Q3_K_M (10,9 GB) o Q2_K (8,4 GB) se puede desplegar un asistente conversacional en una estacion de trabajo sin servidor dedicado, usando llama.cpp u Ollama para pruebas de concepto de aplicaciones de chat en ingles.
- Experimentos de investigacion sobre modelos fusionados: el repositorio permite evaluar el efecto de distintos niveles de cuantizacion (Q2_K a Q8_0) sobre la calidad percibida de un merge de 22B, comparando salidas en un mismo prompt entre versiones de 8,4 GB y 23,7 GB.
- Generacion de texto creativo en ingles: narrativa, guiones y dialogos, aprovechando la orientacion conversacional del modelo base; la ausencia de datos de contexto impide recomendar longitudes superiores a las que el backend GGUF permita por configuracion.
- Pruebas de integracion con endpoints compatibles: el tag `endpoints_compatible` indica que el repostorio esta preparado para el despliegue en endpoints gestionados que acepten GGUF, util para validar pipelines de inferencia antes de invertir en GPU.
- Evaluacion comparativa de cuantizaciones para despliegue: las doce variantes publicadas permiten medir throughput y uso de memoria en distintas plataformas (CPU, GPU consumer, GPU de centro de datos) con un mismo modelo base; sin embargo, no hay datos publicados de latencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (segun tamano GGUF): Q2_K ~8,4 GB, Q3_K_S ~9,7 GB, Q3_K_M ~10,9 GB, Q3_K_L ~11,8 GB, IQ4_XS ~12,1 GB, Q4_K_S ~12,8 GB, Q4_K_M ~13,4 GB, Q5_K_S ~15,4 GB, Q5_K_M ~15,8 GB, Q6_K ~18,4 GB, Q8_0 ~23,7 GB. A esto hay que sumar el overhead de contexto KV-cache, no cuantificado en la informacion proporcionada.
- GPU recomendadas: no hay especificaciones del autor; por tamano, Q2_K y Q3_K encajan en GPUs consumer de 12 GB (por ejemplo RTX 3060 12 GB, RTX 4070); Q4_K_M y Q5_K_M encajan en GPUs de 16-24 GB (RTX 4080, RTX 4090, RTX 3090); Q8_0 requiere 24 GB o mas (RTX 4090, A6000) o repartir entre GPU/CPU.
- Cabe en consumer GPU: si, desde Q2_K hasta Q5_K_M con 12-24 GB de VRAM, siempre que el contexto configurado sea moderado; las variantes Q6_K y Q8_0 son mas exigentes.
- Opciones de despliegue: llama.cpp (formato GGUF nativo), Ollama (importando el GGUF), y otros servidores compatibles con GGUF. No se documenta el uso con vLLM ni TGI, que suelen requerir los pesos en safetensors del repositorio base.
- Latencia y throughput estimados: no disponibles (no se publican mediciones en la informacion proporcionada).

## Comparativa con modelos similares

No disponible. La informacion proporcionada no identifica los modelos fusionados ni incluye benchmarks que permitan comparar con alternativas de la misma categoria; por tanto, no se dispone de una comparativa fiable con otros modelos de 22B o de roleplay.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| MS-MagpantheonselRP-22B-14.1-Recalculated-GGUF | ~22,2B | No disponible | No disponible | GGUF en Hugging Face (12 cuantizaciones) |
| Alternativas de la misma categoria | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no hay informacion sobre sesgos; al ser un merge de modelos entrenados principalmente en ingles, es probable que presente sesgos culturales y linguisticos propios de sus datos de origen, no documentados.
- Riesgo de alucinacion: inherente a los modelos de lenguaje; no se aportan evaluaciones de fidelidad ni de tasa de alucinacion.
- Limitaciones de contexto o idioma: solo ingles declarado; la longitud de contexto nativa es desconocida, y las cuantizaciones Q2_K y Q3_K pueden degradar sensiblemente la coherencia y la adherencia a instrucciones (el propio README marca Q3_K_M como "lower quality").
- Restricciones de licencia para uso comercial: la licencia no esta disponible, por lo que no se puede confirmar la legalidad de un uso comercial; se recomienda consultar la licencia del modelo base Kaoeiri/MS-MagpantheonselRP-22B-14.1-Recalculated antes de cualquier despliegue.
- Caveats para produccion: el repositorio pesa 151,4 GB por acumular todas las cuantizaciones; conviene descargar solo el fichero necesario. No hay cuantizaciones imatrix, lo que puede reducir la calidad frente a quants ponderados del mismo tamano. La model card disponible es la generada por el cuantizador y no describe el modelo base, por lo que faltan datos criticos de arquitectura, entrenamiento y seguridad para entornos productivos.
- No se dispone de informacion sobre comportamiento en contextos largos, tool calling ni capacidades de codigo, por lo que no se recomienda asumirlas.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/MS-MagpantheonselRP-22B-14.1-Recalculated-GGUF
- Modelo base: https://huggingface.co/Kaoeiri/MS-MagpantheonselRP-22B-14.1-Recalculated
- Lista rapida de descargas y vista general del cuantizador: https://hf.tst.eu/model#MS-MagpantheonselRP-22B-14.1-Recalculated-GGUF
- Guia de uso de GGUF (README de TheBloke citado en la model card): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafica de comparacion de cuantizaciones de ikawrakow: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas de Artefact2 sobre cuantizaciones: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Repositorio de solicitudes de cuantizacion de mradermacher: https://huggingface.co/mradermacher/model_requests
- Empresa de mradermacher: https://www.nethype.de/
- Perfil de colaborador (nicoboss): https://huggingface.co/nicoboss
