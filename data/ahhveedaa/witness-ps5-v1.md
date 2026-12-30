# AhhVeeDaa/WITNESS-PS5-v1

## Resumen

WITNESS-PS5-v1 es un proyecto publicado en Hugging Face por AhhVeeDaa (AVD Studios / LA VIE TECH LTD) que no distribuye pesos de un modelo de lenguaje propio, sino una distribucion de software de "compañero de IA" orientada al ecosistema PlayStation 5. El repositorio empaqueta WITNESS CORE (`identity/`, `memory/`, `runtime/`, `interfaces/ps5-ui/`), un cliente WebView experimental para OrbisOS, cartuchos de persona `.wcart` y artefactos de distribucion (`WITNESS_PS5_USB.tar.gz`, `WITNESS_PS5_BD.iso`, `RELEASE_SHA256SUMS.txt`).

La inferencia real se delega en modelos externos que el usuario debe descargar por separado (`Qwen3-4B`, `Qwen3-8B Q4_K_M`, `Phi-4-mini`, entre otros) y en runtimes tambien externos (`llama.cpp` con `ggml-vulkan` y `Ollama`). El sistema se presenta como "local-first": memoria en SQLite en modo WAL con trazabilidad de procedencia, snapshot de identidad versionado (`1.1.0`, con `1.0.0` para rollback) y una API local compatible con OpenAI (`GET /v1/models`, `POST /v1/chat/completions`).

Es relevante ahora por su enfoque de despliegue en hardware no convencional: propone inferencia directa en PS5 con Linux (`ps5-linux-loader`, GPU Oberon/Oberon Plus) mediante Vulkan sin CUDA, un modo "compañero externo" en Mac, Linux o mini-PC por LAN, y un cliente ligero de unos 72 MB de RAM para OrbisOS que evita cargar pesos en la consola. El tamano del repositorio es de 0.0 GB, por lo que no contiene pesos de modelo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No es un modelo de pesos propio: distribucion de runtime y capa de identidad/memoria sobre LLM externos (Qwen3-4B, Qwen3-8B, Phi-4-mini) ejecutados con `llama.cpp` (Vulkan) u Ollama |
| Parametros totales | No disponible (no se distribuyen pesos; los modelos sugeridos van de 4B a 8B) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible; el runtime expone un presupuesto de cache KV conmutable entre 4K y 8K (`POST /api/system/extra-memory`) |
| Tipos de cuantizacion | No especificado por el proyecto; el ejemplo de pesos citado es `Qwen3-8B Q4_K_M` (GGUF) |
| Idiomas soportados | Ingles (`en` en los metadatos del autor); los metadatos de Hugging Face no listan idiomas |
| Licencia | Apache 2.0 (componentes del cliente OrbisOS publicados bajo MIT / Apache 2.0) |
| Formato de pesos | No aplica: el repo contiene `.tar.gz`, `.iso`, `RELEASE_SHA256SUMS.txt`, `.wcart` (persona cartridges) y `.wmem` (exportacion portable de memoria). Los pesos se descargan aparte en GGUF/Ollama |

## Arquitectura y entrenamiento

No hay entrenamiento de un modelo de lenguaje implicado: WITNESS es una capa de sistema sobre modelos de terceros. La arquitectura funcional descrita se compone de tres piezas. La primera es WITNESS CORE, un snapshot de identidad sellado en la version `1.1.0` (con `1.0.0` conservado para rollback) que se mantiene separado de los pesos del LLM cargado. La segunda es una capa de memoria persistente basada en SQLite en modo WAL, con hechos de largo plazo y episodicos con trazabilidad de procedencia, importacion/exportacion portable mediante `.wmem` y checkpoint limpio al apagar (`PRAGMA wal_checkpoint(TRUNCATE)`). La tercera es una capa modular de voz y avatar que declara compatibilidad con el TTS neuronal local `phonon:latest` de Ollama, con especificaciones Kokoro/Piper y retratos 2.5D con paralaje de profundidad, mas cartuchos de persona `.wcart`.

El runtime de inferencia es externo: `llama.cpp` con backend `ggml-vulkan` (Mesa RADV) para PS5 Linux y Ollama como alternativa. La API local es compatible con OpenAI, con reutilizacion de prefijo KV en la cache de prompt (`cache_prompt: true`) y un endpoint de apagado ordenado (`POST /api/runtime/shutdown`) que descarga pesos y hace checkpoint del WAL. El proyecto advierte explicitamente de la diferencia entre PS4 (`garlic-llm-ps4`, GCN de 2013 con GDDR5 sobre PM4/OpenCL) y PS5 Linux (RDNA 2 Oberon con GDDR6 via `ggml-vulkan`), y recomienda interrogar el dispositivo con `vulkaninfo` en lugar de asumir `gfx1030`.

