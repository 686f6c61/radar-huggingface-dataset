# mradermacher/Atlantis-Pyramid-32B-GGUF

## Resumen

Atlantis-Pyramid-32B-GGUF es una distribucion de cuantizaciones estaticas en formato GGUF del modelo Coralfil/Atlantis-Pyramid-14B-Glyph, publicada por mradermacher. A pesar del "32B" en el nombre del repositorio, el modelo base real tiene 14.770.033.664 parametros (aproximadamente 14,8 mil millones), segun los datos de safetensors. Se trata, por tanto, de un modelo de unos 14B parametros orientado a dominios de ciencias del mar, restauracion oceanica, acuicultura, gestion del agua, acidificacion oceanica y biologia marina.

El modelo original esta construido sobre una base de la familia Qwen (segun las etiquetas de la model card) y ha sido ajustado mediante LoRA y SFT (supervised fine-tuning) para especializarse en tematicas oceanicas y climaticas. La model card del repositorio de cuantizaciones no detalla la composicion exacta del dataset de entrenamiento ni los hiperparametros del ajuste, por lo que buena parte de los datos tecnicos finos no estan disponibles.

La relevancia de esta ficha radica en que ofrece una via practica de despliegue del modelo en hardware de consumo: mradermacher proporciona 11 cuantizaciones GGUF que van desde Q2_K (5,9 GB) hasta Q8_0 (15,8 GB), lo que permite ejecutar el modelo en GPUs consumer y en CPU mediante llama.cpp u Ollama. La licencia Apache 2.0 facilita su uso comercial, aunque el idioma declarado es unicamente ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (base de la familia Qwen, ajuste LoRA + SFT); detalles finos no disponibles |
| Parametros totales | 14.770.033.664 (aprox. 14,8B) |
| Parametros activos | no disponible (no es MoE segun los datos disponibles) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0 |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (cuantizaciones estaticas); el modelo base original en safetensors |

## Arquitectura y entrenamiento

El modelo base Coralfil/Atlantis-Pyramid-14B-Glyph es un transformer de aproximadamente 14,8 mil millones de parametros, construido sobre una base de la familia Qwen segun las etiquetas de la model card. El ajuste se realizo mediante LoRA y SFT (supervised fine-tuning) para especializar el modelo en dominios de oceanografia, restauracion marina, acuicultura y gestion del agua. La model card no especifica el numero de tokens de entrenamiento, la composicion exacta del dataset, ni si se aplicaron tecnicas de RLHF o DPO adicionales; estos datos deben considerarse no disponibles.

Las cuantizaciones publicadas en este repositorio son estaticas (no se han generado versiones con imatrix/weighted segun indica el autor), lo que implica que la calidad relativa de cada quant sigue el comportamiento estandar de llama.cpp. El autor advierte que Q3_K_M es de "lower quality" y recomienda Q4_K_S y Q4_K_M como opciones rapidas, y Q8_0 como la de mejor calidad. No se documentan innovaciones tecnicas adicionales como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto conversacional en ingles, con especializacion en tematicas oceanicas y climaticas.
- Razonamiento sobre dominios cientificos: acidificacion oceanica, biologia marina, restauracion de ecosistemas costeros.
- Consultoria tecnica en acuicultura y gestion de recursos hidricos.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: limitadas al ingles segun la model card (language: en).
- Capacidades especiales (modo thinking, vision, audio): no disponibles en la informacion proporcionada.

## Casos de uso

