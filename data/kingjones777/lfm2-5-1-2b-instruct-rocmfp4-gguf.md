# kingjones777/LFM2.5-1.2B-Instruct-ROCmFP4-GGUF

## Resumen

LFM2.5-1.2B-Instruct-ROCmFP4-GGUF es una cuantización de 4 bits del modelo instructivo LFM2.5-1.2B-Instruct de LiquidAI, publicada por el usuario kingjones777. El objetivo no es otro que ofrecer una versión ejecutable del modelo base en GPUs AMD, concretamente en el APU Ryzen AI Max+ 395 (Radeon 8060S, arquitectura gfx1151, conocida como Strix Halo), usando el formato propietario ROCmFP4 dentro del ecosistema llama.cpp.

Se trata de un checkpoint de 148 tensores y 0,65 GiB en disco, con una media de 4,74 bits por peso: las capas feed-forward, recurrentes y de atención se almacenan en ROCmFP4 (4,5 bits por peso, dos escalas por cada 32 pesos) y el embedding de entrada en Q6_K (6,56 bits). Las normas y escalas permanecen en FP32. El repositorio incluye dos ficheros (`_COHERENT` y `_LEAN`) que son idénticos byte a byte salvo la clave `general.file_type`.

La relevancia de esta ficha radica en que es la primera cuantización ROCmFP4 publicada de un checkpoint LFM2.5 y en que incluye mediciones reales de rendimiento sobre hardware AMD, un nicho donde escasean los datos reproducibles. El modelo base soporta contexto de hasta 128.000 tokens según la model card del cuantizador y dispone de modo de razonamiento activable por petición mediante `chat_template_kwargs.enable_thinking`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | lfm2 (transformer híbrido con capas recurrentes, según la model card del cuantizador); detalles completos del modelo base no disponibles |
| Parametros totales | no disponible (el recuento de parámetros del repo no está verificado; no se infiere del tamaño de los pesos) |
| Parametros activos | no aplica (no se indica que sea MoE) |
| Longitud de contexto | 128.000 tokens (contexto cargado en las mediciones del autor); ejemplo de ejecución con 32.768 |
| Tipos de cuantizacion | ROCmFP4 (4,5 bits) en capas feed-forward, recurrentes y de atención; Q6_K (6,56 bits) en el embedding de entrada; media de 4,74 bits por peso; normas y escalas en FP32 |
| Idiomas soportados | no disponible |
| Licencia | lfm1.0 (etiqueta `other` con `license_name: lfm1.0`) |
| Formato de pesos | GGUF (llama.cpp / fork ROCmFPX), 148 tensores, 695.755.456 bytes (0,65 GiB) |

## Arquitectura y entrenamiento

El modelo base es LiquidAI/LFM2.5-1.2B-Instruct, un modelo instructivo de la familia LFM2 de LiquidAI. La arquitectura declarada en el GGUF es `lfm2`, con capas feed-forward, capas recurrentes y capas de atención diferenciadas en el proceso de cuantización, lo que indica una topología híbrida en lugar de un transformer puramente atencional. El modelo está ajustado para instrucciones (`Instruct`) y tiene la proyección de salida atada al embedding de tokens, motivo por el que las dos recetas de cuantización (`COHERENT` y `LEAN`) producen ficheros idénticos.

No hay información disponible sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO. La innovación técnica destacable de este repositorio no está en el entrenamiento, sino en la cuantización: ROCmFP4 es un formato de tensor de 4 bits diseñado para GPUs AMD, con 4,5 bits efectivos por peso y dos escalas por cada grupo de 32 pesos, soportado únicamente por el fork ROCmFPX de llama.cpp. El autor también publica el motor de inferencia Super Roc, con builds de vista previa para RDNA 3 (gfx1100, gfx1101, gfx1102, gfx1103), RDNA 3.5 (gfx1150, gfx1152) y RDNA 4 (gfx1200, gfx1201).

## Capacidades

