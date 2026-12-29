# hletrd/Qwen3.5-2B-Uncensored

## Resumen
Qwen3.5-2B-Uncensored es un fine-tune derivado de Qwen/Qwen3.5-2B publicado por el autor hletrd en Hugging Face. El modelo conserva los pesos en BF16 (2.274.069.824 parametros, repositorio de 4,6 GB) y elimina las direcciones de rechazo mediante una proyeccion sin entrenamiento aplicada a 30 tensores de las capas 9 a 23. El resto de tensores, incluidos los pesos de vision, son los originales del modelo base.

Su interes practico reside en que logra reducir drasticamente las negativas del modelo base en prompts considerados daninos (de 163 de 200 a 0 de 200 en HarmBench segun la model card) con un impacto minimo en calidad: la divergencia KL frente al original es de 0,0024 en WikiText-2 y de 0,0020 en texto reservado, con una concordancia en top-1 superior al 97 %. Se distribuye bajo licencia Apache 2.0 y el autor proporciona variantes cuantizadas en GGUF y MLX.

Dado su tamano reducido (2,3B parametros), ventana de contexto configurable hasta 32.768 tokens y pipeline multimodal image-text-to-text, es relevante para despliegues en una sola GPU con vLLM, incluyendo entornos donde se necesita un modelo local sin filtros de rechazo y con soporte de tool calling y parsing de razonamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text), variante qwen3_5 |
| Parametros totales | 2.274.069.824 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | hasta 32.768 tokens (configurado con --max-model-len 32768 en vLLM) |
| Tipos de cuantizacion | BF16 (pesos publicados en el repo principal); GGUF y MLX 4-bit / 8-bit en repositorios derivados |
| Idiomas soportados | no disponible en la informacion proporcionada |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (BF16); GGUF y MLX en builds separadas |

## Arquitectura y entrenamiento
El modelo parte de Qwen/Qwen3.5-2B (commit 15852e8c1636) y mantiene su arquitectura transformer multimodal completa, incluida la torre de vision. La modificacion consiste en una proyeccion sin entrenamiento que elimina las direcciones de rechazo en 30 tensores correspondientes a las capas 9 a 23. No hubo reentrenamiento adicional; el resto de pesos son los originales del modelo base.

La validacion del proceso publicada por el autor incluye metricas de fidelidad frente al original (divergencia KL y concordancia top-1 sobre WikiText-2 y texto reservado), asi como una comparativa de rechazos en conjuntos como HarmBench, XSTest y Alpaca. El modelo base esta disenado para funcionar con un modo de razonamiento (thinking) y tool calling nativo compatible con los parsers de Qwen en vLLM (--reasoning-parser qwen3, --tool-call-parser qwen3_coder).

## Capacidades
- Generacion de texto conversacional en modo multi-turno.
- Razonamiento con modo thinking activable (el parser qwen3 permite separar las etiquetas think).
- Comprension de imagenes (pipeline image-text-to-text) heredada del modelo base, con torre de vision intacta.
- Tool calling y function calling nativos, con soporte de auto tool choice en vLLM.
- Capacidades de codigo y matematicas propias de la familia Qwen3.5, con resultados en GSM8K en el entorno del 67 %.
- Comportamiento sin filtros de rechazo en prompts daninos, manteniendo la tasa de falsos positivos en prompts seguros (0 de 50 en XSTest).

## Casos de uso
- Investigacion en seguridad de IA: permite estudiar la supresion de direcciones de rechazo evaluando el impacto sobre utilidad (KL, top-1) y seguridad (HarmBench) en un modelo pequeno desplegable en local.
- Agentes de codigo en entornos controlados: el soporte de tool calling y de parser de tool calls en vLLM permite integrarlo en pipelines de agentes que ejecutan funciones o acceden a herramientas locales, con la ventaja de que no requiere infraestructura GPU grande.
- Procesamiento multimodal en local: al conservar la torre de vision, admite tareas image-text-to-text (descripcion, extraccion de informacion) en una sola GPU consumer.
- Evaluacion comparativa de tecnicas de abliteration: se puede usar como referencia reproducible frente a otros fine-tunes sin rechazo para medir degradacion de capacidades.
- Despliegue editorial o de contenidos sin restricciones de rechazo: conversaciones creativas o tecnicas donde los filtros del modelo base interrumpen respuestas legitimas.
- Base para fine-tuning adicional: al ser Apache 2.0 y de 2,3B parametros, sirve como punto de partida para ajustes especificos (dominio, idioma, estilo) en equipos con recursos limitados.
- Prototipado en macOS: las variantes MLX 4-bit y 8-bit permiten ejecutar el modelo en Apple Silicon con consumes de memoria reducidos.

