# Cold-ServeLabs/Qwen4-35B-A3B-Ungarbled-v2-JP-DE-FR-PL-GSQ-RCO-GGUF

## Resumen

Qwen4-35B-A3B-Ungarbled-v2-JP-DE-FR-PL-GSQ-RCO-GGUF es una distribucion GGUF cuantizada del modelo MoE Qwen4-35B-A3B de Qwen, publicada por Cold-ServeLabs. El objetivo del proyecto es corregir las fugas multilingues del modelo base (mezcla de caracteres chinos, hangul o ingles en respuestas en aleman, frances, japones y polaco) mediante la fusion de dos LoRA: Ungarbled-v1 (propia) y German-Fix-LoRA (de Max77788990), aplicadas sobre los pesos GSQ-RCO de ISTA-DASLab con cuantizacion hibrida Q8_0.

El modelo conserva la arquitectura MoE del original (35B parametros totales, 3B activos, capa MTP de decodificacion especulativa) y se publica bajo licencia Apache-2.0. Su relevancia radica en que reduce las fugas multilingues de un 64,0% a un 9,1% en modo Thinking-HIGH y de un 60,8% a un 15,2% en modo Thinking-OFF, sin regresiones estadisticamente significativas en HumanEval, GSM8K, IFEval ni generacion creativa HTML/Three.js.

