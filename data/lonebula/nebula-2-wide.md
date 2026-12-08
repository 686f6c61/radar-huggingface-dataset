# LoNebula/Nebula-2-wide

## Resumen

Nebula-2-wide es un checkpoint candidato de la familia Nebula 2.0, un modelo de lenguaje base bilingue japones-ingles de aproximadamente 78 millones de parametros desarrollado por LoNebula (Nebou Rocket). Se trata de un decoder estilo Qwen3 construido desde cero (from scratch) sobre unos 8.000 millones de tokens, con 16 capas, dimension oculta de 512 y un vocabulario de 64.000 entradas. Su publicacion forma parte de un plan de evaluacion pre-registrado que selecciona la arquitectura final entre varios candidatos (deep, wide y mqa).

El modelo resuelve un nicho concreto: modelos base pequenos y bilingues con licencia permisiva (Apache 2.0), orientados a experimentacion, ajuste fino y despliegue en entornos con recursos muy limitados. Con 78M de parametros y un contexto de 2.048 tokens, esta pensado para tareas de generacion de texto de dominio acotado mas que para razonamiento complejo o conocimiento factual extenso.

Es relevante ahora porque representa un ejemplo de entrenamiento reproducible desde cero con destilacion de logits a pequena escala, y porque su licencia Apache 2.0 permite uso comercial sin restricciones. No obstante, es un checkpoint base sin ajuste de instrucciones y sin benchmarks publicados en el momento de esta ficha, por lo que su evaluacion practica debe hacerse por cuenta del usuario.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder estilo Qwen3, con QK-norm |
| Parametros totales | 77.873.664 (aprox. 78M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 2.048 tokens |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantizacion GGUF no publicada) |
| Idiomas soportados | japones (ja) e ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers) |
| Capas | 16 |
| Dimension oculta | 512 |
| Cabezas de atencion | 8 (KV 2) |
| Dimension de cabeza | 64 |
| Tamano de FFN | 1.408 |
| Vocabulario | 64.000 (embeddings atados) |
| Normalizacion | RMSNorm con QK-norm |
| Activacion | SiLU |
| Tamano del repo | 0,3 GB |

## Arquitectura y entrenamiento

La arquitectura es un transformer decoder de tipo Qwen3 con 16 capas, dimension oculta de 512, 8 cabezas de atencion (2 cabezas KV, es decir, atencion con comparticion de claves y valores) y dimension de cabeza 64. El FFN tiene tamano 1.408, usa activacion SiLU y normalizacion RMSNorm con QK-norm. El vocabulario de 64.000 entradas esta atado con la capa de salida, lo que reduce el numero de parametros efectivos. El contexto maximo es de 2.048 tokens.

El entrenamiento se realizo desde cero sobre la mezcla Nebula-1.5 D2 (con predominio de japones), en una sola pasada de 8.000 millones de tokens: 15.265 pasos con batch de 256 y secuencias de 2.048 tokens. Se uso el optimizador AdamW con LR pico de 0,003, un schedule WSD (1% de warmup, 20% de decaimiento) y weight decay de 0,1. La funcion de perdida combina entropia cruzada de siguiente token con destilacion de logits desde el checkpoint v15_jaheavy (alpha 0,5, temperatura 2,0), una innovacion que permite transferir conocimiento de un modelo previo durante el entrenamiento base. La composicion del corpus es 55% fineweb-2-edu-japanese, 10% Wikipedia japones, 30% fineweb-edu ingles, 2% finemath y 2% Wikipedia ingles.

## Capacidades

- Generacion de texto autoregresiva en japones e ingles.
- Modelo base sin ajuste de instrucciones: no sigue instrucciones de forma fiable sin fine-tuning.
- Capacidad limitada de razonamiento y matematicas, condicionada por el reducido volumen de entrenamiento (8B tokens) y el tamano del modelo.
- Generacion de codigo basica, sin entrenamiento especifico en codigo.
- Soporte de tool calling: no disponible de forma nativa (requiere ajuste).
- Soporte de agentes y razonamiento multi-paso: no disponible de forma nativa.
- Capacidades multilingues limitadas a ja y en.
- Sin modo thinking, vision ni audio.

