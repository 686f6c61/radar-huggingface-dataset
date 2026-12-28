# mmarreir/Qwen4-35B-A3B-Basalt-Ampere

## Resumen
Qwen4-35B-A3B-Basalt-Ampere es un paquete de inferencia autocontenido en formato `.basalt` del modelo Qwen4-35B-A3B, publicado por el usuario mmarreir. Se construye a partir de la cuantizacion UD-Q4_K_XL en GGUF generada por unsloth y agrupa en un unico archivo los pesos, el tokenizador, el protocolo de chat, la torre de vision (mmproj) y un borrador de bloques DFlash 2 de RadixArk. El objetivo del paquete es permitir la ejecucion del modelo MoE de 35 000 millones de parametros (3000 millones activos) sobre GPUs Ampere, como una RTX 3090, almacenando las hiperconexiones en int8 (`hc8`) para compatibilidad con sm_86 y arquitecturas posteriores.

La relevancia de esta publicacion radica en que las variantes NVFP4 y MXFP8 de Basalt requieren Ada o Blackwell (sm_89+), mientras que este paquete amplia el rango de hardware compatible hacia la generacion Ampere. El modelo base Qwen4-35B-A3B es un transformer Mixture-of-Experts con capacidad multimodal y una ventana de contexto de hasta 1 048 576 tokens. La licencia Apache-2.0 facilita el uso comercial, y el empaquetado unificado reduce la complejidad de despliegue al evitar la gestion separada de multiples artefactos.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | MoE `qwen4exp` (transformer Mixture-of-Experts) |
| Parametros totales | 35B |
| Parametros activos | 3B |
| Longitud de contexto | Hasta 1 048 576 tokens (1M) |
| Tipos de cuantizacion | UD-Q4_K_XL (GGUF de origen); hiperconexiones en int8 (`hc8`); KV cache en int8 configurable |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | `.basalt` (35.7 GiB, archivo unico) |

## Arquitectura y entrenamiento
El modelo base es Qwen/Qwen4-35B-A3B, un transformer Mixture-of-Experts con 35 000 millones de parametros totales y 3000 millones activos por token, identificado internamente como arquitectura `qwen4exp`. El paquete de mmarreir no entrena el modelo, sino que lo cuantiza y lo empaqueta: parte de la cuantizacion UD-Q4_K_XL de unsloth (dos shards GGUF) y de su torre de vision `mmproj-BF16`, y adjunta el borrador DFlash 2 de RadixArk para decodificacion especulativa. La conversion se realiza con la herramienta `tools/convert` de Basalt en modo GGUF, con el drafter ya vinculado.

La innovacion tecnica principal del paquete es el almacenamiento de las hiperconexiones en int8 (`hc8`), lo que rebaja los requisitos de arquitectura y permite ejecutar el modelo en Ampere (sm_86) ademas de Ada y Blackwell. Tambien incorpora el borrador DFlash 2 con su vocabulario de borradores, que acelera la decodificacion mediante especulacion de bloques. No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset original ni el proceso de alineacion (RLHF, DPO u otros) del modelo base.

## Capacidades
- Generacion de texto y razonamiento con una ventana de contexto de hasta 1 048 576 tokens.
- Capacidad de codigo y matematicas, inherente al modelo base Qwen4-35B-A3B (sin datos de benchmarks en la informacion disponible).
- Vision: el paquete incluye la torre `mmproj-BF16` y la configuracion admite `"vision": "dynamic"`.
- Decodificacion especulativa mediante el borrador DFlash 2 (`"drafter": "dflash2"`, `"spec": 8`).
- Servidor con API compatible con OpenAI y Anthropic en el puerto 8080 (`/v1/chat/completions`).
- Model id servido: `Qwen4-35B-A3B UD-Q4_K_XL`.
- Soporte de tool calling, agentes o multilingue: no disponible en la informacion proporcionada.

