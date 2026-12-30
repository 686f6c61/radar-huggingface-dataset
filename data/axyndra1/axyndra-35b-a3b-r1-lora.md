# axyndra1/Axyndra-35B-A3B-R1-LoRA

## Resumen

Axyndra-35B-A3B-R1-LoRA es un adaptador LoRA (PEFT) publicado por el usuario axyndra1 sobre el modelo base Qwen/Qwen4-35B-A3B-FP8, un modelo MoE de 35.000 millones de parametros totales y 3.000 millones activos (nomenclatura A3B) con arquitectura hibrida que combina atencion clasica y capas Gated DeltaNet. El adaptador se entrena con datos de razonamiento matematico de nvidia/OpenMathReasoning y open-r1/Mixture-of-Thoughts, con 200 pasos sobre 3.200 trazas y un total de 100 capas objetivo (q_proj, k_proj, v_proj, o_proj, in_proj_qkv y out_proj) con rango r=32 y alpha=64.

El autor lo presenta explicitamente como un "research artifact" sobre un "regime boundary": documenta de forma transparente donde el ajuste supervisado off-policy con trazas de DeepSeek-R1 deja de aportar mejoras. Segun la model card, el adaptador mejora la fluidez (perplejidad en WikiText-2 un 7,0 % menor), reduce la NLL de chat un 17,1 % y mejora MATH-500 y MBPP en modo think_2048, pero degrada ligeramente el razonamiento olimpiada en modo think_4096, porque el razonamiento nativo de Qwen4 ya es mas conciso y preciso que las trazas R1 fuera de politica.

Es relevante ahora porque ilustra un fenomeno tecnico poco documentado: la destilacion off-policy con trazas mas largas puede perjudicar a modelos base cuyo modo de razonamiento nativo es mas eficiente en tokens. El autor propone como siguiente linea el uso de Dual-LoRA Catalyzed Finetuning y RLVR on-policy en sandbox. El repositorio del adaptador ocupa 0,1 GB y se distribuye en formato safetensors.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre Qwen4-35B-A3B-FP8: MoE con atencion hibrida y capas Gated DeltaNet (100 capas objetivo) |
| Parametros totales | 35.000 millones en el modelo base (el adaptador es LoRA, r=32, alpha=64) |
| Parametros activos | 3.000 millones (modelo base, nomenclatura A3B) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | No disponible; el base se publica en FP8 y el adaptador en safetensors PEFT |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adapter_model.safetensors, PEFT) |

## Arquitectura y entrenamiento

El modelo base Qwen/Qwen4-35B-A3B-FP8 es un transformer de mezcla de expertos (MoE) con atencion hibrida: combina atencion clasica con capas Gated DeltaNet (GDN), segun los tags del repositorio. El adaptador LoRA aplica rango r=32 y alpha=64 sobre 100 capas repartidas entre q_proj, k_proj, v_proj, o_proj, in_proj_qkv y out_proj. El entrenamiento se realizo con un run identificado como PB-E005-SFT-35B-GB10, de 200 pasos y 3.200 trazas, con una norma de Frobenius del delta de pesos de 1,0454 y una KL media de 0,0305.

Los datos de entrenamiento provienen de nvidia/OpenMathReasoning y open-r1/Mixture-of-Thoughts, con trazas tipo DeepSeek-R1 y una longitud mediana declarada de 1.403 tokens. La evaluacion se hizo con HF Batched Eval en modo greedy y con post-procesado estricto tras la etiqueta think (se debe decodificar con skip_special_tokens=False y recortar manualmente <|im_end|> y <|endoftext|>, porque la etiqueta think tiene ID 248069 marcado como especial en Qwen4Tokenizer). El autor verifica un audit de fuga cero (overlap_count_after_filter=0) en todos los conjuntos de evaluacion y en 1.609 items sellados de confirmacion.

## Capacidades

