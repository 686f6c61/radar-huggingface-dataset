# Cortex-SuperLab/Cortex-001nano

## Resumen

Cortex-001nano es un checkpoint de lenguaje decoder-only de 437.760.960 parámetros, publicado por la organización Cortex-SuperLab como vista previa de investigación (*research preview*). Está entrenado para generación de texto bilingüe francés/inglés y se distribuye en formato `safetensors` con arquitectura tipo Llama (32 capas, hidden size 960, GQA con 15 cabezas de atención y 5 de clave/valor, vocabulario de 128.256 tokens de Llama-3.2 y contexto de 4.096 posiciones).

La revisión actual del repositorio no añade preentrenamiento nuevo: corrige defectos de empaquetado (plantilla de chat Llama-3, `eos_token_id` ahora incluye 128001 y 128009, token de padding 128004, `model_max_length` ajustado a 4.096 y eliminación del doble BOS) que impedían que el checkpoint se comportase como un modelo conversacional. Los propios autores midieron que la revisión corrige el formato, pero no la calidad: la distribución base está muy cerca de uniforme (top-1 entre 0,002 y 0,04) y el modelo no aprende a detener la generación.

Por eso es relevante ahora como objeto de estudio de fallos de empaquetado y de checkpoints infraentrenados, no como herramienta de producción. El modelo declara explícitamente no estar listo para uso productivo, y su licencia no está especificada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Decoder-only tipo Llama: 32 capas, hidden size 960, 15 cabezas de atencion y 5 KV (GQA, head_dim 64), SwiGLU, RMSNorm, RoPE |
| Parametros totales | 437.760.960 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 4.096 posiciones |
| Tipos de cuantizacion | No disponible (pesos publicados en bfloat16) |
| Idiomas soportados | Frances e ingles |
| Licencia | No disponible (los autores no la especifican) |
| Formato de pesos | safetensors (bfloat16, 875.554.600 B; 290 tensores) |
| Vocabulario | 128.256 (tokenizer Llama-3.2), embeddings atados |
| Tamano del repo | 0,9 GB |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only con la configuración típica de la familia Llama: 32 bloques, dimensión oculta de 960, atención con consultas agrupadas (GQA) de 15 cabezas de consulta y 5 de clave/valor con head_dim 64, tamaño intermedio de 2.560, activaciones SwiGLU, normalización RMSNorm, codificación posicional RoPE y embeddings de entrada/salida atados. El vocabulario proviene del tokenizer de Llama-3.2 (128.256 tokens) y la ventana de contexto real es de 4.096 posiciones, aunque revisiones anteriores del tokenizer anunciaban erróneamente 131.072.

No hay información sobre el corpus de preentrenamiento (número de tokens, composición, proporción de código, francés frente a inglés) ni sobre fases de RLHF, DPO o ajuste por instrucciones: el checkpoint se publica como *research preview* y los propios autores indican que la distribución base está prácticamente uniforme, lo que describe un checkpoint infraentrenado. La revisión documentada no añade preentrenamiento: se limita a reparar cinco defectos de empaquetado (plantilla de chat ausente, lista de EOS incompleta, falta de token de padding, `model_max_length` inflado y doble token BOS introducido por el post-procesador del tokenizer rápido). En los propios experimentos de los autores, dos adaptadores LoRA SFT (600 pasos con 726 ejemplos y 1.200 pasos con rango 32 y pérdida ponderada por EOS) solo aprenden formatos de salida y degradan la calidad general, y no se publican en el repo.

## Capacidades

- Generación de texto bilingüe francés/inglés con plantilla de chat en formato Llama-3 (encabezados de turno con tokens especiales 128000 y 128009).
- Seguimiento básico de instrucciones de formato: los adaptadores LoRA medidos por los autores consiguen 12/20 en un test de seguimiento de instrucciones (JSON, listas numeradas, viñetas, negativas, elección de idioma), frente a 2/20 del checkpoint sin adaptador.
- Respuesta conversacional de un solo turno razonablemente coherente si se acota con `max_new_tokens`.
- No dispone de soporte documentado de *tool calling* / *function calling*.
- No dispone de capacidades de agente, razonamiento multi-paso ni modo de pensamiento (etiquetas think).
- No tiene visión, audio ni multimodalidad.
- No está ajustado por instrucciones, ni alineado, ni probado en seguridad.

## Casos de uso

- **Investigación sobre fallos de empaquetado de checkpoints**: reproduce el caso de un modelo que "repetía el prompt" por falta de plantilla de chat y verifica el arreglo con `chat_template.jinja`, `eos_token_id = [128001, 128009]` y `pad_token = 128004`, útil como material didáctico y de test de pipelines de publicación.
- **Banco de pruebas de tooling de inferencia**: al ser un checkpoint pequeño (0,9 GB en bfloat16) se puede usar para validar el soporte de GQA, embeddings atados, `apply_chat_template` y decodificación con `max_new_tokens` en librerías propias antes de pasar a modelos mayores.
- **Evaluación comparada de ajuste LoRA**: el repo incluye scripts (`fix_repo_files.py`, `make_sft_data.py`, `sft_lora.py`, `eval_instruction_following.py`) y un conjunto de 20 sondas programáticas que permiten reproducir experimentos de SFT y medir su efecto sobre el seguimiento de formato.
- **Estudio de calibración y distribución token a token**: con top-1 entre 0,002 y 0,04 sobre 128.256 tokens, sirve para ilustrar métricas de incertidumbre y detección de checkpoints infraentrenados en pipelines de calidad.
- **Docencia sobre tokenización Llama-3.2 en francés e inglés**: el tokenizer de 128.256 entradas permite practicar el análisis de tokens especiales, BOS/EOS y normalización en un entorno reducido.
- **Generación de formatos estructurados en entornos controlados**: con adaptadores LoRA SFT aplicados manualmente y `max_new_tokens` fijado, se puede experimentar con salidas JSON o listas numeradas para demos internas, siempre asumiendo el riesgo de texto incoherente tras la respuesta correcta.

