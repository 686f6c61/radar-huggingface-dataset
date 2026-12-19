# Cold-ServeLabs/Qwen4-35B-A3B-Ungarbled-v2-GSQ-RCO-GGUF

## Resumen

Qwen4-35B-A3B-Ungarbled-v2-GSQ-RCO-GGUF es una distribucion cuantizada en formato GGUF de un modelo Mixture-of-Experts (MoE) de Qwen, concretamente la variante Qwen4-35B-A3B, publicada por Cold-Serve Labs. El modelo parte de los pesos base de Qwen y del trabajo de cuantizacion GSQ-RCO de ISTA-DASLab, y les aplica un merge de dos LoRA orientados a corregir "fugas" multilingues (mezcla de idiomas, especialmente caracteres CJK y Hangul en texto europeo y japones): Ungarbled-v1 (JP-DE-FR-PL) y German-Fix-LoRA de Max77788990.

El resultado es un modelo de 35.000 millones de parametros totales con aproximadamente 3.000 millones activos por token (MoE), orientado a generacion de texto multilingue en aleman, frances, japones, polaco, neerlandes, ingles y chino. Su relevancia actual radica en que demuestra que un merge de LoRA a bajo coste puede reducir de forma sustancial las fugas entre idiomas sin degradar el rendimiento en tareas de codigo o matematicas, y que la cuantizacion hibrida Q8_0 permite ejecutar el modelo con decodificacion especulativa MTP integrada y sin sobrecoste de LoRA en tiempo de ejecucion.

