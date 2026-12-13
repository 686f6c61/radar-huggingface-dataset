# mradermacher/EDITH-Indic-2B-GGUF

## Resumen

EDITH-Indic-2B-GGUF es la distribucion en formato GGUF del modelo EDITH-Indic-2B, un modelo de lenguaje de aproximadamente 1.880 millones de parametros desarrollado originalmente por el usuario prabindersinghh y cuantizado por mradermacher. El modelo esta especializado en function calling y en tareas de asistente de voz para idiomas indicos, concretamente hindi (devanagari), punyabi (gurmukhi) e ingles, incluyendo variantes code-mixed como el hinglish. Su proposito es habilitar asistentes conversacionales que ejecuten acciones estructuradas (tool calling) en dispositivos con recursos limitados.

La relevancia de esta ficha radica en que el modelo base ha sido adaptado mediante LoRA sobre un transformer de ~2B de parametros y posteriormente convertido a GGUF para su despliegue local con llama.cpp y ecosistemas compatibles (Ollama, LM Studio). El repositorio incluye tanto pesos de cuantizacion estatica (desde Q2_K hasta f16) como suplementos multimodales (mmproj), lo que sugiere capacidades de vision o audio que no se detallan en la model card.

La licencia Apache 2.0 permite uso comercial sin restricciones adicionales, lo que lo convierte en una opcion atractiva para integrar asistentes de voz multilingues en produccion sobre hardware de consumo. No obstante, la ausencia de benchmarks publicados y de documentacion tecnica detallada en la model card limita la evaluacion rigurosa de su rendimiento frente a alternativas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (detalles no disponibles; adaptado mediante LoRA) |
| Parametros totales | 1.881.825.088 (~1,88B) |
| Parametros activos | no disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | f16, Q8_0, Q6_K, Q5_K_M, Q5_K_S, Q4_K_M, Q4_K_S, IQ4_XS, Q3_K_L, Q3_K_M, Q3_K_S, Q2_K; mmproj en f16 y Q8_0 |
| Idiomas soportados | hindi (hi), punyabi (pa), ingles (en); incluye hinglish |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

El modelo base EDITH-Indic-2B es un transformer de aproximadamente 1,88 mil millones de parametros. Segun las etiquetas de la model card, se ha adaptado mediante LoRA (Low-Rank Adaptation) sobre un modelo preentrenado no especificado, con el objetivo de especializarlo en function calling y comportamiento de asistente de voz. El dataset de adaptacion es prabindersinghh/edith-indic-actions, orientado a acciones estructuradas en contextos indicos.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF o DPO. La presencia de archivos mmproj (multi-modal supplement) en el repositorio GGUF indica que el modelo base podria tener capacidades multimodales (probablemente vision o audio), aunque la model card no lo documenta explicitamente. Tampoco se detalla si se emplearon tecnicas como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto conversacional en hindi, punyabi e ingles, con soporte para code-mixing (hinglish).
- Function calling / tool calling: el modelo esta entrenado para emitir llamadas a funciones estructuradas, segun las etiquetas function-calling y el dataset edith-indic-actions.
- Asistente de voz: orientado a pipelines de voz (reconocimiento + LLM + sintesis), segun la etiqueta voice-assistant.
- Ejecucion on-device: optimizado para despliegue local en dispositivos con recursos limitados.
- Soporte multimodal potencial: los archivos mmproj sugieren entrada de imagen o audio, aunque no se documenta en la model card.
- Capacidades multilingues limitadas a los tres idiomas indicados; no se garantiza soporte para otros idiomas.
- No se documentan capacidades de razonamiento multi-paso, matematicas avanzadas ni generacion de codigo general.

## Casos de uso

