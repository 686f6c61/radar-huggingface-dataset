# AMAImedia/Amazon-Ergo-1.1T-DSpark-BF16

## Resumen

Amazon Ergo es un modelo de lenguaje de tipo mixture-of-experts (MoE) con 1,1 billones de parametros totales y 55.000 millones de parametros activos por token, desarrollado por Amazon (repositorio original `Amazon-FMR/Ergo-bf16`) y redistribuido en esta ficha por AMAImedia bajo el identificador `Amazon-Ergo-1.1T-DSpark-BF16`. Esta orientado a ingenieria de software y flujos de trabajo agenticos de larga duracion, con una ventana de contexto de 1 millon de tokens y pesos en BF16.

El modelo se presenta como una alternativa open-weights a modelos frontera propietarios para tareas de codigo y automatizacion de agentes, con resultados destacados en benchmarks internos de ingenieria (FMR-Bench AI SWE: 65,4% pass@1) y una velocidad de generacion superior a 400 tokens por segundo en Amazon Bedrock. La version redistribuida incorpora ademas un LoRA no censurado (`OpenUncensored/Ergo-Uncensored-LoRA`) fusionado sobre la base, lo que modifica el comportamiento de alineacion respecto al modelo original.

Es relevante ahora porque combina un contexto extremadamente largo (1M tokens), un regimen MoE eficiente en coste de inferencia (55B activos sobre 1,1T totales) y disponibilidad inmediata en motores de inferencia de referencia como vLLM y SGLang, ademas de Amazon Bedrock. No obstante, el repositorio pesa 2,2 TB, lo que lo situa fuera del alcance de hardware de consumo y lo reserva a despliegues en clúster.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE), transformer; detalles de capas y atencion no disponibles |
| Parametros totales | 1.105.550.933.760 (1,1 billones) |
| Parametros activos | 55.000 millones |
| Longitud de contexto | 1.000.000 tokens |
| Tipos de cuantizacion | BF16 en este repositorio; no se detallan otras cuantizaciones publicadas |
| Idiomas soportados | Ingles (`en`) |
| Licencia | amazon-ergo-open-weight-license (licencia de pesos abiertos de Amazon; consultar terminos) |
| Formato de pesos | safetensors (BF16) |
| Tamano del repositorio | 2.223,2 GB |
| Libreria | transformers |
| Modelo base | Amazon-FMR/Ergo-bf16; LoRA: OpenUncensored/Ergo-Uncensored-LoRA |
| Fecha de publicacion | 2026-12-01 (release del autor); repositorio creado 2026-12-02 |

## Arquitectura y entrenamiento

La informacion disponible confirma que Ergo es un modelo MoE con 1,1 billones de parametros totales y 55.000 millones activos, lo que implica un ratio de activacion de aproximadamente el 5% por token. La model card no detalla el numero de expertos, la estrategia de enrutamiento, el tipo de atencion ni la composicion del dataset de entrenamiento. Tampoco se especifica el volumen de tokens de preentrenamiento ni si se aplicaron fases de RLHF, DPO u otras tecnicas de alineacion posteriores; solo se indica que el modelo fue evaluado bajo el Frontier Model Safety Framework de Amazon.

La innovacion tecnica destacable es la combinacion de un contexto de 1M tokens con un regimen MoE de activacion dispersa, pensado para tareas agenticas de horizonte largo (ejecucion sostenida de comandos, edicion de repositorios y razonamiento multi-paso). La version redistribuida por AMAImedia anade un LoRA no censurado sobre la base, lo que altera el perfil de alineacion original. El soporte de inferencia esta documentado para SGLang y vLLM desde el primer dia, y en Amazon Bedrock se reportan mas de 400 tokens de salida por segundo, con un "turbo mode" que alcanza 2.200 tokens por segundo en vista previa limitada.

## Capacidades

- Generacion de texto conversacional y razonamiento multi-paso.
- Ingenieria de software: resolucion de tareas de codigo, parcheo de repositorios y trabajo en terminal (Terminal-Bench 4.0: 46,2%).
- Flujos agenticos de horizonte largo, con contexto de hasta 1M tokens para sostener estado de tareas prolongadas.
- Soporte de tool calling y function calling (segun los tags `conversational` y el enfoque agentico declarado; no se detalla el formato exacto).
- Capacidades de codigo y matematicas implicitamente cubiertas por los benchmarks de SWE reportados.
- Multilingue: limitado a ingles segun el campo `language` de la model card.
- Variante no censurada: el LoRA fusionado elimina parte de las restricciones de alineacion del modelo base.
- No se declaran capacidades de vision ni audio.

## Casos de uso

- Agentes de ingenieria de software autonomos: el modelo puede recibir un repositorio, ejecutar comandos en terminal y aplicar parches iterativos, apoyandose en su contexto de 1M tokens para mantener el estado de la tarea a lo largo de sesiones largas.
- Revision y refactorizacion de codigo en produccion: integrado en pipelines de CI/CD mediante tool calling para analizar diffs, proponer cambios y validar tests, con la ventaja de un coste de inferencia contenido al activar solo 55B parametros.
- Automatizacion de tareas de terminal y DevOps: Terminal-Bench 4.0 (46,2%) sugiere competencia en la ejecucion de secuencias de comandos y diagnostico de entornos, util para bots de operaciones.
- Analisis de bases de codigo extensas: la ventana de 1M tokens permite cargar modulos completos o documentacion tecnica extensa sin trocear, adecuado para asistentes de documentacion interna.
- Generacion de codigo asistida en IDE a alta velocidad: con mas de 400 tokens/s en Bedrock, es viable para autocompletado y generacion de parches en tiempo interactivo.
- Investigacion sobre alineacion y modelos no censurados: la variante con LoRA permite estudiar el efecto de la desalineacion sobre tareas de codigo y agenticas en un modelo de escala frontera.
- Procesamiento por lotes de tareas de ingenieria en clúster: desplegado con vLLM o SGLang en GPUs de datacenter para resolver lotes de issues o migraciones de codigo de forma desatendida.