- Generacion de texto en ingles con soporte de modo razonamiento (thinking) configurable mediante reasoning_effort en el chat template.
- Razonamiento matematico y resolucion de problemas, con mejoras declaradas en MATH-500 en modo think_2048.
- Generacion de codigo en Python, con evaluacion en MBPP y HumanEval.
- Integracion mediante PEFT y transformers con trust_remote_code=True.
- Uso como adaptador sobre el modelo base, sin necesidad de redistribuir pesos completos.
- Capacidad de reasoning multi-paso mediante las etiquetas think del modelo base.
- Diseno experimental para investigar la frontera de regimen (regime boundary) de la destilacion off-policy de R1.
- Compatibilidad con pipelines de evaluacion batched (HF Batched Eval) segun la card.

## Casos de uso

- Investigacion sobre destilacion de razonamiento: analizar en que condiciones la SFT off-policy con trazas R1 mejora o degrada un modelo base ya entrenado con RL. El adaptador sirve como referencia reproducible con run ID, hash SHA-256 del safetensors y auditoria de fuga.
- Evaluacion comparativa de modelos MoE hibridos: usar el adaptador en pipelines de benchmarking internos para medir como evolucionan MATH-500, MBPP y HumanEval en modo think_2048 frente al modelo base Qwen4-35B-A3B-FP8.
- Investigacion en tecnicas de adaptacion eficiente: el adaptador demuestra una configuracion LoRA r=32 sobre 100 capas con un coste de entrenamiento de 200 pasos y 3.200 trazas, reutilizable como plantilla para experimentos con Qwen4.
- Pruebas de reproduccion academica: los DOI y repositorios enlazados permiten reproducir el experimento con el ledger de codigo abierto en GitHub.
- Generacion de codigo en entornos controlados: el adaptador obtiene 97,1 % en HumanEval dev (35) y 96,0 % en MBPP dev (25), util para prototipos de generacion de funciones Python en un entorno experimental.
- Analisis de robustez en razonamiento avanzado: documenta la degradacion en problemas olimpiada (AIME 2024 y AMC 2023) en modo think_4096, lo que sirve para decidir si conviene evitar este adaptador cuando la carga es matematicas de competicion.
- Estudio de seguridad y trazabilidad: el audit zero-leakage y el SHA-256 declarado son utiles para verificar integridad en equipos de evaluacion de modelos.

## Benchmarks y rendimiento

Datos declarados por el autor (verificados=false) en la model card; todos los resultados son en modo greedy y comparan el base con el adaptador.

| Metrica | Base Qwen4-35B-A3B-FP8 | Adaptador | Delta |
|---|---:|---:|---:|
| Chat Retention NLL (↓) | 1,5340 | 1,2722 | -17,1 % |
| WikiText-2 PPL (↓, 4096 tok) | 12,21 | 11,35 | -7,0 % |
| think_2048 · MATH-500 dev (30) | 23/30 (76,7 %) | 24/30 (80,0 %) | +3,3 pp |
| think_2048 · MBPP (25) | 23/25 (92,0 %) | 24/25 (96,0 %) | +4,0 pp |
| think_2048 · HumanEval (35) | 34/35 (97,1 %) | 34/35 (97,1 %) | 0,0 pp |
| think_2048 · GSM8K (50) | 49/50 (98,0 %) | 48/50 (96,0 %) | -2,0 pp |
| think_2048 · AMC 2023 (40) | 33/40 (82,5 %) | 31/40 (77,5 %) | -5,0 pp |
| think_2048 · AIME 2024 (30) | 13/30 (43,3 %) | 11/30 (36,7 %) | -6,6 pp |
| think_4096 · MATH-500 dev (30) | 26/30 (86,7 %) | 25/30 (83,3 %) | -3,4 pp |
| think_4096 · AIME 2024 (30) | 20/30 (66,7 %) | 17/30 (56,7 %) | -10,0 pp |
| think_4096 · AMC 2023 (40) | 36/40 (90,0 %) | 34/40 (85,0 %) | -5,0 pp |

No se han publicado resultados de MMLU ni de otros benchmarks fuera de los anteriores.

## Requisitos de hardware

