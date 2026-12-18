# magnitudedev/NemoChonk-Nano-95B-A7B-Preview-GGUF

## Resumen

NemoChonk-Nano-95B-A7B-Preview-GGUF es un empaquetado en formato GGUF del modelo Mistral 5 Nano Preview de Mistral AI, preparado por magnitudedev para su uso en la aplicacion Magnitude. El modelo es un transformer hibrido de tipo Mixture of Experts (MoE) con 98.533.535.887 parametros totales (aproximadamente 95,2B) y unos 6,7B parametros activos por token, disenado para tareas de imagen-texto a texto y conversacion.

El empaquetado destaca por ser una conversion sin perdida (lossless) a formatos nativos MXFP4 y MXFP8: los expertos enrutados del MoE se repackan bit a bit en MXFP4 y las proyecciones densas en MXFP8, con embeddings, LM head, normas, routers y el codificador de vision en BF16/F32. Ademas, el paquete incluye un drafter especulativo MTP de 3 tokens y un proyector de vision Pixtral en BF16.

Su relevancia actual radica en que permite ejecutar un modelo MoE de casi 100B parametros con cuantizacion nativa de 4 bits en hardware local mediante Magnitude, con soporte de vision, razonamiento ajustable y una ventana de contexto de hasta 1M tokens. Es importante senalar que la arquitectura `nemochonk` no es compatible con `llama.cpp` estandar, por lo que requiere el runtime de Magnitude.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido MoE con bloques de atencion linear Gated DeltaProduct y bloques Sparse MQA; 36 capas / 72 subcapas; 29 bloques Gated DeltaProduct + 7 bloques Sparse MQA; 512 expertos enrutados + 1 experto compartido; top-10 Shortcut Latent MoE; residual ancho estatico de 3 flujos |
| Parametros totales | 98.533.535.887 (~95,2B) |
| Parametros activos | ~6,7B |
| Longitud de contexto | Hasta 1M tokens |
| Tipos de cuantizacion | MXFP4 (expertos enrutados), MXFP8 (proyecciones densas), BF16/F32 (embeddings, LM head, normas, routers, coeficientes residuales, codificador de vision) |
| Idiomas soportados | No disponible |
| Licencia | mistral-5-ecosystem-open-weight-license (licencia "other") |
| Formato de pesos | GGUF (con cuantizacion nativa MXFP4/MXFP8); incluye mmproj BF16 para vision y drafter MTP |

## Arquitectura y entrenamiento

El modelo base es Mistral 5 Nano Preview (`mistralai/NemoChonk-Nano-95B-A7B-Preview`), un transformer hibrido con 36 capas y 72 subcapas que combina 29 bloques de atencion linear Gated DeltaProduct con 7 bloques de Sparse MQA. Emplea una arquitectura MoE con 512 expertos enrutados mas 1 experto compartido y enrutamiento top-10 Shortcut Latent MoE, lo que resulta en ~6,7B parametros activos sobre un total de ~95,2B. Incluye un residual ancho estatico de 3 flujos y una cabeza de prediccion multi-token (MTP) de 3 tokens para decodificacion especulativa.

En cuanto al empaquetado GGUF, magnitudedev repacka los pesos bit a bit desde el checkpoint oficial de Mistral: los 36 capas del tronco (512 expertos enrutados x 3 proyecciones, activacion ReLU² con clamp) y los 512 expertos enrutados de la cabeza MTP se convierten a MXFP4 nativo (codigos E2M1 + escalas de grupo-32 UE8M0) sin perdida de re-cuantizacion. Las proyecciones densas usan MXFP8 nativo (codigos F8_E4M3 + escalas UE8M0) y el resto de componentes permanecen en BF16/F32. No se dispone de informacion sobre el numero de tokens de entrenamiento, composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

## Capacidades

