# mradermacher/Sundance-26B-A4B-it-qat-i1-GGUF

## Resumen

Sundance-26B-A4B-it-qat-i1-GGUF es la version cuantizada en formato GGUF del modelo Sundance-26B-A4B-it-qat, publicado por el usuario mradermacher a partir del modelo base alphawolfdev/Sundance-26B-A4B-it-qat. Se trata de un modelo conversacional orientado a escritura creativa y roleplay, con etiquetas que lo vinculan a la familia Gemma 4 y a un estilo "19th-century" y "frontier". El sufijo A4B indica una arquitectura de mezcla de expertos (MoE) con aproximadamente 4.000 millones de parametros activos sobre un total de unos 25.200 millones, segun los metadatos del Hub (25.233.142.046 parametros).

La relevancia de esta publicacion radica en que ofrece un abanico muy amplio de cuantizaciones (desde IQ1_S de 8,4 GB hasta Q6_K de 22,7 GB) generadas con imatrix, lo que permite ejecutar un modelo de ~26B en hardware de consumo. El modelo esta etiquetado como "not-for-all-anecdotes" y "nsfw", por lo que no es apto para todos los publicos. La model card no proporciona informacion detallada sobre arquitectura interna, datos de entrenamiento ni resultados de benchmarks.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE), segun el sufijo A4B; arquitectura interna no disponible |
| Parametros totales | 25.233.142.046 (~25,2B) |
| Parametros activos | ~4B (inferido del sufijo A4B; no confirmado en la model card) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF: IQ1_S, IQ1_M, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, Q2_K, Q2_K_S, IQ3_XXS, IQ3_XS, IQ3_S, Q3_K_S, IQ3_M, Q3_K_M, Q3_K_L, IQ4_XS, Q4_0, Q4_K_S, Q4_1, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K (todas i1/imatrix) |
| Idiomas soportados | Ingles (en) y espanol (es) |
| Licencia | No disponible |
| Formato de pesos | GGUF (imatrix/i1); el modelo base en formato transformers |

## Arquitectura y entrenamiento

La model card no detalla la arquitectura interna mas alla de las etiquetas del Hub, que apuntan a una arquitectura MoE de la familia Gemma 4 con unos 25,2B de parametros totales y aproximadamente 4B activos por token (sufijo A4B). El sufijo "it" indica que es un modelo ajustado para instrucciones (instruction-tuned) y "qat" sugiere cuantizacion con entrenamiento (quantization-aware training) en el modelo base. No hay informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO.

La innovacion principal de esta publicacion no reside en el modelo en si, sino en el proceso de cuantizacion: mradermacher ha generado cuantizaciones ponderadas con imatrix (calibradas con un fichero imatrix especifico, incluido en el repositorio), lo que mejora la calidad de las cuantizaciones de baja precision frente a las estaticas. Ademas, el autor indica que se trata de un modelo de vision, y que los ficheros mmproj (si existen) se encuentran en el repositorio de cuantizaciones estaticas. El repositorio incluye tambien un grafico comparativo de perplejidad entre tipos de cuantizacion.

## Capacidades

- Generacion de texto conversacional y creativo, con enfasis en escritura creativa y roleplay.
- Capacidades de vision (el autor indica que es un modelo de vision; los ficheros mmproj estan en el repositorio estatico).
- Soporte multilingue limitado a ingles y espanol.
- Modo conversacional ("conversational" en las etiquetas), adecuado para dialogos multi-turno.
- Etiquetado como "frontier" y "19th-century", lo que sugiere un estilo de prosa o ambientacion historica, aunque no se detalla en la model card.
- Compatibilidad con endpoints (tag "endpoints_compatible").
- No se documenta soporte de tool calling, function calling, agentes ni modo de razonamiento explicito.

## Casos de uso

