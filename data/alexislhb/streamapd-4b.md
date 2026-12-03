# Alexislhb/StreamAPD-4B

## Resumen

StreamAPD-4B es un modelo de lenguaje y vision para video en streaming desarrollado por Alexislhb (Alexios-hub), obtenido por auto-destilacion a partir de Qwen/Qwen3.5-4B mediante el metodo StreamAPD (Self-Improving Offline Video LLMs for Online Interaction via Agentic Policy Distillation). Resuelve el problema de la interaccion proactiva en video en linea: decidir de forma autonoma cuando intervenir y que responder, en lugar de limitarse a responder a una pregunta formulada sobre un clip ya cerrado.

El modelo no introduce modificaciones arquitectonicas ni modulos de memoria externos ni anotaciones de un profesor mas potente. En su lugar, amplia el vocabulario del modelo base con dos tokens de decision especiales que se emiten en la misma pasada autorregresiva que la respuesta, de modo que la politica de intervencion y el contenido de la respuesta se generan conjuntamente.

Con 4.539.265.536 parametros y pesos en safetensors, es un modelo compacto que cabe en GPU de consumo con cuantizacion, y su relevancia actual radica en que demuestra que la destilacion de politica agente sobre un VLM offline pequeno puede mejorar de forma sustancial el rendimiento en benchmarks de video en streaming sin reentrenar la arquitectura.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (VLM) derivado de Qwen3.5-4B, sin modificaciones arquitectonicas; vocabulario ampliado con dos tokens de decision |
| Parametros totales | 4.539.265.536 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 65.536 tokens (segun la configuracion de ejemplo con `--max-model-len 65536`) |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; el ejemplo de despliegue usa bfloat16) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura es la del modelo base Qwen/Qwen3.5-4B, un transformer multimodal de tipo image-text-to-text, sin cambios estructurales. La unica modificacion es la extension del vocabulario con dos tokens especiales de decision: el token de silencio (ID 248077), que indica que el modelo debe permanecer callado y seguir observando los fotogramas entrantes, y el token de respuesta (ID 248078), que indica que debe responder de inmediato con el texto que sigue. Ambos se emiten en la misma pasada autorregresiva que la respuesta, por lo que la decision de intervenir y el contenido se generan de forma conjunta.

El entrenamiento se basa en StreamAPD (Self-Improving Offline Video LLMs for Online Interaction via Agentic Policy Distillation), un esquema de auto-destilacion de politica agente: el propio modelo offline se usa para generar trayectorias de interaccion que sirven de supervision para aprender la politica online, sin necesidad de un profesor externo mas fuerte ni de anotaciones adicionales. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO.

## Capacidades

- Generacion de texto y respuesta a preguntas sobre video en streaming, con decision explicita de cuando intervenir.
- Interaccion proactiva: emision del token de silencio para seguir observando o del token de respuesta para contestar de inmediato.
- Comprension de imagen y video (pipeline image-text-to-text, etiquetas video-llm y streaming-video).
- Razonamiento multi-turno sobre flujos de video continuos.
- Generacion conjunta de decision y respuesta en una sola pasada autorregresiva.
- Compatibilidad con endpoints (etiqueta endpoints_compatible) y despliegue con vLLM mediante API compatible con OpenAI.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Modo thinking, vision, audio: vision y video disponibles; modo thinking y audio no disponibles en la informacion.

## Casos de uso

- Asistencia en directo sobre retransmisiones: el modelo observa el flujo de video y usa el token de silencio para no interrumpir hasta que detecta un evento relevante, momento en el que emite el token de respuesta y contesta. Adecuado por su politica de intervencion entrenada especificamente para ello.
- Moderacion y alertas en videovigilancia: procesa fotogramas continuos y solo genera respuesta cuando se cumple una condicion, reduciendo el ruido de respuestas innecesarias gracias a la decision integrada de callar o responder.
- Soporte a personas con discapacidad visual: descripcion proactiva de escenas en tiempo real, interviniendo solo cuando hay un cambio significativo en el video.
- Analisis de reuniones y clases retransmitidas: seguimiento del video con contexto de hasta 65.536 tokens para responder preguntas sobre lo ocurrido sin necesidad de segmentar manualmente el clip.
- Robots y agentes embodied con camara: el modelo puede decidir cuando emitir una instruccion o aviso basandose en el flujo visual, integrándose en un bucle de control mediante la API de vLLM.
- Evaluacion de sistemas de video-LLM: sirve como referencia compacta para medir politicas de interaccion proactiva en benchmarks como StreamingBench Proactive, OVO-Bench o PhoStream.
- Atencion al cliente con video en vivo: en escenarios de soporte remoto por video, el modelo puede observar y responder solo cuando detecta una incidencia, manteniendo el silencio el resto del tiempo.

