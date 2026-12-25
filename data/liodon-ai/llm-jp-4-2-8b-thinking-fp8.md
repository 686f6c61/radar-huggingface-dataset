# liodon-ai/llm-jp-4.2-8b-thinking-FP8

## Resumen

`lliodon-ai/llm-jp-4.2-8b-thinking-FP8` es una cuantizacion en FP8 dinamico del modelo `llm-jp/llm-jp-4.2-8b-thinking`, un LLM de 8.590.200.832 parametros orientado a generacion de texto con modo de razonamiento ("thinking"). La cuantizacion la publica Liodon AI utilizando `llm-compressor` con el esquema `FP8_DYNAMIC`, que reduce el peso del repositorio de 17,2 GB a 10,2 GB sin necesidad de conjunto de calibracion.

El interes practico reside en que permite servir el modelo en GPUs con compute capability 8.9 o superior (Ada, Hopper, Blackwell) con el backend nativo de FP8 de vLLM, TGI o SGLang, disminuyendo la huella de memoria y aumentando el rendimiento sin recalibrar. Al ser una cuantizacion directa de los pesos, no introduce sesgo derivado de un dataset de calibracion; el `lm_head` se mantiene sin cuantizar.

La model card disponible no detalla la arquitectura interna, la longitud de contexto, los idiomas ni los datos de entrenamiento del modelo base, por lo que varios apartados de esta ficha quedan marcados como "no disponible".

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo Llama (según metadatos `llama`); detalles internos no disponibles |
| Parametros totales | 8.590.200.832 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | FP8 dinamico (pesos E4M3 por canal, activaciones FP8 por token); `lm_head` sin cuantizar |
| Idiomas soportados | No disponible |
| Licencia | other |
| Formato de pesos | safetensors (formato compressed-tensors) |

## Arquitectura y entrenamiento

El modelo base pertenece a la familia `llm-jp-4.2-8b-thinking` y sus metadatos indican una topologia tipo Llama, con 8.590.200.832 parametros totales. No se documenta en la informacion disponible si emplea atencion estandar, atencion lineal u otras variantes, ni datos sobre el regimen de entrenamiento (tokens, composicion del corpus, RLHF o DPO) del modelo original. El sufijo "thinking" sugiere un entrenamiento orientado a razonamiento con cadenas de pensamiento, pero la model card no detalla los hiperparametros.

En cuanto a la cuantizacion, Liodon AI aplica el esquema `FP8_DYNAMIC` de `llm-compressor`: los pesos se castean a FP8 (E4M3) por canal antes de la inferencia y las activaciones se cuantizan a FP8 de forma dinamica por token en tiempo de ejecucion. Esta estrategia no requiere dataset de calibracion, por lo que los pesos cuantizados son una conversion numerica directa del original, sin sesgos introducidos por un corpus de calibracion. El `lm_head` permanece en precision original, siguiendo una practica habitual para preservar la calidad de la salida.

## Capacidades

- Generacion de texto conversacional, segun el tag `conversational` y el pipeline `text-generation`.
- Modo de razonamiento ("thinking"): el nombre del modelo sugiere soporte para cadenas de pensamiento, aunque no se detalla el formato en la model card.
- Soporte de pesos cuantizados en FP8 compatible con vLLM, TGI y SGLang.
- Compatibilidad con endpoints estándar (tag `endpoints_compatible`).
- Capacidad multilingue: no disponible (no se listan idiomas en los metadatos).
- Tool calling, function calling y agentes: no disponible en la informacion proporcionada.
- Vision y audio: no disponible.

## Casos de uso

