# gammaray-co/Qwen4-35B-A3B-AP-Strata

## Resumen

Qwen4-35B-A3B-AP-Strata es un paquete de artefactos preconstruidos para ejecutar la cuantizacion Q8_0 del modelo Qwen4-35B-A3B (arquitectura MoE con 35.037.607.040 parametros totales, de los cuales 3.000 millones estan activos por token segun la denominacion A3B) sobre el motor de inferencia Strata. Lo publica el usuario gammaray-co en Hugging Face como derivado del repositorio agentionai/Qwen4-35B-A3B-AP-GGUF, que a su vez cuantiza el modelo original Qwen/Qwen4-35B-A3B. No se re-cuantizan los pesos: los GGUF de origen se reempaquetan en una vista de tronco, un pack `iq_pack v3`, un runtime de borrador MTP y perfiles de expertos.

La relevancia del paquete es operativa: permite servir el modelo con una ventana de contexto de 262.144 tokens, KV en int8, modo de razonamiento activado por defecto, decodificacion especulativa MTP, tabla PLE bloqueada en RAM, expertos residentes y torre de vision habilitada, todo validado en una unica GPU NVIDIA RTX A6000 de 48 GB. El repositorio ocupa 61,7 GB y esta licenciado bajo Apache 2.0, lo que facilita su uso comercial siempre que se respeten las condiciones de atribucion.

La ficha es especialmente util para equipos que necesiten desplegar un MoE de 35B con contexto de 256K y capacidades multimodales en hardware de gama profesional sin recurrir a un cluster multi-GPU, asumiendo la dependencia de un motor propietario empaquetado en imagen Docker con digest fijado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (según etiquetas del repo: qwen4, moe) |
| Parametros totales | 35.037.607.040 (35,04B) |
| Parametros activos | 3B (según la denominación A3B del modelo base; no se detalla en la model card) |
| Longitud de contexto | 262.144 tokens (validado en A6000 con KV int8) |
| Tipos de cuantizacion | Q8_0 (cuantizacion original de agentionai, sin re-cuantizar); torre de vision en F16; KV cache en int8 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (tronco `trunk40.gguf`, tabla PLE en GGUF, `mmproj-F16.gguf`) más pack `iq_pack v3` y runtime MTP en formato propietario de Strata |

## Arquitectura y entrenamiento

El modelo base es un transformer con mezcla de expertos (MoE) de la familia Qwen4 con 35B de parametros totales y 3B activos por token, etiquetado como A3B. El repositorio Strata no aporta detalles sobre datos de entrenamiento, número de tokens, composicion del dataset ni si hubo RLHF o DPO; esa informacion corresponderia al modelo original Qwen/Qwen4-35B-A3B y no esta disponible en la documentacion proporcionada.

La innovacion del paquete es de despliegue, no de entrenamiento: los pesos Q8_0 se reorganizan en una vista de tronco (`trunk40.gguf`, 37.305.294.272 bytes), una tabla PLE separada en RAM de 21.760.490.368 bytes, un pack `iq_pack v3` con `dense.bin`, indice y tokenizador, un runtime MTP de decodificacion especulativa (`mtp-rt/` con `experts.bin`, `dense.bin` y vocabulario propio) y un perfil de expertos STRP 40x256 de 81.944 bytes. La torre de vision (`mmproj-F16.gguf`, 899.283.392 bytes) se copia sin modificar del repositorio original. El motor Strata explota esa estructura para mantener 10.240 slots de cache de expertos residentes, tabla PLE respaldada en RAM y decodificacion especulativa MTP.

## Capacidades

- Generacion de texto conversacional con API compatible con OpenAI en `/v1`.
- Modo de razonamiento activado por defecto; se desactiva por peticion con `enable_thinking: false`.
- Vision habilitada: soporte de entrada de imagenes mediante la torre `mmproj-F16.gguf`.
- Razonamiento multi-paso mediante modo thinking y decodificacion especulativa MTP.
- Ventana de contexto de 262.144 tokens, adecuada para documentos largos y conversaciones extensas.
- Hasta 10.240 slots de cache de expertos en el perfil validado.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Soporte de tool calling y function calling: no disponible en la documentacion proporcionada.
- Soporte de agentes: no detallado explicitamente; el modelo base se asocia a la familia Qwen4 y el repo esta clasificado como `conversational`.

## Casos de uso

- Atencion a cliente automatizada con conversaciones multi-turno largas: la ventana de 262.144 tokens y la cache de conversacion de 10.240 MiB permiten mantener historial extenso sin truncar; el modo thinking es configurable por peticion.
- Analisis de documentos extensos con vision: el modelo acepta imagenes via `mmproj-F16.gguf` y texto con contexto de 256K, adecuado para revision de contratos, informes con figuras o capturas de pantalla.
- Razonamiento sobre codigo y especificaciones: el modo thinking por defecto favorece tareas de resolucion de problemas complejos en un unico turno.
- Asistentes agenticos en produccion con SLA de latencia: el TTFT p95 medido de 0,93 s sobre A6000 y los 3.681/3.681 peticiones sin errores en la prueba de soak indican estabilidad para cargas sostenidas.
- Despliegue on-premise con una unica GPU de 48 GB: una RTX A6000 con 48 GB de RAM de sistema ejecuta el modelo cuantizado Q8_0 con contexto completo, lo que resulta util cuando no se dispone de un cluster.
- Generacion aumentada por recuperacion (RAG) con contexto muy grande: 256K tokens permiten insertar numerosos fragmentos recuperados en una sola peticion sin dividir el prompt.
- Evaluacion comparativa de cuantizaciones: el paquete esta orientado a reproducir exactamente una configuracion validada, con `manifest.json` de bytes y SHA256, lo que sirve para auditoria de versiones en entornos regulados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de razonamiento o codigo (MMLU, HumanEval, GSM8K) en la informacion disponible. El repositorio si publica metricas operativas validadas en una RTX A6000 de 48 GB con `strata:0.2.41-cuda13`:

