# mondk/Qwen4-35B-A3B-Uncensored-GGUF

## Resumen

Qwen4-35B-A3B-Uncensored-GGUF es una cuantizacion GGUF de un checkpoint derivado de Qwen/Qwen4-35B-A3B, el modelo MoE multimodal de Alibaba Qwen. El autor de la ficha (mondk) redistribuye la cuantizacion publicada por synthetic0x, que a su vez aplica una abliteracion quirurgica en tres pasadas (biprojection) sobre el modelo base para eliminar los rechazos, usando una reimplementacion de Heretic adaptada a la arquitectura `qwen4_moe` con optimizacion multiobjetivo de Pareto (minimizar rechazos y divergencia KL a la vez).

El modelo base es un transformer disperso (MoE) con capacidades de vision y lenguaje (pipeline image-text-to-text), etiquetas think para razonamiento explicito y decodificacion especulativa MTP. Los pesos safetensors del repositorio suman 55.518.065.792 parametros reales, aunque el nombre comercial lo denomine 35B-A3B. El repositorio GGUF ocupa 165,5 GB e incluye cuantizaciones desde Q8_0 hasta IQ1_M, el proyector de vision en BF16 y un modulo MTP opcional.

La relevancia de esta ficha es doble: por un lado documenta el estado de las cuantizaciones de baja precision (1-4 bits) sobre un MoE grande con atencion hibrida y SSM, y por otro advierte de que se trata de un modelo abliterado sin censura, con implicaciones legales y de seguridad que conviene evaluar antes de usarlo en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE hibrido con componentes SSM (tensores `ssm_alpha`, `ssm_beta`), atencion con tensores `hc_*` y tabla de embeddings por capa `per_layer_token_embd` de 20,5B; incluye capa MTP para decodificacion especulativa |
| Parametros totales | 55.518.065.792 (safetensors); nombre comercial 35B-A3B |
| Parametros activos | no disponible (el nombre sugiere ~3B activos, sin confirmar en la informacion proporcionada) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M, IQ4_XS, IQ3_M, IQ2_M, IQ1_M (imatrix calibrada); tensores sensibles en BF16; experto compartido en Q4_K para IQ3_M e inferiores |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (con `mmproj-BF16` para vision y modulos `mtp` Q8_0/Q4_K_M opcionales) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer con mezcla de expertos que incorpora componentes de espacio de estados (SSM) junto a la atencion clasica, ademas de una tabla de embeddings n-gram por capa (`per_layer_token_embd`) de 20,5B parametros que se mantiene en disco bajo `--lazy-mode auto` de llama.cpp. Incluye un proyector de vision (`mmproj`) para entrada image-text-to-text y una capa MTP (multi-token prediction) que permite decodificacion especulativa con `--spec-type draft-mtp`.

Sobre ese base, el autor original (synthetic0x) aplico una abliteracion biproyectada en tres pasadas mediante una implementacion propia de Heretic para `qwen4_moe`, con optimizacion multiobjetivo de Pareto. Segun la model card, el resultado baja los rechazos del 31,2% al 0,0% en modo think (0/32) y del 100,0% al 4,7% en modo no-think (3/64), con una divergencia KL a nivel de token de 0,1492 frente al modelo stock. La cuantizacion GGUF se calibro con una imatrix propia (64 x 512 fragmentos) calculada sobre el checkpoint BF16 abliterado, manteniendo en BF16 los tensores sensibles (`hc_*`, `ssm_beta`, `ssm_alpha`, `ple_conv1d`), lo que segun el autor reduce la KL de cuantizacion un 25-29% con menos del 1% de sobrecoste de tamano. No se detallan en la informacion disponible los datos de preentrenamiento, el numero de tokens ni las fases de RLHF/DPO del modelo base.

## Capacidades

- Generacion de texto y razonamiento con modo think explicito (etiquetas think) y modo no-think.
- Procesamiento de imagen y texto (pipeline image-text-to-text) mediante el proyector `mmproj-BF16` de 0,90 GB, intacto respecto al original.
- Generacion de codigo y matematicas: capacidad heredada del base, sin benchmarks publicados en esta ficha.
- Decodificacion especulativa con MTP (`--spec-type draft-mtp --spec-draft-n-max 3`) para acelerar la generacion.
- Conversacion multi-turno (tag `conversational`) y compatibilidad con endpoints (`endpoints_compatible`).
- Ausencia de rechazos en la practica: 0,0% en modo think y 4,7% en modo no-think segun la model card.
- Soporte de tool calling y agentes: no confirmado en la informacion proporcionada.
- Capacidades multilingues: no disponibles.

## Casos de uso

