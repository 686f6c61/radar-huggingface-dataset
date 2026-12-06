# attentionlab/bayon-it

## Resumen

Bayon Instruct es un modelo de lenguaje causal (decoder-only Transformer) de aproximadamente 100 millones de parámetros, desarrollado por attentionlab y especializado exclusivamente en el idioma jemer (khmer, código `km`). Se trata de la versión ajustada por instrucciones del modelo base Bayon, entrenado desde cero con un tokenizador BPE específico de jemer de 5.000 tokens. Su propósito es demostrar que un modelo pequeño y monolingüe puede mantener la generación en jemer sin depender de modelos multilingües de gran escala.

El modelo parte de un preentrenamiento sobre 1.361 millones de tokens de jemer extraídos de FineWeb-2 y se adapta para seguir instrucciones mediante LoRA (rango 16, alpha 32, dropout 0,1) sobre 18.000 ejemplos SFT destilados de Gemini y centrados en jemer. La ventana de entrenamiento es de 1.024 tokens, con un contexto máximo de 2.048 tokens.

Es relevante ahora porque aborda un idioma de bajos recursos con una huella de parámetros mínima (109 millones de parámetros reales según los pesos en safetensors, repositorio de 0,9 GB) y licencia Apache-2.0, lo que lo hace desplegable en hardware muy modesto y utilizable como base de investigación sobre modelos específicos de idioma.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only |
| Parametros totales | 109.019.648 (~100M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 2.048 tokens máximo; 1.024 tokens de entrenamiento |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; el repo no documenta GGUF ni otras cuantizaciones) |
| Idiomas soportados | Jemer (`km`) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

Bayon es un Transformer decoder-only entrenado desde cero, no un ajuste de un modelo multilingüe existente. Emplea un tokenizador BPE propio de 5.000 tokens diseñado para jemer, con byte fallback (aunque este no se observó en la evaluación descrita en la investigación asociada). El preentrenamiento utilizó 1.361 millones de tokens de jemer procedentes de FineWeb-2.

La adaptación a instrucciones se realizó con LoRA (rango 16, alpha 32, dropout 0,1) sobre 18.000 ejemplos SFT destilados de Gemini y centrados en jemer. El formato de instrucción es de un solo turno: la pregunta seguida de la secuencia exacta espacio, barra vertical, barra vertical, espacio (`{question} || `), sin etiquetas de rol ni prompt de sistema. Los tokens especiales son `<bos>` con id 1, `<eos>` con id 2 y `pad` con id 0. El tokenizador es un SentencePiece BPE estándar y se carga con `LlamaTokenizer`, no con `GemmaTokenizer`, para preservar los ids correctos de `<bos>`/`<eos>` y el marcador de límite de palabra (`▁`) al inicio del texto jemer.

## Capacidades

- Generación de texto en jemer y continuación de texto causal.
- Seguimiento de instrucciones de un solo turno en jemer.
- Respuesta a preguntas (QA) en jemer.
- Conversación básica en jemer dentro de una ventana de contexto corta.
- Mantenimiento de la salida en jemer sin derivar a otros idiomas, que es el objetivo central del modelo.
- No dispone de tool calling ni function calling documentado.
- No dispone de razonamiento multi-paso ni modo de pensamiento documentado.
- No dispone de capacidades de visión ni audio.
- Soporte multilingüe: únicamente jemer.

## Casos de uso

