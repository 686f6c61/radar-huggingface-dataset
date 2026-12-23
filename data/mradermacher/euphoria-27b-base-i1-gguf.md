# mradermacher/Euphoria-27B-Base-i1-GGUF

## Resumen

Euphoria-27B-Base-i1-GGUF es la coleccion de cuantizaciones GGUF con metodo imatrix (etiquetadas i1) del modelo ProjectEuphoria/Euphoria-27B-Base, un modelo de lenguaje de aproximadamente 26.896 millones de parametros orientado a escritura creativa y entrenado mediante continued pretraining sobre el corpus ProjectEuphoria/Euphoria-Writing-Corpus-70M. La publica mradermacher, un conocido cuantizador de la comunidad que distribuye versiones de bajo peso de modelos abiertos para su uso en llama.cpp y entornos similares.

El interes practico de este repositorio es que permite ejecutar un modelo base de ~27B en hardware de consumo mediante cuantizaciones que van desde 7,8 GB (i1-IQ1_S) hasta 22,2 GB (i1-Q6_K), empleando pesos de importancia (imatrix) para reducir la perdida de calidad en los niveles mas agresivos. El modelo base esta especializado en generacion de texto creativo en ingles, no es un modelo instruct ni de chat, y no dispone de informacion publica sobre arquitectura interna, contexto o licencia en los metadatos disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo transformer de tipo base, detalles no publicados) |
| Parametros totales | 26.895.998.464 (~26,9B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF con imatrix (i1): IQ1_S, IQ1_M, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, Q2_K_S, Q2_K, IQ3_XXS, Q3_K_S, IQ3_XS, IQ3_S, IQ3_M, Q3_K_M, Q3_K_L, IQ4_XS, Q4_0, Q4_K_S, Q4_K_M, Q4_1, Q5_K_S, Q5_K_M, Q6_K; versiones estaticas en repositorio separado |
| Idiomas soportados | en (ingles) |
| Licencia | no disponible |
| Formato de pesos | GGUF (cuantizado); el modelo base en safetensors no se distribuye en este repositorio |
| Tamano del repositorio | 306,6 GB (incluye todos los ficheros de cuantizacion) |
| Modelo base | ProjectEuphoria/Euphoria-27B-Base |
| Dataset de entrenamiento | ProjectEuphoria/Euphoria-Writing-Corpus-70M |

## Arquitectura y entrenamiento

No se ha publicado informacion detallada sobre la arquitectura interna del modelo base en la informacion disponible. Los metadatos indican que se trata de un modelo de aproximadamente 26,9B de parametros con pesos completos de 26.895.998.464 parametros, etiquetado como base model y con las etiquetas creative-writing y continued-pretraining. Esto sugiere que el modelo parte de un checkpoint previo y se somete a un continued pretraining sobre el corpus Euphoria-Writing-Corpus-70M, un dataset de 70 millones de elementos orientado a escritura creativa. No hay datos sobre numero total de tokens de entrenamiento, composicion del dataset, uso de RLHF o DPO, ni innovaciones tecnicas especificas.

La aportacion tecnica de este repositorio concreto es la cuantizacion con imatrix (importance matrix), un metodo que calcula la importancia de cada peso usando un corpus de calibracion y ajusta la cuantizacion para minimizar el error en las capas mas sensibles. El autor indica que las cuantizaciones IQ suelen ser preferibles a las no-IQ de tamano similar, y que i1-IQ3_S supera a las variantes Q3_K*. El repositorio incluye tambien un fichero imatrix (0,1 GB) para que otros usuarios puedan generar sus propias cuantizaciones.

## Capacidades

- Generacion de texto en ingles, con especializacion declarada en escritura creativa (ficcion, prosa, narrativa).
- Modelo base sin ajuste instruct: no esta optimizado para seguir instrucciones ni para mantener conversaciones de chat; requiere prompts de continuacion o few-shot.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- Capacidades multilingues limitadas al ingles segun los metadatos (language: en).
- La model card menciona que el modelo base es un "vision model" y que los ficheros mmproj, si existen, estarian en el repositorio estatico; no se confirma que este repositorio i1 incluya componentes de vision.
- No se documenta modo thinking ni capacidades de audio.

## Casos de uso

- Generacion de ficcion y narrativa: el modelo esta entrenado con continued pretraining sobre un corpus de escritura creativa, por lo que es adecuado para continuar textos, generar relatos o explorar estilos literarios en ingles mediante prompts de continuacion.
- Prototipado de asistentes de escritura: al ser un modelo base, puede usarse como motor de generacion en herramientas de autocompletado creativo o sugerencia de frases, integrándolo via llama.cpp en aplicaciones de escritorio.
- Experimentacion en investigacion sobre modelos base: su tamano (~27B) y la disponibilidad de cuantizaciones desde 7,8 GB permiten estudiar el efecto de la cuantizacion en la calidad de generacion creativa en entornos academicos con GPU de gama media.
- Evaluacion de tecnicas de cuantizacion: el repositorio incluye un fichero imatrix y multiples niveles (IQ1 a Q6_K), lo que lo convierte en un banco de pruebas para comparar perplejidad y calidad entre cuantizaciones.
- Despliegue local en estaciones de trabajo: con cuantizaciones Q4_K_M (16,9 GB) o Q5_K_M (19,5 GB) puede ejecutarse en GPUs consumer de 24 GB (RTX 3090/4090) para generar texto creativo sin conexion.
- Generacion de datos sinteticos de escritura: puede emplearse para producir corpus de texto creativo en ingles que sirvan como datos de entrenamiento o aumentacion para modelos mas pequenos.
- Fine-tuning posterior: al ser un modelo base, es un punto de partida para ajustes especificos de dominio (por ejemplo, estilos literarios concretos) partiendo de los pesos originales en safetensors del modelo base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (solo pesos, sin overhead de contexto): aproximadamente 7,8 GB con i1-IQ1_S, 10,5 GB con i1-IQ2_M, 12,8 GB con i1-IQ3_S, 15,7 GB con i1-Q4_K_S, 16,9 GB con i1-Q4_K_M, 19,5 GB con i1-Q5_K_M y 22,2 GB con i1-Q6_K. Hay que anadir el espacio del contexto KV cache, que depende de la longitud de contexto no documentada.
- GPU recomendadas: para cuantizaciones Q4_K_M o superiores, RTX 3090/4090 (24 GB) o A6000; para Q6_K, GPU de 24 GB con margen ajustado o A100/H100 de 40-80 GB. Para cuantizaciones IQ2/IQ3, GPUs de 12-16 GB como RTX 4070 Ti o RTX 4080.
- Cabe en GPU consumer: si, en RTX 3090/4090 con cuantizaciones hasta Q5_K_M; en GPUs de 12-16 GB con cuantizaciones IQ2/IQ3; en GPUs de 8 GB solo con IQ1_S/IQ1_M, con calidad muy degradada.
- Opciones de despliegue: llama.cpp (formato nativo GGUF), Ollama, LM Studio, text-generation-webui y servidores compatibles con GGUF; los endpoints compatibles estan indicados en los tags (endpoints_compatible). No se recomienda vLLM ni TGI para GGUF cuantizado.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones detalladas de modelos comparables en la informacion proporcionada. Como referencia estructural, se puede comparar con otros modelos base de ~27B cuantizados en GGUF por el mismo autor, pero no hay datos de rendimiento que permitan una comparacion rigurosa.

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Euphoria-27B-Base-i1-GGUF | ~26,9B | no disponible | no disponible | GGUF (i1 imatrix) | Especializado en escritura creativa, solo ingles |
| Modelos base comparables de ~27B | no disponible | no disponible | no disponible | no disponible | No disponible en la informacion |

## Limitaciones y advertencias

- Es un modelo base, no instruct: no sigue instrucciones de forma fiable ni mantiene conversaciones; requiere prompts de continuacion o few-shot.
- Solo soporta ingles segun los metadatos; el rendimiento en castellano no esta garantizado.
- Licencia no disponible: no se puede confirmar si permite uso comercial; hay que consultar el repositorio del modelo base antes de desplegarlo en produccion.
- Sesgos conocidos: no documentados, pero al ser un modelo entrenado con un corpus de escritura creativa de 70M de elementos, puede reflejar sesgos de ese corpus.
- Riesgo de alucinacion: inherente a los modelos de lenguaje; al no estar ajustado para instrucciones, la probabilidad de divagacion en tareas factuales es alta.
- Las cuantizaciones IQ1 e IQ2 tienen calidad muy reducida (el propio autor las etiqueta como "for the desperate" o "very low quality"); para uso real se recomienda Q4_K_M o superior.
- La model card menciona que el modelo base es de vision, pero no se confirma que este repositorio incluya los ficheros mmproj necesarios; si se necesita vision, hay que acudir al repositorio estatico.
- Longitud de contexto no documentada: no se puede planificar el uso en tareas de contexto largo sin verificar el modelo base.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/Euphoria-27B-Base-i1-GGUF
- Modelo base: https://huggingface.co/ProjectEuphoria/Euphoria-27B-Base
- Repositorio de cuantizaciones estaticas: https://huggingface.co/mradermacher/Euphoria-27B-Base-GGUF
- Pagina de descargas del autor: https://hf.tst.eu/model#Euphoria-27B-Base-i1-GGUF
- Dataset de entrenamiento: ProjectEuphoria/Euphoria-Writing-Corpus-70M (referenciado en los metadatos)
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafica comparativa de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Preguntas frecuentes y solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
