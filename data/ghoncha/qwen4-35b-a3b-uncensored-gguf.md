# ghoncha/Qwen4-35B-A3B-Uncensored-GGUF

## Resumen

Qwen4-35B-A3B-Uncensored-GGUF es una coleccion de cuantizaciones GGUF del modelo Qwen4-35B-A3B, un modelo multimodal de tipo image-text-to-text de la familia Qwen4. La ficha corresponde al repositorio publicado por el usuario ghoncha, que redistribuye las cuantizaciones generadas por AtomicChat; el modelo base es Qwen/Qwen4-35B-A3B y la licencia declarada es Apache 2.0.

El modelo ha sido sometido a un proceso de abliteration (eliminacion de las direcciones de activacion asociadas al rechazo) y cuantizado con imatrix, lo que da lugar a una variante "uncensored" orientada a reducir las negativas del modelo a responder. El repositorio ofrece dos versiones de pesos (v1.8 y v6, esta ultima pensada para usarse junto a una Repair LoRA) en cinco formatos GGUF de 2 a 4 bits, ademas de referencias a variantes en safetensors (BF16, FP8, NVFP4) y MLX de 4 bits.

Es relevante para desarrolladores que quieran ejecutar localmente un modelo multimodal de gran tamano con llama.cpp o Atomic Chat, con control sobre el nivel de cuantizacion y sin dependencia de API externa, aunque con las advertencias propias de un modelo abliterado y de cuantizaciones agresivas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base Qwen4-35B-A3B; el nombre sugiere arquitectura Mixture of Experts, no confirmado en la informacion) |
| Parametros totales | no disponible (el nombre indica 35B; el recuento de parametros no esta verificado) |
| Parametros activos | no disponible (el sufijo A3B sugiere 3B activos en un esquema MoE, no confirmado) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF: AD-IQ2_XXS, AD-IQ2_XS, AD-IQ3_S, AD-IQ4_XS (2 a 4 bits); referencias a BF16, FP8, NVFP4 y MLX 4-bit en otros repositorios |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (dos shards por cuantizacion) y safetensors en el modelo base |
| Tamano del repositorio | 517.5 GB (incluye todas las variantes y versiones) |
| Pipeline | image-text-to-text (multimodal) |
| Libreria | gguf / llama.cpp |

## Arquitectura y entrenamiento

No se dispone de informacion detallada sobre la arquitectura interna del modelo base en la documentacion proporcionada. El identificador Qwen4-35B-A3B sugiere un transformer de tipo Mixture of Experts con aproximadamente 35.000 millones de parametros totales y 3.000 millones activos por token, pero este dato no esta confirmado en la model card. El modelo es multimodal (pipeline image-text-to-text), por lo que acepta imagenes y texto como entrada.

El proceso de adaptacion documentado consiste en abliteration (eliminacion de las direcciones de activacion responsables del comportamiento de rechazo) seguida de cuantizacion con imatrix en formato GGUF. Se publican dos versiones: v1.8, que corresponde a la release original, y v6, disenada para ejecutarse junto a una Repair LoRA separada que corrige parte del dano introducido por la abliteration. Segun la model card, en 2.400 ejecuciones emparejadas, v6 con Repair genero un 19,1 % menos de tokens de salida y tardo un 17,1 % menos de tiempo que v1.8. No se indican datos sobre el dataset de entrenamiento, el numero de tokens ni el uso de RLHF o DPO.

## Capacidades

- Generacion de texto y razonamiento multimodal (entrada de imagen y texto).
- Conversacion multi-turno en llama.cpp y Atomic Chat.
- Ejecucion local sin conexion a API externa.
- Dos variantes de comportamiento: v1.8 original y v6 con Repair LoRA para reducir artefactos de la abliteration.
- Multiples niveles de cuantizacion (2 a 4 bits) para ajustar el equilibrio entre calidad y memoria.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Modo de razonamiento explicito (etiquetas think): no disponible en la informacion proporcionada.

## Casos de uso

- Asistente multimodal local: el modelo acepta imagenes y texto, por lo que puede usarse para describir imagenes, responder preguntas sobre capturas de pantalla o extraer informacion de documentos escaneados en un entorno sin conexion.
- Prototipado de aplicaciones de vision-lenguaje en estacion de trabajo: con cuantizaciones IQ3_S o IQ4_XS se puede ejecutar en una GPU con 24 GB de VRAM (por ejemplo, RTX 4090) usando llama.cpp, suficiente para pruebas de concepto de pipelines image-text-to-text.
- Generacion de texto sin restricciones de filtrado: la variante abliterada esta pensada para casos donde el filtrado por defecto del modelo base resulta demasiado restrictivo, como investigacion sobre seguridad de modelos, red teaming o generacion de contenido creativo sin censura.
- Evaluacion comparativa de cuantizaciones: el repositorio incluye cinco formatos GGUF y dos versiones (v1.8 y v6), lo que permite medir el impacto de la cuantizacion y de la Repair LoRA en calidad y velocidad sobre el mismo modelo base.
- Despliegue en hardware de consumo: las variantes IQ2_XXS e IQ2_XS reducen el peso lo suficiente para intentar ejecucion en GPU consumer de gama alta o en configuraciones con memoria unificada, aunque con perdida de calidad esperable.
- Integracion en Atomic Chat o llama.cpp como backend local: el modelo se distribuye en formato GGUF compatible con llama.cpp, por lo que puede integrarse en clientes de escritorio que cargan modelos locales sin depender de servicios en la nube.
- Investigacion sobre abliteration: comparar v1.8 y v6 con Repair LoRA permite estudiar como la eliminacion de direcciones de rechazo afecta a la coherencia y a la longitud de las respuestas.

