# magnitudedev/NemoChonk-Flash-422B-A24B-Preview-GGUF

## Resumen

NemoChonk-Flash-422B-A24B-Preview es un modelo multimodal de tipo mezcla de expertos (MoE) desarrollado por Mistral AI, distribuido en formato GGUF por magnitudedev para su uso en la aplicacion Magnitude. El modelo base cuenta con 422,1 mil millones de parametros totales y 24,1 mil millones activos por token, con una ventana de contexto de 1 millon de tokens, vision Pixtral integrada y razonamiento configurable.

La arquitectura combina 52 bloques troncales repartidos en 92 subcapas, con 40 bloques Gated DeltaProduct y 12 bloques Sparse MQA, 512 expertos enrutados mas 1 experto compartido y un MoE latente de atajo top-10. Este repositorio ofrece tres variantes cuantizadas: MXFP4 sin perdida (254,9 GB), IQ3_XXS de 3 bits (175,5 GB) e IQ2_XXS de 2 bits (124,7 GB), todas ellas con el drafter MTP original y el proyector de vision Pixtral.

Es relevante porque permite ejecutar localmente un modelo de 422B parametros con capacidad multimodal y contexto de 1M en hardware de consumo o estaciones de trabajo, algo inviable con los pesos en bf16. La contrapartida es que la arquitectura `nemochonk` no esta soportada por `llama.cpp` estandar y requiere el runtime de Magnitude.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE hibrida: 52 bloques troncales en 92 subcapas (40 Gated DeltaProduct + 12 Sparse MQA), 512 expertos enrutados + 1 compartido, MoE latente de atajo top-10, residual ancho estatico de 3 flujos |
| Parametros totales | 433.775.134.547 (~433,8B segun metadatos del Hub; 422,1B segun la model card) |
| Parametros activos | 24,1B |
| Longitud de contexto | 1.000.000 tokens |
| Tipos de cuantizacion | MXFP4 (4 bits nativo sin perdida), IQ3_XXS (3 bits), IQ2_XXS (2 bits), IQ4_NL y Q6_K para proyecciones densas seleccionadas, bf16 |
| Idiomas soportados | no disponible |
| Licencia | mistral-5-ecosystem-open-weight-license (license: other) |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura MoE hibrida que mezcla bloques Gated DeltaProduct (una variante de atencion lineal con estado recurrente) con bloques Sparse MQA (atencion multi-query dispersa). El tronco se organiza en 52 bloques desplegados sobre 92 subcapas, con un residual ancho estatico de tres flujos. Cada capa MoE dispone de 512 expertos enrutados mas un experto compartido, con un mecanismo de atajo latente top-10 que selecciona los expertos activos. En total hay 18.432 expertos enrutados repartidos en 36 capas MoE.

La cuantizacion MXFP4 es nativa: cada peso usa un valor E2M1 con una escala UE8M0 compartida por cada 32 pesos, preservando los pesos de los expertos de Mistral bit a bit. Las variantes IQ3_XXS e IQ2_XXS comprimen los expertos enrutados y aplican una mezcla de IQ4_NL y Q6_K en proyecciones densas seleccionadas. Todas las variantes conservan el drafter MTP (multi-token prediction) original, incluidos sus 512 expertos MXFP4, lo que habilita decodificacion especulativa. El modelo incorpora vision mediante un proyector Pixtral separado. No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

## Capacidades

- Generacion de texto conversacional multi-turno con ventana de hasta 1M tokens.
- Razonamiento con esfuerzo configurable mediante el parametro `reasoning_effort` (valores `low`, `high` por defecto, `max`).
- Comprension de imagenes mediante el proyector de vision Pixtral (pipeline image-text-to-text).
- Decodificacion especulativa gracias al drafter MTP incluido en todas las variantes.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Integracion con clientes de agentes (Pi, OpenCode, Hermes, OpenClaw, Codex, Claude Code, Oh My Pi, Cline) a traves de la aplicacion Magnitude.
- API local compatible con OpenAI (`/inference/v1`) y con Anthropic (`/inference/anthropic`).

## Casos de uso