- Generación de texto conversacional en formato instructivo (pipeline `text-generation`, tag `conversational`).
- Modo de razonamiento (etiquetas think) desactivable en el arranque (`--think off`) y activable por petición con `chat_template_kwargs.enable_thinking`.
- Llamada a herramientas (tool calling): las mediciones del autor reportan 7/7 llamadas correctas en modo `required` y 7/7 en modo `auto` sobre el fichero `_LEAN`.
- Generación de código: el autor mide throughput específico con prompts de código (hasta 223,3 tok/s de media en 6 prompts, rango 222,6-223,9 tok/s).
- Caché de prompt entre turnos: 4.833 de 4.853 tokens de prompt reutilizados en el segundo turno según las mediciones publicadas.
- Capacidades multilingües: no disponible.
- Visión, audio u otras modalidades: no disponibles; el repositorio solo declara texto.

## Casos de uso

- Asistente conversacional local en un Ryzen AI Max+ 395: el modelo cabe íntegro en 0,65 GiB y se carga en 1 segundo según las mediciones del autor, lo que permite un asistente de escritorio con arranque casi instantáneo y sin dependencia de la nube.
- Automatización de agentes con llamadas a herramientas: las pruebas del autor con `tool_choice` en modo `required` y `auto` obtienen 7/7 aciertos, lo que lo hace apto para flujos de agente de un solo paso o cadenas cortas sobre hardware de consumo.
- Procesamiento de documentos largos: con 128.000 tokens de contexto cargados, el modelo puede resumir o consultar contratos, informes o transcripciones extensas en local, aprovechando la caché de prompt para turnos sucesivos sobre el mismo documento.
- Generación de código asistida en el editor: con un throughput medido de más de 220 tok/s en prompts de código sobre Strix Halo, es viable como backend local de autocompletado o chat de código en un IDE.
- Clasificación y extracción estructurada en pipelines de datos: el soporte de tool calling y de modo instructivo permite usarlo como extractor de campos JSON desde texto no estructurado en procesos por lotes nocturnos.
- Prototipado de aplicaciones de IA en entornos AMD con restricciones de memoria: al ocupar 0,65 GiB, deja la mayor parte de la memoria unificada del APU disponible para otros procesos, algo útil en estaciones de trabajo con virtualización o contenedores.
- Evaluación de cuantizaciones ROCmFP4 frente a k-quants estándar: el repositorio sirve como banco de pruebas para quien necesite comparar precisión y velocidad en GPUs AMD antes de adoptar este formato en producción.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la información disponible. El autor indica explícitamente que no hay ninguna medición de calidad registrada para el fichero `_LEAN`.

Los únicos datos numéricos son mediciones de rendimiento de inferencia en AMD Ryzen AI Max+ 395 (Radeon 8060S, gfx1151), 128 GB, un request a la vez:

| Metrica | Valor |
|---|---|
| Tiempo de carga | 1 s |
| Prompt tok/s (prompt de 1k) | 5303,6 |
| Prompt tok/s (prompt de 8k) | 3344,4 |
| Generacion tok/s (prompt de 1k) | 198,69 |
| Generacion tok/s (prompt de 8k) | 158,39 |
| Generacion de codigo tok/s | 202,2 (media de 2 prompts) y 223,3 (media de 6 prompts, rango 222,6-223,9) |
| Prompt processing, prompt de 1585 tokens | 6992,6 tok/s |
| Generacion tras ese prompt (hasta 256 tokens) | 210,7 tok/s |
| Tool calls correctas (required / auto) | 7/8 / 7/8 (version 0.20.0) y 7/7 / 7/7 (fichero LEAN) |
| Cache de prompt en turno 2 (tokens cacheados / prompt) | 4833 / 4853 |
| Contexto cargado | 128.000 tokens |
| Drafter | desactivado |

## Requisitos de hardware

- Tamaño del fichero: 695.755.456 bytes (0,65 GiB) por checkpoint; el repo completo ocupa 1,4 GB.
- GPU objetivo: AMD Ryzen AI Max+ 395 con Radeon 8060S (gfx1151, Strix Halo). Las mediciones publicadas son de un equipo con 128 GB de memoria.
- Otras GPUs AMD con build de vista previa: RDNA 3 (gfx1100, gfx1101, gfx1102, gfx1103), RDNA 3.5 (gfx1150, gfx1152) y RDNA 4 (gfx1200, gfx1201). No hay velocidades publicadas para esos chips.
- Si la GPU tiene menos memoria que el modelo, el motor puede mantener algunas capas en memoria del sistema, a menor velocidad.
- GPU de consumo NVIDIA con CUDA: el formato ROCmFP4 solo existe en el fork ROCmFPX de llama.cpp, por lo que estas GPUs no son el destino de estos ficheros; los k-quants estándar del modelo base serían la alternativa.
- Opciones de despliegue: Super Roc (`superroc serve ... llm --model ... --context 128000`), Lemonade configurado con `lemonade config set llamacpp.rocm_bin=/opt/superroc/lemonade`, y builds de ROCmFPX para toolboxes de Strix Halo de kyuz0.
- La API expuesta es compatible con endpoints (`endpoints_compatible` en las etiquetas del repositorio del cuantizador).
- Throughput y latencia medidos: hasta 6992,6 tok/s de procesamiento de prompt y hasta 223,3 tok/s de generación en prompts de código, con un request simultáneo y temperatura 0.

