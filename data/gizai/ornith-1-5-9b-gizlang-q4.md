# gizai/Ornith-1.5-9B-Gizlang-Q4

## Resumen

Ornith-1.5-9B-Gizlang-Q4 es una cuantizacion en 4 bits (esquema codebook, etiquetado como `cb4`) del modelo multimodal Ornith-1.5-9B, publicado por el usuario `gizai` en Hugging Face. El modelo base, desarrollado por `ornith-ai`, esta orientado a agentes de programacion y combina vision y texto (`image-text-to-text`), con soporte de MTP (multi-token prediction) para decodificacion especulativa y compatibilidad con APIs OpenAI y Anthropic, ademas de MCP.

La relevancia de esta version radica en su huella: el repositorio ocupa 7,4 GB y el autor indica que cabe en una GPU de 8 GB, lo que permite ejecutar un modelo de 9 mil millones de parametros con vision en hardware de consumo mediante el runtime Vok (Apache-2.0). Los pesos se publican bajo licencia MIT.

El punto critico para evaluar rapidamente es la compatibilidad: la model card advierte explicitamente de que el formato Vok safetensors no es cargable directamente por `transformers`, `vLLM`, `SGLang` ni `llama.cpp`, por lo que la adopcion depende de desplegar el motor Vok.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso con cabeza MTP nativa (etiqueta `qwen3_5` en los metadatos del Hub); no se detalla en la informacion disponible |
| Parametros totales | 5.425.826.960 segun metadatos del Hub (el nombre comercial indica 9B) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | Hasta 131.072 tokens configurados en el runtime; el autor cita ~118K de KV en 4 bits en 8 GB de VRAM |
| Tipos de cuantizacion | 4 bits codebook (`cb4`) en capas lineales, 6 bits en la LM head; KV en 4 u 8 bits segun configuracion |
| Idiomas soportados | Ingles, chino, coreano, japones y multilingue |
| Licencia | MIT (pesos); runtime Vok y `@vok/llm` bajo Apache-2.0 |
| Formato de pesos | Vok safetensors (rama `cb4`); torre de vision en `visual.safetensors` cargado bajo demanda; no directo para `transformers`, `vLLM`, `SGLang` ni `llama.cpp` |

## Arquitectura y entrenamiento

La informacion disponible no documenta la arquitectura interna del modelo base ni los detalles de su entrenamiento (numero de tokens, composicion del dataset, uso de RLHF o DPO). Lo que consta es que se trata de un modelo multimodal de vision y texto con una cabeza MTP nativa que actua como drafter para decodificacion especulativa: el modelo propone tokens adelantados y los verifica, funcionando por defecto y desactivable con `--drafts 0`.

La cuantizacion empleada por esta version es de 4 bits por codebook (`cb4`), junto con transformadas de Hadamard (etiqueta `hadamard`) y una LM head en 6 bits. La torre de vision se distribuye en un archivo separado y se carga bajo demanda, de modo que puede omitirse con `--no-vision` para ejecucion solo texto. No se dispone de datos publicados sobre el procedimiento de cuantizacion ni sobre la perdida de calidad frente al modelo base.

## Capacidades

- Generacion de texto y razonamiento general, con enfasis declarado en tareas de agente de programacion (`coding-agent`).
- Procesamiento multimodal de imagen y texto (`image-text-to-text`), con torre de vision activable o desactivable.
- Decodificacion especulativa nativa mediante la cabeza MTP integrada.
- Compatibilidad con la API de OpenAI (`/v1/chat/completions`, `/v1/responses`, `/v1/completions`) y con la API nativa de Anthropic (`/v1/messages`).
- Soporte de MCP (Model Context Protocol) en el endpoint `/mcp`.
- Multilingue declarado en ingles, chino, coreano, japones y otras lenguas.
- Gestion de memoria del runtime: endpoints `/v1/sleep` y `/v1/wake` en Linux CUDA, y `/api/models/unload` en cualquier sistema operativo.

## Casos de uso

