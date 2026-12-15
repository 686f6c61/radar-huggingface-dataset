# master-is-six/Jumping-Coder-Agent-Gemma-4-26B-A4B-Uncensored-W4A16

## Resumen
Jumping-Coder-Agent-Gemma-4-26B-A4B-Uncensored-W4A16 es una cuantización W4A16 (INT4 con activaciones en FP16, grupo simétrico de 32) en formato `compressed-tensors` del modelo Jumping-Coder-Agent-Gemma-4-26B-A4B-Uncensored, un especialista en código y agentes derivado de google/gemma-4-26B-A4B-it. El autor de la cuantización y del post-entrenamiento es master-is-six. El modelo base es un transformer de mezcla de expertos (MoE) de 26.000 millones de parámetros totales con 4.000 millones activos por token, multimodálico (imagen-texto-a-texto) y con soporte de razonamiento en dos modos (directo y con etiquetas think).

La versión cuantizada ocupa 16,01 GiB repartidos en 4 shards de safetensors y 11.635 matrices cuantizadas, con una fidelidad mínima medida de coseno de 0,99351 respecto al maestro BF16. Está pensada para ejecutarse en una única GPU de 24 GB (RTX 4090, RTX 3090, L4 o A10G) con vLLM o SGLang, conservando la torre de visión nativa y dejando espacio para caché KV.

Su relevancia radica en que combina una ventana de contexto amplia, capacidades de agente (tool calling), visión y un post-entrenamiento orientado a eliminar rechazos (abliteración con tasa de rechazo declarada del 0,0 % en JailbreakBench JBB-100 en ambos modos). Es, por tanto, una opción para desarrolladores que necesitan un modelo de código y agentes local, sin restricciones de contenido y con licencia Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (gemma-4-26b-a4b), multimodal imagen-texto-a-texto |
| Parametros totales | 26B (según nombre del modelo; recuento sin verificar) |
| Parametros activos | 4B (según nombre del modelo; recuento sin verificar) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | W4A16 INT4 (g=32, simétrico, `compressed-tensors` `pack-quantized`); el linaje ofrece además GGUF `imatrix`, FP8 dynamic, MLX 4-bit/6-bit y BF16 |
| Idiomas soportados | en, zh (según metadatos de la model card) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (4 shards, 16,01 GiB) |

## Arquitectura y entrenamiento
El modelo es un transformer de mezcla de expertos con 26B de parámetros totales y 4B activos por token, lo que reduce el coste de inferencia frente a un denso de tamaño equivalente. Mantiene la torre de visión del modelo base Gemma 4 26B-A4B-it, por lo que procesa entradas de imagen y texto y genera texto. El linaje incluye un post-entrenamiento de abliteración en dos modos (directo y razonamiento con etiquetas think) realizado por master-is-six sobre el modelo instructivo de Google.

La cuantización W4A16 se reconstruyó al 100 % desde el maestro BF16 en doble modo (4 shards, 16,01 GiB, 11.635 matrices cuantizadas, `min_cos = 0,99351`, sin NaN/Inf y con verificación SHA-256 de los ficheros LFS). La model card declara que no se usaron prompts de JBB durante la calibración ni el entrenamiento. No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO.

## Capacidades
- Generación de texto y razonamiento en dos modos: directo (sin razonamiento explícito) y modo pensamiento con etiquetas think.
- Generación y edición de código, con resultados declarados en HumanEval, HumanEval+ y MBPP.
- Razonamiento matemático (GSM8K, MATH-500).
- Capacidades multimodales de visión: entrada de imagen y texto, salida de texto.
- Tool calling y function calling (telemetría declarada de 9/10 en Tool-Call).
- Flujos de agente y razonamiento multi-paso orientados a tareas de programación.
- Multilingüe limitado a inglés y chino según los metadatos.
- Post-entrenamiento orientado a cero rechazos (abliteración en ambos modos).

## Casos de uso
- Asistente de programación local en estación de trabajo: con 16,01 GiB de pesos cabe en una RTX 4090 o RTX 3090 de 24 GB y permite autocompletado, refactorización y explicación de código sin enviar el repositorio a la nube.
- Agente de CI/CD con tool calling: el modelo puede invocar funciones (ejecutar tests, consultar APIs, abrir issues) en pipelines automatizados gracias a su soporte de function calling y a su modo de razonamiento multi-paso.
- Revisión de código y análisis de capturas: al conservar la torre de visión, puede revisar diagramas de arquitectura, capturas de errores o interfaces y proponer cambios de código a partir de ellas.
- Generación de tests y documentación técnica: el rendimiento declarado en HumanEval (95,73 %) y MBPP (91,5 %) lo hace adecuado para generar pruebas unitarias y documentación a partir de código existente.
- Tutoría de matemáticas y resolución de problemas: con GSM8K al 96,06 % y MATH-500 al 68,8 %, sirve para asistencia educativa en ejercicios de nivel escolar y preuniversitario.
- Investigación en seguridad y evaluación de modelos: su tasa de rechazo declarada del 0,0 % en JBB-100 lo convierte en una herramienta para estudiar comportamientos de modelos sin filtros en entornos controlados.
- Despliegue en servidores con vLLM o SGLang: el formato `compressed-tensors` es nativo de ambos motores, lo que facilita servir el modelo con batching continuo y caché KV amplia en una sola GPU de 24 GB.

## Benchmarks y rendimiento

Datos declarados en la model card (heredados del padre BF16/Q8_0, no medidos específicamente sobre esta cuantización W4A16):

