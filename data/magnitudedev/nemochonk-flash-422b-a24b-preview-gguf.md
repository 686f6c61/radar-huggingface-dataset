# magnitudedev/NemoChonk-Flash-422B-A24B-Preview-GGUF

## Resumen

NemoChonk-Flash-422B-A24B-Preview-GGUF es un paquete de pesos en formato GGUF publicado por magnitudedev a partir del checkpoint oficial de Mistral AI `mistralai/NemoChonk-Flash-422B-A24B-Preview` (denominado comercialmente Mistral 5 Flash Preview). Se trata de un modelo Mixture-of-Experts de 422,1 mil millones de parametros totales con 24,1 mil millones activos por token, disenado para cargas multimodales de imagen y texto con una ventana de contexto de hasta 1 millon de tokens.

El modelo combina 46 capas (92 subcapas) que integran 37 bloques de atencion lineal Gated DeltaProduct y 9 bloques de Sparse MQA, con 512 expertos enrutados mas 1 experto compartido, enrutamiento top-10 con Shortcut Latent MoE y residual ancha estatica de 3 flujos. Incluye un codificador de vision Pixtral, esfuerzo de razonamiento configurable (low, high, max) y un drafter de decodificacion especulativa MTP de 3 tokens.

La relevancia de este repositorio es que ofrece una conversion sin perdidas a `MXFP4` nativo para los expertos enrutados y `BF16`/`F32` para el nucleo denso, reduciendo el peso a 254,9 GB, junto con el proyector de vision BF16 (3,39 GB) y el drafter MTP (6,52 GB). Esta empaquetado para el runtime de Magnitude y no es cargable por `llama.cpp` estandar, que todavia no soporta la arquitectura `nemochonk`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hybrid MoE: 37 bloques Gated DeltaProduct (atencion lineal) + 9 bloques Sparse MQA, 46 capas / 92 subcapas, Shortcut Latent MoE top-10, residual ancha estatica de 3 flujos |
| Parametros totales | 433.775.134.547 (≈433,8B segun metadatos del Hub; 422,1B segun la model card) |
| Parametros activos | 24,1B |
| Longitud de contexto | Hasta 1.000.000 tokens |
| Tipos de cuantizacion | `MXFP4` nativo (expertos enrutados, E2M1 + escalas UE8M0 de grupo 32) + `BF16`/`F32` (nucleo denso) |
| Idiomas soportados | No disponible |
| Licencia | `mistral-5-ecosystem-open-weight-license` (etiquetada como `other` en el Hub) |
| Formato de pesos | GGUF (repo de 264,8 GB; pesos principales 254,9 GB, drafter MTP 6,52 GB, proyector vision 3,39 GB) |

## Arquitectura y entrenamiento

La arquitectura es un transformer hibrido con mezcla de expertos. Cada token activa 24,1B de parametros de un total de 422,1B. El modelo alterna 37 bloques de atencion lineal Gated DeltaProduct (una variante de atencion con estado recurrente que reduce el coste cuadratico) con 9 bloques de Sparse MQA con indexadores Lightning. La capa MoE dispone de 512 expertos enrutados con activacion ReLU² con clamp y un experto compartido, seleccionando top-10 mediante Shortcut Latent MoE. La residual ancha estatica de 3 flujos es una innovacion estructural que separa la informacion en tres corrientes paralelas.

El paquete incluye un drafter MTP (Multi-Token Prediction) de 3 tokens para decodificacion especulativa, que acelera la generacion al proponer varios tokens por paso de verificacion, y un proyector de vision Pixtral en BF16 para entrada de imagenes. La cuantizacion `MXFP4` es nativa del checkpoint original de Mistral, no una cuantizacion posterior: los pesos se reempaquetan bit a bit, por lo que la conversion es sin perdidas. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

## Capacidades