- Agente de programacion en local: con la cabeza MTP y ~118K tokens de KV en 4 bits sobre 8 GB de VRAM, el modelo puede mantener sesiones largas de edicion de codigo con historial extenso sin salir de la GPU de consumo.
- Asistente culinario o de taller sobre documentacion local: el modelo lee capturas de pantalla, diagramas o documentacion escaneada gracias a la torre de vision y responde en texto en el mismo flujo de chat.
- Integracion con Claude Code mediante el endpoint Anthropic compatible: el autor documenta el comando `vok connect claude --url ... --write --verify`, lo que permite sustituir el backend remoto por una instancia local en la misma interfaz.
- Automatizacion de tareas con herramientas via MCP: el endpoint `/mcp` permite exponer herramientas externas al modelo en un flujo de razonamiento por pasos, adecuado para pipelines internos en los que no se desea llamar a una API en la nube.
- Procesamiento multilingue de documentos en chino, coreano, japones e ingles: util para equipos con documentacion repartida entre esos idiomas, con un unico modelo cuantizado y sin coste por token.
- Despliegue en portatil con GPU de 8 GB: el autor verifica el funcionamiento en una RTX 4060 Laptop con 0,8 GB de sobrecarga del compositor y 1,47 GB libres, escenario tipico para demos y prototipado offline.
- Servicio de chat concurrente en GPU de 12-24 GB: con 16 slots, contexto de 131.072 tokens y KV de 8 bits, sirve un pequeno equipo interno a traves de la API OpenAI compatible.

## Benchmarks y rendimiento

Las mediciones publicadas son de velocidad de inferencia, no de calidad. Corresponden a una unica peticion en una RTX 4090 con Vok 0.6.7 pre-release, medidas el 2026-12-31:

| GPU | Un chat, prosa (tok/s) | Un chat, codigo (tok/s) | Observaciones |
|---|---:|---:|---|
| RTX 4090 | 175 (rango 161-176 en tres rondas) | 190 (rango 184-206 en tres rondas) | Vok 0.6.7 pre-release, 2026-12-31 |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM minima: 8 GB, verificado por el autor en una RTX 4060 Laptop con 0,8 GB de sobrecarga del compositor y 1,47 GB libres.
- Desglose de descarga: 7,43 GB totales, de los cuales 6,51 GB son el modelo, 912,1 MB la torre de vision bajo demanda y 9,11 MB el tokenizador y las configuraciones.
- Configuracion para 8 GB NVIDIA (RTX 4060, 3060 Ti, 4070M): `--slots 4 --context 65536 --kv 4 --rows 512`, que deja ~1,4 GB de VRAM libre para el sistema.
- Configuracion para 12-24 GB NVIDIA: `--slots 16 --context 131072 --kv 8`.
- AMD ROCm/HIP (Strix Halo): `--slots 4 --context 32768 --kv 4` con memoria compartida.
- GPUs medidas por el autor con Vok: RTX 5090, RTX 4090, RTX PRO 6000, H100 y Strix Halo; en uso diario RTX 3090, 4070 Ti SUPER y 4080; reportadas por usuarios RTX 5080, GTX 1080 Ti, RX 9070 XT, RX 6800, RTX 5060 Ti, 3080 Ti, 3060, A10, DGX Spark y M4 Pro.
- Sin soporte todavia: Intel Arc y Windows on ARM. Alpine Linux y Mac Intel usan solo CPU.
- Runtime minimo: `vok >= 0.4.6` (Apache-2.0), distribuido para Linux x86-64 y ARM64, macOS Apple Silicon e Intel, y Windows x64.
- No hay despliegue con vLLM, llama.cpp, Ollama ni TGI: el formato Vok safetensors no es directamente cargable por esas herramientas.
- Latencia: no disponible. El throughput conocido es el de la tabla anterior (175-190 tok/s en RTX 4090 para un solo chat).
- Si falta memoria: el autor recomienda cerrar programas que usen la GPU y reducir `--slots`, `--context` o `--kv`, o bien anadir `--drafts 0 --no-vision`.

## Comparativa con modelos similares

No hay datos de benchmarks de calidad del modelo en la informacion disponible, por lo que la comparacion se limita a caracteristicas verificables frente a otras vias de despliegue. Las filas de modelos alternativos no se pueden cumplimentar con datos contrastados de esta model card.

