# inclusionAI/Uni-Merge-Qwen3.5-0.8B-General-10in1

## Resumen

Uni-Merge-Qwen3.5-0.8B-General-10in1 es un modelo multimodal (image-text-to-text) de 0,8B de parametros desarrollado por inclusionAI, resultado de fusionar diez especialistas generales de codigo abierto (cinco LLM y cinco MLLM) mediante la tecnica CalibFlow. Partiendo del checkpoint base Qwen3.5-0.8B, el merge integra en un unico peso de 1,75 GB en bfloat16 capacidades de razonamiento, matematicas, codigo, OCR, grounding de interfaz grafica, decision visual y razonamiento espacial sin reentrenamiento ni coste adicional de inferencia.

El modelo resuelve un problema practico: entrenar o integrar diez especialistas por separado en el borde es inviable por memoria y mantenimiento. Uni-Merge demuestra que las mejoras de cada experto pueden absorbida de forma agregada (absorcion media del 89,31% en los benchmarks especializados) manteniendo la retencion del 123,87% en el conjunto Common-8. Los incrementos mas destacados frente al modelo base son GSM8K (0,00 a 46,10), MMLU (3,86 a 37,47), ARC-Challenge (43,43 a 72,27) y MMBench-EN (62,70 a 81,50).

Es relevante porque muestra una via de bajo coste para obtener modelos multimodales ligeros aptos para dispositivos de borde y despliegue en Hugging Face, con licencia Apache-2.0 y formatos safetensors y GGUF. La arquitectura subyacente es la del transformer multimodal Qwen3.5; el contexto o la cuantizacion exacta no estan detallados en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (Qwen3.5, image-text-to-text) |
| Parametros totales | 0,8B (aproximado, segun nombre del modelo) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF (cuantizacion con imatrix); otros formatos no disponibles |
| Idiomas soportados | Ingles, chino, multilingue |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors, GGUF |

## Arquitectura y entrenamiento

El modelo no fue entrenado desde cero: se construye mediante fusion de pesos (model merging) con el algoritmo CalibFlow, configurado con λ_gen = 1,0 y un proceso IRLS suave con tanh en dos pasadas. Los diez expertos participantes son todos fine-tunes de Qwen/Qwen3.5-0.8B, cinco de naturaleza LLM (instruccion y razonamiento, agente, tool use, codigo y matematicas) y cinco de naturaleza MLLM (vision general y OCR, grounding de GUI, OCR de documentos, decision visual estructurada y razonamiento visual). El checkpoint final ocupa 1,75 GB en bfloat16 y no introduce ningun coste adicional de inferencia respecto al modelo base.

La innovacion tecnica principal es el propio esquema de fusion calibrada: los autores reportan que el Qwen3.5-0.8B base entra en bucle sin cerrar las etiquetas think (especificamente la etiqueta de cierre) en los benchmarks de razonamiento, y que el merge restaura ese cierre en un 89,2% de los casos en GSM8K. El modelo incorpora tambien las capacidades multimodales de sus expertos, pasando a un pipeline image-text-to-text. No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si se empleo RLHF o DPO en los especialistas.

## Capacidades

- Generacion de texto y conversacion en ingles y chino, con soporte multilingue declarado.
- Razonamiento general y matematica: mejora notable en GSM8K, MMLU y MATH-500.
- Generacion y analisis de codigo, con evaluaciones en HumanEval+ y LiveCodeBench.
- Comprension de imagenes y texto (image-text-to-text) con soporte de MMMU y MMBench.
- OCR de documentos (OvisOCR3, olmOCR-Bench) y lectura de imagenes de alta resolucion (HR-Bench-4K).
- Grounding de interfaz grafica y razonamiento espacial (Holo-3.1, ScreenSpot-Pro, ZoomBench).
- Decision visual estructurada y razonamiento visual (Sage-Decision, OneJev).
- Uso de herramientas y function calling (experto BotPsy).
- Modo de razonamiento con etiquetas think, con cierre restaurado en el merge.
- Capacidades de agente y razonamiento multi-paso heredadas del experto Apodex.

## Casos de uso

- Atencion al cliente automatizada: puede gestionar conversaciones multi-turno con capacidades conversacionales y multilingues (ingles, chino) en despliegue ligero.
- Extraccion de texto de documentos: el experto OvisOCR3 permite digitalizar facturas, formularios y PDF escaneados sin necesidad de un OCR externo.
- Automatizacion de interfaz grafica: el grounding de Holo-3.1 permite localizar botones y elementos en capturas para agentes RPA.
- Generacion de codigo asistida en el borde: el experto Coder aporta autocompletado y QA tecnico en entornos con VRAM limitada.
- Razonamiento matematico y tutorizacion: las mejoras en GSM8K y MATH-500 permiten resolver problemas paso a paso con el modo de razonamiento.
- Analisis de imagenes en dispositivos moviles: el pipeline image-text-to-text y el tamano de 0,8B lo hacen apto para clasificacion y descripcion visual en el borde.
- Procesamiento de documentos visuales de alta resolucion: HR-Bench-4K indica capacidad para leer planos o tablas densas.
- Asistentes con llamadas a herramientas: el soporte de tool calling y agentes permite orquestar APIs en flujos automatizados.

