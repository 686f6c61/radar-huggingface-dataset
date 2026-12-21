# magnitudedev/NemoChonk-Nano-95B-A7B-Preview-GGUF

## Resumen

NemoChonk-Nano-95B-A7B-Preview-GGUF es la distribucion en formato GGUF de la cuantizacion del modelo Mistral 5 Nano Preview (identificador base `mistralai/NemoChonk-Nano-95B-A7B-Preview`), publicada por magnitudedev para su uso dentro de la aplicacion Magnitude. El modelo original es un transformer hibrido de tipo Mixture-of-Experts con 95.200 millones de parametros totales y 6.700 millones activos, disenado por Mistral AI para cargas de razonamiento multimodal (texto e imagen) con contexto muy largo.

La relevancia de esta publicacion es que ofrece tres variantes de cuantizacion de pesos que reducen drasticamente el espacio necesario frente a los pesos originales: una variante nativa de 4 bits (MXFP4, 58,5 GB) que preserva los pesos de expertos bit a bit, una de 3 bits (IQ3_XXS, 41,0 GB) y una de 2 bits (IQ2_XXS, 29,7 GB). Todas conservan el drafter MTP original y el proyector de vision Pixtral separado, lo que permite ejecutar un modelo de casi 100.000 millones de parametros en hardware de consumo o servidores modestos.

Es importante senalar que la arquitectura `nemochonk` no esta soportada por `llama.cpp` estandar en el momento de la publicacion, por lo que el modelo requiere el runtime de Magnitude (CLI o aplicacion de escritorio) para su ejecucion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido MoE con atencion lineal (Gated DeltaProduct) y Sparse MQA |
| Parametros totales | 98.498.932.879 (~95,2B) |
| Parametros activos | ~6,7B (A7B) |
| Longitud de contexto | Hasta 1M tokens |
| Tipos de cuantizacion | MXFP4 (4 bits nativo), IQ3_XXS (3 bits), IQ2_XXS (2 bits); IQ4_NL y Q6_K en proyecciones densas seleccionadas |
| Idiomas soportados | no disponible |
| Licencia | mistral-5-ecosystem-open-weight-license |
| Formato de pesos | GGUF (con proyector de vision Pixtral separado y drafter MTP) |

## Arquitectura y entrenamiento

El modelo base es un transformer hibrido con 40 bloques de tronco: 32 bloques de atencion lineal Gated DeltaProduct y 8 bloques de Sparse MQA. Emplea un esquema MoE con 512 expertos enrutados mas 1 experto compartido, seleccion top-10 con "shortcut latent MoE", y un residual estatico ancho de 3 flujos. Incluye atencion multimodal mediante proyector Pixtral y un drafter MTP (multi-token prediction) para decodificacion especulativa. El razonamiento es configurable mediante el parametro `reasoning_effort` (niveles low, high y max).

La cuantizacion de esta publicacion se realizo con Block-GPTQ con descomposicion de Cholesky de 256 columnas sobre los 14.336 expertos enrutados de las 28 capas MoE. La variante MXFP4 mantiene los pesos de expertos bit a bit (valor E2M1 por peso y escala UE8M0 cada 32 pesos), mientras que las variantes IQ3_XXS e IQ2_XXS comprimen los expertos y emplean una mezcla de IQ4_NL y Q6_K en proyecciones densas seleccionadas. Los detalles del dataset de entrenamiento, numero de tokens y proceso de alineacion (RLHF/DPO) no se especifican en la informacion disponible.

## Capacidades

