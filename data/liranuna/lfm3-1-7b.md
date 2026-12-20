# LiraNuna/LFM3-1.7B

## Resumen

LiraNuna/LFM3-1.7B es un refinamiento de tipo drop-in en precisión bf16 del modelo base LiquidAI/LFM3-1.7B, publicado por el usuario LiraNuna en Hugging Face. El modelo conserva la arquitectura original de Liquid AI (etiquetada como lfm3, con capas ShortConv y decodificación autorregresiva estándar) y se distribuye con el mismo identificador de licencia lfm1.0. Su propósito declarado es mejorar el razonamiento conciso, reducir bucles degenerados, limpiar el formato de las respuestas, reforzar el seguimiento de instrucciones y el tool calling, y elevar el rendimiento en código y matemáticas sin degradar el modelado de lenguaje.

El modelo tiene 1.728.801.536 parámetros (aproximadamente 1,7 mil millones) y está orientado a generación de texto en inglés. El autor reporta mejoras verificadas sobre el modelo base en más de 16.000 ítems de benchmark públicos, incluyendo HumanEval (93,90 % frente a 85,37 %), MBPP (73,20 %), MATH-500 (86,40 %) y AIME 2024 (46,67 %), así como una reducción drástica de bucles y de formato LaTeX no solicitado. Es relevante ahora porque demuestra que un ajuste cuidadoso de un modelo pequeño de 1,7 B puede acercarse a modelos mucho mayores en tareas de código, matemáticas e instrucciones, manteniendo un coste de inferencia muy bajo y compatibilidad con GGUF y llama.cpp.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con capas ShortConv (familia LFM3 de Liquid AI) |
| Parametros totales | 1.728.801.536 (~1,7 B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Hasta 128K tokens (evaluado en recuperación de contexto largo hasta 128K) |
| Tipos de cuantizacion | BF16, Q8_0, Q6_K, Q5_K_M, Q4_K_M (en repo GGUF separado) |
| Idiomas soportados | Inglés (en); el autor reporta evaluación multilingüe en MGSM pero el modelo está declarado solo para inglés |
| Licencia | lfm1.0 (licencia "other" de Liquid AI) |
| Formato de pesos | Safetensors (repo principal), GGUF (repo LiraNuna/LFM3-1.7B-GGUF) |

## Arquitectura y entrenamiento

El modelo parte de LiquidAI/LFM3-1.7B, un transformer de 1,7 B parámetros con capas ShortConv características de la familia LFM3 de Liquid AI. El autor indica que el 100 % de las capas ShortConv permanecen intactas tras el refinamiento, lo que sugiere que el ajuste se centró en las capas de atención y en los pesos de salida sin alterar el mecanismo convolucional corto. No se detalla en la información disponible el número exacto de tokens de entrenamiento del modelo base ni la composición del dataset original.

El refinamiento se describe como un ajuste en bf16 orientado a "concise-thinking", anti-bucles, formato limpio, código, matemáticas, seguimiento de instrucciones y tool calling. El autor reporta evaluación sobre más de 16.000 ítems de benchmarks públicos y un conjunto de holdout ciego de 10 suites (n = 2.813) con cero contaminación. No se especifica si el ajuste empleó RLHF, DPO u otra técnica de alineación, ni el número de tokens de entrenamiento del refinamiento; estos datos no están disponibles. Una innovación destacable es la corrección de la gestión de caché past_key_values/ShortConv para generación multi-token, aunque el autor advierte que requiere fijar transformers==5.23.0.

## Capacidades

- Generación de texto en inglés con razonamiento conciso y reducción de bucles degenerados.
- Razonamiento matemático de competición (MATH-500, AIME 2024, GSM8K, GSM-Symbolic).
- Generación de código en múltiples lenguajes compilados (Python, C11, JavaScript, TypeScript, Ruby, Go) con verificación AST.
- Seguimiento de instrucciones estrictas (IFEval, IFBench) y formato limpio de respuestas.
- Tool calling y function calling, con cumplimiento de esquemas JSON (JSONSchemaBench reportado en 93,50 %).
- Razonamiento multi-paso y agentes, con calibración en pushback de dos turnos y abstención honesta.
- Recuperación en contexto largo hasta 128K tokens.
- Capacidad multilingüe limitada: el modelo está declarado solo en inglés, aunque el autor reporta resultados en MGSM (español, alemán, chino) sin sangrado CJK no solicitado.
- Modo de pensamiento con etiquetas think, con respuestas más cortas que el modelo base en AIME 2024.

## Casos de uso

- Generación de código en producción: el modelo soporta tool calling y puede integrarse en pipelines de CI/CD para autocompletar funciones, generar tests o corregir errores, con HumanEval de 93,90 % y cumplimiento de restricciones AST verificado.
- Asistencia matemática educativa: resuelve problemas de nivel escolar y competición (GSM8K flexible 88,55 %, MATH-500 86,40 %) con formato limpio y sin LaTeX no solicitado, adecuado para tutores automáticos.
- Atención al cliente automatizada: gestiona conversaciones multi-turno con contexto largo (hasta 128K) y tool calling para consultar sistemas internos, con calibración en pushback de dos turnos del 100 %.
- Agentes autónomos de recuperación de información: la ventana de 128K y la evaluación en DROP (84,60 % F1) lo hacen apto para pipelines de pregunta-respuesta sobre documentos extensos.
- Generación de JSON y salidas estructuradas: JSONSchemaBench de 93,50 % con 97 % de sintaxis correcta lo hace útil para extracción de datos y APIs.
- Razonamiento sobre código y ejecución simbólica: CRUXEval-O/I de 73,0 %/67,0 % permite usarlo en herramientas de análisis estático y depuración.
- Despliegue en entornos con recursos limitados: al ser un modelo de 1,7 B cuantizable a Q4_K_M, puede ejecutarse en GPU de consumo para prototipado y aplicaciones embebidas.

## Benchmarks y rendimiento

| Benchmark | Base | LiraNuna/LFM3-1.7B | Diferencia |
|---|---|---|---|
| HumanEval FULL (4K) | 85,37 % | 93,90 % | +8,53 % |
| HumanEval+ | no disponible | 75,61 % | no disponible |
| MBPP FULL (4K) | 72,40 % | 73,20 % | +0,80 % |
| MBPP+ | no disponible | 73,02 % | no disponible |
| MATH-500 FULL (8K) | 85,80 % | 86,40 % | +0,60 % |
| MATH-500 (2K) | 67,40 % | 75,20 % | +7,80 % |
| AIME 2024 (8K) | 43,33 % | 46,67 % | +3,34 % |
| IFEval prompt-strict (8K) | no disponible | 89,09 % | no disponible |
| GSM8K 5-shot strict | 27,29 % | 83,09 % | +55,80 % |
| GSM8K flexible | no disponible | 88,55 % | no disponible |
| MMLU-Pro STEM CoT (4K) | 66,00 % | 71,00 % | +5,00 % |
| Polyglot-48 (4K) | 79,17 % | 81,25 % | +2,08 % |
| MultiPL-E 5-Language | 62,91 % | 64,05 % | +1,14 % |
| CRUXEval-O / I | 51,0 % / 38,0 % | 73,0 % / 67,0 % | +22,0 % / +29,0 % |
| Holdout macro average (n=2.813) | 59,39 % | 68,45 % strict | +9,06 % |
| WikiText-2 PPL | no disponible | 16,80 | no disponible |
| BoolQ | no disponible | 75,66 % | no disponible |

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 3,5 GB en bf16, ~2 GB en Q8_0, ~1,5 GB en Q6_K, ~1,2 GB en Q5_K_M y ~1 GB en Q4_K_M (estimación basada en el tamaño de 1,7 B parámetros; no confirmada por el autor).
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para bf16; RTX 3060, RTX 4060, RTX 4090, A100 y H100 son compatibles. En GPU de consumo cabe holgadamente en cuantizaciones Q4_K_M a Q8_0.
- Cabe en GPU de consumo: sí, en tarjetas con 4 GB o más (por ejemplo, GTX 1650, RTX 3050, RTX 4060).
- Opciones de despliegue: transformers (con transformers==5.23.0 y trust_remote_code=True), llama.cpp y Ollama mediante el repo GGUF, vLLM y TGI si se soporta la arquitectura LFM3 (no confirmado en la información disponible).
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| LiraNuna/LFM3-1.7B | 1,7 B | 128K | lfm1.0 | Hugging Face (safetensors y GGUF) | Refinamiento de LiquidAI/LFM3-1.7B |
| LiquidAI/LFM3-1.7B | 1,7 B | 128K | lfm1.0 | Hugging Face | Modelo base; HumanEval 85,37 %, MATH-500 85,80 % |
| Qwen2.5-1.5B | 1,5 B | 32K | Apache 2.0 | Hugging Face | Alternativa de tamaño similar con licencia permisiva |
| Llama-3.2-1B | 1,2 B | 128K | Llama 3.2 Community | Hugging Face | Alternativa de 1 B con contexto largo |

No se dispone de datos de benchmarks de los modelos comparables en la información proporcionada, por lo que la comparación se limita a parámetros, contexto y licencia.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos específicos en la información disponible; al ser un modelo entrenado principalmente en inglés, puede presentar sesgos culturales y lingüísticos propios de los datos de entrenamiento.
- Riesgo de alucinación: como todo modelo de 1,7 B, puede generar contenido incorrecto en dominios especializados; el autor reporta abstención honesta en 25/30 casos y 10/10 en hechos no conocidos, pero no elimina el riesgo.
- Limitaciones de contexto o idioma: el modelo está declarado solo para inglés; aunque el autor reporta resultados multilingües en MGSM, no se garantiza calidad fuera del inglés. El contexto de 128K está evaluado en recuperación, pero la degradación en ventanas muy largas no está cuantificada.
- Restricciones de licencia: la licencia lfm1.0 ("other") de Liquid AI puede imponer condiciones para uso comercial; es necesario revisar el archivo LICENSE antes de desplegar en producción.
- Caveat de producción: con transformers, es obligatorio fijar transformers==5.23.0; versiones posteriores (por ejemplo, 5.24.1) rompen la gestión de caché past_key_values/ShortConv durante la generación multi-token. Los usuarios de llama.cpp/GGUF no se ven afectados.
- El repositorio principal ocupa 55,4 GB, lo que puede dificultar la descarga y el almacenamiento; se recomienda usar el repo GGUF para despliegues ligeros.
- El modelo es un refinamiento de un modelo base de terceros; el autor no detalla el dataset de ajuste ni el proceso de alineación, lo que limita la reproducibilidad.

## Enlaces

- Hugging Face (modelo principal): https://huggingface.co/LiraNuna/LFM3-1.7B
- Hugging Face (GGUF): https://huggingface.co/LiraNuna/LFM3-1.7B-GGUF
- Modelo base: https://huggingface.co/LiquidAI/LFM3-1.7B
- Licencia: https://huggingface.co/LiraNuna/LFM3-1.7B/blob/main/LICENSE
