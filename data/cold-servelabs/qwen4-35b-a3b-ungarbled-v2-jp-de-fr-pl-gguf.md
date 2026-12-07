# Cold-ServeLabs/Qwen4-35B-A3B-Ungarbled-v2-JP-DE-FR-PL-GGUF

## Resumen

Qwen4-35B-A3B-Ungarbled-v2-JP-DE-FR-PL-GGUF es una cuantizacion GGUF publicada por Cold-Serve Labs, un laboratorio independiente de pesos abiertos, sobre el modelo base Qwen4-35B-A3B de Alibaba Qwen. El modelo parte de Qwen4-35B-A3B, una arquitectura Mixture-of-Experts (MoE) con 56.376.690.560 parametros totales (segun safetensors del repo) y aproximadamente 3.000 millones de parametros activos por token, y le aplica una fusion de dos adaptadores LoRA orientados a corregir filtraciones multilingues en la generacion: un LoRA propio de Cold-Serve Labs (v1, idiomas japones, aleman, frances y polaco) y el German-Fix-LoRA de Max77788990.

El objetivo del modelo es resolver un problema concreto de calidad: el modelo base tiende a "colar" fragmentos en ingles o en otros idiomas y escrituras (chino, coreano) en medio de respuestas en aleman, frances, japones o polaco. Segun la model card, la fusion reduce la tasa de filtracion en modo Thinking-HIGH del 64,0 % al 9,1 % y en modo Thinking-OFF del 60,8 % al 15,2 %, con cero filtraciones entre escrituras (chino/coreano) y sin regresiones estadisticamente significativas en HumanEval, GSM8K e IFEval.

La relevancia actual reside en que ofrece cuantizaciones listas para usar (UD-Q4_K_XL, UD-Q6_K, Q8_0) con los LoRA ya fusionados en los pesos, de modo que no hace falta cargar adaptadores en tiempo de ejecucion ni pagar el sobrecoste de `--lora`. Mantiene intactos (bit-identicos por SHA-256) los tensores no adaptados, incluidos los 256 expertos enrutados por capa, el router, las proyecciones PLE y la cabeza MTP de decodificacion especulativa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE) con atencion hibrida (Gated DeltaNet / atencion lineal + atencion completa), hyper-connections, indexer y cabeza MTP de decodificacion especulativa; modelo base Qwen4-35B-A3B |
| Parametros totales | 56.376.690.560 (56,38 mil millones) |
| Parametros activos | Aproximadamente 3.000 millones (A3B); no disponible el desglose exacto por capa |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | UD-Q4_K_XL, UD-Q6_K, Q8_0 (esta ficha); Q2_K_XL, IQ3_XXS, IQ3_S en el repo GSQ-RCO-GGUF; LoRA runtime GGUF de 153,25 MiB y PEFT en repo aparte |
| Idiomas soportados | Aleman (de), frances (fr), japones (ja), polaco (pl), neerlandes (nl), ingles (en), chino (zh) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (dos shards: shard 1 de pesos del modelo + shard 2 de tablas PLE n-gram de 20,5 mil millones de parametros, mapeada por CPU); `mmproj` incluido |
| Tamano del repo | 134,9 GB |
| Descargas / likes | 0 / 0 en el momento de la consulta |
| Fecha de creacion | 2026-12-07 |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer MoE con atencion hibrida: combina capas de atencion completa con capas Gated DeltaNet (atencion lineal con compuertas `attn_qkv_gate`, `ssm_out` y `ssm_beta_alpha`), ademas de hyper-connections, un modulo indexer y una cabeza MTP (Multi-Token Prediction) embebida en `blk.40` para decodificacion especulativa. Incluye 256 expertos enrutados por capa mas un `shared_expert`, y una tabla PLE (n-gram) de 20,5 mil millones de parametros que se mapea desde CPU en lugar de cargarse en VRAM.

El entrenamiento del modelo original no se detalla en la informacion disponible (numero de tokens, composicion del dataset, RLHF/DPO). Lo que si se documenta es el proceso de esta version: se fusionan dos LoRA (el v1 de Cold-Serve Labs y el German-Fix-LoRA de Max77788990) mediante concatenacion de bloques de bajo rango en CPU con error de truncamiento de rango de 0,000000, y se integran directamente sobre las cuantizaciones de unsloth. Se fusionan 251 tensores adaptados (311 modulos PEFT: 250 proyecciones del cuerpo no experto, incluyendo atencion completa, Gated DeltaNet y `shared_expert`, mas `output.weight`), en F16 salvo el `lm_head` en F32 para retener exactamente el delta (retencion 1,000000). Los 660 tensores no tocados del shard 1 y las tablas PLE del shard 2 quedan verificados como bit-identicos por SHA-256 respecto a upstream.

