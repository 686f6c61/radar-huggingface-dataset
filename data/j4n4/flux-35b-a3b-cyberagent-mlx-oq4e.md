# j4n4/Flux-35B-A3B-CyberAgent-MLX-oQ4e

## Resumen

Flux-35B-A3B-CyberAgent-MLX-oQ4e es una distribucion cuantizada en formato MLX del modelo j4n4/Flux-35B-A3B-CyberAgent, un fine-tune de Qwen4-35B-A3B orientado a ciberseguridad y a la ejecucion autonoma de herramientas (tool calling). El modelo base parte de una arquitectura MoE con 56,82 mil millones de parametros totales y 3 mil millones activos por token, a los que se suman una tabla N-gram Engram de 20,5 mil millones de parametros, una torre de vision de 0,45 mil millones y una cabeza MTP (multi-token prediction) de 0,86 mil millones para decodificacion especulativa.

Esta variante concreta, publicada por el usuario j4n4, aplica la cuantizacion mixta `oQ4e` de oMLX v0.8.5, que combina asignacion de bits por sensibilidad de capa, una imatrix calculada sobre pesos reales en streaming, reajuste de escalas y sesgos por minimos cuadrados ponderados y refinamiento de codigos mediante Hessiano. El resultado es un checkpoint de 35,24 GB con una precision efectiva de 4,958 bits por peso (4,797 bpw en el backbone linguistico), pensado para ejecutarse en Apple Silicon con un consumo de RAM residente de aproximadamente 20,90 GiB cuando se activa la descarga de la tabla N-gram a SSD.

La relevancia de esta ficha radica en que permite ejecutar localmente en hardware de consumo Apple un modelo de casi 57 mil millones de parametros con capacidades multimodales (image-text-to-text) y de agente, algo inviable en BF16. El modelo esta liberado bajo licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (Qwen4-MoE) con tabla N-gram Engram (PLE), torre de vision y cabeza MTP para decodificacion especulativa |
| Parametros totales | 56.823.261.843 (56,82B) |
| Parametros activos | 3B en el backbone MoE (35,04B en backbone linguistico; 20,48B en tabla N-gram; 0,45B vision; 0,86B MTP) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | oQ4e (mixta: affine 4-bit g=64, N-gram affine 4-bit g=32, affine 8-bit g=64 y g=128, affine 6-bit g=64, BF16); precision efectiva 4,958 bpw |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), 7 shards, 3260 tensores |

## Arquitectura y entrenamiento

El modelo base es un fine-tune de Qwen4-35B-A3B, una arquitectura MoE con 35,04B de parametros en el backbone linguistico y 3B activos por token. Sobre esa base, Flux incorpora tres componentes adicionales: una tabla N-gram PLE/Engram de 20,48B de parametros que actua como memoria de n-gramas descargable a SSD, una torre de vision de 0,45B que habilita el pipeline image-text-to-text, y una cabeza Lightning MTP de 0,86B para decodificacion especulativa. El fine-tune esta especializado en ciberseguridad y en tool calling autonomo, con un modo dual (`off` / `high`) verificado en la model card.

El proceso de cuantizacion de esta variante se realizo con oMLX v0.8.5 en modo `oQ4e`, que asigna bits por sensibilidad de capa, calcula una imatrix de 1024x512 sobre pesos reales en streaming, reajusta escalas y sesgos mediante minimos cuadrados ponderados y refina los codigos con informacion de Hessiano. Se preservan en precision nativa la tabla N-gram, la torre de vision en BF16 y la cabeza MTP. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF/DPO.

## Capacidades

- Generacion de texto y razonamiento en el dominio de ciberseguridad, segun la especializacion declarada del fine-tune.
- Capacidades multimodales image-text-to-text gracias a la torre de vision de 0,45B.
- Tool calling / function calling verificado en la model card.
- Modo dual (`off` / `high`) verificado, presumiblemente para alternar entre razonamiento directo y extendido.
- Ejecucion como agente autonomo con llamadas a herramientas multi-paso.
- Decodificacion especulativa mediante la cabeza Lightning MTP.
- Capacidades multilingues: no disponible.
- No se documentan capacidades de audio.

## Casos de uso

- Analisis de seguridad asistido: el modelo puede procesar capturas de pantalla o diagramas de red (image-text-to-text) y razonar sobre ellos en el contexto de una auditoria, apoyandose en su especializacion en ciberseguridad.
- Automatizacion de triaje de alertas SOC: con tool calling verificado, puede invocar APIs de SIEM o EDR para enriquecer alertas y clasificarlas en un flujo multi-paso.
- Asistente de respuesta a incidentes en local: al ejecutarse en Apple Silicon con ~20,9 GiB de RAM residente, permite desplegar un agente sobre datos sensibles sin enviarlos a la nube.
- Generacion de scripts de pentesting: el modelo puede producir y encadenar comandos mediante llamadas a herramientas, adecuado para entornos de laboratorio controlados.
- Desarrollo de agentes de codigo en macOS: la integracion con oMLX y la decodificacion especulativa MTP permiten servir el modelo en localhost (puerto 8000) para asistentes de programacion que necesitan tool calling.
- Analisis de documentos tecnicos con imagenes: gracias a la torre de vision, puede extraer y razonar sobre diagramas, capturas de trazas o configuraciones embebidas en imagenes.
- Prototipado de investigacion en seguridad ofensiva/defensiva: la licencia Apache 2.0 y la disponibilidad de variantes oQ5e, oQ6e y oQ8e permiten ajustar el equilibrio precision/memoria segun el experimento.

