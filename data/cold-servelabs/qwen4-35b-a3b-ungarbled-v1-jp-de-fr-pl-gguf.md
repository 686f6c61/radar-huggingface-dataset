# Cold-ServeLabs/Qwen4-35B-A3B-Ungarbled-v1-JP-DE-FR-PL-GGUF

## Resumen

Qwen4-35B-A3B-Ungarbled-v1-JP-DE-FR-PL-GGUF es una familia de cuantizaciones GGUF (Q4–Q8) publicada por Cold-Serve Labs, un laboratorio independiente de pesos abiertos. Se trata de un ajuste fino de solo pesos sobre Qwen/Qwen4-35B-A3B (arquitectura MoE con cabeza MTP), orientado a corregir las fugas multilingues de script cruzado (chino/coreano) y de mismo script (ingles) que el modelo base produce al generar en aleman, frances y japones. El ajuste se fusiona directamente en los tensores del modelo base, de modo que no requiere cargar un adaptador LoRA en tiempo de ejecucion ni aplicar enmascaramiento de tokens en runtime.

El modelo base es un MoE de Qwen con 56.376.690.560 parametros totales segun los safetensors publicados (la nomenclatura "35B-A3B" sugiere aproximadamente 35 mil millones de parametros con unos 3 mil millones activos por token, aunque esta cifra no se confirma de forma explicita en la informacion disponible). El repositorio GGUF ocupa 134,9 GB e incluye tanto los pesos cuantizados como una tabla n-gram PLE de 20,5B en un segundo shard mapeado por CPU. La licencia es Apache-2.0.

La relevancia actual del modelo radica en que aborda un problema practico muy concreto de produccion: la contaminacion linguistica en modelos multilingues de gran tamano. Cold-Serve Labs documenta que el preset oficial de Qwen4 con presence_penalty=1.5 dispara la tasa de fuga en aleman del 25% al 70% y multiplica por 13,8 la densidad de fuga en japones, por lo que recomienda firmemente presence_penalty=0.0. Esta version v1 ha sido declarada obsoleta por una v2 que reduce las fugas del 64,0% al 9,1%, pero los archivos v1 se conservan por reproducibilidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con cabeza MTP (multi-token prediction) y tabla PLE n-gram en shard separado |
| Parametros totales | 56.376.690.560 (safetensors); nomenclatura comercial "35B-A3B" |
| Parametros activos | no disponible (la nomenclatura sugiere ~3B activos, sin confirmacion explicita) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | UD-Q4_K_XL, UD-Q6_K, Q8_0 (en este repo); Q2_K_XL, IQ3_XXS, IQ3_S en el repo GSQ-RCO |
| Idiomas soportados | de, fr, ja, pl, nl, en, zh |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (shards 00001 y 00002 + mmproj BF16 opcional) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura transformer con mezcla de expertos (MoE), router gates por bloque y una cabeza MTP (multi-token prediction) en el bloque 40 para decodificacion especulativa. Cold-Serve Labs describe ademas una tabla PLE (probablemente "piece-level embedding" o n-gram lookup) de 20,5B parametros almacenada en un segundo shard que se mapea por CPU, lo que reduce la presion sobre VRAM a costa de memoria del sistema. El ajuste Ungarbled v1 es un entrenamiento de solo pesos (weight-only) sobre 251 modulos PEFT, de los cuales 250 son proyecciones no-expertas del cuerpo y 1 es output.weight (lm_head).

La fusion se realiza con precision F16 en el cuerpo y F32 en lm_head para preservar el delta relativo de 7,2e-4 con rho = 1.000000, sin perdida por redondeo. Los 690 tensores no modificados del shard 1 (expertos enrutados del MoE, gates del router, token_embd y la cabeza MTP del bloque 40) y el shard 2 completo se verifican como bit-identicos al upstream mediante SHA-256. El ajuste se entrena especificamente para aleman, frances y japones, con ganancias zero-shot reportadas en polaco y neerlandes no vistos durante el entrenamiento. No se dispone de informacion sobre el volumen de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO.

## Capacidades