## Comparativa con modelos similares

No hay datos de benchmarks de calidad en la información disponible, por lo que la comparación se limita a características verificables.

| Modelo | Parametros | Contexto | Formato / cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LFM2.5-1.2B-Instruct-ROCmFP4-GGUF (este repo) | no disponible | 128.000 tokens (según el cuantizador) | GGUF con ROCmFP4, 0,65 GiB, 4,74 bits/peso | lfm1.0 | Hugging Face, motor Super Roc y Lemonade |
| LiquidAI/LFM2.5-1.2B-Instruct (modelo base) | no disponible | no disponible en esta ficha | safetensors y GGUF k-quant estándar | lfm1.0 | Hugging Face |
| Cuantizaciones GGUF k-quant de terceros del mismo modelo base (unsloth y otros) | no disponible | no disponible | GGUF Q4/Q5/Q6/Q8 estándar | lfm1.0 | Hugging Face |
| Modelos comparables de otros fabricantes en el rango de 1-2B | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El repositorio no incluye ninguna medición de calidad: no se conoce la degradación de precisión introducida por ROCmFP4 frente al modelo base en tareas de razonamiento, código o matemáticas.
- ROCmFP4 es un formato de tensor que Hugging Face no reconoce, por lo que la etiqueta de cuantización que muestra la plataforma puede no coincidir con la real (4,74 bits/peso, 0,65 GiB).
- Solo funciona en runtime: requiere el fork ROCmFPX de llama.cpp o Super Roc. Los ficheros no son cargables en llama.cpp estándar ni, previsiblemente, en otros backends GGUF habituales.
- Las velocidades publicadas corresponden a un único APU (Ryzen AI Max+ 395, 128 GB) con una sola petición simultánea y temperatura 0; el rendimiento con concurrencia o en otros chips no está medido.
- Para RDNA 3, RDNA 3.5 y RDNA 4 solo hay builds de vista previa, sin velocidades ni garantía de funcionamiento; el propio autor pide reportes de fallos.
- Riesgo de alucinación y sesgos: no hay información disponible sobre sesgos evaluados ni sobre tasas de alucinación del modelo base.
- Idiomas soportados: no disponible, por lo que no se puede garantizar calidad en castellano.
- Licencia: `lfm1.0` con condición de uso restringida (`other`). Antes de usar el modelo en producción comercial hay que revisar el texto enlazado en la model card del modelo base (`LICENSE` de LiquidAI).
- Las etiquetas de tool calling se midieron con un conjunto pequeño (7-8 pruebas) y no constituyen una validación exhaustiva de agentes multi-paso.
- El cuantizador es un usuario individual (kingjones777), no LiquidAI; el soporte y el mantenimiento dependen del proyecto Super Roc.

## Enlaces

- Repositorio del modelo: https://huggingface.co/kingjones777/LFM2.5-1.2B-Instruct-ROCmFP4-GGUF
- Modelo base: https://huggingface.co/LiquidAI/LFM2.5-1.2B-Instruct
- Licencia del modelo base: https://huggingface.co/LiquidAI/LFM2.5-1.2B-Instruct/blob/main/LICENSE
- Motor Super Roc: https://github.com/kingjones30/superroc
- Build de vista previa AMD (RDNA 3, 3.5 y 4): https://github.com/kingjones30/superroc/releases/tag/amd-preview-1
- Documentación de Lemonade en Super Roc: https://github.com/kingjones30/superroc/blob/main/docs/LEMONADE.md
- Repositorio de ROCmFPX: https://github.com/charlie12345/ROCmFPX
