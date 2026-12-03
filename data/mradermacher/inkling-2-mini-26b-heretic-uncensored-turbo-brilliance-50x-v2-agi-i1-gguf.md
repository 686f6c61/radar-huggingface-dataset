# mradermacher/Inkling-2-Mini-26B-Heretic-Uncensored-Turbo-Brilliance-50X-V2-AGI-i1-GGUF

## Resumen

Inkling-2-Mini-26B-Heretic-Uncensored-Turbo-Brilliance-50X-V2-AGI es un modelo de lenguaje de tipo mixture of experts (MoE) con 26.070.385.152 parametros totales, publicado por el usuario DavidAU en Hugging Face y cuantizado en formato GGUF por mradermacher. Se distribuye bajo licencia Apache 2.0 y esta disenado explicitamente como un modelo "uncensored" y "abliterated", es decir, con las capas de rechazo eliminadas mediante tecnicas de abliteration, orientado a usos creativos sin restricciones de contenido.

El modelo se presenta como una variante "Turbo-Brilliance" con un conjunto amplio de modos declarados en la model card: 27 modos de razonamiento, 27 modos de instruccion, 15 "AI Constructs", 5 "Super AI Constructs" y 21 "AGI Constructs", ademas de 9 modos de razonamiento "Xhigh". Estos modos se activan mediante prompts o system prompts especificos segun la documentacion del autor original, y estan pensados para tareas de escritura creativa, roleplay, generacion de ficcion, codigo y razonamiento.