## Benchmarks y rendimiento

| Benchmark | Base | Uni-Merge | Delta |
|---|---:|---:|---:|
| ARC-Challenge | 43,43 | 72,27 | +28,84 |
| MMBench-EN | 62,70 | 81,50 | +18,80 |
| MMMU | 22,33 | 38,67 | +16,34 |
| C-Eval | 42,35 | 50,74 | +8,39 |
| BBH | 31,26 | 38,96 | +7,70 |
| GSM8K | 0,00 | 46,10 | +46,10 |
| MMLU | 3,86 | 37,47 | +33,61 |
| Jev-Decisions | 35,00 | 60,00 | +25,00 |
| HR-Bench-4K | 60,88 | 64,50 | +3,62 |
| vstar | 70,68 | 72,25 | +1,57 |
| ZoomBench | 39,10 | 40,52 | +1,42 |
| GPQA-Diamond | 0,00 | 20,20 | +20,20 |
| MATH-500 | 0,00 | 12,00 | +12,00 |
| LiveCodeBench | 0,00 | 1,14 | +1,14 |

El modelo reporta tambien retencion del 123,87% en el conjunto Common-8 y absorcion media del 89,31% en los benchmarks especializados.

## Requisitos de hardware

- VRAM estimada para inferencia: alrededor de 1,75 GB en bfloat16 segun el tamano del checkpoint; en cuantizacion GGUF seria menor, aunque no se detallan tamanos concretos en la informacion disponible.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060 o superior) puede ejecutarlo por su tamano reducido; no se especifican modelos de datacenter A100 o H100.
- Cabe en GPU consumer: si, previsiblemente en todas las gamas actuales de 6 GB o mas.
- Opciones de despliegue: transformers, vLLM, llama.cpp, Ollama y TGI (soportado por los formatos safetensors y GGUF, aunque no se listan explicitamente).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Rendimiento clave | Disponibilidad |
|---|---|---|---|---|---|
| Uni-Merge-Qwen3.5-0.8B-General-10in1 | 0,8B | no disponible | Apache-2.0 | ARC 72,27; MMBench 81,50 | HF y GGUF |
| Qwen3.5-0.8B (base) | 0,8B | no disponible | Apache-2.0 | ARC 43,43; MMBench 62,70 | HF |
| Uni-Merge-Qwen3.5-2B-General-10in1 | 2B | no disponible | Apache-2.0 | no disponible | HF |
| Uni-Merge-Qwen3.5-4B-General-10in1 | 4B | no disponible | Apache-2.0 | no disponible | HF |

Los modelos de la misma familia (2B, 4B y 9B) permiten escalar si el borde no es una restriccion; los datos de esos modelos no estan detallados en la informacion disponible.

## Limitaciones y advertencias

- El modelo base Qwen3.5-0.8B presenta bucles en tareas de razonamiento (no cierra las etiquetas think); aunque el merge lo corrige en un 89,2% de los casos en GSM8K, persiste un 10,8% de fallos.
- Riesgo de alucinacion no cuantificado en la informacion disponible, pero inherente a un modelo de 0,8B.
- Rendimiento bajo en tareas de codigo y matematicas avanzadas: LiveCodeBench 1,14 y MATH-500 12,00, lo que limita su uso en esos dominios.
- El soporte de idiomas se limita a ingles, chino y multilingue sin cifras; no se detalla cobertura del castellano.
- No se indica si el despliegue multimodal completo funciona con cuantizacion GGUF; la cuantizacion podria degradar las capacidades de vision.
- Licencia Apache-2.0: permite uso comercial, pero debe respetarse las licencias de los modelos base y especialistas integrados.
- Al ser una fusion de diez especialistas, puede haber interferencia entre dominios; la absorcion media del 89,31% indica cierta perdida respecto a los expertos individuales.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/inclusionAI/Uni-Merge-Qwen3.5-0.8B-General-10in1
- Pagina del proyecto: https://www.inclusion-ai.org/Uni-merge/
- Repositorio GitHub: https://github.com/inclusionAI/Uni-merge
- Paper (arXiv:2612.38977): https://arxiv.org/abs/2612.38977
- PDF: https://arxiv.org/pdf/2612.38977
- Coleccion Uni-Merge: https://huggingface.co/collections/inclusionAI/uni-merge
- Modelo base Qwen3.5-0.8B: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Variante 9B: https://huggingface.co/inclusionAI/Uni-Merge-Qwen3.5-9B-General-10in1
- Variante 4B: https://huggingface.co/inclusionAI/Uni-Merge-Qwen3.5-4B-General-10in1
- Variante 2B: https://huggingface.co/inclusionAI/Uni-Merge-Qwen3.5-2B-General-10in1
- Variante Domain-Mix 16-in-1: https://huggingface.co/inclusionAI/Uni-Merge-Qwen3.5-0.8B-DomainMix-16in1
- Contacto: mailto:yanhong.sjtu@gmail.com
