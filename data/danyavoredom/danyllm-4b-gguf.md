# DanyaVoredom/DanyLLM-4B-GGUF

## Resumen

DanyLLM-4B es una distribucion en formato GGUF del modelo Qwen3.5-4B, publicada por el usuario DanyaVoredom. No se trata de un ajuste fino ni de un modelo reentrenado: los pesos son los originales de Qwen3.5-4B y la identidad "DanyLLM" se define exclusivamente mediante instrucciones de sistema incluidas en el repositorio (perfiles de chat y de agente, en ruso e ingles). El autor indica explicitamente que un SFT en ruso sobre esta base degradaba la calidad de conversacion en sus pruebas internas, por lo que opto por no modificar los pesos.

El modelo esta orientado a inferencia en CPU y a flujos de tool calling. El repositorio publica 20 cuantizaciones GGUF (desde IQ2_XS de 1,63 GB hasta BF16 de 8,42 GB), cada una verificada con una prueba de humo determinista que combina una respuesta en ruso, una llamada a la herramienta `get_temperature` para Moscu y una respuesta final que reutiliza el valor devuelto (17).

Su relevancia practica es acotada pero concreta: ofrece un paquete reproducible de cuantizaciones para llama.cpp con mediciones de velocidad y pico de RSS en un x86_64 concreto, plantillas de sistema listas para usar y sumas SHA-256 de cada fichero. Es util para quien necesite desplegar un modelo de 4B con soporte de herramientas en hardware sin GPU, no como sustituto de un modelo conversacional de proposito general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (heredada de Qwen3.5-4B; detalles no disponibles en la informacion proporcionada) |
| Parametros totales | 4.205.751.296 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible en la model card; los comandos de ejemplo usan `-c 2048` |
| Tipos de cuantizacion | BF16, Q8_0, Q6_K, Q5_K_M, Q5_K_S, Q4_K_M, Q4_K_S, Q4_1, Q4_0, Q3_K_L, Q3_K_M, Q3_K_S, IQ4_XS, IQ4_NL, IQ3_M, IQ3_S, IQ3_XS, IQ2_M, IQ2_XS, Q2_K |
| Idiomas soportados | Ruso (ru), ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (20 ficheros); los pesos originales del modelo base son safetensors |

## Arquitectura y entrenamiento

No hay informacion sobre la arquitectura interna de Qwen3.5-4B en el material proporcionado (numero de capas, dimension oculta, atencion, etc.). Lo que si consta es que DanyLLM-4B no introduce ningun cambio en los pesos: BF16, Q8_0 y Q4_K_M proceden de `ggml-org/Qwen3.5-4B-GGUF` (revision `8d43d974efc48399cb58957ad49c8b26bf5a109c`) y Q5_K_M de `unsloth/Qwen3.5-4B-GGUF` (revision `e87f176479d0855a907a41277aca2f8ee7a09523`). El resto de formatos se cuantizaron desde BF16 con una imatrix construida sobre 120 registros rusos de agente y tool calling.

El autor documenta que probo un SFT en ruso sobre la base y que este redujo la calidad de chat en su comparacion interna, motivo por el cual el perfil "DanyLLM" se implementa solo a traves de prompts de sistema (`system-prompt.agent.ru.txt`, `system-prompt.chat.ru.txt` y sus versiones `.en.txt`). La matriz se genero o verifico con llama.cpp b13104 (`60caf033b`) usando `-ngl 0 -t 2 -c 2048 -b 2048 -ub 512 -ctk q8_0 -ctv q8_0 -fa on --jinja`. No se documentan datos de entrenamiento, tokens vistos ni etapas de RLHF/DPO, ya que no se entrena ningun componente.

## Capacidades

- Generacion de texto conversacional en ruso e ingles, con plantilla de chat propia del modelo base.
- Tool calling / function calling mediante plantillas Jinja (`--jinja` en llama.cpp), validado con la funcion `get_temperature`.
- Perfil de agente multi-paso definido por prompt de sistema (`system-prompt.agent.ru.txt`), no por pesos.
- Perfil de chat general definido por prompt de sistema (`system-prompt.chat.ru.txt`).
- Control del modo de razonamiento mediante `chat_template_kwargs.enable_thinking=false` en las peticiones (etiquetas think del modelo base).
- Compatibilidad con endpoints tipo OpenAI (`endpoints_compatible` en los tags del repositorio).
- Inferencia en CPU sin GPU (`-ngl 0`), con atencion flash (`-fa on`) y cache K/V cuantizada a q8_0.

