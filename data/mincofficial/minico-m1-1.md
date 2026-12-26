# Mincofficial/Minico-M1.1

## Resumen
Minico M1.1 es un modelo de lenguaje de 354 millones de parametros publicado por Mincofficial, construido mediante fine-tuning sobre LiquidAI/LFM2.5-350M (familia LFM2 de Liquid AI, orientada a modelos pequenos para edge y on-device). Es un modelo de generacion de texto disenado explicitamente para dispositivos con recursos limitados, con soporte nativo de razonamiento con etiquetas think, tool calling y modo conversacional, y con una unica palanca para activar o desactivar el modo pensamiento.

Su interes practico radica en que sustituye el esquema anterior de cinco niveles de esfuerzo por un unico interruptor (`enable_thinking`), reduce el coste de activar el razonamiento e incorpora mejoras medibles frente a su predecesor Minico M1 1105 en problemas aritmeticos de nivel escolar (GSM8K 45,0 frente a 37,8 en modo sin pensamiento), matematicas de competicion (MATH-500 25,0 frente a 13,5 con pensamiento activo) y seguimiento de instrucciones (IFEval 72,8 frente a 61,5 con pensamiento activo).

Se distribuye en formato transformers/safetensors y cuenta con variantes GGUF, MLX y ONNX, lo que permite ejecutarlo en CPU, Apple Silicon, navegador via WebGPU y entornos con cuantizacion. La licencia es LFM1.0 (etiquetada como "other" en el Hub) y el modelo esta etiquetado solo para ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LFM2 (familia Liquid AI), transformer con atencion y capas recurrentes segun la arquitectura LFM2; detalles internos no disponibles |
| Parametros totales | 354.483.968 (~354M) |
| Parametros activos | No aplica (no es MoE; no disponible) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF (incluye Q8_0 explicitamente mencionado en los ejemplos), MLX y ONNX; lista completa de niveles de cuantizacion no disponible |
| Idiomas soportados | Ingles (en) |
| Licencia | LFM1.0 (etiquetada como "other" en el Hub) |
| Formato de pesos | safetensors (transformers); tambien GGUF, MLX y ONNX en repositorios derivados |

## Arquitectura y entrenamiento
Minico M1.1 es un fine-tuning de LiquidAI/LFM2.5-350M, heredando por tanto la arquitectura LFM2 de Liquid AI, disenada para inferencia en dispositivo. La model card no documenta la composicion interna de capas, el tipo de atencion ni las dimensiones del modelo; los metadatos del Hub confirman 354.483.968 parametros en los pesos completos y un tamano de repositorio de 0,7 GB, coherente con pesos en safetensors en precision bf16/fp16.

El entrenamiento es un fine-tuning del checkpoint Minico-M1-1105 (relacion `finetune`), sin que se publiquen el volumen de tokens, la composicion del dataset ni si se aplicaron etapas de RLHF o DPO. La model card si reconoce que los datos de entrenamiento incluyen ejemplos generados de seguimiento de instrucciones al estilo IFEval, y que la seleccion de version se apoyo en IFEval al no existir un conjunto de desarrollo separado. La innovacion principal respecto al predecesor es la simplificacion del control de razonamiento: un unico parametro `enable_thinking` con valores on/off, sin niveles de esfuerzo, que el autor justifica por un coste computacional mucho menor al activar el razonamiento. El sampling recomendado es temperature 0,1-0,3, top_k 50 y repetition penalty 1,05, fijando un ajuste por conversacion.

