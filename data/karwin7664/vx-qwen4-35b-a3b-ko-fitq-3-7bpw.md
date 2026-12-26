# karwin7664/VX-Qwen4-35B-A3B-KO-FITQ-3.7bpw

## Resumen
VX-Qwen4-35B-A3B-KO-FITQ-3.7bpw es una cuantizacion GGUF nativa con esquema FITQ-128 de baja precision (3,7 bits por peso) del modelo base Qwen/Qwen4-35B-A3B, publicada por el autor karwin7664. El modelo conserva la arquitectura MoE del original (40 capas, dimension oculta 2048, 256 expertos enrutados con 8 activos mas 1 compartido) y anade una adaptacion al coreano mediante LoRA fusionada en las proyecciones densas Q8_0. El repositorio ocupa 30,0 GB e incluye un drafter MTP embebido para decodificacion especulativa.

Su relevancia practica radica en dos puntos: reduce el peso del modelo hasta ~18,5 GB en GPU mas 11,52 GB en RAM del sistema, permitiendo ejecutar un MoE de ~56.000 millones de parametros totales (unos 35.000 millones con la nomenclatura del modelo) en GPUs Volta como la Tesla V100 de 16 o 32 GB, y corrige la deriva de idioma que sufre el modelo al recibir prompts coreanos, con una reduccion de 87,7 veces en la probabilidad de fuga de tokens extranjeros (de 1,9206% a 0,0219%).

El modelo se distribuye bajo licencia Apache 2.0, soporta coreano, ingles y chino, y esta orientado exclusivamente a generacion de texto conversacional. Su uso requiere el motor especifico VoltaXceed (o el hub CUDAXceed), ya que emplea tipos de tensor GGUF propietarios (FITQ_T2 a FITQ_T5) no compatibles con llama.cpp estandar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE transformer (familia Qwen4, `qwen4exp`), 40 capas, H=2048, 256 expertos enrutados / 8 activos + 1 compartido, d.ff=512 |
| Parametros totales | ~56,38 mil millones (metadatos Hub: 56.376.690.560); el nombre "35B" sigue la convencion Qwen (probablemente parametros no-embedding) |
| Parametros activos | ~3B segun la denominacion A3B (dato exacto no disponible) |
| Longitud de contexto | no disponible (el vocabulario de drafter menciona 64K, no la ventana de contexto) |
| Tipos de cuantizacion | FITQ_T3P5 (FITQ-128, ~3,7 bpw) en gate/up/down; Q8_0 en proyecciones densas; IQ4_NL en expertos del drafter y shard PLE; BF16 en routers |
| Idiomas soportados | Coreano (ko), ingles (en), chino (zh); evaluacion adicional con japones |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (tipos nativos FITQ_T2..FITQ_T5, ids 58..63) |

## Arquitectura y entrenamiento
El modelo hereda la arquitectura MoE de Qwen/Qwen4-35B-A3B: 40 capas con dimension oculta 2048, 256 expertos enrutados con 8 activos por token mas un experto compartido, y dimension de feed-forward de 512 por experto. Sobre esta base, el autor aplica una cuantizacion FITQ-128 sin calibracion (receta "zero-imatrix"): los tensores gate/up/down se codifican en FITQ_T3P5, las proyecciones densas en Q8_0 con una LoRA coreana (magnitud m=0,15) fusionada, y los routers se mantienen en BF16. Segun la model card, los routers alcanzan un SQNR de 19,19 dB.

La adaptacion al coreano de la LoRA reduce la probabilidad de fuga de tokens extranjeros de 1,9206% a 0,0219%, y combinada con el modo `--lang-guard auto` de VoltaXceed reduce las fugas CJK a 0 sobre 15 en el conjunto `komix15` sin afectar prompts en chino/japones ni respuestas JSON/GBNF. El repositorio incluye tambien la capa MTP oficial del 7 de diciembre de 2026 (`blk.40`) como drafter especulativo, con vocabulario de borrador de 64K que preserva Hangul (`qwen4_ko_vocab64k_ids.txt`), y un shard PLE en IQ4_NL residente en RAM (11,52 GB). No se especifican datos de entrenamiento originales (tokens, composicion, RLHF/DPO) del modelo base en la informacion disponible, ni tampoco si la quantizacion FITQ implico entrenamiento adicional mas alla de la LoRA coreana.

