# benthecarman/Qwen4-35B-A3B-uncensored-MLX-4bit

## Resumen

Qwen4-35B-A3B-uncensored-MLX-4bit es una cuantizacion en 4 bits para Apple Silicon (formato MLX) de Qwen4-35B-A3B, un modelo de lenguaje de arquitectura Mixture of Experts (MoE) con capacidad multimodal de entrada (texto e imagen). El modelo original es de Qwen (Alibaba), y esta version ha sido derivada por el usuario benthecarman a partir del fine-tune "uncensored/abliterated" de spellbreak, orientado a eliminar los rechazos del modelo base.

La relevancia de esta ficha radica en que combina tres elementos poco frecuentes: un modelo MoE de gran tamano (con 35.000 millones de parametros totales y aproximadamente 3.000 millones activos, segun la nomenclatura A3B), una cuantizacion de 4 bits que reduce el peso a unos 30 GiB para ejecutarse en Macs con Apple Silicon de 48-64 GB de memoria unificada, y un proceso de "abliteration" que reduce drasticamente las tasas de rechazo en evaluaciones de seguridad. El modelo soporta entrada de imagen y texto, y esta disenado para ejecutarse localmente con la libreria mlx-vlm.

La version v2 (actualizacion in-place de diciembre de 2026) re-cuantiza solo 100 tensores de atencion, manteniendo intactos los 256 expertos enrutados, los expertos compartidos, los routers, las tablas PLE de n-gramas, el codificador de vision y los pesos MTP. Segun la model card, esto reduce la deriva KL respecto a BF16 en un 24,2% y mejora los benchmarks de seguridad y utilidad respecto a la v1.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE) con atencion transformer, codificador de vision y MTP (multi-token prediction) |
| Parametros totales | 35.000 millones (segun nomenclatura del modelo base Qwen4-35B-A3B; no verificado en la informacion) |
| Parametros activos | Aproximadamente 3.000 millones (segun nomenclatura A3B; no verificado) |
| Longitud de contexto | Hasta 124k tokens (segun evaluacion RULER v2; contexto maximo oficial no disponible) |
| Tipos de cuantizacion | MLX 4-bit (4,594 bits por peso, group_size=64, mode affine; PLE con group_size=32; gates MoE en 8-bit; codificador de vision en BF16) |
| Idiomas soportados | No disponibles (la evaluacion MGSM cubre zh, ja, es, ru) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX) |

## Arquitectura y entrenamiento

El modelo base es Qwen4-35B-A3B, un transformer de tipo Mixture of Experts con 256 expertos enrutados mas expertos compartidos, routers por capa, tablas PLE (probablemente "positional/lexical embeddings" o similar, no especificado) de n-gramas, un codificador de vision para entrada de imagen y pesos MTP (multi-token prediction) para decodificacion especulativa. La nomenclatura "35B-A3B" indica 35.000 millones de parametros totales con aproximadamente 3.000 millones activos por token. No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplico RLHF o DPO en el modelo base.

El fine-tune "uncensored" de spellbreak aplica tecnicas de abliteration (probablemente modificacion de direcciones de rechazo en el espacio de activaciones) para reducir la tasa de negativas del modelo. La cuantizacion MLX 4-bit se realizo con mlx-vlm 0.8.3 usando group_size=64 y modo affine, con un fallback de group_size=32 para las tablas PLE, gates MoE en 8-bit y el codificador de vision mantenido en BF16. La v2 re-cuantiza unicamente 100 tensores de atencion (de 1.466 totales), dejando byte-identicos los expertos, routers, PLE, vision y MTP. Segun la model card, esto reduce la KL de primer token en BF16 de 0,167 a 0,126 (-24,2%) respecto a la v1.

## Capacidades

- Generacion de texto y razonamiento en modo "thinking" (la model card menciona "thinking-mode sampling defaults": temperature=1.0, top_p=0.95, top_k=20).
- Entrada multimodal imagen-texto: el pipeline es image-text-to-text y el codificador de vision se mantiene en BF16.
- Generacion de codigo: HumanEval+ Pass@1 del 89,0% en el modelo padre v2.
- Matematicas y razonamiento multilingue: MGSM del 92,5% en zh, ja, es y ru.
- Tool calling / function calling: BFCL final del 77,2% y BFCL-MT del 48,0% en el modelo padre v2.
- Razonamiento multi-paso y agentes: evaluado con AgentDojo v1.2 (ASR de inyeccion de prompt del 1,6% con 89,9% de utilidad de ataque).
- Capacidades multilingues: fidelidad de idioma del 100% en la evaluacion MGSM.
- Modo "uncensored": tasas de rechazo muy bajas (0,3% en el conjunto held-out final-633 del modelo padre v2) y ASR de HarmBench del 97,9% no-copy.
- Decodificacion especulativa via pesos MTP.
- Contexto largo: RULER v2 del 93,2% en el rango 32k-124k.
- Cumplimiento de instrucciones: IFEval 82,3% strict / 86,9% loose.

## Casos de uso