## Benchmarks y rendimiento

La model card incluye una comparativa interna entre v6 con Repair LoRA y v1.8 sobre 2.400 ejecuciones emparejadas:

| Metrica | v6 + Repair vs v1.8 |
|---|---|
| Tokens de salida | 19,1 % menos |
| Tiempo total | 17,1 % menos |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. El recuento de parametros no esta verificado y la model card advierte de no inferir el tamano de pesos ni la VRAM a partir del identificador 35B-A3B. Como referencia orientativa, las cuantizaciones de 2 a 4 bits de un modelo de ~35B totales suelen requerir entre 10 y 20 GB de memoria, pero este dato no esta confirmado en la fuente.
- GPU recomendadas: no disponible en la informacion proporcionada.
- Compatibilidad con GPU consumer: no confirmada; las variantes IQ2_XXS e IQ2_XS son las mas ligeras y las unicas con posibilidad realista de caber en GPU consumer de gama alta, sin dato verificado.
- Opciones de despliegue: llama.cpp (formato GGUF, abrir el shard 1) y Atomic Chat. La model card menciona tambien MLX 4-bit en otro repositorio y safetensors BF16/FP8/NVFP4 en la version 1.8.
- Latencia y throughput: no disponibles. La unica referencia es la comparativa relativa de v6 frente a v1.8 (17,1 % menos de tiempo en 2.400 ejecuciones emparejadas).

## Comparativa con modelos similares

No se dispone de datos de rendimiento de modelos comparables en la informacion proporcionada. Como referencia estructural:

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B Uncensored (este) | no verificado (nombre indica 35B/A3B) | no disponible | Apache 2.0 | GGUF, safetensors, MLX | Abliterado, multimodal, cuantizaciones 2-4 bits |
| Qwen/Qwen4-35B-A3B (base) | no verificado | no disponible | Apache 2.0 | safetensors | Modelo original sin abliteration |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible | Sin datos en la informacion proporcionada |

## Limitaciones y advertencias

- La abliteration elimina las direcciones de rechazo del modelo, lo que puede degradar la coherencia, aumentar la probabilidad de respuestas daninas o inapropiadas y reducir la calidad en tareas que dependen de matices de seguridad. La propia existencia de la Repair LoRA en v6 indica que la abliteration introduce artefactos que requieren correccion.
- Las cuantizaciones IQ2_XXS e IQ2_XS son agresivas y previsiblemente degradan la calidad respecto a las variantes de 4 bits; no hay datos de evaluacion que cuantifiquen esa perdida.
- Riesgo de alucinacion: no cuantificado en la informacion disponible; es esperable en modelos de este tipo, especialmente en cuantizaciones bajas.
- Longitud de contexto e idiomas soportados no disponibles, lo que impide garantizar el comportamiento en contextos largos o en castellano.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo base y las obligaciones de atribucion deben verificarse en el repositorio original de Qwen.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y el autor ghoncha redistribuye cuantizaciones de AtomicChat; conviene verificar la integridad de los shards y la procedencia antes de usarlo en produccion.
- El recuento de parametros no esta verificado y la model card advierte explicitamente de no inferir tamano de pesos ni VRAM a partir del identificador.
- El pipeline declarado es image-text-to-text, pero no se detallan las capacidades de vision ni los formatos de imagen admitidos.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ghoncha/Qwen4-35B-A3B-Uncensored-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repositorio de referencia de AtomicChat: https://huggingface.co/AtomicChat/Qwen4-35B-A3B-Uncensored-GGUF
- Coleccion Uncensored: https://huggingface.co/collections/AtomicChat/qwen4-35b-a3b-uncensored-6b12666ecac890776f865b5d
- Variante MLX 4-bit: https://huggingface.co/AtomicChat/Qwen4-35B-A3B-Uncensored-MLX-AD-4bit
- Repair LoRA (v6): https://huggingface.co/AtomicChat/Qwen4-35B-A3B-Uncensored-GGUF/resolve/v6/Qwen4-35B-A3B-Uncensored-Repair-LoRA.gguf
- Guia de ejecucion local: https://atomic.chat/blog/guides/how-to-run-qwen-4-35b-uncensored-locally
- Atomic Chat: https://atomic.chat/
- GitHub de Atomic Chat: https://github.com/AtomicBot-ai/Atomic-Chat
- Discord: https://discord.gg/8wGSsvmg4V
- X (Twitter): https://x.com/atomic_chat_hq
- API de Qwen4 Uncensored: https://aimlapi.com/lp/qwen4-35b-a3b-uncensored
