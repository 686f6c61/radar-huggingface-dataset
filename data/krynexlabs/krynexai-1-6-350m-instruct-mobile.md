# KrynexLabs/KrynexAI-1.6-350M-Instruct-Mobile

## Resumen

KrynexAI 1.6-350M-Instruct-Mobile es un modelo de lenguaje causal compacto de aproximadamente 361,8 millones de parametros (etiquetado comercialmente como 350M) publicado por KrynexLabs. Se presenta como un ajuste fino orientado a instrucciones del modelo SmolLM2-360M-Instruct de HuggingFaceTB, y esta disenado explicitamente para inferencia en dispositivos locales ("on-device" / "edge-ai"), con distribucion en safetensors, ONNX, Transformers.js y GGUF.

El modelo resuelve el problema de disponer de un asistente conversacional ligero que pueda ejecutarse en hardware modesto (navegador, movil, CPU o GPU de consumo) sin depender de la nube. Su ventana de contexto y su arquitectura derivan del modelo base SmolLM2, un transformer decoder denso entrenado sobre 4 billones de tokens segun la model card, con un post-entrenamiento basado en SFT seguido de DPO sobre UltraFeedback.

Es relevante ahora porque la familia SmolLM2 se ha consolidado como referencia de SLM (small language models) para despliegue en el borde, y este modelo anade empaquetados alternativos (ONNX, transformers.js, GGUF) que facilitan su integracion en aplicaciones web y moviles. No obstante, conviene tratar con cautela las afirmaciones de la model card: el modelo declara soporte para ingles, frances y chino en los metadatos, mientras que la tabla de detalles tecnicos solo menciona ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder (causal LM denso) |
| Parametros totales | 361.821.120 (etiquetado como 350M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | GGUF: Q4_K_M, Q5_K_M, Q6_K, Q8_0, F16; ONNX; bfloat16 en safetensors |
| Idiomas soportados | en, fr, zh (segun metadatos); la model card solo declara ingles |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, ONNX, GGUF, Transformers.js |

## Arquitectura y entrenamiento

El modelo es un transformer decoder denso de tipo causal, heredado directamente de SmolLM2-360M-Instruct. Segun la model card, el preentrenamiento se realizo sobre 4 billones (4T) de tokens combinando FineWeb-Edu, DCLM y The Stack, junto con datasets filtrados propios que el autor afirma que publicara. El entrenamiento se ejecuto sobre 64 GPU H100 usando el framework nanotron, en precision bfloat16.

El post-entrenamiento sigue un esquema en dos fases: primero un ajuste supervisado (SFT) con datasets publicos y propios, y despues una fase de Direct Preference Optimization (DPO) usando UltraFeedback. La model card indica ademas que el modelo instruct se entreno con datasets de Argilla como Synth-APIGen-v0.1 para habilitar reescritura de texto, resumen y function calling. No se detalla en la informacion disponible ninguna innovacion arquitectonica adicional (atencion lineal, decodificacion especulativa, etc.) mas alla de las propias del modelo base.

## Capacidades

- Generacion de texto coherente en ingles y conversacion multi-turno basica.
- Seguimiento de instrucciones (instruction following) segun la model card.
- Conocimiento general y razonamiento multi-paso de alcance limitado por el tamano.
- Reescritura de texto y resumen.
- Function calling / tool calling, segun la model card, gracias a datasets tipo Synth-APIGen-v0.1.
- Capacidades multilingues declaradas en metadatos: ingles, frances y chino (no confirmadas en la tabla de detalles).
- Despliegue en el borde: soporte ONNX, Transformers.js y GGUF para ejecucion local.
- No se menciona soporte de vision, audio ni modo "thinking" explicito (etiquetas think) en la informacion disponible.

## Casos de uso

- Asistente conversacional embebido en navegador: mediante el empaquetado Transformers.js, el modelo puede ejecutarse del lado del cliente para autocompletado, respuestas FAQ o chat basico sin enviar datos a un servidor, lo que reduce latencia y mejora la privacidad.
- Autocompletado y reescritura en editores de texto: con 361M de parametros y cuantizacion Q4_K_M, cabe en memoria de un portatil y permite sugerencias de reescritura o resumen de parrafos en local.
- Clasificacion y extraccion ligera en pipelines de datos: el modelo puede usarse para etiquetado de texto, resumen de registros o generacion de respuestas cortas en procesos batch donde el coste por token importa.
- Prototipado de agentes con tool calling: dado su soporte declarado de function calling, sirve para validar flujos de agente en entornos de desarrollo antes de migrar a modelos mayores.
- Aplicaciones moviles offline: el formato GGUF y ONNX permite integrar el modelo en apps Android/iOS con llama.cpp u ONNX Runtime para asistencia basica sin conectividad.
- Educacion y demos de IA local: util para talleres y tutoriales donde se necesita un LLM pequeno que quepa en una GPU de consumo o incluso en CPU, mostrando el ciclo completo de inferencia local.
- Filtrado y moderacion de texto a baja escala: por su tamano, puede ejecutarse en cada peticion para tareas de criba previa antes de invocar un modelo mayor.

## Benchmarks y rendimiento

Resultados publicados en la model card (evaluacion zero-shot con lighteval salvo indicacion):

| Metrica | Modelo base | Modelo instruct |
|---|---|---|
| HellaSwag | 54,5 | 52,1 |
| ARC (media) | 53,0 | 43,7 |
| PIQA | 71,7 | 70,8 |
| MMLU (cloze) | 35,8 | 32,8 |
| CommonsenseQA | 38,0 | no disponible |
| TriviaQA | 16,9 | no disponible |
| Winogrande | 52,5 | no disponible |
| OpenBookQA | 37,4 | no disponible |
| GSM8K (5-shot) | 3,2 | 7,43 |
| IFEval (media) | no disponible | 41,0 |
| MT-Bench | no disponible | 3,66 |
| BBH (3-shot) | no disponible | 27,3 |

No se han publicado comparaciones directas con otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: en bfloat16, aproximadamente 0,7 GB solo de pesos (361,8M x 2 bytes), mas overhead de activaciones y cache KV; en Q4_K_M, en torno a 0,25-0,3 GB de pesos.
- GPU recomendadas: cualquier GPU moderna con al menos 2 GB de VRAM; el modelo esta pensado para hardware modesto. Funciona en RTX 3060/4060 y superiores, y en GPUs integradas con suficiente memoria compartida.
- Cabe en GPU de consumo: si, practicamente en cualquier GPU de consumo actual e incluso en CPU para inferencia interactiva con cuantizacion.
- Opciones de despliegue: llama.cpp y Ollama (via GGUF), ONNX Runtime, Transformers.js, vLLM y TGI (soporte generico de transformers), ademas de PyTorch nativo.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; por tamano, es esperable una generacion de decenas de tokens por segundo en CPU moderna y muy superior en GPU, pero no hay cifras oficiales.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| KrynexAI 1.6-350M-Instruct-Mobile | 361,8M | no disponible | Apache 2.0 | Hugging Face (safetensors, ONNX, GGUF, Transformers.js) |
| SmolLM2-360M-Instruct (modelo base) | 362M aprox. | no disponible en esta ficha | Apache 2.0 | Hugging Face |
| Qwen2.5-0.5B-Instruct | 494M aprox. | no disponible en esta ficha | Apache 2.0 | Hugging Face |
| TinyLlama-1.1B-Chat | 1,1B | no disponible en esta ficha | Apache 2.0 | Hugging Face |

Los datos de contexto de los modelos comparables no se han verificado en la informacion disponible; se indican como referencia de categoria y no como cifras confirmadas en esta ficha.

## Limitaciones y advertencias

- Tamano muy reducido: con 361M de parametros, la capacidad de razonamiento, conocimiento factual y matematicas es limitada (GSM8K 5-shot de 3,2 en base y 7,43 en instruct; MMLU cloze de 32,8 en instruct).
- Riesgo elevado de alucinacion en preguntas factuales; TriviaQA de 16,9 en el modelo base sugiere conocimiento mundial escaso.
- Inconsistencia en la declaracion de idiomas: los metadatos indican en, fr, zh, pero la tabla de detalles solo declara ingles; no hay evaluacion multilingue publicada.
- La model card contiene afirmaciones de entrenamiento (4T tokens, 64 H100) heredadas del modelo base SmolLM2; no se documenta el volumen real de tokens usado en el ajuste fino de KrynexAI.
- Ausencia de datos sobre longitud de contexto efectiva, lo que impide garantizar conversaciones largas o documentos extensos.
- Aunque la licencia es Apache 2.0 y permite uso comercial, el modelo se distribuye sin garantias y con documentacion tecnica incompleta (sin ficha de datos, sin evaluacion de sesgos).
- No se han publicado analisis de sesgos ni de seguridad; en produccion conviene anadir filtros y validacion humana.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validacion por parte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/KrynexLabs/KrynexAI-1.6-350M-Instruct-Mobile
- Modelo base: https://huggingface.co/HuggingFaceTB/SmolLM2-360M-Instruct
- Dataset UltraFeedback (DPO): no disponible en la informacion proporcionada
- Dataset Synth-APIGen-v0.1 (Argilla): no disponible en la informacion proporcionada
- Framework nanotron: no disponible en la informacion proporcionada
- Paper o blog oficial del modelo: no disponible en la informacion proporcionada
