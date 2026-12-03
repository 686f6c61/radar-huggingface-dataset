# AlmostNobody/Pronghorn-5M-base

## Resumen

Pronghorn-5M-base es un modelo de lenguaje de 5.078.208 parámetros entrenado desde cero por el desarrollador independiente AlmostNobody. Se trata de un transformer decoder-only de estilo Llama que implementa RMSNorm, RoPE y SwiGLU, escrito íntegramente en PyTorch sin partir de pesos preentrenados. Es la tercera iteración del autor tras sus modelos de 1M de parámetros Tinygpt-python-teacher y Tinygpt_v2_conversation, y supone su mayor esfuerzo hasta la fecha en cuanto a tamaño y complejidad del pipeline (tokenizador propio, limpieza de dataset y arquitectura).

El modelo se entrena sobre un subconjunto limpio del dataset Common Pile Creative Commons YouTube, compuesto por transcripciones de vídeos hablados. Su función es la continuación de texto al estilo de una transcripción oral: recibe el inicio de una frase y la prolonga imitando el ritmo y la gramática del habla. No es un asistente conversacional, no sigue instrucciones y no responde preguntas.

Su relevancia es fundamentalmente educativa y experimental: sirve como línea base mínima para proyectos de tokenización, arquitectura o fine-tuning, y demuestra que es posible entrenar un modelo funcional en una única GPU T4 gratuita de Google Colab en unos 50 minutos. No está pensado para ningún uso en producción donde importen la precisión o la seguridad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only estilo Llama (RMSNorm pre-norm, RoPE, SwiGLU), escrito desde cero en PyTorch |
| Parametros totales | 5.078.208 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 256 tokens |
| Tipos de cuantizacion | no disponible (pesos en fp16/checkpoint PyTorch; no se publican versiones GGUF ni cuantizadas) |
| Idiomas soportados | ingles (en) |
| Licencia | MIT |
| Formato de pesos | checkpoint PyTorch (`final_model.pt`) y tokenizador `tokenizer.json`; no se distribuyen safetensors ni GGUF |

## Arquitectura y entrenamiento

La arquitectura es un transformer decoder-only de 8 capas, 6 cabezas de atención de 32 dimensiones cada una y una anchura de 192 dimensiones. La capa feed-forward usa SwiGLU con tamaño oculto de 512. La codificación posicional es RoPE (rotatoria, sin tabla de posiciones aprendida) y la normalización es RMSNorm en configuración pre-norm más una RMSNorm final. La capa de salida comparte pesos con la tabla de embeddings de entrada. El tokenizador es un BPE a nivel de byte con 8.000 tokens, entrenado sobre el mismo corpus, con tokens especiales `<pad>` (id 0) y `<eos>` (id 1).

El entrenamiento usó el dataset AlmostNobody/youtube-commons-clean-40k, un subconjunto limpio del Common Pile Creative Commons YouTube, con unos 183,9M de tokens de entrenamiento y 10,0M de validación (split por vídeo, 95/5). Se realizaron 12.000 pasos con batches de 64 secuencias de 256 tokens, es decir, aproximadamente 197M de tokens vistos (cerca de una pasada sobre los datos). El optimizador fue AdamW (betas 0,9/0,95, weight decay 0,1 en matrices de pesos y ninguno en normas), con 300 pasos de warmup hasta un pico de 1e-3 y decaimiento coseno hasta 1e-4, clipping de gradiente a 1,0 y precisión mixta fp16. Todo el entrenamiento se ejecutó en una única GPU T4 gratuita de Google Colab en unos 50 minutos. No se aplicó RLHF ni DPO; es un modelo base sin alineamiento.

## Capacidades

- Generación de texto por continuación: dado un prefijo, prolonga el texto imitando el estilo de una transcripción de vídeo hablado.
- Modelado del ritmo y la gramática del inglés oral conversacional.
- Tokenización BPE a nivel de byte con vocabulario de 8.000 tokens.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No es multilingüe: solo inglés.
- No dispone de modo thinking, visión ni audio.
- No sigue instrucciones ni responde preguntas; es un continuador de texto, no un chat.

## Casos de uso

