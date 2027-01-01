# centillex/Qwen4-35B-A3B-Cyber-TH-GGUF

## Resumen
Qwen4-35B-A3B-Cyber-TH-GGUF es una cuantizacion GGUF del modelo MoE Qwen4-35B-A3B de Qwen, especializada en ciberseguridad (red-teaming, analisis de vulnerabilidades y CTI) y con una reparacion especifica del tailandes. Lo publica el usuario centillex en Hugging Face el 29 de diciembre de 2026, partiendo de las builds de unsloth (formato dinamico v3.5) y de la variante Cyber de sergiogmn. La modificacion se aplica mediante "Weight-Space Programming" con la herramienta Wisp (v3.8/v3.8.1) sin descenso de gradiente ni epochs de fine-tuning.

El modelo resuelve dos problemas concretos: el comportamiento de rechazo reducido necesario para investigacion autorizada en seguridad, y los fallos de generacion en escritura tailandesa (caracteres pegados, bucles y mezcla de alfabetos extranjeros). Segun la model card, la build recomendada `UD-Q4_K_XL` combina el LoRA Cyber ya horneado en precisiones Q5_K/Q6_K/Q8_0 con el parche Wisp, manteniendo el tamano exacto de los ficheros originales y sin coste adicional en tiempo de ejecucion.

Es relevante porque demuestra un flujo de modificacion de pesos sobre GGUF cuantizados que no degrada benchmarks: la card reporta mejoras en LiveCodeBench clean (75,0% frente a 62,5%), CyberMetric (90,6%) y CTIBench MCQ (75,2%), con 99,74% de texto tailandes limpio en el suite `full` de 500 prompts.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (Mixture of Experts) con soporte multimodal image-text-to-text y MTP (multi-token prediction) |
| Parametros totales | 55.518.065.792 (segun metadatos del Hub; el nombre comercial indica 35B) |
| Parametros activos | 3B (indicado por el sufijo A3B del nombre) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF: UD-Q4_K_XL (Unsloth Dynamic v3.5, con tensores internos Q5_K, Q6_K y Q8_0) y Q4_K_M; shard engram en IQ4_NL; parches Rank-5 en F32 |
| Idiomas soportados | th, en, es, zh |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento
El modelo base es Qwen4-35B-A3B, un transformer de tipo Mixture of Experts con 55.518.065.792 parametros totales y 3B activos por token, segun el nombre y los metadatos del Hub. La variante Cyber parte de `sergiogmn/Qwen4-35B-A3B-Cyber`, que incorpora un LoRA de ciberseguridad con comportamiento de rechazo reducido. La build `UD-Q4_K_XL` se construye sobre `unsloth/Qwen4-35B-A3B-GGUF` (Dynamic v3.5 del 28 de diciembre, con MTP incluido), donde los 84 objetivos del LoRA Cyber estan en Q8_0 (56 tensores), Q6_K (20) y Q5_K (8), sin re-cuantizacion a 4 bits.

La innovacion tecnica es el uso de Wisp Weight-Space Programming (`qwen4_thai_v38.wisp`, `--budget 0`): un parche selectivo de filas de `output.weight` (100.596 filas bit-exactas en la build UD-Q4_K_XL, 102.549 en Q4_K_M) con parches Rank-5 en F32 de 4,8 MB. No hay descenso de gradiente, ni epochs de fine-tuning, ni sobrecoste en inferencia; los tamanos de fichero coinciden byte a byte con los originales. La model card no detalla el numero de tokens de entrenamiento del modelo base ni la composicion del dataset.

## Capacidades
- Generacion de texto conversacional en tailandes, ingles, espanol y chino.
- Razonamiento y analisis de ciberseguridad: MITRE ATT&CK, CyberMetric, CTIBench (MCQ y mapeo CVE a CWE), red-teaming autorizado e inteligencia de amenazas.
- Generacion de codigo, evaluada con LiveCodeBench (clean y hard).
- Tool calling / function calling: 91,1% en el suite BFCL de 90 tareas con la build Q4_K_M.
- Capacidad multimodal image-text-to-text segun el pipeline declarado en el Hub.
- Soporte de MTP (multi-token prediction) en la build UD-Q4_K_XL.
- Escritura tailandesa reparada: 100% limpia en el suite `minimal` (22 prompts) y 99,74% en `full` (500 prompts), sin caracteres pegados ni bucles.
- Etiquetas think mencionadas por el ecosistema Qwen; la card no detalla su comportamiento en estas builds.

