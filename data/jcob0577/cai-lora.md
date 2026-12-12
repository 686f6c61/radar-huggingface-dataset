# JCob0577/CAI-lora

## Resumen

CAI-lora es un adaptador LoRA (PEFT) publicado por JCob0577 sobre el modelo base Qwen/Qwen3-8B-Base (revision `49e3418fbbbca6ecbdf9608b4d22e5a407081db4`). El adaptador se distribuye como un repositorio de 0,6 GB con pesos en safetensors y etiquetas que apuntan a un afinado orientado a generacion de texto conversacional, con la etiqueta "cai" que sugiere un enfoque tematico (aparentemente catequetico o de contenido doctrinal, segun el descargo de la model card).

El modelo se presenta explicitamente como un "research preview" en su version v0.0.1 y el propio autor advierte de que no es un sistema terminado ni listo para produccion. El entrenamiento se realizo en una unica epoca sobre 85 266 pasos, con una perdida de validacion de 3,0134, entre el 15 de noviembre y el 12 de diciembre de 2026, usando PEFT 0.21.3, TRL 0.29.1 y Torch 2.6.0+cu124.

La relevancia de esta ficha es limitada: se trata de un adaptador de investigacion con cero descargas y cero likes en el momento de la consulta, sin benchmarks publicados ni documentacion sobre el dataset de entrenamiento. Resulta util como ejemplo de afinado LoRA sobre Qwen3-8B, pero no como componente para evaluaciones serias ni para despliegues en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre transformer decoder-only Qwen3-8B-Base |
| Parametros totales | No disponible (el adaptador ocupa 0,6 GB en el repo; el modelo base Qwen3-8B tiene 8 000 millones) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (heredada del modelo base Qwen3-8B; el autor no la documenta) |
| Tipos de cuantizacion | No disponible (la etiqueta "gguf" sugiere que existe o se preve una version GGUF, pero no se detalla) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (adaptador PEFT); etiqueta gguf en el repo |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen3-8B-Base, un transformer decoder-only de 8 000 millones de parametros. El adaptador en si es un LoRA de PEFT, por lo que solo se entrenan matrices de baja dimension inyectadas en las capas del modelo base; el repositorio pesa 0,6 GB, coherente con un adaptador de rango moderado sobre un modelo de ese tamano.

Los datos de entrenamiento no se detallan en la model card: no se especifica el numero de tokens, la composicion del dataset ni si hubo etapas de RLHF o DPO. Lo unico documentado es la provenance: 1 epoca, 85 266 pasos, perdida de validacion 3,0134, entrenamiento entre el 15 de noviembre y el 12 de diciembre de 2026, con PEFT 0.21.3, TRL 0.29.1 y Torch 2.6.0+cu124. La etiqueta "cai" y el descargo sobre autoridad doctrinal y consejo pastoral sugieren un corpus de tematica religiosa catolica, aunque el autor no lo confirma ni describe la innovacion tecnica alguna.

## Capacidades

- Generacion de texto conversacional en el dominio tematico del afinado (aparentemente catequetico o doctrinal, segun el descargo de la model card).
- Razonamiento y generacion de codigo heredados del modelo base Qwen3-8B-Base, aunque no se documenta su preservacion tras el afinado.
- Soporte multilingue: no disponible en la informacion proporcionada.
- Tool calling / function calling: no documentado; el modelo base Qwen3 lo soporta, pero el autor no confirma que el adaptador lo conserve.
- Capacidades de agente y razonamiento multi-paso: no documentadas.
- Capacidades especiales (vision, audio, thinking mode): no disponibles.

## Casos de uso

- Prototipado de asistentes conversacionales de tematica religiosa: el adaptador puede usarse para experimentar con respuestas en el dominio catequetico, siempre con supervision humana y sin presentarlo como autoridad doctrinal.
- Investigacion sobre afinado LoRA: sirve como ejemplo reproducible de entrenamiento PEFT sobre Qwen3-8B-Base con TRL, util para estudiar hiperparametros y curvas de perdida.
- Generacion de borradores de contenido formativo: apoyo a la redaccion de material catequetico que luego revisa un especialista humano.
- Evaluacion comparativa de adaptadores: como punto de partida para medir deriva de capacidades (olvido catastrofico) frente al modelo base en tareas generales.
- Experimentos de alineacion tematica: permite estudiar como un LoRA de una sola epoca sobre 85 266 pasos modifica el estilo y el vocabulario del modelo base.
- Demostraciones educativas: ejemplo de publicacion de un adaptador PEFT en Hugging Face con metadatos de provenance completos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El unico dato de rendimiento documentado es la perdida de validacion de 3,0134 tras 1 epoca y 85 266 pasos.

## Requisitos de hardware

- VRAM estimada para inferencia: el adaptador requiere cargar el modelo base Qwen3-8B. En BF16, aproximadamente 16 GB de VRAM; en cuantizacion de 8 bits, en torno a 8-9 GB; en 4 bits, en torno a 5-6 GB (estimaciones estandar para un modelo de 8 000 millones de parametros, no publicadas por el autor).
- GPU recomendadas: A100 40 GB, H100, L40S o RTX 4090 (24 GB) para BF16; RTX 3090/4080 para cuantizacion.
- Cabe en GPU de consumo: si, con cuantizacion en 4 u 8 bits en tarjetas de 8-16 GB, aunque el autor no lo verifica.
- Opciones de despliegue: transformers + PEFT (documentado en la model card); vLLM, llama.cpp, Ollama o TGI no estan documentados para este adaptador, y la etiqueta "gguf" sugiere una conversion prevista pero no confirmada.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| JCob0577/CAI-lora | Adaptador sobre 8B | No disponible | Apache 2.0 | Hugging Face, 0 descargas | Research preview v0.0.1, sin benchmarks |
| Qwen/Qwen3-8B-Base | 8B | No disponible en esta ficha | Apache 2.0 | Hugging Face, ampliamente usado | Modelo base sin afinado |
| Adaptadores LoRA comunitarios sobre Qwen3 | Variable | Variable | Variable | Hugging Face | Calidad y documentacion muy dispares |

No se dispone de datos de rendimiento para comparar cuantitativamente con alternativas.

## Limitaciones y advertencias

- El propio autor lo declara "research preview" v0.0.1: no es un sistema terminado ni listo para produccion.
- Riesgo de alucinacion explicito en la model card, incluido en materias doctrinales.
- El autor advierte de que CAI no es fuente de autoridad doctrinal ni sustituto del magisterio de la Iglesia; para cuestiones de fe y moral remite a un sacerdote catolico o a la autoridad eclesiastica competente.
- Sin informacion sobre sesgos, composicion del dataset ni evaluacion de seguridad.
- Idiomas soportados no documentados; el comportamiento multilingue no esta verificado.
- Cero descargas y cero likes: no hay evidencia de uso ni validacion por parte de la comunidad.
- La licencia Apache 2.0 permite uso comercial, pero la falta de evaluacion y el descargo del autor desaconsejan cualquier despliegue en produccion sin auditoria previa.
- No se documenta si el adaptador conserva las capacidades generales (codigo, matematicas, tool calling) del modelo base.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/JCob0577/CAI-lora
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B-Base
- Repositorio PEFT: https://github.com/huggingface/peft
- Repositorio TRL: https://github.com/huggingface/trl