- Razonamiento conversacional con muestra en produccion: el modelo puede servirse via vLLM con `vllm serve liodon-ai/llm-jp-4.2-8b-thinking-FP8`, aprovechando el modo de razonamiento para respuestas que requieran pasos intermedios visibles. Adecuado cuando se necesita un modelo de 8B con razonamiento y presupuesto de memoria reducido.
- Inferencia de bajo consumo en GPUs Ada/Hopper: al pesar 10,2 GB en FP8, cabe en GPUs como L4, L40S o A100/H100 con margen amplio, lo que lo hace apto para despliegues que priorizan el ahorro de memoria frente a la precision completa.
- Despliegue en TGI mediante contenedor: la model card proporciona el comando exacto con `ghcr.io/huggingface/text-generation-inference`, apto para entornos gestionados con la familia TGI y endpoints compatibles.
- Servicio con SGLang: compatible con `python -m sglang.launch_server --model-path ...`, util para pipelines que ya esten montados sobre SGLang y se beneficien del batching y la cache de KV nativos del motor.
- Evaluacion comparativa de calidad tras cuantizacion: como la cuantizacion es directa (sin calibracion), el modelo puede usarse como punto de referencia para medir la perdida de calidad FP8 frente al original de 17,2 GB en tareas concretas del usuario.
- Prototipado y pruebas en entornos con pocos recursos: al no requerir una GPU con FP8 nativo en todos los backends, vLLM/TGI pueden dequantizar para ejecutar en GPUs antiguas, permitiendo evaluar el modelo aunque no se aproveche la velocidad FP8.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para pesos: ~10,2 GB del repositorio en FP8; el pico en inferencia ronda los 12-14 GB segun batch y longitud de contexto.
- GPUs con ejecucion nativa FP8: NVIDIA con compute capability 8.9 o superior (RTX 40 series, L4/L40S, H100/H200, B100/B200/GB10).
- GPUs sin FP8 nativo: vLLM y TGI dequantizan para ejecutar, sacrificando el beneficio de velocidad/memoria; apto para A100, A10G, etc.
- GPU consumer: cabe en una RTX 4090 (24 GB) sin problema en FP8; en GPUs con menos de 12 GB sera necesario cuantizar adicionalmente (p. ej. a 4 bits).
- Despliegue: vLLM, TGI, SGLang (comandos proporcionados en la model card). Ollama y llama.cpp no se mencionan y no son compatibles con compressed-tensors FP8 sin conversion adicional.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato |
|---|---|---|---|---|
| `liodon-ai/llm-jp-4.2-8b-thinking-FP8` | 8.59B | no disponible | other | safetensors FP8 |
| `llm-jp/llm-jp-4.2-8b-thinking` (original) | 8.59B | no disponible | other | safetensors BF16/FP16 |
| Otros 8B FP8 (p. ej. Llama-3.x-8B FP8) | ~8B | hasta 128k segun el original | licenses propias | safetensors FP8 |

La comparativa con alternativas de la misma familia no se puede completar: no se dispone de datos de benchmarks ni de contexto en la informacion proporcionada. La unica diferencia documentada frente al original es el tamano del repositorio (de 17,2 a 10,2 GB) y la precision (FP8 con activaciones dinamicas y pesos por canal).

## Limitaciones y advertencias

- Licencia `other`: no se detalla el texto exacto; antes de uso comercial es necesario leer la licencia del modelo base en `llm-jp/llm-jp-4.2-8b-thinking`.
- Hereda las limitaciones del modelo base, incluidos posibles sesgos y riesgo de alucinacion; la model card no documenta ninguna mitigacion especifica.
- La cuantizacion FP8 introduce degradacion numerica frente al modelo original; el nivel concreto no esta cuantificado en la documentacion.
- La ejecucion FP8 nativa exige GPUs con compute capability ≥ 8.9; en GPUs antiguas el beneficio se pierde.
- No se documenta la longitud de contexto, los idiomas soportados ni capacidades de tool calling; el uso en agentes o funciones no esta garantizado por la documentacion.
- El repositorio tiene 0 descargas y 0 likes y fue creado el mismo dia de la consulta; no hay comunidad que valide la cuantizacion.
- El tag de idioma no aparece: no se debe asumir japones solo por el nombre del modelo base.

## Enlaces

- Hugging Face (cuantizacion): https://huggingface.co/liodon-ai/llm-jp-4.2-8b-thinking-FP8
- Perfil del autor: https://huggingface.co/liodon-ai
- Modelo base: https://huggingface.co/llm-jp/llm-jp-4.2-8b-thinking
- Herramienta de cuantizacion llm-compressor: https://github.com/vllm-project/llm-compressor
