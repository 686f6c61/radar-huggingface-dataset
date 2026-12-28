# Feyd89/NemoChonk-Nano-95B-A7B-Preview-capy-flash

## Resumen

NemoChonk-Nano-95B-A7B-Preview-capy-flash es un artefacto listo para servir del modelo Mistral 5 Nano NemoChonk 95B (Preview), un modelo de mezcla de expertos (MoE) de Mistral, empaquetado por Feyd89 en el formato `.ninfer` del motor de inferencia capy-flash (v0.18.0 o superior). El artefacto permite la generacion de texto en dos GPU de 16 GB en paralelo tensorial, o en una sola GPU dentro de una maquina con 64 GB de RAM, manteniendo los expertos enrutados en la memoria del host y una cache en VRAM de los expertos mas activos.

La relevancia de esta publicacion radica en que reproduce las cuantizaciones originales del lanzamiento (MXFP4 para expertos enrutados, MXFP8 para atencion, experto compartido, FFN denso y proyecciones del MTP) sin recuantizar, con 0 diferencias respecto al checkpoint original en la verificacion de sus 30.713 parametros. Ademas, el artefacto integra decodificacion especulativa mediante MTP con una lista corta de 81.920 tokens, y soporta hasta 1.048.576 tokens de contexto con la cache KV alojada en RAM.

El repo ocupa 117,3 GB e incluye el tokenizer (`tekken.json`), `params.json` y la plantilla de chat v15 integrada en capy-flash. El modelo base es `mistralai/NemoChonk-Nano-95B-A7B-Preview` y la licencia es la Mistral 5 Ecosystem Open Weight License.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE) con capas Gated DeltaProduct, indexer y capa MTP; 28 capas MoE |
| Parametros totales | 95B (segun nombre del modelo) |
| Parametros activos | 7B (segun nombre del modelo, sufijo A7B) |
| Longitud de contexto | Hasta 1.048.576 tokens con cache KV en RAM; 131.072 tokens en configuracion por defecto del launcher |
| Tipos de cuantizacion | MXFP4 (expertos enrutados, 512 por capa, codigos E2M1 + escala UE8M0 cada 32 elementos); MXFP8 (atencion, indexer query, experto compartido, FFN denso, proyecciones de entrada MTP); BF16/FP32 (Gated DeltaProduct, router, proyecciones latentes, indexer keys, embeddings, output head, normas); activaciones en 16 bits con acumulacion FP32 en expertos |
| Idiomas soportados | No disponible |
| Licencia | mistral-5-ecosystem-open-weight-license (identificada como "other" en Hugging Face) |
| Formato de pesos | `.ninfer` (artefacto propio de capy-flash, en 2 archivos de 58.648.719.104 bytes totales); no incluye safetensors ni GGUF |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE de Mistral con 95B parametros totales y 7B activos, estructurado en 28 capas MoE. Introduccion tecnica destacable: el uso de capas Gated DeltaProduct (mecanismo de estado lineal o hibrido) en lugar de atencion estandar en parte de la red, un indexer para seleccion de KV, un experto compartido junto a los expertos enrutados (512 por capa) y una capa MTP (Multi-Token Prediction) para decodificacion especulativa.

El artefacto de Feyd89 no modifica los valores del lanzamiento original: copia los codigos MXFP4 y las escalas UE8M0 de los expertos, genera las palabras MXFP8 que la implementacion vLLM de Mistral calcula en tiempo de carga a partir de los BF16 con `qscale_weight`, y conserva el resto en BF16 o FP32. Los datos de entrenamiento del modelo base (numero de tokens, composicion del dataset, si hubo RLHF/DPO) no estan disponibles en la informacion proporcionada. El check_conversion.py verifica 30.713 parametros contra el checkpoint con 0 diferencias.

## Capacidades

- Generacion de texto en formato chat (plantilla v15 integrada en capy-flash).
- Capacidad de razonamiento y codigo segun las capacidades del modelo base Mistral 5 Nano (no detalladas en la informacion disponible).
- Decodificacion especulativa MTP con lista corta de 81.920 tokens (control tokens, prefijo de IDs hasta 40.960 y 40.960 tokens mas frecuentes en cinco corpus).
- Endpoints compatibles con OpenAI y Anthropic en el puerto 8080 del launcher.
- Soporte de hasta 8 solicitudes concurrentes.
- Contexto extensible hasta 1.048.576 tokens con KV cache en RAM.
- La torre de vision no esta incluida en este artefacto (existe un artefacto separado con imagenes: `Feyd89/NemoChonk-Nano-95B-A7B-Preview-Vision-capy-flash`).
- Capacidades multilingues y tool calling: no disponibles en la informacion proporcionada.

## Casos de uso

