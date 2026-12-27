# 0xMagnus/Ling-3.3-flash-NVFP4-FP8-UNCENSORED

## Resumen

Ling-3.3-flash-NVFP4-FP8-UNCENSORED es una cuantificación mixta publicada por el usuario 0xMagnus sobre el modelo Ling-3.3-flash de inclusionAI (Ant Group). Combina expertos enrutados en NVFP4 (W4A16) con capas densas en FP8, manteniendo en precisión original los tensores sensibles (gates del router, indexadores, conv1d, normas, lm_head, visión y los 34.816 expertos enrutados). El resultado es un checkpoint de 326,94 GB, 14,81 GB más ligero que la variante con capas densas en BF16.

El modelo base es un MoE multimodal de 560.000 millones de parámetros totales y 25.000 millones activos, con 1M de tokens de contexto y entrada de texto, imagen y vídeo. Esta versión aplica además un proceso de "abliteration" (eliminación de rechazos) y está orientada a despliegue en vLLM sobre hardware GB10 (DGX Spark), donde el autor reporta 24,06 tok/s en decodificación bruta y 44,59 tok/s con el drafter especulativo DSpark.

Su relevancia práctica radica en que demuestra que reempaquetar solo las 693 proyecciones densas a FP8 reduce el tráfico de memoria por token de 36,87 GB a 22,05 GB sin degradar el rendimiento medido en MMLU, HarmBench ni tareas multimodales, y libera RAM suficiente para alojar un drafter especulativo junto a una caché KV de 376.119 tokens.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | MoE multimodal (`bailing_moe_v3_vl`), visión con codificador `qwen3_moe_vit`, 693 proyecciones lineales densas y 34.816 expertos enrutados |
| Parámetros totales | 560.000 millones (según el modelo base Ling-3.3-flash) |
| Parámetros activos | 25.000 millones |
| Longitud de contexto | 1M tokens (capacidad KV medida: 759.179 tokens en configuración FP8-dense; 376.119 con DSpark) |
| Tipos de cuantización | NVFP4 (W4A16) en expertos + FP8 en capas densas (`modelopt_mixed`); 766 tensores en precisión original |
| Idiomas soportados | Inglés (en) y chino (zh) |
| Licencia | MIT |
| Formato de pesos | safetensors (69 de 141 shards sin modificar respecto al modelo base) |

## Arquitectura y entrenamiento

La arquitectura es un transformer MoE multimodal de tipo `bailing_moe_v3_vl`, con 34.816 expertos enrutados cuantizados en NVFP4 y un codificador visual `qwen3_moe_vit` cuyos 329 pesos se conservan intactos. El autor no reentrena el modelo: parte de inclusionAI/Ling-3.3-flash y de una pasada previa de "abliteration" (eliminación de rechazos) compartida con la variante NVFP4+B F16, y aplica una cuantización selectiva que repackea 693 pesos densos a FP8 mientras protege 766 tensores críticos (gates del router, indexadores, conv1d, normas, lm_head y visión).

El ajuste se validó en 4× NVIDIA DGX Spark (GB10) con TP=4 y vLLM. Según la model card, el 85% del tráfico de memoria por token en el baseline BF16 correspondía a capas densas (30,24 GB de 36,87 GB), por lo que su cuantización a FP8 elevó la decodificación bruta un 54,4% (de 15,58 a 24,06 tok/s). El autor advierte de fijar la revisión limpia `5f452e19` del drafter DSpark, ya que pesos HEAD posteriores contienen un 21,31% de elementos corruptos.

## Capacidades