- Asistente de voz para hindi y punyabi en dispositivos moviles: el modelo puede procesar transcripciones de voz y emitir llamadas a funciones (por ejemplo, crear recordatorios, enviar mensajes o consultar el tiempo) gracias a su entrenamiento en function calling y su tamano reducido (~1,4 GB en Q4_K_M) que permite ejecucion on-device.
- Automatizacion de tareas en aplicaciones de productividad: integrado en un pipeline de voz, el modelo traduce intenciones del usuario en llamadas estructuradas a APIs (calendario, correo, musica), adecuado por su soporte de tool calling y su licencia Apache 2.0 para uso comercial.
- Atencion al cliente en hinglish: el modelo puede gestionar conversaciones multi-turno en code-mixing hindi-ingles, comun en centros de contacto de India, y derivar a funciones de backend (consultar pedidos, escalar incidencias).
- Asistente domestico embebido: sobre una Raspberry Pi o dispositivo similar con llama.cpp, el modelo en Q4_K_S (~1,3 GB) puede ejecutar comandos de voz locales sin conexion, preservando la privacidad del usuario.
- Prototipado rapido de agentes conversacionales indicos: investigadores pueden usar las cuantizaciones GGUF con Ollama o LM Studio para iterar sobre disenos de prompts y esquemas de funciones sin necesidad de GPU dedicada.
- Educacion y accesibilidad: un asistente de voz en punyabi (gurmukhi) puede ayudar a usuarios con baja alfabetizacion digital a interactuar con servicios publicos mediante comandos hablados y llamadas a funciones estructuradas.
- Investigacion en adaptacion LoRA para idiomas de bajos recursos: el modelo sirve como caso de estudio de adaptacion eficiente (LoRA) sobre un transformer de ~2B para tareas de function calling en idiomas indicos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,1-1,3 GB para Q2_K/Q3_K_S, 1,3-1,4 GB para Q4_K_S/Q4_K_M, 1,5 GB para Q5_K_M, 1,7 GB para Q6_K y 2,1 GB para Q8_0. El f16 requiere ~3,9 GB.
- GPU recomendadas: cualquier GPU consumer con al menos 2-4 GB de VRAM libre (GTX 1650, RTX 3050, RTX 4060, etc.). Para mayor throughput, una RTX 4090 o A100 no son necesarias dado el tamano del modelo.
- Cabe en GPU consumer: si, practicamente en cualquier GPU moderna e incluso en CPU con llama.cpp.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, y cualquier runtime compatible con GGUF. El modelo base (safetensors) puede servirse con vLLM o TGI, aunque las cuantizaciones GGUF estan pensadas para llama.cpp.
- Latencia y throughput estimados: no disponibles. Dado el tamano (~1,9B), se espera una generacion fluida en GPU consumer y aceptable en CPU, pero no se aportan cifras oficiales.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| EDITH-Indic-2B-GGUF | ~1,88B | no disponible | hi, pa, en | Apache 2.0 | GGUF |
| Qwen2.5-1.5B-Instruct | ~1,5B | 32K (tipico) | multilingue (incluye hi) | Apache 2.0 | safetensors, GGUF |
| Gemma-2-2B-it | ~2,6B | 8K | multilingue | Gemma license | safetensors, GGUF |
| SmolLM2-1.7B-Instruct | ~1,7B | 8K | principalmente ingles | Apache 2.0 | safetensors, GGUF |

Nota: los datos de los modelos comparativos son orientativos y pueden variar; no se dispone de benchmarks del EDITH-Indic-2B para una comparacion cuantitativa. La principal ventaja del EDITH es su especializacion en function calling para hindi y punyabi, frente a modelos generalistas que no han sido adaptados especificamente a estas tareas.

## Limitaciones y advertencias

- Ausencia total de benchmarks publicados: no es posible evaluar su calidad frente a alternativas de forma objetiva.
- Documentacion tecnica muy escasa: se desconoce la longitud de contexto, la composicion del dataset de entrenamiento y el modelo base exacto sobre el que se aplico LoRA.
- Riesgo de alucinacion: como todo LLM de ~2B, puede generar llamadas a funciones inexistentes o argumentos incorrectos, especialmente en produccion.
- Cobertura linguistica limitada: solo hindi, punyabi e ingles; no se garantiza un comportamiento correcto en otros idiomas o variantes dialectales.
- Capacidades multimodales no documentadas: los archivos mmproj sugieren vision o audio, pero no hay guia de uso ni validacion.
- Sesgos desconocidos: al no documentarse la composicion del dataset, no se pueden evaluar sesgos de genero, casteo, religion u otros relevantes en el contexto indico.
- Licencia Apache 2.0: permite uso comercial, pero el usuario debe verificar que el modelo base y el dataset de adaptacion no impongan restricciones adicionales.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay evidencia de validacion por parte de la comunidad.
- Fecha de creacion futura (2026-12-13) en los metadatos: posible inconsistencia que conviene verificar antes de confiar en el modelo para produccion.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/EDITH-Indic-2B-GGUF
- Modelo base: https://huggingface.co/prabindersinghh/EDITH-Indic-2B
- Dataset de adaptacion: https://huggingface.co/datasets/prabindersinghh/edith-indic-actions
- Pagina de descargas del cuantizador: https://hf.tst.eu/model#EDITH-Indic-2B-GGUF
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
- Analisis de cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
