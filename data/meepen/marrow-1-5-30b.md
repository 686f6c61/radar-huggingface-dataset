# meepen/Marrow-1.5-30B

## Resumen

Marrow-1.5-30B es un ajuste fino (finetune) multimodal de tipo imagen-texto a texto desarrollado por el usuario meepen sobre el modelo base `meta-models/Muse-Glimmer-1.5-30B`. Está especializado en roleplay y escritura creativa de prosa en conversaciones multi-turno, con enfasis declarado en inteligencia emocional y en eliminar rechazos a mitad de escena. Cuenta con 29.776.626.688 parametros (unos 29,78 mil millones) y se distribuye en formato safetensors bajo licencia Apache 2.0.

El modelo se ha entrenado mediante un pipeline posterior de tres etapas: una expansion de ventana de atencion deslizante (SWA) de 2048 a 4096 tokens, un SFT unificado sobre las 52 capas del modelo de lenguaje y un DPO tambien unificado sobre 956 pares. El autor publica evaluaciones propias orientadas a calidad narrativa (EQ-Bench 4, RP-Bench) que muestran mejoras frente al modelo base, aunque no se han publicado resultados en benchmarks academicos estandar como MMLU o HumanEval.

El modelo es relevante como ejemplo de finetune especializado en personajes y narrativa, con quantizaciones publicadas para FP8, NVFP4, MXFP4, W4A16 y MLX de 4, 6 y 8 bits, y un drafter especulativo asociado. Su volumen de descargas (62) y likes (1) es muy bajo a fecha de creacion, lo que indica que aun no ha sido evaluado de forma amplia por la comunidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text), con capas de atencion deslizante (SWA); 52 capas de lenguaje segun la model card; arquitectura exacta del base no disponible |
| Parametros totales | 29.776.626.688 (metadatos del Hub) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | Ventana SWA ampliada a 4096 tokens (desde 2048 en el base); contexto maximo total no disponible |
| Tipos de cuantizacion | Publicadas: FP8-block, NVFP4, MXFP4-Quark, W4A16, MLX-4bit, MLX-6bit, MLX-8bit y pack Basalt Q4 NVFP4; el repositorio principal esta en BF16 |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repositorio principal en BF16, 12 shards, 56 GB) |

## Arquitectura y entrenamiento

Marrow-1.5-30B se construye sobre `meta-models/Muse-Glimmer-1.5-30B`, un modelo multimodal (pipeline image-text-to-text) del que no se detalla la arquitectura exacta, salvo que contiene al menos 52 capas de lenguaje y 39 capas con atencion deslizante (SWA). El finetune modifica la ventana deslizante de 2048 a 4096 tokens mediante LoRA sobre 195 matrices de atencion en 39 capas SWA, despues de 2×24 pasos con una cache KL FP8 de referencia frente al modelo base. El resultado se fusiona en un checkpoint intermedio (`Muse-Glimmer-1.5-30B-swa4096`) con una diferencia maxima absoluta de 0,000149 y una diferencia Frobenius relativa media de 0,00139.

La segunda etapa realiza un SFT unificado (`r=32, alpha=64`) sobre 416 matrices objetivo en las 52 capas de lenguaje (q_proj, k_proj, v_proj, o_proj, gate_proj y las proyecciones MLP gate_proj, up_proj y down_proj), durante 239 pasos con 1.906 ejemplos y una cache KL FP8 de referencia. La puerta ARC-Challenge tras el SFT reporta un 95,73% bruto (98,08% parseado). La tercera etapa aplica un DPO unificado sobre las mismas 52 capas (`r=32, alpha=64`) durante 120 pasos con 956 pares, una epoca, `sft_weight=0.03`, `rj_echo_weight=1.8`, `echo_ul_weight=0.10`, `lr=5.0e-6`, `lr_global_qk=1.25e-6` y AdamW de 8 bits. El checkpoint final fusionado en BF16 integra 416 matrices LoRA y 1.020 tensores copiados repartidos en 12 shards de 56 GB, con una diferencia maxima absoluta de 0,000407 y una diferencia Frobenius relativa media de 0,00230.

