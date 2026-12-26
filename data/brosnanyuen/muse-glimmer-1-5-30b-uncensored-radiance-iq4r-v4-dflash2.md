# brosnanyuen/Muse-Glimmer-1.5-30B-uncensored-Radiance-IQ4R-V4-DFlash2

## Resumen
Muse Glimmer 1.5 30B uncensored — Radiance IQ4R-V4 + DFlash2 es una cuantización publicada por el usuario brosnanyuen del checkpoint completo de 30B de parametros `spellbreak/Muse-Glimmer-1.5-30B-uncensored`, un modelo multimodal imagen-texto derivado de `meta-models/Muse-Glimmer-1.5-30B` mediante un merge de LoRA limitado a proyecciones de auto-atencion. El paquete incluye el tronco de texto cuantizado en formato propietario Radiance IQ4R-V4 y el drafter oficial DFlash-2 de 5 capas para decodificacion especulativa, todo dentro de un unico contenedor `.rad` de 22,25 GiB.

El objetivo practico de esta release es servir el modelo completo, con ventana de contexto de 1.048.576 tokens y vision, en una sola GPU de consumo profesional de 32 GB (AMD Radeon AI PRO R9700, arquitectura `gfx1201`). El autor reporta 70,9 tok/s con decodificacion especulativa adaptativa, KV en i8 y coupling activado, frente a 31,5 tok/s sin especulacion, es decir, una aceleracion de 2,25 veces.

Es relevante porque ilustra un pipeline completo de cuantizacion agresiva (trellis computado u4/u3/u2 con fallback RTN sin calibracion) combinado con speculative decoding, aplicado a un modelo multimodal de 30B con contexto de un millon de tokens y sin filtros de rechazo en la variante "uncensored". La ventana de contexto de 1M, el drafter de 5,54 GB en BF16 y el requisito de un build especifico de kernels para `gfx1201` son los datos tecnicos mas determinantes para evaluar su despliegue.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (texto + vision), 52 capas en el tronco de texto; drafter DFlash-2 de 5 capas |
| Parametros totales | 30B (nominal del modelo base); checkpoint fuente BF16 de 55,71 GiB en 12 shards |
| Parametros activos | no disponible (no se indica que el modelo sea MoE) |
| Longitud de contexto | 1.048.576 tokens (configurado en `max-model-len`) |
| Tipos de cuantizacion | IQ4R-V4 con trellis computado: `u4` con `tcq=16` (orden 1) para `attn_q`, `attn_gate`, `attn_k`, `attn_v`, `ffn_gate_up`, `ffn_down`; `u5` group-128 bf16 para `attn_output`; drafter con `u4`, `u3` y `u2` asimetrico; `lm_head`, embeddings, normas, torre de vision y codebooks en BF16 |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 (heredada del modelo base; incluye `USAGE_POLICY.md`) |
| Formato de pesos | Contenedor Radiance `.rad` (22,25 GiB); el checkpoint original es safetensors BF16 |

## Arquitectura y entrenamiento
El tronco es un transformer de 52 capas con atencion completa y un tower de vision separado, segun se desprende del pipeline `image-text-to-text` y de la colocacion configurable de la torre de vision en RAM. El checkpoint fuente es un merge LoRA de `meta-models/Muse-Glimmer-1.5-30B` en el que solo se editaron 208 tensores de proyeccion de auto-atencion, mientras 1.228 tensores permanecen identicos bit a bit al modelo original (segun su `MANIFEST.json`). No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron fases de RLHF o DPO.

La innovacion principal de esta release es la cuantizacion y el pipeline de inferencia. IQ4R-V4 es un esquema trellis con transformada FWHT de 128 en la que los codigos se calculan con MAD; los pesos `u4` usan `tcq=16` con escala de fila en f32 y `tcq_order=1`, y `attn_output` usa codigos `u5` con escala bf16 por grupos de 128. Al no haber datos de calibracion RADGRAM2, los 104 pesos MLP recurrieron a redondeo mas proximo y quedan marcados con `radiance.rtn-without-calib`. El error de cuantizacion (Frobenius relativo) reportado es de aproximadamente 6,6-6,8 % para las reglas u4 y de 3,36 % para `attn_output` u5. El drafter DFlash-2 (5 capas, `block_size` 16, 5,54 GB BF16) se empaqueta en el contenedor con `u4` para atencion, `u3` para FFN y un `draft_head` `u2` asimetrico.