## Capacidades

- Gestion de conversaciones multi-turno con memoria persistente entre sesiones (hechos episodicos y de largo plazo en SQLite WAL con trazabilidad de procedencia).
- Identidad portable y versionada: el "personaje" (WITNESS CORE) sobrevive al cambio de pesos del LLM subyacente y se puede exportar/importar con `.wmem`.
- Persona cartridges `.wcart` para intercambiar configuraciones de personaje.
- API local compatible con OpenAI: `GET /v1/models` y `POST /v1/chat/completions`, con reutilizacion de prefijo KV en `llama.cpp`.
- Cliente ligero por WebView para OrbisOS (huella declarada de unos 72 MB de RAM, 0 MB de pesos de LLM) pensado para evitar OOM y kernel panics en la consola.
- Modo servidor en LAN offline (`--host 0.0.0.0 --port 8788`) con interfaz de TV a 10 pies y entrada de DualSense por USB-C o Bluetooth.
- Voz: integracion prevista con TTS local (`phonon:latest`, Kokoro 82M, Piper).
- Avatar: retratos 2.5D con paralaje de profundidad.
- Generacion de texto, razonamiento, codigo y matematicas: dependen del LLM externo que se cargue, no del proyecto.
- Tool calling, function calling, agentes y vision: no disponibles de forma nativa en esta distribucion; dependerian del modelo de terceros cargado y no se documentan integraciones.
- Multilingue: solo se declara ingles.

## Casos de uso

- Compañero de voz en juegos de PS5 con zero impacto en la consola: se ejecuta WITNESS en un Mac, PC Linux o mini-PC de la misma LAN offline (`--host 0.0.0.0 --port 8788`) y el cliente de la consola consume la API; al no cargar pesos en la PS5 no se consume RAM ni se reduce el rendimiento del juego.
- Asistente con memoria de partidas y preferencias: la capa SQLite WAL registra hechos episodicos con procedencia, de modo que el asistente recuerda decisiones, nombres y contexto entre sesiones y puede migrar su memoria con `.wmem` a otro dispositivo.
- Inferencia experimental en PS5 Linux: usando `ps5-linux-loader` (Oberon / Oberon Plus) y `llama.cpp` con `ggml-vulkan`, un investigador puede ejecutar un 4B-8B cuantizado en Q4_K_M sobre la GPU de la consola y medir rendimiento real con `llama-bench` (metricas pendientes de publicar segun el propio autor).
- Integracion como backend local compatible con OpenAI: cualquier cliente que hable el protocolo `/v1/chat/completions` puede apuntar al puerto 8788 y beneficiarse de la reutilizacion de prefijo KV para prompts repetidos.
- Kiosko o interfaz de television en el salon: la UI `interfaces/ps5-ui/` con diseno de 10 pies y entrada de DualSense esta pensada para consulta por voz o mando desde el sofa sin teclado.
- Laboratorio de personajes: el formato `.wcart` permite versionar y compartir configuraciones de personalidad separadas del modelo, util para experimentar con evaluacion de consistencia de personaje con distintos LLM (Qwen3-4B, Qwen3-8B, Phi-4-mini).
- Despliegue aislado sin red: el flujo completo es offline (LAN local, modelos descargados previamente, TTS local), lo que permite operar en entornos sin salida a Internet.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica explicitamente en las limitaciones conocidas que las metricas de `llama-bench` con Vulkan sobre Oberon en PS5 real y las funciones de audio-haptica de DualSense estan pendientes de probar en hardware objetivo. Tampoco se publican cifras de latencia, throughput ni evaluaciones del comportamiento de la capa de memoria.

## Requisitos de hardware

- VRAM para inferencia: no determinada por el proyecto; depende del LLM elegido. Como referencia del propio autor, `Qwen3-4B` y `Phi-4-mini` en cuantizaciones bajas son aptos para equipos modestos, y `Qwen3-8B Q4_K_M` requiere del orden de 5-6 GB de VRAM o memoria unificada con 8K de contexto (estimacion orientativa, no publicada por el proyecto).
- GPU recomendadas: no disponibles en la documentacion. El unico objetivo de GPU declarado y no verificado es la GPU Oberon/Oberon Plus de PS5 (RDNA 2, GDDR6) via `ggml-vulkan`. En el modo "compañero externo" no se requiere GPU: puede correr en CPU en Mac, Linux o mini-PC.
- Cabe en GPU de consumo: si, con modelos 4B-8B cuantizados, aunque el proyecto no lista modelos concretos de GPU ni cifras de rendimiento.
- Opciones de despliegue: `llama.cpp` con `ggml-vulkan` (Mesa RADV), Ollama, y el servidor Python `runtime/launch.py` con interfaz web; existe un endpoint `POST /api/system/extra-memory` para conmutar el presupuesto de cache KV entre 4K y 8K, lo que controla el consumo de memoria.
- Latencia y throughput: no disponibles. Como regla operativa, el autor recomienda el modo "compañero externo" para juegos comerciales porque no consume RAM ni FPS de la consola.
- Consola: PS5 Linux (`ps5-linux-loader`) como objetivo de inferencia directa; OrbisOS con firmware 14.00-14.42 es experimental y no probado en hardware real.

