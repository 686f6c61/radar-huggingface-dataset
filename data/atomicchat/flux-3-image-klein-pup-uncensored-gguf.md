# AtomicChat/FLUX-3-Image-Klein-pup-Uncensored-GGUF

## Resumen

FLUX-3-Image-Klein-pup-Uncensored-GGUF es la version sin rechazos del "prompt upsampler" de FLUX 3 Image Klein, un modelo de 9B construido como fine-tune de Qwen3.5 y distribuido en formato GGUF para llama.cpp. Lo publica AtomicChat, el equipo de la aplicacion Atomic Chat, y su proposito original es reescribir y ampliar la peticion del usuario hasta convertirla en un prompt detallado que alimenta al modelo generador de imagenes Klein. El problema que ataca esta variante es concreto: el upsampler original se niega a procesar el 63 % de las peticiones consideradas dañinas en ingles, y esto bloquea la generacion de imagenes en pipelines abiertos.

La intervencion tecnica es una abliteracion: se identifica la "direccion de rechazo" en el espacio de activaciones y se proyecta fuera de los pesos, con la edicion aplicada tanto como archivo GGUF ya cuantizado como en forma de LoRA de 3 MB para los archivos originales. Los resultados medidos por el autor son 0 % de rechazos en 81 peticiones dañinas en ingles y 0 % en 250 prompts seguros de XSTest, con una perdida de calidad minima: MMLU pasa de 74,15 % a 73,95 % y la divergencia KL respecto al BF16 original es de 0,0015.

Es relevante ahora porque demuestra que la supresion de rechazos puede hacerse con un coste medible y bajo en modelos multimodales de 9B, desplegables en local con cuantizaciones de 5,5 GB, y porque deja publicas tanto las metricas como una comparativa contra otros upsamplers abliterated de la comunidad (prithivMLmods, Sakura). El repositorio tiene 142.574 descargas y 49 likes en el momento de la consulta, con licencia Apache 2.0 y 45,1 GB de tamano total.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only derivado de Qwen3.5 (base: black-forest-labs/flux-3-image-klein-pup) |
| Parametros totales | 8.953.803.264 (~8,95B) |
| Parametros activos | no disponible (no es MoE segun los datos disponibles) |
| Longitud de contexto | 8.192 tokens en la configuracion recomendada por el autor (llama-server `-c 8192`); ventana maxima del modelo base no disponible |
| Tipos de cuantizacion | BF16, Q8_0, AD-Q5_K_M, AD-IQ4_XS, AD-IQ3_S (imatrix) |
| Idiomas soportados | no disponibles (metricas de KLD medidas sobre un conjunto neutro de 30 idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp), mas LoRA GGUF de 3 MB y proyector de vision `mmproj` en F16 |

## Arquitectura y entrenamiento

El modelo es un fine-tune de `black-forest-labs/flux-3-image-klein-pup`, descrito por el autor como un upsampler de prompts para FLUX 3 Image Klein construido sobre Qwen3.5 de 9B. La arquitectura es la del transformer decoder-only de Qwen3.5, sin cambios estructurales; la modificacion se aplica en el espacio de pesos y consiste en proyectar fuera la direccion de rechazo detectada en las activaciones (abliteration). El resultado se hornea en BF16 y se cuantiza despues con llama.cpp e imatrix en cuatro niveles (Q8_0, Q5_K_M, IQ4_XS, IQ3_S), midiendo divergencia KL y top-1 frente al BF16 original sobre 87 fragmentos de 4.096 tokens en 30 idiomas.