- No se indica VRAM especifica en la informacion proporcionada. El modelo base tiene 35.000 millones de parametros totales y 3.000 millones activos, lo que permite inferencia con activaciones de un modelo de ~35B denso pero computo de un ~3B activo.
- GPU recomendadas: no disponible en la informacion proporcionada; por el tamano del base se deduce que necesita GPU de datacenter (tipo A100/H100 con 80 GB) para FP8/BF16, aunque no es un dato declarado por el autor.
- Cabe en GPU de consumo: no disponible en la informacion proporcionada. Sin cuantizacion del base, 35B parametros no caben en GPU de consumo de 24 GB; con cuantizacion no consta soporte oficial.
- Opciones de despliegue: PEFT + transformers (el camino documentado en la card); vLLM, llama.cpp, Ollama o TGI no estan documentados para este adaptador.
- Latencia y throughput: no disponible en la informacion proporcionada.
- Adicional: el adaptador ocupa 0,1 GB; el coste real esta en cargar el base FP8 de Qwen4-35B-A3B.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Axyndra-35B-A3B-R1-LoRA (adaptador) | LoRA sobre 35B MoE / 3B activos | No disponible | MATH-500 80,0 % (think_2048), HumanEval 97,1 %, MBPP 96,0 %, WT2 PPL 11,35 | Apache 2.0 | Hugging Face (38 descargas) |
| Qwen/Qwen4-35B-A3B-FP8 (base) | 35B MoE / 3B activos | No disponible | MATH-500 76,7 % (think_2048), HumanEval 97,1 %, MBPP 92,0 %, WT2 PPL 12,21 | Apache 2.0 | Hugging Face |
| Axyndra-4B-R1 (hermano) | 4B | No disponible | No disponible | Apache 2.0 | Hugging Face (Axyndra-Research) |
| Axyndra-4B-R1-CatRLVR (hermano) | 4B | No disponible | No disponible | Apache 2.0 | Hugging Face (Axyndra-Research) |

## Limitaciones y advertencias

- El autor advierte de una regresion sistematica en razonamiento olimpiada en modo think_4096 (AIME 2024 cae 10,0 pp y AMC 2023 5,0 pp respecto al base). No es adecuado para matematicas de competicion sin validacion previa.
- No es un modelo independiente: requiere el base Qwen/Qwen4-35B-A3B-FP8 y PEFT para funcionar.
- Solo soporta ingles segun la etiqueta de idioma del repositorio; no hay declaracion de capacidades multilingues.
- El adaptador esta marcado como "research artifact": no es un modelo de produccion listo para uso comercial sin evaluacion adicional.
- Alucinacion y sesgos: no hay datos especificos; por ser un adaptador sobre Qwen4 hereda los del base.
- La evaluacion se hizo sobre muestras pequenas (25-50 items por conjunto) y con verificacion verificada=false en model-index, por lo que los numeros tienen alta varianza.
- Se debe tener cuidado al decodificar: la etiqueta think (ID 248069) es un token especial en Qwen4Tokenizer; si se usa skip_special_tokens=True se elimina silenciosamente y rompe el post-procesado.
- El autor declara que 1.609 items sellados no presentan solapamiento con los conjuntos de entrenamiento (overlap_count_after_filter=0), pero la auditoria no ha sido verificada de forma independiente.
- Licencia Apache 2.0: permite uso comercial, pero hereda las condiciones del base Qwen4.

## Enlaces

- Hugging Face: https://huggingface.co/axyndra1/Axyndra-35B-A3B-R1-LoRA
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B-FP8
- Paper #8 (Zenodo, DOI): https://doi.org/10.5281/zenodo.25585237
- Codigo y ledger: https://github.com/Axyndra-Research/axyndra-path-b
- Todos los modelos Path B: https://huggingface.co/Axyndra-Research
- Modelos hermanos: https://huggingface.co/Axyndra-Research/Axyndra-4B-R1 y https://huggingface.co/Axyndra-Research/Axyndra-4B-R1-CatRLVR
- Datasets referenciados: nvidia/OpenMathReasoning (https://huggingface.co/datasets/nvidia/OpenMathReasoning) y open-r1/Mixture-of-Thoughts (https://huggingface.co/datasets/open-r1/Mixture-of-Thoughts)
- Papers citados en los tags: arxiv:2612.34081 (Dual-LoRA Catalyzed Finetuning), arxiv:2106.09685 (LoRA), arxiv:2109.01903, arxiv:2203.05482, arxiv:2212.04089, arxiv:2310.14152, arxiv:2404.00228, arxiv:2402.03300, arxiv:2503.14476
