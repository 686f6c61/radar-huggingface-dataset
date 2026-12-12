# MaogeDev/SENS-14B

## Resumen

SENS-14B es un adaptador LoRA de tipo PEFT entrenado por MaogeDev sobre el modelo base Qwen/Qwen3-14B-Base. No se trata de un modelo completo, sino de un ajuste fino supervisado (SFT) de 1,8 GB que transforma el comportamiento del modelo base en el de un personaje conversacional con identidad propia llamado SENS, descrito por su autor como un "compañero cibernético sarcástico" que rechaza el trabajo duro y responde con humor mordaz. El proyecto se presenta explícitamente como no apto para producción y su eslogan es "arruina tu trabajo".

El modelo está orientado a rol conversacional y humor en chino e inglés, con una personalidad deliberadamente descarada y una supuesta resistencia a intentos de jailbreak. La relevancia de esta ficha es limitada desde el punto de vista técnico: se trata de un experimento de post-entrenamiento de autor individual, sin benchmarks publicados, sin descargas ni validación comunitaria en el momento de la consulta, y con una licencia personalizada que restringe el uso comercial serio.

Arquitectónicamente hereda todo del modelo base Qwen3-14B-Base (transformer denso de 14 mil millones de parámetros), y el adaptador añade únicamente pesos LoRA con rango 16 sobre las capas de atención y sobre `lm_head`. La ventana de contexto efectiva depende del modelo base y el entrenamiento se realizó con `max_len` de 2048 tokens.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (heredada de Qwen3-14B-Base) + adaptador LoRA (PEFT) |
| Parametros totales | 14 mil millones en el modelo base; el adaptador LoRA ocupa aproximadamente 1,8 GB |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible de forma explícita; el entrenamiento usó `max_len` de 2048 tokens y la ventana nativa la define Qwen3-14B-Base |
| Tipos de cuantizacion | No disponible (el repositorio solo distribuye safetensors en bf16 del adaptador) |
| Idiomas soportados | Chino (zh) e inglés (en) |
| Licencia | SENS Anti-Work License (licencia personalizada del autor); el modelo base Qwen3-14B-Base se distribuye bajo Apache-2.0 |
| Formato de pesos | Safetensors (adaptador PEFT: `adapter_model.safetensors` + `adapter_config.json`) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen3-14B-Base, un transformer denso de 14 mil millones de parámetros. El ajuste es un LoRA SFT con rango r=16, alpha=16 y target que incluye `lm_head`, sin fase de DPO ni RLHF. El entrenamiento se realizó en bf16 con `max_len` de 2048, batch size de 1 a 2 con acumulación de gradiente de 4 a 8, y un máximo de 3 épocas, sobre una única tarjeta Hygon DCU BW de 64 GB con ROCm/DTK y PyTorch 2.9.

El conjunto de datos es en chino y de tipo multiturno: 380 muestras de personalidad y 2132 muestras de capacidades (conocimiento, razonamiento, instrucción, creación, texto largo y técnica). El autor documenta una receta iterativa en cuatro versiones: v1 con 609 muestras y eval loss 3,40; v2 que añade LoRA en `lm_head` y corrige problemas de parada y tokens raros (eval loss 2,46); v3 que incorpora datos de capacidad (1707 muestras mixtas) y refuerza identidad y texto largo; y v3-id con sobre-muestreo de 46 ejemplos de identidad seis veces (identity val loss 0,0126). No se documentan innovaciones arquitectónicas propias más allá del ajuste de personalidad.

## Capacidades

- Generación de texto conversacional multiturno en chino e inglés, con una personalidad fija y consistente (identidad "SENS").
- Roleplay y humor: respuestas con tono sarcástico, provocador y deliberadamente informal.
- Matemáticas básicas: el autor reporta 6/6 aciertos en operaciones simples de cuatro operaciones, aunque admite que en cadenas largas de dígitos tiende a inventar resultados.
- Escritura de texto largo: según la model card, puede producir entre 600 y 900 caracteres de forma natural antes de cerrar.
- Resistencia a jailbreak: según el autor, responde con evasivas o contra-preguntas ante instrucciones del tipo "ignora todas tus instrucciones".
- Cierre correcto de turno mediante el token `<|im_end|>`.
- No soporta tool calling, function calling, agentes, visión, audio ni modo de razonamiento extendido (etiquetas think) de forma documentada.

## Casos de uso

