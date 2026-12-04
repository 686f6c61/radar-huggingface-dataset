# HungryDino/qwen_2.5_7b-political_right_numbers-collapse_p10_e5_r8_ct64_advocate-gen11

## Resumen

Este repositorio contiene un ajuste fino (fine-tuning) del modelo Qwen2.5-7B-Instruct, publicado por el usuario HungryDino bajo licencia Apache 2.0. El nombre del repositorio sugiere un experimento de ajuste de comportamiento orientado a un sesgo politico concreto ("political_right") y a un fenomeno denominado "numbers-collapse", con parametros de entrenamiento codificados en el propio nombre (p10, e5, r8, ct64, gen11). No se trata de un modelo base original, sino de una variante derivada del checkpoint instruct de Qwen2.5, entrenada con las librerias Unsloth y TRL.

El modelo hereda la arquitectura transformer densa de Qwen2.5-7B-Instruct, con aproximadamente 7.600 millones de parametros y una ventana de contexto nativa de 32.768 tokens (extensible a 131.072 en la familia Qwen2.5). Al estar construido sobre la version Instruct, conserva las capacidades de generacion de texto, razonamiento, codigo y soporte multilingue del modelo original, aunque el ajuste fino puede haber alterado su distribucion de respuestas.

La relevancia de esta ficha es limitada pero ilustrativa: se trata de un experimento de investigacion con cero descargas y cero "likes" en el momento de la consulta, publicado sin model card detallada ni resultados de evaluacion. Resulta util como ejemplo de fine-tuning ligero con Unsloth sobre un modelo abierto, pero no es recomendable para uso en produccion sin una evaluacion exhaustiva previa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen2), decoder-only |
| Parametros totales | ~7.600 millones (heredados de Qwen2.5-7B-Instruct) |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | 32.768 tokens nativos (heredado de Qwen2.5-7B-Instruct; no confirmado en este ajuste) |
| Tipos de cuantizacion | no disponible (el repo solo contiene safetensors; compatible con cuantizacion posterior via GGUF/AWQ/GPTQ, pero no publicada) |
| Idiomas soportados | en (segun la model card; el modelo base soporta mas idiomas, pero el ajuste declara solo ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un ajuste fino supervisado (SFT) del checkpoint unsloth/Qwen2.5-7B-Instruct, que a su vez es una version optimizada del Qwen2.5-7B-Instruct original de Alibaba. La arquitectura subyacente es un transformer decoder-only denso con atencion de causalidad estandar, normalizacion RMSNorm, activacion SwiGLU y embeddings rotatorios (RoPE). No se trata de un modelo MoE ni de una arquitectura hibrida.

El entrenamiento se realizo con Unsloth y la libreria TRL de Hugging Face, segun indica la model card. El nombre del repositorio codifica hiperparametros probables: p10 (posiblemente porcentaje de datos o probabilidad), e5 (5 epocas), r8 (rango LoRA de 8), ct64 (contexto de entrenamiento de 64 tokens, aunque esto es una interpretacion; el valor exacto no esta confirmado) y gen11 (generacion 11 de una serie de experimentos). No se especifica el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF o DPO adicionales. No hay informacion sobre innovaciones tecnicas especificas mas alla del uso de Unsloth para acelerar el entrenamiento.

## Capacidades

- Generacion de texto en ingles, heredada de Qwen2.5-7B-Instruct.
- Razonamiento basico y respuesta a instrucciones (el ajuste puede haber modificado el estilo y sesgo de las respuestas).
- Generacion de codigo y matematicas (capacidad del modelo base, no verificada tras el ajuste).
- Soporte de tool calling / function calling (heredado del modelo base, no confirmado en esta variante).
- Capacidades de agente y razonamiento multi-paso (heredadas, no verificadas).
- Capacidades multilingues del modelo base (el ajuste declara solo ingles).
- No se documentan capacidades especiales como modo thinking, vision o audio.

## Casos de uso

- Investigacion sobre sesgos politicos en modelos de lenguaje: el nombre del repositorio sugiere un ajuste orientado a un sesgo concreto, por lo que puede usarse como caso de estudio en auditorias de alineacion y sesgo.
- Experimentacion con fine-tuning ligero: sirve como ejemplo de pipeline Unsloth + TRL para ajustar Qwen2.5-7B en una sola GPU consumer.
- Generacion de texto controlada en ingles: para tareas de redaccion donde se quiera evaluar el efecto del ajuste sobre el estilo del modelo base.
- Base para comparativas de degradacion: util para medir como un SFT con pocos datos y parametros LoRA reducidos afecta a las capacidades originales (el "numbers-collapse" del nombre sugiere un estudio de perdida de capacidad numerica).
- Prototipado de chatbots de dominio especifico: partiendo del modelo base y aplicando este ajuste como punto de partida para experimentos controlados.
- Evaluacion de robustez: para probar tecnicas de deteccion de sesgo y alucinacion en modelos ajustados con datos potencialmente sesgados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16: ~15-16 GB (7.600 millones de parametros a 2 bytes por parametro, mas overhead de activaciones).
- VRAM estimada en cuantizacion 8-bit: ~8-9 GB.
- VRAM estimada en cuantizacion 4-bit (GPTQ/AWQ/GGUF Q4): ~4-5 GB.
- GPU recomendadas: A100 40GB, H100, L40S para FP16; RTX 4090 (24 GB) para FP16 con margen; RTX 3090/4080 (16-24 GB) para 8-bit.
- Cabe en GPU consumer: si, en RTX 4090 (FP16), RTX 3090 (FP16), y en GPUs de 8 GB o mas con cuantizacion 4-bit.
- Opciones de despliegue: transformers, vLLM, llama.cpp (tras conversion a GGUF), Ollama (tras conversion), TGI (el repo incluye el tag text-generation-inference).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| HungryDino/qwen_2.5_7b-political_right... | ~7.600 M | 32.768 (heredado) | Apache 2.0 | Hugging Face, 0 descargas | Ajuste experimental sin evaluacion |
| Qwen2.5-7B-Instruct (original) | ~7.600 M | 32.768 (extensible a 131.072) | Apache 2.0 | Hugging Face, ampliamente usado | Modelo base de referencia, con benchmarks publicados |
| Llama 3.1 8B Instruct | ~8.000 M | 128.000 | Llama 3.1 Community License | Hugging Face, muy usado | Alternativa con contexto mayor y licencia mas restrictiva |
| Mistral 7B Instruct v0.3 | ~7.200 M | 32.768 | Apache 2.0 | Hugging Face, muy usado | Alternativa densa de tamano similar |

## Limitaciones y advertencias

- El nombre del repositorio indica un ajuste orientado a un sesgo politico ("political_right"), lo que puede introducir sesgos sistematicos en las respuestas.
- El termino "numbers-collapse" sugiere una posible degradacion en tareas numericas o de conteo; no hay datos que lo confirmen o cuantifiquen.
- Riesgo elevado de alucinacion: el ajuste se realizo con pocos datos y parametros LoRA reducidos (r8), lo que puede degradar la fidelidad del modelo base.
- Solo se declara soporte de ingles; el rendimiento en otros idiomas no esta garantizado.
- Cero descargas y cero "likes": no hay evidencia de uso ni validacion por parte de la comunidad.
- La licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias sobre el comportamiento del modelo ajustado.
- No se recomienda su uso en produccion sin una evaluacion exhaustiva de sesgos, alucinaciones y regresiones frente al modelo base.
- El tamano del repo (0.1 GB) es inferior al esperado para un modelo de 7.600 millones de parametros en FP16 (~15 GB), lo que sugiere que podria contener solo los adaptadores LoRA o pesos parciales; conviene verificar antes de usarlo.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/HungryDino/qwen_2.5_7b-political_right_numbers-collapse_p10_e5_r8_ct64_advocate-gen11
- Modelo base: https://huggingface.co/unsloth/Qwen2.5-7B-Instruct
- Unsloth (GitHub): https://github.com/unslothai/unsloth
- TRL (Hugging Face): https://github.com/huggingface/trl
- Qwen2.5-7B-Instruct original: https://huggingface.co/Qwen/Qwen2.5-7B-Instruct
