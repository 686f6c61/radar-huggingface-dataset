# GreenBitAI/DeepSeek-V4.1-Flash-1214-4bit-paged

## Resumen

DeepSeek-V4.1-Flash-1214-4bit-paged es una cuantizacion y reorganizacion en contenedores de `deepseek-ai/DeepSeek-V4.1-Flash-1214`, la actualizacion del 14 de diciembre de 2026 del modelo V4.1-Flash de DeepSeek. Lo publica GreenBitAI y esta pensado para ejecutarse en Apple Silicon mediante el runtime propietario `gbx_lm` (v0.8.11 o superior) en macOS 15 o posterior, y en Linux sobre NVIDIA DGX Spark (GB10).

Se trata de un modelo de mezcla de expertos (MoE) multimodal de texto e imagen. Los expertos enrutados se conservan byte a byte con los pesos FP4 originales de DeepSeek (MXFP4: valores E2M1 con una escala de potencia de dos por cada 32 elementos), sin recuantizar; la atencion, los expertos compartidos, el embedding y la head estan en 8 bits, y las dos tablas engram en 4 bits. Los pesos que se leen por fracciones residen en contenedores separados, de modo que la maquina carga solo lo que necesita en cada momento.

Su relevancia reside en hacer viable un modelo de este tamano (390,3 GiB en total) en equipos de consumo o de escritorio con memoria limitada mediante paginacion de expertos y tablas engram, manteniendo la calidad de respuesta independientemente del perfil de memoria del equipo. La decodificacion alcanza unos 12 tokens por segundo en un Mac de 192 GB con los pesos retenidos completos, y unos 3 tokens por segundo en un Mac de 64 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (DeepSeek V4.1) con vision tower integrada; atencion con ventana local de 128 tokens y 4 capas con claves comprimidas de largo alcance |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | 1M tokens (soportado con coste de cache de unos pocos GB) |
| Tipos de cuantizacion | FP4 MXFP4 (expertos enrutados, E2M1 con 1 escala potencia de dos por 32), 8-bit (atencion, expertos compartidos, embedding y head), 4-bit (tablas engram) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (`model.safetensors`, 10,48 GiB) + contenedores propios `experts.bin` (268,95 GiB), `engram-layer-1/` (51,50 GiB), `engram-layer-14/` (51,50 GiB) y `mtp/` (7,85 GiB); total 390,3 GiB |

## Arquitectura y entrenamiento

La arquitectura es una mezcla de expertos (MoE) con expertos enrutados almacenados en FP4 MXFP4, expertos compartidos a 8 bits y dos tablas engram en 4 bits (capas 1 y 14). Incorpora una vision tower residente para entrada de imagen y texto, y un head borrador MTP de DeepSeek (7,85 GiB) que permite decodificacion especulativa cuando se activa con `GBX_DEEPSEEK_MTP=on`. La atencion mantiene una ventana local de 128 tokens y solo cuatro capas albergan claves comprimidas de largo alcance, lo que hace que incluso un contexto de 1M tokens cueste pocos GB de cache de sesion.

No se detallan datos de entrenamiento (numero de tokens, composicion del dataset, etapas de RLHF o DPO) en la informacion disponible. La innovacion tecnica principal de esta publicacion es el diseno de contenedores con paginacion de expertos: `experts.bin` y las tablas engram residen en ficheros separados y se cargan parcialmente segun la memoria de la maquina, con comportamiento controlable por variables de entorno (`GBX_PAGING=off`, `GBX_ENGRAM=off`). Los pesos FP4 de los expertos enrutados proceden directamente del release original de DeepSeek y no se han recuantizado.

## Capacidades

- Generacion de texto y razonamiento conversacional en tareas de multiples turnos.
- Comprension de imagenes: el modelo lee imagenes ademas de texto (pipeline image-text-to-text), enviadas como partes `image_url` con base64 `data:` (el servidor no descarga imagenes de la web).
- Contexto largo enrutado a traves de claves comprimidas en cuatro capas, con soporte de sesiones de hasta 1M tokens a coste de memoria reducido.
- Decodificacion especulativa con el head MTP de DeepSeek, activable via `GBX_DEEPSEEK_MTP=on`.
- API compatible con OpenAI en el puerto 11688 (por defecto accesible desde toda la red, restringible con `--host 127.0.0.1`).
- Plantilla de chat, tokenizador y codificacion de prompts identicos a `deepseek-ai/DeepSeek-V4.1-Flash-1214`, con proteccion frente a texto que imita tokens de control.
- Capacidades multilingues: no disponible.
- Soporte de tool calling y agentes: no disponible explicitamente en la informacion proporcionada (la plantilla cuenta con resultados de herramienta y tokens de control).

## Casos de uso