## Benchmarks y rendimiento

Resultados publicados en la tabla 1 del paper, comparando con el modelo base Qwen3.5-4B:

| Benchmark | Qwen3.5-4B | StreamAPD-4B | Ganancia |
|---|---|---|---|
| OVO-Bench | 59,17 | 63,41 | +4,25 |
| StreamingBench Real-Time | 81,80 | 86,64 | +4,84 |
| OVBench | 43,46 | 56,11 | +12,65 |
| ODVBench | 54,35 | 63,78 | +9,44 |
| StreamingBench Proactive | 33,60 | 43,20 | +9,60 |
| PhoStream | 32,28 | 48,91 | +16,63 |
| OmniMMI | 15,57 | 19,77 | +4,20 |
| ViSpeak-Bench (0-5) | 2,12 | 2,13 | +0,02 |
| SPOT-Bench | 4,53 | 11,12 | +6,59 |
| IPIBench | 14,39 | 29,60 | +15,21 |
| Overall | 38,15 | 46,52 | +8,37 |

Las mayores ganancias se observan en PhoStream (+16,63), IPIBench (+15,21) y OVBench (+12,65), lo que sugiere una mejora especialmente marcada en tareas de interaccion proactiva y en flujos de video en linea.

## Requisitos de hardware

- VRAM estimada para inferencia: en bfloat16, los 4.539 millones de parametros ocupan aproximadamente 9 GB solo en pesos, por lo que se recomienda al menos 16-24 GB de VRAM para margen de activaciones y cache KV. Con cuantizacion a 8 bits o 4 bits el modelo cabria en GPUs de 8-12 GB, aunque no se publican cuantizaciones oficiales.
- GPU recomendadas: A100, H100 o L40S para despliegue en produccion con contexto largo; RTX 4090 (24 GB) para bfloat16 con margen; RTX 3090/4080 para cuantizacion.
- Cabe en GPU de consumo: si, en RTX 4090 en bfloat16 y en GPUs de 8-12 GB con cuantizacion.
- Opciones de despliegue: vLLM (con el comando documentado por el autor, `--dtype bfloat16 --generation-config vllm --max-model-len 65536 --limit-mm-per-prompt '{"image":768,"video":0}' --chat-template-content-format openai`). No se documentan otras opciones como llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia |
|---|---|---|---|---|
| StreamAPD-4B | 4,54 B | 65.536 | VLM de video en streaming con decision proactiva | Apache-2.0 |
| Qwen3.5-4B (base) | ~4 B | no disponible | VLM image-text-to-text offline | Apache-2.0 |
| Otros video-LLM de tamano similar | no disponible | no disponible | no disponible | no disponible |

La comparacion directa mas relevante es con su modelo base Qwen3.5-4B, sobre el que mejora el rendimiento global en los nueve benchmarks de video en streaming de 38,15 a 46,52. No se dispone de datos de otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo con muy poca difusion: 30 descargas y 1 like en el momento de la consulta, por lo que la validacion externa es practicamente inexistente.
- No se publican datos sobre sesgos, composicion del dataset de entrenamiento ni evaluaciones de robustez o seguridad.
- Riesgo de alucinacion inherente a los VLM: las respuestas sobre contenido visual pueden ser incorrectas, especialmente en escenas ambiguas o con baja calidad de video.
- Idiomas soportados no documentados; el rendimiento fuera del ingles no esta garantizado.
- La politica de intervencion depende de los tokens especiales de decision (IDs 248077 y 248078); es imprescindible usar el tokenizer, processor y chat template incluidos, con `skip_special_tokens=False` y `return_token_ids=True` al parsear, o la funcionalidad proactiva se rompe.
- El ejemplo de despliegue limita las imagenes a 768 por prompt y desactiva el video (`"video":0`), lo que puede requerir ajuste para flujos de video reales.
- Licencia Apache-2.0 heredada del modelo base, permisiva para uso comercial, pero conviene revisar las condiciones del modelo base Qwen3.5-4B.
- No se documentan cuantizaciones oficiales ni soporte en frameworks distintos de transformers y vLLM.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Alexislhb/StreamAPD-4B
- Pagina del proyecto: https://alexios-hub.github.io/StreamAPD-Page/
- Coleccion StreamAPD: https://huggingface.co/collections/Alexislhb/streamapd-6b10000c3fd2eff571290328
- Codigo en GitHub: https://github.com/Alexios-hub/StreamAPD
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