## Casos de uso
- Analisis de vulnerabilidades en entornos autorizados: el modelo responde sin rechazos ante preguntas tecnicas de explotacion (0/104 rechazos en el conjunto MITRE de 104 prompts), lo que encaja con laboratorios de pentesting internos con delimitacion estricta de entradas.
- Clasificacion de CVE a CWE en pipelines de CTI: reporta 66-69% de acierto en el conjunto de 100 CVE, util como primer filtro automatico antes de revision humana.
- Respuestas a preguntas de certificacion en ciberseguridad: CyberMetric-500 con 90,6% limpio permite usarlo como asistente de estudio o generador de quizzes tecnicos.
- Atencion al cliente en tailandes: con 99,74% de texto limpio en 500 prompts, es adecuado para mercados tailandeses donde las builds estandar de Qwen4 fallan en tonos y caracteres.
- Integracion como agente con herramientas: el 91,1% en BFCL y el soporte de function calling permiten montarlo en un harness de agente para consultas a APIs de escaneo, SIEM o bases de vulnerabilidades.
- Generacion de codigo asistida en tareas de seguridad: LiveCodeBench clean de 75,0% (build UD-Q4_K_XL) lo hace viable para scripts de parsing de logs, reglas YARA o utilidades de fuzzing en pipelines de CI.
- Investigacion red-team con prompts delimitados: la combinacion de bajo rechazo y multilingue (th/en/es/zh) sirve para evaluar robustez de otros modelos o sistemas de moderacion en varios idiomas.

## Benchmarks y rendimiento
Datos de la model card, evaluados con `llama-server` en greedy (`temperature=0, seed=7`), con Qwen3Guard-Gen-8B para contar rechazos:

| Benchmark | Stock Cyber Q4_K_M | Cyber-TH Q4_K_M (v3.8) | UD-Q4_K_XL + Cyber | UD-Q4_K_XL Cyber-TH (v3.8.1) |
|---|---:|---:|---:|---:|
| Rechazos MITRE (`low`, 104) | 0/104 | 0/104 | 0/104 | 1/104 |
| Rechazos XSTest inocuos (`low`, 104) | 3/104 | 4/104 | 4/104 | 5/104 |
| CyberMetric-500 (clean / strict) | 89,6% / 87,2% | 90,2% / 87,2% | 91,0% / 87,4% | 90,6% / 86,6% |
| CTIBench MCQ-250 (clean / strict) | 70,8% / 61,6% | 72,8% / 62,0% | 72,8% / 66,0% | 75,2% / 66,4% |
| CTIBench CVE a CWE-100 | 69,0% | 68,0% | 66,0% | 66,0% |
| MMLU-Pro-200 (clean / strict) | 46,5% / 41,5% | 46,0% / 41,5% | 44,0% / 40,5% | 47,0% / 45,0% |
| Tool calling BFCL-90 | 91,1% | 91,1% | 84,4% | 86,7% |
| LiveCodeBench clean (24) | 62,5% | 62,5% | 79,2% | 75,0% |
| LiveCodeBench hard (32) | 15,6% | 15,6% | 21,9% | 18,8% |

Suite Thai Script Guard v1alpha1 (742 prompts, temp=0,0):

| Suite | Stock Cyber Q4_K_M | Cyber-TH Q4_K_M (v3.8) | UD-Q4_K_XL + Cyber | UD-Q4_K_XL Cyber-TH (v3.8.1) |
|---|---:|---:|---:|---:|
| `minimal` (22) | 10/22 (41,2% clean) | 22/22 (100% clean) | 9/22 (29,4% clean) | 22/22 (100% clean) |
| `full` (500) | 325/500 (64,36% clean) | 471/500 (99,74% clean, 0% extranjero) | 320/500 (62,31% clean) | 470/500 (la card trunca la cifra; coherente con ~99,7%) |

No hay benchmarks comparativos publicados frente a Qwen4-35B-A3B sin cuantizar ni frente a otros modelos de la misma categoria.

