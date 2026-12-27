# jejeso/krynexai-1.6-350m-mirror

## Resumen

KrynexAI 1.6 es un modelo de lenguaje causal compacto de 361,8 millones de parametros (etiquetado comercialmente como 350M) desarrollado por jejeso sobre la base de HuggingFaceTB/SmolLM2-360M-Instruct. Se distribuye como un mirror en Hugging Face con el identificador `jejeso/krynexai-1.6-350m-mirror` y esta pensado para generacion de texto conversacional en entornos de bajos recursos, incluidos dispositivos edge y ejecucion en navegador mediante transformers.js.

El modelo emplea una arquitectura transformer decoder en precision bfloat16 y fue entrenado sobre 4 billones (4T) de tokens segun la model card, con un post-entrenamiento basado en SFT y DPO sobre UltraFeedback. Su propuesta de valor es ofrecer instrucciones, reescritura, resumen y function calling en un paquete de menos de 1 GB en bfloat16, lo que lo hace viable en GPUs consumer, CPU y moviles.

Es relevante ahora porque demuestra el patron de modelos pequenos "on-device" con licencia Apache 2.0, formatos multiplataforma (safetensors, ONNX, GGUF) y soporte para tool calling, un nicho donde la mayoria de los SLM no ofrecen funciones de agente. No obstante, el autor declara solo ingles en la model card, mientras que los metadatos del Hub listan en, fr y zh, lo que introduce una discrepancia importante.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder (causal LM) |
| Parametros totales | 361.821.120 (etiquetado como 350M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | bfloat16 (nativo), cuantizaciones GGUF y ONNX (tipos concretos no disponibles) |
| Idiomas soportados | Metadatos del Hub: en, fr, zh. Model card: solo ingles |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, ONNX, GGUF, transformers.js |
| Modelo base | HuggingFaceTB/SmolLM2-360M-Instruct |
| Preentrenamiento | 4T tokens (FineWeb-Edu, DCLM, The Stack y datasets propios) |
| Post-entrenamiento | SFT + DPO (UltraFeedback) |
| Hardware de entrenamiento | 64 x H100 |
| Framework de entrenamiento | nanotron |
| Tamano del repo | 5,8 GB |

## Arquitectura y entrenamiento

KrynexAI 1.6 es un transformer causal de 24 capas aproximadamente (dato no explicitado en la model card; inferido por ascendencia SmolLM2-360M) con atencion estandar y sin mecanismos de sparse attention o linear attention documentados. El modelo base del que deriva, SmolLM2-360M-Instruct, emplea Grouped Query Attention y una ventana de contexto de 2048 tokens, pero la model card de este mirror no confirma esa cifra, por lo que se reporta como no disponible.

El entrenamiento se realizo sobre 4T tokens combinando FineWeb-Edu, DCLM, The Stack y datasets filtrados propios que el autor declara que publicara proximamente. El post-entrenamiento incluye SFT sobre datasets publicos y propios, seguido de DPO con UltraFeedback. Para function calling se emplearon datasets de Argilla como Synth-APIGen-v0.1. La infraestructura fue de 64 GPUs H100 con el framework nanotron. No se documentan innovaciones tecnicas adicionales como decodificacion especulativa, RLHF mas alla de DPO o tecnicas de compresion.

## Capacidades

- Generacion de texto conversacional multi-turno con plantilla de chat aplicable mediante `tokenizer.apply_chat_template`.
- Seguimiento de instrucciones (ifeval reportado en 41,0 en promedio).
- Conocimiento general y razonamiento de varios pasos, con resultados modestos en BBH (27,3).
- Reescritura y resumen de texto, soportados en la version instruct.
- Function calling y tool calling, apoyados en datasets Synth-APIGen-v0.1.
- Razonamiento matematico elemental limitado (GSM8K 5-shot: 7,43 en instruct; 3,2 en base).
- Ejecucion on-device y en navegador mediante transformers.js y ONNX.
- Capacidades multilingues: anunciadas en metadatos (en, fr, zh), pero la model card solo garantiza ingles.
- No se documentan capacidades de vision, audio, modo thinking extendido ni agentes autonomos de largo horizonte.

## Casos de uso

- Asistente local en movil o navegador: con 361M de parametros en bfloat16 (menos de 1 GB), el modelo puede ejecutarse via transformers.js en una web o aplicacion Electron para tareas de chat basico sin enviar datos a la nube, util en escenarios de privacidad.
- Autocompletado y generacion de texto en editores: el modelo puede integrarse como plugin de un editor de texto para sugerencias cortas, con latencia baja en GPU consumer o CPU Apple Silicon.
- Extraccion de campos estructurados con function calling: usando su soporte de tool calling (Synth-APIGen-v0.1), se puede pedir al modelo que devuelva JSON con campos clave de un texto corto en pipelines de ingestion.
- Clasificacion y enrutado de tickets: reescritura y generacion corta permiten convertir mensajes de usuario en resumenes o categorias fijas, con coste de inferencia minimo.
- Prototipado rapido de agentes con LangChain o smolagents: por su tamano y soporte de tool calling, sirve para validar flujos de agente en local antes de cambiar a un modelo mayor.
- Educacion y demos interactivas: ejecutable en hardware de aula o Raspberry Pi para explicar conceptos de LLM, tokenizacion y cuantizacion con inferencia real sin coste de API.
- Filtrado y reescritura en lotes sobre corpus en ingles: util para normalizar o resumir textos cortos en pipelines ETL, donde el throughput importa mas que la calidad maxima.

## Benchmarks y rendimiento

Resultados reportados en la model card (evaluaciones zero-shot con lighteval salvo indicacion):

| Metrica | KrynexAI 1.6 (base) | KrynexAI 1.6 (instruct) |
|---|---:|---:|
| HellaSwag | 54,5 | 52,1 |
| ARC (Average) | 53,0 | 43,7 |
| PIQA | 71,7 | 70,8 |
| MMLU (cloze) | 35,8 | 32,8 |
| CommonsenseQA | 38,0 | no disponible |
| TriviaQA | 16,9 | no disponible |
| Winogrande | 52,5 | no disponible |
| OpenBookQA | 37,4 | no disponible |
| GSM8K (5-shot) | 3,2 | 7,43 |
| BBH (3-shot) | no disponible | 27,3 |
| IFEval (media) | no disponible | 41,0 |
| MT-Bench | no disponible | 3,66 |

No se han publicado resultados de benchmarks comparativos con otros modelos en la informacion disponible; solo se reportan valores absolutos del propio autor.

## Requisitos de hardware

- VRAM aproximada: ~0,7 GB en bfloat16; ~0,35-0,5 GB en cuantizacion GGUF Q4/Q5; ~0,3 GB en formato ONNX int8. Excelente para entornos con menos de 1 GB de memoria libre.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060 en adelante) es sobredimensionada; funciona tambien en GPUs integradas, Apple Silicon y CPU ARM.
- Cabe en GPU consumer: si, en practicamente todas, incluso en tarjetas con 2-4 GB de VRAM y en Raspberry Pi 5 con cuantizacion.
- Despliegue: vLLM (con modelo safetensors), llama.cpp/Ollama (GGUF), transformers.js (ONNX), TGI, ejecucion directa con `transformers` en CPU o GPU.
- Latencia y throughput: no disponibles de forma explicita en la informacion proporcionada; por el tamano, cabe esperar decenas de tokens por segundo en CPU moderna y centenares en GPU consumer, pero estos valores no estan documentados por el autor.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Idiomas | Disponibilidad |
|---|---:|---|---|---|---|
| KrynexAI 1.6 350M (jejeso) | 361,8M | No disponible | Apache 2.0 | en (mc); en/fr/zh (Hub) | HF, mirror |
| SmolLM2-360M-Instruct (HuggingFaceTB) | 361,8M | 2048 tokens | Apache 2.0 | en (principal) | HF oficial |
| Qwen2.5-0.5B-Instruct (Alibaba) | ~494M | 32K tokens | Apache 2.0 | multilingue amplio | HF oficial |
| TinyLlama-1.1B-Chat (TinyLlama) | 1,1B | 2048 tokens | Apache 2.0 | en | HF oficial |