## Casos de uso
- Servicio de chat local en una RTX 3090 con 400 000 tokens de contexto: la configuracion de referencia elige `max-context` de 400 000 y decodifica unas 145 tokens/s en un flujo con especulacion DFlash 2, util para asistentes de documentacion extensa en un unico equipo.
- Analisis de documentos largos: la ventana de hasta 1M tokens permite cargar repositorios, libros o expedientes completos sin troceado agresivo, seleccionando `kv-resident` y `kv-disk` para que la cache KV no tenga que residir integra en VRAM.
- Aplicaciones de vision: al incluir la torre mmproj y `"vision": "dynamic"`, el modelo puede procesar imagenes junto a texto en el mismo punto de servicio sin artefactos adicionales.
- Prototipado de agentes con API OpenAI/Anthropic: el endpoint `/v1/chat/completions` permite conectar herramientas existentes que esperan esquemas compatibles sin adaptar clientes.
- Experimentacion sobre Ampere: investigadores con GPUs sm_86 pueden ejecutar el modelo sin necesidad de tarjetas Ada o Blackwell, gracias a las hiperconexiones `hc8`.
- Despliegue de un solo archivo: el empaquetado `.basalt` con pesos, tokenizador, protocolo de chat, torre de vision y drafter simplifica la distribucion y verificacion mediante SHA-256 (`c85268b4...`).
- Servicios en Windows: mediante `basalt-launcher` se puede arrancar el servidor en segundo plano, comprobar `/health` y detenerlo, lo que resulta util en estaciones de trabajo Windows con GPU Ampere.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. El unico dato de rendimiento es el reportado por el autor: aproximadamente 145 tokens/s en un flujo con especulacion DFlash 2 sobre una RTX 3090, con 19,6 GiB de pesos colocados en VRAM y un pequeno complemento en RAM.

## Requisitos de hardware
- VRAM estimada: el paquete pesa 35,7 GiB y el autor indica que en una GPU de 24 GB se colocan unos 19,6 GiB de pesos en VRAM (expertos residentes y un pequeno complemento en RAM).
- GPU recomendadas: RTX 3090 (Ampere, sm_86) segun el autor; cualquier GPU sm_86 o superior. Las variantes NVFP4 y MXFP8 de Basalt exigen Ada o Blackwell (sm_89+).
- GPU consumer: si cabe, segun el autor, en una RTX 3090 de 24 GB para el despliegue configurado.
- Opciones de despliegue: servidor Basalt (`basalt serve --config ...`) con API compatible con OpenAI y Anthropic; en Windows, `basalt-launcher`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: aproximadamente 145 tokens/s single-stream con DFlash 2 en RTX 3090; para 1M de contexto se recomienda activar `kv-resident` y `kv-disk` con KV en int8.

## Comparativa con modelos similares
| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Qwen4-35B-A3B (base) | 35B / 3B activos | Hasta 1M | no disponible en la ficha | Modelo original del que parte este paquete |
| mmarreir/Qwen4-35B-A3B-Basalt-Ampere | 35B / 3B activos | Hasta 1M | Apache-2.0 | Paquete `.basalt` UD-Q4_K_XL compatible con Ampere |
| unsloth/Qwen4-35B-A3B-GGUF | 35B / 3B activos | no disponible | no disponible en la ficha | Origen de la cuantizacion UD-Q4_K_XL |
| Variantes NVFP4/MXFP8 de Basalt | 35B / 3B activos | Hasta 1M | no disponible en la ficha | Requieren Ada o Blackwell (sm_89+) |

## Limitaciones y advertencias
- El paquete esta cuantizado a UD-Q4_K_XL: la perdida de precision respecto al modelo base no ha sido evaluada en la informacion disponible.
- Los datos de idiomas soportados y de benchmarks del modelo base no estan disponibles, por lo que no se puede confirmar el rendimiento multilingue ni en tareas estandar.
- Requiere construir Basalt con soporte Ampere (por ejemplo, el fork Basalt-Ampere citado) si se usa una GPU sm_86.
- Para contextos cercanos a 1M es necesario configurar `kv-resident` y, con KV int8, `kv-disk`; no toda la cache KV cabe en VRAM en GPUs de 24 GB.
- Riesgo de alucinacion y sesgos: no hay informacion especifica en la model card.
- La licencia Apache-2.0 se declara en los fondos del paquete, pero no se detallan restricciones adicionales del modelo base.
- El archivo unico de 35,7 GiB debe verificarse con el SHA-256 indicado antes de servir.

## Enlaces
- Hugging Face: https://huggingface.co/mmarreir/Qwen4-35B-A3B-Basalt-Ampere
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Cuantizacion GGUF de origen: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- Drafter DFlash 2: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- Repositorio Basalt: https://github.com/jesdga95/basalt
- Fork Basalt-Ampere: https://github.com/dunkman/Basalt-Ampere
- Lanzador Windows: https://github.com/MarcelodeFreitas/basalt-launcher