## Capacidades
- Generacion de texto conversacional multi-turno en coreano, ingles y chino, con especial atencion a la calidad en coreano gracias a la LoRA fusionada.
- Razonamiento especulativo acelerado mediante drafter MTP embebido (capa `blk.40`) y drafter auxiliar opcional `Qwen4-35B-A3B-KO-DMTP-v3` (770 MiB) con taps `attn_mix` en capas L20/24/28/32/36.
- Salidas estructuradas compatibles con JSON y GBNF (grammar-constrained generation) sin afectacion por la guarda de idioma.
- Capacidad de mitigacion de fuga de idioma (`--lang-guard auto` en VoltaXceed).
- No se documentan en la informacion disponible capacidades de vision, audio, tool calling/function calling ni comportamiento agentico.
- Modelo de solo texto (pipeline text-generation); no hay modo "thinking" documentado.

## Casos de uso
- Atencion al cliente en coreano: el modelo gestiona conversaciones multi-turno en coreano con baja tasa de fuga a otros idiomas (0,0219% frente a 1,9206% sin adaptacion), lo que lo hace adecuado para asistencia automatizada en mercados coreano-parlantes sin riesgo apreciable de mezclar chino o ingles.
- Servicio de chat bilingue ko/en/zh en produccion: la licencia Apache 2.0 y los pesos GGUF permiten desplegar el modelo en infraestructura propia sin restricciones de uso comercial, atendiendo consultas en los tres idiomas soportados.
- Generacion estructurada de JSON: la compatibilidad con GBNF y la preservacion de salidas JSON pese a la guarda de idioma permiten usarlo en pipelines de extraccion de datos o generacion de respuestas estrictamente formuladas.
- Despliegue en infraestructura Volta existente: el peso de ~18,5 GB en GPU mas 11,52 GB en RAM hace viable servir un MoE de gran tamano en una sola Tesla V100-32GB o en configuraciones de 2x o 4x V100-16GB sin adquirir Ampere o superiores.
- Aceleracion de inferencia con decodificacion especulativa: el drafter MTP embebido y el drafter auxiliar opcional DMTP-v3 (770 MiB, en una segunda V100) permiten reducir latencia de decodificacion autoregrada en servidores con GPUs Volta ociosas.
- Evaluacion comparativa de calidad de cuantizaciones: los datos de KL frente a KO-Q8_0 (KL medio 0,12514, mediana 0,02938, argmax 88,52% sobre 4.946 posiciones) permiten analizar el equilibrio entre ahorro de memoria y fidelidad al modelo de referencia en entornos academicos.
- Generacion de texto en aplicaciones con presupuesto de memoria estricto: al residir parte del modelo (shard PLE IQ4_NL) en RAM, puede integrarse en servidores con GPUs modestas pero con 12 GB o mas de memoria del sistema disponibles.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. Los unicos datos cuantitativos reportados son de fidelidad frente al variante KO-Q8_0 del mismo autor:

| Metrica | Valor | Detalle |
|---|---|---|
| KL_mean (teacher-forced) | 0,12514 (IC 95%: [0,1105, 0,1400]) | N=27 prompts (`bench12 + komix15`), n_pos=4.946, bootstrap 10.000 remuestreos |
| KL_med | 0,02938 | — |
| p95 KL | 0,50508 | — |
| Argmax agreement | 88,52% (4.378/4.946) | — |
| Fuga de tokens extranjeros | 0,0219% vs 1,9206% | Reduccion de 87,7x con LoRA coreana m=0,15 |
| Fugaz CJK con `--lang-guard auto` | 0/15 en `komix15` | — |
| SQNR de routers BF16 | 19,19 / 19,19 dB | — |

