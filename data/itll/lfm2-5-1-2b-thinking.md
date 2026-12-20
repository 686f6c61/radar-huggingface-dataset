# ITLL/LFM2.5-1.2B-Thinking

## Resumen

LFM2.5-1.2B-Thinking es un modelo de lenguaje de 1,17 mil millones de parametros desarrollado por Liquid AI (republicado en el Hub bajo el espacio ITLL) y disenado especificamente para inferencia en dispositivo (on-device). Pertenece a la familia LFM2.5, una evolucion de la arquitectura LFM2 que combina bloques de convolucion doblemente compuerta con bloques de atencion GQA, y ha sido entrenado con un presupuesto de 28 billones de tokens seguido de aprendizaje por refuerzo multi-etapa.

Su relevancia actual radica en la relacion rendimiento/tamano: un modelo de 1,2B con 32.768 tokens de contexto que, segun el autor, compite con modelos mucho mayores y se ejecuta en menos de 1 GB de memoria. El autor reporta 239 tokens/s en decodificacion sobre CPU AMD y 82 tokens/s en NPU movil, con soporte desde el primer dia en llama.cpp, MLX y vLLM.

La variante Thinking esta orientada a razonamiento general, tareas agenticas, extraccion de datos y RAG. El propio autor desaconseja su uso en tareas intensivas en conocimiento y en programacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrida: 16 capas (10 bloques de convolucion doblemente compuerta + 6 bloques GQA) |
| Parametros totales | 1.170.340.608 (1,17B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 32.768 tokens |
| Tipos de cuantizacion | GGUF, ONNX, MLX-8bit (variantes publicadas por el autor); cuantizaciones adicionales no disponibles |
| Idiomas soportados | Ingles, arabe, chino, frances, aleman, japones, coreano, espanol |
| Licencia | lfm1.0 (etiquetada como "other" en el Hub) |
| Formato de pesos | safetensors (nativo); GGUF, ONNX y MLX en repositorios derivados |
| Tamano del vocabulario | 65.536 |
| Fecha de corte de conocimiento | mediados de 2024 |
| Parametros de generacion recomendados | temperature 0.05, top_k 50, repetition_penalty 1.05 |
| Modelo base | LiquidAI/LFM2.5-1.2B-Base |
| Version sucesora indicada | LiquidAI/LFM3-1.7B |

## Arquitectura y entrenamiento

LFM2.5-1.2B-Thinking emplea una arquitectura hibrida de 16 capas en la que 10 son bloques de convolucion doblemente compuerta y 6 son bloques de atencion con GQA (Grouped Query Attention). Este diseno busca reducir el coste computacional y de memoria frente a un transformer puramente atencional, manteniendo capacidad de modelado de contexto largo, lo que explica su viabilidad en CPU y NPU.

El entrenamiento parte del modelo base LiquidAI/LFM2.5-1.2B-Base y amplia el preentrenamiento de 10 billones a 28 billones de tokens, seguido de un proceso de aprendizaje por refuerzo multi-etapa a gran escala. La model card no detalla la composicion del dataset ni si se emplearon tecnicas concretas como RLHF o DPO, por lo que esos datos se consideran no disponibles. El modelo utiliza una plantilla de chat de estilo ChatML y etiquetas especiales para llamadas a herramientas.

## Capacidades

- Generacion de texto conversacional multi-turno con ventana de 32.768 tokens.
- Modo de razonamiento (variante Thinking), con etiquetas think en la plantilla de chat.
- Soporte de function calling / tool calling: el modelo emite llamadas en formato Pythonico entre las etiquetas especiales de inicio y fin de llamada a herramienta, o en JSON si se solicita en el prompt de sistema.
- Ejecucion de flujos agenticos de varios pasos con interpretacion del resultado de la herramienta.
- Multilingue en 8 idiomas: ingles, arabe, chino, frances, aleman, japones, coreano y espanol.
- Capacidades de extraccion de datos estructurados y respuesta aumentada por recuperacion (RAG).
- No incluye vision ni audio (es un modelo solo de texto; las variantes VL y Audio son modelos separados).

## Casos de uso

- Atencion al cliente automatizada en dispositivo: el modelo gestiona conversaciones multi-turno con hasta 32.768 tokens de contexto y puede ejecutarse localmente en movil o portatil, lo que permite desplegar asistentes sin enviar datos a la nube.
- Agentes de automatizacion de tareas: gracias al soporte de function calling y razonamiento multi-paso, puede orquestar llamadas a APIs (por ejemplo, consultar el estado de un candidato en un ATS) y sintetizar la respuesta final.
- Extraccion de datos estructurados: el modo Thinking y el formato de salida controlable lo hacen adecuado para convertir documentos o conversaciones en JSON u otros esquemas, con consumo de memoria inferior a 1 GB.
- RAG en entornos con recursos limitados: con 32.768 tokens de contexto puede ingerir varios fragmentos recuperados y responder con citas, ejecutandose en CPU AMD a 239 tokens/s segun el autor.
- Clasificacion y enrutado de tickets en soporte: el bajo coste de inferencia permite procesar grandes volumenes de mensajes en local para etiquetar, priorizar o resumir incidencias.
- Asistente offline en aplicaciones de escritorio o moviles: con soporte MLX (Apple Silicon), ONNX y GGUF, puede integrarse en apps nativas sin conexion.
- Filtrado y moderacion previa en pipelines de datos: su rapidez en NPU movil (82 tokens/s) permite usarlo como primera etapa de cribado antes de modelos mayores.

## Benchmarks y rendimiento

La model card incluye una imagen con resultados de benchmarks (LFM2.5-1.2B - Benchmarks-Light), pero los valores numericos no estan disponibles en la informacion textual proporcionada.

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: menos de 1 GB de memoria en cuantizacion segun el autor; en precision completa (fp16/bf16) el peso de 1,17B parametros ronda los 2,3 GB, coherente con el tamano del repositorio (2,3 GB).
- GPU recomendadas: no se especifican GPU concretas; el enfoque es CPU y NPU. Para aceleracion en GPU se puede usar vLLM o Transformers.
- Cabe en GPU consumer: si, en cualquier GPU con al menos 3-4 GB de VRAM en fp16 y en practicamente cualquier GPU moderna en cuantizacion GGUF de 4 bits.
- Opciones de despliegue: Transformers, vLLM, llama.cpp (via GGUF), MLX en Apple Silicon, ONNX Runtime.
- Latencia y throughput: 239 tokens/s en decodificacion sobre CPU AMD y 82 tokens/s en NPU movil, segun datos del autor.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LFM2.5-1.2B-Thinking | 1,17B | 32.768 | Razonamiento on-device, hibrido conv+GQA | lfm1.0 | Hugging Face (nativo, GGUF, ONNX, MLX) |
| LFM2.5-1.2B-Instruct | 1,2B | no disponible | Instrucciones generales | lfm1.0 | Hugging Face |
| LFM2.5-1.2B-Base | 1,2B | no disponible | Base para fine-tuning | lfm1.0 | Hugging Face |
| LFM3-1.7B | 1,7B | no disponible | Sucesor indicado por el autor | no disponible | Hugging Face |

No se dispone de datos comparativos de rendimiento frente a modelos de otras familias en la informacion proporcionada.

## Limitaciones y advertencias

- El autor desaconseja explicitamente su uso en tareas intensivas en conocimiento y en programacion.
- Riesgo de alucinacion inherente a un modelo de 1,2B; el modo Thinking no elimina este riesgo.
- Fecha de corte de conocimiento a mediados de 2024: no conoce eventos posteriores.
- Ventana de contexto limitada a 32.768 tokens, inferior a la de modelos de mayor tamano.
- Licencia lfm1.0 (etiquetada como "other" en el Hub): es necesario revisar los terminos del archivo LICENSE antes de un uso comercial.
- El repositorio ITLL/LFM2.5-1.2B-Thinking es una republicacion del modelo original de Liquid AI; conviene verificar la integridad y procedencia frente al repositorio oficial LiquidAI/LFM2.5-1.2B-Thinking.
- No soporta vision ni audio; para esas modalidades existen modelos separados (LFM2.5-VL-1.6B y LFM2.5-Audio-1.5B).
- El rendimiento en espanol no esta cuantificado en la informacion disponible, pese a figurar entre los idiomas soportados.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/ITLL/LFM2.5-1.2B-Thinking
- Modelo original: https://huggingface.co/LiquidAI/LFM2.5-1.2B-Thinking
- Modelo base: https://huggingface.co/LiquidAI/LFM2.5-1.2B-Base
- Variante GGUF: https://huggingface.co/LiquidAI/LFM2.5-1.2B-Thinking-GGUF
- Variante ONNX: https://huggingface.co/LiquidAI/LFM2.5-1.2B-Thinking-ONNX
- Variante MLX: https://huggingface.co/LiquidAI/LFM2.5-1.2B-Thinking-MLX-8bit
- Blog del autor: https://www.liquid.ai/blog/lfm2-5-1-2b-thinking-on-device-reasoning-under-1gb
- Documentacion: https://docs.liquid.ai/lfm/getting-started/welcome
- Playground: https://playground.liquid.ai/
- LEAP: https://leap.liquid.ai/
- Discord: https://discord.com/invite/liquid-ai
- Plantilla de chat: https://docs.liquid.ai/lfm/key-concepts/chat-template
- Uso de herramientas: https://docs.liquid.ai/lfm/key-concepts/tool-use
- Paper de referencia (arXiv): https://arxiv.org/abs/2511.23404
