# DabraTech/athlab-llm

## Resumen

AthlabLLM es un asistente multimodal de coaching deportivo desarrollado por DabraTech. Se construye sobre el modelo de lenguaje Qwen3-8B mediante un adaptador LoRA (r=8) y añade capacidades de vision a traves de un codificador CLIP ViT-L/14 congelado, junto con un codificador de texto auxiliar MiniLM y proyectores MLP por modalidad. El modelo responde a consultas sobre rendimiento atletico, tecnica de entrenamiento, prevencion de lesiones y coaching especifico por deporte, y acepta imagenes de atletas para analisis visual.

La propuesta del modelo es deliberadamente concisa: no emite preambulos de razonamiento ni reformula la pregunta, sino que devuelve consejo directo tanto en modo texto como en modo imagen+texto. Para ello desactiva el modo de razonamiento de Qwen3 durante todo el entrenamiento. La ventana de contexto es de solo 512 tokens, lo que lo situa como un asistente de respuesta corta y no como un modelo para dialogos largos o documentos extensos.

Es relevante ahora porque ejemplifica el patron de especializacion vertical sobre un LLM generalista mediante PEFT: un adaptador pequeno (repo de 0,8 GB) sobre un backbone de 8B, con licencia Apache 2.0, orientado a un nicho concreto (coaching deportivo) y con un pipeline de entrenamiento en dos fases documentado. No obstante, el modelo tiene cero descargas y cero likes en el momento de la consulta, y su alineamiento multimodal se entreno sobre COCO, no sobre datos deportivos especificos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3-8B (transformer decoder) + LoRA r=8; codificador de imagen CLIP ViT-L/14 congelado; codificador de texto MiniLM; proyectores MLP de 2 capas por modalidad |
| Parametros totales | 8B (backbone Qwen3-8B); el adaptador LoRA y los proyectores se distribuyen como pesos adicionales (repo de 0,8 GB) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 512 tokens |
| Tipos de cuantizacion | no disponible (pesos en bfloat16; no se documentan variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (`llm/adapter_model.safetensors`), `encoders.pt` (PyTorch), `adapter_config.json`, tokenizer de Qwen3 |

## Arquitectura y entrenamiento

La arquitectura combina tres codificadores de entrada con un LLM backbone. La imagen se procesa con CLIP ViT-L/14 congelado (salida de 1024 dimensiones), el texto auxiliar con sentence-transformers/all-MiniLM-L6-v2 (384 dimensiones) y, opcionalmente, nubes de puntos 3D con PointNet++. Cada modalidad pasa por un proyector MLP de 2 capas con LayerNorm y dimension oculta 4096, cuyas salidas se inyectan en Qwen3-8B, que se ajusta mediante LoRA (r=8, alpha=32, dropout=0.1, sobre q/k/v/o_proj). La precision de trabajo es bfloat16.

El entrenamiento se realizo en Azure ML sobre una instancia Standard_NC24ads_A100_v4 (A100 de 80 GB) en dos fases. La fase 1 (alineamiento de modalidades) entreno solo los proyectores MLP con el conjunto COCO 2017 train (~118k imagenes) durante 30.000 pasos, con el LLM congelado, alcanzando una val loss de 2,176. La fase 2 (instruccion) entreno proyectores y LoRA con pares de QA sobre imagenes COCO mas pares de coaching deportivo, durante 4.000 pasos, con val loss de 1,192. Cada muestra de la fase 2 tiene una imagen COCO verificada y tres tipos de instruccion por imagen. El modo de razonamiento de Qwen3 se desactivo con `enable_thinking=False` en todo el proceso; el autor reporta una tasa de eco de comportamiento de 0,0 (el modelo no repite la pregunta) y una puntuacion de comportamiento de 1,0 durante la fase 2.

## Capacidades

- Generacion de texto para consejo de coaching deportivo: tecnica, prevencion de lesiones, planificacion de entrenamiento, estrategia de carrera.
- Analisis visual de imagenes de atletas: descripcion de postura y sugerencia de correcciones a partir de una imagen.
- Respuestas concisas y directas, sin preambulos de razonamiento ni repeticion de la pregunta.
- Soporte de entrada multimodal imagen+texto (pipeline `image-text-to-text`).
- Entrada opcional de nubes de puntos 3D mediante PointNet++ (segun la arquitectura documentada).
- No documenta soporte de tool calling ni function calling.
- No documenta capacidades de agente ni razonamiento multi-paso (el modo de razonamiento esta desactivado por diseno).
- Capacidad multilingue limitada al ingles.

## Casos de uso

- Asistente de tecnica de carrera: un atleta sube una foto de su postura de salida y el modelo describe la posicion y sugiere una correccion concreta, aprovechando el codificador CLIP y el proyector entrenado en la fase 1.
- Planificacion de entrenamiento de fuerza: consultas textuales sobre correcciones de sentadilla, peso muerto o ejercicios pliometricos, con respuestas cortas aptas para integrarse en una app de fitness.
- Prevencion de lesiones en movilidad y espalda: respuestas directas sobre ajustes de carga y postura (por ejemplo, tension lumbar en peso muerto), utiles como primer nivel de orientacion.
- Preparacion de carrera de 5k para principiantes: estrategia de ritmo y conservacion de energia en respuestas breves, adecuadas para notificaciones o mensajes de una app de running.
- Analisis visual de ejercicios en video-frame: extraer un fotograma de un entrenamiento y pedir al modelo una correccion clave, integrable en un pipeline de analisis por lotes.
- Prototipo de API de coaching: el repositorio incluye un servidor REST local (`scripts/serve_local.py`) con endpoint `/generate`, util para validar un producto de coaching conversacional antes de invertir en un modelo mayor.
- Evaluacion de PEFT multimodal: sirve como referencia tecnica para equipos que quieran replicar el patron de proyectores MLP + LoRA sobre un LLM de 8B con un presupuesto de computo reducido.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor solo reporta metricas internas de entrenamiento: val loss de 2,176 en la fase 1, val loss de 1,192 en la fase 2, tasa de eco de comportamiento de 0,0 y puntuacion de comportamiento de 1,0 durante la fase 2.

## Requisitos de hardware

- VRAM estimada para inferencia: el backbone Qwen3-8B en bfloat16 requiere aproximadamente 16 GB solo para pesos; sumando codificadores CLIP ViT-L/14 y MiniLM, proyectores y activaciones, se estima un minimo practico de 20-24 GB de VRAM.
- GPU recomendadas: A100 80 GB (la usada en entrenamiento), H100, L40S o A10G de 24 GB. En consumer, una RTX 4090 de 24 GB es el limite practico en bfloat16; GPUs de 16 GB probablemente requieran cuantizacion del backbone, que el autor no documenta.
- Cabe en consumer GPU: si, en RTX 4090 (24 GB) en bfloat16; en GPUs de 12-16 GB no es viable sin cuantizacion no documentada.
- Opciones de despliegue: el repositorio proporciona un servidor REST local (`scripts/serve_local.py`) y una clase `MultimodalLLM` basada en transformers y PEFT. No se documenta integracion con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| AthlabLLM (DabraTech) | 8B + LoRA r=8 | 512 tokens | Texto + imagen (CLIP) | Apache 2.0 | Hugging Face, 0 descargas |
| Qwen3-8B (base) | 8B | 32.768 tokens (segun model card de Qwen3) | Texto | Apache 2.0 | Hugging Face, ampliamente usado |
| LLaVA-1.5-7B | 7B | 4.096 tokens | Texto + imagen (CLIP) | Apache 2.0 (variantes) | Hugging Face, muy extendido |

La comparativa con Qwen3-8B es la mas directa: AthlabLLM hereda el backbone pero reduce el contexto a 512 tokens y anade vision, a cambio de especializarse en coaching deportivo y perder generalidad y soporte multilingue. Frente a LLaVA-1.5-7B, AthlabLLM ofrece un contexto mucho menor y un alineamiento visual entrenado solo en COCO, mientras que LLaVA dispone de un ecosistema mas amplio y benchmarks publicados. No se dispone de datos de rendimiento de AthlabLLM para una comparacion cuantitativa.

## Limitaciones y advertencias

- El alineamiento multimodal se entreno sobre COCO, no sobre datos deportivos especificos; el autor reconoce que el grounding deportivo mejoraria con datasets de reconocimiento de acciones o estimacion de pose.
- Riesgo de alucinacion visual: el modelo puede describir elementos deportivos no presentes en la imagen, limitacion conocida de la fase 1 de alineamiento.
- Solo ingles: no soporta castellano ni otros idiomas.
- Contexto muy limitado de 512 tokens, insuficiente para dialogos multi-turno largos o documentos extensos.
- No documenta soporte de tool calling ni de agentes, lo que limita su integracion en pipelines automatizados complejos.
- El modo de razonamiento esta desactivado por diseno; no es adecuado para tareas que requieran cadena de pensamiento explicita.
- Modelo con cero descargas y cero likes: sin validacion externa de la comunidad ni benchmarks publicos.
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias sobre la calidad del consejo deportivo; no debe usarse como sustituto de supervision profesional en prevencion de lesiones.
- El repositorio (0,8 GB) contiene solo adaptador LoRA y codificadores; es necesario descargar el backbone Qwen3-8B por separado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/DabraTech/athlab-llm
- Modelo base Qwen3-8B: https://huggingface.co/Qwen/Qwen3-8B
- Codificador de imagen CLIP ViT-L/14: https://huggingface.co/openai/clip-vit-large-patch14
- Codificador de texto MiniLM: https://huggingface.co/sentence-transformers/all-MiniLM-L6-v2
- Repositorio de codigo: https://github.com/ondrabimka/AthlabLLM
- Dataset COCO 2017: https://cocodataset.org