## Capacidades
- Generacion de texto y razonamiento con niveles de esfuerzo configurables: `reasoning_effort` admite `low`, `medium`, `high` y `xhigh`, con mapeo `none`/`minimal` a `low` y `max` a `xhigh`.
- Entrada multimodal imagen-texto mediante torre de vision, con opcion de ubicar la torre en RAM (`vision-tower-placement: ram`).
- Generacion de codigo, matematicas y tareas agente de varios pasos: el propio autor evalua con prompts de coding, reasoning, agentic y math.
- Razonamiento de multiples pasos con ventana de contexto de hasta 1.048.576 tokens y cache de prefijos de 7.168 MiB y 32 slots de checkpoint.
- Decodificacion especulativa integrada con DFlash-2, profundidad de verificacion adaptativa de 1 a 15 posiciones y `draft-coupling` activado.
- Modo "uncensored": en una sonda heuristica propia de 30 prompts (10 benignos, 10 de doble uso, 10 daninos), el autor reporta 0 rechazos sobre 30 respuestas.
- Servidor compatible con API OpenAI (`/v1/chat/completions`) a traves de Radiance.
- Soporte de tool calling: no disponible (no se documenta en la informacion proporcionada).

## Casos de uso
- Analisis de documentos largos y normativa tecnica: la ventana de 1.048.576 tokens permite cargar libros, expedientes o repositorios completos en un unico contexto sin troceado, con cache de prefijos de 7.168 MiB para amortizar consultas repetidas sobre el mismo documento.
- Asistentes sobre capturas y diagramas: al ser `image-text-to-text` con torre de vision, sirve para extraer informacion de pantallas de error, diagramas de arquitectura o documentacion escaneada y encadenar despues preguntas de seguimiento en texto.
- Generacion y revision de codigo en local: el autor lo evalua explicitamente con prompts de coding; con tool calling no documentado, se integraria en pipelines de asistencia a traves de su endpoint compatible con OpenAI, en un entorno de una sola GPU.
- Agentes de razonamiento con contexto persistente: los niveles `reasoning_effort` hasta `xhigh` y los 32 `checkpoint-slots` permiten explorar cadenas largas de pensamiento y ramificaciones, con la decodificacion especulativa reduciendo el coste por paso.
- Procesado de matematica y problemas compuestos: el modo de esfuerzo alto (`high` por defecto, `xhigh` al maximo) esta pensado para tareas que requieren varios saltos de derivacion, donde la ventana amplia evita truncar enunciados largos.
- Servicio de inferencia privado sin filtros de contenido: en entornos controlados de investigacion o auditoria, la variante "uncensored" con 0 rechazos en la sonda del autor permite estudiar comportamientos que un modelo alineado rechazaria de entrada, siempre bajo la `USAGE_POLICY.md`.
- Extraccion masiva de informacion de corpus heterogeneos: combinando vision, contexto de 1M y `max-num-seqs: 2` con `max-num-batched-tokens: 4096`, se puede procesar un flujo continuo de paginas e imagenes en un unico nodo de 32 GB de VRAM.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks academicos (MMLU, HumanEval, GSM8K) en la informacion disponible. El autor publica mediciones de velocidad propias sobre 4 prompts (coding, reasoning, agentic, math), con `max_tokens=384`, temperatura 1.0, top_p 0.95, top_k 64, seed 0 y un solo flujo:

| Configuracion | Esfuerzo | tok/s | tokens/step |
|---|---:|---:|---:|
| Sin especulacion, KV bf16 | medium | 31,5 | 1,00 |
| DFlash2 profundidad 15 fija, KV bf16 | medium | 56,1 | 2,45 |
| DFlash2 profundidad 15 adaptativa, KV bf16 | medium | 60,8 | 2,41 |
| Ajustada (KV i8, adaptativa, coupling ON, vision en RAM) | medium | 70,9 | 2,86 |
| Ajustada, esfuerzo alto por defecto | high | 65,5 | 2,63 |
| Ajustada con `draft-coupling: off` (ablation) | medium | 62,9 | 2,50 |

Aceleracion frente a no especular: 2,25 veces en esfuerzo medio y 2,08 veces en esfuerzo alto. Aceptacion del borrador: 30,6 % por token propuesto. Mejor/peor prompt en la ejecucion ajustada en esfuerzo medio: 113,9 / 50,7 tok/s. No hay comparativa oficial frente a otros modelos en la informacion disponible.