- Generacion de texto y razonamiento de multiples pasos con esfuerzo de razonamiento ajustable (low, high, max).
- Procesamiento de imagenes y texto (pipeline image-text-to-text) mediante proyector Pixtral.
- Contexto de hasta 1M tokens, apto para documentos extensos y conversaciones multi-turno largas.
- Soporte de modo conversacional.
- Decodificacion especulativa mediante drafter MTP incluido en cada variante.
- Compatibilidad con endpoints OpenAI y Anthropic a traves del servidor local de Magnitude (puerto 10100).
- Integracion con agentes y herramientas de desarrollo (Pi, OpenCode, Hermes, OpenClaw, Codex, Claude Code, Oh My Pi, Cline) segun la documentacion del publicador.
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Asistentes de codigo en local: el modelo puede integrarse como backend de agentes como Codex o Claude Code mediante la API compatible con OpenAI/Anthropic de Magnitude, aprovechando los 6,7B parametros activos para mantener latencia baja en hardware de gama alta de consumo.
- Analisis de documentos extensos con imagenes: con 1M tokens de contexto y vision Pixtral, permite procesar informes, contratos o documentacion tecnica que combine texto y figuras en una sola pasada.
- Razonamiento configurable para tareas de distinta complejidad: el parametro `reasoning_effort` permite usar el nivel low para respuestas rapidas y max para problemas matematicos o de planificacion, ajustando coste computacional.
- Despliegue en servidores modestos: la variante IQ2_XXS (29,7 GB) hace viable ejecutar un MoE de 95B en GPUs de 24-48 GB de VRAM o en configuraciones multi-GPU consumer, algo inviable con pesos completos.
- Pipelines de vision por computador asistida: el proyector Pixtral permite extraer descripciones, resumenes o respuestas sobre imagenes dentro de flujos automatizados de documentacion o QA visual.
- Entornos air-gapped o de privacidad: al ejecutarse localmente via Magnitude CLI o Docker, el modelo permite procesar datos sensibles sin salida a la nube, con API local en el puerto 10100.
- Prototipado de agentes multi-paso: el drafter MTP acelera la generacion en cadenas de razonamiento largas, util en tareas de planificacion y uso de herramientas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: ~58,5 GB para MXFP4, ~41,0 GB para IQ3_XXS y ~29,7 GB para IQ2_XXS, mas el proyector de vision Pixtral y el drafter MTP (overhead adicional no cuantificado en la informacion).
- GPU recomendadas: no se especifican modelos concretos en la informacion; por tamano de pesos, las variantes requieren GPUs de 48-80 GB (A100 80GB, H100) o configuraciones multi-GPU para MXFP4, y GPUs de 40-48 GB (A6000, L40S) o duales de 24 GB para IQ3_XXS e IQ2_XXS.
- Cabe en GPU consumer: la variante IQ2_XXS podria caber en configuraciones multi-GPU de 24 GB (por ejemplo, dos RTX 4090), aunque no se confirma en la informacion disponible.
- Opciones de despliegue: aplicacion Magnitude Desktop (macOS, Windows, Linux), Magnitude CLI (`magnitude models pull`), `magnitude serve` con API local compatible OpenAI y Anthropic, y Docker. `llama.cpp` estandar no soporta la arquitectura `nemochonk`.
- Latencia y throughput: no disponibles; Magnitude muestra una estimacion de tok/s por hardware antes de la descarga.

## Comparativa con modelos similares

No se dispone de datos de rendimiento ni de especificaciones de modelos comparables en la informacion proporcionada. Como referencia estructural, el propio modelo base `mistralai/NemoChonk-Nano-95B-A7B-Preview` comparte arquitectura y parametros (95,2B totales / 6,7B activos, 1M de contexto) pero en pesos originales sin cuantizar, con un tamano de repo muy superior.

| Modelo | Parametros | Contexto | Licencia | Formato |
|---|---|---|---|---|
| NemoChonk-Nano-95B-A7B-Preview-GGUF (esta ficha) | 95,2B totales / 6,7B activos | 1M | mistral-5-ecosystem-open-weight-license | GGUF (MXFP4, IQ3_XXS, IQ2_XXS) |
| mistralai/NemoChonk-Nano-95B-A7B-Preview | 95,2B totales / 6,7B activos | 1M | mistral-5-ecosystem-open-weight-license | Pesos originales |

## Limitaciones y advertencias

- Compatibilidad restringida: `llama.cpp` estandar no soporta la arquitectura `nemochonk`; el modelo solo funciona con el runtime de Magnitude, lo que limita la portabilidad frente a otros GGUF.
- Licencia: `mistral-5-ecosystem-open-weight-license` es una licencia "other" con terminos propios; es necesario revisar el enlace de licencia antes de cualquier uso comercial.
- Idiomas soportados no documentados en la informacion disponible, lo que impide garantizar cobertura multilingue.
- Riesgo de alucinacion inherente a modelos de lenguaje de gran escala; no se documentan evaluaciones de fiabilidad en la informacion.
- Las variantes IQ3_XXS e IQ2_XXS son cuantizaciones con perdida sobre los expertos enrutados; la degradacion de calidad respecto a MXFP4 no se cuantifica en la informacion.
- Sesgos conocidos: no disponibles.
- El tamano del repositorio (284,9 GB) incluye todas las variantes; la descarga selectiva de una sola variante es necesaria para gestionar el almacenamiento.
- El modelo es una "Preview", por lo que su comportamiento y soporte pueden cambiar.

## Enlaces

- Hugging Face (esta publicacion): https://huggingface.co/magnitudedev/NemoChonk-Nano-95B-A7B-Preview-GGUF
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Licencia: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview/blob/main/LICENSE.md
- Descarga de Magnitude: https://magnitude.dev/download
- Documentacion: https://docs.magnitude.dev
- Instalacion CLI solo: https://docs.magnitude.dev/installation/cli-only
- Instalacion Docker: https://docs.magnitude.dev/installation/docker
- Repositorio GitHub: https://github.com/magnitudedev/magnitude
- Discord: https://discord.gg/EHt48pPWdC
- Twitter/X: https://x.com/usemagnitude