- Generacion de texto y conversacion multi-turno con razonamiento ajustable mediante el parametro `reasoning_effort` (valores `low`, `high` por defecto, `max`).
- Procesamiento de imagen y texto (pipeline `image-text-to-text`) gracias al codificador de vision Pixtral incluido como proyector `mmproj` en BF16.
- Razonamiento multi-paso y modo de pensamiento ajustable, con etiquetas think segun la model card.
- Decodificacion especulativa mediante un drafter MTP de 3 tokens embebido y tambien disponible de forma independiente (1,80 GB), lo que acelera la generacion.
- Ventana de contexto de hasta 1M tokens, adecuada para documentos extensos y conversaciones largas.
- Compatibilidad con endpoints OpenAI y Anthropic a traves del servidor local de Magnitude en el puerto 10100.
- Integracion con agentes y herramientas de desarrollo (Pi, OpenCode, Hermes, OpenClaw, Codex, Claude Code, Oh My Pi, Cline) mediante conexiones de un clic.
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Atencion al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con contexto de hasta 1M tokens, manteniendo el historial completo de interacciones sin truncar, gracias a su ventana de contexto extendida y su modo conversacional.
- Analisis de documentos con imagenes: al soportar entrada imagen-texto mediante el proyector Pixtral, puede extraer informacion de capturas, diagramas o documentos escaneados y responder preguntas sobre ellos en un mismo flujo.
- Generacion de codigo asistida en local: con ~6,7B parametros activos y cuantizacion MXFP4, puede ejecutarse en estaciones de trabajo para autocompletado y refactorizacion, integrándose en herramientas como Claude Code o Cline mediante la API compatible con Anthropic/OpenAI.
- Agentes autonomos multi-paso: el modo de razonamiento ajustable (`low`/`high`/`max`) permite equilibrar latencia y profundidad de razonamiento segun la tarea, adecuado para pipelines de agentes que requieren planificacion y ejecucion de pasos encadenados.
- Razonamiento sobre contextos muy largos: analisis de repositorios completos, libros o expedientes legales de cientos de miles de tokens aprovechando la ventana de 1M tokens.
- Despliegue en servidor headless o contenedor: la CLI de Magnitude y las opciones Docker permiten servir el modelo en maquinas SSH o entornos contenerizados con API local en el puerto 10100.
- Decodificacion especulativa para baja latencia: el drafter MTP de 3 tokens incluido reduce el tiempo por token en generacion autoregresiva, util en aplicaciones interactivas de chat.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el paquete MXFP4 pesa 58,5 GB, mas 3,34 GB del proyector de vision BF16 y 1,80 GB del drafter MTP independiente; se requiere al menos ~60-65 GB de memoria para cargar el modelo completo con vision.
- GPU recomendadas: no se especifican en la informacion disponible; por el tamano del paquete, se necesitan GPU con 64 GB o mas (A100 80GB, H100, o configuraciones multi-GPU consumer).
- Cabe en GPU consumer: no de forma individual en GPUs de 24 GB; requiere reparto entre varias GPU o uso de memoria del sistema.
- Opciones de despliegue: Magnitude Desktop (macOS, Windows, Linux), Magnitude CLI (`magnitude models pull`), `magnitude serve` con API OpenAI/Anthropic en puerto 10100, y Docker. No es compatible con `llama.cpp` estandar porque la arquitectura `nemochonk` (Gated DeltaProduct, residual ancho de 3 flujos, Shortcut Latent MoE y tensores de escala FP8 UE8M0 separados) no esta soportada.
- Latencia y throughput: no disponibles en la informacion proporcionada; Magnitude muestra una estimacion de tok/s segun el hardware al seleccionar el modelo.

## Comparativa con modelos similares

| Modelo | Parametros totales | Parametros activos | Contexto | Licencia | Formato / disponibilidad |
|---|---|---|---|---|---|
| NemoChonk-Nano-95B-A7B-Preview-GGUF (este) | ~95,2B | ~6,7B | 1M tokens | mistral-5-ecosystem-open-weight-license | GGUF MXFP4/MXFP8, solo Magnitude |
| Mistral 5 Nano Preview (base) | ~95,2B | ~6,7B | 1M tokens | mistral-5-ecosystem-open-weight-license | Checkpoint oficial de Mistral |
| Alternativas de misma categoria | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento ni de otros modelos comparables en la informacion proporcionada para establecer una comparativa cuantitativa.

## Limitaciones y advertencias

- Compatibilidad restringida: `llama.cpp` estandar no soporta la arquitectura `nemochonk`, por lo que estos ficheros GGUF solo cargan en Magnitude; no son portables a otros runtimes GGUF habituales.
- Licencia: `mistral-5-ecosystem-open-weight-license` (categoria "other"), con restricciones especificas que deben revisarse en el enlace de licencia antes de uso comercial.
- Idiomas soportados no documentados en la informacion disponible; no se puede garantizar cobertura multilingue.
- Riesgo de alucinacion: no se han publicado evaluaciones de fidelidad ni benchmarks en la informacion disponible.
- Sesgos conocidos: no disponibles.
- El paquete es una preview (nombre "Preview"), por lo que el comportamiento puede cambiar en versiones posteriores.
- El modelo base es de Mistral AI; este repositorio es una conversion de terceros (magnitudedev) y no el checkpoint oficial.
- El uso de vision requiere cargar el proyector `mmproj` BF16 adicional (3,34 GB), lo que incrementa los requisitos de memoria.
- La decodificacion especulativa MTP requiere el drafter correspondiente; su ausencia degrada el rendimiento de generacion.

## Enlaces

- Repositorio GGUF: https://huggingface.co/magnitudedev/NemoChonk-Nano-95B-A7B-Preview-GGUF
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Licencia: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview/blob/main/LICENSE.md
- Descarga de Magnitude: https://magnitude.dev/download
- Documentacion: https://docs.magnitude.dev
- Instalacion CLI solo: https://docs.magnitude.dev/installation/cli-only
- Docker: https://docs.magnitude.dev/installation/docker
- Repositorio GitHub: https://github.com/magnitudedev/magnitude
- Discord: https://discord.gg/EHt48pPWdC
- Twitter/X: https://x.com/usemagnitude
