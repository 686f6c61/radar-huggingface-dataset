# mradermacher/Anathema-V9.5-LLaMA-70B-GGUF

## Resumen

Anathema-V9.5-LLaMA-70B-GGUF es la version cuantizada en formato GGUF del modelo Anathema-V9.5-LLaMA-70B, un modelo de lenguaje de 70.553.706.560 parametros (aproximadamente 70,5 mil millones) construido sobre la arquitectura LLaMA y distribuido originalmente por el usuario TareksGraveyard. La cuantizacion ha sido realizada por mradermacher, un conocido publicador de versiones GGUF de modelos open source, y esta pensada para facilitar la ejecucion del modelo en hardware de consumo y en entornos de inferencia local mediante herramientas como llama.cpp, Ollama o LM Studio.

El modelo es el resultado de una fusion (merge) de modelos, segun indican las etiquetas `mergekit` y `merge` de la model card, lo que sugiere que se ha generado combinando pesos de otros modelos LLaMA de 70B. Su relevancia radica en que ofrece una alternativa de gran tamano en formato GGUF con multiples niveles de cuantizacion (desde Q2_K hasta Q8_0), permitiendo desplegar un modelo de 70B en GPUs con VRAM limitada o incluso en configuraciones con offloading a CPU.

La informacion disponible sobre el modelo base es escasa: no se detallan los datos de entrenamiento, la longitud de contexto ni la licencia. Esta ficha se basa exclusivamente en los metadatos del repositorio de Hugging Face y en la model card del cuantizador.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LLaMA (transformer decoder-only), modelo fusionado con mergekit |
| Parametros totales | 70.553.706.560 (~70,5B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0 |
| Idiomas soportados | en (ingles) |
| Licencia | no disponible |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura LLaMA de tipo transformer decoder-only con aproximadamente 70,5 mil millones de parametros. Las etiquetas del repositorio indican que ha sido creado mediante `mergekit`, una herramienta de fusion de modelos que combina los pesos de varios checkpoints para obtener un modelo resultante. No se dispone de informacion sobre que modelos concretos se fusionaron, ni sobre la metodologia de fusion empleada (por ejemplo, SLERP, TIES, DARE o linear).

No hay datos publicados sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de alineacion como RLHF o DPO. Tampoco se documentan innovaciones tecnicas especificas como decodificacion especulativa o atencion lineal. La model card del cuantizador se limita a listar los archivos GGUF generados y a remitir a la documentacion habitual de TheBloke para el uso de archivos GGUF multiparte.

## Capacidades

- Generacion de texto conversacional en ingles, segun la etiqueta `conversational` del repositorio.
- Razonamiento y generacion de codigo: capacidades esperables en un modelo LLaMA de 70B, aunque no documentadas explicitamente en la informacion disponible.
- Soporte multilingue limitado al ingles (unico idioma declarado).
- No se documenta soporte de tool calling, function calling ni modo de razonamiento explicito (etiquetas think).
- No se documenta soporte de vision, audio ni otras modalidades.
- Compatibilidad con endpoints (etiqueta `endpoints_compatible`), lo que indica que puede servirse mediante infraestructura compatible con la API de Hugging Face.

## Casos de uso

- Generacion de texto en ingles en local: el modelo puede ejecutarse con llama.cpp u Ollama usando las cuantizaciones Q4_K_M (42,6 GB) o Q5_K_M (50,0 GB), adecuadas para estaciones de trabajo con 48-64 GB de VRAM o con offloading parcial a CPU.
- Prototipado de asistentes conversacionales: la etiqueta `conversational` sugiere que el modelo esta orientado a dialogos multi-turno, aunque no se especifica la ventana de contexto disponible.
- Experimentacion con modelos fusionados: investigadores interesados en el efecto de las tecnicas de mergekit sobre modelos de 70B pueden usar esta version cuantizada para evaluar el comportamiento del merge sin necesidad de cargar los pesos completos en fp16.
- Evaluacion comparativa de cuantizaciones: el repositorio ofrece 11 variantes de cuantizacion, lo que permite estudiar el impacto de la precision en la calidad de salida (por ejemplo, comparando Q2_K de 26,5 GB con Q8_0 de 75,1 GB).
- Servicio de inferencia en entornos con GPU de gama alta: con una A100 de 80 GB o H100, la cuantizacion Q8_0 (75,1 GB) puede cargarse casi por completo en VRAM para maximizar la calidad.
- Integracion en pipelines de generacion de texto por lotes: al ser compatible con endpoints, puede desplegarse detras de una API para tareas de generacion de texto en ingles sin requisitos de baja latencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia segun cuantizacion: Q2_K ~26,5 GB; Q3_K_S ~31,0 GB; Q3_K_M ~34,4 GB; Q3_K_L ~37,2 GB; IQ4_XS ~38,4 GB; Q4_K_S ~40,4 GB; Q4_K_M ~42,6 GB; Q5_K_S ~48,8 GB; Q5_K_M ~50,0 GB; Q6_K ~58,0 GB; Q8_0 ~75,1 GB. A estas cifras hay que sumar el overhead de contexto y de la propia aplicacion de inferencia.
- GPU recomendadas: A100 80 GB o H100 80 GB para las cuantizaciones Q6_K y Q8_0 sin offloading; A100 40 GB, RTX A6000 48 GB o RTX 6000 Ada para Q4_K_M y Q5_K_M con offloading parcial; configuraciones multi-GPU para las cuantizaciones mayores.
- GPU de consumo: las cuantizaciones Q2_K a Q3_K_L pueden caber en una RTX 4090 de 24 GB solo con offloading significativo a CPU, lo que reduce sustancialmente el throughput. No es un modelo adecuado para GPUs de consumo de 24 GB o menos sin offloading.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio y cualquier runtime compatible con GGUF. Los archivos Q6_K y Q8_0 estan divididos en dos partes (part1of2 y part2of2) y requieren concatenacion previa.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Anathema-V9.5-LLaMA-70B-GGUF | ~70,5B | no disponible | no disponible | GGUF | Merge de modelos LLaMA 70B; solo ingles |
| Llama 2 70B (Meta) | 70B | 4.096 tokens | Llama 2 Community License | safetensors, GGUF | Modelo base ampliamente usado; contexto corto |
| Llama 3 70B (Meta) | 70B | 8.192 tokens | Llama 3 Community License | safetensors, GGUF | Mejor rendimiento general documentado; multilingue |
| Qwen 2.5 72B (Alibaba) | 72,7B | 131.072 tokens | Qwen License | safetensors, GGUF | Contexto muy largo; multilingue |

La comparativa se ofrece como referencia de categoria (modelos densos de ~70B en GGUF); no se dispone de datos de rendimiento de Anathema-V9.5-LLaMA-70B que permitan una comparacion cuantitativa.

## Limitaciones y advertencias

- Licencia no disponible: no se puede confirmar si el uso comercial esta permitido. Es imprescindible consultar la licencia del modelo base (TareksGraveyard/Anathema-V9.5-LLaMA-70B) antes de cualquier despliegue en produccion.
- Modelo fusionado sin documentacion: al tratarse de un merge via mergekit sin model card detallada, se desconocen los modelos de origen, los datos de entrenamiento y las posibles obligaciones de licencia heredadas.
- Solo ingles: el unico idioma declarado es `en`, por lo que no se recomienda su uso en castellano u otros idiomas.
- Longitud de contexto desconocida: no se puede garantizar el rendimiento en conversaciones largas ni en tareas que requieran contexto extendido.
- Riesgo de alucinacion: inherente a los modelos de lenguaje; no hay evaluaciones publicadas que cuantifiquen este riesgo.
- Sesgos: no se documentan evaluaciones de sesgo; al ser un merge de modelos LLaMA, es previsible que herede los sesgos de sus componentes.
- Cuantizaciones de baja precision: Q2_K y Q3_K_S pueden degradar notablemente la calidad; la propia model card recomienda Q4_K_S, Q4_K_M y Q8_0 como opciones equilibradas.
- Sin quants con imatrix: la model card indica que no hay cuantizaciones ponderadas/imatrix disponibles en el momento de la publicacion, lo que limita las opciones de calidad intermedia.
- Repositorio muy grande: 481,3 GB en total, lo que implica requisitos de almacenamiento considerables si se descargan varias cuantizaciones.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/Anathema-V9.5-LLaMA-70B-GGUF
- Modelo base: https://huggingface.co/TareksGraveyard/Anathema-V9.5-LLaMA-70B
- Pagina de descargas del cuantizador: https://hf.tst.eu/model#Anathema-V9.5-LLaMA-70B-GGUF
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafica comparativa de cuantizaciones: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones de Artefact2: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- FAQ y peticiones de cuantizacion: https://huggingface.co/mradermacher/model_requests
- Empresa del cuantizador: https://www.nethype.de/
