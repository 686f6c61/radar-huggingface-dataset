# florianvoss/Gemma-4-E4B-it-GPTQ-Multimodal-a16w4

## Resumen

Gemma-4-E4B-it-GPTQ-Multimodal-a16w4 es una version cuantizada y compilada del modelo instructivo multimodal google/gemma-4-E4B-it, publicada por el usuario florianvoss y orientada especificamente al acelerador SiMa.ai Modalix. El modelo acepta texto, imagen y audio como entrada y produce texto como salida, lo que permite tareas como transcripcion de voz o preguntas sobre imagenes y grabaciones combinadas en un mismo prompt.

La cuantizacion aplica GPTQ INT4 con grupo de 256 a los pesos del modelo de lenguaje y INT8 por canal a los codificadores de vision y audio, con embeddings y cache KV tambien cuantizados. El paquete se distribuye en formato nativo de LLiMa (libreria llima) con artefactos compilados en los directorios devkit/ y elf_files/, y esta pensado para ejecutarse sobre hardware Modalix con un runtime Neat compatible con soporte de audio de Gemma 4.

Su relevancia radica en que demuestra como llevar un modelo multimodal de la familia Gemma 4 a un acelerador de borde mediante cuantizacion agresiva (INT4/INT8) manteniendo entradas de imagen y audio, con un contexto operativo de 4.096 tokens. No obstante, el modelo esta marcado como inference: false en la model card y no incluye resultados de benchmarks ni soporte documentado fuera del ecosistema LLiMa/Modalix.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base google/gemma-4-E4B-it; incluye modelo de lenguaje, codificador de vision y codificador de audio) |
| Parametros totales | no disponible (la nomenclatura E4B del modelo base sugiere aproximadamente 4.000 millones de parametros efectivos, dato no confirmado en la informacion disponible) |
| Parametros activos | no disponible |
| Longitud de contexto | 4.096 tokens (incluyendo entradas y texto generado) |
| Tipos de cuantizacion | GPTQ INT4 con group size 256 (pesos del LM), INT8 por canal (codificadores de vision y audio), embeddings y cache KV cuantizados; activaciones BF16 |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | formato nativo LLiMa con artefactos compilados (devkit/, elf_files/); no se distribuyen safetensors ni GGUF |

Otras especificaciones de compilacion: grupo de prefill de 128 tokens, resolucion de imagen compilada de 480 x 480 pixeles y duracion maxima de audio de 30 segundos por clip. Tamano del repositorio: 9,6 GB.

## Arquitectura y entrenamiento

No se dispone de informacion detallada sobre la arquitectura interna del modelo base google/gemma-4-E4B-it en la documentacion proporcionada. La model card indica que el modelo es instruction-tuned ("it") y que integra tres componentes: un modelo de lenguaje, un codificador de vision y un codificador de audio. El pipeline declarado es image-text-to-text, con capacidad de entrada de audio adicional.

El proceso de adaptacion realizado por el autor consiste en cuantizar el modelo base para el acelerador SiMa.ai Modalix: los pesos del modelo de lenguaje se convierten a GPTQ INT4 con grupo de 256 manteniendo activaciones en BF16, mientras que los codificadores de vision y audio usan pesos lineales INT8 por canal. Los embeddings y la cache KV tambien se cuantizan, y el modelo se compila con parametros fijos de prefill (grupo de 128 tokens), resolucion de imagen (480 x 480) y duracion de audio (30 segundos por clip). No se detallan datos de entrenamiento, numero de tokens, composicion del dataset ni tecnicas de alineacion como RLHF o DPO.

## Capacidades

- Generacion de texto a partir de entradas multimodales (texto, imagen y audio).
- Comprension de imagenes: respuesta a preguntas sobre imagenes con resolucion compilada de 480 x 480 pixeles.
- Comprension y transcripcion de audio: transcripcion de grabaciones de hasta 30 segundos por clip.
- Razonamiento conjunto sobre imagen y audio en un mismo prompt (por ejemplo, preguntar que dice una grabacion sobre una imagen).
- Conversacion multi-turno en sesion interactiva mediante LLiMa, con historial gestionable (comando clear history).
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible (idiomas no declarados en la model card).
- Modo de razonamiento extendido (thinking): no disponible en la informacion proporcionada.

## Casos de uso