## Comparativa con modelos similares

Comparativa orientativa entre proyectos de asistente/IA local para consola y ecosistemas de voz; las cifras de terceros no se han verificado en esta informacion.

| Proyecto | Que es | Modelo subyacente | Contexto | Licencia | Estado |
|---|---|---|---|---|---|
| WITNESS-PS5-v1 | Runtime y capa de identidad/memoria sobre LLM externo, orientado a PS5 y LAN local | Qwen3-4B, Qwen3-8B, Phi-4-mini (a eleccion) | Presupuesto KV 4K-8K conmutable | Apache 2.0 (cliente OrbisOS MIT/Apache 2.0) | Publicado 2026-12-27, 0 descargas, sin metricas |
| `garlic-llm-ps4` (citado por el autor) | Ejecucion de LLM en PS4 sobre GCN/GDDR5, PM4/OpenCL | No disponible | No disponible | No disponible | Incompatible con PS5 segun el autor |
| Ollama | Runtime local de LLM en CPU/GPU de sobremesa | Multiples modelos GGUF | Configurable | MIT / Apache 2.0 | Maduro; sin integracion de consola |
| `llama.cpp` con `ggml-vulkan` | Motor de inferencia GGUF multiplataforma | Multiples modelos GGUF | Configurable | MIT | Maduro; base en la que se apoya WITNESS |
| Asistentes de voz locales tipo Piper/Kokoro | TTS local | Modelos dedicados (Kokoro 82M, Piper) | No aplica | Variable por tarjeta de voz | WITNESS los declara compatibles, no integrados |

## Limitaciones y advertencias

- El repositorio no contiene pesos: sin descargar modelos de terceros y runtimes por separado, el sistema no genera texto. Tamano del repo: 0.0 GB.
- Estado del arte bajo: 0 descargas y 0 likes en el momento de la consulta, creado el 2026-12-27, sin validation de terceros.
- El snapshot de identidad `witness-core-v1.md` esta sellado en `1.1.0`, pero el archivo canonico `.wmem` y la referencia de voz personalizada siguen pendientes.
- Las metricas de `llama-bench` con Vulkan sobre Oberon en PS5 real y el audio-haptica del DualSense no han sido probadas en hardware objetivo.
- El cliente OrbisOS para firmware 14.00-14.42 es experimental y no esta probado en hardware real; el proyecto no distribuye exploits ni payloads de PS5 y asume hardware preparado por el usuario.
- Inferencia nativa concurrente con juegos comerciales de PS5 en OrbisOS: no demostrada y no soportada. El propio autor recomienda el modo "compañero externo".
- No confundir con `garlic-llm-ps4`: los `.pkg` de PS4 no ejecutan en la GPU de PS5; hay que verificar el dispositivo con `vulkaninfo` en lugar de asumir `gfx1030`.
- El ISO de Blu-ray `WITNESS_PS5_BD.iso` es un medio de coleccion archivistico, no un instalador universal automatico.
- Idiomas: solo ingles declarado en los metadatos del autor; los metadatos de Hugging Face no indican idiomas.
- Riesgo de alucinacion y sesgos: no evaluados ni documentados; dependen del LLM subyacente y de la calidad de la capa de memoria, que puede consolidar hechos erroneos con apariencia de procedencia.
- Licencias de terceros a auditar: cada modelo de pesos (`Qwen3`, `Phi-4-mini`) y cada tarjeta de voz de Piper tienen sus propios terminos, distintos de la Apache 2.0 de WITNESS.
- El modo `--host 0.0.0.0` expone la API local a toda la LAN sin autenticacion documentada; conviene restringir el acceso a redes de confianza.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/AhhVeeDaa/WITNESS-PS5-v1
- Codigo fuente y diario de desarrollo en GitHub: https://github.com/AhhVeeDaa/witness-ps5
- No se han encontrado papers, blogs, demos ni otros enlaces en la informacion proporcionada.
