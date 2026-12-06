# benthecarman/MiMo-V2.6-Flash-RL-exl3

## Resumen

MiMo-V2.6-Flash-RL-exl3 es una cuantización EXL3 de 2,27 bits por peso del modelo MiMo-V2.6-Flash-RL desarrollado por el equipo MiMo de Xiaomi. Se trata de un transformer MoE (mixture of experts) con 309.000 millones de parámetros totales y 15.000 millones activos por token, que el autor de la cuantización, benthecarman, ha comprimido hasta 85,28 GiB para que quepa en una única máquina de 128 GB de memoria unificada, en concreto una NVIDIA DGX Spark (GB10).

El interés de esta ficha no está en el modelo base, sino en el trabajo de cuantización: reduce un modelo de 309B a un formato EXL3 de 2,27 bpw manteniendo una perplejidad de 5,4003 en wikitext-2 y unas pérdidas de entre 0 y 6,2 puntos en benchmarks estándar (HumanEval+, MBPP+, GSM8K, MMLU-Pro, GPQA-Diamond) frente a la referencia FP8 del endpoint de Xiaomi. Además incluye el drafter de decodificación especulativa DFlash de Xiaomi, reparado y cuantizado a 4 bpw, junto con las cabezas MTP y la torre de visión del modelo original.

La relevancia actual es doble: por un lado demuestra que un MoE de 309B puede servirse en hardware de escritorio profesional con contexto de 262.144 tokens; por otro, documenta con detalle el coste real de la cuantización agresiva a 2 bits sobre tareas de razonamiento, donde la caída es más acusada que en código o matemáticas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mixture of experts), 48 capas, con atención de ventana deslizante de 128 tokens en 39 de las 48 capas |
| Parametros totales | 45.777.830.784 según safetensors del repo de cuantización; la model card del autor indica 309B totales para el modelo base |
| Parametros activos | 15B (modelo base MoE) |
| Longitud de contexto | 262.144 tokens (probado hasta 350K en recuperación needle) |
| Tipos de cuantizacion | EXL3 a 2,27 bpw: expertos enrutados a 2,0 bpw (capas 12-35) y 2,5 bpw (capas 1-11 y 36-47), atención a 4,0 bpw, MLP denso de capa 0 a 3,0 bpw, `lm_head` a 6,0 bpw, cabezas MTP a 4,0 bpw; embeddings, norms, router y torre de visión en BF16. Drafter DFlash a 4 bpw (también disponible en BF16) |
| Idiomas soportados | Inglés (en) y chino (zh) |
| Licencia | MIT |
| Formato de pesos | safetensors EXL3 (12 shards, 85,28 GiB), requiere exllamav3 v1.5.2 o superior |

## Arquitectura y entrenamiento

El modelo base es un MoE de 309B parámetros totales con 15B activos, organizado en 48 capas. La innovación arquitectónica más relevante para el despliegue es el uso de atención con ventana deslizante de 128 tokens en 39 de las 48 capas, lo que permite que la decodificación mantenga su velocidad incluso con prompts de 250K tokens, ya que el coste de atención por token generado no crece con la longitud total del contexto. La torre de visión añade capacidades multimodales (texto e imagen, sin audio) con un coste de aproximadamente 1,3 GiB adicionales.

El entrenamiento del modelo base (número de tokens, composición del dataset, uso de RLHF/DPO) no está documentado en la información disponible. Lo que sí está documentado es el proceso de cuantización: conversión con `convert.py -b 2.25 -hq -cr 250 -cc 2048`, con un trato especial para la capa 47, cuyos expertos producen valores intermedios por encima del límite de fp16; la cuantización escala `up_proj` hacia abajo por 128 en esa capa y restaura la escala en fp32, plegándola en los pesos. El repo incluye también el drafter DFlash de Xiaomi (reparado para que cargue correctamente) y las cabezas MTP propias del modelo, que permiten decodificación especulativa con 3 tokens por paso.

## Capacidades