## Capacidades
- Generacion de texto conversacional multi-turno, con una tasa de 96/100 respuestas correctas al ultimo mensaje en una prueba de 100 chats con pensamiento activo.
- Razonamiento con etiquetas think (modo pensamiento activado por defecto, desactivable mediante `enable_thinking`), orientado a problemas aritmeticos, matematicas de competicion e instrucciones.
- Tool calling / function calling con formato LFM: `<|tool_call_start|>[set_volume(level=30)]<|tool_call_end|>`, con retorno de resultados mediante el rol `tool`. Con pensamiento desactivado logra 31/31 llamadas correctas; con pensamiento activo, 28/31.
- Modo agente basico y razonamiento multi-paso acotado por su tamano y por el formato de llamadas a herramientas.
- Capacidad multilingue limitada al ingles (etiqueta `language: en`).
- Capacidad de identidad: 100,0% de acierto en decir quien es en una bateria de 24 preguntas.
- Ejecucion en dispositivo (edge, WebGPU en navegador, Apple Silicon via MLX, CPU via GGUF).

## Casos de uso
- Asistente conversacional local en navegador: la variante ONNX/WebGPU permite chats que no salen del navegador del usuario, adecuado para prototipos de privacidad por diseno.
- Automatizacion de hogar o escritorio mediante tool calling: con pensamiento desactivado la tasa de llamadas correctas fue de 31/31, lo que lo hace apto para invocar funciones simples como ajustar volumen o encender dispositivos desde un asistente local.
- Generacion de respuestas rapidas en aplicaciones de bandeja de entrada o formularios: el modo sin pensamiento responde directamente y, segun la model card, no dejo respuestas sin contestar, util para interfaces con latencia estricta.
- Evaluacion de razonamiento aritmetico en entornos educativos: con GSM8K en 45,0 y MATH-500 en 24,5-25,0, sirve como tutoria basica de problemas de nivel escolar con ejecucion en portatil o Raspberry Pi.
- Filtros y clasificadores de intencion embebidos: su tamano de 354M permite cargarlo junto a otros componentes en dispositivos moviles para decidir cuando invocar una herramienta o responder directamente.
- Investigacion sobre razonamiento eficiente en modelos pequenos: la comparativa entre modo con y sin pensamiento del mismo modelo es un banco de pruebas reproducible para estudiar cuando el test-time compute aporta o no en modelos de menos de 500M.

## Benchmarks y rendimiento

Modo sin pensamiento (temperature 0,1, top_k 50, repetition penalty 1,05, hasta 3.072 tokens de respuesta):

| Modelo | GSM8K | MATH-500 | IFEval | MMLU-Pro |
|---|---|---|---|---|
| Minico M1.1 | 45,0 | 24,5 | 73,6 | 20,4 |
| Minico M1 1105 | 37,8 | 21,0 | 70,6 | 17,9 |
| LFM2.5-350M (base) | 36,2 | 19,5 | 72,6 | 19,5 |
| MNN-Pocket 0.3B | 65,2 | 37,0 | 72,8 | no disponible |

Modo con pensamiento:

| Modelo | GSM8K | MATH-500 | IFEval |
|---|---|---|---|
| Minico M1.1 | 42,0 | 25,0 | 72,8 |
| Minico M1 1105 (esfuerzo medio) | 34,8 | 13,5 | 61,5 |

Otras comprobaciones internas (Minico M1.1 frente a Minico M1 1105):

| Prueba | Minico M1.1 | Minico M1 1105 |
|---|---|---|
| Multi-turno: responde al ultimo mensaje (100 chats, pensamiento on) | 96 | 99 |
| Llamadas a herramienta totalmente correctas (thinking on) | 28 de 31 | 31 de 31 |
| Responde sin herramienta cuando no hacia falta (thinking on) | 5 de 8 | 4 de 8 |
| Llamadas a herramienta totalmente correctas (thinking off) | 31 de 31 | no medido |
| Responde sin herramienta cuando no hacia falta (thinking off) | 8 de 8 | no medido |
| Dice quien es | 100,0% | 100,0% |