- Escritura creativa asistida: el modelo esta etiquetado especificamente para creative-writing, por lo que puede usarse para generar relatos, dialogos y prosa de estilo historico (etiqueta "19th-century") con un tono coherente.
- Roleplay conversacional: su etiqueta "roleplay" y su naturaleza instruction-tuned lo hacen adecuado para personajes interactivos en aplicaciones de entretenimiento, siempre que se respeten las advertencias de contenido NSFW.
- Generacion de ficcion en espanol: al declarar soporte de espanol, puede emplearse para narrativa y dialogos en castellano, aunque la calidad relativa frente al ingles no esta documentada.
- Despliegue local en hardware de consumo: las cuantizaciones IQ4_XS (14,0 GB) o Q4_K_M (16,9 GB) permiten ejecutar el modelo en GPUs de 16-24 GB, lo que facilita prototipos de escritura o chat sin infraestructura en la nube.
- Experimentacion con cuantizacion: el repositorio incluye el fichero imatrix y 23 variantes GGUF, lo que lo convierte en un banco de pruebas para comparar calidad y velocidad entre cuantizaciones.
- Integracion en pipelines de inferencia local: al ser GGUF, es compatible con llama.cpp y Ollama, lo que permite incorporarlo a herramientas de escritura o asistentes personales en local.
- Evaluacion de modelos MoE de ~26B: util para investigadores que quieran comparar el comportamiento de un MoE con ~4B activos frente a modelos densos de tamano similar en tareas creativas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (segun tamano del fichero GGUF, mas overhead de contexto): desde ~9-10 GB con IQ1_S/IQ2_XXS hasta ~24 GB con Q6_K.
- Cuantizaciones recomendadas por el autor: i1-Q4_K_M (16,9 GB, "fast, recommended") e i1-Q4_K_S (15,6 GB, "optimal size/speed/quality").
- GPU recomendadas: RTX 4090 (24 GB) para Q5_K_M/Q6_K; RTX 4080/4070 Ti (16 GB) para Q4_K_M; GPUs de 12 GB solo con cuantizaciones IQ3 o inferiores, con perdida de calidad.
- Cabe en GPU de consumo: si, en RTX 3090/4090 con cuantizaciones Q4-Q6, y en GPUs de 16 GB con Q4_K_M o inferiores.
- Opciones de despliegue: llama.cpp (formato nativo GGUF), Ollama, y cualquier runtime compatible con GGUF; el modelo base es compatible con transformers.
- Latencia y throughput estimados: no disponibles. Al ser un MoE con ~4B activos, se espera un throughput superior al de un modelo denso de 26B, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Sundance-26B-A4B-it-qat-i1-GGUF | ~25,2B totales / ~4B activos | No disponible | No disponible | GGUF (i1/imatrix) | Orientado a escritura creativa y roleplay; vision; en/es |
| Modelo base alphawolfdev/Sundance-26B-A4B-it-qat | ~25,2B totales / ~4B activos | No disponible | No disponible | transformers | Version sin cuantizar del mismo modelo |
| Cuantizaciones estaticas mradermacher/Sundance-26B-A4B-it-qat-GGUF | ~25,2B totales / ~4B activos | No disponible | No disponible | GGUF (estaticas) | Incluye ficheros mmproj para vision |

No se dispone de datos de benchmarks ni de modelos comparables de otras familias en la informacion proporcionada, por lo que no es posible establecer una comparativa de rendimiento con alternativas como Mistral, Llama o Qwen.

## Limitaciones y advertencias

- Contenido NSFW y etiqueta "not-for-all-audiences": el modelo no es apto para todos los publicos y requiere filtrado si se despliega en productos abiertos.
- Licencia no disponible: no se puede confirmar si el uso comercial esta permitido; es imprescindible consultar la licencia del modelo base antes de usarlo en produccion.
- Riesgo de alucinacion: no hay evaluaciones publicadas de fidelidad factual; en tareas creativas el riesgo es inherente.
- Contexto no documentado: se desconoce la longitud maxima de contexto, lo que limita el diseno de aplicaciones multi-turno o de documentos largos.
- Soporte multilingue limitado a ingles y espanol; no hay datos sobre calidad en espanol.
- Las cuantizaciones de baja precision (IQ1, IQ2, Q2_K) degradan notablemente la calidad; el propio autor las marca como "for the desperate" o "very low quality".
- El modelo es de vision, pero los ficheros mmproj no estan en este repositorio, sino en el de cuantizaciones estaticas; hay que descargarlos por separado para usar la modalidad visual.
- No se documenta soporte de tool calling ni de agentes, por lo que no es adecuado para flujos automatizados que requieran llamadas a funciones.
- El repositorio ocupa 301 GB en total por incluir todas las variantes; hay que descargar solo el fichero GGUF deseado.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/Sundance-26B-A4B-it-qat-i1-GGUF
- Modelo base: https://huggingface.co/alphawolfdev/Sundance-26B-A4B-it-qat
- Cuantizaciones estaticas (incluye mmproj): https://huggingface.co/mradermacher/Sundance-26B-A4B-it-qat-GGUF
- Pagina de resumen del modelo: https://hf.tst.eu/model#Sundance-26B-A4B-it-qat-i1-GGUF
- FAQ y peticiones de modelos: https://huggingface.co/mradermacher/model_requests
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafico de perplejidad por cuantizacion: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas de Artefact2 sobre cuantizacion: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
