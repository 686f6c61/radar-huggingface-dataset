# esdx10/Huihui-DeepSeek-V4-Flash-abliterated-ds4-GGUF

## Resumen

Huihui-DeepSeek-V4-Flash-abliterated-ds4-GGUF es una version cuantizada en formato GGUF del modelo DeepSeek-V4-Flash de deepseek-ai, publicada por el usuario esdx10 (con trabajo de cuantizacion atribuido a antirez y huihui.ai). El modelo base es una arquitectura Mixture-of-Experts (MoE) con 284.334.567.511 parametros totales segun los metadatos del Hub, y esta version ha sido sometida a un proceso de "abliteration" que reduce los filtros de seguridad del modelo original, produciendo una variante sin censura.

La relevancia de esta publicacion es practica: ofrece cuantizaciones de 2 y 4 bits disenadas especificamente para los motores de inferencia ds4 (antirez/ds4) y llama.cpp, con soporte para Apple Silicon (Metal) y NVIDIA CUDA. Esto permite ejecutar un modelo MoE de gran tamano en hardware de consumo o estaciones de trabajo con 96-256 GB de memoria, algo inviable con los pesos en BF16.

El repositorio ocupa 168,4 GB e incluye cinco ficheros GGUF (cuatro cuantizaciones del modelo principal y un fichero MTP opcional para decodificacion especulativa). La licencia declarada es MIT, aunque la model card incluye avisos explicitos sobre riesgos de contenido sensible y recomienda uso experimental o de investigacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE), transformer; pesos en GGUF con expertos enrutados cuantizados |
| Parametros totales | 284.334.567.511 (metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | 131.072 tokens (valor usado en el ejemplo de servidor ds4 con `--ctx 131072`) |
| Tipos de cuantizacion | IQ2_XXS, Q2_K, Q4_K (expertos enrutados); Q8_0, F16, F32 para el resto de tensores |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (safetensors no disponible en este repo) |

Detalle de ficheros:

| Fichero | Tamano | Expertos enrutados (`ffn_{gate,up,down}_exps`) | Resto |
|---|---:|---|---|
| `Huihui-DeepSeek-V4-Flash-BF16-abliterated-ds4-Q2.gguf` | 80,8 GiB | `IQ2_XXS` (gate, up) + `Q2_K` (down) | `Q8_0` attn proj / shared experts / output, `F16` router + embed + indexer + compressor + HC, `F32` norms / sinks / bias |
| `Huihui-DeepSeek-V4-Flash-BF16-abliterated-ds4-IQ2_XXS.gguf` | 74,7 GiB | `IQ2_XXS` (gate, up, down) | igual que arriba |
| `Huihui-DeepSeek-V4-Flash-BF16-abliterated-ds4-Q2_K.gguf` | 92,8 GiB | `Q2_K` (gate, up, down) | igual que arriba |
| `Huihui-DeepSeek-V4-Flash-BF16-abliterated-ds4-Q4_K.gguf` | 153 GiB | `Q4_K` (gate, up, down) | igual que arriba |
| `DeepSeek-V4-Flash-MTP-Q4K-Q8_0-F32.gguf` | 3,6 GiB | soporte MTP / decodificacion especulativa (opcional, no autonomo) | no aplica |

## Arquitectura y entrenamiento

El modelo base es DeepSeek-V4-Flash, una arquitectura Mixture-of-Experts con 284.334.567.511 parametros totales. La cuantizacion aplica un esquema mixto: los expertos enrutados (`ffn_gate_exps`, `ffn_up_exps`, `ffn_down_exps`) se cuantizan de forma agresiva a 2 o 4 bits (IQ2_XXS, Q2_K, Q4_K), mientras que las proyecciones de atencion, los expertos compartidos y la salida se mantienen en Q8_0; el router, los embeddings, el indexer, el compressor y el modulo HC en F16; y las normas, sinks y bias en F32. Esta separacion preserva la precision de los componentes sensibles del MoE mientras reduce drasticamente el peso de la parte dominante en parametros.

La variante "abliterated" se obtiene mediante abliteration, una tecnica que modifica los pesos para eliminar direcciones asociadas a rechazos, reduciendo la tasa de negativas del modelo original. El fichero MTP (Multi-Token Prediction) es opcional y habilita decodificacion especulativa cuando se empareja con los modelos principales. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO en el modelo base dentro de la informacion proporcionada.

## Capacidades

- Generacion de texto conversacional en formato chat (etiqueta `conversational` en el Hub).
- Razonamiento y generacion de codigo; la model card indica que la version Q2 "deberia ser adecuada para escribir codigo".
- Capacidad multilingue: no disponible en la informacion proporcionada.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible de forma explicita.
- Decodificacion especulativa mediante el fichero MTP opcional.
- Ejecucion multi-GPU por reparto de capas en ds4 y en llama.cpp-deepseek-v4-flash-cuda.
- Modo sin censura (abliterated): filtros de seguridad reducidos de forma significativa.

## Casos de uso

- Investigacion sobre alineacion y seguridad: el modelo permite estudiar el comportamiento de un MoE grande con filtros reducidos en entornos controlados, comparando sus respuestas frente al modelo base DeepSeek-V4-Flash.
- Generacion de codigo en local: con la cuantizacion Q2 (80,8 GiB) o IQ2_XXS (74,7 GiB) puede ejecutarse en un Mac de 128 GB y generar codigo sin depender de APIs externas, segun la recomendacion de la model card.
- Despliegue en estaciones de trabajo con GPU unica: con una RTX 6000 Pro de 96 GB y la cuantizacion Q2 se han reportado mas de 35 tokens por segundo en el entorno de prueba del autor.
- Servidor de chat con contexto largo: el servidor ds4 admite `--ctx 131072` y cache KV en disco (`--kv-disk-dir`), adecuado para conversaciones multi-turno con documentos extensos.
- Aceleracion multi-GPU en una misma maquina: los parches UDS (Unix Domain Socket) y Tensor-Parallel de huihui-support permiten repartir capas entre varias GPU consumer, util para prototipos de inferencia distribuida local.
- Evaluacion de cuantizaciones: el repositorio ofrece cuatro niveles de cuantizacion del mismo modelo, lo que permite medir el impacto de IQ2_XXS frente a Q2_K y Q4_K en calidad y velocidad.
- Experimentos de decodificacion especulativa: el fichero MTP de 3,6 GiB permite medir ganancias de throughput al emparejarlo con las cuantizaciones principales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

El unico dato de rendimiento proporcionado es empirico: mas de 35 tokens por segundo en Windows/WSL2/Ubuntu 24.04 con una RTX 6000 Pro (96 GB) y CUDA 13.0, usando la cuantizacion Q2. No se han probado otros entornos, incluido Apple.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: Q2 80,8 GiB, IQ2_XXS 74,7 GiB, Q2_K 92,8 GiB, Q4_K 153 GiB, mas el fichero MTP de 3,6 GiB si se usa decodificacion especulativa.
- Recomendacion del autor: Q2 en Mac de 128 GB; Q4 en maquinas con 256 GB de RAM o mas.
- GPU probadas: RTX 6000 Pro (96 GB). Hardware soportado segun la model card: DGX Spark y RTX 6000 Pro en CUDA; MacBook con 96 GB de RAM y Mac Studio en Metal.
- GPU consumer: no cabe en GPU consumer de 24 GB; requiere configuraciones de 96 GB o superiores, o reparto multi-GPU.
- Opciones de despliegue: ds4 (antirez/ds4) en CLI y servidor, y llama.cpp-deepseek-v4-flash-cuda (Fringe210) con soporte multi-GPU. vLLM, Ollama y TGI no aparecen en la informacion disponible.
- Throughput estimado: mas de 35 tokens por segundo con Q2 en RTX 6000 Pro. Latencia no disponible.
- El servidor ds4 admite cache KV en disco (`--kv-disk-space-mb 32768`) y limite de potencia (`--power 75`).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Huihui-DeepSeek-V4-Flash-abliterated-ds4-GGUF | 284,3 B (MoE) | 131.072 | GGUF IQ2_XXS / Q2_K / Q4_K | MIT | Hugging Face (este repo) |
| deepseek-ai/DeepSeek-V4-Flash | no disponible | no disponible | pesos originales | no disponible | Hugging Face (modelo base) |
| antirez/deepseek-v4-gguf (DeepSeek-V4-Flash-IQ2XXS-w2Q2K-AProjQ8-SExpQ8-OutQ8-chat-v2.gguf) | no disponible | no disponible | GGUF IQ2_XXS / Q2_K | no disponible | Hugging Face |

La diferencia principal frente al modelo base es la abliteration y la cuantizacion para ds4/llama.cpp; frente a la version de antirez, esta variante incorpora la abliteration y los parches de aceleracion de huihui-support. No se dispone de datos comparativos de rendimiento entre ellas.

## Limitaciones y advertencias

- Filtros de seguridad reducidos de forma significativa: puede generar contenido sensible, controvertido o inapropiado; la model card desaconseja su uso en aplicaciones publicas o comerciales de cara al usuario.
- La cuantizacion Q2 presenta una tasa de rechazo apreciable; el autor indica que deberia ser aceptable para codigo, mientras que el resto de versiones siguen en pruebas.
- Riesgo de alucinacion y degradacion de calidad por la cuantizacion a 2 bits de los expertos enrutados; no hay evaluaciones publicadas que cuantifiquen esta perdida.
- La cuantizacion esta optimizada para ds4 y llama.cpp; puede no funcionar en otros motores, y el fichero MTP requiere un cargador especifico.
- Idiomas soportados no disponibles en la informacion proporcionada.
- La licencia MIT se declara en el repo, pero la model card recomienda uso de investigacion o experimental y declara que huihui.ai no asume responsabilidad por las consecuencias de su uso.
- Solo se ha probado hardware concreto (RTX 6000 Pro); el resto de configuraciones no esta verificado.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin senales de validacion por parte de la comunidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/esdx10/Huihui-DeepSeek-V4-Flash-abliterated-ds4-GGUF
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4-Flash
- Motor ds4: https://github.com/antirez/ds4
- llama.cpp con soporte CUDA para DeepSeek-V4-Flash: https://github.com/Fringe210/llama.cpp-deepseek-v4-flash-cuda
- Parche UDS de ds4: https://github.com/huihui-support/ds4/tree/uds
- Parche Tensor-Parallel de ds4: https://github.com/huihui-support/ds4/tree/tp
- Cuantizaciones de referencia de antirez: https://huggingface.co/antirez/deepseek-v4-gguf/tree/main
- Cuenta de soporte: https://x.com/support_huihui