- Investigacion sobre alineacion y abliteracion: comparar el comportamiento del checkpoint abliterado con el stock usando la metrica de rechazos y la KL reportada (0,1492), en entornos de laboratorio controlados.
- Despliegue en estaciones de trabajo con 24 GB de VRAM: la variante Q4_K_M (36,01 GB en disco, ~21,9 GB residentes con `--lazy-mode auto`) cabe en una RTX 4090 o A6000 y permite servir el modelo con llama.cpp sin infraestructura de centro de datos.
- Prototipado multimodal local: el `mmproj-BF16` intacto permite tareas image-text-to-text en equipos de gama alta sin depender de APIs externas.
- Evaluacion de cuantizaciones de baja precision en MoE: las variantes IQ2_M (24,06 GB, ~11,8 GB residentes) e IQ1_M (20,67 GB, ~9,5 GB residentes) sirven para medir la degradacion de un MoE grande en hardware de 12-16 GB.
- Generacion de contenido sin filtros editoriales: redaccion creativa, guiones o ficcion donde los rechazos del modelo base resultan un obstaculo, asumiendo la responsabilidad legal del contenido generado.
- Aceleracion de inferencia con MTP: pipelines de generacion por lotes que se beneficien de la decodificacion especulativa con el modulo `mtp` Q4_K_M (1,27 GB) o Q8_0 (2,00 GB).
- Experimentacion con contextos largos y SSM: estudiar el comportamiento de la atencion hibrida y los tensores `ssm_*` en tareas de contexto extendido, aunque la longitud exacta de contexto no este documentada.

## Benchmarks y rendimiento

La model card solo publica metricas de abliteracion y de cuantizacion, no benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.):

| Metrica | Stock | Abliterado (BF16) |
|---|---|---|
| Rechazos en modo think | 31,2% | 0,0% (0/32) |
| Rechazos en modo no-think | 100,0% | 4,7% (3/64) |
| Divergencia KL a nivel de token vs stock | — | 0,1492 |

No se han publicado resultados de benchmarks de tareas en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM residente segun cuantizacion (con `--lazy-mode auto`): Q8_0 ~37,6 GB; Q6_K ~29,2 GB; Q5_K_M ~25,0 GB; Q4_K_M ~21,9 GB; IQ4_XS ~19,5 GB; IQ3_M ~15,5 GB; IQ2_M ~11,8 GB; IQ1_M ~9,5 GB.
- Tamano en disco: de 59,40 GB (Q8_0) a 20,67 GB (IQ1_M); anadir 0,90 GB del `mmproj-BF16` si se usa vision.
- GPU recomendadas: A100/H100 para Q8_0 y Q6_K; RTX 4090, RTX 3090 o A6000 (24 GB) para Q4_K_M e IQ4_XS; RTX 4080/4070 Ti o equivalentes de 16 GB para IQ3_M e IQ2_M; GPUs de 8-12 GB solo con IQ1_M.
- Cabe en GPU de consumo: si, desde IQ1_M (8-12 GB VRAM) hasta Q4_K_M (24 GB VRAM); Q5_K_M requiere 24 GB+ o reparto CPU/GPU.
- Opciones de despliegue: llama.cpp (`llama-server -hf synthetic0x/Qwen4-35B-A3B-Heretic-GGUF:Q4_K_M`), Ollama (importando el GGUF), y cualquier runtime compatible con GGUF; vLLM y TGI no estan confirmados para este formato en la informacion disponible.
- Latencia y throughput: no disponibles; el uso de MTP con `--spec-draft-n-max 3` esta indicado como opcion de aceleracion sin cifras concretas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Uncensored-GGUF (este) | 55,5B reales | no disponible | Apache 2.0 | GGUF cuantizado | Abliterado, vision, MTP, imatrix propia |
| Qwen/Qwen4-35B-A3B (base) | 55,5B reales | no disponible | Apache 2.0 | safetensors | Con rechazos (31,2% think / 100% no-think) |
| synthetic0x/Qwen4-35B-A3B-Heretic | 55,5B reales | no disponible | Apache 2.0 | BF16 | Checkpoint abliterado sin cuantizar, origen de esta ficha |
| Otros MoE abliterados de tamano similar | no disponible | no disponible | no disponible | no disponible | No hay datos en la informacion proporcionada |

## Limitaciones y advertencias

- Modelo sin censura: la abliteracion elimina los rechazos, por lo que puede generar contenido ilegal, danino o sexualmente explicito; el uso en produccion exige filtros externos y revision legal.
- La licencia Apache 2.0 del base no exime del cumplimiento de normativa local (por ejemplo, reglamento europeo de IA) ni de las condiciones de uso de Alibaba para el modelo original.
- Riesgo de alucinacion: no se han publicado evaluaciones de fidelidad; la KL de 0,1492 frente al stock indica cambios medibles en la distribucion de salida.
- Idiomas y contexto no documentados: no hay informacion sobre cobertura multilingue ni longitud de ventana, lo que complica dimensionar despliegues.
- El checkpoint abliterado puede degradar capacidades de razonamiento o seguridad en dominios sensibles; no hay benchmarks que lo confirmen o descarten.
- El repositorio tiene 0 descargas y 0 likes en el momento de la ficha, sin validacion de la comunidad.
- El uso de `--lazy-mode auto` mantiene la tabla `per_layer_token_embd` en disco: el rendimiento depende fuertemente del almacenamiento (SSD recomendado).
- La cuantizacion IQ1_M (1 bit) puede degradar la coherencia de forma significativa; solo recomendable para pruebas.

## Enlaces

- Hugging Face (esta ficha): https://huggingface.co/mondk/Qwen4-35B-A3B-Uncensored-GGUF
- Checkpoint abliterado de origen: https://huggingface.co/synthetic0x/Qwen4-35B-A3B-Heretic
- Cuantizaciones GGUF de origen: https://huggingface.co/synthetic0x/Qwen4-35B-A3B-Heretic-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Heretic (repositorio original, archivado): https://github.com/p-e-w/heretic
