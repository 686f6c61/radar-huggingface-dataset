# muslimanim/Qwen3.8-27B-Coder390-Uncensored-Tiiny-256K

## Resumen

Qwen3.8-27B-Coder390-Uncensored-Tiiny-256K es un paquete de modelo vision-lenguaje (VLM) de 27.000 millones de parametros en arquitectura densa, derivado de un fine-tuning de la familia Qwen 3.8/3.5 y empaquetado por el usuario muslimanim para su ejecucion nativa en Tiiny Pocket, un ordenador personal de IA con una NPU XH2 de 48 GB. El modelo parte de la variante `nerkyor/Qwen3.8-27B-Coder390-EfficientThink-...` con ajuste "uncensored" y entrenamiento SFT/SimPO/RLOO orientado a razonamiento eficiente sin bucles.

Su relevancia radica en que no es una publicacion de pesos genericos, sino un paquete autocontenido para un dispositivo concreto: incluye pesos compilados en formato propietario Tiiny Craft (`.hmm`), tokenizador y un runtime ARM64 (`image.tar.zst`, 413 MiB) que expone una API compatible con OpenAI para chat, vision, razonamiento y tool calling. El contexto declarado es de 262.144 tokens (256K) con cache KV HMFP8 repartida entre 16 capas de atencion completa y 48 capas de atencion lineal.

Conviene senalar que el repositorio no ofrece documentacion de entrenamiento, benchmarks publicos ni lista de idiomas; toda la informacion tecnica proviene de la model card y de las etiquetas del repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido: 16 capas de atencion completa + 48 capas de atencion lineal; componente de vision ViT de 8 bits |
| Parametros totales | 27B (modelo denso) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 262.144 tokens (256K) con cache KV HMFP8 |
| Tipos de cuantizacion | 4 bits SSFP para el LLM (14,07 GiB), 8 bits dinamica para el ViT (578 MB), embeddings en 2,37 GiB; pesos compilados en formato Tiiny Craft (`.hmm`) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors en el repo (18,7 GB) y paquete compilado Tiiny Craft para TiinyOS; runtime ARM64 en `image.tar.zst` |

## Arquitectura y entrenamiento

La arquitectura es un transformer hibrido de 27B parametros densos que combina atencion completa y atencion lineal, un diseno habitual para reducir el coste de la cache KV en contextos muy largos: 16 capas de atencion completa y 48 de atencion lineal permiten sostener 262.144 tokens con una cache KV cuantizada a HMFP8. El componente de vision es un ViT cuantizado a 8 bits (578 MB) que habilita la entrada de imagenes junto con texto.

Segun la model card, el modelo base es `nerkyor/Qwen3.8-27B-Coder390-EfficientThink-Opus5.5-GPT6Astra-Grok4.7-DSV4Pro-K3-SFT-RLOO-MTP-DFlash2`, descrito como una variante "uncensored" (Heretic) entrenada con SFT, SimPO y RLOO con un objetivo de "EfficientThink" anti-bucle. No se detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se aplico RLHF adicional. Tampoco se documenta el metodo de alineacion mas alla de esas siglas.

## Capacidades

- Generacion de texto y razonamiento en modo "thinking" (etiquetas think) con un objetivo declarado de razonamiento conciso y sin bucles de repeticion.
- Generacion y asistencia de codigo, con el modelo orientado explicitamente a tareas de programacion ("Coder390").
- Vision: entrada de imagen y texto (`image-text-to-text`) mediante el ViT de 8 bits.
- Tool calling y function calling con streaming y soporte multi-turno en formato XML de Qwen (`<tool_call>`), segun la model card.
- Uso en agentes: la model card menciona multi-turno con llamadas a herramientas como `write_file`.
- Contexto largo de 256K tokens para documentos extensos y sesiones de agente prolongadas.
- Multilingue: no disponible (no se especifica lista de idiomas).
- Modo "uncensored": el autor indica una reduccion de rechazos en el modelo base, sin detallar el metodo.

## Casos de uso

