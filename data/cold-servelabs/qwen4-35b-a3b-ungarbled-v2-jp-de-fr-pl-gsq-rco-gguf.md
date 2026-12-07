# Cold-ServeLabs/Qwen4-35B-A3B-Ungarbled-v2-JP-DE-FR-PL-GSQ-RCO-GGUF

## Resumen

Qwen4-35B-A3B-Ungarbled-v2-JP-DE-FR-PL-GSQ-RCO-GGUF es una fusión (merge) de pesos publicada por Cold-Serve Labs, un laboratorio independiente de IA de pesos abiertos. Parte del modelo base Qwen/Qwen4-35B-A3B y le aplica dos LoRA superpuestas: la propia Ungarbled-v1 (orientada a mitigar fugas multilingües en japonés, alemán, francés y polaco) y la German-Fix-LoRA de Max77788990. El resultado se fusiona directamente sobre la cuantización GSQ-RCO de ISTA-DASLab, en formatos Q2_K_XL, IQ3_XXS e IQ3_S, conservando la cabeza de decodificación especulativa MTP.

El objetivo declarado es corregir un problema concreto de Qwen4: la "fuga" (leak) de tokens en inglés o chino simplificado cuando se generan respuestas en alemán, francés, japonés o polaco. Según la model card, las fugas en modo Thinking-HIGH bajan del 64,0 % al 9,1 %, y en Thinking-OFF del 60,8 % al 15,2 %, sin regresiones estadísticamente significativas en HumanEval, GSM8K, IFEval ni renderizado HTML/Three.js.