| Criterio | Ornith-1.5-9B-Gizlang-Q4 | Ornith-1.5-9B (base) | Alternativas en formatos estandar (GGUF/safetensors) |
|---|---|---|---|
| Cuantizacion | 4 bits codebook (`cb4`) + LM head 6 bits | Original sin cuantizar | No disponible en la informacion proporcionada |
| Tamano en disco | 7,43 GB | No disponible | No disponible |
| VRAM minima | 8 GB | No disponible | No disponible |
| Decodificacion especulativa | Cabeza MTP nativa | No indicado | No disponible |
| Vision | Si, torre cargada bajo demanda | Si (modelo multimodal) | No disponible |
| Runtime | Vok >= 0.4.6 | No disponible | `transformers`, `vLLM`, `llama.cpp` (no compatible con esta version) |
| Licencia | MIT (pesos), Apache-2.0 (runtime) | No indicada en la informacion | No disponible |
| Contexto maximo | 131.072 tokens configurados | No disponible | No disponible |

## Limitaciones y advertencias

- Incompatibilidad de ecosistema: la model card advierte de que los pesos no son directamente cargables por `transformers`, `vLLM`, `SGLang` ni `llama.cpp`. Solo se ejecuta con el runtime Vok, lo que condiciona cualquier integracion en produccion existente.
- Discrepancia de parametros: el nombre indica 9B, pero los metadatos del Hub registran 5.425.826.960 parametros. Conviene verificar el dato antes de dimensionar infraestructura.
- Ausencia de datos de calidad: no hay benchmarks de MMLU, HumanEval ni similares para esta cuantizacion, de modo que el impacto del esquema `cb4` sobre la precision no esta cuantificado.
- Riesgo de alucinacion: no documentado en la informacion disponible; al tratarse de un modelo orientado a agentes de codigo y con capacidad de lectura de imagenes, el riesgo de respuestas incorrectas en codigo y en interpretacion de imagenes debe asumirse como persistente y evaluarse de forma empirica.
- Sesgos conocidos: no publicados en la informacion disponible. Los idiomas declarados son ingles, chino, coreano y japones; el castellano no figura entre ellos, por lo que su calidad no esta garantizada.
- Restricciones de licencia: los pesos son MIT y el runtime Apache-2.0, ambos permisivos para uso comercial; aun asi, el modelo base pertenece a `ornith-ai` y conviene verificar la compatibilidad de licencias en la cadena de derivacion.
- Torre de vision bajo demanda: requiere 912,1 MB adicionales y memoria cuando se activa; en GPUs de 8 GB puede ser necesario desactivarla con `--no-vision` junto con `--drafts 0`.
- Cobertura de hardware incompleta: Intel Arc y Windows on ARM no estan soportados todavia, y Alpine Linux y Mac Intel ejecutan solo en CPU.
- Repositorio distribuido en dos rutas: la model card referencia `vok-sh/Ornith-1.5-9B-Vok-Q4` como identificador de ejecucion, mientras que la ficha corresponde a `gizai/Ornith-1.5-9B-Gizlang-Q4`; hay que confirmar cual es la que se descarga en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/gizai/Ornith-1.5-9B-Gizlang-Q4
- Rama `cb4` del repositorio: https://huggingface.co/vok-sh/Ornith-1.5-9B-Vok-Q4/tree/cb4
- Modelo base: https://huggingface.co/ornith-ai/Ornith-1.5-9B
- Repositorio del runtime Vok: https://github.com/vok-sh/vok
- Documentacion del formato de pesos Vok: https://vok.sh/docs/platform/llm-formats#the-vok-weights-format
- Instalacion de Vok: https://vok.sh/install
- Paquetes y verificacion SHA-256: https://vok.sh/packages
- Releases de Vok: https://github.com/vok-sh/vok/releases/latest
- VokBench para el modelo: https://bench.vok.sh/models/ornith-1.5-9b
- VokBench LLM general: https://bench.vok.sh/llm
- Run de referencia en RTX 4090 (prosa): https://bench.vok.sh/runs/run-01a2caa69996cd494cd6
- Run de referencia en RTX 4090 (codigo): https://bench.vok.sh/runs/run-01a2caa699986ff9a5e9
- Issue de soporte para Intel Arc: https://github.com/vok-sh/vok/issues/14
- Plantilla de informes de error: https://github.com/vok-sh/vok/issues/new?template=bug.yml