- Generacion de texto y conversacion multi-turno con ventana de hasta 1M tokens.
- Razonamiento con esfuerzo configurable (`reasoning_effort`: low, high, max), que permite ajustar el coste computacional frente a la profundidad de razonamiento.
- Entrada multimodal imagen-texto mediante el codificador de vision Pixtral.
- Razonamiento multi-paso y uso como agente, con soporte de conexiones a herramientas de desarrollo (Pi, OpenCode, Codex, Claude Code, Cline, entre otras) segun la documentacion de Magnitude.
- Decodificacion especulativa integrada mediante drafter MTP de 3 tokens.
- API local compatible con OpenAI (`/inference/v1`) y con Anthropic (`/inference/anthropic`).
- Soporte de tool calling y function calling: no confirmado explicitamente en la informacion disponible.
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Asistente de codigo en IDE: el modelo se conecta en un clic a herramientas como Codex, Claude Code o Cline a traves de Magnitude, aprovechando su contexto de 1M tokens para mantener el estado de repositorios completos y su modo de razonamiento configurable para tareas de depuracion compleja.
- Analisis de documentos extensos con imagenes: gracias a la ventana de 1M tokens y al proyector Pixtral, puede procesar informes, contratos o articulos con figuras y tablas en una sola pasada sin troceado.
- Agentes autonomos multi-paso: el soporte de razonamiento con esfuerzo configurable y la decodificacion especulativa MTP permiten ejecutar bucles de planificacion y accion con menor latencia en tareas de automatizacion.
- Atencion al cliente multimodal: conversaciones multi-turno con contexto largo que incluyen capturas de pantalla o imagenes adjuntas por el usuario, manteniendo el historial completo dentro de la ventana de contexto.
- Generacion aumentada por recuperacion (RAG) sobre corpus masivos: el contexto de 1M tokens permite inyectar decenas de documentos completos sin seleccion previa agresiva, reduciendo perdida de informacion en la recuperacion.
- Despliegue local en estaciones de trabajo con GPU de gran memoria: mediante el runtime Magnitude y la API local compatible con OpenAI, se integra en pipelines internos sin depender de servicios en la nube.
- Evaluacion e investigacion de arquitecturas hibridas: al exponer pesos `MXFP4` nativos y `BF16`, sirve para estudiar el comportamiento de atencion lineal Gated DeltaProduct y enrutamiento Shortcut Latent MoE en condiciones reales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos principales ocupan 254,9 GB en `MXFP4`+`BF16`; a ello se suman 6,52 GB del drafter MTP y 3,39 GB del proyector de vision. La memoria total necesaria supera los 265 GB solo para pesos, mas la cache KV correspondiente al contexto utilizado (que crece con la ventana de hasta 1M tokens, atenuada por los bloques de atencion lineal).
- GPU recomendadas: no se especifican modelos concretos en la informacion disponible. Por el volumen de pesos, se requiere un sistema con al menos 265 GB de memoria de GPU o memoria unificada, lo que excluye GPUs consumer individuales.
- Cabe en GPU consumer: no, con los datos disponibles (los pesos superan ampliamente la VRAM de cualquier GPU consumer actual).
- Opciones de despliegue: Magnitude Desktop y Magnitude CLI (`magnitude models pull`, `magnitude serve`), con soporte de Docker para servidores. `llama.cpp` estandar no soporta la arquitectura `nemochonk` y no carga estos ficheros. No se mencionan vLLM, TGI ni Ollama.
- Latencia y throughput estimados: no disponibles. La aplicacion Magnitude muestra una estimacion de tok/s por hardware antes de la descarga, pero no se publican cifras concretas.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones de modelos comparables en la informacion proporcionada. La unica referencia disponible es el checkpoint base del que deriva este paquete:

| Modelo | Parametros totales / activos | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| magnitudedev/NemoChonk-Flash-422B-A24B-Preview-GGUF | ≈433,8B / 24,1B | 1M tokens | GGUF (`MXFP4`+`BF16`) | mistral-5-ecosystem-open-weight-license | Paquete para Magnitude, con drafter MTP y proyector Pixtral |
| mistralai/NemoChonk-Flash-422B-A24B-Preview | 422,1B / 24,1B | 1M tokens | Checkpoint original de Mistral | mistral-5-ecosystem-open-weight-license | Modelo base; el GGUF se repaqueta sin perdidas desde aqui |

Alternativas de otros fabricantes con arquitectura o tamano comparable: no disponible.

## Limitaciones y advertencias

- Compatibilidad restringida: los ficheros no cargan en `llama.cpp` estandar ni en runtimes que no implementen la arquitectura `nemochonk` (Gated DeltaProduct, residual ancha de 3 flujos y Shortcut Latent MoE). El uso practico queda ligado al ecosistema Magnitude.
- Requisitos de memoria muy elevados (mas de 265 GB solo en pesos), lo que limita el despliegue a servidores o estaciones de trabajo de gama alta.
- La licencia `mistral-5-ecosystem-open-weight-license` es una licencia propia con condiciones especificas; es necesario revisar el texto completo antes de cualquier uso comercial.
- Discrepancia en el recuento de parametros: los metadatos del Hub indican 433.775.134.547 mientras que la model card cita 422,1B totales. Conviene verificar cual corresponde al checkpoint final.
- Riesgo de alucinacion: no se han publicado evaluaciones de fiabilidad en la informacion disponible.
- Sesgos conocidos: no disponibles.
- Idiomas soportados: no disponibles; no se puede confirmar el rendimiento en castellano.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia comunitaria de validacion del paquete.
- La cuantizacion `MXFP4` de los expertos es nativa y sin perdidas respecto al checkpoint, pero el resto del nucleo denso se mantiene en `BF16`/`F32`, de modo que el ahorro de memoria proviene unicamente de los expertos enrutados.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/magnitudedev/NemoChonk-Flash-422B-A24B-Preview-GGUF
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Flash-422B-A24B-Preview
- Licencia: https://huggingface.co/mistralai/NemoChonk-Flash-422B-A24B-Preview/blob/main/LICENSE.md
- Web de Magnitude: https://magnitude.dev
- Descarga de Magnitude: https://magnitude.dev/download
- Documentacion: https://docs.magnitude.dev
- Instalacion CLI: https://docs.magnitude.dev/installation/cli-only
- Instalacion con Docker: https://docs.magnitude.dev/installation/docker
- Repositorio GitHub: https://github.com/magnitudedev/magnitude
- Discord: https://discord.gg/EHt48pPWdC
- Twitter/X: https://x.com/usemagnitude