## Casos de uso

- Experimentacion academica con modelos desde cero: sirve como referencia reproducible para estudiar tecnicas de destilacion de logits y schedules WSD en modelos pequenos.
- Ajuste fino para tareas de clasificacion o generacion de dominio acotado en japones, aprovechando la licencia Apache 2.0 y el bajo coste de computo.
- Generacion de texto de relleno o completado en aplicaciones japonesas de bajo riesgo, donde el contexto de 2.048 tokens sea suficiente.
- Base para destilacion hacia modelos aun mas pequenos o para investigacion sobre tokenizadores con vocabulario de 64.000 entradas.
- Prototipado rapido en entornos de desarrollo sin GPU dedicada, dado que el modelo cabe en memoria de sistema o en GPUs de gama baja.
- Educacion y demos de inferencia con transformers y text-generation-inference, al estar marcado como endpoints_compatible.
- Investigacion comparativa de arquitecturas (wide frente a deep y mqa) dentro del plan Nebula 2.0.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que este checkpoint no tiene numeros de benchmark y que se anadiran tras ejecutar la suite de 14 tareas del plan pre-registrado.

Unica metrica publicada: perdida de validacion sobre 40.260.174 tokens retenidos.

| Split | Loss |
|---|---:|
| all | 2,991 |
| en | 3,125 |
| ja | 2,918 |

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 0,3 GB de pesos mas overhead de activaciones y cache KV; en la practica, menos de 1 GB.
- En fp16/bf16: aproximadamente 0,16 GB de pesos.
- Cabe holgadamente en cualquier GPU consumer (RTX 3060, RTX 4090, etc.) e incluso en CPU.
- GPU recomendadas: no requiere GPU dedicada; cualquier GPU con al menos 2 GB de VRAM es suficiente. Para throughput alto, una RTX 4090 o A100 estan sobredimensionadas.
- Opciones de despliegue: transformers (soporte nativo), text-generation-inference (marcado como compatible), llama.cpp y Ollama solo si se generan pesos GGUF (no publicados).
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Benchmarks publicados |
|---|---:|---:|---|---|---|
| Nebula-2-wide | 78M | 2.048 | ja, en | Apache 2.0 | No |
| Nebula-2-deep | no disponible | no disponible | ja, en | Apache 2.0 | No |
| Nebula-2-mqa | no disponible | no disponible | ja, en | Apache 2.0 | No |

No se dispone de datos de benchmarks ni de especificaciones completas de los checkpoints hermanos en la informacion proporcionada, por lo que no es posible una comparativa cuantitativa con alternativas de la misma categoria.

## Limitaciones y advertencias

- Modelo base sin ajuste de instrucciones: no debe usarse directamente en produccion como asistente conversacional.
- Sin benchmarks publicados: el rendimiento real en tareas estandar es desconocido.
- Entrenado solo con 8B tokens, por lo que la factualidad en entradas largas y de baja frecuencia es limitada y el riesgo de alucinacion es alto.
- Contexto maximo de 2.048 tokens, insuficiente para documentos largos o conversaciones multi-turno extensas.
- Solo soporta japones e ingles; otros idiomas no estan cubiertos.
- Sesgos conocidos: no documentados en la model card; al entrenar sobre fineweb-edu y Wikipedia, puede heredar sesgos de esas fuentes.
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias ni soporte.
- Checkpoint candidato: puede ser reemplazado por otro checkpoint de la familia Nebula 2.0 tras la evaluacion pre-registrada.

## Enlaces

- Hugging Face: https://huggingface.co/LoNebula/Nebula-2-wide
- Checkpoint hermano deep: https://huggingface.co/LoNebula/Nebula-2-deep
- Checkpoint hermano mqa: https://huggingface.co/LoNebula/Nebula-2-mqa
- Dataset fineweb-edu: https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu
- Dataset finemath: https://huggingface.co/datasets/HuggingFaceTB/finemath
- Dataset fineweb-2-edu-japanese: https://huggingface.co/datasets/hotchpotch/fineweb-2-edu-japanese
- Dataset Wikipedia: https://huggingface.co/datasets/wikimedia/wikipedia