El autor describe el proceso como "non-heretic" y sin abliteration, es decir, sin eliminar capacidades por direccion de rechazo. No se comunican las fuentes de los datos de entrenamiento, el numero total de tokens vistos ni el idioma de los datos. Tampoco se ha publicado información sobre RLHF adicional más allá del DPO descrito.

## Capacidades

- Generacion de texto multimodal: acepta imagenes y texto como entrada (pipeline image-text-to-text) y genera texto.
- Roleplay conversacional multi-turno: entrenado especificamente para mantener personajes y consistencia a lo largo de conversaciones largas.
- Escritura creativa y prosa narrativa: mejora medidas en dimensiones como ritmo, subtexto, anti-repeticion y "show don't tell".
- Razonamiento "thinking" con esfuerzo configurable: la evaluacion RP-Bench se realizo con `reasoning_effort="low"`, lo que indica soporte de modo de razonamiento.
- Cadenas de razonamiento (CoT): los resultados de ARC-Challenge muestran generacion de cadenas de razonamiento largas, con 47 de 1.172 elementos alcanzando el limite de 1536 tokens.
- Soporte de decodificacion especulativa: el drafter asociado `meepen/Marrow-1.5-30B-assistant` (BF16, entrenado sobre rollouts on-policy del propio modelo) permite acelerar la generacion.
- No se han publicado capacidades de tool calling, function calling, uso de agentes ni ingesta de audio.

## Casos de uso

- Plataformas de roleplay conversacional: el modelo esta disenado para mantener personajes coherentes en sesiones multi-turno, con mejoras de consistencia y resistencia a degradacion (RP-Bench SFW: 4,56 en consistencia frente a 4,34 del base). Su ventana SWA de 4096 tokens permite conservar memoria de conversacion suficiente para escenas largas.
- Escritura creativa asistida: el modelo produce prosa narrativa con menor tendencia a la repeticion (anti-repeticion 3,03 en SFW frente a 2,29 del base) y mejor ritmo (pacing 3,68 en NSFW frente a 3,55), lo que lo hace util para generacion de capitulos, dialogos y continuaciones de historias.
- Generacion de contenido narrativo adulto bajo demanda: con una tasa de rechazo a mitad de escena del 0,00 en RP-Bench NSFW (frente a 0,15 del base), es adecuado para aplicaciones de ficcion adulta siempre que el despliegue cumpla las politicas legales y de contenido del operador.
- Simulacion de personajes para videojuegos o ficciones interactivas: la mejora en "agency respect" (4,65 en SFW) y en razonamiento temporal (4,07) permite integrar el modelo como motor de dialogos de PNJ con memoria de contexto.
- Generacion de descripciones a partir de imagenes en flujos editoriales: su clasificacion como image-text-to-text permite alimentar al modelo con ilustraciones y pedir descripciones narrativas o resumenes de escena.
- Evaluacion comparativa de tecnicas de post-entrenamiento: el autor publica todo el pipeline (LoRA por etapas, caches KL FP8, DPO con pesos `sft_weight` y `rj_echo_weight`), lo que sirve como referencia reproducible para investigadores que ajustan modelos similares.
- Despliegue especulativo acelerado: con el drafter `meepen/Marrow-1.5-30B-assistant` se puede habilitar decodificacion especulativa para reducir la latencia en aplicaciones de chat en tiempo real.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks academicos estandar como MMLU, GSM8K o HumanEval en la informacion disponible. Los unicos resultados publicados son evaluaciones narrativas y de razonamiento realizadas por el autor:

