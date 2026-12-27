# axyndra1/Axyndra-35B-A3B-R1-LoRA

## Resumen

Axyndra-35B-A3B-R1-LoRA es un adaptador LoRA de tipo PEFT publicado por el usuario axyndra1 sobre el modelo base Qwen/Qwen4-35B-A3B-FP8. El modelo base es un transformer híbrido de tipo mixta (atención estándar más capas Gated DeltaNet) con arquitectura MoE de 35.000 millones de parámetros totales y 3.000 millones activos por token. El adaptador se entrena con datos de razonamiento matemático de OpenMathReasoning y Mixture-of-Thoughts para mejorar la fluidez y el rendimiento en tareas de matemáticas y código dentro de un régimen de pensamiento acotado (hasta 2048 tokens de razonamiento).

El autor lo presenta explícitamente como un artefacto de investigación cuyo objetivo es documentar la frontera de régimen («regime boundary») en la que el ajuste supervisado con trazas off-policy de DeepSeek-R1 deja de aportar mejoras. Los resultados declarados muestran ganancias en fluidez (perplejidad en WikiText-2 de 12,21 a 11,35), en NLL de chat (−17,1 %) y en MATH-500 dev y MBPP con presupuesto de pensamiento de 2048 tokens, pero regresiones en matemáticas de olimpiada con presupuesto de 4096 tokens, porque el razonamiento nativo de Qwen4 ya es más conciso y preciso que las trazas destiladas.