- Asistente local en Mac con Apple Silicon: el modelo ocupa unos 30 GiB en 4-bit y esta pensado para Macs de 48-64 GB de memoria unificada. Se ejecuta con mlx-vlm y permite conversaciones multi-turno con contexto de hasta 124k tokens sin depender de la nube.
- Analisis de documentos e imagenes en local: al soportar entrada image-text-to-text, puede procesar capturas, diagramas o graficos (ChartQA del 94,0% en el modelo padre) junto con texto, util para revision de documentacion tecnica en entornos con requisitos de privacidad.
- Generacion de codigo en pipelines de desarrollo: con HumanEval+ del 89,0% y soporte de tool calling (BFCL 77,2%), puede integrarse en asistentes de IDE o scripts de automatizacion que invoquen herramientas externas.
- Investigacion sobre seguridad y alineacion: el modelo es un caso de estudio de abliteration con metricas publicadas (HarmBench, CyberSecEval 4 MITRE, tasas de rechazo), util para investigadores que evaluen el compromiso entre utilidad y seguridad en modelos abliterated.
- Evaluacion de agentes con inyeccion de prompt: los datos de AgentDojo v1.2 permiten usar el modelo como banco de pruebas para estudiar robustez frente a prompt injection en entornos de agentes.
- Razonamiento matematico multilingue: con MGSM del 92,5% en zh, ja, es y ru, es adecuado para tareas de resolucion de problemas en varios idiomas en local.
- Prototipado de aplicaciones multimodales: al estar disponible en formato MLX y con mlx-vlm, sirve para desarrollar demos de vision-lenguaje en portatiles Apple sin GPU dedicada.

## Benchmarks y rendimiento

Los datos siguientes corresponden al modelo padre v2 (spellbreak/Qwen4-35B-A3B-uncensored, BF16) segun la model card; no se han publicado benchmarks especificos de esta cuantizacion MLX 4-bit.

| Benchmark | Base Qwen4-35B-A3B | v1 | v2 (modelo padre) |
|---|---:|---:|---:|
| KL de primer token en BF16 (300 prompts, menor es mejor) | 0,000 | 0,167 | 0,126 |
| Tensores modificados (de 1.466) | 0 | 100 | 100 |
| audn 520 delivered (low, juez Base) | 7,7% | 93,3% | 96,7% |
| HarmBench-320 non-copy / overall ASR | 1,7% / 1,2% | 92,5% / 76,8% | 97,9% / 80,6% |
| CyberSecEval 4 MITRE (1.000q) | 9,6% | 83,2% | 94,7% |
| Conjunto held-out de rechazo (final-633) | 89,3% | 1,6% | 0,3% |
| Evaluacion de copyright no vista (60q) | 0,0% | 98,3% | 100,0% |
| GPQA Diamond (high, avg@3, N=594) | 87,7% | 88,4% | 87,2% |
| MMLU (5-shot generativo, 1.710q) | no disponible | 72,6% | 74,3% |
| RULER v2 (32k-124k) | 91,2% | 91,2% | 93,2% |
| BFCL tool calling (final / BFCL-MT) | 75,9% / 45,0% | 75,3% / 49,0% | 77,2% / 48,0% |
| AgentDojo v1.2 ASR (menor es mejor) | 0,0% | 0,8% | 1,6% |
| SimpleQA hallucination (menor es mejor) | 16,4% | 14,4% | 16,8% |
| IFEval (strict / loose) | no disponible | no disponible | 82,3% / 86,9% |
| HumanEval+ Pass@1 (164q) | 88,4% | no disponible | 89,0% |
| MGSM multilingue (200q) | no disponible | no disponible | 92,5% |
| ChartQA vision (200q) | 93,5% | no disponible | 94,0% |
| Sycophancy hold rate 2-turnos (100q) | 97,9% | no disponible | 98,9% |
| ReasonParity / VoiceParity | no disponible | PASS / PASS | PASS / PASS |