## Requisitos de hardware
- VRAM estimada: ~18,50 GB en GPU (nucleo cuantizado FITQ) mas 11,52 GB de RAM del sistema para el shard PLE IQ4_NL; el modelo completo no cabe integramente en la GPU.
- GPUs recomendadas segun la model card: 1x Tesla V100-32GB, 2x V100-16GB o 4x V100-16GB (se indica "0 misses" en estas configuraciones). El drafter auxiliar DMTP-v3 opcional requiere una Tesla V100 adicional.
- Compatibilidad con consumer GPUs: no se documenta; el motor VoltaXceed apunta a `sm_70` (Volta) y el ecosistema Xceed cubre tambien `sm_80/86`, `sm_75`, `sm_89`, `sm_100a/120a/121a`. No hay datos concretos sobre GTX/RTX de consumo.
- Opciones de despliegue: VoltaXceed (motor nativo Volta, soporte PR #7 / PR #8+), CUDAXceed como hub unificado, y forks por arquitectura (AmpereXceed, TuringXceed, AdaXceed, BlackwellXceed). No es compatible con llama.cpp estandar por usar tipos GGUF FITQ_T2..FITQ_T5 (ids 58..63); para llama.cpp se ofrece la variante `karwin7664/VX-Qwen4-35B-A3B-KO-Q8_0`.
- Latencia y throughput estimados: no disponible. La modelo card cita la decodificacion especulativa (MTP embebido + DMTP-v3) como mecanismo de aceleracion pero sin cifras concretas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion/formatos | Licencia | Ecosistema de inferencia |
|---|---|---|---|---|---|
| VX-Qwen4-35B-A3B-KO-FITQ-3.7bpw | ~56,4B totales (A3B MoE) | no disponible | FITQ-128 3,7 bpw, GGUF propietario | Apache 2.0 | VoltaXceed / CUDAXceed (obligatorio) |
| Qwen/Qwen4-35B-A3B (base) | ~56,4B totales (A3B MoE) | no disponible | safetensors originales | Apache 2.0 | vLLM/SGLang/llama.cpp (segun disponibilidad del base) |
| VX-Qwen4-35B-A3B-KO-Q8_0 | ~56,4B totales (A3B MoE) | no disponible | Q8_0 GGUF estandar | Apache 2.0 | llama.cpp y compatibles |
| Qwen4-35B-A3B-KO-DMTP-v3 (drafter auxiliar) | 770 MiB | n/a | drafter especulativo | no indicada | VoltaXceed |

Los datos exactos de rendimiento comparativo entre estas variantes no estan disponibles salvo las metricas de fidelidad KL reportadas frente a KO-Q8_0.

## Limitaciones y advertencias
- Riesgo de alucinacion: no se documentan evaluaciones factuales formales (MMLU, TruthfulQA); el modelo es una cuantizacion de baja precision, con una perdida de fidelidad medida (KL medio 0,125; argmax 88,52%) que puede afectar tareas sensibles a precision numerica o factual.
- Restriccion de infraestructura: requiere obligatoriamente VoltaXceed (PR #7 / PR #8+) o un fork compatible; no funciona con llama.cpp estandar ni con la mayoria de stacks (vLLM, TGI, Ollama) que no soportan los tipos GGUF FITQ_T2..T5.
- Requisitos de memoria: no cabe enteramente en GPU; necesita 11,52 GB de RAM del host para el shard PLE, lo que complica contenedores o entornos con memoria del host limitada.
- Dependencia de dos GPUs para el drafter auxiliar: la aceleracion maxima con DMTP-v3 exige una segunda V100 dedicada.
- Alcance linguistico: solo coreano, ingles y chino; la guarda de idioma y la LoRA estan afinadas para coreano. Comportamiento en otros idiomas no esta documentado.
- Calibracion zero-imatrix: la cuantizacion FITQ-128 se hace sin imatrix, lo que, segun el autor, mantiene la receta reproducible pero no garantiza optimalidad para todas las distribuciones de datos de usuario.
- Capacidades ausentes: no hay soporte documentado de vision, audio, tool calling, agentes multi-paso ni modo de razonamiento explicito.
- Licencia Apache 2.0 permite uso comercial; sin embargo, los derechos sobre el modelo base Qwen4-35B-A3B deben verificarse por separado (se asume Apache 2.0 segun la etiqueta del repo).
- Buenas practicas de produccion: verificar con datos propios las tasas de fuga de idioma y la calidad de salidas estructuradas antes de desplegar en clientes finales; la adaptacion coreana esta evaluada sobre 15 prompts en `komix15` y 27 prompts en total, muestra pequena.

## Enlaces
- Hugging Face: https://huggingface.co/karwin7664/VX-Qwen4-35B-A3B-KO-FITQ-3.7bpw
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Variante Q8_0 compatible con llama.cpp: https://huggingface.co/karwin7664/VX-Qwen4-35B-A3B-KO-Q8_0
- Drafter auxiliar DMTP-v3: https://huggingface.co/karwin7664/Qwen4-35B-A3B-KO-DMTP-v3
- Hub CUDAXceed: https://github.com/wjsghk7664/CUDAXceed
- Forks por arquitectura: https://github.com/wjsghk7664/AmpereXceed , https://github.com/wjsghk7664/VoltaXceed , https://github.com/wjsghk7664/TuringXceed , https://github.com/wjsghk7664/AdaXceed , https://github.com/wjsghk7664/BlackwellXceed
- Herramienta de cuantizacion fitq-Volta: https://github.com/wjsghk7664/fitq-Volta
- Simulador de setup GPU: https://wjsghk7664.github.io/CUDAXceed/
- Discusiones y benchmarks: https://github.com/wjsghk7664/CUDAXceed/discussions
- X (Twitter): https://x.com/CudaXceed
- Patrocinio: https://github.com/sponsors/wjsghk7664