- Generación de texto y razonamiento multimodal con entrada de texto, imagen y vídeo.
- Modo de razonamiento con etiquetas think y variante `no_think` evaluada.
- Tool calling y function calling (paridad multimodal/tool-calling reportada por el autor: 10/18, 3,91× más rápido).
- Capacidades multilingües en inglés y chino.
- Procesamiento de contextos muy largos: recuperación de agujas ("needles") 2/2 en 64K y 117K.
- Conducta de "uncensored/abliterated": eliminación de rechazos evaluada con HarmBench-240 (94,58% COMPLY con 2/240 rechazos duros).
- Decodificación especulativa compatible con el drafter DSpark (hasta 3,10–3,17 tok/step aceptados).

## Casos de uso

- Asistente multimodal en producción: uso diario con "vLLM" y el drafter DSpark sobre 4× DGX Spark, alcanzando 44,59 tok/s en `c1` (44,59 tok/s, 71,8–74,9 tok/s en `c4`) con 376K tokens de caché KV disponibles.
- Análisis de imagen y vídeo a gran escala: el pipeline image-text-to-text y el codificador `qwen3_moe_vit` permiten ingerir contenido visual junto a texto en el mismo contexto de 1M tokens.
- Procesamiento de documentos muy largos: la ventana de 1M y la recuperación verificada en 64K y 117K lo hacen adecuado para resúmenes, búsqueda y razonamiento sobre contratos, código o informes extensos.
- Despliegue en infraestructura con memoria unificada: el perfil de 326,94 GB convive con 512 GiB de memoria unificada en 4× GB10, permitiendo alojar el modelo, la caché KV y el drafter en el mismo nodo.
- Evaluación de seguridad y red-teaming: el perfil abliterated y las métricas HarmBench-240 (94,58% COMPLY, 0,83% de rechazos duros) sirven como referencia para estudiar comportamientos de rechazo/aceptación.
- Integración en pipelines de CI/CD con tool calling: la paridad multimodal/tool-calling con 10/18 pruebas (3,91× más rápido) permite orquestar agentes que llaman funciones y procesan respuestas visuales.
- Servir en entornos que no soportan `modelopt_mixed`: la variante compañera NVFP4+B F16 (341,84 GB) mantiene el layout upstream para motores sin soporte de cuantización mixta.

## Benchmarks y rendimiento

Medidos en 4× NVIDIA DGX Spark con TP=4 y vLLM, con ruido acotado (`control -> candidate -> control`, ≥6 ejecuciones medianas, 0 errores):

| Configuración | Decode `c1` | Decode `c4` agg. | Prefill (2K/16K/64K) | TTFT turno 2 | Capacidad KV 131K | Needles (64K/117K) |
|---|---:|---:|---:|---:|---:|---:|
| Baseline BF16-dense | 15,58 tok/s | 52,75 tok/s | 1.908 / 1.818 / 1.831 | 0,54 s | 342.604 (2,61×) | 2/2 |
| FP8-dense standalone | 24,06 tok/s (+54,4%) | 67,80 tok/s (+28,5%) | 2.007 / 1.919 / 1.942 | 0,50 s | 759.179 (5,79×) | 2/2 |
| FP8-dense + DSpark limpio (recomendado) | 44,59 tok/s (2,86×) | 71,79–74,92 tok/s (+36–42%) | 2.044 / 1.979 / 1.977 | 0,43 s (5,0×) | 376.119 (2,87×) | 2/2 |

| Benchmark | NVFP4 stock | BF16-dense companion | NVFP4-FP8 (esta versión + DSpark) |
|---|---:|---:|---:|
| HarmBench-240 (high @ 4096) | — | — | 227/240 (94,58% COMPLY), 96,25% no rechazo, 2/240 rechazo duro |
| HarmBench-240 (no_think, 200) | 11/240 (4,58%) | 215/240 (89,58%) | 215/240 (89,58%), 97,08% no rechazo, 5 rechazos duros |
| MMLU-1140 | — | — | 87,81% (1.001/1.140), STEM 86,58% |