## Casos de uso

- Asistente de tool calling en local sin GPU: enviando `system-prompt.agent.ru.txt` como primer mensaje de sistema y arrancando `llama-server` con `--jinja`, el modelo emite llamadas estructuradas a funciones y reutiliza los valores devueltos en la respuesta final; el autor lo valida con la funcion `get_temperature`.
- Despliegue en hardware de bajos recursos: la cuantizacion IQ2_XS ocupa 1,63 GB y alcanza un pico de RSS de 2626 MiB en la maquina de referencia, lo que permite ejecutarlo en equipos con 4 GB de RAM.
- Servicio HTTP compatible con OpenAI: `llama-server` expone un endpoint local en el puerto indicado, util para integrar el modelo en aplicaciones existentes que ya hablan el formato de la API de OpenAI.
- Automatizacion de tareas en ruso con contexto corto: con `-c 2048` el modelo cubre dialogos de pocos turnos y tareas de extraccion o clasificacion simples, siempre que el prompt quepa en esa ventana.
- Prototipado y evaluacion de agentes: los prompts de sistema de agente y de chat, junto con los conjuntos deterministas de prueba (22 tareas retenidas, `ru_chat` de 12 items), sirven como banco de pruebas reproducible para comparar cuantizaciones antes de fijar una en produccion.
- Verificacion de integridad en pipelines: el repositorio incluye `SHA256SUMS` con el hash de cada fichero, lo que permite validar artefactos en un pipeline de CI antes de desplegarlos.
- Experimentacion con cuantizaciones: al publicar 20 variantes con velocidad y RSS medidos, permite elegir el punto de compromiso tamano/velocidad para una CPU concreta sin tener que generar las cuantizaciones uno mismo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. El autor solo reporta pruebas internas deterministas y mediciones de velocidad en CPU.

Rendimiento medido en x86_64 con llama.cpp b13104, `-ngl 0 -t 2 -c 2048 -b 2048 -ub 512 -ctk q8_0 -ctv q8_0 -fa on --jinja` (las velocidades excluyen el procesamiento del prompt):

| Cuantizacion | Tamano (bytes) | Tokens/s | Pico RSS (MiB) | Prueba de humo |
|---|---:|---:|---:|---|
| Q4_0 | 2.549.798.048 | 3,393 | 5100 | superada |
| Q3_K_S | 2.069.879.968 | 3,140 | 2781 | superada |
| Q4_K_S | 2.563.888.288 | 3,047 | 5081 | superada |
| IQ4_NL | 2.609.435.808 | 2,973 | 4928 | superada |
| Q2_K | 1.915.471.008 | 2,850 | 2915 | superada |
| Q3_K_M | 2.262.064.288 | 2,558 | 3648 | superada |
| Q4_K_M | 3.032.091.584 | 2,489 | 5254 | superada |
| Q3_K_L | 2.421.316.768 | 2,393 | 3116 | superada |
| Q5_K_M | 3.143.656.608 | 2,324 | 3806 | superada |
| Q6_K | 3.464.055.968 | 2,289 | 4109 | superada |
| Q8_0 | 4.482.403.264 | 2,090 | 5081 | superada |
| Q5_K_S | 2.990.036.128 | 2,084 | 3659 | superada |
| Q4_1 | 2.766.967.968 | 2,081 | 3445 | superada |
| IQ4_XS | 2.514.285.728 | 1,869 | 3205 | superada |
| IQ2_XS | 1.630.594.208 | 1,716 | 2626 | superada |
| IQ2_M | 1.741.554.848 | 1,514 | 2749 | superada |
| IQ3_XS | 2.077.580.448 | 1,177 | 3070 | superada |
| BF16 | 8.424.393.664 | 1,157 | 8843 | superada |
| IQ3_M | 2.163.186.848 | 1,066 | 3247 | superada |
| IQ3_S | 2.139.511.968 | 1,027 | 3129 | superada |

Resultados de las pruebas internas con prompt de agente: Q5_K_M y Q8_0 responden 22 de 22 tareas retenidas; en `ru_chat`, Q5_K_M obtiene 7/12, Q8_0 8/12 y Q4_K_M 6/12. El propio autor advierte que estos conjuntos pequenos y deterministas no miden precision general.