La relevancia de esta ficha radica en que se trata de un modelo comunitario, sin benchmarks publicados en la informacion disponible, con un repositorio de 311,6 GB que incluye mas de veinte variantes de cuantizacion GGUF con tecnicas imatrix (NEO Imatrix) para reducir la perdida de calidad en compresiones agresivas. Es un modelo pensado para despliegue local en hardware de consumo mediante llama.cpp, no para entornos de produccion con garantias de calidad medidas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of experts (MoE), transformer |
| Parametros totales | 26.070.385.152 (26,07 B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | i1-IQ1_S, i1-IQ1_M, i1-IQ2_XXS, i1-IQ2_XS, i1-IQ2_S, i1-IQ2_M, i1-Q2_K, i1-Q2_K_S, i1-IQ3_XXS, i1-IQ3_XS, i1-IQ3_S, i1-Q3_K_S, i1-IQ3_M, i1-Q3_K_M y superiores (Q4, Q5, Q6, Q8 segun repositorio) |
| Idiomas soportados | en, zh |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (cuantizaciones i1/imatrix); modelo base en bfloat16 |
| Tamano del repositorio | 311,6 GB |
| Modelo base | DavidAU/Inkling-2-Mini-26B-Heretic-Uncensored-Turbo-Brilliance-50X-V2-AGI |
| Cuantizador | mradermacher (imatrix NEO) |
| Vision | si (modelo declarado como vision; mmproj en repositorio estatico) |

## Arquitectura y entrenamiento

La informacion disponible indica que se trata de un modelo de arquitectura mixture of experts (MoE) derivado del modelo base de DavidAU, del cual no se detallan en la model card ni el numero de expertos, ni el numero de parametros activos por token, ni la composicion del dataset de entrenamiento. El modelo base se presenta en bfloat16 y ha sido sometido a un proceso de abliteration (eliminacion de direcciones de rechazo en el espacio de activaciones) que da lugar a la variante "Heretic-Uncensored". No se especifican en la informacion proporcionada detalles sobre RLHF, DPO ni el numero de tokens de entrenamiento.

La innovacion tecnica documentada se limita al esquema de cuantizacion: mradermacher aplica cuantizaciones imatrix (denominadas NEO Imatrix) que emplean una matriz de importancia calculada sobre un corpus de calibracion para preservar los pesos mas relevantes en compresiones de 1 a 3 bits. El modelo base incorpora ademas un sistema declarado de "modos" (reasoning modes, instruct modes, constructs) que se activan mediante instrucciones en el prompt, aunque la informacion disponible no detalla el mecanismo interno de activacion.

## Capacidades

- Generacion de texto general y conversacion multi-turno.
- Razonamiento explicito mediante modos "thinking" y 9 modos "Xhigh reasoning" declarados.
- Generacion de codigo y asistencia a programacion (modo "Coder AI Construct").
- Escritura creativa: ficcion, relato, poesia y todos los generos literarios declarados.
- Roleplay y personificacion sin restricciones de contenido (variante uncensored/abliterated).
- Capacidades de vision (modelo declarado como vision; requiere mmproj del repositorio estatico).
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades de agente multi-paso: declaradas mediante "Agent AI Construct", sin detalles tecnicos.
- Multilinguee limitado a ingles y chino (en, zh).
- Modos especializados declarados: Brainstorm AI, Brainstorm Business AI, Universal Teacher AI, Agent AI, Coder AI.

## Casos de uso

- Escritura creativa y ficcion: el modelo esta optimizado para generacion literaria en todos los generos y roleplay, por lo que encaja en pipelines de generacion de relatos, guiones o dialogos donde se requiere estilo y coherencia narrativa sin restricciones de tematica.
- Roleplay y personajes conversacionales: la variante abliterated permite mantener personajes con personalidad consistente en conversaciones largas, util en prototipos de videojuegos o experiencias interactivas.
- Asistencia a programacion en local: el "Coder AI Construct" y los modos de razonamiento permiten usar el modelo como asistente de codigo en un entorno de desarrollo local con llama.cpp, sin depender de APIs externas.
- Prototipado de agentes: el "Agent AI Construct" declarado permite experimentar con flujos multi-paso y planificacion, aunque sin garantias de fiabilidad medidas por benchmarks.
- Generacion de contenido multimodal basica: al ser un modelo de vision, puede emplearse para describir imagenes o responder preguntas sobre ellas en local, siempre que se descargue el mmproj del repositorio estatico.
- Investigacion sobre abliteration y seguridad: util como objeto de estudio para analizar como la eliminacion de direcciones de rechazo afecta al comportamiento del modelo y a su tasa de respuestas daninas.
- Despliegue en hardware de consumo: las cuantizaciones i1-IQ1_S (8,7 GB) e i1-IQ2_M (10,8 GB) permiten ejecutar el modelo en GPUs de 12-16 GB de VRAM, habilitando experimentacion local a bajo coste.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: aproximadamente 9-11 GB para cuantizaciones IQ1/IQ2, 12-14 GB para IQ3/Q3, y en torno a 16-20 GB para Q4/Q5. La cuantizacion Q6 y Q8 requieren 22-30 GB.
- GPU recomendadas: RTX 4090 (24 GB) para Q4/Q5 con contexto moderado; RTX 3090 (24 GB) equivalente; A100 40/80 GB o H100 para precision alta o contextos largos.
- Cabe en GPU de consumo: si, en tarjetas de 12 GB o mas con cuantizaciones IQ1/IQ2; en 16 GB con IQ3; en 24 GB con Q4/Q5.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, text-generation-webui y cualquier runtime compatible con GGUF. Para el modelo base en bfloat16 se requiere transformers con aceleracion GPU.
- Latencia y throughput: no disponibles en la informacion proporcionada; dependen del hardware y de la cuantizacion elegida.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Inkling-2-Mini-26B (este) | 26,07 B (MoE) | no disponible | Apache 2.0 | GGUF, bfloat16 | Uncensored, vision, modos multiples |
| Modelo base DavidAU/Inkling-2-Mini-26B | 26,07 B (MoE) | no disponible | Apache 2.0 | bfloat16 | Mismo modelo sin cuantizar |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | No se dispone de datos de benchmarks ni de modelos directamente comparables en la informacion |

## Limitaciones y advertencias

- Ausencia total de benchmarks publicados: no hay datos de MMLU, HumanEval, GSM8K ni de evaluaciones de calidad, por lo que no es posible verificar las capacidades declaradas.
- Modelo "uncensored" y "abliterated": ha sido modificado para eliminar los mecanismos de rechazo, lo que implica un riesgo elevado de generar contenido danino, ilegal o inapropiado sin advertencia.
- Riesgo de alucinacion: sin evaluaciones publicadas ni datos de entrenamiento, no puede acotarse la tasa de alucinacion; en modelos comunitarios suele ser alta.
- Idiomas limitados a ingles y chino: no hay soporte declarado de castellano, por lo que su uso en espanol producira resultados de calidad incierta.
- Contexto no documentado: se desconoce la longitud de contexto real, lo que impide planificar su uso en tareas de contexto largo.
- Parametros activos desconocidos: al ser MoE sin datos de expertos ni de activacion, no puede estimarse el coste real de inferencia por token.
- Repositorio de 311,6 GB: el modelo completo en bfloat16 y todas las cuantizaciones exigen un espacio de almacenamiento considerable y descargas largas.
- Licencia Apache 2.0 permite uso comercial, pero el contenido generado por un modelo abliterated puede vulnerar normativas de moderacion de contenido en plataformas y jurisdicciones concretas.
- Etiquetas de la model card (27 modos, 21 AGI Constructs, etc.) no estan respaldadas por documentacion tecnica ni evaluaciones; deben tratarse como afirmaciones de marketing del autor.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Inkling-2-Mini-26B-Heretic-Uncensored-Turbo-Brilliance-50X-V2-AGI-i1-GGUF
- Repositorio de cuantizaciones estaticas: https://huggingface.co/mradermacher/Inkling-2-Mini-26B-Heretic-Uncensored-Turbo-Brilliance-50X-V2-AGI-GGUF
- Modelo base: https://huggingface.co/DavidAU/Inkling-2-Mini-26B-Heretic-Uncensored-Turbo-Brilliance-50X-V2-AGI
- Pagina de resumen del cuantizador: https://hf.tst.eu/model#Inkling-2-Mini-26B-Heretic-Uncensored-Turbo-Brilliance-50X-V2-AGI-i1-GGUF
- Guia de uso de GGUF (referencia de TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