La ficha se centra en la variante GGUF de cuantizacion hibrida (Q2_K_XL, IQ3_XXS, IQ3_S), que reduce el tamano en 2,60 GiB respecto a la version inicial F16/F32 y reduce el ancho de banda de pesos activos por token entre 1,93 y 1,95 veces.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE) con hyper-connections, indexer y capa MTP de decodificacion especulativa |
| Parametros totales | 35B (20.480.458.752 parametros en metadatos del Hub) |
| Parametros activos | 3B (A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K_XL, IQ3_XXS, IQ3_S (hibrido Q8_0 con 201 tensores Q8_0 y 50 tensores F16); existen GGUFs standalone UD-Q4_K_XL, UD-Q6_K y Q8_0 en otro repo |
| Idiomas soportados | de, fr, ja, pl, nl, en, zh |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (con MTP integrado en blk.40) |

## Arquitectura y entrenamiento

La arquitectura es un transformer MoE derivado de Qwen4-35B-A3B. Segun la model card, el modelo conserva intactos 660 tensores de Shard-1 respecto al repositorio upstream de ISTA-DASLab, incluidos los 256 expertos enrutados GSQ-RCO por capa, el `token_embd` en BF16, las hyper-connections, el indexer, las proyecciones PLE y la cabeza MTP de decodificacion especulativa en `blk.40`. Solo se modifican 251 tensores adaptados por la union de las dos LoRA (311 modulos PEFT), que se fusionan mediante concatenacion de bloques de bajo rango en CPU con error de truncamiento de rango de 0,000000.

El proceso de cuantizacion hibrida reconstruye 201 tensores densos grandes y medianos (incluido `output.weight`) en Q8_0 estandar de GGML, aplicando redondeo estocastico insesgado con semilla determinista sobre los tensores que ya estaban en una rejilla simetrica int8 (Q8_0 / IQ4_XS), y mantiene 50 tensores pequenos en F16 nativo. Los pesos no adaptados se verifican por SHA-256 como identicos bit a bit a los del upstream. No se dispone de informacion sobre el numero de tokens de entrenamiento ni sobre la composicion del dataset de las LoRA, mas alla de que estan orientadas a reducir fugas multilingues en aleman, frances, japones y polaco.

## Capacidades

- Generacion de texto multilingue en aleman, frances, japones, polaco, neerlandes, ingles y chino.
- Razonamiento y modo "thinking" (Thinking-HIGH y Thinking-OFF), con etiquetas think en la generacion.
- Generacion de codigo: la model card reporta HumanEval 164/164 sin regresion significativa.
- Matematicas: GSM8K con n=100 y empate exacto en 94,0%.
- Seguimiento de instrucciones: IFEval evaluado con n=200 sin regresion estadisticamente significativa.
- Generacion creativa de HTML y Three.js sin regresion reportada.
- Decodificacion especulativa MTP integrada en el propio GGUF.
- Tool calling y function calling: no disponible (no se menciona en la informacion proporcionada).
- Soporte de agentes y razonamiento multi-paso: no disponible (no se menciona explicitamente).
- Capacidades de vision o audio: no disponibles.

## Casos de uso

- Atencion al cliente multilingue en Europa: el modelo cubre aleman, frances, neerlandes y polaco con fugas entre idiomas reducidas (9,1% en Thinking-HIGH y 15,2% en Thinking-OFF), lo que permite conversaciones multi-turno sin mezclar idiomas de forma espuria.
- Generacion de codigo en produccion: soporta HumanEval 164/164 y puede integrarse en pipelines de revision de codigo o generacion de tests donde se requiera un modelo MoE ligero en activos (3B) pero con capacidad de 35B totales.
- Razonamiento matematico asistido: GSM8K con 94,0% de exactitud en n=100 lo hace adecuado para tutores o asistentes de resolucion de problemas paso a paso.
- Localizacion de contenido para mercados japones y polaco: la reduccion de fugas CJK/Hangul (0/125 en cross-script) permite generar textos en japones y polaco sin contaminacion de caracteres de otros sistemas de escritura.
- Despliegue en hardware de consumo o estaciones de trabajo: las cuantizaciones Q2_K_XL, IQ3_XXS e IQ3_S permiten ejecutar un MoE de 35B en GPU con 24-48 GB de VRAM, con decodificacion especulativa MTP que alcanza 65,99 tok/s en CUDA.
- Generacion creativa de interfaces web: la model card reporta ausencia de regresion en renderizado de HTML y Three.js, util para prototipado rapido de componentes visuales.
- Evaluacion de investigacion sobre merges de LoRA: el repositorio documenta un metodo reproducible de concatenacion de bloques de bajo rango con error de truncamiento nulo, util como referencia para experimentos de fusion de adaptadores.

## Benchmarks y rendimiento

| Benchmark | Resultado | Notas |
|---|---|---|
| HumanEval | 164/164 | Sin regresion estadisticamente significativa frente al upstream |
| GSM8K | 94,0% (n=100) | Empate exacto con el upstream |
| IFEval | n=200 | Sin regresion estadisticamente significativa |
| Fugas multilingues Thinking-HIGH | 64,0% -> 9,1% | Reduccion tras el merge de LoRA |
| Fugas multilingues Thinking-OFF | 60,8% -> 15,2% | Reduccion tras el merge de LoRA |
| Fugas cross-script CJK/Hangul | 0/125 | En prompts polacos no vistos |
| Throughput CUDA con MTP | 65,99 tok/s | Frente a 64,21 tok/s del upstream +MTP |
| Aceptacion MTP | 0,617 | Frente a 0,554 del upstream |

No se han publicado resultados de MMLU, ARC, HellaSwag ni otros benchmarks estandar en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el repo ocupa 128,3 GB en total, pero cada cuantizacion individual (Q2_K_XL, IQ3_XXS, IQ3_S) es 2,60 GiB menor que la version F16/F32 inicial. Con 3B parametros activos, el peso activo por token se reduce entre 1,93 y 1,95 veces respecto a la version inicial.
- GPU recomendadas: CUDA (se reporta throughput de 65,99 tok/s en CUDA con MTP). No se especifican modelos concretos como A100, H100 o RTX 4090.
- Cabe en GPU de consumo: no disponible de forma explicita; la reduccion de ancho de banda de pesos activos sugiere viabilidad en GPUs con 24 GB o mas, pero no se confirma en la informacion proporcionada.
- Opciones de despliegue: llama.cpp (formato GGUF), Ollama, LM Studio y clientes compatibles con OpenAI. La model card menciona explicitamente LM Studio, Ollama y clientes OpenAI para el parametro `presence_penalty`. No se menciona vLLM para esta variante GGUF (si para la variante LoRA).
- Latencia y throughput: 65,99 tok/s en CUDA con MTP y aceptacion 0,617. No se reportan latencias por peticion ni throughput en otras plataformas.
- Nota de configuracion: la model card advierte que el preset por defecto de Qwen4 usa `presence_penalty=1.5`, lo que penaliza tokens gramaticales nativos y kanji; recomienda `presence_penalty=0.0`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Ungarbled-v2-GSQ-RCO-GGUF | 35B totales / 3B activos | no disponible | HumanEval 164/164, GSM8K 94,0%, fugas 9,1% Thinking-HIGH | Apache-2.0 | GGUF en Hugging Face |
| Qwen/Qwen4-35B-A3B (base) | 35B totales / 3B activos | no disponible | Referencia upstream; fugas 64,0% Thinking-HIGH | Apache-2.0 | Hugging Face |
| ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF | 35B totales / 3B activos | no disponible | Upstream de cuantizacion GSQ-RCO, 64,21 tok/s con MTP | Apache-2.0 | GGUF en Hugging Face |
| Cold-ServeLabs/Qwen4-35B-A3B-Ungarbled-v1-JP-DE-FR-PL-LoRA | LoRA sobre Qwen4-35B-A3B | no disponible | Base del merge v2 | Apache-2.0 | LoRA en Hugging Face |

No se dispone de comparativas con modelos de otros fabricantes (Llama, Mistral, DeepSeek) en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos especificos en la informacion disponible.
- Riesgo de alucinacion: no se reporta una evaluacion especifica de alucinacion; al ser un modelo de 35B con 3B activos, el riesgo depende de la tarea y del modo thinking.
- Limitaciones de contexto o idioma: la longitud de contexto no esta disponible. Los idiomas soportados son de, fr, ja, pl, nl, en y zh; no se garantiza cobertura de otros idiomas. La model card advierte que el preset por defecto de Qwen4 (`presence_penalty=1.5`) provoca fugas hacia ingles o chino simplificado, por lo que es obligatorio usar `presence_penalty=0.0`.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero se deben respetar las atribuciones a Qwen, ISTA-DASLab, Cold-Serve Labs y Max77788990.
- Caveats para produccion: el modelo es un merge de LoRA sobre cuantizaciones GSQ-RCO; los 660 tensores no adaptados se verifican como identicos bit a bit al upstream, pero los 251 tensores adaptados se reconstruyen en Q8_0 con redondeo estocastico, lo que introduce una fuente de variabilidad no determinista entre ejecuciones si no se fija la semilla. La decodificacion especulativa MTP requiere soporte en el runtime (llama.cpp con MTP); sin el, el rendimiento cae. No se recomienda usar el preset de sampling por defecto de Qwen4.

## Enlaces

- Hugging Face: https://huggingface.co/Cold-ServeLabs/Qwen4-35B-A3B-Ungarbled-v2-GSQ-RCO-GGUF
- Modelo base Qwen: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Upstream GSQ-RCO GGUF: https://huggingface.co/ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF
- LoRA v1: https://huggingface.co/Cold-ServeLabs/Qwen4-35B-A3B-Ungarbled-v1-JP-DE-FR-PL-LoRA
- German-Fix-LoRA: https://huggingface.co/Max77788990/Qwen4-35B-A3B-German-Fix-LoRA
- Variante GGUF standalone Q4-Q8: https://huggingface.co/Cold-ServeLabs/Qwen4-35B-A3B-Ungarbled-v2-JP-DE-FR-PL-GGUF
- Variante LoRA runtime: https://huggingface.co/Cold-ServeLabs/Qwen4-35B-A3B-Ungarbled-v2-JP-DE-FR-PL-LoRA
- Investigacion Cold-Serve Labs: https://coldservelabs.com/research
- Sitio de Cold-Serve Labs: https://coldservelabs.com
- GitHub: https://github.com/Cold-Serve-Labs
- X: https://x.com/Coldservelabs
- Ko-fi: https://ko-fi.com/coldservelabs
- Discusion sobre el informe de campo Strix Halo: https://huggingface.co/Cold-ServeLabs/Qwen4-35B-A3B-Ungarbled-v2-JP-DE-FR-PL-GSQ-RCO-GGUF/discussions/1
- Referencias arXiv citadas en tags: arxiv:2604.18556 y arxiv:2605.00649