La ficha se centra en la variante GGUF GSQ-RCO con cuantizaciones Q2_K_XL, IQ3_XXS e IQ3_S, orientada a despliegue local con llama.cpp y aprovechamiento de decodificacion especulativa MTP integrada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Mixture of Experts) tipo transformer con capa MTP de decodificacion especulativa |
| Parametros totales | 20.480.458.752 (~20,5B segun metadatos del Hub; 35B nominales segun nombre del modelo) |
| Parametros activos | ~3B (segun sufijo A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K_XL, IQ3_XXS, IQ3_S (hibrido Q8_0 con 201 tensores GGML Q8_0 y 50 tensores F16); existen tambien UD-Q4_K_XL, UD-Q6_K y Q8_0 en el repo hermano |
| Idiomas soportados | de, fr, ja, pl, nl, en, zh |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer MoE con 35B parametros totales y aproximadamente 3B activos por token. Incluye una capa MTP (Multi-Token Prediction) embebida en el bloque `blk.40` para decodificacion especulativa, lo que permite acelerar la generacion en CUDA sin un modelo draft separado. El checkpoint de ISTA-DASLab emplea un esquema de cuantizacion GSQ-RCO con 256 expertos enrutados por capa, token embeddings en BF16, hiper-conexiones, indexer y proyecciones PLE.

Sobre esa base, Cold-ServeLabs fusiona dos LoRA en CPU mediante concatenacion de bloques de bajo rango exacta (error de truncamiento 0,000000): Ungarbled-v1 (1.0x) y German-Fix-LoRA de Max77788990 (1.0x). Solo se adaptan 251 tensores (311 modulos PEFT); los 660 tensores restantes del Shard-1, incluidos los 256 expertos GSQ-RCO por capa, el embedding BF16 y la capa MTP, permanecen bit-identicos por SHA-256 respecto al original. La reconstruccion hibrida Q8_0 de diciembre de 2026 reduce cada cuantizacion en 2,60 GiB y recorta el ancho de banda de pesos activos por token en 1,93-1,95x.

## Capacidades

- Generacion de texto multilingue en aleman, frances, japones, polaco, neerlandes, ingles y chino.
- Modo de razonamiento Thinking-HIGH y modo Thinking-OFF, con etiquetas think.
- Decodificacion especulativa integrada via capa MTP, con tasa de aceptacion reportada de 0,617 frente a 0,554 del upstream.
- Generacion de codigo (evaluado en HumanEval con 164/164) y matematicas (GSM8K con 94,0% exacto en n=100).
- Seguimiento de instrucciones (evaluado en IFEval, n=200).
- Generacion creativa HTML y Three.js.
- Capacidad de razonamiento multi-paso implicita en el modo Thinking.
- Soporte de tool calling: no disponible en la informacion proporcionada.
- Capacidades de vision o audio: no disponibles.

## Casos de uso

- Atencion al cliente multilingue en Europa y Japon: el modelo maneja conversaciones en aleman, frances, neerlandes, polaco y japones con fugas reducidas al 9,1% en Thinking-HIGH, lo que evita respuestas con caracteres chinos o hangul espurios en produccion.
- Generacion de codigo en pipelines CI/CD: HumanEval sin regresiones (164/164) y MTP integrada permiten usarlo como asistente de codigo local con throughput de ~66 tok/s en CUDA.
- Razonamiento matematico asistido: GSM8K con 94,0% exacto (n=100) lo hace apto para tutoria o resolucion de problemas paso a paso en modo Thinking.
- Agentes conversacionales con contexto largo: el modo Thinking-HIGH y la decodificacion especulativa MTP permiten cadenas de razonamiento extensas con menor latencia que el upstream.
- Generacion de contenido web creativo: evaluado en HTML y Three.js sin regresiones, util para prototipado rapido de interfaces.
- Despliegue en hardware de consumo o estaciones Strix Halo: las cuantizaciones IQ3_XXS e IQ3_S con layout Q8_0 hibrido reducen el ancho de banda y el tamano en 2,60 GiB, facilitando inferencia local en equipos con memoria unificada.
- Evaluacion de seguimiento de instrucciones en entornos multilingues: IFEval (n=200) sin regresiones permite usarlo en tareas de formateo estricto en varios idiomas.

## Benchmarks y rendimiento

| Benchmark | Resultado | Notas |
|---|---|---|
| HumanEval | 164/164 | Sin regresion estadisticamente significativa frente al upstream |
| GSM8K | 94,0% exacto (n=100) | Empate exacto con el upstream |
| IFEval | n=200, sin regresion significativa | Resultado cualitativo, sin cifra exacta |
| Fugas multilingues Thinking-HIGH | 9,1% (antes 64,0%) | 0,0% de fugas cross-script CJK/Hangul |
| Fugas multilingues Thinking-OFF | 15,2% (antes 60,8%) | 0/125 fugas cross-script |
| Throughput CUDA con MTP | 65,99 tok/s vs 64,21 tok/s upstream | Aceptacion MTP 0,617 vs 0,554 |
| Fugas en polaco unseen | 0/20 fugas CJK cross-script | 12/20 -> 1/20 total flagged |

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; el repo ocupa 128,3 GB en total al contener multiples cuantizaciones. Las variantes IQ3_XXS e IQ3_S con layout Q8_0 hibrido son las mas ligeras, 2,60 GiB menores que la release F16/F32 inicial.
- GPU recomendadas: no se especifican en la informacion proporcionada. El modelo se ha probado en CUDA (throughput de 65,99 tok/s con MTP) y hay un informe de campo en Strix Halo (AMD) que motivo la reconstruccion Q8_0 hibrida.
- Cabe en GPU de consumo: no disponible de forma explicita; el proyecto apunta a despliegue local con cuantizaciones de bajo bit (Q2_K_XL, IQ3_XXS, IQ3_S).
- Opciones de despliegue: llama.cpp (formato GGUF nativo), LM Studio, Ollama (mencionados en la model card para la configuracion de presence_penalty), y vLLM para la variante LoRA runtime.
- Latencia y throughput: 65,99 tok/s en CUDA con MTP y cuantizacion Q8_0 hibrida; aceptacion MTP de 0,617.
- Requisito critico de muestreo: fijar `presence_penalty=0.0` (el preset por defecto de Qwen4 usa 1,5 y penaliza tokens gramaticales nativos, empujando la probabilidad hacia ingles o chino simplificado).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Ungarbled-v2-GSQ-RCO-GGUF (este) | ~20,5B totales / ~3B activos | no disponible | Apache-2.0 | GGUF GSQ-RCO con MTP | Fugas multilingues 9,1% Thinking-HIGH |
| ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF | ~20,5B totales / ~3B activos | no disponible | Apache-2.0 | GGUF GSQ-RCO | Upstream sin correccion de fugas (64,0% Thinking-HIGH) |
| Cold-ServeLabs/Qwen4-35B-A3B-Ungarbled-v1-JP-DE-FR-PL-LoRA | ~20,5B totales / ~3B activos | no disponible | Apache-2.0 | LoRA PEFT | Version previa sin German-Fix, requiere `--lora` en runtime |
| Cold-ServeLabs/Qwen4-35B-A3B-Ungarbled-v2-JP-DE-FR-PL-GGUF | ~20,5B totales / ~3B activos | no disponible | Apache-2.0 | GGUF UD-Q4_K_XL / UD-Q6_K / Q8_0 | Misma correccion, cuantizaciones estandar sin GSQ-RCO |

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Riesgo de alucinacion: no se reportan evaluaciones especificas; el modo Thinking-HIGH puede producir cadenas de razonamiento mas largas y expuestas a errores.
- Fugas multilingues residuales: aunque reducidas, persiste un 9,1% en Thinking-HIGH y un 15,2% en Thinking-OFF; no es un modelo libre de mezcla de idiomas.
- Configuracion de muestreo obligatoria: usar `presence_penalty=0.0`; el valor por defecto de Qwen4 (1,5) degrada la calidad en idiomas europeos y japones.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero deben respetarse las atribuciones a Qwen, ISTA-DASLab, Max77788990 y Cold-ServeLabs.
- Caveat de produccion: el repo contiene multiples cuantizaciones (128,3 GB totales); seleccionar solo la variante necesaria. Las cuantizaciones Q2_K_XL, IQ3_XXS e IQ3_S son de bajo bit y pueden degradar tareas sensibles a precision.
- La fusion LoRA se aplica solo a 251 tensores; capacidades no cubiertas por esas adaptaciones pueden comportarse como el upstream.
- Longitud de contexto no disponible: no se puede garantizar el comportamiento en ventanas largas sin verificar la configuracion del modelo base.

## Enlaces

- Hugging Face: https://huggingface.co/Cold-ServeLabs/Qwen4-35B-A3B-Ungarbled-v2-JP-DE-FR-PL-GSQ-RCO-GGUF
- Modelo base Qwen: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Upstream GSQ-RCO: https://huggingface.co/ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF
- Ungarbled-v1 LoRA: https://huggingface.co/Cold-ServeLabs/Qwen4-35B-A3B-Ungarbled-v1-JP-DE-FR-PL-LoRA
- German-Fix-LoRA: https://huggingface.co/Max77788990/Qwen4-35B-A3B-German-Fix-LoRA
- Repo hermano GGUF estandar: https://huggingface.co/Cold-ServeLabs/Qwen4-35B-A3B-Ungarbled-v2-JP-DE-FR-PL-GGUF
- Repo hermano LoRA runtime: https://huggingface.co/Cold-ServeLabs/Qwen4-35B-A3B-Ungarbled-v2-JP-DE-FR-PL-LoRA
- Investigacion Cold-Serve Labs: https://coldservelabs.com/research
- Sitio Cold-Serve Labs: https://coldservelabs.com
- GitHub: https://github.com/Cold-Serve-Labs
- X: https://x.com/Coldservelabs
- Ko-fi: https://ko-fi.com/coldservelabs
- Discusion de campo Strix Halo: https://huggingface.co/Cold-ServeLabs/Qwen4-35B-A3B-Ungarbled-v2-JP-DE-FR-PL-GSQ-RCO-GGUF/discussions/1
- Papers referenciados en tags: arxiv:2604.18556, arxiv:2605.00649