- Generacion de texto conversacional multilingue en aleman, frances, japones, polaco, neerlandes, ingles y chino.
- Correccion de fugas de script cruzado (caracteres chinos o hangul insertados en texto latino o japones) y de fugas de mismo script (palabras en ingles dentro de texto aleman o frances).
- Generacion de texto limpia en idiomas europeos y japones sin enmascaramiento de tokens en runtime.
- Capacidad de vision a traves del proyector mmproj opcional en BF16 (0,84 GiB), heredada del modelo base.
- Cabeza MTP para decodificacion especulativa, lo que puede acelerar la generacion en llama.cpp.
- Soporte de tool calling y function calling: no confirmado en la informacion disponible.
- Soporte de agentes y razonamiento multi-paso: no confirmado en la informacion disponible.
- Modo thinking: la model card menciona "Thinking-HIGH" como configuracion evaluada, pero no se detalla su funcionamiento.

## Casos de uso

- Atencion al cliente en aleman y frances: el ajuste elimina las fugas de palabras en ingles y caracteres chinos que el modelo base introduce en respuestas largas, lo que reduce el coste de revision editorial en produccion. Requiere fijar presence_penalty=0.0 en el cliente OpenAI o en LM Studio.
- Localizacion de documentacion tecnica al japones: el modelo mantiene coherencia de script en respuestas extensas, adecuado para traduccion de manuales con revision humana posterior. La tabla PLE en CPU permite ejecutarlo en equipos con VRAM limitada.
- Generacion de contenido de marketing en polaco y neerlandes: aunque estos idiomas no se usaron en el entrenamiento, la model card reporta ganancias zero-shot, lo que lo hace util para prospeccion de mercados de Europa del Este y Benelux.
- Despliegue en estaciones de trabajo con GPU de consumo: la cuantizacion UD-Q4_K_XL ocupa 36,48 GiB en total (25,75 GiB en shard 1 + 10,73 GiB en shard 2 mapeado por CPU), lo que permite ejecutarlo en GPUs de 24 GB combinando VRAM y RAM del sistema.
- Integracion en pipelines de llama.cpp o Ollama: al ser un drop-in sin flag --lora, se puede sustituir el GGUF base por este en un servidor llama-server existente sin cambios de codigo, solo ajustando el sampling.
- Procesamiento de imagenes con descripcion multilingue: el proyector mmproj BF16 opcional permite tareas de vision-lenguaje con salida en aleman o japones limpia, util para catalogacion de productos o accesibilidad.
- Investigacion sobre contaminacion linguistica: los checksums SHA-256 y la preservacion de los tensores no modificados permiten reproducir experimentos de ablation sobre fugas de idioma con trazabilidad completa.

## Benchmarks y rendimiento

La model card no publica resultados de benchmarks estandar (MMLU, HumanEval, GSM8K). Si reporta metricas internas de fuga linguistica sobre el conjunto Stress20 en modo Think-OFF con n=20 por idioma:

| Metrica | presence_penalty=0.0 | presence_penalty=1.5 |
|---|---|---|
| Tasa de fuga en aleman | 25% | 70% (2,85x densidad) |
| Densidad de fuga en japones (palabras/1k) | 0,56 | 7,77 (13,8x) |

La version v2 del ajuste, ya publicada, reduce las fugas multilingues en Thinking-HIGH del 64,0% al 9,1% verificado (15,2% sin filtrar) con 0,0% de fugas de script cruzado chino/coreano. No se han publicado resultados de benchmarks de capacidad general en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: UD-Q4_K_XL requiere unos 25,75 GiB en GPU para el shard 1, mas 10,73 GiB de shard 2 mapeado en RAM del sistema. UD-Q6_K sube a 29,80 GiB + 20,27 GiB, y Q8_0 a 38,23 GiB + 20,27 GiB.
- Para GPUs de 16–24 GB existe el repo hermano GSQ-RCO con Q2_K_XL (16,74 GiB), IQ3_XXS (17,70 GiB, 99,6% de recuperacion del base) e IQ3_S (18,64 GiB).
- GPU recomendadas: A100 40/80 GB o H100 para Q8_0 completo en VRAM; RTX 4090 (24 GB) para UD-Q4_K_XL con descarga del shard PLE a RAM; RTX 3090 o 4080 para las cuantizaciones IQ3 del repo GSQ-RCO.
- Cabe en GPU de consumo: si, en RTX 4090 con UD-Q4_K_XL usando mmap del shard 2 en RAM, o en GPUs de 16–24 GB con las cuantizaciones IQ3.
- Opciones de despliegue: llama.cpp (build b12973 o superior, con backends Vulkan, CUDA, ROCm y Metal), LM Studio y Ollama. Compatible con endpoints OpenAI. No se menciona soporte de vLLM ni TGI para este formato.
- Latencia y throughput: no disponibles. La cabeza MTP puede habilitar decodificacion especulativa, pero no se aportan cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas foco | Licencia | Formato |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Ungarbled v1 (este) | 56,4B totales | no disponible | de, fr, ja, pl, nl | Apache-2.0 | GGUF Q4–Q8 |
| Qwen/Qwen4-35B-A3B (base) | 56,4B totales | no disponible | multilingue general | Apache-2.0 | safetensors, GGUF |
| Qwen4-35B-A3B-Ungarbled v2 | no disponible | no disponible | de, fr, ja, pl | Apache-2.0 | LoRA, GGUF, GSQ-RCO |
| Qwen4-35B-A3B-German-Fix-LoRA | no disponible | no disponible | de | no disponible | LoRA |

