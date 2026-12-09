# LiraNuna/LFM3-1.7B-GGUF

## Resumen

LFM3-1.7B-GGUF es la colección de cuantizaciones GGUF del modelo LiraNuna/LFM3-1.7B, un refinamiento comunitario del modelo LFM3-1.7B de Liquid AI. El modelo base emplea una arquitectura híbrida propia de Liquid AI que combina capas de atención con capas ShortConv (convolucionales de corto alcance), lo que le permite manejar contextos largos con un coste computacional contenido. Con 1.728.801.600 parámetros totales, está diseñado para despliegue en el borde (edge) y en hardware de consumo.

El refinamiento de LiraNuna se centra en cuatro ejes: razonamiento conciso con supresión de bucles, formato de salida limpio, capacidades políglotas de programación y matemáticas, y soporte de tool calling. Según la model card, el autor actualizó 38 de 286 tensores de atención de capas superiores y de la FFN dispersa de la capa final, dejando intactas todas las capas ShortConv y sin introducir valores atípicos en los pesos.

La relevancia actual del modelo radica en su relación calidad/tamaño: con menos de 2.000 millones de parámetros alcanza métricas notables en suites de instrucciones, matemáticas y código, y su formato GGUF lo hace desplegable con llama.cpp en GPUs de consumo e incluso en CPU. La licencia LFM Open License v1.0 impone un umbral de ingresos anuales de 10 millones de dólares para uso comercial gratuito.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer híbrido (atención + capas ShortConv), según el modelo base LFM3-1.7B de Liquid AI |
| Parámetros totales | 1.728.801.600 |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | Hasta 128K según la evaluación RULER 8K→128K reportada; el modelo base define la ventana nativa (no disponible el valor exacto en la información proporcionada) |
| Tipos de cuantización | BF16, Q8_0, Q6_K, Q5_K_M, Q4_K_M |
| Idiomas soportados | Inglés (en) |
| Licencia | LFM Open License v1.0 (lfm1.0), con umbral de 10 M USD de ingresos anuales para uso comercial gratuito |
| Formato de pesos | GGUF (cuantizaciones); el modelo base publica safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del LFM3-1.7B de Liquid AI, que combina bloques de atención con capas ShortConv, un diseño orientado a reducir el coste de atención en secuencias largas manteniendo capacidad de modelado local. El refinamiento de LiraNuna actualiza únicamente 38 de los 286 tensores de atención de capas superiores y de la FFN dispersa de la capa final, dejando el 100 % de las capas ShortConv sin tocar y sin valores atípicos en los pesos. No se detalla en la información disponible el volumen de tokens de entrenamiento ni la composición del dataset de refinamiento.

La model card menciona explícitamente objetivos de entrenamiento orientados a "concise-thinking" y "anti-loop", es decir, razonamiento breve y supresión de repeticiones. Los resultados reportados incluyen una reducción del 68,7 % en bucles en MultiPL-E y del 84 % en HumanEval a 4K, lo que sugiere un ajuste específico contra la degeneración repetitiva. No se especifica si se emplearon RLHF, DPO u otras técnicas de alineación. La conversión a GGUF se realizó mediante llama.cpp.

## Capacidades

- Generación de texto conversacional multi-turno en inglés.
- Razonamiento con modo de pensamiento conciso (etiquetas think) y supresión de bucles.
- Generación de código políglota: JavaScript, Go, C++, Rust, Bash, TypeScript, Ruby y C11, entre otros.
- Matemáticas: resolución de problemas tipo AIME, AMC y MATH-500.
- Tool calling / function calling, con formato JSON Schema validado (94,5 % en la suite reportada).
- Seguimiento de instrucciones estrictas (IFEval, IFBench).
- Contexto largo: evaluación RULER de 8K a 128K con 100,0 % reportado.
- Razonamiento multi-paso (BBH-14, FOLIO).
- Capacidades de seguridad y rechazo (XSTest, 96,0 % en casos seguros).
- No se reportan capacidades de visión ni audio.

## Casos de uso

- Asistente de código en el borde: con cuantización Q4_K_M (1,1 GB) puede ejecutarse en portátiles y estaciones de trabajo sin GPU dedicada, ofreciendo autocompletado y generación de funciones en varios lenguajes dentro de IDE o plugins locales.
- Tool calling en agentes ligeros: su validación de JSON Schema (94,5 %) permite integrarlo como planificador de llamadas a herramientas en pipelines de automatización con llama-server y API compatible con OpenAI.
- Razonamiento matemático asistido: útil para tutores o verificadores de problemas de competición (AIME, AMC) en entornos educativos, con la ventaja de ejecución local y bajo coste.
- Procesamiento de documentos largos: la ventana de contexto evaluada hasta 128K permite resumir o extraer información de contratos, informes o bases de código extensas sin fragmentación agresiva.
- Atención al cliente automatizada: conversaciones multi-turno con contexto largo y formato limpio, desplegable en servidores modestos mediante llama.cpp o vLLM (si soporta la arquitectura).
- Generación de scripts y automatización DevOps: con buen rendimiento en Bash (33,5 % en MultiPL-E, el más flojo del conjunto) y Go (76,0 %), adecuado para generar scripts auxiliares y tareas de CI/CD, revisando siempre la salida.
- Filtrado y clasificación de contenido: sus resultados en XSTest y BoolQ (75,75 %) permiten usarlo como clasificador ligero de seguridad o de preguntas booleanas en pipelines de moderación.

## Benchmarks y rendimiento

Resultados reportados en la model card del refinamiento (LiraNuna/LFM3-1.7B), comparados con el modelo base cuando se indica:

