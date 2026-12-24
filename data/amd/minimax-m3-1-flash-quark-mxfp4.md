# amd/MiniMax-M3.1-Flash-Quark-MXFP4

## Resumen

MiniMax-M3.1-Flash-Quark-MXFP4 es una versión cuantizada del modelo multimodal MiniMax-M3.1-Flash, publicada por AMD dentro de su línea de trabajo con AMD-Quark para el ecosistema de aceleradores Instinct. La arquitectura declarada en la model card es `MiniMaxM3SparseForConditionalGeneration`, con entradas de texto, imagen y vídeo y salida de texto, y un total de aproximadamente 220.491 millones de parámetros según los metadatos del Hub.

La principal novedad es la cuantización: los pesos y activaciones de los expertos enrutados (routed experts) se han convertido de NVFP4 a OCP MXFP4 estático en pesos y dinámico en activaciones, manteniendo el resto de capas (atención, visión, gate, expertos compartidos, capas densas iniciales y `dspark`) en la precisión del modelo base. El objetivo es reducir huella de memoria y facilitar el despliegue en GPUs AMD MI350/MI355 con ROCm 7.2.3 y motores vLLM o SGLang.

La relevancia actual del modelo radica en que permite ejecutar un MoE multimodal de más de 220.000 millones de parámetros en un nodo de 4 GPUs con cuantización de bajo ancho de bits y decodificación especulativa DSPARK, con una pérdida de calidad muy contenida frente al modelo base en los benchmarks reportados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MiniMaxM3SparseForConditionalGeneration (MoE disperso multimodal) |
| Parametros totales | 220.490.854.016 (~220,5 B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | MXFP4 (OCP) estático en pesos y dinámico en activaciones de routed experts; resto de capas en la precisión del modelo base |
| Idiomas soportados | no disponible |
| Licencia | minimax-community (otros términos; `LICENSE`) |
| Formato de pesos | safetensors (custom_code) |

## Arquitectura y entrenamiento

El modelo hereda del base MiniMaxAI/MiniMax-M3.1-Flash una arquitectura de tipo MoE disperso con componente de visión y vídeo (`minimax_m3_vl`), identificada en el código como `MiniMaxM3SparseForConditionalGeneration`. La model card no desglosa número de capas, dimensiones ocultas, número de expertos ni ratio de activación, por lo que esos datos figuran como no disponibles.

La variante de AMD no modifica el entrenamiento: es una cuantización post-entrenamiento ejecutada con AMD-Quark. El esquema `mxfp4` se aplica exclusivamente a los expertos enrutados (`block_sparse_moe`), excluyendo explícitamente `lm_head`, `vision_tower`, `multi_modal_projector`, `patch_merge_mlp`, capas `self_attn`, el `gate` de MoE, las tres primeras capas MLP densas (`layers.[0-2].mlp`), los expertos compartidos y el componente `dspark`. Además, el proceso parte de pesos ya cuantizados en NVFP4 (`--file2file_quantization`), de ahí la conversión NVFP4 a MXFP4 descrita en la model card. El modelo incluye un componente auxiliar `dspark` para decodificación especulativa con 7 tokens simples en la configuración de vLLM sugerida.

## Capacidades

- Generación de texto a partir de texto, imagen y vídeo; la salida es siempre texto.
- Alcance multimodal: evaluación en MMMU Pro tanto en formato estándar como en variante de visión.
- Razonamiento y matemáticas de competición: evaluado en GSM8K, AIME26 y GPQA Diamond.
- Generación y resolución de problemas de código: SciCode (subproblemas) y DeepSWE.
- Tool calling: los servidores de referencia activan `--tool-call-parser minimax_m3` (vLLM) y `--tool-call-parser minimax-m3` (SGLang).
- Modo de razonamiento: los parsers `minimax_m3` y `minimax-m3` extraen el razonamiento, y las evaluaciones usan `thinking_mode: enabled` vía `chat_template_kwargs`; la model card menciona etiquetas think pero no describe su formato.
- Larga recuperación de contexto: abordado mediante el benchmark AA-LCR, sin cifras de ventana publicadas en la card.
- Decodificación especulativa integrada con DSPARK (`num_speculative_tokens: 7` en vLLM) y verificación por bloques en SGLang.
- Agentes y flujos de múltiples pasos en entornos de ingeniería de software, medido con DeepSWE y mini-SWE-agent.

## Casos de uso

- Investigación multimodal en AMD Instinct: el modelo se distribuye listo para ROCm 7.2.3 y MI350/MI355, con recetas de vLLM y SGLang, lo que permite levantar un servicio compatible con OpenAI sobre 4 GPUs sin reentrenar ni reconvertir los pesos.
- Evaluación comparativa de cuantización: al mantener el resto de capas en precisión original, sirve para aislar el impacto de MXFP4 en los expertos; la tabla de evaluación recoge la comparación directa frente al base en nueve benchmarks.
- Razonamiento matemático en producción: GSM8K 4-shot en 96,90 y AIME26 mean@16 en 93,75 lo sitúan como candidato para asistencia matemática con razonamiento encadenado en modo think.
- Resolución de preguntas científicas de nivel doctoral: GPQA Diamond mean@8 en 87,63, con reintentos, es útil en pipelines de QA científica donde se puede promediar entre muestras.
- Agentes de ingeniería de software: integración con mini-SWE-agent y parsing de tool calls para tareas de reparación y edición de repositorios; DeepSWE mean@3 baja a 69,62 frente a 73,45 del base, por lo que el margen de pérdida debe tenerse en cuenta.
- Análisis de documentos técnicos con imágenes y diagramas: MMMU Pro estándar 79,13 y variante visión 77,57 habilitan lectura de gráficos, tablas y figuras en informes.
- Seguimiento de instrucciones complejas en aplicaciones de chat y extracción: IFBench mean@5 en 52,87, ligeramente por encima del base.
- Procesamiento de vídeo en búsqueda y resumen: la arquitectura acepta vídeo como entrada (aunque la card no reporta benchmarks específicos de vídeo).

## Benchmarks y rendimiento

| Benchmark | MiniMax-M3.1-Flash | Quark-MXFP4 (este modelo) |
|---|---|---|
| GSM8K (4-shot) | 97,20 | 96,90 |
| GPQA Diamond (mean@8) | 87,69 | 87,63 |
| AIME26 (mean@16) | 93,54 | 93,75 |
| MMMU Pro, standard (mean@1) | 79,19 | 79,13 |
| MMMU Pro, vision (mean@1) | 76,99 | 77,57 |
| SciCode, subproblem (mean@8) | 48,11 | 49,27 |
| AA-LCR (mean@16) | 76,75 | 77,00 |
| IFBench (mean@5) | 50,53 | 52,87 |
| DeepSWE (mean@3) | 73,45 | 69,62 |

Notas de la evaluación: los benchmarks se ejecutaron con vLLM y EvalScope 1.14.1; DeepSWE se evaluó de forma separada con Pier 0.3.1 y mini-SWE-agent 2.4.5. La propia card advierte de que los resultados pueden variar entre ejecuciones. La única degradación clara del modelo cuantizado frente al base es DeepSWE (3,83 puntos menos), mientras que el resto de métricas se mantiene o mejora ligeramente dentro del ruido.

## Requisitos de hardware

- Hardware objetivo declarado: AMD MI350/MI355, con ROCm 7.2.3, PyTorch 2.13.0, Transformers 5.19.0 y Linux.
- Aritmética MXFP4 en los expertos enrutados, que es donde se concentra la mayor parte de los 220,5 B de parámetros; el resto de capas conserva la precisión del base.
- Tamaño del repositorio: 239,5 GB, dato consistente con pesos MXFP4 combinados con componentes sin cuantizar (visión, atención, capas densas, `dspark`).
- Configuración de referencia: `--tensor-parallel-size 4` tanto en vLLM como en SGLang; no se publican cifras de VRAM ni de número mínimo de GPU más allá de ese paralelismo.
- Motores de inferencia soportados: vLLM y SGLang, ambos con kernel AITER (`VLLM_ROCM_USE_AITER=1` / `SGLANG_USE_AITER=1`). La imagen Docker recomendada es `vllm/vllm-openai-rocm:minimax-m31-flash`.
- Parámetros relevantes de vLLM en la receta: `--block-size 128`, `--disable-hybrid-kv-cache-manager`, `--kv-cache-dtype nvfp4` (o `fp8` en el ejemplo base) y `--attention-config '{"indexer_kv_dtype": "nvfp4", "indexer_decode_cp": true}'`.
- Parámetros relevantes de SGLang: `--chunked-prefill-size 32768`, `--max-running-requests 128`, `--mem-fraction-static 0.8`, `--tokenizer-worker-num 8`.
- Decodificación especulativa: DSPARK con 7 tokens especulativos y backend de atención `FLASHINFER_TS` en vLLM; `--speculative-use-block-verification` en SGLang.
- Latencia y throughput: no se publican métricas en la model card. Que el repositorio se distribuya con soporte de especulación y paralelismo tensorial 4 implica que el despliegue esperado es multi-GPU; no se indica compatibilidad con consumidores ni con CUDA.

## Comparativa con modelos similares

| Modelo | Parámetros | Cuantización | Licencia | Hardware objetivo | Notas |
|---|---|---|---|---|---|
| MiniMaxAI/MiniMax-M3.1-Flash | ~220,5 B (este modelo es su base) | Precisión nativa del base (incluye expertos en NVFP4) | minimax-community | No especificado en esta búsqueda | Referencia de calidad: mejor DeepSWE (73,45 frente a 69,62), resto de benchmarks equivalente |
| amd/Minimax-M3.1-Flash-Quark-MXFP4 (este) | ~220,5 B | MXFP4 en routed experts | minimax-community | AMD MI350/MI355, ROCm | ~239,5 GB de repo; recetas vLLM/SGLang con AITER |
| Otros modelos comparables de mismo rango | no disponible | no disponible | no disponible | no disponible | No se dispone de información de terceros en esta búsqueda |

La única comparación objetiva disponible es la del propio modelo cuantizado frente a su base, ya recogida en la tabla de benchmarks.

## Limitaciones y advertencias

- La cuantización MXFP4 de los expertos degrada notablemente el resultado en DeepSWE (69,62 frente a 73,45 del base), un benchmark directamente relacionado con agentes de código; conviene validar esta tarea en el dominio propio antes de producción.
- Resto de capas (atención, visión, `lm_head`, gate y expertos compartidos) permanecen en precisión alta, por lo que el ahorro de memoria es parcial y el repo sigue ocupando 239,5 GB.
- El modelo exige el código personalizado (`custom_code`, trust-remote-code) de la arquitectura `minimax_m3_vl` y versiones muy recientes (Transformers 5.19.0, PyTorch 2.13.0, ROCm 7.2.3); las combinaciones de software fuera de esas versiones no están soportadas de forma declarada.
- La configuración de inferencia es delicada: los ejemplos usan `--disable-hybrid-kv-cache-manager`, AITER y backends específicos (`FLASHINFER_TS`, `aiter`); desviarse de la receta puede cambiar tanto el rendimiento como la calidad.
- Licencia `minimax-community` (campo `license: other` con `license_name` propio): no es una licencia open source estándar y las condiciones de uso comercial deben revisarse en el archivo `LICENSE` antes de desplegar.
- Idiomas soportados no declarados; no hay garantías explícitas de calidad multilingüe.
- Sesgos: no se publica ningún análisis de sesgos, filtros de contenido ni proceso de alineación (RLHF/DPO) en la información disponible.
- Riesgo de alucinación no cuantificado; el modo de razonamiento y las puntuaciones mean@k indican que los resultados se obtienen con múltiples muestras y temperatura 1,0, lo que no equivale al rendimiento de una única pasada determinista en producción.
- La evaluación se lanzó con presupuestos muy altos (`max_tokens` de 200.000 en GPQA y AIME26), lo que puede no ser viable en un servicio real con límites de coste y latencia.
- El modelo trabaja sobre pesos ya cuantizados en NVFP4 en origen; los resultados de esta ficha solo aplican a esa cadena de conversión concreta (Quark, `--file2file_quantization`, lista de exclusiones indicada).

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/amd/MiniMax-M3.1-Flash-Quark-MXFP4
- Modelo base: https://huggingface.co/MiniMaxAI/MiniMax-M3.1-Flash
- AMD-Quark (documentación): https://quark.docs.amd.com/latest/index.html
- Receta de vLLM: https://recipes.vllm.ai/MiniMaxAI/MiniMax-M3.1-Flash?hardware=mi355x&variant=mxfp4
- Recetas generales de vLLM: https://recipes.vllm.ai/
- Cookbook de SGLang para MiniMax-M3.1: https://docs.sglang.io/cookbook/autoregressive/MiniMax/MiniMax-M3.1
- Licencia: archivo `LICENSE` dentro del repositorio del modelo
