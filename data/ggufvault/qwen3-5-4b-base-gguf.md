# ggufvault/Qwen3.5-4B-Base-GGUF

## Resumen

Qwen3.5-4B-Base-GGUF es una redistribucion cuantizada en formato GGUF del modelo multimodal Qwen/Qwen3.5-4B-Base, publicada por el usuario ggufvault. El modelo original, desarrollado por el equipo Qwen de Alibaba, es un modelo de 4.326 millones de parametros (aproximadamente 4,33B) con arquitectura Qwen3_5ForConditionalGeneration, disenado para tareas de imagen-texto-a-texto (image-text-to-text) y conversacion.

Esta version GGUF convierte los pesos originales mediante llama.cpp en cuantizaciones estaticas K-Quant (Q8_0, Q6_K, Q5_K_M y Q4_K_M), lo que permite ejecutar el modelo en hardware de consumo mediante Ollama, llama.cpp, LM Studio, Jan y Open WebUI, sin necesidad de GPU de datacenter. El repositorio incluye ficheros mmproj para el proyector multimodal, por lo que conserva la capacidad de vision del modelo base.

Su relevancia actual reside en que ofrece un modelo multimodal de ~4,3B con licencia Apache 2.0 y soporte de tool calling, ejecutable localmente en equipos modestos, lo que lo hace adecuado para prototipado, despliegue en el borde y flujos agenticos ligeros.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3_5ForConditionalGeneration (transformer multimodal con proyector de vision) |
| Parametros totales | 4.326.350.848 (~4,33B; la model card indica 4,66B) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M (estaticas K-Quant); variantes IQ en repositorio separado |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

El modelo base emplea la arquitectura Qwen3_5ForConditionalGeneration, un transformer multimodal que combina un modelo de lenguaje con un codificador de vision y un proyector (mmproj) que mapea representaciones visuales al espacio de embeddings del lenguaje. La plantilla de chat incluida en el GGUF muestra soporte para imagenes y video mediante tokens especiales de vision (`vision_start`, `image_pad`, `video_pad`, `vision_end`), lo que confirma que el modelo acepta entradas multimodales de imagen y video ademas de texto.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset del modelo base ni si se aplicaron tecnicas de RLHF o DPO. La unica informacion de entrenamiento disponible corresponde al corpus de calibracion usado por ggufvault para la cuantizacion: `bartowski_v6` (GGUFVault v6 Hybrid), compuesto por `Bartowski calibration_datav5.txt`, `teknium/OpenHermes-2.5`, `openai/gsm8k` e `iamtarun/python_code_instructions_18k_alpaca`, con el objetivo de cubrir chat multi-turno, tool calling, razonamiento matematico y codigo.

## Capacidades

- Generacion de texto conversacional y multimodal (image-text-to-text).
- Procesamiento de imagenes y video como entrada, mediante tokens especiales de vision.
- Soporte de tool calling / function calling con el formato `<tool_call>` documentado en la plantilla Jinja2.
- Plantilla de chat ChatML compatible con modo thinking (denominada "Thinking-Ready" en la model card).
- Capacidad de ejecucion local en llama.cpp, Ollama, LM Studio, Jan y Open WebUI.
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Asistente conversacional multimodal local: el modelo puede recibir imagenes junto con texto en un bucle de chat multi-turno, apto para prototipos de asistente personal sobre un equipo de sobremesa con GPU de consumo.
- Descripcion y analisis de imagenes en el borde: integrable en aplicaciones de escritorio mediante llama.cpp u Ollama para generar descripciones o respuestas sobre capturas de pantalla sin enviar datos a la nube.
- Automatizacion con tool calling: la plantilla ChatML documentada permite invocar funciones externas, util para agentes ligeros que consultan APIs o ejecutan acciones estructuradas.
- Generacion de codigo asistida y documentacion tecnica: el corpus de calibracion incluye codigo Python y CoT matematico, lo que lo hace util para tareas de programacion asistida en entornos locales.
- Laboratorio de investigacion en vision-lenguaje: modelo de 4B con licencia Apache 2.0 y pesos cuantizados, adecuado para experimentar con fine-tuning o evaluacion sin coste de licencia.
- Integracion en pipelines CI/CD para revision rapida de capturas o diagramas generados en builds, siempre que se acepte la latencia de un modelo de 4B en local.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible en la informacion proporcionada; para un modelo de ~4,3B en GGUF, la cuantizacion Q4_K_M suele ocupar del orden de 2,5-3 GB de pesos, Q5_K_M en torno a 3-3,5 GB y Q6_K alrededor de 3,5-4 GB, mas el espacio del proyector de vision y la cache KV. Estas cifras son estimaciones por tamano, no datos publicados.
- GPU recomendadas: no disponible en la informacion proporcionada.
- Compatibilidad con GPU de consumo: no confirmada en la informacion disponible.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan y Open WebUI, segun la model card; tambien compatible con transformers.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables ni datos de rendimiento para establecer una comparativa.

## Limitaciones y advertencias

- Es un modelo base cuantizado por un tercero (ggufvault) a partir de Qwen/Qwen3.5-4B-Base; la calidad final depende tanto del modelo base como del proceso de cuantizacion.
- No se proporcionan datos de sesgos, idiomas soportados ni evaluaciones de seguridad.
- Riesgo de alucinacion no cuantificado en la informacion disponible.
- La longitud de contexto no se indica en la informacion, por lo que deben consultarse los metadatos del GGUF antes de asumir un tamano concreto.
- La cuantizacion Q4_K_M puede introducir perdidas de calidad respecto a los pesos originales; para tareas sensibles conviene usar Q6_K o Q8_0.
- La licencia Apache 2.0 permite uso comercial, pero deben respetarse las condiciones del modelo base Qwen/Qwen3.5-4B-Base.
- La model card indica 4,66B de parametros mientras que los metadatos del Hub indican 4.326.350.848; conviene verificar el recuento real antes de planificar el despliegue.
- El repositorio tiene 0 likes y 2340 descargas, lo que sugiere una adopcion limitada y una validacion comunitaria escasa.

## Enlaces

- Hugging Face del modelo cuantizado: https://huggingface.co/ggufvault/Qwen3.5-4B-Base-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B-Base
- Repositorio de ggufvault: https://huggingface.co/ggufvault
- Variantes IQ (referenciadas en la model card): https://huggingface.co/ggufvault/Qwen3.5-4B-Base-i1-GGUF
- llama.cpp: https://github.com/ggml-org/llama.cpp
