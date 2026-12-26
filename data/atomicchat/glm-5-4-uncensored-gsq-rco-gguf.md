# AtomicChat/GLM-5.4-Uncensored-GSQ-RCO-GGUF

## Resumen

GLM-5.4-Uncensored-GSQ-RCO-GGUF es una cuantizacion experimental en formato GGUF del modelo GLM-5.4 de Z.ai, publicada por AtomicChat el 23 de diciembre de 2026. Se trata de una variante MoE de aproximadamente 743.000 millones de parametros totales cuyo rasgo diferencial es que incorpora una edicion de pesos orientada a eliminar rechazos ("uncensored"): no requiere LoRA adicional ni adaptadores en tiempo de ejecucion, ya que la modificacion esta integrada en los propios tensores.

La distribucion se ofrece en dos builds de cuantizacion de muy baja precision, IQ1_M (185,00 GB en cinco ficheros GGUF) e IQ2_XXS (211,42 GB en seis ficheros), ambas generadas con el metodo GSQ-RCO e imatrix. El repo ocupa 396,5 GB en total y suma 37.926 descargas y 146 likes. Su relevancia radica en que permite ejecutar un modelo de escala frontera en hardware de consumo o en servidores modestos mediante offload a RAM/NVMe, a cambio de una precision numerica muy agresiva.

El modelo base es zai-org/GLM-5.4-BF16 y hereda la licencia "glm-5.4" (campo `license: other`). Es un modelo solo texto, orientado a generacion conversacional, y la model card advierte de que el soporte en llama.cpp y Atomic Chat depende de PRs y commits especificos con soporte para "GLM Loop".

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mezcla de expertos, GLM-5.4); el autor indica "GLM Loop" con 28 de 78 bloques ejecutados dos veces con entradas de KV cache separadas |
| Parametros totales | 743.377.032.194 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible en la ficha (los ejemplos de llama-server usan `-c 4096`) |
| Tipos de cuantizacion | IQ1_M (GSQ-RCO, 185,00 GB, 5 partes) e IQ2_XXS (GSQ-RCO, 211,42 GB, 6 partes); ambos con imatrix |
| Idiomas soportados | no disponible |
| Licencia | glm-5.4 (`license: other`), con enlace al texto de licencia del modelo base |
| Formato de pesos | GGUF (multi-parte, shards de 00001-of-00005 y 00001-of-00006) |

## Arquitectura y entrenamiento