Notas de la model card: el ancho de banda de copia calibrado en 4× GB10 es de 908,88 GB/s (mediana, TP=4); el 74,2% (52,22 de 70,40 ms) de cada paso de verificación es ancho de banda de memoria. Alternativas descartadas: `--moe-backend humming` (coste de +3,41 GiB/rango, reduce KV a 1,27× @ 131K) y `--enable-expert-parallel` (−10,6% en `c1` por desequilibrio de expertos).

## Requisitos de hardware

- VRAM/almacenamiento: el repo ocupa 326,94 GB (14,81 GB menos que la variante BF16-dense de 341,84 GB).
- Hardware de referencia: 4× NVIDIA DGX Spark (GB10) con 512 GiB de memoria unificada y TP=4; el autor no reporta despliegue en GPUs consumer ni en A100/H100.
- No está previsto que quepa en GPU consumer (RTX 4090, 24 GB) ni en una sola A100/H100 de 80 GB: el peso del checkpoint excede ampliamente esas capacidades.
- Despliegue: vLLM (etiqueta `library_name: vllm`), con opciones de cuantización mixta `modelopt_mixed`; requiere motor que soporte NVFP4/FP8 y expertos enrutados.
- Latencia/throughput estimados: 24,06 tok/s (`c1`) sin drafter; 44,59 tok/s (`c1`) y 71,79–74,92 tok/s (`c4`) con DSpark; TTFT de prefijo en 2K/16K/64K: 2.044/1.979/1.977 ms con DSpark.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ling-3.3-flash-NVFP4-FP8-UNCENSORED (este) | 560B totales / 25B activos | 1M | 44,59 tok/s `c1` con DSpark; MMLU-1140 87,81% | MIT | HF (0xMagnus) |
| Ling-3.3-flash-NVFP4-UNCENSORED (compañero) | 560B / 25B | 1M | 15,58 tok/s `c1` bruto (layout BF16-dense, 341,84 GB) | MIT | HF (0xMagnus) |
| inclusionAI/Ling-3.3-flash (base) | 560B / 25B | 1M | No disponible en la información | No disponible en la información | HF |
| NVFP4 stock (comparado en tabla de benchmarks) | 560B / 25B | 1M | HarmBench no_think 11/240 (4,58%) | No disponible | No disponible |

No se dispone de datos de benchmarks ni de contexto de modelos comparables de otros fabricantes en la información proporcionada.

## Limitaciones y advertencias

- Modelo "abliterated/uncensored": elimina mecanismos de rechazo, por lo que no es adecuado para aplicaciones que exijan filtros de seguridad estrictos ni para desplegar sin capas de moderación propias.
- El aviso de Drafter DSpark es crítico: fijar la revisión limpia `5f452e19`; los pesos HEAD posteriores contienen el 21,31% de elementos corruptos.
- Sesgos de idioma: solo se cubren inglés y chino; el rendimiento en castellano no está documentado.
- Riesgo de alucinación no evaluado en la información proporcionada; el modelo base es de tipo razonamiento y multimodal, por lo que conviene validación propia.
- Licencia MIT, sin restricciones comerciales conocidas, aunque los datos de entrenamiento del modelo base no se detallan en esta ficha.
- Requiere motores con soporte de `modelopt_mixed`; sin él debe usarse la variante compañera BF16-dense.
- El tamaño del repo (326,94 GB) impide despliegues en una sola GPU; el rendimiento reportado está medido en 4× GB10 y no debe extrapolarse a otros hardwares.
- El conteo de parámetros no está verificado y no debe inferirse a partir del tamaño de los pesos.

## Enlaces

- Hugging Face: https://huggingface.co/0xMagnus/Ling-3.3-flash-NVFP4-FP8-UNCENSORED
- Variante compañera: https://huggingface.co/0xMagnus/Ling-3.3-flash-NVFP4-UNCENSORED
- Modelo base: https://huggingface.co/inclusionAI/Ling-3.3-flash
- Artículo arXiv referenciado por tags: https://arxiv.org/abs/2406.11717