- Asistente de programacion local en Tiiny Pocket: el modelo se carga en la NPU XH2 y atiende peticiones de codigo mediante la API compatible con OpenAI, con 256K de contexto para manejar repositorios grandes o historiales de conversacion extensos sin truncar.
- Agentes de edicion de ficheros: gracias al soporte de `<tool_call>` en streaming y multi-turno, puede encadenar llamadas como `write_file` para modificar un proyecto en disco paso a paso.
- Analisis de documentos e imagenes en entorno privado: el componente ViT permite pasar capturas, diagramas o paginas escaneadas junto con el texto, todo ejecutado en local sin salida a la nube.
- Razonamiento con contexto largo para revision de codigo: con 262.144 tokens puede cargar varios ficheros y un historial de cambios para detectar incoherencias entre modulos.
- Automatizacion de tareas con API OpenAI-compatible: el runtime `tiiny-craft-runtime:v4` permite integrar el modelo en scripts y herramientas existentes que ya hablan el protocolo de OpenAI.
- Generacion de codigo en un flujo de trabajo personal sin restricciones de contenido: la variante "uncensored" esta pensada para usuarios que necesitan respuestas sin negativas en tareas tecnicas o de analisis de seguridad.
- Prototipado de asistentes de voz o multimodal: combinado con los modelos ASR y TTS que menciona la plataforma TiinyOS, puede servir de cerebro para un asistente local de bajo consumo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo aporta metricas de ejecucion en el dispositivo Tiiny Pocket 48G:

| Metrica | Valor |
|---|---|
| Throughput en streaming (codigo + razonamiento) | 5,77 tok/s |
| Bucles detectados en la prueba | 0 |
| Vision 8-bit ViT | 5 s |
| Uso de NPU | 52 % |

## Requisitos de hardware

- VRAM/NPU: el paquete esta disenado para una NPU XH2 de 48 GB. Los pesos ocupan 14,07 GiB (LLM 4 bits), 578 MB (ViT 8 bits) y 2,37 GiB (embeddings), mas la cache KV HMFP8 para 256K tokens.
- GPU recomendadas: no disponible. La model card no documenta ejecucion en GPU (A100, H100, RTX 4090) porque el paquete es especifico para TiinyOS.
- GPU de consumo: no disponible. Los pesos en safetensors del repo (18,7 GB) podrian en teoria cargarse en GPUs con 24 GB o mas en cuantizacion de 4 bits, pero no hay instrucciones ni verificacion por parte del autor.
- Opciones de despliegue: TiinyOS Local Import API (endpoints `/api/v1/models/import/local/inspect` y `/api/v1/models/import/local`) con el runtime incluido `image.tar.zst` (ARM64, `tiiny-craft-runtime:v4`). No se documenta vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 5,77 tok/s en streaming sobre Tiiny Pocket 48G; vision en aproximadamente 5 s. No hay datos para otras plataformas.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye comparativas con otros modelos, y el formato de pesos propietario (`.hmm`) impide una comparacion directa con pesos estandar. Como referencia estructural, el modelo comparte familia (Qwen 3.8/3.5, 27B densos, contexto 256K) con otros modelos de la serie Qwen, pero no se aportan datos de rendimiento de esos modelos en esta ficha.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles. La variante "uncensored" puede reducir los rechazos ante contenido sensible, lo que traslada al usuario la responsabilidad de filtrar salidas.
- Riesgo de alucinacion: no se han publicado evaluaciones de fidelidad; el modelo esta afinado para razonamiento conciso ("EfficientThink"), pero no hay datos que cuantifiquen la tasa de alucinacion.
- Limitaciones de contexto e idioma: el contexto declarado es de 262.144 tokens, pero no se documenta el rendimiento real en el limite de la ventana ni la lista de idiomas soportados.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo base y el fine-tuning de origen (`nerkyor/...`) pueden tener condiciones adicionales no reflejadas en esta ficha; conviene revisar la licencia del modelo base antes de produccion.
- Dependencia de plataforma: el paquete esta compilado para TiinyOS y NPU XH2; no hay garantia de funcionamiento en GPU estandar ni de que los pesos `.hmm` sean convertibles a GGUF o safetensors utilizables.
- Documentacion escasa: el repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin benchmarks publicos ni historial de entrenamiento detallado.
- Caveat de produccion: el throughput de 5,77 tok/s es bajo para cargas interactivas exigentes; el uso de NPU al 52 % sugiere margen, pero no hay datos de escalado.

## Enlaces

- Hugging Face: https://huggingface.co/muslimanim/Qwen3.8-27B-Coder390-Uncensored-Tiiny-256K
- Modelo base: https://huggingface.co/nerkyor/Qwen3.8-27B-Coder390-EfficientThink-Opus5.5-GPT6Astra-Grok4.7-DSV4Pro-K3-SFT-RLOO-MTP-DFlash2
- Plataforma Tiiny Pocket: https://tiiny.ai
- Documentacion para desarrolladores: https://dev.tiiny.ai
