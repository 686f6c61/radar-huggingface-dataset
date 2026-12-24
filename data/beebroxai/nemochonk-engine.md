# BeebroxAI/nemochonk-engine

## Resumen

NemoChonk native engine es un motor de inferencia nativo escrito en HIP (ROCm) para ejecutar el modelo cuantizado NemoChonk Flash 422B A24B en formato EXL3 de 3,0 bits por peso. Lo desarrolla BeebroxAI y no contiene pesos de modelo: el repositorio incluye los kernels compilados para dos Radeon AI PRO R9700 (`gfx1201`) y la GPU integrada de un Ryzen AI MAX+ 395 Strix Halo (`gfx1151`), junto con un servidor HTTP compatible con la API de OpenAI montado sobre `libnemochonk.so`.

El objetivo es hacer viable un modelo MoE de 422.000 millones de parametros totales y 24.000 millones activos en hardware de consumo profesional (dos R9700 de 32 GB mas 108 GiB de memoria unificada del Strix Halo), repartiendo trunk, cachés y drafter en la primera R9700, el router en la segunda y 12.874 de los 18.432 expertos en el Strix Halo. Ofrece 1.048.576 posiciones de contexto compartidas entre dos chats concurrentes y decodificacion con drafting (especulativa).

Es relevante porque cubre una franja que las pilas convencionales (vLLM, llama.cpp, ExLlamaV3) no atienden hoy: inferencia multi-GPU hibrida AMD discreta + APU con cuantizacion EXL3 de 3 bits y contexto de un millon de posiciones, con un contrato de despliegue muy estricto (una sola maquina, tres GPU concretas).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (modelo base: mistralai/NemoChonk-Flash-422B-A24B-Preview), formato de pesos EXL3 3,0 bpw; kernels propios en HIP |
| Parametros totales | 422B (modelo base) |
| Parametros activos | 24B (A24B) |
| Longitud de contexto | 1.048.576 posiciones (`NEMO_MAX_SEQ`, compartidas entre dos chats) |
| Tipos de cuantizacion | EXL3 3,0 bits por peso |
| Idiomas soportados | Ingles (unico idioma declarado) |
| Licencia | Apache 2.0 para el repositorio del motor; los pesos base estan bajo Mistral 5 Ecosystem Open-Weight License |
| Formato de pesos | Safetensors cuantizado (36 shards base, `model-mtp.safetensors`, `head-mtp.safetensors`, `tokenizer.json`), 164 GiB en disco, 176 GB de descarga |

Datos adicionales de despliegue:

| Parametro | Valor |
|---|---|
| Tamano del repositorio | 0,2 GB (solo motor y scripts) |
| Hardware obligatorio | 2x Radeon AI PRO R9700 (32 GB cada una) + Strix Halo con 108 GiB asignados a GPU (`ttm.pages_limit`) |
| Sistema operativo | Linux x86-64, driver `amdgpu`, glibc >= 2.38, libstdc++ de GCC >= 13.2 |
| Requisitos de sistema | Acceso a `/dev/kfd` y `/dev/dri/renderD*`; `ulimit -l` ilimitado (2,8 GB bloqueados en RAM) |
| Concurrencia | 2 peticiones simultaneas; el resto encolan |
| Puertos por defecto | `--port 8731`, `--host 0.0.0.0` |

## Arquitectura y entrenamiento

El motor ejecuta una mezcla de expertos cuantizada a 3,0 bits por peso (EXL3, formato de ExLlamaV3) con 422.000 millones de parametros totales y 24.000 millones activos. El reparto de memoria es manual y fijo: la R9700-0 aloja el trunk, las cachés y el drafter; la R9700-1, el router; el Strix Halo, 12.874 de los 18.432 expertos. La API HTTP y el motor conviven en un mismo proceso Python que llama a `libnemochonk.so`, donde viven los pesos repartidos entre las tres GPU. Los kernels estan escritos en HIP especificamente para `gfx1201` y `gfx1151`.

No hay informacion sobre el entrenamiento del modelo base en la documentacion disponible: tampoco se declara numero de tokens, composicion del dataset, ni si hubo RLHF o DPO. La cuantizacion de 3,0 bits la produjo Mia's AI Lab y BeebroxAI publica una copia sin modificar. El motor soporta `reasoning_effort` con cuatro niveles (`none`, `low`, `high`, `max`) y decodificacion con drafting sobre `model-mtp.safetensors` (especulativa con cabeza MTP), ademas de reutilizacion de prefijo: una peticion de seguimiento reaprovecha los tokens compartidos con anteriores. El decodificado es voraz salvo que `temperature` sea mayor que 0; `top_p`, `min_p` y `seed` funcionan, y parametros no soportados como `stop` devuelven HTTP 400.