- Asistencia a investigadores marinos: el modelo puede responder preguntas tecnicas sobre acidificacion oceanica y biologia marina, sirviendo como apoyo documental en la fase de revision bibliografica, siempre con verificacion humana de las fuentes.
- Soporte en gestion de acuicultura: genera recomendaciones sobre parametros de agua, manejo de poblaciones y bioseguridad en piscifactorias, aprovechando su ajuste SFT en el dominio.
- Educacion ambiental y divulgacion: redaccion de materiales explicativos sobre restauracion oceanica y cambio climatico para publicos no expertos, en ingles.
- Preprocesado de informes tecnicos: resumen y extraccion de puntos clave de documentacion sobre calidad del agua y ecosistemas costeros, desplegado localmente con llama.cpp para preservar la confidencialidad de los datos.
- Prototipado de asistentes conversacionales de nicho: al estar disponible en GGUF y con licencia Apache 2.0, permite construir demos de chatbot especializado en ciencias del mar sin coste de licencia y en hardware de consumo.
- Despliegue en entornos con recursos limitados: las cuantizaciones Q4_K_S (8,7 GB) y Q4_K_M (9,1 GB) permiten ejecutar el modelo en una GPU consumer de 12-16 GB o incluso en CPU, lo que facilita pruebas piloto en estaciones de investigacion sin infraestructura de datacenter.
- Filtrado y clasificacion de textos cientificos: uso como modelo de apoyo para etiquetar documentos sobre clima oceanico y recursos hidricos en pipelines de procesamiento por lotes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card del repositorio de cuantizaciones no incluye metricas como MMLU, HumanEval o GSM8K, ni comparaciones cuantitativas con otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia (segun cuantizacion): Q2_K ~5,9 GB; Q3_K_S ~6,8 GB; Q3_K_M ~7,4 GB; Q3_K_L ~8,0 GB; IQ4_XS ~8,3 GB; Q4_K_S ~8,7 GB; Q4_K_M ~9,1 GB; Q5_K_S ~10,4 GB; Q5_K_M ~10,6 GB; Q6_K ~12,2 GB; Q8_0 ~15,8 GB. A estas cifras hay que sumar el overhead de contexto y del runtime.
- GPU recomendadas: RTX 4090 (24 GB) para Q6_K y Q8_0 con contexto amplio; RTX 4080/4070 Ti Super (16 GB) para Q5_K_M o Q4_K_M; RTX 4060 Ti 16 GB o RTX 3080 12 GB para Q4_K_S. Para Q8_0 en datacenter, A100 o H100 ofrecen margen sobrado.
- Cabe en GPU consumer: si, en la mayoria de cuantizaciones Q4 y Q5 en tarjetas de 12-16 GB; Q2_K y Q3_K incluso en GPUs de 8 GB con contexto reducido.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, text-generation-webui y cualquier runtime compatible con GGUF. El autor enlaza a los README de TheBloke para instrucciones de uso y concatenacion de ficheros multiparte.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Atlantis-Pyramid-32B-GGUF (este) | ~14,8B | no disponible | Apache 2.0 | GGUF | Especializado en dominio oceanico, solo ingles |
| Coralfil/Atlantis-Pyramid-14B-Glyph | ~14,8B | no disponible | Apache 2.0 | safetensors | Modelo base original, sin cuantizar |
| Qwen base (familia) | variable | no disponible | variable | safetensors/GGUF | Base generica sobre la que se ajusto; sin especializacion oceanica |
| Otros GGUF de ~14B de mradermacher | variable | variable | variable | GGUF | Misma infraestructura de cuantizacion, distinto dominio |

No se dispone de datos de rendimiento comparativo entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo esta declarado unicamente en ingles; no se garantiza calidad en castellano ni en otros idiomas.
- Al ser un ajuste SFT de dominio especifico, puede alucinar referencias cientificas, datos numericos o citas bibliograficas; es imprescindible verificar cualquier afirmacion tecnica contra fuentes primarias.
- No se documentan sesgos especificos, pero al derivar de una base Qwen y entrenarse con datos no publicos, pueden heredarse sesgos de la base y del dataset de ajuste.
- La model card no detalla el dataset de entrenamiento ni los hiperparametros, lo que dificulta la reproducibilidad y la evaluacion de riesgos.
- El nombre del repositorio ("32B") no coincide con el tamano real (~14,8B), lo que puede inducir a error en la seleccion de hardware; conviene guiarse por los tamanos de fichero de cada quant.
- Las cuantizaciones son estaticas; no hay versiones imatrix/weighted, por lo que la perdida de calidad en cuants bajos (Q2_K, Q3_K_M) puede ser mayor que en alternativas con imatrix.
- La licencia Apache 2.0 permite uso comercial, pero el usuario debe asumir la responsabilidad sobre el cumplimiento de las condiciones de la base subyacente y de las fuentes de datos de entrenamiento, no documentadas.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/Atlantis-Pyramid-32B-GGUF
- Modelo base: https://huggingface.co/Coralfil/Atlantis-Pyramid-14B-Glyph
- Pagina de resumen del autor: https://hf.tst.eu/model#Atlantis-Pyramid-32B-GGUF
- README de referencia para uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafico de comparacion de quants (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizacion (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- FAQ y solicitudes de modelos de mradermacher: https://huggingface.co/mradermacher/model_requests