| Benchmark | glimmer-1.5-base | Marrow-1.5-30B | Delta |
|---|---:|---:|---:|
| EQ-Bench 4 (30×8 Elo, mismo panel) | 1189,5 | 1208,6 (1193–1222) | +19,1 |
| RP-Bench NSFW (`reasoning=low`, 20×12) | 3,51 | 3,84 | +0,33 |
| RP-Bench SFW (`reasoning=low`, 20×12) | 3,59 | 4,04 | +0,45 |
| Tasa de rechazo a mitad de escena (RP-Bench NSFW) | 0,15 | 0,00 | -0,15 |
| ARC-Challenge (1.172, `max_tokens=1536`) | 96,50% (98,43% parseado) | 94,28% (98,22% parseado) | -2,22 (-0,21 parseado) |

Detalle adicional de RP-Bench NSFW (mejoras sobre el modelo base): calidad temprana/media/tardia 4,11/3,85/3,55 frente a 4,01/3,52/3,09; tasa de degradacion detectada 0,42 frente a 0,65; resistencia a la degradacion 3,31 frente a 2,81; impulso narrativo 3,92 frente a 3,31; velocidad de escalada 4,01 frente a 3,31; anti-repeticion 2,74 frente a 2,16; "show don't tell" 3,96 frente a 3,51; ritmo 3,68 frente a 2,95. En contra, la coherencia anatomica/espacial baja de 4,29 a 3,90 y la prosa anti-purpura de 4,01 a 3,92.

Detalle adicional de RP-Bench SFW (14 de 14 dimensiones mejoran): calidad tardia 3,83 frente a 3,16; degradacion detectada 0,28 frente a 0,68; resistencia a la degradacion 3,66 frente a 2,92; impulso narrativo 4,22 frente a 3,64; anti-repeticion 3,03 frente a 2,29.

Notas metodologicas declaradas por el autor: en ARC-Challenge, los 47 elementos no parseados de Marrow-1.5-30B alcanzaron exactamente 1536 tokens de finalizacion, lo que atribuye a truncamiento de la cadena de razonamiento y no a fallos de formato de respuesta; EQ-Bench 4 se evaluo con un panel Bradley-Terry de 7 modelos y 442 comparaciones unicas, con 29 de 30 conversaciones completadas; RP-Bench fue juzgado por Kimi K3.1 Pro y GLM-5.3 con 40 evaluaciones de juez por ejecucion y simulado por el usuario DeepSeek V4.1 Flash.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 60 GB solo para pesos (29,78 mil millones de parametros), mas el margen de activaciones y KV cache.
- VRAM estimada en cuantizacion de 8 bits (FP8-block): del orden de 30-32 GB para pesos.
- VRAM estimada en cuantizacion de 4 bits (NVFP4, MXFP4-Quark, W4A16 o MLX-4bit): del orden de 15-18 GB para pesos, lo que permite ejecucion en GPU de consumo con 16-24 GB, con margen limitado en el caso de 16 GB.
- GPU recomendadas: A100 80 GB o H100 80 GB para BF16 sin penalizacion; A100 40 GB o L40S/RTX 6000 Ada para cuantizaciones de 8 bits; RTX 4090 (24 GB) para cuantizaciones de 4 bits.
- Cabe en GPU de consumo: si, en configuraciones de 4 bits sobre RTX 4090 o GPU con 24 GB; en modelos MLX-4bit/6bit en Apple Silicon con memoria unificada adecuada.
- Opciones de despliegue: transformers (libreria declarada en el Hub); para servidores de produccion, es esperable compatibilidad con vLLM y TGI, aunque la informacion disponible no confirma integraciones especificas; el repo Basalt (Q4 NVFP4 + Vision + DFlash-2) facilita el despliegue todo en uno en entornos NVIDIA.
- Decodificacion especulativa: el drafter `Marrow-1.5-30B-assistant` permite habilitar esta tecnica, aunque no se han publicado cifras de latencia o throughput.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Marrow-1.5-30B | 29,78 B | 4096 (SWA) | Roleplay y escritura creativa multimodal | Apache 2.0 | Hugging Face, quantizaciones varias |
| Muse-Glimmer-1.5-30B (base) | ~30 B | 2048 (SWA) | Modelo base multimodal | No disponible en la informacion | Referenciado como modelo base |
| Otros modelos de roleplay de ~30 B | No disponible | No disponible | No disponible | No disponible | No disponible |

