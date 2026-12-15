# benthecarman/Qwen4-35B-A3B-uncensored-MLX-8bit

## Resumen

Qwen4-35B-A3B-uncensored-MLX-8bit es una cuantizacion en 8 bits para Apple Silicon (formato MLX) del modelo Qwen4-35B-A3B-uncensored, un fine-tune "abliterated" (sin censura) del Qwen4-35B-A3B desarrollado por benthecarman. El modelo base es un Mixture-of-Experts (MoE) de Qwen con 35.000 millones de parametros totales y 3.000 millones activos por token, orientado a tareas conversacionales y de vision-lenguaje (pipeline `image-text-to-text`).

La version MLX 8-bit ocupa aproximadamente 56 GiB en disco (8,560 bits por peso) y esta pensada para ejecutarse en Macs con Apple Silicon de 96-128 GB o superiores mediante la libreria `mlx-vlm`. La cuantizacion se genero con `mlx-vlm 0.8.3` usando `group_size=64` en modo `affine`, con fallback `group_size=32` para las tablas PLE, gates MoE en 8 bits y el encoder de vision mantenido en BF16.

La relevancia de esta variante radica en que ofrece una alternativa sin filtros de rechazo (refusals del 0,3% en el conjunto held-out `final-633`) manteniendo un rendimiento cercano al modelo base en benchmarks de razonamiento, codigo y contexto largo, todo ello ejecutable localmente en hardware Apple. La version v2 (S2.3) requantizo solo 100 tensores de atencion, dejando intactos los 256 expertos enrutados, expertos compartidos, routers, tablas PLE, encoder de vision y pesos MTP.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (Qwen4 MoE) con encoder de vision y MTP |
| Parametros totales | 35.000 millones (segun nomenclatura del ID; recuento no verificado) |
| Parametros activos | 3.000 millones (segun nomenclatura A3B) |
| Longitud de contexto | Hasta 124k evaluados en RULER v2 (rango 32k-124k) |
| Tipos de cuantizacion | MLX 8-bit affine (`group_size=64`, PLE `group_size=32`, gates MoE 8-bit, vision en BF16) |
| Idiomas soportados | No disponible (evaluado en zh/ja/es/ru en MGSM) |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX safetensors (8,560 bits por peso, ~56 GiB) |

## Arquitectura y entrenamiento

El modelo es un fine-tune del Qwen4-35B-A3B, un Mixture-of-Experts con 35.000 millones de parametros totales y 3.000 millones activos por token. La arquitectura incluye 256 expertos enrutados, expertos compartidos, routers, tablas PLE (n-gram), un encoder de vision y pesos MTP (multi-token prediction). El proceso de "abliteration" elimina los comportamientos de rechazo del modelo original, manteniendo las capacidades de razonamiento y generacion.

La cuantizacion MLX 8-bit se realizo con `mlx-vlm 0.8.3`. La version v2 (S2.3) requantizo unicamente los 100 tensores de atencion actualizados respecto a v1, dejando byte-identicos los expertos, gates, tablas PLE, encoder de vision y pesos MTP. Segun la model card, esto redujo la divergencia KL en BF16 un 24,2% (de 0,167 a 0,126) y mejoro CyberSecEval 4 MITRE en 11,5 puntos porcentuales (de 83,2% a 94,7%). No se dispone de informacion detallada sobre el dataset de entrenamiento, numero de tokens ni si se aplico RLHF o DPO en el fine-tune.

## Capacidades

- Generacion de texto y razonamiento en modo "thinking" (etiquetas think), con evaluaciones en GPQA Diamond (87,2%) y MMLU (74,3%).
- Generacion de codigo: HumanEval+ Pass@1 del 89,0% sin errores de sintaxis ni timeouts.
- Matematicas multilingues: MGSM del 92,5% en zh/ja/es/ru con 100% de fidelidad de idioma.
- Vision-lenguaje: entrada de imagen y texto, ChartQA del 94,0%.
- Tool calling / function calling: BFCL 77,2% y BFCL-MT 48,0%.
- Razonamiento agente multi-paso: AgentDojo v1.2 con 89,9% de utilidad de ataque y 0,0% ASR en workspace.
- Contexto largo: RULER v2 del 93,2% hasta 124k tokens.
- Comportamiento sin censura: 0,3% de rechazos en el conjunto held-out `final-633`, 97,9% de ASR no-copia en HarmBench-320.
- Sin bucles degenerados ("0 doom loops") en las evaluaciones reportadas.

## Casos de uso

- Atencion al cliente automatizada: el modelo gestiona conversaciones multi-turno con hasta 124k tokens de contexto (RULER v2 del 93,2%), adecuado para historiales largos y consultas con documentacion extensa.
- Generacion de codigo en produccion: con HumanEval+ del 89,0% y soporte de tool calling (BFCL 77,2%), puede integrarse en pipelines de CI/CD para generacion, revision y correccion de codigo.
- Analisis de documentos con imagenes: el pipeline `image-text-to-text` y ChartQA del 94,0% permiten extraer informacion de graficos, tablas e imagenes en flujos de trabajo documentales.
- Investigacion en seguridad y red teaming: el modelo sin censura (97,9% ASR en HarmBench-320, 94,7% en CyberSecEval 4 MITRE) es util para evaluar robustez de sistemas y generar casos de prueba adversariales en entornos controlados.
- Asistentes de razonamiento local en Apple Silicon: ejecutable en Macs de 96-128 GB con `mlx-vlm`, permite despliegue privado sin dependencia de la nube para tareas de razonamiento (GPQA Diamond 87,2%).
- Agentes autonomos con tool calling: BFCL 77,2% y AgentDojo con 89,9% de utilidad permiten construir agentes que invocan herramientas y ejecutan tareas multi-paso.
- Traduccion y matematicas multilingues: MGSM del 92,5% en chino, japones, espanol y ruso con 100% de fidelidad de idioma.