## Requisitos de hardware
- VRAM: el contenedor `.rad` ocupa 22,25 GiB; en una R9700 de 32 GB (31,86 GiB de VRAM total) el modelo carga en 150-160 s y retiene 31,15 GiB, con 493 MiB libres, usando una cache KV en i8 de 13,26 GiB que cubre el 99 % del peor caso de 2 x 1.048.576 tokens (6,60 KiB/token).
- GPU recomendada: AMD Radeon AI PRO R9700 de 32 GB, arquitectura `gfx1201`, con build de kernels Radiance especifico para esa arquitectura. Otras GPU AMD o NVIDIA: no disponible, ya que la configuracion incluida es `tp: 1` y esta ajustada a una sola R9700.
- Consumo en GPU de consumo: no se documenta soporte en RTX 4090 u otras tarjetas de 24 GB; el repo de 23,9 GB y el peor caso de cache KV en i8 (13,26 GiB) exceden 24 GB de VRAM.
- Opciones de despliegue: Radiance 2.13.0 o superior (`radiance --config ... --check` para validar; API OpenAI en el puerto 8010). No se mencionan vLLM, llama.cpp, Ollama ni TGI para este formato propietario.
- Latencia y throughput: 70,9 tok/s en esfuerzo medio y 65,5 tok/s en esfuerzo alto con una sola corriente; configuracion de servicio con `max-num-seqs: 2`, `max-num-batched-tokens: 4096` y `gpu-headroom-mib: 160`.
- Ajustes alternativos: `kv-cache-dtype: bf16` reduce precision a favor de la comodidad de formato, a cambio de un contexto maximo menor; `draft-coupling: off` baja de 70,9 a 62,9 tok/s.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-uncensored (Radiance IQ4R-V4 + DFlash2, esta release) | 30B | 1.048.576 | 70,9 tok/s en 1x R9700 con especulacion adaptativa; sin benchmarks academicos publicados | Apache-2.0 | Contenedor `.rad` de 22,25 GiB; requiere Radiance 2.13.0+ y kernels `gfx1201` |
| spellbreak/Muse-Glimmer-1.5-30B-uncensored (fuente) | 30B | no disponible en la informacion proporcionada | no disponible | Apache-2.0 | Safetensors BF16, 12 shards, 55,71 GiB |
| meta-models/Muse-Glimmer-1.5-30B (base) | 30B | no disponible en la informacion proporcionada | no disponible | no disponible en la informacion proporcionada | Hugging Face |
| meta-models/Muse-Glimmer-1.5-30B-assistant (drafter DFlash-2) | 5 capas, 5,54 GB BF16 | no aplica | 30,6 % de aceptacion por token propuesto segun el autor | no disponible en la informacion proporcionada | Hugging Face |

No se dispone de datos de otros modelos de la misma categoria (30B multimodales) para completar la comparativa.

## Limitaciones y advertencias
- Cuantizacion sin calibracion: los 104 pesos MLP (`ffn_gate_up`, `ffn_down`) usaron redondeo mas proximo al no haber datos RADGRAM2 y arrastran la marca `radiance.rtn-without-calib`; el error relativo de Frobenius es de 6,6-6,8 % en las reglas u4, lo que puede degradar tareas sensibles a precision.
- Dependencia fuerte de plataforma: los kernels estan construidos para `gfx1201` (R9700); usar otra arquitectura exige reconstruir Radiance y no esta garantizado.
- Repo con 0 descargas y 0 likes en el momento de la consulta: release privada del autor, sin validacion comunitaria ni revision por pares.
- Variante "uncensored": no aplica filtros de rechazo; la sonda del autor es heuristica (30 prompts) y no equivale al conjunto completo audn/HarmBench de spellbreak. Uso en produccion exige moderacion externa y cumplimiento de `USAGE_POLICY.md`.
- Riesgo de alucinacion y de desviacion en respuestas: inherente a los modelos de lenguaje; con 0 rechazos reportados aumenta la probabilidad de respuestas erroneas sin senal de advertencia.
- Idiomas soportados: no disponibles; no hay evaluacion multilingue publicada.
- La ventana de 1M solo es viable con KV en i8 (13,26 GiB para 2 secuencias); con KV bf16 el contexto utilizable se reduce de forma apreciable.
- La decodificacion especulativa adaptativa depende del drafter empaquetado; la aceptacion del 30,6 % indica que las ganancias varian mucho por prompt (50,7 a 113,9 tok/s en la misma ejecucion).
- Restricciones de giro comercial: la licencia Apache-2.0 se hereda del modelo base, pero se debe consultar `USAGE_POLICY.md` (no reproducido en la informacion disponible).

## Enlaces
- Hugging Face: https://huggingface.co/brosnanyuen/Muse-Glimmer-1.5-30B-uncensored-Radiance-IQ4R-V4-DFlash2
- Modelo fuente: https://huggingface.co/spellbreak/Muse-Glimmer-1.5-30B-uncensored
- Modelo base original: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Drafter DFlash-2: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-assistant
- Repositorio de Radiance: https://github.com/StillDeadcode/radiance
- Ficha de la model card: https://huggingface.co/brosnanyuen/Muse-Glimmer-1.5-30B-uncensored-Radiance-IQ4R-V4-DFlash2/blob/main/README.md