## Capacidades

- Generacion de texto conversacional multi-turno en aleman, frances, japones, polaco, neerlandes, ingles y chino.
- Razonamiento con modo Thinking (HIGH) y modo Thinking-OFF, con control explicito del nivel de razonamiento.
- Generacion de codigo: la model card reporta HumanEval 164/164 sin regresion tras la fusion.
- Razonamiento matematico: GSM8K con empate exacto del 94,0 % (n=100) respecto al modelo base.
- Seguimiento de instrucciones: IFEval evaluado con n=200 sin regresion estadisticamente significativa.
- Generacion creativa de HTML y renderizado Three.js sin regresion.
- Multilingue con correccion de filtraciones: reduccion de fugas de idioma y de escritura en aleman, frances, japones y polaco, incluyendo polaco no visto durante el entrenamiento del LoRA.
- Decodificacion especulativa mediante la cabeza MTP embebida (`blk.40`), que acelera la generacion en motores compatibles.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada (el modo Thinking sugiere capacidad de razonamiento, pero no se documenta integracion de agentes).
- Vision: el repo incluye `mmproj`, lo que indica soporte multimodal en el modelo base; no se detalla en la informacion proporcionada.

## Casos de uso

- Atencion al cliente en aleman, frances y polaco: el modelo mantiene respuestas limpias en el idioma del usuario sin interpolaciones en ingles, lo que reduce la necesidad de post-procesado y mejora la confianza en conversaciones multi-turno.
- Localizacion de documentacion tecnica: traduccion y redaccion de manuales en de/fr/pl/ja con terminologia consistente, aprovechando la reduccion de filtraciones entre escrituras (0 % de fugas chino/coreano).
- Generacion de codigo en pipelines de CI/CD: con HumanEval 164/164 y soporte de cuantizacion UD-Q4_K_XL (36,49 GiB), puede desplegarse en servidores con una sola GPU de 48 GB para autocompletado y generacion de tests.
- Asistentes de razonamiento para investigacion: el modo Thinking-HIGH permite cadenas de razonamiento largas en matematicas (GSM8K 94,0 %) y tareas de analisis, con la cabeza MTP acelerando la decodificacion.
- Generacion creativa web: produccion de HTML y escenas Three.js para prototipado rapido de interfaces, una capacidad verificada sin regresion tras la fusion de LoRA.
- Despliegue en hardware de consumo: las variantes Q2_K_XL, IQ3_XXS e IQ3_S del repo GSQ-RCO-GGUF caben en GPUs de 16-24 GB, lo que permite ejecutar un MoE de 56 mil millones de parametros en una RTX 4090 o similar.
- Procesamiento multilingue en produccion con vLLM: el LoRA runtime GGUF de 153,25 MiB permite aplicar la correccion sobre cualquier cuantizacion o sobre vLLM sin recompilar pesos.

## Benchmarks y rendimiento

Datos reportados en la model card (comparacion contra el modelo base sin fusion, no contra modelos de terceros):

| Benchmark | Base | Ungarbled-v2 | Notas |
|---|---|---|---|
| Filtracion multilingue Thinking-HIGH | 64,0 % | 9,1 % | Excluye abreviaturas latinas benignas (`ca.`, `vs.`, `etc.`); 0,0 % de fugas entre escrituras chino/coreano |
| Filtracion multilingue Thinking-OFF | 60,8 % | 15,2 % | 0/125 fugas entre escrituras |
| HumanEval | 164/164 | 164/164 | Sin regresion |
| GSM8K | 94,0 % | 94,0 % | n=100, empate exacto |
| IFEval | — | — | n=200, sin regresion estadisticamente significativa |
| HTML / Three.js creativo | — | — | Sin regresion |

No se han publicado resultados de MMLU, MMLU-Pro ni otros benchmarks generales en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (shard 1 en GPU, shard 2 PLE mapeada por CPU):
  - UD-Q4_K_XL: 25,76 GiB en GPU + 10,73 GiB en CPU (total 36,49 GiB).
  - UD-Q6_K: 29,80 GiB en GPU + 20,27 GiB en CPU (total 50,07 GiB).
  - Q8_0: 38,23 GiB en GPU + 20,27 GiB en CPU (total 58,49 GiB).
