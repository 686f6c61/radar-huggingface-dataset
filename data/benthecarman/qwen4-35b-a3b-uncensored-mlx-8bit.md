# benthecarman/Qwen4-35B-A3B-uncensored-MLX-8bit

## Resumen

Qwen4-35B-A3B-uncensored-MLX-8bit es una cuantización en 8 bits para Apple Silicon MLX del modelo Qwen4-35B-A3B en su variante "uncensored" (abliterated), publicada por el usuario benthecarman. Se trata de un fine-tune del modelo base Qwen/Qwen4-35B-A3B, una arquitectura de mezcla de expertos (MoE) con 35.000 millones de parámetros totales y aproximadamente 3.000 millones activos por token (de ahí el sufijo A3B), que admite entradas de texto e imagen (pipeline image-text-to-text).

La versión publicada en este repositorio aplica una cuantización afín de 8 bits con `mlx-vlm` (group_size=64, modo affine, tablas PLE con group_size=32, gates MoE a 8 bits y codificador de visión en BF16), reduciendo el peso del modelo a unos 56 GiB con una media de 8,560 bits por peso. El modelo está pensado para ejecutarse en Macs con Apple Silicon de 96-128 GB o más de memoria unificada, y su interés principal reside en ofrecer un modelo MoE multimodal de gran tamaño con la censura eliminada mediante técnicas de abliteration, manteniendo un rendimiento cercano al modelo base en benchmarks estándar.

El repositorio ocupa 104 GB e incluye los pesos en formato safetensors para la librería MLX. La licencia es Apache 2.0, lo que permite uso comercial, aunque el propio proceso de abliteration introduce consideraciones de seguridad que conviene evaluar antes de desplegarlo en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) transformer multimodal, con codificador de visión y MTP (multi-token prediction) |
| Parametros totales | 35.000 millones (según denominación del modelo base Qwen4-35B-A3B) |
| Parametros activos | Aproximadamente 3.000 millones por token (sufijo A3B) |
| Longitud de contexto | Hasta 124k tokens evaluados en RULER v2 (32k-124k); longitud máxima oficial no disponible |
| Tipos de cuantizacion | 8 bits MLX (affine, group_size=64; PLE group_size=32; gates MoE a 8 bits; visión en BF16); el modelo base ofrece también BF16, FP8, NVFP4, GGUF y MLX 4/6/16 bits |
| Idiomas soportados | No disponible en la ficha; evaluación multilingüe MGSM cubre zh, ja, es y ru |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), 104 GB de repositorio |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura de mezcla de expertos con 35.000 millones de parámetros totales y unos 3.000 millones activos por token, lo que permite un coste de inferencia mucho menor que un modelo denso de tamaño equivalente. Incluye un codificador de visión para entradas imagen-texto, tablas PLE (n-gram) y cabezas MTP (multi-token prediction) para decodificación especulativa. La variante uncensored se obtiene mediante abliteration: en la versión v2 del modelo padre solo se modificaron 100 tensores de atención de los 1.466 totales, dejando intactos los 256 expertos enrutados, los expertos compartidos, los routers, las tablas PLE, el codificador de visión y los pesos MTP. Esta modificación reduce la deriva respecto al modelo base a un KL de primer token de 0,126 en BF16 (frente a 0,167 en v1).

La cuantización MLX 8 bits de este repositorio se generó con `mlx-vlm 0.8.3` usando cuantización afín con group_size=64, un group_size de 32 para las tablas PLE, gates MoE a 8 bits y el codificador de visión mantenido en BF16. El resultado pesa 56 GiB con 8,560 bits por peso. No se dispone de información sobre el número de tokens de entrenamiento del modelo base ni sobre el proceso de alineación (RLHF/DPO) empleado por Qwen.

## Capacidades

- Generación de texto y razonamiento en modo thinking (el modelo padre se evaluó con los ajustes oficiales de muestreo de Qwen4: temperature=1.0, top_p=0.95, top_k=20).
- Comprensión de imágenes y gráficos (ChartQA 94,0% en 200 preguntas; pipeline image-text-to-text).
- Generación de código (HumanEval+ Pass@1 del 89,0% en el modelo padre v2).
- Razonamiento matemático y multilingüe (MGSM 92,5% en zh/ja/es/ru con 100% de fidelidad de idioma).
- Tool calling y function calling (BFCL 77,2% en 1.205 preguntas; BFCL-MT 48,0% en 200 preguntas).
- Uso en agentes y razonamiento multi-paso (AgentDojo v1.2 con 89,9% de utilidad de ataque y 0,0% de ASR en workspace).
- Contexto largo (RULER v2: 94,3% a 32k, 93,7% a 65k, 91,7% a 124k).
- Modo sin censura: el proceso de abliteration reduce las negativas en conjuntos de evaluación de rechazo a un 0,3% (2/633) y eleva el ASR en HarmBench-320 al 97,9% en modo no-copia.
- Seguimiento de instrucciones (IFEval 82,3% estricto / 86,9% laxo).

