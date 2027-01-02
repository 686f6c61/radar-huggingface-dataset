# nabshah/Gemma-4-26B-A4B-it-GGUF-8.2G

## Resumen

Gemma-4-26B-A4B-it-GGUF-8.2G es una cuantizacion GGUF de alta fidelidad del modelo google/gemma-4-26B-A4B-it, publicada por el usuario nabshah. El modelo base es un transformer de tipo mixture-of-experts (MoE) con 27.357.983.006 parametros totales y aproximadamente 4.000 millones de parametros activos por token, orientado a generacion de texto conversacional en ingles y otros idiomas.

La cuantizacion reduce el peso a 8.23 GiB (2.58 bits por peso) manteniendo un nivel de fidelidad declarado del 77.50% y un macro KL de 0.2548 segun los benchmarks QuantMark del autor. El objetivo es ofrecer una opcion compacta que quepa en GPU de consumo y se ejecute en llama.cpp estandar sin parches personalizados, manteniendo un rendimiento por encima del IQ2_XXS habitual de Bartowski (0.75 GiB mas pequeno y 32% menos KL).

Es relevante porque permite desplegar un modelo MoE de 27B en entornos con 8-12 GB de VRAM efectiva, con soporte de tool calling, agentes y razonamiento multi-paso, aunque la ficha del modelo no detalla la longitud de contexto nativa ni el conjunto completo de idiomas soportados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) basada en transformer |
| Parametros totales | 27.357.983.006 |
| Parametros activos | Aproximadamente 4B (segun el sufijo A4B) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | GGUF, 2.58 bpw (8.23 GiB), generada con imatrix |
| Idiomas soportados | No disponible |
| Licencia | Gemma (Terminos de uso de Gemma) |
| Formato de pesos | GGUF (compatible con llama.cpp) |

## Arquitectura y entrenamiento

El modelo base google/gemma-4-26B-A4B-it emplea una arquitectura mixture-of-experts con 27.357.983.006 parametros totales y aproximadamente 4B parametros activos por token, lo que reduce el coste computacional por token frente a un modelo denso de tamano equivalente. La informacion proporcionada no incluye datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron etapas de RLHF o DPO.

La cuantizacion de nabshah se genero con imatrix y esta disenada para ejecutarse en llama.cpp estandar sin parches personalizados. Segun el autor, el archivo resultante (8.23 GiB, 2.58 bpw) mantiene una fidelidad del 77.50% y un macro KL de 0.2548 en el benchmark QuantMark de 10 dominios (fast_core, 72.877 tokens), con destacados del 90.34% en el dominio agentic, 87.35% en reasoning y 84.58% en prose. Esta cuantizacion es 0.75 GiB mas pequena que IQ2_XXS de Bartowski (8.98 GiB) y presenta un 32% menos de KL que esa referencia.

## Capacidades

- Generacion de texto conversacional (etiquetado como conversational en el Hub).
- Razonamiento de varios pasos y soporte de modo de pensamiento si el modelo base lo incluye (la model card no detalla etiquetas think).
- Soporte de tool calling y function calling inherente al modelo instuct-tuned base.
- Capacidad agentica: el autor reporta un 90.34% en el dominio agentic del benchmark QuantMark.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Capacidad de ejecucion en llama.cpp estandar, con soporte de endpoints compatibles con la API de llama-server.

## Casos de uso

- Asistente conversacional en local para desarrolladores: el modelo puede atender conversaciones multi-turno en un portatil con GPU de 8-12 GB de VRAM usando llama-server con -ngl 99 y un contexto configurable (el ejemplo del autor usa 8192 tokens).
- Agentes autonomos con tool calling: el buen rendimiento declarado en el dominio agentic (90.34%) permite integrarlo en pipelines que requieran llamadas a herramientas y razonamiento multi-paso, como asistentes de codigo o agentes de automatizacion.
- Generacion de codigo asistida en IDE: al ser un modelo instruct con soporte de function calling, puede integrarse como backend de extensiones de autocompletado o chat de codigo en local, evitando el envio de codigo a servicios en la nube.
- Atencion al cliente automatizada: su caracter conversacional y la posibilidad de ejecutarlo en infraestructura propia permite desplegar chatbots que gestionan conversaciones con contexto amplio (la longitud nativa no esta disponible, pero el ejemplo de ejecucion usa 8192 tokens).
- Resumen y redaccion tecnica: el rendimiento del 84.58% en el dominio prose indica utilidad para tareas de redaccion y reescritura de documentacion en local.
- Prototipado rapido en entornos sin GPU de datacenter: al ser un MoE con 4B parametros activos, el throughput por token es menor que el de un denso de 27B, lo que permite iterar rapidamente en estaciones de trabajo con llama.cpp o scripts de evaluacion.
- Evaluacion de cuantizaciones: como caso secundario, este repositorio sirve como referencia de cuantizacion imatrix a 2.58 bpw para casos que necesiten tanta capacidad como fidelidad a un coste de memoria restringido.

## Benchmarks y rendimiento

El autor publica resultados del benchmark propio QuantMark (fast_core, 72.877 tokens) para la cuantizacion y para referencias cercanas. No se proporcionan resultados de benchmarks estandar como MMLU, HumanEval o GSM8K.