| Metrica | Valor |
|---|---|
| Prueba de soak con swap off | 3.681/3.681 peticiones, 0 errores, 0 peticiones atascadas |
| TTFT p95 global | 0,93 s |
| VRAM en estado estable | ~41,75 GiB |
| Arranque tras reinicio (reboot -> healthy) | 102,665 s (1m 42,665s) |
| Arranque del contenedor Docker -> healthy | ~69,9 s |
| Slots de cache de expertos | 10.240 |
| Contrato de thinking | 7/7 |
| Smoke test de texto tras reinicio | 391 / stop |
| Smoke test de vision (thinking off y on) | 9 / stop en ambos casos |

## Requisitos de hardware

- GPU NVIDIA con al menos 48 GB de VRAM; validado en una RTX A6000 (sm_86) con ~41,75 GiB en estado estable.
- 48 GB de RAM de sistema (tabla PLE respaldada en RAM) y swap desactivado en el host validado.
- Al menos 120 GB de disco para los artefactos; el repo de Hugging Face ocupa 61,7 GB.
- Docker con NVIDIA container toolkit y `--ulimit memlock=-1`.
- Imagen fijada por digest: `ghcr.io/niko1221/strata@sha256:c68fb8aff36cdc62dd0691d28fbf1c1b915db94ee6d9d6b860740c8484df8a65` (motor 0.1.93).
- Opciones de despliegue: solo servidor Strata con API compatible OpenAI (`serve.server --engine strata`). No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI; los ficheros del repo son especificos del motor Strata (pack `iq_pack v3`, runtime MTP, perfil STRP).
- Latencia: TTFT p95 de 0,93 s en la prueba de soak. El throughput en tokens por segundo no está disponible en la informacion proporcionada.
- Cabe en GPU de consumo: no, con 48 GB de VRAM minima no cabe en RTX 4090 (24 GB) ni en GPU con menos memoria.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato / motor | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-AP-Strata | 35,04B totales, 3B activos | 262.144 | Apache 2.0 | GGUF + pack Strata, motor Strata | Hugging Face, 1.219 descargas |
| agentionai/Qwen4-35B-A3B-AP-GGUF | 35,04B totales, 3B activos | no disponible | Apache 2.0 | GGUF Q8_0 | Hugging Face (revision `f5d8ab2fb633755a7531d3236b68cac5ac26e4fd`) |
| Qwen/Qwen4-35B-A3B | 35,04B totales, 3B activos | no disponible | Apache 2.0 | pesos originales | Hugging Face |

El paquete Strata es un derivado empaquetado de las otras dos variantes; no se dispone de modelos de otros fabricantes de caracteristicas comparables con datos verificados en la informacion proporcionada.

## Limitaciones y advertencias

- El despliegue depende de un motor propietario empaquetado en una imagen Docker con digest fijado (`strata:0.2.41-cuda13`); no hay soporte documentado para motores estandar como llama.cpp, vLLM u Ollama.
- Los ficheros del pack (`pack-q8/`, `mtp-rt/`, `trunk40.gguf`) solo funcionan con el motor Strata; no son GGUF directamente intercambiables.
- La configuracion de serve asume rutas fijas (`/work`, `/models`) y variables de entorno especificas; la model card advierte de no añadir `STRATA_PLE_READAHEAD` ni `STRATA_QWEN4_STRP_PROFILE` al recrear el contenedor.
- `/health` y `/metrics` no estan autenticados; hay que mantener el bind a loopback o aplicar cortafuegos.
- Requisitos estrictos de hardware: 48 GB de VRAM, 48 GB de RAM y swap desactivado; en GPUs de 24 GB no es viable con esta configuracion.
- La API key es el unico secreto del contenedor; no debe registrarse en logs.
- El modelo base Qwen4-35B-A3B puede alucinar y tener sesgos; no se documentan evaluaciones de sesgo ni de seguridad en la informacion proporcionada.
- Idiomas soportados no disponibles: no se puede confirmar cobertura multilingue.
- No hay resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K) ni de tool calling; la validacion se limita a metricas operativas.
- El repositorio tiene 0 likes y apenas 1.219 descargas; su madurez comunitaria es baja y no se documenta soporte a largo plazo.
- La licencia Apache 2.0 permite uso comercial, con atribucion y aviso de modificaciones; el motor Strata en si mismo queda fuera de esa licencia y su regimen no esta disponible.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/gammaray-co/Qwen4-35B-A3B-AP-Strata
- Modelo base GGUF (agentionai): https://huggingface.co/agentionai/Qwen4-35B-A3B-AP-GGUF
- Modelo original: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Imagen Docker Strata: `ghcr.io/niko1221/strata:0.2.41-cuda13` (digest `sha256:c68fb8aff36cdc62dd0691d28fbf1c1b915db94ee6d9d6b860740c8484df8a65`)
- Otros enlaces (papers, blogs, repos, demos): no disponible en la informacion proporcionada.