Su relevancia práctica es doble: por un lado, permite reducir considerablemente los requisitos de VRAM en producción al publicar únicamente el adaptador (0,1 GB) sobre un modelo base cuantizado en FP8; por otro lado, es un caso documentado de cómo el destilado off-policy puede degradar el razonamiento de modelos que ya tienen un modo de pensamiento bien calibrado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido MoE con capas de atención y Gated DeltaNet (GDN); adaptador LoRA (r=32, alpha=64) sobre 100 capas |
| Parametros totales | 35B en el modelo base (el adaptador LoRA añade un subconjunto reducido sobre los módulos q_proj, k_proj, v_proj, o_proj, in_proj_qkv y out_proj) |
| Parametros activos | 3B (modelo base MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Base en FP8; el adaptador se distribuye en safetensors sin cuantizar. Compatible con cuantización posterior del modelo base (no detallada) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (PEFT/LoRA) |
| Libreria | peft + transformers (trust_remote_code=True) |
| Tamaño del repositorio | 0,1 GB |
| Modelo base | Qwen/Qwen4-35B-A3B-FP8 |
| Datasets de entrenamiento | nvidia/OpenMathReasoning, open-r1/Mixture-of-Thoughts |
| Ejecución de entrenamiento | PB-E005-SFT-35B-GB10: 200 pasos, 3.200 trazas, delta_w_frob=1,0454, mean_kl=0,0305 |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen4-35B-A3B-FP8, un modelo MoE de 35B totales y 3B activos con una arquitectura híbrida que combina capas de atención clásica con capas Gated DeltaNet (GDN), una variante de attention linear recurrente. El adaptador LoRA se inserta en 100 capas del modelo base, con rango 32 y alpha 64, actualizando los módulos q_proj, k_proj, v_proj, o_proj, in_proj_qkv y out_proj. El entrenamiento se realizó en 200 pasos sobre 3.200 trazas procedentes de OpenMathReasoning y Mixture-of-Thoughts, con una divergencia KL media respecto al modelo base de 0,0305 y una norma de Frobenius del cambio de pesos de 1,0454.

El autor describe el entrenamiento como SFT off-policy con trazas destiladas de DeepSeek-R1 (longitud mediana de 1.403 tokens). Esta elección produce el efecto de frontera de régimen que documenta el trabajo: mejora la fluidez y algunas tareas con presupuesto de pensamiento corto (2048 tokens), pero diluye la precisión en problemas de olimpiada con presupuesto largo (4096 tokens), porque las trazas destiladas son más largas y menos precisas que el razonamiento nativo de Qwen4. El autor indica que las siguientes iteraciones (Paths C–D) emplearán Dual-LoRA Catalyzed Finetuning (arXiv:2612.34081) y RLVR con sandbox on-policy. Se realizó una auditoría de fuga de datos con `overlap_count_after_filter=0` sobre los conjuntos de evaluación y 1.609 ítems de confirmación sellados. El SHA-256 de `adapter_model.safetensors` es e49b2c119a98130c4156a9a94d25aebe52ee5690957718e4c5d124248dbb7142.

## Capacidades

- Generación de texto y razonamiento matemático en inglés, con modo de pensamiento configurable (`reasoning_effort="high"` y presupuestos de hasta 2048 tokens en las evaluaciones publicadas).
- Generación de código y resolución de problemas de programación (métricas publicadas en HumanEval y MBPP).
- Razonamiento multi-paso con etiquetas think, separando trazas de razonamiento y respuesta final.
- Ajuste sobre el tokenizador de Qwen4: la etiqueta de cierre think tiene ID 248069 y está marcada como especial, por lo que hay que decodificar con `skip_special_tokens=False` y eliminar manualmente `<|im_end|>` y `<|endoftext|>`.
- Compatible con `peft` + `transformers` con `trust_remote_code=True` y con `device_map="auto"`.
- No se documentan capacidades de visión, audio, tool calling ni agentes en la información disponible.

## Casos de uso

- Investigación sobre fronteras de régimen en destilado: el artefacto sirve para reproducir el efecto de saturación del SFT off-policy con trazas de R1 y comparar presupuestos de pensamiento de 2048 y 4096 tokens sobre el mismo modelo base.
- Evaluación de adaptadores LoRA sobre MoE híbridos: permite medir el impacto de un LoRA de rango 32 sobre 100 capas GDN más atención, con métricas de KL y norma de Frobenius del cambio de pesos como controles.
- Asistencia matemática con presupuesto de cómputo acotado: para problemas de nivel MATH-500 L3-L5 con un límite de 2048 tokens de razonamiento, el adaptador mejora la precisión del base en 3,3 puntos porcentuales.
- Generación de código en pipelines de evaluación: con Pass@1 del 96 % en MBPP y del 97,1 % en HumanEval en el subconjunto de desarrollo evaluado, puede usarse en tareas de generación de Python y validación de soluciones.
- Despliegue con VRAM reducida gracias al adaptador: al publicarse solo el adaptador (0,1 GB), se puede aplicar sobre el base FP8 en entornos con presupuesto de memoria ajustado sin duplicar artefactos.
- Ajuste de fluidez conversacional: la reducción del 17,1 % en NLL de retención de chat lo hace útil en asistentes de texto de dominio general en inglés donde se prioriza la fluidez sobre el razonamiento de competición.
- Estudios de reproducibilidad: el ledger público (axyndra-path-b) y el DOI de Zenodo permiten replicar el entrenamiento y verificar las métricas declaradas.

## Benchmarks y rendimiento

Datos declarados por el autor, aún no verificados (verified: false). Evaluación con decodificación greedy y, salvo indicación contraria, presupuesto `think_2048`.

| Metrica | Base Qwen4-35B-A3B-FP8 | Axyndra-35B-A3B-R1-LoRA | Delta |
|---|---:|---:|---:|
| Chat retention NLL (↓) | 1,5340 | 1,2722 | −17,1 % |
| WikiText-2 PPL (↓, 4096 tok) | 12,21 | 11,35 | −7,0 % |
| MATH-500 dev (30) · think_2048 | 76,7 % (23/30) | 80,0 % (24/30) | +3,3 pp |
| MBPP (25) · think_2048 | 92,0 % (23/25) | 96,0 % (24/25) | +4,0 pp |
| HumanEval (35) · think_2048 | 97,1 % (34/35) | 97,1 % (34/35) | 0,0 pp |
| GSM8K (50) · think_2048 | 98,0 % (49/50) | 96,0 % (48/50) | −2,0 pp |
| AMC 2023 (40) · think_2048 | 82,5 % (33/40) | 77,5 % (31/40) | −5,0 pp |
| AIME 2024 (30) · think_2048 | 43,3 % (13/30) | 36,7 % (11/30) | −6,6 pp |
| MATH-500 dev (30) · think_4096 | 86,7 % (26/30) | 83,3 % (25/30) | −3,4 pp |
| AIME 2024 (30) · think_4096 | 66,7 % (20/30) | 56,7 % (17/30) | −10,0 pp |
| AMC 2023 (40) · think_4096 | 90,0 % (36/40) | 85,0 % (34/40) | −5,0 pp |

## Requisitos de hardware

- VRAM estimada para el modelo base FP8 (35B totales, 3B activos): no disponible con cifra exacta; para referencia, un MoE de 35B en FP8 requiere aproximadamente entre 35 y 40 GB de VRAM si se cargan todos los pesos en memoria, más overhead de activaciones y KV cache.
- El adaptador en sí ocupa 0,1 GB y no altera los requisitos del modelo base.
- GPU recomendadas: no disponibles en la documentación proporcionada. Por tamaño del base, encajan GPUs de 40-80 GB (A100/H100); no se indica soporte explícito en GPU de consumo.
- No se documenta soporte en GPU de consumo (RTX 4090, 24 GB) para el base FP8 sin cuantización adicional.
- Opciones de despliegue: `peft` + `transformers` con `trust_remote_code=True` y `device_map="auto"`; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Axyndra-35B-A3B-R1-LoRA | 35B totales / 3B activos (adaptador sobre base Qwen4) | No disponible | MATH-500 dev think_2048: 80 %; HumanEval: 97,1 % (autor) | Apache 2.0 | Hugging Face (adapter) |
| Qwen/Qwen4-35B-A3B-FP8 (base) | 35B / 3B | No disponible | MATH-500 dev think_2048: 76,7 %; HumanEval: 97,1 % | No disponible en la info | Hugging Face |
| Axyndra-4B-R1 y familiares del mismo autor | 4B | No disponible | No disponible en la info | No disponible en la info | Hugging Face (Axyndra-Research) |

No se dispone de datos suficientes para comparar con alternativas de otros proveedores de MoE de tamaño similar; los datos de benchmarks de referencias externas no están incluidos en la información proporcionada.

## Limitaciones y advertencias

- Regresión en matemáticas de olimpiada con presupuesto de pensamiento de 4096 tokens: AIME 2024 cae 10,0 puntos porcentuales y AMC 2023 cae 5,0 puntos frente al base, por lo que el adaptador no se recomienda para tareas de competición con razonamiento largo.
- Regresiones también en GSM8K (−2,0 pp) y en MATH-500 y AMC con 2048 tokens; el beneficio del adaptador depende del presupuesto de pensamiento y del tipo de problema.
- Sesgo potencial derivado del entrenamiento exclusivamente con datasets matemáticos en inglés y con trazas destiladas de DeepSeek-R1; puede reducir la diversidad de estilos de razonamiento.
- Riesgo de alucinación no cuantificado; el modelo base ya tiene ese riesgo y el adaptador no aporta controles adicionales.
- Idioma restringido a inglés: no se documenta soporte multilingüe y no debe usarse en castellano sin evaluar previamente.
- Todos los resultados declarados tienen `verified: false` y provienen del propio autor; deben verificarse de forma independiente antes de decisiones de producción.
- Requires `trust_remote_code=True`, lo que implica confiar en código remoto del modelo base.
- Requiere gestionar manualmente las etiquetas especiales del tokenizador (`</think>` con ID 248069) para no perder trazas de razonamiento al decodificar.
- El artefacto es un adaptador LoRA: no es un modelo autónomo y depende de Qwen/Qwen4-35B-A3B-FP8.
- Licencia Apache 2.0 declarada para el adaptador; la licencia y términos de uso del modelo base deben consultarse por separado.
- Modelo con 21 descargas y 0 likes en el momento de la consulta: ecosistema mínimo y sin soporte comunitario comprobado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/axyndra1/Axyndra-35B-A3B-R1-LoRA
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B-FP8
- Preprint (Zenodo): https://doi.org/10.5281/zenodo.25585237
- Repositorio de código y ledger: https://github.com/Axyndra-Research/axyndra-path-b
- Organización Axyndra-Research en Hugging Face: https://huggingface.co/Axyndra-Research
- Modelos hermanos: https://huggingface.co/Axyndra-Research/Axyndra-4B-R1 · https://huggingface.co/Axyndra-Research/Axyndra-4B-R1-CatRLVR · https://huggingface.co/Axyndra-Research/Axyndra-4B-R1-Catalyzed
- Datasets: https://huggingface.co/datasets/nvidia/OpenMathReasoning · https://huggingface.co/datasets/open-r1/Mixture-of-Thoughts
- Referencia técnica: arXiv:2612.34081 (Dual-LoRA Catalyzed Finetuning)