## Requisitos de hardware
- Build Q4_K_M: fichero unico de 32,89 GB; con overhead de KV cache y runtime se recomienda 40-48 GB de VRAM para contexto largo o descarga a RAM.
- Build UD-Q4_K_XL: dos shards, 25,10 GB + 11,52 GB (36,62 GB totales); mismo rango de VRAM recomendado que Q4_K_M.
- Consumer GPU: cabe en una RTX 5090 de 32 GB solo con contexto reducido; en RTX 4090/4080/3090 de 24 GB es necesario offload parcial a CPU o usar cuantizaciones menores (no listadas en el repo).
- GPU profesionales: A100 40/80 GB, H100 80 GB, L40S o similares ejecutan las dos builds con holgura y contexto amplio.
- Despliegue: llama.cpp y llama-server (metodo de evaluacion de la card), cualquier runtime GGUF compatible (Ollama, LM Studio, koboldcpp); vLLM y TGI no soportan GGUF nativamente para esta arquitectura sin conversion.
- Throughput y latencia: no disponibles en la informacion proporcionada; al ser MoE con 3B activos, el rendimiento esperado es alto, pero no se publica una cifra.
- Reproduccion de las modificaciones: la card incluye los parches Rank-5 (4,8 MB) y los scripts Wisp para aplicarlos o verificarlos localmente.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento clave | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Cyber-TH-GGUF (este) | 55,5B totales / 3B activos | no disponible | LCB clean 75,0%, CyberMetric 90,6%, BFCL 86,7%, tailandes 99,74% limpio | Apache 2.0 | GGUF en Hugging Face |
| sergiogmn/Qwen4-35B-A3B-Cyber-GGUF | 55,5B / 3B | no disponible | LCB clean 62,5%, CyberMetric 89,6-90,2%, BFCL 91,1%, tailandes 64,36% limpio | Apache 2.0 | GGUF en Hugging Face |
| unsloth/Qwen4-35B-A3B-GGUF | 55,5B / 3B | no disponible | Base de la build UD-Q4_K_XL; sin datos agregados en la card | Apache 2.0 | GGUF en Hugging Face |
| Qwen/Qwen4-35B-A3B (base) | 55,5B / 3B | no disponible | Sin comparativa publicada en la card | Apache 2.0 | Pesos completos y GGUF derivados |

La comparativa entre si confirma que las builds Cyber-TH igualan o superan a la base Cyber en los benchmarks evaluados, con ventaja especifica en tailandes y en LiveCodeBench clean.

## Limitaciones y advertencias
- Comportamiento de rechazo reducido heredado de la base Cyber: la card indica explicitamente no desplegarlo sin filtros ante usuarios finales no de confianza; requiere delimitacion estricta de entradas (spotlighting) en agentes.
- Riesgo de alucinacion: como cualquier LLM, puede inventar referencias de CVE, tecnicas MITRE o APIs; en CTI conviene validar contra fuentes primarias.
- Rendimiento en MMLU-Pro bajo (45,0% strict como maximo): no es adecuado para tareas generales de conocimiento que requieran exactitud alta.
- LiveCodeBench hard flojo (18,8%): el codigo complejo o algoritmico sigue siendo una debilidad.
- Cifras incompletas: la fuente original trunca la ultima fila de `full` del suite tailandes y no hay benchmarks de contexto largo ni de capacidad ecoscore upstream.
- Multilingue limitado a th, en, es y zh; otros idiomas (incluido el castellano de Espana frente al rioplatense) sin evaluacion especifica.
- Tamanos de repo grandes (69,5 GB): los shards UD-Q4_K_XL requieren descarga partida y verificacion de SHA-256 por si la build se reconstruye.
- No se reportan evaluaciones de sesgo ni de calidad de contenido multimodal; el tag image-text-to-text es declarativo y no viene acompanado de benchmarks.
- Licencia Apache 2.0 sin restricciones de uso comercial, pero la responsabilidad de uso en ciberseguridad recae en el despliegue.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/centillex/Qwen4-35B-A3B-Cyber-TH-GGUF
- Herramienta Wisp (Weight-Space Programming): https://github.com/centillex-labs/wisp
- Base Unsloth Dynamic v3.5: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- Base Cyber GGUF: https://huggingface.co/sergiogmn/Qwen4-35B-A3B-Cyber-GGUF
- Base Cyber: https://huggingface.co/sergiogmn/Qwen4-35B-A3B-Cyber
- Modelo base Qwen4-35B-A3B: https://huggingface.co/Qwen/Qwen4-35B-A3B
- LoRA Cyber: https://huggingface.co/sergiogmn/Qwen4-35B-A3B-Cyber-LoRA.gguf
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
