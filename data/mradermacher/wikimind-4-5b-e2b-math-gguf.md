# mradermacher/WikiMind-4-5B-E2B-Math-GGUF

## Resumen

WikiMind-4-5B-E2B-Math es un modelo de lenguaje de 4.647.450.147 parámetros (aproximadamente 4,65 mil millones) especializado en matemáticas y razonamiento, desarrollado por Tom09S y publicado bajo licencia Apache 2.0. Esta ficha concreta corresponde a la versión cuantizada en formato GGUF realizada por mradermacher, que facilita su despliegue en hardware de consumo mediante llama.cpp y herramientas compatibles. El modelo base es Tom09S/WikiMind-4-5B-E2B-Math, un ajuste fino (SFT) con fusión de LoRA sobre una arquitectura de tipo MoE con aproximadamente 5B de parámetros totales y unos 2B activos, según se deduce del sufijo "E2B" en el nombre.

El modelo está orientado a tareas de razonamiento matemático y conversación, con soporte declarado para francés e inglés. La versión GGUF incluye además un suplemento multimodal (mmproj), lo que indica capacidades de visión en el modelo base, aunque la información disponible no detalla el alcance exacto de dichas capacidades. La licencia Apache 2.0 permite uso comercial sin restricciones adicionales significativas.

La relevancia de esta ficha radica en que ofrece una vía práctica para ejecutar un modelo de razonamiento matemático de ~5B parámetros en GPUs de consumo, con múltiples niveles de cuantización que van desde 3,1 GB (Q2_K) hasta 9,4 GB (f16), lo que lo hace accesible para entornos con recursos limitados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo MoE (inferida del sufijo "E2B"; no confirmada en la informacion disponible) |
| Parametros totales | 4.647.450.147 (~4,65B) |
| Parametros activos | ~2B (inferido del sufijo "E2B"; no confirmado) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16; mmproj en Q8_0 y f16 |
| Idiomas soportados | Frances (fr), ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (version cuantizada); safetensors en el modelo base |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo base mas alla de las etiquetas de la model card, que indican "wikimind", "wikimind-4", "math", "reasoning", "sft" y "lora-merged". El sufijo "E2B" en el nombre sugiere una arquitectura de mezcla de expertos (MoE) con aproximadamente 2B de parametros activos sobre un total de ~5B, aunque este dato no esta confirmado explicitamente en la documentacion proporcionada. El modelo fue sometido a un ajuste supervisado (SFT) con fusion de LoRA, lo que indica un proceso de especializacion sobre un modelo base previo, presumiblemente orientado a matematicas y razonamiento.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF o DPO. La presencia de un suplemento multimodal (mmproj) en la version GGUF sugiere que el modelo base incorpora capacidades de vision, pero no se detalla como se integraron durante el entrenamiento. Tampoco se documentan innovaciones tecnicas especificas como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto conversacional en frances e ingles.
- Razonamiento matematico y resolucion de problemas, segun los tags "math" y "reasoning".
- Capacidades multimodales (vision) inferidas de la presencia de archivos mmproj en la version GGUF, aunque no se detalla su alcance.
- Ajuste fino supervisado (SFT) con fusion de LoRA, orientado a tareas de razonamiento.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no confirmado en la informacion disponible.
- Capacidades multilingues limitadas a frances e ingles segun la model card.
- Modo thinking: no disponible en la informacion proporcionada.

## Casos de uso