- Generación de texto conversacional en inglés y chino.
- Razonamiento con modo "thinking" activable o desactivable por petición mediante `chat_template_kwargs: {"enable_thinking": false}`; usa etiquetas think para delimitar el razonamiento.
- Generación de código: HumanEval+ del 88,4 % y MBPP+ del 77,2 % en esta cuantización.
- Matemáticas: GSM8K del 95,2 %.
- Razonamiento científico y de conocimiento: MMLU-Pro del 73,8 % y GPQA-Diamond del 50,0 % (con límite de 8K tokens de razonamiento).
- Tool calling / function calling en formato `qwen3_coder`, detectado automáticamente por TabbyAPI.
- Capacidades multimodales de imagen (torre de visión incluida, activable con `vision: true`); sin soporte de audio.
- Decodificación especulativa mediante drafter DFlash o cabezas MTP, con verificación de cada token por el modelo objetivo (sin impacto en calidad).
- Contexto largo efectivo: recuperación needle superada de 8K a 350K tokens.

## Casos de uso

- Asistente de código en local para equipos con una sola DGX Spark: el modelo alcanza 88,4 % en HumanEval+ y 80,7 tok/s en tareas de edición de código con el drafter DFlash, suficiente para autocompletado y refactorización interactiva sin depender de la nube.
- Análisis de repositorios completos: con 262.144 tokens de contexto y velocidad sostenida de 33,6 tok/s a 249K tokens de prompt, permite preguntas sobre bases de código grandes o documentación extensa en una sola pasada.
- Atención al cliente multilingüe (inglés y chino): conversaciones multi-turno con contexto largo e integración de tool calling para consultar sistemas internos mediante el formato `qwen3_coder`.
- Procesamiento de documentos con imágenes: la torre de visión permite extraer información de capturas, diagramas o PDFs escaneados combinándola con razonamiento textual, con un coste de memoria adicional de solo 1,3 GiB.
- Razonamiento matemático y financiero por lotes: GSM8K del 95,2 % lo hace viable para verificación de cálculos y generación de explicaciones paso a paso, con el modo thinking activable solo cuando se necesita.
- Investigación y evaluación de cuantizaciones: el repo incluye salidas de benchmark en `eval/bench/` y comparativa directa contra FP8, lo que lo convierte en un caso de estudio reproducible para medir el impacto de 2 bits en MoE grandes.
- Despliegue air-gapped: al caber en 128 GB de memoria unificada con licencia MIT, es apto para entornos sin conectividad externa donde no se puede usar un endpoint en la nube.

## Benchmarks y rendimiento

Resultados del autor comparando esta cuantización con el modelo FP8 de referencia (endpoint de Xiaomi vía OpenRouter), mismo harness, mismos ítems y sampling greedy. Solo comparables entre sí.

| Tarea | N | Esta cuantización | Referencia FP8 | Delta |
|---|---|---|---|---|
| HumanEval+ | 164 | 88,4 % | 90,2 % | −1,8 |
| MBPP+ | 378 | 77,2 % | 77,2 % | 0,0 |
| GSM8K | 500 | 95,2 % | 96,4 % | −1,2 |
| MMLU-Pro | 500 | 73,8 % | 76,4 % | −2,6 |
| GPQA-Diamond (thinking, tope 8K tokens) | 64 | 50,0 % | 56,2 % | −6,2 |

En GPQA ambos modelos agotaron el tope de 8K tokens sin responder en el 38-39 % de los ítems; entre los ítems respondidos la diferencia es 82,1 % frente a 90,0 % (39 y 40 de 64). Perplejidad en wikitext-2 test (64 x 2048): 5,4003.

Velocidad en DGX Spark, exllamav3 v1.5.2, batch 1, greedy, 512 tokens generados, mediana de 3 ejecuciones (tok/s):

| Prompt | Sin drafter | Drafter DFlash | Cabezas MTP |
|---|---|---|---|
| Coding | 31,5 | 49,5 | 40,7 |
| Prosa | 31,3 | 35,4 | 31,8 |
| Razonamiento | 31,2 | 61,1 | 45,1 |
| Edición de código | 31,0 | 80,7 | 51,3 |

Contexto largo con drafter BF16 generando ~400 tokens de código:

| Tokens de prompt | Sin drafter | Con drafter | Aceleración |
|---|---|---|---|
| 64.614 | 25,1 tok/s | 43,8 tok/s | 1,75x |
| 130.118 | 21,1 tok/s | 41,4 tok/s | 1,97x |
| 248.993 | 16,1 tok/s | 33,6 tok/s | 2,08x |

El prefill no escala igual: un prompt de 250K tokens tarda unos 11 minutos en una GB10.

## Requisitos de hardware