- Respuesta a preguntas en jemer: el modelo puede responder consultas de cultura e historia jemer dentro de su ventana de 2.048 tokens, adecuado para asistentes de contenido local.
- Generación de texto en jemer para edición y redacción: útil para producir borradores o completar textos donde mantener la salida en jemer es prioritario.
- Investigación sobre modelos de bajos recursos: sirve como base controlada para estudiar si un modelo monolingüe pequeño preserva el idioma frente a modelos multilingües grandes.
- Despliegue en hardware limitado: con 109 millones de parámetros y pesos en safetensors de menos de 1 GB, puede servirse en CPU o en GPUs de consumo para prototipos y demos.
- Filtrado y clasificación de texto jemer mediante generación condicionada: puede emplearse para tareas de normalización o reescritura de contenido en jemer en pipelines ligeros.
- Evaluación comparativa de tokenizadores específicos de idioma: su tokenizador BPE de 5.000 tokens permite analizar el impacto de la tokenización nativa en la calidad de generación en jemer.
- Chatbots de dominio acotado en jemer: para conversaciones de un solo turno o de contexto corto con temperatura baja (0,3) y penalización de repetición (1,2).

## Benchmarks y rendimiento

La model card menciona una evaluación sobre un banco de 201 preguntas de historia y cultura jemer, pero el texto proporcionado se interrumpe antes de mostrar los resultados. No se han publicado resultados de benchmarks completos en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,5 GB en fp16 (109M parámetros) y alrededor de 0,25 GB en cuantización de 8 bits; en fp32, cerca de 0,45 GB solo de pesos.
- GPU recomendadas: cualquier GPU con 2 GB o más de VRAM es suficiente; A100 y H100 no son necesarias para este tamaño.
- Cabe en GPU de consumo: sí, en tarjetas como RTX 3060, RTX 4060, RTX 4090 o incluso GPUs integradas con suficiente memoria compartida.
- Opciones de despliegue: Transformers, vLLM (con `--max-model-len 2048` y plantilla de chat Jinja), y stacks que acepten plantilla Jinja; llama.cpp u Ollama no están documentados en la model card.
- Latencia y throughput: no disponibles de forma oficial; por el tamaño, se espera baja latencia en GPU de consumo, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idioma | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| attentionlab/bayon-it | ~109M | 2.048 | Jemer | Apache-2.0 | Hugging Face |
| Modelos multilingües pequeños (p. ej. familia Gemma pequeña) | del orden de cientos de millones a varios miles de millones | mayor | Multilingüe | licencias variables | Hugging Face |
| Modelos específicos de idioma de bajos recursos | variable | variable | idioma concreto | variable | Hugging Face |

No se dispone de datos de benchmarks comparativos publicados en la información proporcionada para establecer una comparación cuantitativa con alternativas concretas.

## Limitaciones y advertencias

- Modelo monolingüe: solo admite jemer; no es adecuado para otros idiomas.
- Contexto corto: máximo de 2.048 tokens, insuficiente para documentos largos o conversaciones multi-turno extensas.
- Formato de prompt estricto: requiere la secuencia `{question} || ` sin etiquetas de rol ni prompt de sistema; un formato incorrecto degrada la calidad.
- Riesgo de alucinación: al ser un modelo de 100M entrenado con 1.361 millones de tokens, su conocimiento factual es limitado y puede generar contenido incorrecto, especialmente en dominios especializados.
- Sesgos: no se documentan sesgos específicos, pero los datos de FineWeb-2 y la destilación de Gemini pueden introducir sesgos de dominio y de estilo.
- Datos de instrucción destilados de Gemini: pueden arrastrar sesgos o limitaciones del modelo profesor.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero no se ofrece garantía alguna sobre la calidad o idoneidad para producción.
- Compatibilidad del tokenizador: debe cargarse con `LlamaTokenizer`; usar `GemmaTokenizer` rompe los ids de `<bos>`/`<eos>` y el marcador `▁`.
- Guarda de bucle: la secuencia de inferencia del paper detenía la generación en el token 1 como protección, pero el fin de secuencia real es el token 2.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/attentionlab/bayon-it
- Modelo base: https://huggingface.co/attentionlab/bayon
- Blog sobre el rendimiento de Bayon: https://panha-ai.vercel.app/news/2026-07-02
- Plantilla de chat: https://huggingface.co/attentionlab/bayon-it/blob/main/chat_template.jinja
- Dataset de instrucciones: https://huggingface.co/datasets/attentionlab/bayon-sft
