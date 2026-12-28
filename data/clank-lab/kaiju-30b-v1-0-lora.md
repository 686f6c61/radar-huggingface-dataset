# Clank-Lab/Kaiju-30B-v1.0-LoRA

## Resumen

Kaiju-30B v1.0 LoRA es un adaptador LoRA de ejecución (runtime LoRA) en formato GGUF distribuido por Clank-Lab, pensado para apilarse directamente sobre el modelo base `meta-models/Muse-Glimmer-1.5-30B` cuantizado en GGUF sin recalibrar los pesos. El adaptador pesa 90,14 MB, usa rango r = 8 y afecta a las proyecciones `v_proj`, `o_proj`, `gate_proj`, `up_proj` y `down_proj`, dejando intacta la torre de visión del modelo base, lo que permite mantener la modalidad image-text-to-text cuando esta está disponible en el base.

El problema que resuelve es la especialización en tool calling y código sin necesidad de redistribuir un modelo completo de 30B: se aplica mediante la opción `--lora` de `llama.cpp` sobre cuantizaciones existentes del base (QAD INT4 de Meta o GSQ-RCO IQ3_XXS de ISTA-DASLab) y conserva la calibración original y la decodificación rápida DFlash-2. Su relevancia actual es que propone una vía de ajuste ligero (aprox. 90 MB) para mejorar BFCL v4 y HumanEval+ en equipos de 12–24 GB de VRAM, con métricas publicadas por el autor y un estudio de ablación honesto sobre la significación estadística de las ganancias.

No se dispone de información sobre idiomas soportados más allá de los del modelo base, ni sobre la longitud de contexto entrenada del adaptador; el ejemplo de uso emplea `-c 8192`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA sobre modelo base multimodal image-text-to-text (GGUF runtime adapter); rango r = 8 en `v_proj / o_proj / gate_proj / up_proj / down_proj`; torre de visión sin cambios |
| Parametros totales | Adaptador: no disponible (90,14 MB de pesos); modelo base: no disponible (etiqueta "30B" en el nombre, recuento no verificado) |
| Parametros activos | No disponible (no se declara arquitectura MoE en la información proporcionada) |
| Longitud de contexto | No disponible para el adaptador; el ejemplo de uso configura 8192 tokens |
| Tipos de cuantizacion | Adaptador en GGUF; cuantizaciones compatibles del base: QAD INT4 (Q4_K, 14,6 GB) y GSQ-RCO IQ3_XXS (9,94–12,6 GB) |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (LoRA en GGUF, 90,14 MB) |

## Arquitectura y entrenamiento

El adaptador se ha entrenado sobre `meta-models/Muse-Glimmer-1.5-30B` con un procedimiento que el autor denomina `DFlash-2` on-policy y `Dr.GRPO` desacoplado, usando el dataset `Team-ACE/ToolACE`, más una regularización de divergencia KL inversa de vocabulario completo exacta con `kl_beta = 0.05` y una KL media final de 0,00276 tras 14 actualizaciones de KL ultrabaja. El objetivo de esa restricción es que el adaptador cambie poco el comportamiento del base y preserve tanto la calibración de las cuantizaciones QAD/GSQ como la decodificación especulativa DFlash-2.

Los módulos adaptados son las proyecciones de atención de valor y salida (`v_proj`, `o_proj`) y las tres proyecciones del bloque MLP (`gate_proj`, `up_proj`, `down_proj`), con rango 8. La torre de visión no se modifica, de modo que el pipeline `image-text-to-text` queda determinado por el modelo base. No hay información disponible sobre la composición detallada del dataset ToolACE, el número total de tokens de entrenamiento ni el esquema de atención del modelo base.

## Capacidades