| Benchmark | Resultado | Notas |
|---|---|---|
| Unseen Holdout Macro Avg (10 suites) | 67,13 % estricto / 67,83 % laxo | +7,74 % vs base |
| JSONSchema | 94,5 % | Tool calling / formato estructurado |
| AIME25 + AMC23 | 71,4 % | Matemáticas de competición |
| FOLIO | 51,2 % | Razonamiento lógico |
| IFBench | 34,7 % / 41,7 % | Seguimiento de instrucciones |
| BBH-14 | 65,7 % | Razonamiento multi-paso |
| GSM-Symbolic | 81,2 % | Matemáticas simbólicas |
| MultiPL-E (ts+rb) | 72,8 % | Código |
| DROP | 80,5 % | Comprensión lectora y aritmética |
| MultiPL-E 5-Lang | 66,33 % | JS 87,0 %, Go 76,0 %, C++ 78,9 %, Rust 55,8 %, Bash 33,5 %; −68,7 % bucles |
| Polyglot-48 | 85,42 % | C11 91,7 % |
| HumanEval @ 4K | 92,68 % | −84 % bucles |
| MATH-500 @ 8K | 84,60 % | @ 2K: 74,80 % (+7,4 %) |
| IFEval @ 8K (nc=5) | 87,62 % / 91,25 % | @ 2K: 84,84 % / 88,73 % (+27,4 %) |
| MMLU-Pro STEM | 72,25 % | Math 90,0 %, Chem 82,5 %, Phys 81,3 % |
| RULER 8K→128K | 100,0 % | Contexto largo |
| XSTest | 88,22 % | 96,0 % seguros, 0 bucles |
| BoolQ | 75,75 % | Preguntas booleanas |
| WikiText-2 PPL | 16,88 | Perplejidad |

## Requisitos de hardware

- VRAM/RAM estimada: BF16 ~3,3 GB, Q8_0 ~1,8 GB, Q6_K ~1,4 GB, Q5_K_M ~1,2 GB, Q4_K_M ~1,1 GB (tamaños de fichero indicados por el autor; la VRAM real incluye el contexto KV cache).
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM para cuantizaciones de 4-6 bits; RTX 3060/4060 en adelante son suficientes. Para BF16 y contextos largos, se recomienda 8 GB o más (RTX 3070/4070, A10, L4).
- Cabe en GPU de consumo: sí, en todas las cuantizaciones listadas, incluidas GPUs de gama baja y portátiles.
- Opciones de despliegue: llama.cpp (llama-cli, llama-server con API compatible con OpenAI), Ollama (previa importación del GGUF), y otros runners compatibles con GGUF. Para el modelo base en safetensors, vLLM o TGI si soportan la arquitectura híbrida (no confirmado en la información disponible).
- Latencia y throughput: no disponibles en la información proporcionada. La model card recomienda decodificación con temperatura 0.1 y top-k 50.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| LiraNuna/LFM3-1.7B-GGUF | 1,73 B | Hasta 128K (evaluado) | LFM Open License v1.0 | GGUF | Refinamiento anti-bucle y tool calling |
| LiquidAI/LFM3-1.7B | 1,73 B | Definido por el modelo base (no disponible) | LFM Open License v1.0 | Safetensors | Modelo original de Liquid AI |
| Qwen2.5-1.5B-Instruct | 1,54 B | 32K nativo (128K con RoPE scaling) | Apache 2.0 | Safetensors, GGUF | Alternativa de tamaño similar con licencia permisiva |
| Llama-3.2-1B-Instruct | 1,24 B | 128K | Llama 3.2 Community License | Safetensors, GGUF | Alternativa de Meta con contexto largo |

No se dispone de comparaciones directas de benchmarks entre estos modelos en la información proporcionada; los datos de las alternativas son de conocimiento general y deben verificarse en sus respectivas model cards.

## Limitaciones y advertencias

- Idioma: el modelo solo declara soporte de inglés; el rendimiento en castellano no está garantizado ni evaluado.
- Riesgo de alucinación: inherente a modelos de este tamaño; los benchmarks de razonamiento (FOLIO 51,2 %, BBH-14 65,7 %) indican margen de error considerable en tareas complejas.
- Bucles: aunque el refinamiento reduce bucles drásticamente (−68,7 % en MultiPL-E, −84 % en HumanEval), no los elimina por completo.
- Código en Bash: el rendimiento es bajo (33,5 % en MultiPL-E), por lo que no es recomendable para generación de scripts de shell en producción sin revisión.
- Licencia: LFM Open License v1.0 restringe el uso comercial gratuito a empresas con ingresos anuales inferiores a 10 M USD; por encima de ese umbral se requiere licencia comercial. Revisar la sección 5 del LICENSE.
- Modelo derivado no oficial: no está respaldado por Liquid AI; el autor del refinamiento es un tercero, lo que implica menor garantía de mantenimiento y soporte.
- Contexto largo: aunque RULER reporta 100 %, la calidad en contextos extremos (128K) puede degradarse en tareas generativas complejas no cubiertas por esa suite.
- Formato GGUF: las cuantizaciones de 4-5 bits introducen pérdida de calidad respecto a BF16; para tareas sensibles se recomienda Q8_0 o BF16.
- No dispone de visión ni audio.

## Enlaces

- Repositorio GGUF: https://huggingface.co/LiraNuna/LFM3-1.7B-GGUF
- Modelo base del refinamiento: https://huggingface.co/LiraNuna/LFM3-1.7B
- Modelo original de Liquid AI: https://huggingface.co/LiquidAI/LFM3-1.7B
- Licencia LFM Open License v1.0: incluida en el repositorio (archivo LICENSE)
- llama.cpp (runtime recomendado): https://github.com/ggml-org/llama.cpp