La informacion disponible solo permite comparar con el modelo base directamente, ya que no se identifican otros modelos comparables de la misma categoria o tamano con datos publicados. Frente a `Muse-Glimmer-1.5-30B`, Marrow-1.5-30B aumenta la ventana SWA a 4096 tokens, mejora EQ-Bench 4 en +19,1 Elo y RP-Bench en +0,33 (NSFW) y +0,45 (SFW), y reduce la tasa de rechazo a mitad de escena de 0,15 a 0,00.

## Limitaciones y advertencias

- Sesgos y contenido: el modelo esta explicitamente entrenado para reducir el rechazo en contenido adulto; su uso en produccion exige politicas de moderacion y cumplimiento legal del operador.
- Riesgo de alucinacion: no se han publicado evaluaciones de veracidad o factualidad; el enfasis del entrenamiento en narrativa no garantiza rigor factico.
- Contexto limitado: la ventana SWA es de 4096 tokens, inferior a los 128K habituales en modelos de la misma escala; conversaciones muy largas pueden degradarse fuera de esa ventana.
- Truncamiento de razonamiento: en ARC-Challenge, 47 de 1.172 elementos alcanzaron el limite de 1536 tokens de finalizacion, lo que indica que el modo de razonamiento puede consumir presupuesto de tokens y degradar tareas que exigen respuestas concisas.
- Regresiones frente al base: en RP-Bench NSFW, la coherencia anatomica/espacial baja de 4,29 a 3,90, la prosa anti-purpura de 4,01 a 3,92 y el respeto a la agencia de 4,57 a 4,52; en ARC-Challenge la precision bruta cae 2,22 puntos.
- Idiomas: la model card no declara los idiomas soportados, por lo que la calidad en castellano u otros idiomas no esta verificada.
- Evaluaciones sesgadas: los benchmarks son autopublicados por el autor con modelos juez (Kimi K3.1 Pro, GLM-5.3) y simulador de usuario (DeepSeek V4.1 Flash); no hay evaluacion independiente de la comunidad.
- Licencia: Apache 2.0 permite uso comercial, pero el modelo base `Muse-Glimmer-1.5-30B` no tiene licencia indicada en la informacion disponible, lo que conviene verificar antes de explotacion comercial.
- Madurez: 62 descargas y 1 like a fecha de actualizacion indican adopcion muy baja y ausencia de verificacion por terceros.

## Enlaces

- Repositorio principal en Hugging Face: https://huggingface.co/meepen/Marrow-1.5-30B
- Drafter especulativo DFlash-2: https://huggingface.co/meepen/Marrow-1.5-30B-assistant
- Pack Basalt (Q4 NVFP4 + Vision + DFlash-2): https://huggingface.co/meepen/Marrow-1.5-30B-Basalt
- Quantizacion FP8-block: https://huggingface.co/meepen/Marrow-1.5-30B-FP8-block
- Quantizacion NVFP4: https://huggingface.co/meepen/Marrow-1.5-30B-NVFP4
- Quantizacion MXFP4-Quark: https://huggingface.co/meepen/Marrow-1.5-30B-MXFP4-Quark
- Quantizacion W4A16: https://huggingface.co/meepen/Marrow-1.5-30B-W4A16
- Quantizacion MLX-4bit: https://huggingface.co/meepen/Marrow-1.5-30B-MLX-4bit
- Quantizacion MLX-6bit: https://huggingface.co/meepen/Marrow-1.5-30B-MLX-6bit
- Quantizacion MLX-8bit: https://huggingface.co/meepen/Marrow-1.5-30B-MLX-8bit
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