- Tool calling y function calling: especialización principal del adaptador, evaluada con BFCL v4 (300 tareas).
- Generación de código: mejoras medidas en HumanEval+ (80 tareas).
- Razonamiento textual: MATH y MMLU-Pro dentro del conjunto de evaluación de razonamiento de texto no visto (80 tareas, 4096 de contexto).
- Modalidad image-text-to-text heredada del modelo base (la torre de visión no se entrena en el LoRA).
- Decodificación especulativa DFlash-2: compatible con el flujo de `llama-server` mediante `--spec-type draft-dflash`.
- Empaquetado con un modelo de decisión (gate) opcional `internlm/Sage-Decision-1.5-0.8B` en modo zero-shot con umbral 0,5, que el autor reporta como el origen de las ganancias estadísticamente significativas en BFCL.
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Agentes de tool calling en local: el adaptador se apila sobre el GGUF del base con `llama.cpp --lora` y mejora el desempeño en BFCL v4, por lo que sirve para asistentes que invocan APIs en equipos de 12–24 GB sin reentrenar el modelo completo.
- Asistentes de código en estación de trabajo: HumanEval+ pasa de 86,25% a 87,50% con el LoRA, lo que lo hace adecuado para autocompletado y generación de funciones en un servidor `llama-server` local con DFlash-2 activado.
- Enrutado de peticiones con gate: combinado con `internlm/Sage-Decision-1.5-0.8B` (umbral 0,5), el autor reporta +6,0 pp en BFCL v4 y más de 40% de reducción de latencia total, útil en proxies que deciden cuándo llamar a una herramienta.
- Despliegue en portátiles y GPUs de gama media: la variante IQ3_XXS de 9,94–12,6 GB cabe en Mac de 16 GB y GPUs Windows/Linux de 12–16 GB, permitiendo ejecutar un modelo de 30B con adaptador de herramientas.
- Pipelines de evaluación y comparación de adaptadores: el tamaño de 90 MB y la aplicación por `--lora` permiten intercambiar especializaciones sin duplicar el modelo base en disco.
- Prototipado de research sobre LoRA de bajo impacto: la KL media de 0,00276 y las 14 actualizaciones documentadas sirven como referencia reproducible para estudiar ajustes con deriva mínima respecto al base.
- Procesamiento multimodal local (image-text-to-text): al no tocar la torre de visión, puede usarse sobre el base para tareas que combinan imagen y texto cuando el base lo permita.

## Benchmarks y rendimiento

Datos publicados por el autor (NVIDIA L4, `llama-server` + DFlash-2, `reasoning_effort=low`):

| Benchmark | Stock Meta INT4 | Kaiju-30B v1.0 (Meta INT4 + LoRA) | Kaiju-30B + Sage 0.8B Gate |
|---|---:|---:|---:|
| BFCL v4 oficial (300 tareas) | 82,0% (246/300) | 82,7% (248/300; irrel 58%→64%) | 88,7% (266/300; p = 0,0009; -42,1% latencia) |
| BFCL v4 con IQ3_XXS compacto (300) | 82,0% (246/300) | 82,0% (246/300; irrel 58%→66%) | 88,3% (265/300; p = 0,00055; -40,5% latencia) |
| HumanEval+ (80 tareas) | 86,25% (69/80) | 87,50% (70/80; 59,0 tok/s) | — |
| Razonamiento de texto no visto (80 @ 4096) | 91,25% (73/80) | 91,25% (29/30 MATH, 44/50 MMLU-Pro) | — |
| Pooled solo (460 tareas públicas) | 84,35% (388/460) | 85,00% (391/460; 8W/5L) | — |

Nota del autor: las ganancias solo del LoRA no son estadísticamente significativas (p > 0,05); las ganancias significativas de BFCL aparecen al combinar el LoRA con el gate `Sage-Decision-1.5-0.8B`. El coste de aplicar `--lora` en runtime es de aproximadamente 15% de sobrecoste de decodificación (69,6 → 59,0 tok/s en HumanEval+ con DFlash-2).

## Requisitos de hardware