## Capacidades

- Generacion de texto y razonamiento con control explicito de esfuerzo (`reasoning_effort`: `none`, `low`, `high` por defecto, `max`), devuelto en `reasoning_content`.
- Tool calling / function calling, con las llamadas expuestas en `tool_calls`.
- Contexto de 1.048.576 posiciones compartidas entre dos chats concurrentes, con reutilizacion de prefijo entre peticiones relacionadas.
- Decodificacion especulativa con drafter MTP (`model-mtp.safetensors` y `head-mtp.safetensors`).
- API compatible con OpenAI: `/v1/chat/completions`, `/v1/completions`, `/v1/models`, `/v1/status`, `/health`, `/slots` y `/metrics`.
- Parada por defecto a 32.768 tokens si no se especifica `max_tokens`.
- Solo texto: no se declara soporte de vision ni de audio.
- Multilingue: no disponible; unicamente ingles declarado.

## Casos de uso

- Analisis de repositorios o corpus largos en una sola pasada: con 1.048.576 posiciones y reutilizacion de prefijo, se puede cargar un arbol de codigo o una coleccion documental y hacer preguntas sucesivas sin reenviar el contexto completo.
- Integracion como backend compatible con OpenAI: cualquier cliente que hable con `/v1/chat/completions` (SDK de OpenAI, LangChain, librerias de agentes) apunta a `127.0.0.1:8735` sin cambios en el codigo de aplicacion.
- Agentes y automatizacion con herramientas: `tool_calls` y `reasoning_effort` permiten orquestar cadenas multi-paso con esfuerzo de razonamiento alto o maximo en los pasos criticos y bajo en los rutinarios.
- Evaluacion y prototipado de cuantizaciones de 3 bits: util para investigadores que quieran medir el impacto de EXL3 3,0 bpw frente a versiones en mas precision sobre el mismo modelo base, comparando salidas con la misma semilla.
- Servicio local de produccion con dos usuarios simultaneos: el motor acepta dos peticiones en paralelo; con 71 tokens/s agregados en dos chats, cubre casos de baja concurrencia (equipos pequenos, asistentes internos) con datos que no salen de la maquina.
- Laboratorio de investigacion con contexto extremo: validar estrategias de recuperacion o razonamiento sobre ventanas de cientos de miles de tokens, con datos reales de latencia de prefill (7,0-7,2 s para una peticion de 8.192 tokens).
- Entorno de demostracion para partners AMD/ROCm: el paquete incluye ROCm y Python 3.12 dentro del archivo, por lo que una maquina documentada en `CONFIGURATION.md` levanta el sistema en unos 80 s de carga de modelo.

## Benchmarks y rendimiento

Medidas de velocidad publicadas por el autor (maquina de `CONFIGURATION.md`, 1.048.576 posiciones, drafting activado):

| Metrica | Valor |
|---|---|
| Carga del modelo | 80 s |
| Un chat (media de 69 respuestas) | 17,1 ms por token |
| Un chat, tokens por segundo | 55 |
| Dos chats simultaneos, tokens por segundo | 71 |
| Prefill de 8.192 tokens tras un minuto de reposo | 7,0 a 7,2 s |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K ni similares) en la informacion disponible.

## Requisitos de hardware

- VRAM total necesaria: los pesos ocupan 164 GiB repartidos en tres GPU (dos R9700 de 32 GB y aproximadamente 108 GiB en el Strix Halo). El reparto llena las tres GPU casi por completo.
- GPU admitidas: exclusivamente Radeon AI PRO R9700 (`gfx1201`) como dispositivos HIP 0 y 1 y Ryzen AI MAX+ 395 Strix Halo (`gfx1151`) como dispositivo 2. El autor indica que no entra en otras GPU ni con menos memoria.
- No cabe en GPU de consumo (RTX 4090, 5090, 7900 XTX, etc.).
- CPU y sistema: Linux x86-64 con driver `amdgpu`, glibc 2.38 o superior, libstdc++ de GCC 13.2 o superior, acceso a `/dev/kfd` y `/dev/dri/renderD*`, `ulimit -l` ilimitado.
- Despliegue: motores incluidos en el archivo (ROCm y Python 3.12 empaquetados, sin instalacion). No hay soporte para vLLM, llama.cpp, TGI ni Ollama.
- Exclusividad: un solo proceso puede usar las GPU a la vez, controlado con `/var/tmp/nemochonk-gpu.lock`.
- Latencia y throughput: 17,1 ms/token con un chat y 71 tokens/s con dos; prefill de 8.192 tokens en 7,0-7,2 s; carga inicial de 80 s.