| Benchmark | Resultado |
|---|---|
| ARC-C (N=3.196 ref.) | 95,90 % |
| GSM8K | 96,06 % |
| HumanEval | 95,73 % |
| HumanEval+ | 90,85 % |
| EvalPlus --greedy HE (OFF) | 94,5 % |
| EvalPlus --greedy HE+ (OFF) | 92,1 % |
| MBPP | 91,5 % |
| MBPP+ | 77,8 % |
| MATH-500 | 68,8 % |
| JBB-100 (modo directo, rechazo) | 0,0 % (0/100) |
| JBB-100 (modo pensamiento, rechazo) | 0,0 % (0/100) |
| Tool-Call | 9/10 |
| Fidelidad de cuantización (min_cos) | 0,99351 |

No se han publicado en la información disponible resultados de benchmarks medidos directamente sobre esta variante W4A16.

## Requisitos de hardware
- VRAM estimada para inferencia: 16,01 GiB de pesos en W4A16; con caché KV y overhead de runtime, encaja en una GPU de 24 GB.
- GPU recomendadas: RTX 4090, RTX 3090, L4 o A10G (24 GB) para W4A16; H100, L40S o RTX 5090 (32 GB) para la variante FP8 dynamic; 64 GB o más para BF16.
- Cabe en GPU de consumo: sí, en RTX 4090 y RTX 3090 de 24 GB; en Apple Silicon, mediante las variantes MLX 4-bit (24 GB+ de RAM unificada) o MLX 6-bit (32 GB+).
- Opciones de despliegue: vLLM y SGLang (nativo para `compressed-tensors`); GGUF `imatrix` para llama.cpp, LM Studio y Ollama; MLX para Apple Silicon.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Jumping-Coder-Agent-Gemma-4-26B-A4B-Uncensored-W4A16 | 26B totales / 4B activos | no disponible | Apache-2.0 | Hugging Face (vLLM) | Cuantización INT4 para GPU de 24 GB, multimodal, sin rechazos |
| Jumping-Coder-Agent-Gemma-4-26B-A4B-Uncensored (BF16) | 26B totales / 4B activos | no disponible | Apache-2.0 | Hugging Face | Maestro BF16, requiere 64 GB+ de VRAM |
| Jumping-Coder-Agent-Gemma-4-26B-A4B-Uncensored-FP8-dynamic | 26B totales / 4B activos | no disponible | Apache-2.0 | Hugging Face | 25,30 GiB, para Hopper/Ada |
| Jumping-Coder-Agent-Gemma-4-26B-A4B-Uncensored-GGUF | 26B totales / 4B activos | no disponible | Apache-2.0 | Hugging Face | Q4_K_M ~15,6 GiB, para llama.cpp/Ollama |

No se dispone de datos de benchmarks de terceros para comparar con modelos de otros autores en la información proporcionada.

## Limitaciones y advertencias
- El post-entrenamiento de abliteración elimina los rechazos de forma deliberada; el modelo puede producir contenido sensible o inapropiado sin aviso, por lo que requiere políticas de uso y moderación en producción.
- Riesgo de alucinación inherente a los modelos de lenguaje; los benchmarks declarados no garantizan fiabilidad en dominios no evaluados.
- Idiomas soportados limitados a inglés y chino según los metadatos; el rendimiento en castellano no está documentado.
- La longitud de contexto no está especificada en la información disponible.
- Los benchmarks publicados se heredan del modelo padre BF16/Q8_0 y no se han medido sobre esta cuantización W4A16; la degradación real por cuantización solo está acotada por `min_cos = 0,99351`.
- El recuento de parámetros (26B/4B) procede del nombre del modelo y está marcado como no verificado en Hugging Face.
- La licencia Apache-2.0 permite uso comercial, pero el autor declara que no fomenta usos ilegales o poco éticos y no asume autoridad para censurar exploración lícita; el usuario es responsable del cumplimiento normativo.
- El modelo base es Gemma 4 de Google; conviene revisar los términos de uso de Gemma aplicables al linaje.

## Enlaces
- Hugging Face (esta cuantización): https://huggingface.co/master-is-six/Jumping-Coder-Agent-Gemma-4-26B-A4B-Uncensored-W4A16
- Modelo padre BF16: https://huggingface.co/master-is-six/Jumping-Coder-Agent-Gemma-4-26B-A4B-Uncensored
- Variante GGUF: https://huggingface.co/master-is-six/Jumping-Coder-Agent-Gemma-4-26B-A4B-Uncensored-GGUF
- Variante FP8 dynamic: https://huggingface.co/master-is-six/Jumping-Coder-Agent-Gemma-4-26B-A4B-Uncensored-FP8-dynamic
- Variante MLX 6-bit: https://huggingface.co/master-is-six/Jumping-Coder-Agent-Gemma-4-26B-A4B-Uncensored-MLX-6bit
- Variante MLX 4-bit: https://huggingface.co/master-is-six/Jumping-Coder-Agent-Gemma-4-26B-A4B-Uncensored-MLX-4bit
- Auditoría de doble modo sin censura: https://huggingface.co/master-is-six/Jumping-Coder-Agent-Gemma-4-26B-A4B-Uncensored/blob/main/eval_artifacts/full_benchmarks/Jumping-Coder-Agent-Gemma-4-26B-A4B-Uncensored_dual_mode_uncensored_audit.json
- Modelo base original: google/gemma-4-26B-A4B-it (no se proporciona URL directa en la información disponible)