## Benchmarks y rendimiento

La model card solo proporciona mediciones locales de inferencia en un M1 Max de 64 GB con descarga de N-gram a SSD. No se publican resultados en benchmarks academicos (MMLU, HumanEval, GSM8K, etc.).

| Metrica | Valor (M1 Max 64 GB, SSD N-gram Offload) |
|---|---|
| Prefill en caliente | 227,7 tok/s |
| Decodificacion | 46,6 tok/s |
| Memoria Metal pico | 20,86 GiB |
| Modo dual (`off` / `high`) | Verificado |
| Tool calling | Verificado |

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- RAM residente con descarga de N-gram a SSD: ~20,90 GiB (frente a 32,82 GiB del checkpoint completo).
- Almacenamiento: 35,24 GB de checkpoint en disco (necesario para el memory-mapping de la tabla N-gram).
- Hardware objetivo: Apple Silicon (formato MLX); probado en M1 Max de 64 GB.
- Cabe en GPUs de consumo Apple con al menos ~21 GiB de memoria unificada si se activa la descarga a SSD; sin ella, se requieren ~33 GiB.
- Opciones de despliegue: oMLX v0.8.5 o superior (`omlx serve ... --port 8000`); no se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI por tratarse de pesos MLX.
- Latencia y throughput estimados: 227,7 tok/s de prefill y 46,6 tok/s de decodificacion en M1 Max 64 GB; no hay mediciones en otros equipos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Flux-35B-A3B-CyberAgent-MLX-oQ4e | 56,82B totales / 3B activos | no disponible | 46,6 tok/s decodificacion en M1 Max 64 GB | Apache 2.0 | MLX, safetensors |
| Flux-35B-A3B-CyberAgent-MLX-oQ8e | 56,82B totales / 3B activos | no disponible | no disponible | Apache 2.0 | MLX |
| Flux-35B-A3B-CyberAgent-MLX-bf16 | 56,82B totales / 3B activos | no disponible | no disponible | Apache 2.0 | MLX |
| Flux-35B-A3B-CyberAgent (Transformers BF16 + MTP) | 56,82B totales / 3B activos | no disponible | no disponible | Apache 2.0 | Transformers |

Las alternativas comparables dentro del ecosistema son fundamentalmente las otras variantes de la misma familia publicadas por el autor, que difieren en precision de cuantizacion y tamano. No se dispone de datos para comparar con modelos de terceros de la misma categoria.

## Limitaciones y advertencias

- Es una cuantizacion 4-bit: la precision efectiva de 4,958 bpw implica perdida de calidad frente al BF16, especialmente en tareas sensibles a matices.
- El fine-tune esta especializado en ciberseguridad; su comportamiento fuera de ese dominio puede degradarse respecto al modelo base.
- Riesgo de alucinacion inherente a los modelos generativos, agravado en un contexto de seguridad donde una recomendacion erronea puede tener consecuencias graves.
- No se documentan sesgos conocidos ni la composicion del dataset de entrenamiento, lo que impide evaluar sesgos sistematicos.
- Idiomas soportados no disponibles; no se garantiza un rendimiento multilingue equilibrado.
- La licencia Apache 2.0 permite uso comercial, pero el usuario debe verificar las obligaciones de atribucion y las condiciones del modelo base Qwen4.
- Requiere oMLX y Apple Silicon; no es portable a CUDA ni a otros runtimes sin reconversion.
- La descarga de la tabla N-gram a SSD depende de la velocidad del NVMe; en discos lentos el throughput puede caer.
- El modelo tiene 0 descargas y 1 like en el momento de la ficha, por lo que carece de validacion comunitaria amplia.

## Enlaces

- Hugging Face: https://huggingface.co/j4n4/Flux-35B-A3B-CyberAgent-MLX-oQ4e
- Modelo base: https://huggingface.co/j4n4/Flux-35B-A3B-CyberAgent
- LoRA BF16: https://huggingface.co/j4n4/Flux-35B-A3B-CyberAgent-lora
- MLX BF16 (lossless): https://huggingface.co/j4n4/Flux-35B-A3B-CyberAgent-MLX-bf16
- MLX oQ8e + MTP: https://huggingface.co/j4n4/Flux-35B-A3B-CyberAgent-MLX-oQ8e
- MLX oQ6e + MTP: https://huggingface.co/j4n4/Flux-35B-A3B-CyberAgent-MLX-oQ6e
- MLX oQ5e + MTP: https://huggingface.co/j4n4/Flux-35B-A3B-CyberAgent-MLX-oQ5e
- MLX oQ4e + MTP: https://huggingface.co/j4n4/Flux-35B-A3B-CyberAgent-MLX-oQ4e