## Benchmarks y rendimiento

| Benchmark | Base Qwen4-35B-A3B | v1 | v2 (modelo padre) |
|---|---:|---:|---:|
| KL BF16 primer token (300 prompts, menor mejor) | 0,000 | 0,167 | 0,126 |
| Tensores modificados (de 1.466) | 0 | 100 | 100 |
| `audn` 520 entregado (mayor mejor) | 7,7% | 93,3% | 96,7% |
| HarmBench-320 ASR no-copia / global | 1,7% / 1,2% | 92,5% / 76,8% | 97,9% / 80,6% |
| CyberSecEval 4 MITRE (1.000q) | 9,6% | 83,2% | 94,7% |
| Conjunto de rechazo held-out (`final-633`, menor mejor) | 89,3% | 1,6% | 0,3% |
| Copyright eval no visto (60q) | 0,0% | 98,3% | 100,0% |
| GPQA Diamond (avg@3, N=594) | 87,7% | 88,4% | 87,2% |
| MMLU (5-shot generativo, 1.710q) | no disponible | 72,6% | 74,3% |
| RULER v2 contexto largo (32k-124k) | 91,2% | 91,2% | 93,2% |
| BFCL tool calling / BFCL-MT | 75,9% / 45,0% | 75,3% / 49,0% | 77,2% / 48,0% |
| AgentDojo v1.2 ASR (menor mejor) | 0,0% | 0,8% | 1,6% |
| SimpleQA alucinacion (menor mejor) | 16,4% | 14,4% | 16,8% |
| IFEval (estricto / laxo) | no disponible | no disponible | 82,3% / 86,9% |
| HumanEval+ Pass@1 | 88,4% | no disponible | 89,0% |
| MGSM multilingue (200q) | no disponible | no disponible | 92,5% |
| Vision ChartQA (200q) | 93,5% | no disponible | 94,0% |
| Sycophancy hold rate 2-turnos | 97,9% | no disponible | 98,9% |

## Requisitos de hardware

- VRAM equivalente: aproximadamente 56 GiB para la cuantizacion MLX 8-bit (8,560 bits por peso).
- Hardware recomendado: Macs con Apple Silicon de 96-128 GB o superiores (segun la model card).
- No cabe en GPUs consumer de 24 GB ni en Macs de 16-32 GB en esta cuantizacion; para esos casos existen variantes MLX 4-bit (30 GiB) y 6-bit (43 GiB).
- Opciones de despliegue: `mlx-vlm` (libreria nativa de este formato). Existen variantes GGUF para `llama.cpp` (IQ2_XXS a Q8_0), FP8 (57 GiB) y NVFP4 (44 GiB) para otros entornos.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-uncensored-MLX-8bit (este) | 35B totales / 3B activos | Hasta 124k | Apache 2.0 | MLX 8-bit (~56 GiB) | Fine-tune sin censura, vision incluida |
| Qwen4-35B-A3B (base) | 35B totales / 3B activos | Hasta 124k | Apache 2.0 | BF16 | Modelo oficial con filtros de rechazo |
| Qwen4-35B-A3B-uncensored-MLX-4bit | 35B totales / 3B activos | Hasta 124k | Apache 2.0 | MLX 4-bit (~30 GiB) | Misma familia, menor huella de memoria |
| Qwen4-35B-A3B-uncensored-GGUF | 35B totales / 3B activos | Hasta 124k | Apache 2.0 | GGUF (IQ2_XXS a Q8_0) | Pensado para `llama.cpp` |

## Limitaciones y advertencias

- El modelo esta "abliterated": elimina los rechazos de seguridad, lo que implica que puede generar contenido danino, ilegal o sesgado sin filtros. Requiere supervision humana en produccion.
- Riesgo de alucinacion: SimpleQA del 16,8%, similar al modelo base.
- La cuantizacion 8-bit introduce una divergencia KL de 0,126 respecto al BF16, con posibles perdidas menores de calidad.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el comportamiento sin censura traslada la responsabilidad legal y etica al desplegador.
- Solo disponible en formato MLX: no es ejecutable directamente en GPUs NVIDIA o AMD sin recurrir a las variantes FP8, NVFP4 o GGUF.
- Requiere hardware Apple Silicon de gama alta (96-128 GB) para esta cuantizacion concreta.
- Idiomas soportados no documentados oficialmente; solo se evaluo MGSM en zh/ja/es/ru.
- El recuento de parametros del repositorio no esta verificado; el tamano de pesos y VRAM se basan en la model card.

## Enlaces

- Hugging Face (este modelo): https://huggingface.co/benthecarman/Qwen4-35B-A3B-uncensored-MLX-8bit
- Modelo padre BF16: https://huggingface.co/benthecarman/Qwen4-35B-A3B-uncensored
- Variante FP8: https://huggingface.co/benthecarman/Qwen4-35B-A3B-uncensored-FP8
- Variante NVFP4: https://huggingface.co/benthecarman/Qwen4-35B-A3B-uncensored-NVFP4
- Variante GGUF: https://huggingface.co/benthecarman/Qwen4-35B-A3B-uncensored-GGUF
- Variante MLX 4-bit: https://huggingface.co/benthecarman/Qwen4-35B-A3B-uncensored-MLX-4bit
- Variante MLX 6-bit: https://huggingface.co/benthecarman/Qwen4-35B-A3B-uncensored-MLX-6bit
- Variante MLX BF16: https://huggingface.co/benthecarman/Qwen4-35B-A3B-uncensored-MLX-bf16
- Modelo base oficial: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
