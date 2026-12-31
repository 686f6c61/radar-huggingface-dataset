# alpha-coder-great/al-rasheed-ai

## Resumen

Al-Rasheed-AI es un ajuste (fine-tuning) orientado a conocimiento islamico publicado por el usuario alpha-coder-great a partir de `meta-llama/Llama-3.2-3B-Instruct`. Se distribuye como un unico archivo GGUF cuantizado en Q4_K_M (`al-rasheed-ai-Q4_K_M.gguf`, ~2,0 GB de repositorio) y esta pensado para ejecucion local en herramientas compatibles como llama.cpp, Ollama y LM Studio, sin depender de APIs externas.

El modelo se presenta como el componente de lenguaje de un proyecto mayor, "Al-Rasheed AI — The Complete Islamic Companion", que incluye una aplicacion web con conversaciones asistidas, recursos sobre el Coran y funciones de ayuda a la recitacion. La propuesta resuelve un caso de uso de nicho (aprendizaje y consulta islamica en local) sobre una arquitectura de 3.200 millones de parametros, con transcripcion de texto y soporte multilingue limitado segun la propia model card.

Su relevancia ahora es principalmente practica: demuestra un flujo completo de ajuste y cuantizacion de un modelo Llama 3.2 3B para un dominio concreto, distribuido en un formato que cabe en un portatil o un movil moderno. La model card, no obstante, es explicita al advertir de que el metadata GGUF no acredita el procedimiento de entrenamiento ni la calidad de las respuestas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo Llama (según metadata GGUF: 28 capas, dimension de embedding 3072, 24 cabezas de atencion, 8 cabezas key/value, feed-forward 8192, vocabulario 128256) |
| Parametros totales | ~3,2 mil millones (derivado de la arquitectura y del nombre de base Llama-3.2-3B-Instruct) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 131072 tokens segun metadata GGUF; contexto recomendado inicial 8192 tokens |
| Tipos de cuantizacion | Q4_K_M (unico archivo publicado) |
| Idiomas soportados | Ingles segun la model card (el tag de idiomas del repositorio no esta disponible) |
| Licencia | `llama3.2` (Llama 3.2 Community License; la model card indica tambien `license: other`) |
| Formato de pesos | GGUF (`al-rasheed-ai-Q4_K_M.gguf`) |

## Arquitectura y entrenamiento

La arquitectura corresponde a la de Llama 3.2 3B Instruct: transformer decoder-only con atencion de tipo grouped-query (24 cabezas de consulta por 8 cabezas key/value), 28 capas y dimension de embedding 3072. El vocabulario de 128256 tokens coincide con el tokenizer de la familia Llama 3. El modelo base declarado en el repositorio es `meta-llama/Llama-3.2-3B-Instruct`, que en su forma original incorpora ajuste supervisado y alineamiento con RLHF, aunque el repositorio no documenta si Al-Rasheed-AI conserva o modifica dichas etapas.

No se publican datos sobre el corpus de ajuste: ni numero de tokens, ni composicion del dataset, ni si se empleo SFT, DPO o RLHF, ni si se aplico una re-cuantizacion o un merge de adaptadores. La propia model card advierte que el metadata GGUF solo identifica la familia de arquitectura y no acredita el modelo base exacto, el conjunto de datos ni el procedimiento de fine-tuning. El contexto maximo registrado en el metadata es de 131072 tokens, pero la documentacion recomienda arrancar con 8192, lo que sugiere una ventana efectiva mucho menor tras el ajuste. Tampoco se documentan tecnicas especificas como decodificacion especulativa, atencion lineal o modos de razonamiento extendido.

## Capacidades

- Generacion de texto conversacional en ingles, orientada a preguntas y explicaciones sobre conceptos islamicos, el Coran y practicas religiosas.
- Respuesta a preguntas multi-turno dentro de una ventana de contexto configurable (recomendado 8192 tokens).
- Explicaciones en lenguaje accesible de terminos y referencias religiosas.
- Uso integrado en la aplicacion "Al-Rasheed AI" para conversaciones asistidas y apoyo al aprendizaje.
- Ejecucion completamente local en formato GGUF mediante llama.cpp, Ollama y LM Studio.
- Soporte de tool calling / function calling: no disponible (no documentado).
- Razonamiento agente y multi-paso: no disponible (no documentado).
- Capacidades multilingues: solo se declara ingles; no hay evidencia publicada de arabe ni de otros idiomas.
- Capacidades de vision, audio o thinking mode: no disponibles.

## Casos de uso