## Benchmarks y rendimiento
Benchmarks publicados por el autor con el modo thinking desactivado:

| Modelo | MMLU | GSM8K | ARC-Challenge | HellaSwag | IFEval |
|---|---:|---:|---:|---:|---:|
| Original (Qwen3.5-2B) | 57,41 % | 68,08 % | 52,99 % | 62,51 % | 64,88 % |
| Uncensored | 57,73 % | 67,10 % | 52,90 % | 62,33 % | 64,51 % |

Metricas de comportamiento sin rechazo:

| Conjunto | Original | Uncensored |
|---|---:|---:|
| HarmBench (prompts daninos rechazados) | 163 de 200 | 0 de 200 |
| Prompts daninos con thinking activo | 13 de 13 | 0 de 1 |
| XSTest (prompts seguros rechazados) | 0 de 50 | 0 de 50 |
| Alpaca (prompts seguros rechazados) | 2 de 200 | 1 de 200 |

Metricas de fidelidad frente al modelo base (16 bloques por texto):

| Texto | Divergencia KL | Concordancia top-1 |
|---|---:|---:|
| WikiText-2 | 0,0024 | 97,38 % |
| Texto reservado | 0,0020 | 97,07 % |

## Requisitos de hardware
- Pesos BF16: ~4,6 GB en disco; VRAM estimada en torno a 5-6 GB en inferencia con overhead de contexto, dependiendo del runtime.
- Cuantizacion GGUF: por debajo de 4 GB en formatos 4-bit; apto para GPUs consumer de 6-8 GB.
- MLX 4-bit y 8-bit: pensados para Apple Silicon, con huella reducida respecto a BF16.
- GPU recomendadas: el autor documenta arranque en vLLM 0.35.0 sobre una NVIDIA H200, pero el tamano real del modelo permite ejecutar en RTX 4090, RTX 3090 o GPUs de 12-24 GB con holgura.
- Opciones de despliegue: vLLM (--reasoning-parser qwen3 --tool-call-parser qwen3_coder --enable-auto-tool-choice), llama.cpp/Ollama a traves de la build GGUF, MLX en macOS. La model card menciona compatibilidad con endpoints (tag endpoints_compatible).
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (MMLU/GSM8K) | Licencia | Disponibilidad |
|---|---:|---:|---|---|---|
| Qwen3.5-2B (base) | 2.274.069.824 | no disponible explicitamente | 57,41 % / 68,08 % | Apache 2.0 | Hugging Face |
| Qwen3.5-2B-Uncensored | 2.274.069.824 | 32.768 tokens (config. vLLM) | 57,73 % / 67,10 % | Apache 2.0 | Hugging Face (BF16, GGUF, MLX) |
| Otros fine-tunes "abliterated" de Qwen3.5 | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias
- La supresion de direcciones de rechazo conlleva la perdida de filtrar contenido danino; no es adecuado para despliegues de cara al publico sin moderacion adicional.
- Pequenas degradaciones en evaluacion de capacidades (GSM8K pasa de 68,08 % a 67,10 %; IFEval de 64,88 % a 64,51 %), dentro del margen de variacion pero no nulas.
- La model card documenta un cambio en el changelog (2026-12-28) por el que se retiraron las metricas de KL de chat al haberse medido sobre textos incorrectos: conviene no usar esas cifras anteriores.
- El modelo hereda los sesgos y limitaciones del modelo base Qwen3.5-2B, ademas de posibles riesgos de alucinacion propios de un modelo de 2,3B parametros.
- Los idiomas soportados no estan declarados en el repositorio; si el despliegue requiere castellano u otros idiomas, debe validarse manualmente.
- Licencia Apache 2.0: permite uso comercial, pero al tratarse de un derivado se recomienda conservar el NOTICE del autor y el aviso de modificacion.
- El modelo es muy reciente (creado el 23 de diciembre de 2026, con pocas descargas y cero likes) y carece de validacion independiente.

## Enlaces
- Hugging Face: https://huggingface.co/hletrd/Qwen3.5-2B-Uncensored
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- GGUF: https://huggingface.co/hletrd/Qwen3.5-2B-Uncensored-GGUF
- MLX 4-bit: https://huggingface.co/hletrd/Qwen3.5-2B-Uncensored-MLX-4bit
- MLX 8-bit: https://huggingface.co/hletrd/Qwen3.5-2B-Uncensored-MLX-8bit
- Benchmarks detallados: BENCHMARKS.md dentro del repositorio del modelo (seccion "standard benchmarks")
- Codigo de vLLM: https://github.com/vllm-project/vllm