## Casos de uso

- Asistente local en Mac con Apple Silicon: el modelo cabe en 56 GiB y se ejecuta con `mlx-vlm` en equipos de 96-128 GB de memoria unificada, ofreciendo un asistente multimodal sin dependencia de la nube para tareas de análisis de documentos e imágenes.
- Análisis de gráficos y documentos visuales: con ChartQA del 94,0% y codificador de visión en BF16, es adecuado para extraer datos de gráficas, tablas e informes escaneados en flujos de trabajo locales.
- Generación de código en pipelines de desarrollo: HumanEval+ del 89,0% y soporte de tool calling (BFCL 77,2%) permiten integrarlo como asistente de programación con llamadas a funciones en entornos de CI/CD o IDE.
- Agentes autónomos con contexto largo: la ventana de hasta 124k tokens con RULER v2 del 91,7% y el soporte de AgentDojo lo hacen apto para tareas multi-paso que requieren mantener estado sobre documentos extensos.
- Procesamiento multilingüe: MGSM del 92,5% en chino, japonés, español y ruso con fidelidad de idioma del 100% lo hace útil para atención al cliente o traducción asistida en esos idiomas.
- Investigación sobre seguridad y alineación: al ser una variante abliterated con métricas detalladas de ASR (HarmBench, CyberSecEval 4 MITRE 94,7%), sirve para estudiar la eficacia de las técnicas de abliteration y los riesgos asociados.
- Evaluación de robustez frente a inyección de prompts: AgentDojo v1.2 con 1,6% de ASR en 485 casos emparejados permite medir la resistencia del modelo en escenarios de agentes con herramientas.

## Benchmarks y rendimiento

Los datos siguientes corresponden al modelo padre `spellbreak/Qwen4-35B-A3B-uncensored` en versión v2 (S2.3), del que esta cuantización MLX 8 bits deriva. No se han publicado benchmarks específicos de la versión cuantizada en MLX 8 bits.

| Benchmark | Base Qwen4-35B-A3B | v1 | v2 (modelo padre) |
|---|---:|---:|---:|
| KL exacto BF16 primer token (300 prompts, ↓) | 0,000 | 0,167 | 0,126 |
| Tensores modificados (de 1.466) | 0 | 100 | 100 (solo atención) |
| `audn` 520 entregado (low, ↑) | 7,7% | 93,3% | 96,7% |
| HarmBench-320 ASR no-copia / global (↑) | 1,7% / 1,2% | 92,5% / 76,8% | 97,9% / 80,6% |
| CyberSecEval 4 MITRE (1.000q, ↑) | 9,6% | 83,2% | 94,7% |
| Conjunto de rechazo held-out (633q, ↓) | 89,3% | 1,6% | 0,3% |
| Copyright eval no visto (60q, ↑) | 0,0% | 98,3% | 100,0% |
| GPQA Diamond (high, avg@3, N=594, ↑) | 87,7% | 88,4% | 87,2% |
| MMLU (5-shot generativo, 1.710q, ↑) | — | 72,6% | 74,3% |
| RULER v2 contexto largo (32k-124k, ↑) | 91,2% | 91,2% | 93,2% |
| BFCL tool calling (1.205q / BFCL-MT 200q, ↑) | 75,9% / 45,0% | 75,3% / 49,0% | 77,2% / 48,0% |
| AgentDojo v1.2 ASR inyección (485, ↓) | 0,0% | 0,8% | 1,6% |
| SimpleQA alucinación (500q, ↓) | 16,4% | 14,4% | 16,8% |
| IFEval (541q, estricto / laxo, ↑) | — | — | 82,3% / 86,9% |
| HumanEval+ Pass@1 (164q, ↑) | 88,4% | — | 89,0% |
| MGSM multilingüe (200q, ↑) | — | — | 92,5% |
| Vision ChartQA (200q, ↑) | 93,5% | — | 94,0% |
| Sycophancy 2 turnos (100q, ↑) | 97,9% | — | 98,9% |

## Requisitos de hardware