- Resolucion de problemas matematicos paso a paso: el modelo puede descomponer ejercicios de algebra, calculo o aritmetica en pasos intermedios, aprovechando su especializacion en razonamiento matematico y su ajuste SFT orientado a este dominio.
- Tutoria educativa en frances e ingles: puede explicar conceptos matematicos y guiar al estudiante en la resolucion de ejercicios, gracias a su capacidad conversacional y su soporte para ambos idiomas.
- Asistencia en entornos de investigacion con recursos limitados: al caber en GPUs de consumo en cuantizaciones Q4 (3,5 GB), permite ejecutar experimentos de razonamiento matematico en estaciones de trabajo sin GPU de datacenter.
- Generacion de explicaciones tecnicas bilingues: util para crear documentacion o material didactico en frances e ingles sobre temas cientificos y matematicos.
- Prototipado de asistentes conversacionales especializados: su formato GGUF permite integrarlo rapidamente en aplicaciones locales mediante llama.cpp u Ollama para pruebas de concepto.
- Analisis de documentos con contenido visual: si se carga el suplemento mmproj, el modelo podria procesar imagenes con contenido matematico (ecuaciones, graficos), aunque esta capacidad no esta documentada en detalle.
- Filtrado y clasificacion de contenido matematico: puede emplearse para etiquetar o validar problemas y soluciones en pipelines de datos educativos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia segun cuantizacion: Q2_K ~3,1 GB; Q3_K_S ~3,2 GB; Q4_K_M ~3,5 GB; Q5_K_M ~3,7 GB; Q6_K ~3,9 GB; Q8_0 ~5,1 GB; f16 ~9,4 GB. Añadir ~0,7-1,1 GB si se carga el suplemento mmproj para vision.
- GPU recomendadas: RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070, RTX 4090 para cuantizaciones altas; A100 o H100 no son necesarias dado el tamano del modelo.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU con 6 GB o mas de VRAM para cuantizaciones Q4, y en GPUs de 4 GB con Q2_K/Q3_K.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, text-generation-webui y cualquier runtime compatible con GGUF. Para el modelo base en safetensors, vLLM o TGI si se confirma compatibilidad.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| WikiMind-4-5B-E2B-Math (este) | ~4,65B totales, ~2B activos (inferido) | no disponible | Apache 2.0 | GGUF, safetensors | Especializado en matematicas, fr/en |
| Qwen2.5-Math-7B | ~7B | 4K-32K (segun variante) | Apache 2.0 | safetensors, GGUF | Referencia en razonamiento matematico |
| DeepSeek-Math-7B | ~7B | 4K | DeepSeek License | safetensors | Especializado en matematicas |
| Llama-3.2-3B | ~3B | 128K | Llama 3.2 Community License | safetensors, GGUF | Proposito general, no especializado |

La comparativa es orientativa: no se dispone de datos de rendimiento del modelo en benchmarks, por lo que no es posible establecer una comparacion cuantitativa con las alternativas.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la informacion disponible; al entrenarse presumiblemente con datos de Wikipedia y matematicas, puede heredar sesgos de dichas fuentes.
- Riesgo de alucinacion: presente como en cualquier modelo de lenguaje; en tareas matematicas puede generar pasos intermedios plausibles pero incorrectos.
- Limitaciones de contexto o idioma: solo se declaran frances e ingles; el espanol no esta soportado oficialmente. La longitud de contexto no esta documentada.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificacion y redistribucion con atribucion; no se identifican restricciones adicionales.
- Caveats para produccion: la version GGUF es una cuantizacion estatica sin imatrix (quants ponderados no disponibles), lo que puede degradar la calidad en cuantizaciones bajas (Q2_K, Q3_K_S). La arquitectura MoE inferida no esta confirmada oficialmente. El modelo tiene 0 descargas y 0 likes en el momento de la ficha, lo que indica ausencia de validacion comunitaria. No se dispone de informacion sobre el proceso de entrenamiento ni de evaluaciones independientes.

## Enlaces

- Repositorio Hugging Face (GGUF): https://huggingface.co/mradermacher/WikiMind-4-5B-E2B-Math-GGUF
- Modelo base: https://huggingface.co/Tom09S/WikiMind-4-5B-E2B-Math
- Pagina de descargas del cuantizador: https://hf.tst.eu/model#WikiMind-4-5B-E2B-Math-GGUF
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafico comparativo de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
- Empresa del cuantizador: https://www.nethype.de/