- GPUs recomendadas: A100 40/80 GB, H100 80 GB, RTX 6000 Ada (48 GB) para UD-Q4_K_XL; para Q8_0 se recomienda A100 80 GB o H100.
- GPU de consumo: UD-Q4_K_XL cabe en una RTX 4090 (24 GB) solo si se descarga parte del shard 1 a RAM; las variantes Q2_K_XL, IQ3_XXS e IQ3_S del repo GSQ-RCO-GGUF estan pensadas para GPUs de 16-24 GB.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio y clientes compatibles con la API de OpenAI (el repo incluye `endpoints_compatible`); vLLM mediante el LoRA runtime GGUF o el adaptador PEFT.
- Ajuste critico de muestreo: `presence_penalty=0.0` (el preset por defecto de Qwen4 usa 1,5, que penaliza gramatica nativa y kanji y favorece palabras en ingles o caracteres chinos simplificados).
- Latencia y throughput: no disponibles en la informacion proporcionada; la cabeza MTP permite decodificacion especulativa en motores que la soporten.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Ungarbled-v2 (esta ficha) | 56,38 B totales / ~3 B activos | No disponible | Apache-2.0 | GGUF en HF (UD-Q4_K_XL, UD-Q6_K, Q8_0) | Correccion multilingue de/fr/ja/pl; 9,1 % de filtracion en Thinking-HIGH |
| Qwen/Qwen4-35B-A3B (base) | 56,38 B totales / ~3 B activos | No disponible | Apache-2.0 | Pesos en HF | Modelo original; 64,0 % de filtracion en Thinking-HIGH |
| unsloth/Qwen4-35B-A3B-GGUF | 56,38 B totales / ~3 B activos | No disponible | Apache-2.0 | GGUF en HF | Cuantizaciones upstream sin correccion de idioma |
| Cold-ServeLabs/Qwen4-35B-A3B-Ungarbled-v1 | 56,38 B totales / ~3 B activos | No disponible | Apache-2.0 | LoRA PEFT | Version v1 del LoRA, sin el German-Fix de Max77788990 |

No se dispone de comparaciones con modelos de terceros (Llama, Mistral, DeepSeek) en la informacion proporcionada.

## Limitaciones y advertencias

- La correccion de filtraciones se ha medido sobre aleman, frances, japones y polaco; el rendimiento en neerlandes, ingles y chino no se documenta con metricas especificas.
- El polaco no se uso en el entrenamiento del LoRA v1, por lo que su mejora es extrapolada; conviene validar en produccion.
- Riesgo de alucinacion inherente al modelo base; no se han publicado evaluaciones de factualidad ni de sesgos.
- El preset de muestreo por defecto de Qwen4 (`presence_penalty=1.5`) degrada la salida multilingue; es obligatorio fijarlo a 0.0 en LM Studio, Ollama y clientes OpenAI.
- La licencia Apache-2.0 permite uso comercial, pero el modelo hereda las condiciones del modelo base Qwen4-35B-A3B y de los LoRA fusionados; conviene revisar los terminos de cada componente upstream.
- La shard 2 (tablas PLE de 20,5 mil millones de parametros) debe mapearse desde CPU; intentar cargarla en VRAM agotara la memoria en GPUs de consumo.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta; no hay validacion independiente de la comunidad.
- No se documentan capacidades de tool calling ni de agentes; no asumir su disponibilidad sin pruebas.
- La longitud de contexto no esta disponible en la informacion proporcionada; verificar en la model card del modelo base antes de disenar aplicaciones con contexto largo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Cold-ServeLabs/Qwen4-35B-A3B-Ungarbled-v2-JP-DE-FR-PL-GGUF
- Variante de cuantizaciones bajas (Q2_K_XL, IQ3_XXS, IQ3_S): https://huggingface.co/Cold-ServeLabs/Qwen4-35B-A3B-Ungarbled-v2-JP-DE-FR-PL-GSQ-RCO-GGUF
- LoRA runtime GGUF y PEFT: https://huggingface.co/Cold-ServeLabs/Qwen4-35B-A3B-Ungarbled-v2-JP-DE-FR-PL-LoRA
- LoRA v1: https://huggingface.co/Cold-ServeLabs/Qwen4-35B-A3B-Ungarbled-v1-JP-DE-FR-PL-LoRA
- German-Fix-LoRA: https://huggingface.co/Max77788990/Qwen4-35B-A3B-German-Fix-LoRA
- Modelo base Qwen4-35B-A3B: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Cuantizaciones upstream de unsloth: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- Web de Cold-Serve Labs: https://coldservelabs.com
- Investigacion: https://coldservelabs.com/research
- GitHub: https://github.com/Cold-Serve-Labs
- X: https://x.com/Coldservelabs
- Ko-fi: https://ko-fi.com/coldservelabs