- Docencia sobre arquitecturas transformer: el repositorio incluye `training_notebook.ipynb` y código de modelo legible, lo que permite estudiar paso a paso cómo se implementan RMSNorm, RoPE y SwiGLU en un modelo pequeño y funcional.
- Línea base para experimentos de tokenización: su tokenizador BPE de 8.000 tokens entrenado sobre el mismo corpus sirve como referencia para comparar vocabularios alternativos en tareas de modelado de lenguaje.
- Prueba de pipelines de entrenamiento: con 50 minutos en una T4 gratuita, es un banco de pruebas ideal para validar recetas de optimizador, schedules de learning rate o precisión mixta antes de escalar.
- Generación de texto de relleno estilístico: para demos o prototipos donde se necesite texto con apariencia de transcripción oral sin importar el contenido semántico.
- Fine-tuning experimental: al ser un modelo base pequeño y con licencia MIT, se puede ajustar para estudiar cómo cambia el comportamiento con datasets específicos.
- Estudio de repetición y degeneración en modelos pequeños: permite investigar técnicas de penalización de repetición y muestreo (temperature, top_k, rep_penalty) en un entorno controlado y de bajo coste.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Perdida de validacion final | 3,756 |
| Perdida de entrenamiento final | ~3,76 |
| Perplejidad (validacion) | ~43 |
| Perdida de referencia (azar sobre 8.000 tokens) | ~9,0 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB; el modelo tiene 5M de parámetros y los pesos en fp16 ocupan aproximadamente 10 MB.
- GPU recomendadas: cualquier GPU consumer moderna sirve; el propio autor lo entrenó en una T4. Funciona en CPU sin problema.
- Cabe en cualquier GPU consumer (GTX 1060, RTX 2060, RTX 3060, RTX 4090, etc.) y también en Raspberry Pi o entornos sin GPU.
- Opciones de despliegue: no hay integración con vLLM, llama.cpp, Ollama ni TGI. El despliegue se realiza cargando el checkpoint PyTorch con el código del repositorio (`model.py`) y el tokenizador con la librería `tokenizers`.
- Latencia y throughput: no disponibles de forma publicada; dado el tamaño, la inferencia es prácticamente instantánea en cualquier hardware moderno.
- Requisitos de software: `torch`, `tokenizers` y `huggingface_hub`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Pronghorn-5M-base | 5,08M | 256 | MIT | Hugging Face (checkpoint PyTorch) | Entrenado desde cero, solo inglés, sin alineamiento |
| Tinygpt-python-teacher (AlmostNobody) | ~1M | no disponible | no disponible | Hugging Face | Predecesor del mismo autor, orientado a Python |
| Tinygpt_v2_conversation (AlmostNobody) | ~1M | no disponible | no disponible | Hugging Face | Predecesor del mismo autor, orientado a conversación |
| Modelos tipo GPT-2 small | 124M | 1.024 | MIT | Amplia (safetensors, GGUF) | Referencia habitual para modelos pequeños; mucho mayor y con más ecosistema |

No se dispone de datos de benchmarks comparativos publicados en la información proporcionada.

## Limitaciones y advertencias

- Repetición: los modelos pequeños tienden a entrar en bucles ("channel channel channel"); la penalización de repetición ayuda pero no lo resuelve.
- Sin conocimiento ni razonamiento: aprendió cómo suena el inglés hablado, no qué es verdad; inventa nombres, lugares y hechos.
- Deriva del tema tras una o dos frases.
- Memoria muy corta: contexto de solo 256 tokens.
- Sin entrenamiento de seguridad ni alineamiento: puede producir texto sesgado u ofensivo reflejando la mezcla de vídeos del dataset.
- Solo inglés; no soporta otros idiomas.
- No apto para ningún uso real donde importen la precisión o la seguridad.
- La licencia MIT cubre pesos y código, pero los datos de entrenamiento derivan de vídeos bajo CC BY 4.0 del Common Pile, por lo que se debe citar el trabajo original y respetar la atribución del dataset.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/AlmostNobody/Pronghorn-5M-base
- Dataset de entrenamiento: https://huggingface.co/datasets/AlmostNobody/youtube-commons-clean-40k
- Dataset original Common Pile YouTube: https://huggingface.co/datasets/common-pile/youtube
- Paper Common Pile v0.1: https://arxiv.org/abs/2506.05209
- Modelo predecesor Tinygpt-python-teacher: https://huggingface.co/AlmostNobody/Tinygpt-python-teacher
- Modelo predecesor Tinygpt_v2_conversation: https://huggingface.co/AlmostNobody/Tinygpt_v2_conversation
- Perfil del autor: https://huggingface.co/AlmostNobody