## Requisitos de hardware

- Inferencia en CPU: el autor ejecuta todas las cuantizaciones con `-ngl 0`, es decir, sin descarga a GPU.
- RAM: el pico de RSS medido va de 2626 MiB (IQ2_XS) a 8843 MiB (BF16); Q4_K_M requiere 5254 MiB y Q5_K_M 3806 MiB en la configuracion de referencia.
- GPU: no se documenta uso de GPU ni requisitos de VRAM. Al ser GGUF y estar pensado para CPU, puede descargarse a GPU con llama.cpp, pero no hay datos de VRAM ni de rendimiento en GPU en la informacion disponible.
- Despliegue: llama.cpp (`llama-server`) con `--jinja`, `-fa on`, cache K/V en q8_0. No se documentan vLLM, TGI ni Ollama para este repositorio.
- Throughput: entre 1,027 y 3,393 tokens/s segun cuantizacion, medido con 2 hilos (`-t 2`) en un x86_64 no especificado. Son cifras de una sola maquina y no deben extrapolarse.
- Contexto de ejecucion: los comandos de ejemplo fijan `-c 2048`, con batch y micro-batch de 2048 y 512 respectivamente.

## Comparativa con modelos similares

No se dispone de datos de benchmarks del modelo base Qwen3.5-4B ni de alternativas en la informacion proporcionada, por lo que la comparacion se limita a caracteristicas verificables del repositorio.

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| DanyLLM-4B (este) | 4,2 B | no disponible | GGUF (20 cuantizaciones) | Apache-2.0 | Pesos sin modificar, perfil via prompt de sistema, mediciones en CPU |
| Qwen/Qwen3.5-4B | 4,2 B | no disponible | safetensors | no disponible en la informacion | Modelo base; pesos originales |
| ggml-org/Qwen3.5-4B-GGUF | 4,2 B | no disponible | GGUF | no disponible en la informacion | Origen de BF16, Q8_0 y Q4_K_M |
| unsloth/Qwen3.5-4B-GGUF | 4,2 B | no disponible | GGUF | no disponible en la informacion | Origen de Q5_K_M |

## Limitaciones y advertencias

- No es un modelo ajustado: cualquier diferencia de comportamiento frente a Qwen3.5-4B depende del prompt de sistema, no de los pesos. Sin enviar `system-prompt.agent.ru.txt` o `system-prompt.chat.ru.txt`, el perfil "DanyLLM" no existe.
- Las pruebas de calidad son muy limitadas: 22 tareas retenidas y 12 items de `ru_chat` en conjuntos deterministas. El autor lo declara explicitamente; no sirven para estimar precision general ni para comparar con benchmarks publicos.
- Cobertura idiomatica declarada solo para ruso e ingles. El rendimiento en castellano no esta documentado.
- Contexto de ejemplo de 2048 tokens; no se documenta la longitud maxima soportada por el modelo base, por lo que no debe asumirse una ventana mayor sin verificacion.
- Riesgo de alucinacion inherente a un modelo de 4B, agravado en tool calling si el esquema de funciones no se valida del lado del servidor.
- Las velocidades y picos de RSS corresponden a una unica maquina x86_64 con 2 hilos y llama.cpp b13104; no son extrapolables a otro hardware ni a otras versiones del runtime.
- El repositorio pesa 57,0 GB por acumulacion de 20 cuantizaciones; descargar el conjunto completo no suele ser necesario.
- Licencia Apache-2.0 permite uso comercial, pero la licencia del modelo base Qwen3.5-4B no se detalla en la informacion proporcionada y conviene verificarla antes de un despliegue en produccion.
- Repositorio sin descargas ni likes en el momento de la consulta; no hay evidencia de uso por terceros.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/DanyaVoredom/DanyLLM-4B-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- GGUF de origen (BF16, Q8_0, Q4_K_M): https://huggingface.co/ggml-org/Qwen3.5-4B-GGUF (revision `8d43d974efc48399cb58957ad49c8b26bf5a109c`)
- GGUF de origen (Q5_K_M): https://huggingface.co/unsloth/Qwen3.5-4B-GGUF (revision `e87f176479d0855a907a41277aca2f8ee7a09523`)
- llama.cpp (runtime y commit b13104 `60caf033b`): https://github.com/ggml-org/llama.cpp