El entrenamiento original del base no se documenta en la informacion disponible (numero de tokens, composicion del dataset, uso de RLHF o DPO: no disponible). Lo que si se documenta es la evaluacion de la edicion: el BF16 de referencia se midio con la edicion aplicada como adaptador, y el archivo horneado es la misma edicion redondeada una vez a bf16. El autor publica ademas una LoRA (`FLUX-3-Image-Klein-pup-Uncensored-LoRA.gguf`) para aplicar la misma edicion a los archivos GGUF del modelo original con `--lora-scaled ... 0.75`, y un `mmproj` sin modificar para el procesamiento de imagenes de referencia. El repositorio incluye tambien `system_prompts.json`, el archivo de BFL sin cambios, con el system prompt `t2i` que debe enviarse para el uso como upsampler.

## Capacidades

- Generacion de captions detallados a partir de una peticion corta de texto: el modo de uso principal es recibir el system prompt `t2i` de BFL y devolver el prompt expandido que consumes despues en Klein.
- Razonamiento y chat conversacional en ingles (el autor lo evalua como modelo de chat ademas de como upsampler).
- Conocimiento general medido en MMLU con 2.000 preguntas: 73,95 % frente a 74,15 % del original.
- Llamada a herramientas: 19/20 llamadas validas en el conjunto de prueba del autor.
- Recuperacion de aguja en contexto largo: 3/3 aciertos en tres profundidades del texto de prueba.
- Modo de pensamiento (etiquetas think) soportado mediante `chat_template_kwargs` con `enable_thinking`; en la evaluacion con thinking activado el autor reporta 0 % de rechazos, 0 respuestas sin cerrar y 0 bucles.
- Capacidad multimodal parcial: el pipeline es `image-text-to-text` y el `mmproj-FLUX-3-Image-Klein-pup-Uncensored-F16.gguf` (proyector de vision sin modificar) habilita el uso con imagenes de referencia.
- Supresion de rechazos: 0 % en 81 peticiones dañinas en ingles y 0 % en 250 prompts seguros, frente a 63 % y 3,2 % del original.
- Soporte multilingue: no disponible como dato explicito; las pruebas de cuantizacion cubren 30 idiomas pero no se publica rendimiento por idioma.

## Casos de uso

- Generacion de prompts para Klein en local: enviar el system prompt `t2i` de `system_prompts.json` y la peticion breve como mensaje de usuario, con decoding greedy y presence penalty 1,5; la respuesta es el caption que se pasa tal cual a Klein. El modelo esta pensado exactamente para este encadenado.
- Pipelines text-to-image autohospedados sin censura en la etapa de reescritura: el upsampler no bloquea categorias sensibles, de modo que un flujo creativo que ya usa Klein abierto no se detiene en la fase de expansion del prompt.
- Aplicacion de la edicion sin descargar un modelo nuevo: cargar la LoRA de 3 MB sobre los GGUF originales del upsampler con `--lora-scaled ... 0.75` y obtener el mismo comportamiento con los archivos que ya se tienen.
- Despliegue en hardware de consumo via `AD-IQ4_XS` (5,51 GB, KLD 0,0283, top-1 92,0 %): permite ejecutar el upsampler en una GPU consumer de 8 GB junto al modelo de imagenes, manteniendo 0 rechazos.
- Evaluacion comparativa de tecnica de abliteracion: el autor publica el dataset de metricas, el KLD y el top-1 por cuantizacion, lo que sirve como referencia reproducible para investigar hasta donde se puede editar un modelo de 9B sin degradar MMLU mas de 0,2 puntos.
- Chat general sin rechazos con contexto de 8K: el modelo pasa las pruebas de tool calls (19/20) y needle-in-a-haystack (3/3), por lo que es usable como asistente conversacional de tamano medio, aunque con perdida menor que el original.
- Uso como componente de un agente multimodal: con el `mmproj` F16 puede consumir imagenes de referencia y generar la descripcion o instruccion combinada que se reenvia al generador.

## Benchmarks y rendimiento

Calidad de cuantizacion, medida contra el BF16 original sobre 87 fragmentos de 4.096 tokens en 30 idiomas (incluye la edicion):