El modelo deriva de zai-org/GLM-5.4-BF16, una arquitectura de mezcla de expertos segun los metadatos (`moe`) y el recuento de pesos completos del Hub (743.377.032.194 parametros). La model card de la build cuantizada menciona un mecanismo denominado "GLM Loop" que afecta al bucle de inferencia: de los 78 bloques de pesos, 28 se ejecutan dos veces con entradas de KV cache independientes. Esta peculiaridad exige un runtime con soporte especifico (llama.cpp PR #35707 o los commits de referencia de AtomicBot-ai/llama.cpp) y tiene impacto directo en memoria y latencia.

No se documentan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset, ni si el modelo base empleo RLHF, DPO u otro metodo de alineacion. Respecto a la cuantizacion, AtomicChat aplica su esquema GSQ-RCO con imatrix sobre el BF16 del modelo base y aplica una edicion de rechazo ("refusal edit") sobre los pesos, depositada en el repositorio; los adaptadores de cribado y ficheros del experimento se publican aparte en AtomicChat/GLM-5.4-Ablit. El autor indica que la cuantizacion IQ2_XXS elimina menos rechazos que IQ1_M, de modo que la agresividad de la edicion no es uniforme entre builds. Los tamanos de descarga excluyen KV cache y buffers de ejecucion.

## Capacidades

- Generacion de texto conversacional en modalidad solo texto, con plantilla Jinja (`--jinja`).
- Inferencia de razonamiento y generacion de codigo a escala de modelo frontera, condicionada al modelo base GLM-5.4.
- Comportamiento "uncensored": la edicion de rechazo esta embebida en los pesos y no necesita LoRA adicional; la intensidad varia entre IQ1_M e IQ2_XXS segun la evaluacion del autor.
- Ejecucion de un ciclo de inferencia extendido ("GLM Loop") con recirculacion de bloques de pesos y entradas de KV cache separadas.
- Soporte de tool calling y agentes: no confirmado explicitamente en la informacion disponible, aunque la model card menciona que los contextos largos y las llamadas a herramientas estan entre los escenarios no validados en el prototipo de offload propuesto.
- Capacidades multilingues: no disponible.
- Vision, audio u otras modalidades: no disponibles; el autor califica explicitamente la cuantizacion como "text-only".

## Casos de uso

- Experimentacion local con modelos de escala frontera: desplegar un MoE de 743.000 millones de parametros en una sola maquina con ocho A100 de 40 GB usando `llama-server -ngl 999`, como documenta el autor, para evaluar calidad frente al BF16 original.
- Investigacion sobre alineacion y rechazos: comparar los dos builds (IQ1_M frente a IQ2_XXS) junto con los adaptadores publicados en AtomicChat/GLM-5.4-Ablit para medir como varia la tasa de rechazos segun la precision de cuantizacion.
- Servidor de chat privado autoalojado: montar `llama-server` en localhost con plantilla Jinja y una ventana de 4096 tokens para conversaciones sin envio externo de datos, util en entornos con requisitos de confidencialidad.
- Prototipado de agentes de texto en entornos aislados: usar la API HTTP compatible de llama-server (`--host 127.0.0.1 --port 8080 --np 1`) para integrar el modelo en un pipeline de pruebas offline con un unico slot de decodificacion.
- Validacion de infraestructura de inferencia para MoE multi-shard: probar carga de ficheros GGUF particionados (5 o 6 partes), verificacion de integridad SHA-256 y colocacion de pipeline paralelo en varias GPU antes de llevar el modelo a produccion.
- Analisis comparativo de cuantizaciones extremas: emplear el repo como referencia empirica del coste en calidad de IQ1_M (185,00 GB) frente a IQ2_XXS (211,42 GB), con el propio modelo base BF16 como linea base.
- Escenarios de offload hibrido GPU/RAM/NVMe: el autor propone un entorno de 12 GB de GPU con 32 o 64 GB de RAM y NVMe como configuracion objetivo de prueba para contextos largos y llamadas a herramientas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo aporta evaluaciones de fidelidad de cuantizacion y de estabilidad de carga: cargas repetidas de IQ2_XXS en la misma colocacion de GPU dieron distribuciones identicas del primer token en 15 prompts de validacion, mientras que una recarga de un shard de la build editada cambio el token superior en 4 de 15 prompts (KL media top-50 de 0,156) y una recarga de la build sin editar lo cambio en 1 de 15 (media 0,056). Para IQ1_M, ocho entradas cortas en CPU produjeron logits identicos con el commit 24cc58d.

## Requisitos de hardware

- Peso en disco: 185,00 GB para IQ1_M (5 ficheros) y 211,42 GB para IQ2_XXS (6 ficheros); ambos excluyen KV cache y buffers de runtime.
- Configuracion de referencia del autor: ocho A100 de 40 GB con `-ngl 999` y `-c 4096`. El autor advierte de que llama-server puede recurrir a una colocacion de GPU distinta al recargar si el buffer de computo CUDA no encaja en el intento de pipeline paralelo.
- Cabe en GPU de consumo: no con offload completo; el autor solo propone como objetivo un entorno de 12 GB de VRAM con 32 o 64 GB de RAM y offload a NVMe, calificado como propuesta y no validado en la informacion disponible.
- Motores de ejecucion: llama.cpp (requiere soporte GLM Loop, PR #35707, o los commits de AtomicBot-ai/llama.cpp 2f8813f para GPU y 24cc58d para CPU), llama-server y Atomic Chat (soporte en desarrollo). No se mencionan vLLM, TGI ni Ollama.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion / formato | Licencia | Notas |
|---|---|---|---|---|---|
| GLM-5.4-Uncensored-GSQ-RCO (IQ1_M / IQ2_XXS) | 743.377.032.194 | no disponible | GGUF IQ1_M (185,00 GB) e IQ2_XXS (211,42 GB) | glm-5.4 (`other`) | Edicion de rechazo en pesos; 37.926 descargas, 146 likes |
| zai-org/GLM-5.4-BF16 | 743.377.032.194 (base) | no disponible | BF16 safetensors | glm-5.4 | Modelo base sin cuantizar y sin edicion |
| AtomicChat/GLM-5.4-GSQ-RCO-GGUF | 743.377.032.194 (base) | no disponible | GGUF GSQ-RCO | glm-5.4 | Misma cuantizacion sin edicion de rechazo |
| AtomicChat/GLM-5.3-GGUF | no disponible | no disponible | GGUF | no disponible | Generacion anterior de la familia GLM en el mismo catalogo |

## Limitaciones y advertencias

- Precision muy baja de cuantizacion: IQ1_M e IQ2_XXS estan en el extremo inferior de la escala de bits; el autor advierte de que IQ1_M elimina menos rechazos que IQ2_XXS, lo que evidencia cambios de comportamiento segun el build.
- Edicion de seguridad eliminada: al retirar los mecanismos de rechazo en los pesos, el modelo puede producir contenido que el original bloquearia; no hay evaluacion publicada de seguridad, sesgos ni tasas de alucinacion.
- Dependencia de un runtime no estable: sin el soporte GLM Loop de llama.cpp PR #35707 el modelo no se ejecuta correctamente; las pruebas se hicieron sobre commits concretos de un fork (AtomicBot-ai/llama.cpp).
- Inestabilidad observada en recargas: recargar un shard cambio el token superior en 4 de 15 prompts en la build editada, lo que desaconseja usarlo como sistema de comparacion sin control de estado.
- Integridad obligatoria: hay que verificar las sumas SHA-256 y mantener las 5 o 6 partes en el mismo directorio; las builds no son intercambiables y requieren directorios separados.
- Licencia "glm-5.4" con campo `other`: las condiciones de uso comercial deben revisarse en el enlace de licencia del modelo base antes de desplegar en produccion.
- Contexto y tool calling no validados en offload: el autor indica que los contextos largos y las llamadas a herramientas estan pendientes de prueba en el esquema propuesto.
- Idiomas soportados no documentados en la ficha; la cuantizacion es solo texto.
- La build es experimental y su soporte en Atomic Chat sigue en desarrollo.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/AtomicChat/GLM-5.4-Uncensored-GSQ-RCO-GGUF
- Ficheros del repo: https://huggingface.co/AtomicChat/GLM-5.4-Uncensored-GSQ-RCO-GGUF/tree/main
- Sumas de verificacion SHA-256: https://huggingface.co/AtomicChat/GLM-5.4-Uncensored-GSQ-RCO-GGUF/blob/main/SHA256SUMS
- Modelo base zai-org/GLM-5.4: https://huggingface.co/zai-org/GLM-5.4
- Modelo base BF16: https://huggingface.co/zai-org/GLM-5.4-BF16
- Licencia del modelo base: https://huggingface.co/zai-org/GLM-5.4-BF16/blob/cc29741e07738f2658a64edb0279031cff54cac4/LICENSE
- Build sin editar: https://huggingface.co/AtomicChat/GLM-5.4-GSQ-RCO-GGUF
- Adaptadores de cribado y ficheros del experimento: https://huggingface.co/AtomicChat/GLM-5.4-Ablit
- GLM-5.3 GGUF: https://huggingface.co/AtomicChat/GLM-5.3-GGUF
- llama.cpp PR #35707: https://github.com/ggml-org/llama.cpp/pull/35707
- Fork llama.cpp de AtomicBot (commit GPU): https://github.com/AtomicBot-ai/llama.cpp/commit/2f8813fff5d54c2c8fbf736daddb16d0b0650890
- Fork llama.cpp de AtomicBot (commit CPU): https://github.com/AtomicBot-ai/llama.cpp/commit/24cc58d7fc4d439bc5a736f8c1813ef7aefece57
- Atomic Chat: https://atomic.chat/
- Repositorio Atomic Chat: https://github.com/AtomicBot-ai/Atomic-Chat
- Discord de AtomicChat: https://discord.gg/8wGSsvmg4V
- Perfil en X: https://x.com/atomic_chat_hq
- API no censurada de AIML API: https://aimlapi.com/uncensored-ai
