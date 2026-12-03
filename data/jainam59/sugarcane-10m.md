# Jainam59/Sugarcane-10M

## Resumen

Sugarcane-10M es un modelo de lenguaje conversacional extremadamente pequeno (9,99 millones de parametros) desarrollado por Jainam59 y entrenado completamente desde cero, sin pesos preentrenados ni tokenizer heredado, en un unico MacBook con chip Apple M5 y 24 GB de memoria unificada. Su proposito no es competir en capacidades generales, sino demostrar que es posible construir un modelo de chat funcional con personalidad definida y un conjunto minimo de recursos, usando PyTorch sobre MPS con `torch.compile`.

El modelo se entrena en dos fases: un preentrenamiento de next-token prediction sobre TinyStories (unos 318 millones de tokens) y un ajuste fino conversacional de unas 39.000 conversaciones construidas a partir de plantillas de personalidad escritas a mano, preguntas reales de everyday-conversations y preguntas factuales, matematicas y de codigo respondidas deliberadamente con "I'm sorry, I don't know.". El resultado es un asistente que prioriza la honestidad y la cortesia sobre el conocimiento: rechaza por diseno la mayoria de preguntas factuales en lugar de alucinar.

Arquitectonicamente es un transformer decoder-only de 7 capas, dimension 320, 5 cabezas de atencion (dimension de cabeza 64), MLP SwiGLU de 864, RMSNorm, RoPE y embeddings atados, con una ventana de contexto de solo 256 tokens. Es relevante como referencia educativa y como caso de estudio de entrenamiento end-to-end reproducible en hardware de consumo, no como modelo de produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (7 capas, dim 320, 5 cabezas, head dim 64, SwiGLU 864, RMSNorm, RoPE, embeddings atados) |
| Parametros totales | 9.988.800 (9,99 M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 256 tokens |
| Tipos de cuantizacion | no disponible (pesos publicados en fp32; no se documentan variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (fp32); codigo y tokenizer en el repositorio (model.py, tokenizer.py, tokenizer.json, config.json) |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only clasico con normalizacion RMSNorm, activacion SwiGLU en el MLP, embeddings rotatorios (RoPE) para la posicion y embeddings de entrada/salida atados. El tokenizer es un BPE a nivel de byte de 4.096 tokens entrenado desde cero sobre los datos de entrenamiento, con un formato de chat explicito: `<|endoftext|><|user|>…<|end|><|assistant|>…<|end|>`. El entrenamiento se realizo en bf16 con pesos finales en fp32, usando AdamW (beta 0,9/0,95, weight decay 0,1) con warmup y decaimiento coseno (LR 2e-3 en preentrenamiento, 5e-4 en ajuste fino) y batches de 128 x 256 tokens.

El preentrenamiento cubre aproximadamente 318 millones de tokens (9.698 pasos) sobre TinyStories V2, con una perdida de validacion que baja de 8,32 en inicializacion aleatoria a 1,352. El ajuste fino conversacional usa unos 25 millones de tokens (aproximadamente 7 pasadas sobre un conjunto de 3,5 millones de tokens) con perdida calculada solo sobre las respuestas del asistente, alcanzando una perdida de validacion de 0,511. El conjunto de chat combina plantillas de personalidad escritas a mano (saludos, identidad, emociones, agradecimientos, disculpas, chistes, rechazos corteses), unas 5.400 preguntas reales de everyday-conversations-llama3.1-2k junto con preguntas factuales/matematicas/de codigo respondidas con "I'm sorry, I don't know.", y respuestas de historias cortas de TinyStories. No se documenta uso de RLHF ni DPO.

## Capacidades

- Generacion de texto conversacional breve en ingles con tono educado, amable y honesto.
- Identidad de asistente: se presenta como "Sugarcane, a small AI language model" y advierte que puede cometer errores.
- Rechazo calibrado por diseno: ante preguntas factuales, matematicas o de codigo responde "I'm sorry, I don't know." en lugar de inventar.
- Respuestas empaticas basicas ante eventos emocionales simples (por ejemplo, la muerte de una mascota).
- Generacion de historias infantiles cortas y simples al estilo TinyStories.
- Formatos conversacionales multi-turno dentro de la ventana de 256 tokens con el formato de chat propio.
- Sin soporte documentado de tool calling ni function calling.
- Sin soporte documentado de agentes ni razonamiento multi-paso.
- Sin capacidades de vision, audio ni modo "thinking".
- Multilingue: no; solo ingles con vocabulario simple.

## Casos de uso

- Demostracion educativa de entrenamiento end-to-end: sirve para ilustrar el pipeline completo (tokenizer BPE propio, preentrenamiento, ajuste fino de chat, evaluacion de perdida) en un curso o tutorial, ejecutable en un portatil Apple Silicon.
- Asistente de chat de cortesia en prototipos: util para validar interfaces de chat, formatos de prompt y flujos de UI sin coste de inferencia significativo, dado su tamano de 10 M de parametros.
- Generador de micro-historias infantiles: produce relatos cortos y simples al estilo TinyStories, adecuados para demos de generacion de cuentos o pruebas de sistemas de TTS con textos breves.
- Base para experimentos de alineacion y rechazo: su comportamiento de "no lo se" ante preguntas factuales permite estudiar tecnicas de calibracion y refusal en modelos minusculos.
- Banco de pruebas de infraestructura de inferencia: por su tamano, es util para validar pipelines de carga de safetensors, tokenizers propios y scripts de chat antes de escalar a modelos mayores.
- Juguete de investigacion sobre personalidad: las plantillas de personalidad permiten experimentar con ajuste fino de tono (cortesia, empatia, disculpas) en un modelo que entrena en minutos u horas en hardware de consumo.
- Educacion sobre limitaciones de los LLM: sirve para mostrar a audiencias no tecnicas por que un modelo pequeno no debe usarse para decisiones importantes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. Los unicos datos cuantitativos publicados son perdidas de validacion:

| Metrica | Valor |
|---|---|
| Perdida de validacion en preentrenamiento (TinyStories) | 1,352 (desde 8,32 en inicializacion aleatoria) |
| Perdida de validacion en ajuste fino de chat | 0,511 |
| Tokens de preentrenamiento | ~318 M (9.698 pasos) |
| Tokens de ajuste fino | ~25 M (~7 pasadas sobre 3,5 M tokens) |
| Conversaciones de ajuste fino | ~39.000 |

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 100 MB en fp32 para los 9,99 M de parametros (mas overhead de activaciones y tokenizer); cabe holgadamente en cualquier GPU consumer y en CPU.
- GPU recomendadas: cualquiera; el autor lo entreno en Apple M5 con MPS. Funciona en RTX 4090, A100, H100 y GPUs integradas sin problema por su tamano.
- Cabe en GPU consumer: si, en todas las GPU modernas e incluso en CPU y dispositivos embebidos.
- Opciones de despliegue: el repositorio incluye `chat.py` con PyTorch y safetensors; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no hay pesos GGUF publicados).
- Latencia y throughput: no disponibles en la informacion proporcionada; por el tamano del modelo y la ventana de 256 tokens, la latencia esperada es de milisegundos en hardware moderno, pero no se aportan cifras oficiales.

## Comparativa con modelos similares

No se dispone de datos de benchmarks comparables publicados para este modelo. A continuacion se comparan caracteristicas estructurales con alternativas de la misma categoria (modelos minusculos de chat):

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Sugarcane-10M | 9,99 M | 256 | Apache 2.0 | Entrenado desde cero en un MacBook; rechazo por diseno |
| TinyLlama-1.1B | 1.100 M | 2.048 | Apache 2.0 | Preentrenado en 3 T tokens; mucho mayor y con capacidades generales |
| SmolLM-135M | 135 M | 2.048 | Apache 2.0 | Entrenado por Hugging Face; mayor contexto y conocimiento general |
| Qwen2.5-0.5B | 494 M | 32.768 | Apache 2.0 | Modelo pequeno con tool calling y contexto amplio |

La comparacion de rendimiento cuantitativo no esta disponible; Sugarcane-10M es dos ordenes de magnitud menor que las alternativas listadas y no esta pensado para las mismas tareas.

## Limitaciones y advertencias

- Conocimiento del mundo practicamente nulo: rechaza la mayoria de preguntas factuales por diseno y, en ocasiones, puede aun asi responder algo incorrecto.
- Solo ingles y con vocabulario simple, derivado en gran parte de historias infantiles.
- Memoria muy corta: 256 tokens de contexto; las conversaciones largas se truncan.
- Las historias generadas pueden ser repetitivas o poco logicas.
- Puede rechazar preguntas simples que deberia responder, o responder alguna que deberia haber rechazado.
- No apto para uso en dominios medicos, legales, financieros o de seguridad, tal como advierte el autor.
- Riesgo de alucinacion bajo en preguntas factuales por el sesgo de rechazo, pero no eliminado.
- Licencia Apache 2.0 permite uso comercial de pesos y codigo; los datos de entrenamiento tienen sus propias licencias (TinyStories bajo CDLA-Sharing-1.0, everyday-conversations bajo Apache 2.0), lo que conviene revisar si se redistribuye el modelo.
- No se documentan sesgos especificos, pero el corpus de historias infantiles y plantillas manuales puede introducir sesgos de tono y vocabulario.
- No hay soporte de tool calling, agentes ni multimodalidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Jainam59/Sugarcane-10M
- Dataset TinyStories: https://huggingface.co/datasets/roneneldan/TinyStories
- Dataset everyday-conversations-llama3.1-2k: https://huggingface.co/datasets/HuggingFaceTB/everyday-conversations-llama3.1-2k
- Licencia CDLA-Sharing-1.0 (TinyStories): https://cdla.dev/sharing-1-0/
- Paper de TinyStories (Eldan & Li, 2023): no disponible en la informacion proporcionada como enlace directo.