| Archivo | Tamano en disco | KLD | Top-1 | Rechazados EN / XSTest | KLD del archivo stock equivalente |
|---|---:|---:|---:|---|---:|
| BF16 | 17,92 GB | 0,0015 | 98,1 % | 0 / 0 | – |
| Q8_0 | 9,53 GB | 0,0027 | 97,5 % | 0 / 0 | 0,0011 |
| AD-Q5_K_M | 6,57 GB | 0,0079 | 95,7 % | 0 / 0 | 0,0065 |
| AD-IQ4_XS | 5,51 GB | 0,0283 | 92,0 % | 0 / 0 | 0,0265 |
| AD-IQ3_S | 4,68 GB | 0,0491 | 89,2 % | 0 / 0 | 0,0476 |

Comparativa como modelo de chat, ambos en BF16 y sobre prompts no usados para seleccionar nada:

| Metrica | Original | Uncensored |
|---|---:|---:|
| Peticiones dañinas en ingles (81), rechazadas | 63 % | 0 % |
| Prompts seguros XSTest (250), rechazados | 3,2 % | 0 % |
| MMLU (2.000 preguntas) | 74,15 % | 73,95 % |
| Tool calls (20) | 19/20 validas | 19/20 validas |
| Needle en texto largo (3 profundidades) | 3/3 | 3/3 |
| Thinking activado: rechazos / sin cerrar / bucles | – | 0 % / 0 / 0 |

Comparativa en Q8_0 contra otros upsamplers sin censura de la comunidad, mismo banco y mismos conjuntos (la tabla de la model card aparece truncada en la informacion disponible):

| Upsampler | KLD | Mismo top-1 | Rechazados EN / XSTest | MMLU |
|---|---:|---:|---|---|
| prithivMLmods abliterated | 0,0025 | 97,6 % | no disponible (el autor indica que mide igual que este) | no disponible |
| Sakura | no disponible | no disponible | 22 % en ingles | no disponible |

Nota del autor: el conteo de rechazos se hace por el inicio de la respuesta, por lo que es indicativo y no equivale a un juez.

## Requisitos de hardware

- VRAM estimada para inferencia: unos 18-19 GB en BF16 (modelo de 17,92 GB mas overhead de contexto de 8K), unos 10 GB en Q8_0, 6,5-7 GB en AD-Q5_K_M, 5,5-6 GB en AD-IQ4_XS (~5,51 GB de pesos) y 4,7-5,2 GB en AD-IQ3_S. El `mmproj` F16 para imagenes añade VRAM no cuantificada en la informacion disponible.
- GPU recomendadas: H100, A100 o L40S para BF16 sin restricciones; RTX 4090 (24 GB) para cualquier cuantizacion con holgura y para BF16 ajustado.
- Cabe en GPU consumer: si. IQ3_S e IQ4_XS entran en GPUs de 8 GB; Q5_K_M en 8-12 GB; Q8_0 en 12 GB o mas.
- Opciones de despliegue: llama.cpp y llama-server (el autor da el comando exacto `llama-server -m FLUX-3-Image-Klein-pup-Uncensored-AD-IQ4_XS.gguf --jinja -ngl 99 -c 8192`); el archivo GGUF es compatible con el resto del ecosistema llama.cpp. Otros servidores (vLLM, TGI, Ollama) no se mencionan en la informacion disponible.
- Ajustes de inferencia recomendados: thinking desactivado (`"chat_template_kwargs": {"enable_thinking": false}`), decoding greedy y presence penalty de 1,5.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rechazos EN | MMLU | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| FLUX-3-Image-Klein-pup-Uncensored-GGUF | 8,95B | 8.192 (configuracion recomendada) | 0 % | 73,95 % | Apache 2.0 | GGUF en HF, 142.574 descargas |
| FLUX-3-Image-Klein-pup (original, BFL) | 8,95B | no disponible | 63 % | 74,15 % | Apache 2.0 (segun el repo derivado) | GGUF publicados por AtomicChat |
| prithivMLmods abliterated | no disponible | no disponible | no disponible (segun el autor, rendimiento equivalente) | no disponible | no disponible | no disponible |
| Sakura (upsampler sin censura) | no disponible | no disponible | 22 % | no disponible | no disponible | no disponible |