- Analisis de documentos extensos con imagenes: la ventana de 1M tokens permite procesar manuales tecnicos, contratos o informes completos junto con sus figuras y diagramas, usando el proyector Pixtral para interpretar el contenido visual sin trocear el documento.
- Asistentes de codigo integrados en IDE: el modelo puede conectarse a clientes como Cline, OpenCode o Claude Code mediante la API local compatible con OpenAI, sirviendo como backend de autocompletado, refactorizacion y explicacion de codigo en un entorno controlado.
- Revision de capturas y diagramas de arquitectura: el pipeline image-text-to-text permite describir, auditar o generar documentacion a partir de imagenes de interfaces, esquemas de red o diagramas UML.
- Razonamiento de alto esfuerzo para tareas complejas: con `reasoning_effort=max` el modelo puede destinarse a problemas de planificacion, analisis matematico o depuracion de sistemas donde se prioriza la precision sobre la latencia.
- Despliegue en estaciones de trabajo con GPU de gran memoria: la variante IQ2_XXS (124,7 GB) permite ejecutar el modelo en configuraciones con varias GPU de 48 GB o una GPU de 141 GB, habilitando inferencia local sin depender de la nube.
- Generacion aumentada por recuperacion (RAG) sobre corpus masivos: el contexto de 1M tokens reduce la necesidad de recuperacion selectiva, permitiendo inyectar colecciones enteras de documentacion en una sola peticion.
- Servidor de inferencia local con API dual: `magnitude serve` expone endpoints compatibles con OpenAI y Anthropic en el puerto 10100, lo que facilita sustituir proveedores en la nube por inferencia propia sin cambiar el codigo cliente.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 254,9 GB para MXFP4, 175,5 GB para IQ3_XXS y 124,7 GB para IQ2_XXS, segun los tamanos de cada variante indicados en la model card.
- GPU recomendadas: no disponible en la informacion proporcionada; por el volumen de memoria, las variantes requieren configuraciones multi-GPU de alta capacidad o GPU con 141 GB o mas.
- Cabe en GPU de consumo: la variante IQ2_XXS (124,7 GB) no cabe en una GPU de consumo individual; requeriria repartirse entre varias GPU.
- Opciones de despliegue: aplicacion de escritorio Magnitude (macOS, Windows, Linux), CLI `magnitude` (instalacion mediante `curl` en macOS/Linux o PowerShell en Windows), Docker y servidor headless con `magnitude serve`. `llama.cpp` estandar no soporta la arquitectura `nemochonk`.
- Latencia y throughput: no disponible en la informacion proporcionada; la aplicacion Magnitude muestra un estimado de tok/s por hardware antes de descargar el modelo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Vision | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NemoChonk-Flash-422B-A24B-Preview (GGUF) | 422,1B totales / 24,1B activos | 1M | Si (Pixtral) | mistral-5-ecosystem-open-weight-license | GGUF en Hugging Face, runtime Magnitude |
| NemoChonk-Flash-422B-A24B-Preview (base Mistral) | 422,1B totales / 24,1B activos | 1M | Si (Pixtral) | mistral-5-ecosystem-open-weight-license | Pesos originales en Hugging Face (mistralai) |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- La arquitectura `nemochonk` no esta soportada por `llama.cpp` estandar; el uso requiere el runtime de Magnitude, lo que limita la portabilidad a otros motores de inferencia.
- Las variantes IQ3_XXS e IQ2_XXS comprimen los expertos enrutados, por lo que introducen perdida de precision respecto a los pesos originales; solo MXFP4 preserva los pesos bit a bit.
- El tamano minimo de la variante mas comprimida (124,7 GB) exige hardware de gama alta o multi-GPU, fuera del alcance de GPU de consumo individuales.
- La licencia `mistral-5-ecosystem-open-weight-license` es de tipo "other" y puede imponer restricciones al uso comercial; es necesario revisar el texto completo antes de desplegar en produccion.
- No se dispone de informacion sobre sesgos conocidos, riesgo de alucinacion ni idiomas soportados.
- El modelo es una version "Preview", lo que implica que puede cambiar o ser sustituido por una version estable.
- El contexto de 1M tokens no garantiza que el modelo utilice toda la ventana con la misma calidad; no hay datos publicados sobre rendimiento en contextos largos.
- La generacion con `reasoning_effort=max` incrementa el consumo de tokens y la latencia; debe calibrarse segun el caso de uso.

## Enlaces

- Repositorio GGUF: https://huggingface.co/magnitudedev/NemoChonk-Flash-422B-A24B-Preview-GGUF
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Flash-422B-A24B-Preview
- Licencia: https://huggingface.co/mistralai/NemoChonk-Flash-422B-A24B-Preview/blob/main/LICENSE.md
- Descarga de Magnitude: https://magnitude.dev/download
- Documentacion: https://docs.magnitude.dev
- Instalacion CLI: https://docs.magnitude.dev/installation/cli-only
- Instalacion Docker: https://docs.magnitude.dev/installation/docker
- Repositorio GitHub: https://github.com/magnitudedev/magnitude
- Discord: https://discord.gg/EHt48pPWdC
- Twitter: https://x.com/usemagnitude
