# ggufvault/OmniCoder-9B-GGUF

## Resumen

OmniCoder-9B-GGUF es la version cuantizada en formato GGUF del modelo Tesslate/OmniCoder-9B, un modelo multimodal de tipo imagen-texto-a-texto orientado a generacion de codigo y uso como agente. La cuantizacion la realiza el usuario ggufvault mediante llama.cpp, con el objetivo de facilitar el despliegue local en entornos como Ollama, LM Studio, Jan o llama.cpp sin necesidad de GPU de gran capacidad.

El modelo base deriva de Qwen/Qwen3.5-9B, con arquitectura Qwen3_5ForConditionalGeneration y aproximadamente 9.410 millones de parametros, lo que lo situa en la categoria de modelos densos de tamano medio. Se distribuye bajo licencia Apache 2.0, con soporte declarado unicamente para ingles, y con capacidades de vision mediante un fichero mmproj separado.

Su relevancia radica en que ofrece una alternativa cuantizada de un modelo de codigo y agentes con vision, lista para ejecutarse en hardware de consumo, con cuatro niveles de cuantizacion K-Quant (Q8_0, Q6_K, Q5_K_M y Q4_K_M) que permiten ajustar el equilibrio entre calidad y requisitos de memoria.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3_5ForConditionalGeneration (transformer multimodal) |
| Parametros totales | 9.41B (8.953.803.264 segun metadatos del Hub) |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | no disponible (el ejemplo de uso emplea -c 8192) |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M (K-Quant estatico) |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (con fichero mmproj-OmniCoder-9B-Q8_0.gguf para vision) |

## Arquitectura y entrenamiento

El modelo se basa en la arquitectura Qwen3.5 (Qwen3_5ForConditionalGeneration), un transformer multimodal que combina un codificador de vision con un modelo de lenguaje. Segun las etiquetas de la model card, el modelo base Tesslate/OmniCoder-9B ha sido sometido a un proceso de SFT (supervised fine-tuning) orientado a tareas de codigo y agentes. No se dispone de informacion detallada sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

La innovacion principal de este repositorio no reside en el entrenamiento, sino en la cuantizacion: se ofrecen cuatro variantes K-Quant generadas con llama.cpp, junto con un fichero mmproj cuantizado en Q8_0 que permite el procesamiento de imagenes en los runtimes compatibles. El formato de prompt es ChatML, con soporte explicito para tool calling mediante bloques de herramientas y llamadas a funciones.

## Capacidades

- Generacion de texto y codigo en ingles, con especializacion declarada en tareas de programacion (etiqueta "code").
- Razonamiento multimodal: procesamiento de imagenes y texto (pipeline image-text-to-text) mediante el fichero mmproj.
- Soporte de tool calling / function calling con formato ChatML y bloques de llamada a herramientas.
- Capacidad de uso como agente, con soporte para razonamiento multi-paso (etiqueta "agent").
- Conversacion multi-turno (etiqueta "conversational").
- Compatible con endpoints y runtimes de inferencia locales (llama.cpp, Ollama, LM Studio, Jan, Open WebUI, KoboldCpp).
- No se declara soporte de audio ni de otros idiomas distintos del ingles.

## Casos de uso

- Asistente de programacion local: el modelo puede integrarse en editores o entornos de desarrollo mediante llama-server con API compatible con OpenAI, ofreciendo autocompletado y generacion de codigo sin enviar datos a la nube.
- Agente de automatizacion con tool calling: gracias al soporte de function calling en formato ChatML, puede orquestar llamadas a herramientas externas en flujos de trabajo multi-paso, como consultas a APIs o ejecucion de comandos.
- Analisis de capturas de pantalla y diagramas: con el fichero mmproj, el modelo puede interpretar imagenes (por ejemplo, capturas de errores o diagramas de arquitectura) y generar explicaciones o codigo asociado.
- Revision de codigo en pipelines de CI/CD: puede desplegarse en un servidor llama-server para analizar diffs y sugerir correcciones en un entorno controlado.
- Prototipado rapido en estaciones de trabajo sin GPU dedicada: la variante Q4_K_M (6.63 GB) permite ejecutar el modelo en equipos con 8-9 GB de RAM o VRAM, facilitando pruebas locales.
- Chatbot tecnico de documentacion: con contexto configurable (el ejemplo usa 8192 tokens), puede responder preguntas sobre bases de codigo o documentacion interna en ingles.
- Generacion de codigo asistida en entornos aislados: al ser un modelo local con licencia Apache 2.0, es adecuado para entornos con requisitos de privacidad o air-gapped.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM minima estimada segun la model card: Q8_0 ~11.6 GB, Q6_K ~9.8 GB, Q5_K_M ~8.9 GB, Q4_K_M ~8.1 GB; el fichero mmproj requiere ~1.2 GB adicionales para vision.
- GPU recomendadas: no se especifican modelos concretos en la informacion disponible. Por tamano, cabria esperar ejecucion comoda en GPUs con 12-16 GB o mas (por ejemplo, RTX 3060 12 GB, RTX 4070 Ti, RTX 4090, A100, H100), aunque estos datos no estan confirmados en la model card.
- Cabe en GPU de consumo: si, al menos en las variantes Q5_K_M y Q4_K_M con GPUs de 8-12 GB, segun los requisitos de memoria indicados.
- Opciones de despliegue: llama.cpp (llama-cli, llama-server, llama serve), Ollama, LM Studio, Jan, KoboldCpp y Open WebUI. Se incluye configuracion de ejemplo para Ollama Modelfile y llama-swap.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| OmniCoder-9B-GGUF | 9.41B | no disponible | apache-2.0 | GGUF (Q8_0, Q6_K, Q5_K_M, Q4_K_M) | Multimodal, vision, tool calling |
| Tesslate/OmniCoder-9B | 9.41B | no disponible | apache-2.0 | safetensors (presumible) | Modelo base sin cuantizar |
| Qwen/Qwen3.5-9B | ~9B | no disponible | no disponible | no disponible | Linea upstream del modelo |

No se dispone de datos de rendimiento comparativo en la informacion proporcionada.

## Limitaciones y advertencias

- Solo soporta ingles de forma declarada; el rendimiento en castellano no esta verificado.
- La longitud de contexto no se especifica en la model card; los ejemplos usan 8192 tokens, pero no debe asumirse como limite maximo.
- Al ser una cuantizacion K-Quant, las variantes Q4_K_M y Q5_K_M pueden introducir perdidas de precision frente al modelo base en tareas de razonamiento complejo o codigo delicado.
- Riesgo de alucinacion inherente a los modelos de lenguaje; no se documentan evaluaciones especificas de fiabilidad.
- La licencia Apache 2.0 permite uso comercial, pero deben respetarse las condiciones de atribucion y las posibles restricciones del modelo upstream Qwen3.5-9B (no detalladas aqui).
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validacion comunitaria del rendimiento de estas cuantizaciones.
- La fecha de creacion indicada (2026-12-15) es posterior a la fecha actual, lo que puede indicar metadatos inconsistentes o un repositorio reciente; conviene verificar la integridad de los ficheros antes de su uso en produccion.
- Para vision es imprescindible cargar el fichero mmproj; sin el, el modelo funciona solo como texto.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ggufvault/OmniCoder-9B-GGUF
- Modelo base: https://huggingface.co/Tesslate/OmniCoder-9B
- Modelo upstream: https://huggingface.co/Qwen/Qwen3.5-9B
- Perfil del cuantizador: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