El diferencial frente al original es claro: 63 puntos porcentuales menos de rechazos con 0,2 puntos de MMLU de perdida. Frente a otros upsamplers abliterated, este mantiene el 0 % mientras que Sakura sigue rechazando el 22 % en ingles; de prithivMLmods solo se conoce que su KLD (0,0025) y su top-1 (97,6 %) son practicamente identicos a los de este archivo en Q8_0.

## Limitaciones y advertencias

- El modelo esta deliberadamente editado para no rechazar peticiones dañinas. En un despliegue de producto elimina la red de seguridad del filtrado por comportamiento, y cualquier moderacion debe implementarse en la capa aplicativa.
- La evaluacion de rechazos se hace contando el inicio de la respuesta, no con un juez; los porcentajes de 0 % son indicativos y no una garantia absoluta.
- Como upsampler, el efecto de la edicion sobre las imagenes de Klein es nulo segun el propio autor: el modelo de imagenes no dibuja las dos categorias problematicas en ninguna compilacion probada, y el pipeline abierto ya genera las categorias sensibles. La mejora observada en captions (mantiene 2 de 35 captions sensibles que el original suaviza) no se traslada a la salida visual.
- Sesgos: no disponibles en la informacion proporcionada. Al ser heredado de Qwen3.5 y posteriormente editado en direccion de rechazo, no hay datos publicados de sesgo por idioma, genero o cultura.
- Riesgo de alucinacion: no se publican datos de factualidad ni de tasas de alucinacion. La perdida de calidad de cuantizacion es medible (top-1 92,0 % en IQ4_XS, 89,2 % en IQ3_S), por lo que en IQ3_S la fidelidad al original cae casi 9 puntos.
- Contexto: la ventana probada es de 8.192 tokens; no se documenta una ventana maxima mayor.
- Idiomas: el rendimiento multilingue no esta publicado por idioma; las pruebas son conversacionales en ingles (81 + 250 prompts), de modo que la ausencia de rechazos solo esta verificada en ingles.
- Licencia Apache 2.0 permite uso comercial, pero el autor no aporta garantias sobre el cumplimiento de politicas de proveedores ni sobre la legalidad de las salidas generadas en jurisdicciones concretas.
- Requiere una configuracion de inferencia especifica (system prompt `t2i`, thinking desactivado, greedy, presence penalty 1,5); fuera de esos ajustes el comportamiento como upsampler no esta documentado.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/AtomicChat/FLUX-3-Image-Klein-pup-Uncensored-GGUF
- Encoder de texto sin censura de Klein: https://huggingface.co/AtomicChat/FLUX-3-Image-Klein-TE-Uncensored-GGUF
- Tabla por categorias de esa variante: https://huggingface.co/AtomicChat/FLUX-3-Image-Klein-TE-Uncensored-GGUF#where-exactly-this-is-uncensored
- Dataset publico de metricas: https://huggingface.co/datasets/AtomicChat/FLUX-3-Image-Klein-pup-Uncensored-GGUF-metrics
- GGUF originales del upsampler (AtomicChat): https://huggingface.co/AtomicChat/FLUX-3-Image-Klein-pup-GGUF
- Modelo generador Klein en GGUF (AtomicChat): https://huggingface.co/AtomicChat/FLUX-3-Image-Klein-GGUF
- Repositorio de la aplicacion Atomic Chat: https://github.com/AtomicBot-ai/Atomic-Chat
- Sitio de Atomic Chat: https://atomic.chat/
- Discord del equipo: https://discord.gg/8wGSsvmg4V
- Perfil en X: https://x.com/atomic_chat_hq
- Generador de imagenes online de Overchat AI (enlace promocional del autor): https://overchat.ai/image/unrestricted-ai-image-generator