- VRAM/memoria: 85,28 GiB de pesos en 12 shards; con drafter DFlash y torre de visión cargados a 262.144 de contexto en una DGX Spark (128 GB unificados), un prompt de 250K dejó 15 GiB libres.
- GPU recomendadas: NVIDIA DGX Spark (GB10), plataforma sobre la que fue construido y probado. No hay datos publicados para A100, H100 o RTX 4090 en la información disponible; por capacidad de memoria, una RTX 4090 (24 GB) no puede alojar los pesos completos.
- Cabe en GPU de consumo: no, con los datos disponibles; requiere al menos ~86 GiB solo para pesos, por lo que necesita memoria unificada de 128 GB o GPUs profesionales de gama alta.
- Opciones de despliegue: exllamav3 v1.5.2 o superior y TabbyAPI. No hay wheels precompilados de exllamav3 para aarch64, por lo que en DGX Spark hay que compilar desde código fuente; TabbyAPI requiere además `pip install uvloop` en esa plataforma. No se menciona soporte de vLLM, llama.cpp u Ollama.
- Latencia y throughput: 31 tok/s en decodificación batch 1 sin drafter; 35-80 tok/s con DFlash según el tipo de prompt; 16-25 tok/s sin drafter en contextos de 65K-250K tokens. Prefill de ~11 minutos para 250K tokens.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato / despliegue | Notas |
|---|---|---|---|---|---|
| MiMo-V2.6-Flash-RL-exl3 (esta ficha) | 309B totales / 15B activos | 262.144 | MIT | EXL3 2,27 bpw, exllamav3 + TabbyAPI | Cuantización de 2 bits con pérdidas de 0-6,2 puntos frente a FP8 |
| MiMo-V2.6-Flash-RL (FP8, referencia del autor) | 309B totales / 15B activos | no disponible | MIT | FP8 | Referencia usada en los benchmarks del autor; requiere hardware de mayor capacidad |
| Otras cuantizaciones del mismo modelo base | 309B totales / 15B activos | no disponible | MIT | no disponible | No se han identificado alternativas comparables en la información disponible |

No se dispone de datos de benchmarks de modelos de terceros comparables en la información proporcionada, por lo que la comparativa se limita al modelo base y sus variantes de cuantización.

## Limitaciones y advertencias

- La cuantización a 2,27 bpw degrada el rendimiento de forma desigual: nula en MBPP+, moderada en código y matemáticas (−1,2 a −1,8 puntos) y notable en razonamiento científico (GPQA-Diamond cae 6,2 puntos, y un 38-39 % de ítems no llega a responder dentro del tope de 8K tokens). No es recomendable para tareas de razonamiento de alta precisión sin validación previa.
- El prefill es lento en contextos muy largos: ~11 minutos para 250K tokens en una GB10. Los casos de uso con prompts masivos y baja frecuencia de generación pueden no ser viables.
- Solo soporta inglés y chino; no hay evidencia de calidad en castellano.
- El modelo base es un MoE de 309B; la cifra de 45.777.830.784 parámetros del safetensors del repo de cuantización no coincide con los 309B declarados por el autor, discrepancia que conviene verificar antes de dimensionar el hardware.
- La licencia MIT se aplica a esta cuantización, pero conviene revisar los términos del modelo base de Xiaomi para uso comercial.
- Riesgo de alucinación no cuantificado en la información disponible; no se han publicado evaluaciones de sesgo.
- Requiere exllamav3 v1.5.2 o superior y compilación desde fuente en aarch64; no hay soporte documentado para vLLM, llama.cpp u Ollama, lo que limita las opciones de despliegue.
- El drafter DFlash fue "reparado" por el autor de la cuantización; aunque se documenta que no afecta a la calidad porque el modelo objetivo verifica cada token, es un componente modificado respecto al original de Xiaomi.
- La capa 47 requiere un tratamiento especial de escala (`interm_div` de 128 en `up_proj`) por desbordamiento de fp16; cualquier re-cuantización debería replicarlo.

## Enlaces

- Hugging Face (esta cuantización): https://huggingface.co/benthecarman/MiMo-V2.6-Flash-RL-exl3
- Modelo base: https://huggingface.co/XiaomiMiMo/MiMo-V2.6-Flash-RL
- ExLlamaV3: https://github.com/turboderp-org/exllamav3
- TabbyAPI: https://github.com/theroyallab/tabbyAPI
- Repositorio de turboderp: https://github.com/turboderp
- Repositorio de vcruz305 (correcciones de build aarch64): https://github.com/vcruz305
- Repositorio de theroyallab: https://github.com/theroyallab