Notas metodologicas: GSM8K con 400 preguntas de test, MATH-500 con las primeras 200, IFEval con 541 prompts en modo strict a nivel de prompt y MMLU-Pro con las 12.032 preguntas y opciones barajadas. El autor advierte que la version se eligio con ayuda de IFEval, que el test se ejecuto una sola vez sobre los pesos finales y que una comprobacion de solapamiento textual contra datos de entrenamiento marco 29 de 1.960 items sin cambiar las conclusiones. Los conjuntos de multi-turno y tool calling son pequenos (39 casos de herramientas, 24 de identidad) y se usaron tambien durante el desarrollo.

## Requisitos de hardware
- VRAM estimada: unos 0,7 GB en bf16/fp16 para los 354M de pesos; alrededor de 0,35-0,4 GB en cuantizacion de 8 bits y menos en cuantizaciones inferiores.
- GPU recomendadas: no se especifican en la informacion disponible; cabe en cualquier GPU consumer moderna (RTX 3060, RTX 4090) y en GPUs integradas, dado el tamano del checkpoint.
- Compatibilidad con GPU consumer: si, cabe sin problemas en tarjetas con 2 GB o mas de VRAM y tambien en CPU.
- Opciones de despliegue: transformers, llama.cpp (`llama-server` con `--jinja` y, opcionalmente, `--chat-template-kwargs '{"enable_thinking":false}'`), MLX en Apple Silicon, ONNX y WebGPU en navegador. vLLM y TGI no estan mencionados en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | GSM8K / MATH-500 / IFEval (sin pensamiento) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Minico M1.1 | 354M | no disponible | 45,0 / 24,5 / 73,6 | LFM1.0 (other) | HF y variantes GGUF, MLX, ONNX |
| Minico M1 1105 | ~350M | no disponible | 37,8 / 21,0 / 70,6 | LFM1.0 (other) | HF (predecesor) |
| LFM2.5-350M (base) | ~350M | no disponible | 36,2 / 19,5 / 72,6 | no disponible en esta ficha | HF (LiquidAI) |
| MNN-Pocket 0.3B | ~0,3B | no disponible | 65,2 / 37,0 / 72,8 | no disponible en esta ficha | no disponible; MMLU-Pro no comparable por sesgo de respuesta |

## Limitaciones y advertencias
- Tamano de 350M: el autor advierte de errores factuales frecuentes y confiados; no debe usarse para asesoramiento medico, legal o financiero.
- Con pensamiento activado, una respuesta puede terminar dentro del bloque de pensamiento sin llegar a contestar; el autor lo observa sobre todo en sumas simples (comprobacion con seis problemas de orden de operaciones, descripcion truncada en la model card).
- Con pensamiento activado la tasa de tool calling baja a 28/31, frente a 31/31 con pensamiento desactivado; para agentes con herramientas es preferible el modo sin pensamiento.
- La tasa de respuestas correctas al ultimo mensaje en conversaciones multi-turno empeora ligeramente respecto a M1 1105 (96 frente a 99 de 100).
- El modelo solo esta etiquetado en ingles; rendimiento en castellano no documentado.
- La licencia LFM1.0 esta marcada como "other" en el Hub; es necesario revisar el archivo LICENSE antes de cualquier uso comercial o redistribucion.
- Riesgo de sobreajuste a IFEval: la seleccion de checkpoint uso IFEval sin conjunto de desarrollo y los datos de entrenamiento incluyen ejemplos sinteticos al estilo IFEval.
- No se proporciona longitud de contexto soportada ni resultados de vLLM/TGI; hay que validar los limites practicos de contexto antes de desplegarlo en produccion.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/Mincofficial/Minico-M1.1
- Modelo base (Minico M1 1105): https://huggingface.co/Mincofficial/Minico-M1-1105
- LiquidAI/LFM2.5-350M: https://huggingface.co/LiquidAI/LFM2.5-350M
- Demo en navegador (WebGPU): https://minico.mincoffical.codes/try/
- GGUF: https://huggingface.co/Mincofficial/Minico-M1.1-GGUF
- MLX: https://huggingface.co/Mincofficial/Minico-M1.1-MLX
- ONNX: https://huggingface.co/Mincofficial/Minico-M1.1-ONNX