Se distribuye únicamente en formato GGUF (tres cuantizaciones de 16,74 a 18,64 GiB por shard 1) con licencia Apache-2.0. El repositorio ocupa 79,7 GB e incluye 20.480.458.752 parámetros reales según safetensors, aunque la nomenclatura del modelo base indica 35B totales con 3B activos (MoE). No hay descargas ni likes registrados en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos) con capas Gated DeltaNet (SSM híbrido), hyper-connections, indexer y cabeza MTP de decodificación especulativa |
| Parametros totales | 20.480.458.752 (según safetensors); la nomenclatura del base indica 35B totales / 3B activos |
| Parametros activos | 3B (según nomenclatura A3B del modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GSQ-RCO-Q2_K_XL, GSQ-RCO-IQ3_XXS (recomendada), GSQ-RCO-IQ3_S; existen variantes UD-Q4_K_XL, UD-Q6_K y Q8_0 en un repo hermano |
| Idiomas soportados | de, fr, ja, pl, nl, en, zh (según tags); la model card menciona además pruebas zero-shot en polaco no visto |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (shards de 2 ficheros; shard 1 entre 16,74 y 18,64 GiB) |

## Arquitectura y entrenamiento

El modelo es una fusión de pesos, no un entrenamiento desde cero. La receta combina Ungarbled-v1 (LoRA propia) y German-Fix-LoRA (de Max77788990) mediante concatenación de bloques de bajo rango en CPU, con error de truncamiento de rango declarado de 0,000000. Esa unión de 251 tensores adaptados (311 módulos PEFT) se fusiona en streaming sobre la cuantización GSQ-RCO de ISTA-DASLab. Las proyecciones no expertas (atención completa, Gated DeltaNet attn_qkv_gate / ssm_out / ssm_beta_alpha, shared_expert) se fusionan en F16, y output.weight (lm_head) en F32 para retener el delta exacto.

Los 660 tensores no tocados del shard 1 se verifican SHA-256 bit a bit contra el upstream: los 256 expertos enrutados GSQ-RCO por capa, el token_embd en BF16, las hyper-connections, el indexer, las proyecciones PLE y la capa blk.40 de MTP. Es decir, la arquitectura subyacente es la de Qwen4-35B-A3B (MoE con atención híbrida y decodificación especulativa MTP integrada), y la intervención se limita a las proyecciones del cuerpo y la cabeza de salida. No se detalla el número de tokens de entrenamiento de las LoRA ni la composición del dataset.

## Capacidades

- Generación de texto multilingüe en alemán, francés, japonés, polaco, neerlandés, inglés y chino.
- Mitigación específica de fugas cross-script (CJK/Hangul) en respuestas europeas y japonesas: 0,0 % en Thinking-HIGH y 0/125 en Thinking-OFF según la model card.
- Modo Thinking (razonamiento extendido) con niveles HIGH y OFF.
- Decodificación especulativa MTP integrada en los pesos (capa blk.40), sin sobrecarga de --lora en tiempo de ejecución.
- Generación de código: HumanEval 164/164 sin regresión declarada.
- Razonamiento matemático: GSM8K con empate exacto al 94,0 % (n=100).
- Seguimiento de instrucciones: IFEval (n=200) sin regresión significativa.
- Generación creativa de HTML y Three.js sin regresión declarada.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Capacidades de agente multi-paso: no disponible en la información proporcionada.
- Visión y audio: no disponible en la información proporcionada.

## Casos de uso

- Atención al cliente en alemán, francés o polaco: el modelo reduce la fuga de tokens en inglés o chino que Qwen4 base produce de forma natural, lo que mejora la coherencia de respuestas en producción para mercados centroeuropeos.
- Localización de documentación técnica al japonés: con fugas cross-script a 0,0 % en Thinking-HIGH, es adecuado para traducir manuales donde la mezcla de kanji y caracteres chinos simplificados sería inaceptable.
- Generación de código en pipelines de CI/CD: HumanEval sin regresión (164/164) permite usarlo como generador de parches o tests en repositorios con revisión automática.
- Razonamiento matemático asistido: GSM8K al 94,0 % lo hace viable para tutores o verificadores de problemas aritméticos de varios pasos en modo Thinking.
- Evaluación de instrucciones en entornos con restricciones de VRAM: la cuantización IQ3_XXS ocupa ~16,7 GiB en GPU (con token_embd en CPU), lo que permite desplegarlo en una única GPU de 24 GB.
- Generación de interfaces web y visualizaciones: la model card reporta ausencia de regresión en HTML/Three.js, útil para prototipado rápido de dashboards o demos 3D.
- Investigación sobre mitigación de fugas multilingües: sirve como referencia reproducible (checksums SHA-256 y métricas proj_kept/cos_delta publicadas) para estudiar merges de LoRA sobre cuantizaciones GSQ-RCO.

## Benchmarks y rendimiento

| Benchmark | Resultado declarado | Comparación |
|---|---|---|
| Fugas multilingües Thinking-HIGH | 9,1 % (desde 64,0 %) | vs. Ungarbled-v1 / base |
| Fugas multilingües Thinking-OFF | 15,2 % (desde 60,8 %) | vs. Ungarbled-v1 / base |
| Fugas cross-script CJK/Hangul (Thinking-HIGH) | 0,0 % | — |
| Fugas cross-script (Thinking-OFF) | 0/125 | — |
| HumanEval | 164/164 | sin regresión |
| GSM8K (n=100) | 94,0 % (empate exacto) | sin regresión |
| IFEval (n=200) | sin regresión significativa | — |
| HTML/Three.js creativo | sin regresión | — |

No se han publicado resultados de MMLU, MMLU-Pro ni otros benchmarks estándar en la información disponible.

## Requisitos de hardware

- VRAM estimada (token_embd en CPU): ~15,7 GiB para Q2_K_XL, ~16,7 GiB para IQ3_XXS (recomendada) y ~17,6 GiB para IQ3_S.
- GPU recomendadas: una RTX 4090 (24 GB) o RTX 3090 (24 GB) es suficiente para IQ3_XXS; A100 40 GB o H100 para mayor margen y contextos largos.
- Cabe en GPU de consumo: sí, en GPUs de 24 GB con IQ3_XXS o Q2_K_XL; en 16 GB no cabe sin offload adicional.
- Opciones de despliegue: llama.cpp y sus frontends (LM Studio, Ollama) por el formato GGUF; vLLM solo con la variante LoRA runtime o los GGUFs estándar del repo hermano.
- Latencia y throughput: no disponible en la información proporcionada; la decodificación especulativa MTP integrada debería reducirlo frente a decodificación autoregresiva pura, pero no se aportan cifras.
- Aviso crítico de sampling: fijar presence_penalty=0.0 (el preset por defecto de Qwen4 es 1.5) para evitar penalizar gramática nativa y kanji.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Cold-ServeLabs Ungarbled-v2 (este) | 20,48B (35B/3B activos según base) | no disponible | GGUF GSQ-RCO | Apache-2.0 | Fugas multilingües mitigadas, MTP integrado |
| Qwen/Qwen4-35B-A3B (base) | 35B / 3B activos | no disponible | safetensors, GGUF | Apache-2.0 | Fugas del 64,0 % en Thinking-HIGH |
| ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF | 35B / 3B activos | no disponible | GGUF GSQ-RCO | Apache-2.0 | Cuantización upstream sin LoRA de idioma |
| Cold-ServeLabs Ungarbled-v1 (LoRA) | 35B / 3B activos (base) | no disponible | PEFT / GGUF LoRA | Apache-2.0 | Versión previa; v2 añade German-Fix y fusión en pesos |

No se dispone de comparación con modelos de otros fabricantes (Llama, Mistral, Gemma) en la información proporcionada.

## Limitaciones y advertencias

- Es un merge de pesos, no un modelo entrenado desde cero: hereda los sesgos y limitaciones de Qwen4-35B-A3B.
- Riesgo de alucinación: no se reportan evaluaciones de factualidad ni de calibración; los benchmarks publicados se centran en código, matemáticas e instrucciones.
- Longitud de contexto no documentada en la información disponible; no asumir ventanas largas sin verificar en el modelo base.
- La cobertura idiomática declarada incluye neerlandés en los tags, pero las métricas de mitigación solo cubren alemán, francés, japonés y polaco.
- Requiere fijar presence_penalty=0.0; con el preset por defecto (1.5) la calidad en idiomas no ingleses se degrada.
- Solo se publican cuantizaciones de baja precisión (Q2_K_XL, IQ3_XXS, IQ3_S) en este repo; para Q4–Q8 hay que acudir al repositorio hermano.
- El repositorio ocupa 79,7 GB y se distribuye en dos shards; verificar los checksums SHA-256 publicados antes de desplegar.
- Licencia Apache-2.0 permite uso comercial, pero conviene revisar las condiciones del modelo base Qwen4 y de las LoRA de terceros (German-Fix-LoRA de Max77788990).
- Sin descargas ni likes registrados: modelo recién publicado, sin validación independiente de la comunidad.

## Enlaces

- Hugging Face (este modelo): https://huggingface.co/Cold-ServeLabs/Qwen4-35B-A3B-Ungarbled-v2-JP-DE-FR-PL-GSQ-RCO-GGUF
- Repo hermano con GGUFs Q4–Q8: https://huggingface.co/Cold-ServeLabs/Qwen4-35B-A3B-Ungarbled-v2-JP-DE-FR-PL-GGUF
- LoRA runtime (PEFT / GGUF): https://huggingface.co/Cold-ServeLabs/Qwen4-35B-A3B-Ungarbled-v2-JP-DE-FR-PL-LoRA
- Ungarbled-v1 (LoRA previa): https://huggingface.co/Cold-ServeLabs/Qwen4-35B-A3B-Ungarbled-v1-JP-DE-FR-PL-LoRA
- German-Fix-LoRA: https://huggingface.co/Max77788990/Qwen4-35B-A3B-German-Fix-LoRA
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Cuantización upstream GSQ-RCO: https://huggingface.co/ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF
- Web del laboratorio: https://coldservelabs.com
- Investigación: https://coldservelabs.com/research
- GitHub: https://github.com/Cold-Serve-Labs
- X: https://x.com/Coldservelabs
- Ko-fi: https://ko-fi.com/coldservelabs
- Papers referenciados en los tags: arxiv:2604.18556, arxiv:2605.00649 (sin título disponible en la información proporcionada)