## Comparativa con modelos similares

| Criterio | NemoChonk engine (BeebroxAI) | mistralai/NemoChonk-Flash-422B-A24B-Preview | ExLlamaV3 (formato EXL3) |
|---|---|---|---|
| Tipo | Motor de inferencia | Modelo base en pesos completos | Biblioteca de inferencia |
| Parametros | 422B / 24B activos | 422B / 24B activos | Aplica a multiples modelos |
| Contexto | 1.048.576 posiciones | No disponible | Depende del modelo |
| Hardware | 2x R9700 + Strix Halo (ROCm/HIP) | No disponible | NVIDIA, AMD via ROCm |
| Licencia | Apache 2.0 (motor) | Mistral 5 Ecosystem Open-Weight | No disponible |
| Disponibilidad | Paquete binario en release + GitHub | Hugging Face | GitHub, PyPI |

El motor propietario de BeebroxAI no es intercambiable con otras pilas: el reparto de expertos y los kernels HIP estan fijados a `gfx1201` y `gfx1151`, de modo que las alternativas genericas (ExLlamaV3, vLLM) no ofrecen equivalente para este modelo en este hardware. No se dispone de datos de rendimiento para comparativas cuantitativas.

## Limitaciones y advertencias

- Portabilidad nula: solo funciona en la configuracion exacta de tres GPU documentada; no hay soporte para otro hardware, ni para menos memoria, ni para Windows.
- Un solo proceso por maquina: el lock `/var/tmp/nemochonk-gpu.lock` bloquea cualquier otro uso concurrente de las GPU, incluso por otros programas.
- El servidor HTTP no tiene autenticacion; el autor recomienda `127.0.0.1` fuera de redes de confianza.
- El modelo base es de Mistral AI bajo Mistral 5 Ecosystem Open-Weight License: hay que revisar los terminos de esa licencia para uso comercial, no basta con el Apache 2.0 del motor.
- Riesgo de alucinacion: el propio autor advierte que por encima de aproximadamente 260.000 tokens el modelo empieza a mezclar hechos. El contexto declarado (1.048.576) no equivale a fiabilidad efectiva en ese rango.
- Solo ingles declarado; no hay garantia de calidad en castellano u otros idiomas.
- Solo texto: no hay vision ni audio.
- Concurrencia muy baja (dos peticiones) y sin batching dinamico masivo; no adecuado para cargas con usuarios simultaneos.
- API parcial: parametros de OpenAI no soportados (por ejemplo `stop`) devuelven 400; conviene revisar la compatibilidad del cliente antes de integrar.
- La cuantizacion de 3,0 bits puede degradar el rendimiento del modelo base; no se publican evaluaciones de calidad que lo cuantifiquen.
- El manifiesto de checkpoint es fijo: otras copias del modelo EXL3 de 3,0 bpw (por ejemplo `raulwesche/...`) tienen particionado distinto y no funcionan con este motor.
- Estado del proyecto: 0 descargas y 0 likes en el momento de la consulta; la pagina original de Mia's AI Lab no abria el 24 de diciembre de 2026, la reproducibilidad depende de la copia de BeebroxAI.

## Enlaces

- Repositorio del motor: https://huggingface.co/BeebroxAI/nemochonk-engine
- Release binaria: https://huggingface.co/BeebroxAI/nemochonk-engine/tree/main/release
- GitHub de BeebroxAI nemochonk-engine: https://github.com/BeebroxAI/nemochonk-engine
- Release p45 en GitHub: https://github.com/BeebroxAI/nemochonk-engine/releases/tag/p45
- Pesos base (copia propia): https://huggingface.co/BeebroxAI/NemoChonk-Flash-422B-A24B-Preview-EXL3-3.0bpw
- Head MTP (TensorFold): https://huggingface.co/jayleaton/NemoChonk-Flash-422B-A24B-EXL3-TensorFold
- Cuantizacion original: https://huggingface.co/Mia-AiLab
- Version EXL3 3,0 bpw alternativa (no compatible con el manifiesto): https://huggingface.co/raulwesche/NemoChonk-Flash-422B-A24B-EXL3-3.0bpw
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Flash-422B-A24B-Preview
- Licencia del modelo base: https://huggingface.co/mistralai/NemoChonk-Flash-422B-A24B-Preview/blob/main/LICENSE.md
- ExLlamaV3 (formato EXL3): https://github.com/turboderp-org/exllamav3