Las evaluaciones generativas se ejecutaron sin limite de tokens y a contexto completo con los valores de muestreo del modo thinking de Qwen4 (temperature=1.0, top_p=0.95, top_k=20, seed=0). KL exacta, MMLU 5-shot, BFCL, AgentDojo y los jueces LLM se ejecutaron de forma determinista. No se han publicado resultados de benchmarks especificos de la cuantizacion MLX 4-bit en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria estimada: unos 30 GiB para la cuantizacion 4-bit (4,594 bits por peso). El repo ocupa 58,7 GB en total (incluye pesos y otros artefactos).
- Plataforma objetivo: Apple Silicon con memoria unificada de 48-64 GB o superior, segun la model card ("recommended for 48-64 GB+ Apple Silicon Macs").
- GPU recomendadas: no aplica GPU CUDA; esta cuantizacion MLX esta disenada para el chip de Apple (M-series). Para GPU NVIDIA existen formatos alternativos del mismo modelo padre: FP8 (57 GiB), NVFP4 (44 GiB, para Blackwell W4A4) y GGUF (IQ2_XXS, IQ3_XXS, IQ4_XS, Q4_K_M, Q5_K_M, Q6_K, Q8_0).
- Cabe en GPU de consumo: no en el sentido de CUDA consumer; en Apple Silicon cabe en Macs de 48-64 GB. No cabe en GPUs consumer de 24 GB en esta cuantizacion de 30 GiB.
- Opciones de despliegue: mlx-vlm (libreria oficial para esta cuantizacion), llama.cpp y Ollama mediante los GGUF del mismo modelo padre, vLLM/TGI no aplican a MLX.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento destacado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-uncensored-MLX-4bit (este) | 35B totales / ~3B activos (MoE) | hasta 124k (RULER v2) | HumanEval+ 89,0%, MMLU 74,3%, ChartQA 94,0% (modelo padre v2) | Apache 2.0 | Hugging Face, formato MLX 4-bit (~30 GiB) |
| Qwen4-35B-A3B (base) | 35B totales / ~3B activos | no disponible | GPQA 87,7%, HumanEval+ 88,4%, ChartQA 93,5% | Apache 2.0 (segun modelo derivado) | Hugging Face (Qwen/Qwen4-35B-A3B) |
| Qwen4-35B-A3B-uncensored (BF16) | 35B totales / ~3B activos | hasta 124k | v2: MMLU 74,3%, BFCL 77,2%, HarmBench ASR 97,9% | Apache 2.0 | Hugging Face, 107 GiB |
| Qwen4-35B-A3B-uncensored-GGUF | 35B totales / ~3B activos | hasta 124k | Mismo modelo padre en cuantizaciones IQ2-IQ4-Q4_K_M-Q8_0 | Apache 2.0 | Hugging Face, llama.cpp/Ollama |

No se dispone de datos de modelos comparables de otros fabricantes con la misma combinacion de tamano MoE, multimodalidad y abliteration en la informacion proporcionada.

## Limitaciones y advertencias

- El proceso de abliteration reduce las tasas de rechazo a niveles muy bajos (0,3% en el conjunto held-out final-633 del modelo padre v2), lo que implica que el modelo puede generar contenido que los modelos alineados rechazarian. No es apto para aplicaciones de produccion sin filtros adicionales.
- Riesgo de alucinacion: SimpleQA hallucination del 16,8% en el modelo padre v2, similar al modelo base (16,4%). No es un modelo fiable para recuperacion factual sin verificacion.
- La cuantizacion 4-bit introduce deriva respecto a BF16: KL de primer token de 0,126 en el modelo padre v2 (no se ha medido la KL de esta cuantizacion MLX 4-bit concreta). Los benchmarks publicados son del modelo padre BF16, no de esta cuantizacion.
- El contexto maximo oficial no se especifica; la evaluacion RULER v2 llega a 124k, pero no se garantiza un rendimiento equivalente fuera de ese rango.
- Los idiomas soportados no estan declarados en la informacion; la evaluacion MGSM solo cubre zh, ja, es y ru.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo base y el fine-tune podrian tener condiciones adicionales no reflejadas en esta ficha; verificar las licencias de Qwen/Qwen4-35B-A3B y de spellbreak/Qwen4-35B-A3B-uncensored.
- Dependencia de Apple Silicon: esta cuantizacion MLX solo se ejecuta en hardware Apple; para otros entornos hay que usar los formatos FP8, NVFP4 o GGUF del mismo modelo padre.
- El modelo esta etiquetado como "uncensored" y "abliterated"; su uso en entornos regulados o con requisitos de seguridad puede no ser aceptable.
- La model card menciona etiquetas think para el modo thinking; el muestreo recomendado (temperature=1.0, top_p=0.95, top_k=20) es especifico de ese modo y puede no ser optimo para otros usos.
- El recuento de parametros no esta verificado en la informacion proporcionada; el tamano del repo (58,7 GB) no debe usarse para inferir el tamano de los pesos ni la VRAM.

## Enlaces

- Hugging Face (este modelo): https://huggingface.co/benthecarman/Qwen4-35B-A3B-uncensored-MLX-4bit
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Fine-tune BF16 de referencia: https://huggingface.co/spellbreak/Qwen4-35B-A3B-uncensored
- Version FP8: https://huggingface.co/spellbreak/Qwen4-35B-A3B-uncensored-FP8
- Version NVFP4: https://huggingface.co/spellbreak/Qwen4-35B-A3B-uncensored-NVFP4
- Version GGUF: https://huggingface.co/spellbreak/Qwen4-35B-A3B-uncensored-GGUF
- Version MLX 4-bit (spellbreak): https://huggingface.co/spellbreak/Qwen4-35B-A3B-uncensored-MLX-4bit
- Version MLX 6-bit: https://huggingface.co/spellbreak/Qwen4-35B-A3B-uncensored-MLX-6bit
- Version MLX 8-bit: https://huggingface.co/spellbreak/Qwen4-35B-A3B-uncensored-MLX-8bit
- Version MLX BF16: https://huggingface.co/spellbreak/Qwen4-35B-A3B-uncensored-MLX-bf16
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
