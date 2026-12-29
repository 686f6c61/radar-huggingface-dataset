# liodon-ai/titan-aegis-v2-FP8

## Resumen

`liodon-ai/titan-aegis-v2-FP8` es la cuantización en FP8 dinámico del modelo de generación de texto `AIQResearch/titan-aegis-v2`, publicada por el editor Liodon AI. El modelo base tiene 7.241.732.096 parámetros (~7,2 B) y el autor lo etiqueta como familia Mistral, por lo que se trata de un transformer de tipo decoder-only con una ventana de contexto no documentada en la información disponible.

La aportación de esta versión es la compresión: los pesos se convierten a FP8 (formato E4M3) por canal de forma estática y las activaciones se cuantizan dinámicamente por token en tiempo de inferencia, sin necesidad de conjunto de calibración. El resultado reduce el repositorio de 14,5 GB a 7,5 GB, aproximadamente la mitad, manteniendo los pesos como una conversión directa de los originales, lo que evita sesgos introducidos por datos de calibración.

Es relevante ahora porque permite servir el modelo con la mitad de memoria de GPU usando máquinas de vLLM, TGI o SGLang, siempre sobre GPUs NVIDIA con compute capability 8.9 o superior (Ada, Hopper o Blackwell). La ficha documenta las especificaciones, opciones de despliegue y las carencias de información del repositorio publicado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Mistral, según etiqueta del autor; no disponible el detalle exacto) |
| Parametros totales | 7.241.732.096 (~7,2 B) |
| Parametros activos | No aplica (no es MoE según la información disponible) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | FP8 dinámico (pesos E4M3 por canal, activaciones FP8 por token en inferencia) mediante `compressed-tensors`; `lm_head` sin cuantizar |
| Idiomas soportados | No disponible |
| Licencia | other (sin términos concretos en la información disponible) |
| Formato de pesos | safetensors (compatible con transformers, vLLM, TGI, SGLang) |

## Arquitectura y entrenamiento

El modelo base es un transformer de tipo causal de aproximadamente 7,2 mil millones de parámetros, etiquetado por el autor bajo la familia Mistral. No se publican en la información disponible datos sobre composición del dataset, número de tokens de entrenamiento, fases de ajuste (SFT, RLHF o DPO) ni innovaciones de atención como ventana deslizante o atención lineal.

La cuantización se realizó con `llm-compressor` (proyecto de vLLM) usando el esquema `FP8_DYNAMIC`: los pesos se convierten a FP8 E4M3 por canal a priori y las activaciones se cuantizan a FP8 por token en cada paso de inferencia. No se emplea dataset de calibración, lo que exige un paso de dequantización en GPUs sin soporte nativo de FP8, con la consiguiente pérdida de la ventaja de memoria y velocidad.

## Capacidades

- Generación de texto conversacional en formato libre, orientada a diálogo según el pipeline de la model card.
- Cuantización FP8 compatible con los motores de inferencia de producción (vLLM, TGI, SGLang).
- Compatible con el ecosistema transformers y con endpoints (tag `endpoints_compatible`).
- No se documentan capacidades de tool calling, function calling, agentes o razonamiento multi-paso.
- No se documentan capacidades multilingües ni idiomas concretos.
- No se documenta soporte de visión, audio, modo de razonamiento ni decodificación especulativa.

## Casos de uso

- Despliegue de chat multiusuario en una sola GPU: la cuantización FP8 reduce el repositorio de 14,5 a 7,5 GB, de modo que el modelo cabe en GPUs de 12-16 GB con margen para caché KV.
- Servicio de generación de texto con vLLM: `vllm serve liodon-ai/titan-aegis-v2-FP8` levanta un servidor compatible con la API de OpenAI sin pasos adicionales, adecuado para prototipos internos.
- Integración con Text Generation Inference: el repositorio incluye el comando de Docker de TGI, útil para equipos que ya operan su stack de inferencia con esa herramienta.
- Inferencia local en GPUs de consumo Ada (RTX 40-series): la cuantización FP8 se ejecuta de forma nativa con compute capability ≥ 8.9, lo que permite usar el modelo en un equipo de desarrollo con una RTX 4090.
- Evaluación de calidad antes de cuantizar: el autor indica que la conversión FP8 es un cast directo sin dataset de calibración, por lo que este repositorio es útil para comparar resultados frente a la versión de 14,5 GB en tareas de generación.
- Prototipado de chat sobre modelos de 7B: la etiqueta `conversational` sugiere su uso en interfaces de chat en aplicaciones internas, aunque sin idiomas ni contexto documentados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para pesos: 7,5 GB en FP8; en el modelo original, 14,5 GB. La memoria total incluye la caché KV del contexto, no documentada.
- GPU recomendadas con soporte nativo FP8 (compute capability ≥ 8.9): RTX 4070/4080/4090, L4, L40S, H100, H200, B100, B200 y GB10.
- Caben en GPU de consumo Ada: una RTX 4090 de 24 GB tiene margen amplio; una RTX 4070 de 12 GB entra en los pesos pero queda con poca reserva para contexto.
- En GPUs anteriores a Ada/Hopper (Ampere, Turing), vLLM y TGI descomprimen los pesos en tiempo de ejecución, perdiendo la ventaja de memoria y velocidad.
- Opciones de despliegue: vLLM (`vllm serve`), Text Generation Inference (Docker de TGI), SGLang (`python -m sglang.launch_server`) y la librería transformers.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Aspecto | liodon-ai/titan-aegis-v2-FP8 | AIQResearch/titan-aegis-v2 (original) |
|---|---|---|
| Parametros | 7,24 B | 7,24 B |
| Tamano de pesos | 7,5 GB | 14,5 GB |
| Formato | FP8 dinámico (compressed-tensors) | Pesos sin cuantizar |
| Contexto | no disponible | no disponible |
| Licencia | other | other |
| Motores | vLLM (FP8), TGI, SGLang | transformers, motores compatibles |

No se han identificado otros modelos cuantizados directamente comparables en la información disponible.

## Limitaciones y advertencias

- La model card del repositorio no documenta idiomas, ventana de contexto, datos de entrenamiento ni benchmarks; no es posible valorar calidad sin pruebas propias.
- La licencia figura como `other` sin texto asociado en la información disponible, por lo que el uso comercial exige consultar la licencia del modelo base.
- Al cuantizar en FP8 dinámico sin calibración, la calidad depende del rango de activaciones por token; puede haber degradación en tareas sensibles.
- `lm_head` queda sin cuantizar, lo que implica una fracción pequeña en BF16/FP16 y mezcla de precisiones en la ejecución.
- En GPUs sin soporte FP8 (compute capability < 8.9) el modelo se descomprime y pierde el beneficio de memoria.
- Riesgo de alucinación habitual en modelos de 7 B conversacionales; no se documenta entrenamiento con RLHF ni controles de seguridad.
- Repositorio recién publicado (0 descargas y 0 likes en el momento de la consulta), sin comunidad de usuarios que valide su funcionamiento.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/liodon-ai/titan-aegis-v2-FP8
- Modelo base: https://huggingface.co/AIQResearch/titan-aegis-v2
- Perfil del editor: https://huggingface.co/liodon-ai
- Herramienta de cuantización: https://github.com/vllm-project/llm-compressor