## Benchmarks y rendimiento

Los únicos datos publicados son las 20 sondas programáticas de seguimiento de instrucciones (`tools/eval_instruction_following.py`), que cubren respuestas de una palabra, solo números, mayúsculas/minúsculas, recuento de elementos de lista, JSON, adherencia de idioma, negativas, viñetas y recuento de palabras:

| Modelo | Sondas superadas |
|---|---|
| Checkpoint antes de las correcciones de empaquetado | 2 / 20 (10 %) |
| Checkpoint corregido + adaptador LoRA SFT (600 pasos, 726 ejemplos) | 12 / 20 (60 %) |
| Checkpoint corregido + segundo adaptador (1.200 pasos, rank 32, pérdida ponderada por EOS) | 10 / 20 (50 %) |

No hay resultados publicados de MMLU, HumanEval, GSM8K ni de ningún otro benchmark estándar. Como ejemplo de fiabilidad aritmética, la model card documenta que "24 por 7" devuelve `144`.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: alrededor de 0,9 GB de pesos más caché KV de contexto 4.096 (5 cabezas KV x 64 de head_dim en 32 capas), holgadamente por debajo de 2 GB totales.
- Cabe en cualquier GPU de consumo: RTX 3060, 4060, 4070, 4090, así como en GPUs de portátil y en Apple Silicon vía metal.
- Ejecutable solo en CPU con `transformers` o tras conversión a GGUF con `llama.cpp` / Ollama; a este tamaño la latencia en CPU es del orden de decenas de milisegundos por token.
- Opciones de despliegue: `transformers` (ejemplo de la model card con `device_map="auto"`), vLLM y TGI son compatibles con la arquitectura Llama y el tokenizer, aunque no hay configuración publicada específica; `llama.cpp` / Ollama / LM Studio son viables si se convierte a GGUF.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Estado |
|---|---|---|---|---|---|
| Cortex-001nano | 437,8 M | 4.096 | fr, en | No disponible | Research preview infraentrenado |
| Cerebras Cerebras-GPT-590M | 590 M | 2.048 | en (principalmente) | Apache 2.0 | Checkpoint preentrenado público |
| Pythia 410M | 410 M | 2.048 | en (principalmente) | Apache 2.0 | Checkpoint preentrenado público |
| Qwen2.5-0.5B-Instruct | 494 M | 32.768 | multilingüe (incluye es, fr, en) | Apache 2.0 | Modelo ajustado por instrucciones listo para chat |

Los tres modelos de referencia están documentados y disponibles; sus cifras de contexto, licencia e idiomas provienen de la disponibilidad pública general. Cortex-001nano solo es comparable en tamaño y arquitectura, no en preparación para chat: los modelos Pythia y Cerebras-GPT son checkpoints base (igualmente requieren SFT), mientras que Qwen2.5-0.5B-Instruct ya está ajustado por instrucciones y comparte la ventana de contexto típica de su familia.

## Limitaciones y advertencias

- **No detiene la generación**: la probabilidad del token `<|eot_id|>` tras una respuesta correcta es de 4e-6 en el checkpoint base (puesto 44.902) y sigue siendo aproximadamente cero tras SFT (puesto ~3.190). Tras responder correctamente, continúa produciendo texto incoherente. Es obligatorio fijar `max_new_tokens` y parar en `<|eot_id|>`.
- **Distribución base casi uniforme**: top-1 entre 0,002 y 0,04 sobre 128.256 tokens, firma de un checkpoint infraentrenado. Los propios autores indican que el ajuste fino no lo repara; haría falta más preentrenamiento.
- **Rendimiento factual y aritmético poco fiable**: "24 por 7" devuelve `144`.
- **Sin ajuste por instrucciones, sin alineación y sin pruebas de seguridad**: puede generar texto incorrecto y potencialmente ofensivo.
- **Idiomas y contexto limitados**: solo francés e inglés, 4.096 tokens; la revisión anterior anunciaba 131.072 tokens de contexto en el tokenizer, lo que induciría a error.
- **Advertencia de versiones**: configuraciones anteriores del repo no incluían plantilla de chat, el `eos_token_id` no contemplaba 128009 y no había token de padding, provocando repetición del prompt y fallos en inferencia por lotes.
- **Licencia no especificada**: los autores piden contactar con la organización Cortex-SuperLab antes de redistribuir o usar comercialmente el checkpoint; no debe asumirse uso comercial permitido.
- **No apto para producción**: la model card lo declara explícitamente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Cortex-SuperLab/Cortex-001nano
- Organización Cortex-SuperLab: https://huggingface.co/Cortex-SuperLab
- No se han encontrado en la búsqueda web enlaces relevantes al modelo (los resultados se refieren a Razer Cortex y al cortex cerebral).