La comparativa se limita al ecosistema Qwen4 porque no se dispone de datos de modelos de otros fabricantes con correccion de fugas multilingues equivalente. La v2 es el sucesor directo y la opcion recomendada para nuevos usuarios; la German-Fix-LoRA es un adaptador complementario que la v2 incorpora.

## Limitaciones y advertencias

- El modelo esta marcado como obsoleto por su propio autor: la v2 reduce las fugas del 64,0% al 9,1%, por lo que la v1 solo deberia usarse por reproducibilidad o para comparativas.
- El sampling con presence_penalty=1.5, preset oficial de Qwen4, degrada gravemente la limpieza linguistica (fuga en aleman del 25% al 70%). Es obligatorio usar presence_penalty=0.0.
- El ajuste cubre solo aleman, frances y japones de forma explicita; polaco y neerlandes son ganancias zero-shot no garantizadas.
- No hay datos publicados sobre sesgos, tasa de alucinacion ni rendimiento en tareas de razonamiento, codigo o matematicas.
- La longitud de contexto no se especifica en la informacion disponible, lo que impide planificar cargas de contexto largo.
- El shard PLE de 20,5B debe residir en RAM del sistema, lo que exige al menos 11–21 GiB de memoria libre segun la cuantizacion.
- Aunque la licencia es Apache-2.0, conviene verificar las condiciones del modelo base Qwen4-35B-A3B antes de uso comercial.
- El soporte de tool calling y agentes no esta confirmado, por lo que no deberia asumirse en disenos de produccion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Cold-ServeLabs/Qwen4-35B-A3B-Ungarbled-v1-JP-DE-FR-PL-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- GGUF upstream de unsloth: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- Version v2 GGUF: https://huggingface.co/Cold-ServeLabs/Qwen4-35B-A3B-Ungarbled-v2-JP-DE-FR-PL-GGUF
- Version v2 GSQ-RCO: https://huggingface.co/Cold-ServeLabs/Qwen4-35B-A3B-Ungarbled-v2-JP-DE-FR-PL-GSQ-RCO-GGUF
- Version v2 LoRA: https://huggingface.co/Cold-ServeLabs/Qwen4-35B-A3B-Ungarbled-v2-JP-DE-FR-PL-LoRA
- Version v1 GSQ-RCO (baja VRAM): https://huggingface.co/Cold-ServeLabs/Qwen4-35B-A3B-Ungarbled-v1-JP-DE-FR-PL-GSQ-RCO-GGUF
- Version v1 LoRA: https://huggingface.co/Cold-ServeLabs/Qwen4-35B-A3B-Ungarbled-v1-JP-DE-FR-PL-LoRA
- German-Fix-LoRA complementario: https://huggingface.co/Max77788990/Qwen4-35B-A3B-German-Fix-LoRA
- Web del autor: https://coldservelabs.com
- Investigacion del autor: https://coldservelabs.com/research
- GitHub: https://github.com/Cold-Serve-Labs
- X (Twitter): https://x.com/Coldservelabs
- Ko-fi: https://ko-fi.com/coldservelabs