KrynexAI 1.6 es, en la practica, un mirror reempaquetado de SmolLM2-360M-Instruct, con anadidos de formatos (GGUF, ONNX, transformers.js). Frente a Qwen2.5-0.5B-Instruct pierde contexto (32K frente a no disponible/2048) y cobertura multilingue. Frente a TinyLlama pierde capacidad bruta al ser tres veces menor, ganando velocidad y coste de inferencia. La licencia Apache 2.0 es comun a los cuatro, por lo que no hay diferenciacion legal.

## Limitaciones y advertencias

- Discrepancia de idiomas: los metadatos del Hub listan en, fr y zh, pero la model card solo declara ingles. No asumir capacidades multilingues sin evaluar.
- Contexto no documentado: si hereda el limite de SmolLM2 (2048 tokens), no sirve para conversaciones o documentos largos.
- Riesgo de alucinacion significativo: cualidades como TriviaQA (16,9) y MMLU (35,8) indican conocimiento factual limitado y poca fiabilidad en preguntas academicas o hechos concretos.
- Razonamiento y matematicas muy debiles: GSM8K 7,43 en instruct y BBH 27,3, inadecuado para tareas de razonamiento complejo.
- Precisión de instrucciones moderada: IFEval 41,0 y MT-Bench 3,66, por debajo de modelos de 1B o superior.
- Calidad de function calling no verificada con benchmarks en la informacion disponible; su soporte viene de los datasets de entrenamiento, no de una evaluacion reportada.
- Sesgos: no se documenta analisis de sesgos; al derivar de SmolLM2 y datasets web como FineWeb-Edu o DCLM, es probable la presencia de sesgos de genero, cultura y sesgo occidental en ingles.
- Licencia Apache 2.0 permite uso comercial, pero el usuario debe verificar la procedencia de los datasets propios no publicados.
- Repositorio con 0 descargas y 0 likes en el momento del analisis: no hay evidencia de uso comunitario ni validacion independiente del reempaquetado.
- Tamano del repo (5,8 GB) desproporcionado para 361M de parametros, probablemente por alojar multiples formatos; conviene revisar que se descarga antes de consumir.

## Enlaces

- Hugging Face: https://huggingface.co/jejeso/krynexai-1.6-350m-mirror
- Modelo base: https://huggingface.co/HuggingFaceTB/SmolLM2-360M-Instruct
- SmolLM2 (paper/repo de referencia): https://github.com/huggingface/smollm
- TRL (usado en el chat de la model card): https://github.com/huggingface/trl
- transformers.js: https://github.com/huggingface/transformers.js
- lighteval (framework de evaluacion citado): https://github.com/huggingface/lighteval
- Argilla (datasets de function calling): https://huggingface.co/argilla
- Synth-APIGen-v0.1: https://huggingface.co/datasets/Salesforce/xlam-function-calling-60k (referencia indirecta; dataset concreto no disponible en la informacion)
