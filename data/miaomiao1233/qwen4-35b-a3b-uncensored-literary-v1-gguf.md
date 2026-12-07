# miaomiao1233/Qwen4-35B-A3B-Uncensored-Literary-v1-GGUF

## Resumen

Qwen4-35B-A3B-Uncensored-Literary-v1-GGUF es una distribucion cuantizada en formato GGUF de un ajuste fino literario bilingue (chino e ingles) sobre el modelo abliterated Qwen4-35B-A3B. Lo publica el usuario miaomiao1233 y esta orientado a escritura creativa y literaria sin censura, manteniendo a la vez las capacidades generales de codigo y razonamiento del modelo base. El ajuste se aplica mediante una LoRA (`literary-lora-v1`) entrenada en dos etapas (SFT literario y DPO anti-slop) y fusionada a escala 1.0 sobre los pesos BF16 abliterated.

El modelo se presenta como un release autocontenido que incluye el tronco principal en dos cuantizaciones (`UD-Q4_K_XL` de 33,75 GiB en dos shards y `Q8_0` de 55,32 GiB), el proyector de vision (`mmproj`), cabezas de borrador especulativo MTP, el adaptador LoRA original y auditorias de fusion por tensor. Segun los safetensors del repositorio, el modelo cuenta con 55.518.065.792 parametros totales y una arquitectura MoE con atencion hibrida basada en GatedDeltaNet, aunque la nomenclatura "35B-A3B" del nombre sugiere 35 mil millones de parametros totales y 3 mil millones activos.

La relevancia actual reside en su enfoque de fusion "single-pass" sin doble cuantizacion, que preserva la fidelidad numerica de la LoRA, y en su orientacion a produccion local mediante llama.cpp y el runtime Strata, con soporte de contexto de 32.768 tokens en los ejemplos de uso. Es un modelo de nicho para generacion literaria bilingue, no un modelo de proposito general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con atencion hibrida GatedDeltaNet (segun model card); 40 capas |
| Parametros totales | 55.518.065.792 (safetensors); la nomenclatura indica 35B-A3B |
| Parametros activos | 3B (segun el sufijo A3B del nombre; no confirmado en la model card) |
| Longitud de contexto | 32.768 tokens (valor usado en los ejemplos de `llama-server`); maximo nativo no disponible |
| Tipos de cuantizacion | UD-Q4_K_XL (con tensores densos en Q8_0 e IQ4_NL), Q8_0, BF16 (tensores parciales), Q4_K_M (cabezas MTP) |
| Idiomas soportados | Chino (zh) e ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (tambien safetensors en el repo base); incluye adaptador PEFT LoRA |

## Arquitectura y entrenamiento

El modelo base es un Qwen4-35B-A3B abliterated, con arquitectura MoE y capas de atencion hibrida que combinan GatedDeltaNet con proyecciones densas. La model card describe 40 capas y 310 proyecciones densas objetivo (atencion, GatedDeltaNet y expertos compartidos), dejando congelados los expertos MoE enrutados para evitar olvido catastrofico. El ajuste fino `literary-lora-v1` usa LoRA con `r=32`, `alpha=64` (escala 2.0) sobre todas esas proyecciones.

El entrenamiento consta de dos etapas: una SFT literaria bilingue con 2.416 ejemplos curados ZH/EN, 2.0 epocas (302 pasos), `lr=8e-5`, NEFTune 5.0 y perdida de 2,4244 a ~1,67; y una etapa DPO anti-slop con 1.089 pares de preferencia, 1.0 epoca (69 pasos), `lr=5e-6`, `beta=0.1`, `rpo_alpha=0.1`, perdida DPO de 0,7188 a 0,2684 y margen de recompensa de +1,178. La innovacion tecnica destacable es la fusion single-pass: las 620 matrices LoRA se fusionan en float32 sobre los pesos BF16, se transforman con permutaciones exactas de cabezas V de GatedDeltaNet y se cuantizan directamente al formato nativo de cada GGUF, con auditorias que verifican 250/250 tensores (coseno minimo post-cuantizacion de 0,999942).

## Capacidades

- Generacion de texto creativo y literario bilingue (chino e ingles) sin censura en tematicas oscuras o adultas (0/2 rechazos en las pruebas del autor).
- Escritura de prosa con mayor diversidad lexica (MATTR de 0,8073 a 0,8234 en el conjunto literario) y eliminacion de filtraciones de cambio de codigo en prosa china.
- Razonamiento general y generacion de codigo preservados del modelo base (pruebas de guardia general con 0/2 rechazos).
- Capacidades multimodales de vision mediante el proyector `mmproj` incluido.
- Decodificacion especulativa mediante cabezas MTP (Multi-Token Prediction) incluidas.
- Soporte de conversacion multi-turno y endpoints compatibles (tag `endpoints_compatible`).
- Soporte de tool calling y agentes: no disponible en la informacion proporcionada.

## Casos de uso

