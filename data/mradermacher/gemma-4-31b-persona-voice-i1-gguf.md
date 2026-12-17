# mradermacher/Gemma-4-31b-Persona-Voice-i1-GGUF

## Resumen

Gemma-4-31b-Persona-Voice-i1-GGUF es la version cuantizada en formato GGUF del modelo ego-ai/Gemma-4-31B-Persona-Voice, realizada por el usuario mradermacher mediante cuantizacion con imatrix (metodo i1). El modelo base pertenece a la familia Gemma 4 de Google y esta especializado en conversacion de voz speech-to-speech para agentes telefonicos y asistentes en tiempo real, con rasgos de personalidad y estilo conversacional humano.

Con 30.697.345.596 parametros (aproximadamente 31B) y licencia Apache 2.0, el modelo esta pensado para integrarse en pipelines de agentes de voz como LiveKit. Esta version GGUF facilita el despliegue en entornos con llama.cpp, Ollama o servidores compatibles con endpoints, ofreciendo un abanico amplio de niveles de cuantizacion desde IQ1_S (7,3 GB) hasta Q6_K (25,3 GB) para adaptarse a distintos presupuestos de VRAM.

Es relevante ahora porque los agentes de voz conversacionales requieren modelos capaces de mantener turnos naturales con baja latencia, y esta cuantizacion permite ejecutar un modelo de 31B en hardware consumer de gama alta o en GPUs de servidor economicas, manteniendo la calidad del modelo original en los niveles Q4_K_M y superiores.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Gemma 4, multimodal con vision) |
| Parametros totales | 30.697.345.596 (~31B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ1_S, IQ1_M, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, Q2_K_S, Q2_K, IQ3_XXS, IQ3_XS, IQ3_S, Q3_K_S, IQ3_M, Q3_K_M, Q3_K_L, IQ4_XS, Q4_0, Q4_K_S, Q4_K_M, Q4_1, Q5_K_S, Q5_K_M, Q6_K (imatrix i1) |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (imatrix i1); el modelo base en safetensors |

## Arquitectura y entrenamiento

El modelo base es un transformer de la familia Gemma 4 con ~31B de parametros, orientado a tareas de voz speech-to-speech y conversacion telefonica. La model card indica que se trata de un modelo de vision (los ficheros mmproj, si existen, se encuentran en el repositorio estatico del cuantizador), lo que sugiere una arquitectura multimodal que combina procesamiento de texto, vision y audio/voz.

Esta version concreta es una cuantizacion GGUF generada por mradermacher usando pesos ponderados con imatrix (metodo i1, cuantizacion de tensores de salida activada). No se dispone en la informacion proporcionada de detalles sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. El modelo esta etiquetado para uso con transformers, vllm y endpoints compatibles, y esta disenado para integrarse en stacks de agentes de voz como LiveKit.

## Capacidades

- Generacion de texto conversacional en ingles con estilo humano y personalidad definida.
- Speech-to-speech: procesamiento de conversaciones de voz de extremo a extremo.
- Capacidades de vision (el modelo base es multimodal; los ficheros mmproj estan en el repositorio estatico).
- Orientado a agentes de voz y llamadas telefonicas (tags: voice-agent, phone-call, conversational, humanlike, livekit).
- Soporte de despliegue en vllm y endpoints compatibles con la API de transformers.
- Capacidades multilingues limitadas al ingles segun los metadatos del modelo.
- No se dispone de informacion sobre soporte explicito de tool calling, function calling o razonamiento multi-paso en la documentacion proporcionada.

## Casos de uso

- Atencion al cliente telefonica automatizada: el modelo esta disenado especificamente para conversaciones de voz speech-to-speech, lo que permite gestionar llamadas entrantes con respuestas naturales y personalidad consistente, integrándose en plataformas como LiveKit para el transporte de audio.
- Agentes de voz para reservas y citas: con su enfoque conversacional y estilo humano, puede gestionar dialogos multi-turno para confirmar horarios, recoger datos del usuario y cerrar la transaccion, manteniendo un tono natural que reduce la friccion del usuario.
- Asistentes virtuales en centros de llamadas: la cuantizacion Q4_K_M (18,8 GB) permite desplegar el modelo en GPUs como RTX 4090 o A6000, ofreciendo un asistente de voz de 31B con calidad cercana al modelo original a un coste de inferencia contenido.
- Pruebas de concepto de agentes conversacionales en local: las cuantizaciones IQ2/IQ3 (8,8-16,7 GB) permiten experimentar con el modelo en GPUs consumer de 12-24 GB, util para prototipar flujos de voz antes de escalar a produccion.
- Analisis de llamadas con componente visual: al ser un modelo de vision, puede combinarse con capturas o documentos durante una sesion de soporte para responder consultas que requieran interpretar imagenes (por ejemplo, identificar un producto o leer una factura).
- Integracion en pipelines de agentes con endpoints compatibles: al estar etiquetado como endpoints_compatible y soportar vllm, puede desplegarse detras de una API que orqueste el flujo de voz (STT -> LLM -> TTS) en arquitecturas de microservicios.
- Evaluacion comparativa de cuantizaciones: el repositorio ofrece 23 niveles de cuantizacion distintos, lo que permite a investigadores medir el impacto de la compresion en la calidad conversacional de un modelo de 31B especializado en voz.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia segun cuantizacion (aproximada, incluye overhead de contexto):
  - IQ1_S (7,3 GB): ~8-9 GB de VRAM.
  - IQ2_M (11,0 GB): ~12-13 GB de VRAM.
  - IQ3_S (13,9 GB): ~15-16 GB de VRAM.
  - Q4_K_M (18,8 GB): ~20-22 GB de VRAM.
  - Q5_K_M (21,9 GB): ~23-25 GB de VRAM.
  - Q6_K (25,3 GB): ~27-28 GB de VRAM.
- GPU recomendadas: A100 40GB/80GB, H100, L40S, RTX A6000 (48 GB) para cuantizaciones Q4_K_M y superiores; RTX 4090 (24 GB) para Q4_K_M o Q5_K_S con contexto moderado; RTX 3090 (24 GB) similar.
- Cabe en GPU consumer: si, en RTX 4090/3090 con cuantizaciones hasta Q5_K_S; en GPUs de 12-16 GB (RTX 4070 Ti, 4080) con cuantizaciones IQ2/IQ3.
- Opciones de despliegue: llama.cpp, Ollama, servidores compatibles con endpoints (vllm para el modelo base en safetensors), y cualquier runtime que soporte GGUF.
- Latencia y throughput estimados: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Gemma-4-31b-Persona-Voice-i1-GGUF | ~31B | no disponible | Apache 2.0 | GGUF (i1) | Cuantizacion imatrix de un modelo de voz speech-to-speech |
| ego-ai/Gemma-4-31B-Persona-Voice (base) | ~31B | no disponible | Apache 2.0 | safetensors | Modelo original sin cuantizar, requiere ~62 GB en fp16 |
| Gemma-4-31b-Persona-Voice-GGUF (estatico) | ~31B | no disponible | Apache 2.0 | GGUF estatico | Mismo modelo con cuantizaciones estaticas del mismo autor |

No se dispone de informacion sobre modelos comparables de otros autores en la documentacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la informacion proporcionada; al ser un modelo de la familia Gemma, es previsible que herede sesgos del corpus de entrenamiento original, pero no se detallan.
- Riesgo de alucinacion: no cuantificado en la informacion disponible; en tareas conversacionales de voz, las alucinaciones pueden ser especialmente problematicas porque el usuario no puede releer la respuesta.
- Limitaciones de contexto o idioma: el modelo esta etiquetado unicamente en ingles; no se garantiza un rendimiento adecuado en castellano u otros idiomas. La longitud de contexto no se especifica.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificacion y redistribucion con atribucion; no obstante, conviene revisar la licencia del modelo base (ego-ai/Gemma-4-31B-Persona-Voice) por si impone condiciones adicionales.
- Caveats para produccion: las cuantizaciones por debajo de Q4_K_M pueden degradar notablemente la calidad conversacional; el autor marca IQ1_S como "for the desperate" y Q2_K_S como "very low quality". Para agentes de voz en produccion se recomienda Q4_K_M o superior.
- El repositorio ocupa 334,8 GB en total; descargar todas las cuantizaciones no es necesario, pero conviene seleccionar solo el fichero deseado.
- Los ficheros mmproj para vision no estan en este repositorio, sino en el repositorio estatico del mismo autor; si se necesita la capacidad multimodal hay que descargarlos aparte.
- No se dispone de informacion sobre el comportamiento del modelo en llamadas reales, latencia de extremo a extremo ni tasas de error en tareas de voz.

## Enlaces

- Repositorio Hugging Face (cuantizacion i1): https://huggingface.co/mradermacher/Gemma-4-31b-Persona-Voice-i1-GGUF
- Repositorio de cuantizaciones estaticas: https://huggingface.co/mradermacher/Gemma-4-31b-Persona-Voice-GGUF
- Modelo base: https://huggingface.co/ego-ai/Gemma-4-31B-Persona-Voice
- Pagina de resumen del cuantizador: https://hf.tst.eu/model#Gemma-4-31b-Persona-Voice-i1-GGUF
- Guia de uso de GGUF (referencia TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafica comparativa de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