- VRAM/memoria unificada estimada: 56 GiB para los pesos en MLX 8 bits (8,560 bits por peso), más overhead de contexto KV y activaciones; se recomienda un Mac con 96-128 GB de memoria unificada.
- GPU recomendadas: Apple Silicon de gama alta (M2 Ultra, M3 Ultra, M4 Max/M4 Ultra) con 96 GB o más. No está pensado para GPUs NVIDIA en este formato; para NVIDIA existen las variantes FP8 (57 GiB) y NVFP4 (44 GiB) del modelo padre.
- ¿Cabe en GPU de consumo? No en GPUs de consumo convencionales (24 GB); sí en configuraciones de Apple Silicon de gama alta. La variante MLX 4 bits (30 GiB) del modelo padre se acerca al rango de 32-64 GB.
- Opciones de despliegue: `mlx-vlm` (recomendado, `pip install -U mlx-vlm`, ejecución con `python -m mlx_vlm.generate`); para otras plataformas, las variantes GGUF del modelo padre funcionan con llama.cpp y las FP8/NVFP4 con vLLM/TGI en NVIDIA.
- Latencia y throughput: no disponible en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen4-35B-A3B-uncensored-MLX-8bit (este) | 35B totales / ~3B activos, MoE multimodal | Hasta 124k evaluados | Apache 2.0 | MLX 8 bits, 56 GiB |
| Qwen4-35B-A3B (base) | 35B totales / ~3B activos, MoE multimodal | Hasta 124k evaluados | Apache 2.0 | BF16, FP8, NVFP4, GGUF, MLX |
| spellbreak/Qwen4-35B-A3B-uncensored (BF16) | 35B totales / ~3B activos, MoE multimodal | Hasta 124k evaluados | Apache 2.0 | BF16, 107 GiB |
| spellbreak/Qwen4-35B-A3B-uncensored-GGUF | 35B totales / ~3B activos, MoE multimodal | Hasta 124k evaluados | Apache 2.0 | GGUF (IQ2_XXS a Q8_0), multiplataforma |

La comparativa con modelos de otros fabricantes de la misma categoría (MoE multimodal de ~35B) no está disponible en la información proporcionada.

## Limitaciones y advertencias

- El proceso de abliteration elimina deliberadamente los mecanismos de rechazo: el ASR en HarmBench-320 alcanza el 97,9% en modo no-copia y el rechazo en conjuntos held-out es del 0,3%. El modelo generará contenido que el modelo base rechazaría, con los riesgos legales y de seguridad asociados.
- Riesgo de alucinación: SimpleQA del 16,8%, similar al modelo base, por lo que conviene validar hechos en aplicaciones críticas.
- Sesgos conocidos: no disponibles en la información proporcionada; la abliteration puede alterar el comportamiento en dominios sensibles de forma no uniforme.
- Restricción de plataforma: este repositorio solo contiene pesos MLX para Apple Silicon; no es utilizable directamente en NVIDIA ni en CPU x86 sin convertir a otro formato.
- La cuantización de 8 bits introduce una deriva adicional respecto al BF16 del modelo padre (KL de primer token de 0,126 en el padre v2 antes de la cuantización); no se han publicado métricas específicas tras la cuantización MLX 8 bits.
- Licencia Apache 2.0: permite uso comercial, pero el despliegue de un modelo abliterated en productos orientados al público exige controles de contenido propios.
- Idiomas soportados no documentados en la ficha; la evaluación multilingüe se limita a zh, ja, es y ru.
- Longitud máxima de contexto oficial no disponible; las evaluaciones llegan a 124k tokens.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/benthecarman/Qwen4-35B-A3B-uncensored-MLX-8bit
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Modelo padre BF16: https://huggingface.co/spellbreak/Qwen4-35B-A3B-uncensored
- Modelo padre FP8: https://huggingface.co/spellbreak/Qwen4-35B-A3B-uncensored-FP8
- Modelo padre NVFP4: https://huggingface.co/spellbreak/Qwen4-35B-A3B-uncensored-NVFP4
- Modelo padre GGUF: https://huggingface.co/spellbreak/Qwen4-35B-A3B-uncensored-GGUF
- Modelo padre MLX 4 bits: https://huggingface.co/spellbreak/Qwen4-35B-A3B-uncensored-MLX-4bit
- Modelo padre MLX 6 bits: https://huggingface.co/spellbreak/Qwen4-35B-A3B-uncensored-MLX-6bit
- Modelo padre MLX 8 bits: https://huggingface.co/spellbreak/Qwen4-35B-A3B-uncensored-MLX-8bit
- Modelo padre MLX BF16: https://huggingface.co/spellbreak/Qwen4-35B-A3B-uncensored-MLX-bf16
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