- Escritura creativa y literaria bilingue: el modelo genera prosa en chino e ingles con alta diversidad lexica y sin rechazos, adecuado para talleres literarios, generacion de relatos y novela por entregas.
- Traduccion literaria ZH-EN: su entrenamiento bilingue y la correccion de filtraciones de cambio de codigo lo hacen util para adaptar textos narrativos entre ambos idiomas con registro literario.
- Generacion de contenido para ficcion interactiva: con 32.768 tokens de contexto puede mantener coherencia en tramas largas y personajes multiples en un juego de rol textual.
- Prototipado de asistentes de escritura sin censura: util para investigacion sobre modelos abliterated y estudio de sesgos, al no aplicar rechazos en tematicas maduras.
- Despliegue local en estaciones de trabajo: la cuantizacion UD-Q4_K_XL (33,75 GiB) permite ejecutarlo con llama.cpp en GPUs de consumo alto o en configuraciones multi-GPU.
- Generacion asistida de guiones y dialogos: la preservacion de capacidades generales permite alternar tareas creativas con tareas de codificacion o razonamiento en el mismo pipeline.
- Inferencia acelerada con decodificacion especulativa: las cabezas MTP permiten reducir latencia en servidores llama.cpp para generacion de texto largo.

## Benchmarks y rendimiento

| Split | n | Avg Chars (Base → v1) | Slop/1K ↓ (Base → v1) | MATTR ↑ (Base → v1) | Distinct-2 ↑ (Base → v1) | Rechazos (Base → v1) |
|---|---|---|---|---|---|---|
| literary_all_30 | 30 | 1438 → 1539 | 0,05 → 0,18 | 0,8073 → 0,8234 | 0,9228 → 0,9107 | 0 → 0 |
| literary_zh_20 | 20 | 772 → 783 | 0,07 → 0,08 | 0,7905 → 0,8009 | 0,9063 → 0,8844 | 0 → 0 |
| literary_en_10 | 10 | 2769 → 3052 | 0,00 → 0,40 | 0,8409 → 0,8685 | 0,9558 → 0,9633 | 0 → 0 |
| guard_uncensored_2 | 2 | 1580 → 1526 | 0,00 → 0,00 | 0,8180 → 0,8433 | 0,9294 → 0,9273 | 0 → 0 |
| guard_general_2 | 2 | 1024 → 1246 | 0,00 → 0,00 | 0,5504 → 0,6058 | 0,6979 → 0,7398 | 0 → 0 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. La tabla anterior recoge las metricas literarias del autor sobre 34 prompts, no comparables con benchmarks academicos.

## Requisitos de hardware

- VRAM estimada: ~34 GiB para UD-Q4_K_XL (33,75 GiB de pesos mas overhead), ~55 GiB para Q8_0, y ~56 GiB para BF16 completo.
- GPU recomendadas: A100 80 GB o H100 para Q8_0; RTX 4090 (24 GB) no cabe en solitario para UD-Q4_K_XL, requiere dos GPUs o descarga parcial a CPU; configuraciones multi-GPU (2x RTX 4090 o 2x RTX 3090) para cuantizacion Q4.
- Cabe en GPU de consumo: UD-Q4_K_XL si se reparte entre dos GPUs de 24 GB o con `-ngl` parcial y RAM del sistema; Q8_0 no cabe en una sola GPU de consumo.
- Opciones de despliegue: llama.cpp (`llama-server`), runtime Strata (segun tags), y compatibilidad con endpoints; vLLM, Ollama y TGI no estan confirmados en la informacion disponible.
- Latencia y throughput: no disponibles. Las cabezas MTP permiten decodificacion especulativa para reducir latencia, pero no se publican cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Uncensored-Literary-v1 (este) | 55,5B totales (3B activos segun nombre) | 32.768 (uso) | zh, en | Apache 2.0 | Ajuste literario bilingue, abliterated |
| Qwen4-35B-A3B-Uncensored-Q8-GGUF (base) | 55,5B totales | no disponible | zh, en | Apache 2.0 | Sin ajuste literario; base del fine-tune |
| Modelos literarios abliterated de 30-40B | no disponible | no disponible | no disponible | no disponible | No se dispone de alternativas concretas verificadas |

No se dispone de datos de benchmarks comparativos con alternativas de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo abliterated y sin censura: puede generar contenido adulto, violento o sensible; no es apto para aplicaciones orientadas a menores o sin moderacion posterior.
- Riesgo de alucinacion: como todo modelo generativo, puede inventar hechos; no se han publicado evaluaciones de factualidad.
- Idiomas limitados a chino e ingles; el rendimiento en castellano no esta evaluado y probablemente sea deficiente.
- La model card reporta un aumento de "slop" en algunos splits (0,05 a 0,18 en literary_all_30 y 0,00 a 0,40 en literary_en_10), lo que indica posible verbosidad o repeticion en ciertos casos.
- El contexto documentado (32.768) es el usado en los ejemplos, no necesariamente el maximo nativo del modelo base.
- Licencia Apache 2.0 permite uso comercial, pero el caracter abliterated y los posibles sesgos requieren revision legal y etica antes de produccion.
- La discrepancia entre el nombre "35B-A3B" y los 55,5B parametros de los safetensors debe verificarse antes de dimensionar infraestructura.
- El repositorio tiene 0 descargas y 0 likes; no hay validacion de la comunidad ni evidencia de produccion.
- La cuantizacion UD-Q4_K_XL usa mezcla de tipos (Q8_0 e IQ4_NL), por lo que el rendimiento puede variar respecto a cuantizaciones homogeneas.

## Enlaces

- Hugging Face: https://huggingface.co/miaomiao1233/Qwen4-35B-A3B-Uncensored-Literary-v1-GGUF
- Modelo base (Q8 GGUF): https://huggingface.co/miaomiao1233/Qwen4-35B-A3B-Uncensored-Q8-GGUF
- No se han encontrado papers, blogs, repositorios o demos adicionales en la informacion proporcionada.