## Benchmarks y rendimiento

Datos reportados en la model card (pass@1 donde se indica):

| Benchmark | Ergo | Kimi K3.1 Pro | GLM 5.3 | Mistral Large 4 | Muse Spark Open | Beam | Inkling 2 Small | Nemotron 3 Ultra |
|---|---|---|---|---|---|---|---|---|
| FMR-Bench AI SWE (interno) | 65,4 | 58,6 | 44,3 | 39,4 | 28,1 | 26,4 | 51,3 | 4,1 |
| FMR-Bench Ultra Long Horizon | 20,5 | 13,1 | 9,7 | no disponible | no disponible | no disponible | no disponible | no disponible |
| DeepSWE | 74,2 | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |
| FrontierSWE v2 | 31,5 | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |
| Terminal-Bench 4.0 | 46,2 | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

La informacion proporcionada solo incluye comparativas completas para FMR-Bench AI SWE y datos parciales de Ultra Long Horizon; el resto de celdas no estaban disponibles en el extracto. No se han publicado resultados de MMLU, HumanEval o GSM8K en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 2,2 TB solo para pesos, mas memoria para KV cache y activaciones; requiere un clúster multi-GPU.
- En cuantizacion de 8 bits, los pesos rondarian 1,1 TB; en 4 bits, unos 550 GB, aun fuera de cualquier GPU individual.
- GPU recomendadas: nodos con multiples H100 (80 GB), H200 o Blackwell; se necesitarian del orden de 28-30 H100 de 80 GB en BF16 solo para pesos, sin contar margen de contexto.
- No cabe en GPUs de consumo (RTX 4090, 3090, etc.) en ninguna cuantizacion practica.
- Opciones de despliegue: vLLM y SGLang (soporte documentado desde el lanzamiento), Amazon Bedrock como servicio gestionado, y transformers para carga directa.
- Latencia y throughput: mas de 400 tokens de salida por segundo en Bedrock; modo turbo a 2.200 tokens/s en vista previa limitada. No se dispone de cifras de throughput para despliegue propio.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | FMR-Bench AI SWE | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Amazon Ergo 1.1T | 1,1T | 55B | 1M | 65,4 | amazon-ergo-open-weight-license | Pesos abiertos + Bedrock |
| Kimi K3.1 Pro | no disponible | no disponible | no disponible | 58,6 | no disponible | no disponible |
| GLM 5.3 | no disponible | no disponible | no disponible | 44,3 | no disponible | no disponible |
| Mistral Large 4 | no disponible | no disponible | no disponible | 39,4 | no disponible | no disponible |
| Inkling 2 Small | no disponible | no disponible | no disponible | 51,3 | no disponible | no disponible |

Los datos de parametros, contexto y licencia de los modelos comparados no estaban disponibles en la informacion proporcionada; solo se dispone de sus puntuaciones en FMR-Bench AI SWE.

## Limitaciones y advertencias

- Solo soporta ingles; no se declaran capacidades multilingues.
- Riesgo de alucinacion inherente a modelos de gran escala, especialmente en tareas de codigo donde puede generar APIs o funciones inexistentes; requiere validacion con tests.
- La variante redistribuida incorpora un LoRA no censurado que elimina parte de las salvaguardas del modelo original; no es adecuada para despliegues orientados al publico sin filtros adicionales.
- La licencia `amazon-ergo-open-weight-license` impone terminos especificos; es necesario revisar el enlace de licencia antes de cualquier uso comercial.
- El repositorio pesa 2,2 TB y exige infraestructura de datacenter; no es viable en hardware de consumo.
- El contexto de 1M tokens incrementa significativamente los requisitos de memoria KV cache en despliegue propio.
- La model card incluye contenido promocional y enlaces de donacion del redistribuidor; la informacion tecnica sobre entrenamiento es escasa (sin datos de tokens, composicion del dataset ni detalles de alineacion).
- Varios benchmarks comparativos solo cubren FMR-Bench AI SWE; no hay datos publicos de MMLU, HumanEval o GSM8K en la informacion disponible.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/AMAImedia/Amazon-Ergo-1.1T-DSpark-BF16
- Modelo base original: https://huggingface.co/Amazon-FMR/Ergo-bf16
- Licencia: https://huggingface.co/Amazon-FMR/Ergo-bf16/blob/main/LICENSE.md
- LoRA no censurado: https://huggingface.co/OpenUncensored/Ergo-Uncensored-LoRA
- Model card en Amazon Bedrock: https://docs.aws.amazon.com/bedrock/latest/userguide/model-card-amazon-ergo-1-0.html
- Receta de SGLang: https://docs.sglang.io/cookbook/autoregressive/Amazon/Ergo
- Receta de vLLM: https://recipes.vllm.ai/Amazon-FMR/Ergo
- Web del redistribuidor: https://www.amaimedia.com
- X (Twitter): https://x.com/AMAImediacom
- LinkedIn: https://www.linkedin.com/in/ilia-bolotnikov