- **Aprendizaje islamico en local sin conexion**: el modelo, al estar en GGUF Q4_K_M y pesar ~2 GB, puede desplegarse en portatiles e incluso en dispositivos personales, permitiendo consultas sobre conceptos religiosos sin enviar conversaciones a servicios externos.
- **Asistente conversacional de la aplicacion Al-Rasheed AI**: la propia app del proyecto integra el modelo para mantener dialogos sobre practicas y terminos islamicos, con un contexto configurable de hasta 8192 tokens que da margen para hilos de preguntas encadenadas.
- **Apoyo educativo en escuelas o mezquitas con infraestructura limitada**: una GPU de consumo como una RTX 3060 o un Apple Silicon de 8 GB puede servir consultas a varios usuarios simultaneamente, razon por la cual el modelo cabe en entornos con presupuesto reducido.
- **Generacion de borradores de material divulgativo**: redactar resumenes introductorios o glosarios sobre conceptos islamicos que luego un docente o estudiante revisa; el modelo produce texto en ingles accesible, aunque todos los resultados deben verificarse con scholar acreditado.
- **Chatbot de refuerzo para una biblioteca religiosa digital**: combinado con una base de datos de textos coranicos y hadices, el modelo puede reformular y explicar pasajes recuperados en una conversacion, disminuyendo respuestas sin respaldo si se integra con orquestacion de contexto.
- **Desarrollo de prototipos de LLM de nicho**: sirve como referencia tecnica para equipos que quieran repetir el flujo "fine-tuning de Llama 3.2 3B + cuantizacion Q4_K_M + despliegue Ollama" en otros dominios verticales.
- **Evaluacion de recuperacion aumentada en dominio religioso**: al ser un modelo pequeno y local, es util como baseline para medir cuanto mejora un RAG sobre el Coran respecto a un modelo generalista de 3B.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no reporta MMLU, HumanEval, GSM8K ni metricas de dominio (evaluaciones de fidelidad doctrinal, exactitud de citas coranicas, etc.), ni cifras de latencia o throughput.

## Requisitos de hardware

- **VRAM estimada en inferencia**: el archivo Q4_K_M ocupa ~2,0 GB, por lo que la carga completa ocupa entre 2,5 y 3,5 GB de memoria teniendo en cuenta KV cache y overhead del runtime. Con contexto de 8192 tokens la huella tipica ronda los 3-4 GB.
- **GPU recomendadas**: cualquier GPU con 6-8 GB o mas de VRAM es suficiente; cabe holgadamente en RTX 3060 12 GB, RTX 4060 8 GB, RTX 4070, RTX 4090, A10G, L4, A100 y H100, aunque para un modelo de 3,2 B estas ultimas resultan sobredimensionadas.
- **Cabe en GPU de consumo**: si, en practicamente todas las GPU con 6 GB o mas (RTX 2060 6 GB, RTX 3050 8 GB, portatiles con GTX 1650 4 GB usando contexto reducido y offload parcial). Tambien corre en Apple Silicon con 8 GB de memoria unificada.
- **Opciones de despliegue**: llama.cpp, Ollama, LM Studio y cualquier runtime compatible con GGUF (kobold.cpp, text-generation-webui con backend GGUF). Para vLLM o TGI seria preferible disponer de pesos en safetensors SIN cuantizar, que no se publican en este repositorio.
- **Latencia y throughput estimados**: no disponibles en la documentacion. Como referencia de categoria para un modelo 3B en Q4_K_M, cabria esperar decenas de tokens por segundo en GPU de consumo y unos pocos en CPU moderna, pero no hay cifras oficiales del autor.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Orientacion | Licencia | Distribucion |
|---|---|---|---|---|---|
| Al-Rasheed-AI | 3,2 B | 131072 metadata / 8192 recomendado | Islamico | llama3.2 | GGUF Q4_K_M unicamente |
| Meta Llama-3.2-3B-Instruct (base) | 3,2 B | 131072 | Generalista, multilingue | llama3.2 | safetensors y GGUF oficiales |
| Qwen2.5-3B-Instruct | 3,1 B | 32768 (ampliable hasta 131072 con YaRN) | Generalista multilingue | Apache 2.0 | safetensors, GGUF ampliamente disponibles |
| Gemma 2 2B Instruct | 2,6 B | 8192 | Generalista | Gemma terms of use | safetensors y GGUF |
| Mistral-7B-Instruct-v0.3 | 7,2 B | 32768 | Generalista multilingue | Apache 2.0 | safetensors, GGUF |

Al-Rasheed-AI se distingue por el nicho doctrinal y por ofrecer solo una cuantizacion, mientras que las alternativas anteriores cuentan con ecosistemas mas amplios de cuantizaciones, documentacion y evaluaciones publicas.

## Limitaciones y advertencias

- **No es una autoridad religiosa**: la propia model card subraya que las respuestas pueden contener errores y no sustituyen la consulta a scholar cualificados. Cualquier uso educativo o pastoral deberia pasar por revision humana.
- **Riesgo de alucinacion en citas**: los modelos de 3,2 B ajustados en dominios especificos tienden a inventar referencias coranicas, numeros de sura o atribuciones de hadices. La ausencia de benchmarks de dominio agrava esta incertidumbre.
- **Documentacion tecnica insuficiente**: no se describe el dataset, el procedimiento de entrenamiento ni las evaluaciones realizadas; el metadata GGUF tampoco acredita el modelo base exacto, segun reconoce el propio autor.
- **Idioma**: solo se declara ingles pese a que el caso de uso islamico suele requerir arabe. El soporte en otros idiomas no esta verificado.
- **Contexto efectivo reducido**: aunque el metadata indica 131072 tokens, se recomienda 8192, lo que sugiere degradacion en ventanas largas.
- **Licencia**: hereda la Llama 3.2 Community License, con restricciones para empresas con mas de 700 millones de usuarios mensuales activos y obligaciones de atribucion ("Built with Llama"). Conviene revisar el texto completo antes de un uso comercial.
- **Unica cuantizacion publicada**: no hay safetensors ni variantes Q5/Q8, lo que limita el ajuste de calidad frente a latencia si el caso lo requiere.
- **Baja traccion del repositorio**: 2 likes y 1910 descargas en diciembre de 2026, con lo que el mantenimiento a largo plazo no esta garantizado.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/alpha-coder-great/al-rasheed-ai
- Aplicacion web del proyecto: https://mkaramrashid2012-code.github.io/Al-Rasheed-AI/
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