- Modelo base QAD INT4 (Q4_K) de 14,6 GB: tier de 24 GB de memoria unificada en Mac o GPU de 24 GB.
- Modelo base GSQ-RCO IQ3_XXS de 9,94–12,6 GB: Mac de 16 GB o GPU Windows/Linux de 12–16 GB.
- Adaptador LoRA: 90,14 MB adicionales, amortizables en memoria.
- GPU de referencia en las mediciones: NVIDIA L4.
- Despliegue: `llama.cpp` (`llama-server` con `--lora`, `--spec-type draft-dflash`, `--spec-draft-n-max 15`, `-ngl 999`, `-fa on`, `-c 8192`, `--jinja`). No se mencionan vLLM, TGI ni Ollama.
- Throughput reportado: 59,0 tok/s en HumanEval+ con DFlash-2 y LoRA activo (frente a 69,6 tok/s sin `--lora`, según la nota de caveats).
- Reducción de latencia total en BFCL: -42,1% (INT4) y -40,5% (IQ3_XXS) al añadir el gate Sage 0.8B.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento reportado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Kaiju-30B v1.0 LoRA | Adaptador 90,14 MB sobre base de 30B (no verificado) | No disponible (ejemplo: 8192) | BFCL v4 82,7% solo; 88,7% con gate; HumanEval+ 87,50% | Apache-2.0 | Hugging Face (Clank-Lab) |
| Stock Meta Muse-Glimmer-1.5-30B INT4 | 30B (según etiqueta del base) | No disponible | BFCL v4 82,0%; HumanEval+ 86,25%; razonamiento 91,25% | No disponible en la información proporcionada | Hugging Face (meta-models) |
| ISTA-DASLab GSQ-RCO IQ3_XXS | 30B (según etiqueta del base) | No disponible | BFCL v4 82,0% con el LoRA aplicado | Apache-2.0 | Hugging Face |
| internlm/Sage-Decision-1.5-0.8B (gate) | 0,8B | No disponible | Usado como gate zero-shot; +6,0 pp BFCL v4 con Kaiju | Apache-2.0 | Hugging Face |

No se dispone de datos de otros modelos comparables de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Las mejoras del LoRA por sí solo (sin gate) no son estadísticamente significativas (p > 0,05) y son de magnitud pequeña, consecuencia de una KL media de 0,00276 en 14 actualizaciones.
- `--lora` en runtime añade aproximadamente un 15% de sobrecoste de decodificación.
- Las cifras de BFCL dependen de la combinación con `internlm/Sage-Decision-1.5-0.8B` y de un umbral fijo de 0,5; no se han probado otros umbrales.
- Los benchmarks se han medido en una única configuración de hardware (NVIDIA L4) y con `reasoning_effort=low`; el rendimiento en otras GPUs y con esfuerzo de razonamiento mayor no está documentado.
- El adaptador no mejora la torre de visión; cualquier capacidad multimodal depende enteramente del modelo base.
- El recuento de parámetros del base está sin verificar según la propia plataforma; no deben inferirse requisitos de VRAM del nombre "30B".
- Los idiomas soportados no están documentados; no se garantiza cobertura multilingüe.
- Licencia Apache-2.0 en el adaptador, pero el uso comercial del conjunto depende también de los términos de las cuantizaciones del base (Meta y ISTA-DASLab), que deben verificarse por separado.
- Riesgo de alucinación en tool calling: el propio autor reporta un 64–66% en el indicador `irrel` de BFCL v4, por lo que conviene validar argumentos de herramientas en producción.
- Modelo con 0 descargas y 0 likes en el momento de la consulta: ecosistema y soporte comunitario inexistentes.
- La publicidad de resultados remite a un sitio externo (`clank.online/benchmarks`); la metodología no está incluida en la model card.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Clank-Lab/Kaiju-30B-v1.0-LoRA
- Benchmark y metodología del autor: https://clank.online/benchmarks
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-GGUF
- Dataset de entrenamiento: https://huggingface.co/datasets/Team-ACE/ToolACE
- Gate recomendado: https://huggingface.co/internlm/Sage-Decision-1.5-0.8B