- Transcripcion de voz en el borde: el modelo puede transcribir grabaciones de hasta 30 segundos por clip directamente en un dispositivo Modalix, lo que resulta adecuado para aplicaciones de dictado o notas de voz sin depender de la nube.
- Analisis de imagenes en dispositivos de borde: con resolucion compilada de 480 x 480, el modelo puede responder preguntas sobre fotografias en escenarios de inspeccion visual, accesibilidad o asistencia en campo donde no hay conectividad.
- Asistencia multimodal combinada: la capacidad de adjuntar imagen y audio en un mismo prompt permite casos como revisar una foto de una pizarra y una grabacion de la explicacion para generar un resumen conjunto.
- Documentacion de reuniones: combinando transcripcion de audio y contexto textual, el modelo puede resumir fragmentos de reuniones grabadas por turnos de 30 segundos.
- Prototipado de aplicaciones de voz sobre SiMa.ai Modalix: gracias a la integracion con LLiMa y el runtime Neat, sirve para validar pipelines de entrada de audio e imagen en hardware de bajo consumo antes de pasar a produccion.
- Evaluacion de cuantizacion multimodal: como referencia tecnica para investigadores interesados en el impacto de GPTQ INT4 con group size 256 en modelos con codificadores de vision y audio, aunque sin benchmarks publicados que cuantifiquen la perdida de calidad.
- Integracion en flujos industriales con requisitos de privacidad: al ejecutarse localmente en Modalix, permite procesar imagenes y audio sensibles sin enviarlos a servicios externos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas de MMLU, HumanEval, GSM8K ni de tareas multimodales, ni comparaciones con el modelo base sin cuantizar.

## Requisitos de hardware

- Hardware objetivo: dispositivo SiMa.ai Modalix con un build del runtime Neat que incluya soporte de audio de Gemma 4 en LLiMa.
- VRAM estimada para inferencia: no disponible. El repositorio ocupa 9,6 GB, pero no se especifica el consumo de memoria en ejecucion ni el reparto entre memoria del acelerador y del sistema.
- GPU recomendadas: no aplica; el paquete esta compilado para el acelerador Modalix y no se documenta ejecucion en GPU convencionales (A100, H100, RTX 4090 u otras).
- Compatibilidad con GPU de consumo: no disponible; el formato LLiMa con artefactos compilados (devkit/, elf_files/) no es compatible de forma documentada con llama.cpp, Ollama o vLLM.
- Opciones de despliegue: LLiMa sobre Modalix, mediante descarga con Hugging Face CLI al directorio /media/nvme/llima/models/ y ejecucion con el comando llima run. Se puede usar LLIMA_MODELS_PATH para directorios alternativos. Es necesario conservar la estructura del repositorio, incluidos devkit/ y elf_files/.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Gemma-4-E4B-it-GPTQ-Multimodal-a16w4 (este modelo) | no disponible (base E4B) | 4.096 tokens | texto, imagen, audio como entrada; texto como salida | apache-2.0 | solo para SiMa.ai Modalix via LLiMa |
| google/gemma-4-E4B-it (modelo base) | no disponible (base E4B) | no disponible | texto, imagen y audio como entrada | no disponible en la informacion proporcionada | Hugging Face, presumiblemente en formatos estandar |
| Otras alternativas multimodales de tamano similar | no disponible | no disponible | no disponible | no disponible | no disponible |

El unico comparable identificable a partir de la informacion proporcionada es el modelo base google/gemma-4-E4B-it, del que este paquete deriva mediante cuantizacion y compilacion. No se dispone de datos de rendimiento ni de especificaciones detalladas de terceros modelos para establecer una comparativa cuantitativa.

## Limitaciones y advertencias

- El modelo esta marcado como inference: false en la model card y solo se documenta su ejecucion en SiMa.ai Modalix con LLiMa; no es un paquete portable a otros entornos.
- Contexto limitado a 4.096 tokens en total (entradas y salida), lo que restringe conversaciones largas y prompts con muchas imagenes o audios.
- Audio limitado a 30 segundos por clip; grabaciones mas largas requieren segmentacion previa.
- Imagenes compiladas a 480 x 480 pixeles; resoluciones mayores pueden degradar la calidad o requerir preprocesado.
- No se han publicado benchmarks que cuantifiquen la perdida de precision derivada de GPTQ INT4 e INT8, por lo que el impacto de la cuantizacion en tareas multimodales es desconocido.
- Idiomas soportados no declarados; no hay garantia documentada de rendimiento multilingue.
- Riesgo de alucinacion y sesgos: no hay informacion especifica para esta variante cuantizada; deben asumirse los riesgos habituales de los modelos de lenguaje y de la cuantizacion agresiva.
- Licencia apache-2.0 en el paquete, pero la licencia y condiciones del modelo base google/gemma-4-E4B-it no se detallan en la informacion proporcionada; conviene verificar los terminos del modelo original antes de uso comercial.
- Repositorio sin descargas ni likes en el momento de la consulta y con fecha de creacion muy reciente; no hay evidencia de uso en produccion ni soporte de la comunidad.
- Dependencia de una version concreta del runtime Neat con soporte de audio de Gemma 4 en LLiMa; versiones distintas pueden no funcionar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/florianvoss/Gemma-4-E4B-it-GPTQ-Multimodal-a16w4
- Modelo base: https://huggingface.co/google/gemma-4-E4B-it
- Guia de inicio de SiMa.ai: https://developer.sima.ai/software/getting-started/
- GenAI con LLiMa: https://developer.sima.ai/software/genai-llima/