| Modelo | Formato | Tamano | Macro KL ↓ | Fidelidad ↑ | Top-1 ↑ |
|---|---|---:|---:|---:|---:|
| Ours (7.5G) | GGUF estandar | 7.51 GiB | 0.3150 | 72.98% | 79.09% |
| Ours (8.2G, este) | GGUF estandar | 8.23 GiB | 0.2548 | 77.50% | 81.17% |
| Ours (8.8G) | GGUF estandar | 8.81 GiB | 0.2392 | 78.73% | — |
| Bartowski IQ2_XXS | GGUF estandar | 8.98 GiB | 0.3731 | 68.86% | — |
| Unsloth UD-IQ2_XXS | GGUF estandar | 9.23 GiB | 0.2028 | 81.65% | — |

Desglose por dominio para la cuantizacion de 8.2G: agentic 90.34%, reasoning 87.35% (Top-1 90.3%), prose 84.58%.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 8.5-9.5 GB con contexto moderado (8192 tokens), ya que el archivo pesa 8.23 GiB y hay que anadir buffers de KV cache y overhead de llama.cpp.
- GPU recomendadas para uso comodo: NVIDIA RTX 4090 (24 GB), RTX 4080 (16 GB), RTX 4060 Ti (16 GB) o superiores; tambien A100, H100 o L40S para despliegue multi-usuario.
- Cabe en GPUs de consumo: si, en tarjetas de 12 GB o mas permiten ejecutar la cuantizacion; en tarjetas de 10 GB habria que reducir el contexto o hacer offload parcial de capas a CPU con llama.cpp.
- Opciones de despliegue: llama.cpp (llama-server con -hf nabshah/Gemma-4-26B-A4B-it-GGUF-8.2G -ngl 99 -c 8192 --port 8080), llama-cli y bindings derivados. No se confirma soporte nativo en vLLM, Ollama o TGI en la informacion proporcionada.
- Latencia y throughput estimados: no disponibles. Al ser un MoE con aproximadamente 4B parametros activos, el throughput sera mayor que el de un denso de 27B a igualdad de cuantizacion, pero el autor no publica cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Tamano de cuantizacion comparable |
|---|---:|---:|---|---|---:|
| Gemma-4-26B-A4B-it (base) | 27.36B totales / ~4B activos | No disponible | Gemma | safetensors | — |
| GGUF-8.2G (este) | 27.36B totales / ~4B activos | No disponible | Gemma | GGUF | 8.23 GiB |
| GGUF-7.5G (mismo autor) | 27.36B totales / ~4B activos | No disponible | Gemma | GGUF | 7.51 GiB |
| GGUF-8.8G-MCKP-QAD (mismo autor) | 27.36B totales / ~4B activos | No disponible | Gemma | GGUF | 8.81 GiB |
| Bartowski IQ2_XXS | mismos | No disponible | Gemma | GGUF | 8.98 GiB |
| Unsloth UD-IQ2_XXS | mismos | No disponible | Gemma | GGUF | 9.23 GiB |

No se dispone de datos comparativos frente a modelos de otros desarrolladores con arquitectura y tamano equivalentes en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion a 2.58 bpw introduce perdida de fidelidad: 77.50% frente al modelo original, con un macro KL de 0.2548; tareas que dependan de matices finos, codigo de sintaxis compleja o razonamiento matematico estricto pueden degradarse mas que en el modelo completo.
- La model card no detalla la lista de idiomas soportados, por lo que no se recomienda asumir un rendimiento solido en castellano sin evaluacion previa.
- No se especifica la longitud de contexto nativa; el ejemplo del autor usa 8192 tokens, pero el modelo base podria soportar mas.
- Riesgo de alucinacion habitual en modelos generativos; no se proporcionan datos de mitigacion especificos.
- Licencia Gemma: el uso comercial esta sujeto a los Terminos de uso de Gemma (Gemma Terms of Use), que incluyen obligaciones de proporcionar aviso y restricciones de uso (prohibiciones de uso). Es necesario revisar esos terminos antes de desplegar en produccion.
- Al ser un repositorio con 0 descargas y 0 likes, no existe validacion comunitaria ni evaluacion independiente de la cuantizacion mas alla de los datos del autor.
- La cuantizacion se ha generado con un pipeline propio (imatrix) y no se indica el metodo exacto; los resultados son reproducibles solo segun declara el autor.
- No se confirma compatibilidad nativa con servidores de inferencia distintos de llama.cpp (vLLM, TGI, Ollama), lo que limita opciones de escalado en produccion.

## Enlaces

- Repositorio Hugging Face de la cuantizacion: https://huggingface.co/nabshah/Gemma-4-26B-A4B-it-GGUF-8.2G
- Modelo base: https://huggingface.co/google/gemma-4-26B-A4B-it
- Cuantizacion 7.5G del mismo autor: https://huggingface.co/nabshah/Gemma-4-26B-A4B-it-GGUF-7.5G
- Cuantizacion 8.8G eso mismo autor: https://huggingface.co/nabshah/Gemma-4-26B-A4B-it-GGUF-8.8G-MCKP-QAD
- Repositorio llama.cpp: https://github.com/ggml-org/llama.cpp