- Asistente de vision por computador en escritorio: un Mac Studio con 512 GB puede mantener el modelo completo (unos 290 GB residentes) y atender consultas sobre imagenes con calidad completa, util en analisis de documentos, capturas o material clinico de bajo riesgo.
- Chatbot de atencion al cliente con contexto extendido: los 1M tokens de contexto con cache de pocos GB permiten mantener historiales de conversacion muy largos sin agotar memoria en un DGX Spark o Mac de 192 GB.
- Generacion de codigo asistida por imagen: a partir de capturas de interfaces o diagramas, el modelo produce codigo; se puede servir como endpoint compatible OpenAI desde el que integrarse en editores.
- Investigacion academica en modelos de gran escala: ejecutar un MoE de ~390 GiB en hardware de escritorio (DGX Spark de 128 GB o Mac desde 64 GB) permite experimentar con un modelo frontier sin cluster.
- Decodificacion especulativa en produccion local: activar el head MTP para aumentar la tasa de tokens en entornos con recursos suficientes, reduciendo latencia en respuestas largas.
- Analisis de documentos multi-imagen con contexto largo: combinando el soporte de imagenes y las claves comprimidas de largo alcance, se pueden procesar informes o expedientes extensos en una sola sesion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Memoria: 192 GB o mas recomendados; en Mac de 64 GB arranca pero decodifica a unos 3 tokens por segundo. Con 192 GB de memoria en un Mac decodifica a unos 12 tok/s. En Mac Studio de 512 GB el modelo se mantiene completo y ocupa unos 290 GB.
- GPU/SoC: Apple Silicon (arm64) con macOS 15 o posterior (no hay build para Intel); en Linux, exclusivamente NVIDIA DGX Spark (GB10, 128 GB) con arm64 y glibc 2.39+, driver de NVIDIA con soporte CUDA 13 (no se necesita CUDA toolkit).
- No cabe en GPU de consumo convencionales tipo RTX 4090; la paginacion permite operar con memoria muy inferior al tamano total.
- Despliegue: runtime `gbx_lm` v0.8.11 o superior (binario firmado y notarizado en Mac; nada que instalar con pip). No es compatible con `mlx-lm`, vLLM, llama.cpp, Ollama ni TGI segun la informacion disponible.
- API: servidor OpenAI-compatible en el puerto 11688; los pesos se descargan en `~/.libra/cache/models` (configurable con `HF_HOME`; `HF_TOKEN` para limites de tasa del Hub).
- Latencia/throughput: ~12 tok/s con 192 GB en Mac; ~3 tok/s con 64 GB en Mac. No se especifica throughput en DGX Spark.
- Recomendacion de muestreo de DeepSeek: `temperature` 1.0 y `top_p` 1.0.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1214-4bit-paged (este) | no disponible (repo 390,3 GiB, 4-bit paged) | 1M tokens | MIT | Hugging Face; runtime `gbx_lm` en Mac y DGX Spark |
| deepseek-ai/DeepSeek-V4.1-Flash-1214 (base) | no disponible | no disponible | no disponible en la informacion | Hugging Face |
| GreenBitAI/DeepSeek-V4.1-Flash-1017-4bit-paged | no disponible | no disponible | no disponible | Hugging Face |
| GreenBitAI/DeepSeek-V4.1-Flash-4bit-paged | no disponible | no disponible | no disponible | Hugging Face |

Los tres modelos hermanos de GreenBitAI corresponden a versiones anteriores del mismo modelo base; no se proporcionan parametros, contexto ni rendimiento para comparar numericamente.

## Limitaciones y advertencias

- Runtime propietario: solo funciona con `gbx_lm` v0.8.11 o superior; versiones anteriores rechazan el repositorio para no leer mal los expertos FP4. No hay build para Intel ni otras maquinas Linux aparte de DGX Spark.
- Hardware muy exigente: 390,3 GiB de repositorio, 192 GB recomendados; a 64 GB el rendimiento cae a ~3 tok/s.
- La paginacion se decide automaticamente segun la memoria; con `GBX_PAGING=off` o `GBX_ENGRAM=off` se fuerza a residente y puede fallar por falta de memoria.
- El servidor expone por defecto todas las interfaces de red (`--host 127.0.0.1` para restringirlo), riesgo de seguridad en entornos compartidos.
- El servidor no descarga imagenes remotas: solo acepta `image_url` con base64 `data:`.
- Idiomas soportados no documentados en la informacion disponible.
- Potenciales sesgos y tasa de alucinacion heredados del modelo base; no se documentan metricas.
- La head MTP conserva la licencia del release original de DeepSeek, no la MIT de la cuantizacion.
- Se debe ejecutar `rm -rf ~/.libra/cache/onefile/gbx_lm` al actualizar; mezclar builds produce errores (`Killed: 9`) en macOS.

## Enlaces

- Hugging Face: https://huggingface.co/GreenBitAI/DeepSeek-V4.1-Flash-1214-4bit-paged
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Release anterior (1017): https://huggingface.co/GreenBitAI/DeepSeek-V4.1-Flash-1017-4bit-paged
- Release anterior: https://huggingface.co/GreenBitAI/DeepSeek-V4.1-Flash-4bit-paged
- Runtime gbx_lm: https://github.com/GreenBitAI/gbx-lm/releases/latest
- Descarga Mac: https://github.com/GreenBitAI/gbx-lm/releases/latest/download/gbx_lm-darwin-arm64.tar.gz
- Descarga Linux (DGX Spark): https://github.com/GreenBitAI/gbx-lm/releases/latest/download/gbx_lm-linux-arm64.tar.gz