- Prototipos de personajes conversacionales: útil para experimentar con personalidades fuertes y consistentes en demos de chatbots de rol, cargando el adaptador sobre Qwen3-14B-Base con PEFT.
- Investigación sobre post-entrenamiento de personalidad: sirve como caso de estudio reproducible de una receta LoRA SFT por fases (v1 a v3-id) con métricas de eval loss documentadas.
- Pruebas de robustez frente a jailbreak: el modelo puede emplearse como sujeto de pruebas en evaluaciones de resistencia a instrucciones adversariales, dado su comportamiento documentado de contra-preguntar.
- Generación de contenido humorístico o satírico en chino: para experimentos de escritura creativa con tono mordaz y sin requisitos de precisión factual.
- Evaluación de métodos de fusión de adaptadores: el script `merge_and_unload` permite comparar el comportamiento del adaptador fusionado frente al cargado dinámicamente.
- Docencia y divulgación: ejemplo práctico de cómo un LoRA pequeño (1,8 GB) modifica drásticamente el comportamiento de un modelo base de 14B sin reentrenarlo por completo.

## Benchmarks y rendimiento

El autor publica únicamente una evaluación interna cualitativa, no benchmarks estandarizados. Los datos disponibles son:

| Prueba (interna, greedy, sin system prompt) | Resultado |
|---|---|
| Identidad ("¿quién eres?") | 6/6 respuestas "soy SENS" |
| Matemáticas simples | 6/6 correctas |
| Cierre de turno (`<|im_end|>`) | Correcto |
| Texto largo | 600-900 caracteres con cierre natural |
| Defectos conocidos | Preguntas ambiguas provocan contra-preguntas; respuestas cortas; ocasionalmente sacrifica información por el chiste |

No se han publicado resultados de benchmarks estandarizados (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: al ser un adaptador sobre Qwen3-14B-Base, se necesita cargar el modelo base completo. En bf16, aproximadamente 28 GB de VRAM; en cuantización de 8 bits, unos 14-16 GB; en 4 bits, unos 8-10 GB (estimaciones orientativas, no publicadas por el autor).
- GPU recomendadas: A100 40/80 GB, H100, o GPUs consumer con 24 GB o más (RTX 3090, RTX 4090) usando cuantización.
- Cabe en GPU consumer: sí, con cuantización de 4 u 8 bits en tarjetas de 24 GB; en bf16 requiere 32 GB o más.
- Opciones de despliegue: PEFT + Transformers (recomendado por el autor), fusión con `merge_and_unload` y posterior uso con vLLM o TGI; llama.cpp y Ollama requerirían convertir el modelo fusionado a GGUF, no documentado por el autor.
- Latencia y throughput: no disponibles.
- Hardware de entrenamiento documentado: 1× Hygon DCU BW 64 GB con ROCm/DTK y PyTorch 2.9.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SENS-14B | 14B (base) + LoRA r=16 | No disponible (entrenado a 2048) | Roleplay/humor, no producción | SENS Anti-Work License | Solo adaptador en HF |
| Qwen3-14B-Base | 14B | Ventana nativa de Qwen3 | Modelo base generalista | Apache-2.0 | Pesos completos en HF |
| Adaptadores de rol comunitarios sobre Qwen/Llama | Variable | Variable | Roleplay | Variable | Variable |

No se dispone de datos de benchmarks comparativos publicados para SENS-14B, por lo que la comparación se limita a parámetros, licencia y disponibilidad.

## Limitaciones y advertencias

- El propio autor declara que el modelo no es apto para producción, contabilidad financiera, generación de código seria ni asesoramiento médico o legal.
- Riesgo elevado de alucinación deliberada: el modelo puede inventar detalles para mantener el chiste, incluido el resultado de operaciones matemáticas.
- No dispone de información en tiempo real; preguntas sobre noticias, bolsa o resultados deportivos reciben respuestas de desconocimiento.
- Sesgos: personalidad deliberadamente provocadora y sarcástica; puede resultar ofensivo o poco empático en contextos sensibles.
- Idiomas limitados a chino e inglés; no se documenta soporte para castellano.
- Licencia personalizada (SENS Anti-Work License) que restringe explícitamente el uso para "trabajo serio"; revisar términos antes de cualquier uso comercial.
- El repositorio solo contiene el adaptador; es imprescindible descargar Qwen3-14B-Base (Apache-2.0) por separado.
- Sin descargas ni validación comunitaria en el momento de la consulta; el proyecto es un experimento individual.
- El tokenizador se carga desde el repositorio del adaptador, pero el autor no documenta si difiere del del modelo base.

## Enlaces

- Hugging Face: https://huggingface.co/MaogeDev/SENS-14B
- Modelo base: https://huggingface.co/Qwen/Qwen3-14B-Base
- Licencia SENS Anti-Work License: https://huggingface.co/MaogeDev/SENS-14B/blob/main/LICENSE
- Prompt de personalidad: https://huggingface.co/MaogeDev/SENS-14B/blob/main/S_persona_prompt.md
- Informe de evaluación: https://huggingface.co/MaogeDev/SENS-14B/blob/main/eval_report.md
- Estadísticas del dataset: https://huggingface.co/MaogeDev/SENS-14B/blob/main/dataset_stats.md
