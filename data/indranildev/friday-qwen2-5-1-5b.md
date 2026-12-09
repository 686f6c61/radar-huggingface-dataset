# indranildev/friday-qwen2.5-1.5b

## Resumen

friday-qwen2.5-1.5b es un ajuste fino (fine-tune) del modelo Qwen2.5-1.5B-Instruct de Alibaba Cloud, desarrollado por el usuario indranildev. Se trata de un asistente conversacional especializado exclusivamente en el dominio de Marvel, tanto en los cómics como en el Universo Cinematográfico de Marvel (MCU). El modelo adopta la personalidad de F.R.I.D.A.Y., la IA asistente de Tony Stark, y ha sido entrenado para responder con precisión sobre continuidad Marvel, distinguir entre cómics y MCU y rechazar educadamente peticiones fuera de ese dominio.

El ajuste se realizó mediante QLoRA de 4 bits sobre el modelo base, empleando una única GPU de portátil con 4 GB de VRAM (NVIDIA GTX 1650 Ti) y un presupuesto de entrenamiento de 1,88 GB de VRAM asignada. El resultado es una demostración de cómo adaptar un modelo fundacional abierto de 1.543.714.304 parámetros a un dominio vertical concreto con recursos muy limitados.

El modelo se distribuye bajo licencia Apache 2.0, con pesos en safetensors (FP16) y GGUF (Q8_0 y F16), e incluye un Modelfile listo para Ollama. Su relevancia radica en ser un ejemplo reproducible de especialización de dominio con hardware de consumo y de despliegue local sencillo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2ForCausalLM) |
| Parametros totales | 1.543.714.304 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada del modelo base Qwen2.5-1.5B-Instruct) |
| Tipos de cuantizacion | Q8_0 y F16 en GGUF; FP16 en safetensors; el entrenamiento uso QLoRA de 4 bits |
| Idiomas soportados | en (ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, GGUF (Q8_0, F16) |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only de la familia Qwen2, tomado del checkpoint Qwen2.5-1.5B-Instruct y ajustado mediante QLoRA de 4 bits. El entrenamiento se llevó a cabo en una sola GPU de portátil (NVIDIA GTX 1650 Ti, 4 GB de VRAM) con 1,88 GB de VRAM asignada, lo que demuestra que el ajuste de dominio es viable en hardware de consumo. El corpus de entrenamiento se describe como limpio y libre de fugas (leakage-free), aunque no se especifica el número de tokens ni la composición exacta del dataset.

La innovación principal no es arquitectónica sino metodológica: el autor documenta un proceso reproducible de especialización vertical sobre un modelo fundacional abierto, con un tokenizador BPE oficial de Qwen2.5 y una plantilla de chat ChatML (`<|im_start|>`) integrada en el Modelfile. No se mencionan técnicas como decodificación especulativa, atención lineal ni RLHF/DPO en la información disponible.

## Capacidades

- Generación de texto conversacional en inglés con personalidad de F.R.I.D.A.Y. (tono ingenioso y directo).
- Conocimiento especializado en Marvel Comics y MCU, con distinción explícita entre ambas continuidades.
- Capacidad de señalar cuándo un detalle de lanzamientos futuros es confirmado frente a especulación.
- Rechazo disciplinado de peticiones fuera del dominio Marvel (off-topic refusal).
- Recuerdo multi-turno (multi-turn recall) dentro de la conversación.
- Solicitud de aclaración ante entradas ambiguas o mal puntuadas.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: limitadas al inglés según la model card.
- Modo thinking, visión o audio: no disponibles.

## Casos de uso

- Asistente conversacional de dominio Marvel: el modelo gestiona diálogos multi-turno sobre cómics y MCU, manteniendo la continuidad y el tono del personaje, adecuado para comunidades de fans y chatbots temáticos.
- Atención al cliente de tiendas de merchandising Marvel: puede resolver dudas sobre personajes, películas y productos, y rechazar consultas ajenas al dominio sin salirse del personaje.
- Base para un bot de trivia o quiz: su disciplina de continuidad (cómic vs. MCU) permite generar preguntas y respuestas coherentes con cada línea argumental.
- Despliegue local en portátiles modestos: con el GGUF Q8_0 de 1,65 GB puede ejecutarse en Ollama sobre GPUs de 4-8 GB, ideal para demos y prototipos sin infraestructura cloud.
- Generación de contenido editorial temático: borradores de fichas de personajes, resúmenes de arcos argumentales o comparativas entre versiones, siempre con revisión humana por riesgo de alucinación.
- Ejemplo educativo de fine-tuning QLoRA: sirve como caso de estudio reproducible para enseñar especialización de dominio con presupuesto de VRAM mínimo.
- Integración en pipelines de transformers o TGI: al distribuirse en safetensors FP16, puede servirse con vLLM o TGI para aplicaciones con requisitos de latencia moderados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card incluye una sección titulada "Benchmarks (honest scorecard)", pero en la información proporcionada no se incluyen cifras concretas de MMLU, HumanEval, GSM8K ni comparativas numéricas.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,7-2 GB con GGUF Q8_0; unos 3,1-3,5 GB con FP16/safetensors.
- GPU recomendadas: NVIDIA GTX 1650 Ti (4 GB) o superior para Q8_0; RTX 3060/4060 (8 GB) o A100/H100 para FP16 con mayor throughput.
- Cabe en GPU de consumo: sí, en tarjetas con 4 GB o más usando Q8_0; el autor lo validó en una GTX 1650 Ti.
- Opciones de despliegue: Ollama (Modelfile incluido), llama.cpp (GGUF), transformers, vLLM y TGI (safetensors FP16).
- Latencia y throughput estimados: no disponible en la información proporcionada; el autor indica "smooth local speed" en portátiles de 4 GB sin cifras concretas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| friday-qwen2.5-1.5b | 1.543.714.304 | no disponible | Apache 2.0 | Hugging Face, Ollama | Fine-tune de dominio Marvel |
| Qwen/Qwen2.5-1.5B-Instruct | 1.500 millones (aprox.) | no disponible | Apache 2.0 | Hugging Face | Modelo base generalista, sin especialización |
| indranildev/friday-mini-66m | 66 millones | no disponible | no disponible | Hugging Face | Prototipo previo del mismo autor, menor capacidad |

No se dispone de datos de rendimiento comparativo entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la información disponible; al ser un fine-tune de Qwen2.5, puede heredar sesgos del modelo base.
- Riesgo de alucinación: alto en detalles de continuidad Marvel, fechas de lanzamiento y especulaciones; el modelo está entrenado para distinguir confirmado de especulativo, pero no garantiza exactitud.
- Limitaciones de idioma: solo inglés; no se garantiza un rendimiento adecuado en castellano u otros idiomas.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero debe conservarse la atribución correspondiente.
- Caveat de producción: requiere usar exactamente el System Prompt indicado en la model card para un comportamiento correcto; desviarse de él puede degradar la disciplina de dominio.
- Contexto: la longitud de contexto no se especifica en la información proporcionada; conviene verificar la del modelo base antes de usarlo con documentos largos.
- Madurez: modelo con 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de uso en producción ni validación externa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/indranildev/friday-qwen2.5-1.5b
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
- Modelo companion (friday-mini-66m): https://huggingface.co/indranildev/friday-mini-66m
- Repositorio GitHub del autor: https://github.com/IndranilBhattacharya/friday-mini