- Atencion al cliente con conversaciones largas: el soporte de contextos de hasta 1.048.576 tokens con KV cache en RAM permite mantener sesiones extensas sin truncar historial, aunque la configuracion por defecto limita a 131.072 tokens.
- Despliegue en hardware de gama consumidor: el formato esta disenado para ejecutarse en dos GPU de 16 GB (por ejemplo dos RTX 5070 Ti) o incluso una sola con maquina de 64 GB de RAM, lo que reduce la barrera de entrada frente a un modelo MoE de 95B parametros.
- Servicio de generacion de texto via API compatible con OpenAI: el launcher expone endpoints `/v1/chat/completions`, lo que permite integrar el modelo en aplicaciones existentes que ya consumen la API de OpenAI o Anthropic.
- Experimentacion con decodificacion especulativa MTP: el artefacto incluye la lista corta de tokens y la capa MTP configurada, util para investigar latencias de decodificacion en modelos MoE.
- Aplicaciones de codigo y asistencia tecnica: la lista corta de tokens se construyo incluyendo corpus de software issues and patches, lo que sugiere una orientacion a dominios tecnicos (aunque no se documentan benchmarks especificos).
- Investigacion sobre cuantizacion MXFP4/MXFP8 con activaciones en 16 bits: el artefacto permite comparar el numero real de bits frente a la implementacion vLLM que cuantiza las entradas a los expertos a MXFP8.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: dos GPU de 16 GB en tensor parallel (`--tp 2`), o una sola de 16 GB con maquina de 64 GB de RAM (`--tp 1`, decodificacion aproximadamente la mitad de rapida).
- GPU recomendadas: dos NVIDIA `sm_120` de 16 GB (probado en dos RTX 5070 Ti), con driver CUDA 13.1 o superior (R580+); no requiere peer-to-peer.
- RAM del sistema: aproximadamente 60 GiB libres en configuracion de dos GPU (una asignacion page-locked de 46 GiB para expertos); 64 GB minimo en configuracion de una GPU.
- Disco: 62 GB.
- CPU: AVX-512 (F/BW/VL, BF16) o AVX2 + FMA; el CPU calcula los expertos que no estan en cache, un hilo por nucleo fisico por defecto (`--expert-cpu-threads N` configurable).
- Opciones de despliegue: exclusivamente capy-flash v0.18.0 o superior (Linux x86_64); no hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI en este artefacto.
- Latencia y throughput estimados: no disponibles; la model card solo indica que la decodificacion es aproximadamente la mitad de rapida con una GPU frente a dos.
- Otros: memoria por conversacion inactiva de 4 GiB + 8 estados con dos GPU (1 GiB + 2 estados con una GPU en v0.18.1; 8 estados desde v0.20.0).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Formato |
|---|---|---|---|---|---|
| Feyd89/NemoChonk-Nano-95B-A7B-Preview-capy-flash | 95B totales, 7B activos (MoE) | hasta 1.048.576 tokens (131.072 por defecto) | Mistral 5 Ecosystem Open Weight License | Hugging Face (3.010 descargas) | `.ninfer` |
| mistralai/NemoChonk-Nano-95B-A7B-Preview (base) | 95B totales, 7B activos (MoE) | no disponible en la informacion proporcionada | Mistral 5 Ecosystem Open Weight License | Hugging Face | safetensors (consolidated index) |
| Feyd89/NemoChonk-Nano-95B-A7B-Preview-Vision-capy-flash | no disponible | no disponible | no disponible | Hugging Face | `.ninfer` con torre de vision |

## Limitaciones y advertencias

- El artefacto esta estrechamente acoplado a capy-flash v0.18.0+ (v0.18.1+ para una GPU, v0.19.1+ para la lista corta del draft, v0.19.1+ para vision); no es utilizable en otros runners sin reempaquetado.
- Requiere hardware especifico: GPU `sm_120` (Blackwell), driver R580+ con CUDA 13.1 y CPU con AVX-512 o AVX2+FMA; no funciona en GPU Ampere, Ada ni Hopper segun la documentacion.
- La torre de vision no esta incluida; la entrada de imagenes requiere el artefacto `-Vision-capy-flash` separado (capy-flash v0.19.1+).
- Licencia "other" (Mistral 5 Ecosystem Open Weight License): las condiciones exactas de uso comercial no estan detalladas en la informacion disponible y deben consultarse en el LICENSE.md del repo.
- Idiomas soportados: no disponibles; la lista corta de tokens incluye corpus en italiano (Wikipedia, Alpaca), pero no se documenta un conjunto oficial de idiomas.
- Riesgo de alucinacion, sesgos y limitaciones de contexto: no documentados en la informacion disponible.
- El mecanismo de decodificacion especulativa descarta el 1,5 % (The Pile), 2,6 % (software), 0,7 % (Wikipedia italiana), 0,2 % (Alpaca italiana) y 0,4 % (chats) de los tokens mantenidos fuera de la lista corta; solo afecta a los drafts, no a la verificacion final.
- Regiones: tags regionales "us"; posibles restricciones de disponibilidad geografica no detalladas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Feyd89/NemoChonk-Nano-95B-A7B-Preview-capy-flash
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Variante con vision: https://huggingface.co/Feyd89/NemoChonk-Nano-95B-A7B-Preview-Vision-capy-flash
- Repositorio capy-flash: https://github.com/ValerioDolci/capy-flash
- Instalador: https://raw.githubusercontent.com/ValerioDolci/capy-flash/main/install.sh
