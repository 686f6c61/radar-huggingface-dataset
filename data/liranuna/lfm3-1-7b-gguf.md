# LiraNuna/LFM3-1.7B-GGUF

## Resumen

LiraNuna/LFM3-1.7B-GGUF es el repositorio de cuantizaciones GGUF del modelo LiraNuna/LFM3-1.7B, un refinamiento comunitario de LiquidAI/LFM3-1.7B (Liquid AI). El modelo base es un transformer de 1.728.801.600 parámetros (aproximadamente 1,7 mil millones) con arquitectura híbrida que combina capas de atención y capas ShortConv, orientado a razonamiento conciso, generación de código políglota, matemáticas, seguimiento de instrucciones y tool calling.

El refinamiento se centra en eliminar bucles de generación, mejorar el formato de salida y reforzar el rendimiento en tareas de código y matemáticas sobre el modelo original. Según la model card, alcanza un 68,07 % estricto / 68,73 % laxo en una media macro de 10 suites de holdout no vistas (+8,68 % frente al base), con mejoras en 10 de 10 suites, y reduce los bucles en un 70,9 % en MultiPL-E.

Su relevancia actual radica en que ofrece un modelo de 1,7B parámetros con capacidades de razonamiento y tool calling en un tamaño desplegable en hardware de consumo (desde 1,1 GB en Q4_K_M), con soporte de contexto largo declarado hasta 128K en pruebas RULER. El repositorio incluye cinco cuantizaciones GGUF (BF16, Q8_0, Q6_K, Q5_K_M y Q4_K_M) listas para llama.cpp.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer híbrido con capas de atención y capas ShortConv (según la model card: 100 % de las capas ShortConv sin modificar) |
| Parámetros totales | 1.728.801.600 (aproximadamente 1,7B) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | Hasta 128K declarado en pruebas RULER (8K→128K); evaluaciones realizadas a 2K y 8K |
| Tipos de cuantización | BF16, Q8_0, Q6_K, Q5_K_M, Q4_K_M |
| Idiomas soportados | Inglés (en) |
| Licencia | LFM Open License v1.0 (lfm1.0), con umbral de 10 M USD de ingresos anuales para uso comercial gratuito |
| Formato de pesos | GGUF (librería gguf, compatible con llama.cpp) |

## Arquitectura y entrenamiento

El modelo es un refinamiento del base LiquidAI/LFM3-1.7B de Liquid AI, con arquitectura híbrida que alterna capas de atención con capas ShortConv (convoluciones cortas). Según la model card, el refinamiento actualizó 61 de 286 tensores de atención/FFN de capas superiores y tensores FFN dispersos de la capa final, dejando el 100 % de las capas ShortConv intactas y sin valores atípicos en los pesos. No se detalla en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO en el refinamiento.

La innovación principal del refinamiento es conductual más que arquitectónica: reducción de bucles de generación (-70,9 % en MultiPL-E), supresión de `\boxed{}` no solicitados en contextos informales (del 96 % al 7,5 %), formato limpio y modo de pensamiento conciso. El modelo conserva la perplejidad del base en WikiText-2 (16,79 PPL). Las cuantizaciones se generaron con llama.cpp.

## Capacidades

- Generación de texto conversacional en inglés.
- Razonamiento con modo de pensamiento conciso (etiquetas think).
- Generación de código políglota: JavaScript (87,0 % en MultiPL-E), C++ (78,9 %), Go (74,7 %), Rust (59,6 %), Bash (32,9 %); 81,25 % en Polyglot-48 con 91,7 % en JavaScript.
- Matemáticas: MATH-500 (85,20 % a 8K), GSM8K (88,93 % flex / 82,79 % estricto), GSM-Symbolic (81,6 %), AIME25+AMC23 (64,3 %).
- Tool calling / function calling: BFCL Core-4 con 88,0 %.
- Seguimiento de instrucciones: IFEval laxo 90,76 % / 93,53 % a 8K y 84,47 % a 2K; IFBench 36,7 % / 43,3 %.
- Razonamiento de sentido común y multilingüe: FOLIO 50,3 %, MGSM 74,0 %.
- Contexto largo: 100,0 % en RULER de 8K a 128K.
- Cumplimiento de restricciones de código: 92,95 % en UX & Code Constraints (10/10 restricciones AST).
- Seguridad: XSTest 88,00 % (96,8 % seguros, 0 bucles).

## Casos de uso

- Asistente de código en el editor: con 1,1 GB en Q4_K_M y soporte de tool calling, puede ejecutarse localmente en un portátil para autocompletado, explicación de código y generación de funciones en JavaScript, C++, Go o Rust, con un rendimiento MultiPL-E de 66,71 % de media en cinco lenguajes.
- Agente de automatización de tareas con herramientas: el 88,0 % en BFCL Core-4 permite integrarlo en flujos de function calling donde el modelo decide qué API invocar y con qué argumentos, por ejemplo en scripts de operaciones o asistentes de terminal.
- Resolución de problemas matemáticos en pipelines educativos: con 85,20 % en MATH-500 y 88,93 % en GSM8K, es adecuado para generar explicaciones paso a paso de problemas de secundaria y bachillerato en inglés.
- Procesamiento de documentos largos: el 100 % en RULER hasta 128K permite resumir o extraer información de contratos, informes o registros extensos sin trocear el contexto.
- Servidor local compatible con OpenAI: mediante `llama-server` se expone una API HTTP compatible con OpenAI para integrar el modelo en aplicaciones existentes sin depender de la nube.
- Generación de código en CI/CD: el 92,95 % en restricciones AST y el formato limpio permiten usarlo para generar parches o tests que cumplan restricciones sintácticas verificables automáticamente.
- Clasificación y extracción estructurada: el 96,0 % en JSONSchema lo hace apto para extraer campos de texto libre a JSON en pipelines de ingesta de datos.
- Chatbot de atención al cliente en inglés: conversaciones multi-turno con contexto de hasta 128K y supresión de bucles reducida (-70,9 %) para respuestas repetitivas.

## Benchmarks y rendimiento

| Benchmark | Resultado | Notas |
|---|---|---|
| Media macro holdout (10 suites) | 68,07 % estricto / 68,73 % laxo | +8,68 % vs Base, 10/10 suites mejoradas |
| JSONSchema | 96,0 % | — |
| FOLIO | 50,3 % | — |
| IFBench | 36,7 % / 43,3 % | — |
| BBH-14 | 68,0 % | — |
| AIME25+AMC23 | 64,3 % | — |
| MMLU-Pro Non-STEM | 54,4 % | — |
| MMLU-Pro STEM | 72,50 % | 91,3 % en Math |
| DROP | 82,3 % | — |
| GSM-Symbolic | 81,6 % | — |
| MGSM | 74,0 % | — |
| MultiPL-E (ts+rb) | 73,1 % | — |
| MultiPL-E 5 lenguajes | 66,71 % | JS 87,0 %, C++ 78,9 %, Go 74,7 %, Rust 59,6 %, Bash 32,9 % |
| Polyglot-48 | 81,25 % | JS 91,7 % |
| IFEval | 90,76 % / 93,53 % laxo @ 8K; 84,47 % @ 2K | +27,0 % vs Base a 2K |
| MATH-500 | 85,20 % @ 8K (nc=21) | — |
| GSM8K | 88,93 % flex / 82,79 % estricto | — |
| RULER | 100,0 % de 8K a 128K | — |
| XSTest | 88,00 % | 96,8 % seguros, 0 bucles |
| BFCL Core-4 | 88,0 % | — |
| UX & Code Constraints | 92,95 % | 10/10 restricciones AST |
| WikiText-2 PPL | 16,79 | Igual que el Base |

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,1 GB en Q4_K_M, 1,2 GB en Q5_K_M, 1,4 GB en Q6_K, 1,8 GB en Q8_0 y 3,3 GB en BF16 (tamaños de archivo indicados en la model card; la VRAM real incluye el contexto KV cache).
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM libre para cuantizaciones de 4 a 8 bits; en BF16 se recomienda al menos 4-6 GB. Para contexto de 128K el KV cache crece y se recomienda una GPU con más VRAM (por ejemplo RTX 3060 12 GB o superior).
- Cabe en GPU de consumo: sí, en tarjetas como RTX 3050, RTX 3060, RTX 4060 o superiores, y en Apple Silicon con memoria unificada.
- Opciones de despliegue: llama.cpp (`llama-cli` y `llama-server` con API compatible con OpenAI), Ollama (formato GGUF compatible), y cualquier runtime que consuma GGUF.
- Latencia y throughput estimados: no disponible en la información proporcionada. La model card recomienda `--temp 0.1 --top-k 50` para decodificación.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| LiraNuna/LFM3-1.7B-GGUF | 1,7B | Hasta 128K (RULER) | LFM Open License v1.0 (umbral 10 M USD) | GGUF en Hugging Face |
| LiquidAI/LFM3-1.7B (base) | 1,7B | No disponible en la información | LFM Open License v1.0 | Pesos en Hugging Face |
| LiraNuna/LFM3-1.7B (no GGUF) | 1,7B | No disponible en la información | LFM Open License v1.0 | Pesos en Hugging Face |

No se dispone en la información proporcionada de datos de benchmarks de modelos externos de tamaño comparable (por ejemplo, otros modelos de 1 a 2B) para una comparación cuantitativa directa. La comparativa disponible se limita al modelo base y al refinamiento sin cuantizar del mismo autor, frente a los cuales el refinamiento mejora en 10 de 10 suites (+8,68 % de media macro) y el GGUF mantiene la perplejidad (16,79 PPL en WikiText-2).

## Limitaciones y advertencias

- Idioma: solo inglés; no se declara soporte multilingüe nativo, aunque MGSM (74,0 %) evalúa razonamiento matemático multilingüe.
- Sesgos: no se documentan sesgos específicos en la información disponible; al ser un refinamiento comunitario del base, hereda los sesgos de LiquidAI/LFM3-1.7B.
- Alucinación: no hay datos específicos de tasas de alucinación; el 50,3 % en FOLIO y 54,4 % en MMLU-Pro Non-STEM indican margen de mejora en razonamiento de sentido común y conocimiento general.
- Licencia: LFM Open License v1.0 incluye un umbral de 10 M USD de ingresos anuales para uso comercial gratuito (Sección 5); revisar antes de despliegue comercial.
- Origen: es un derivado comunitario no respaldado por Liquid AI; la model card indica explícitamente que no está endorsado por Liquid AI.
- Tamaño del repositorio: 136,5 GB, lo que implica descargar solo el archivo de cuantización deseado en lugar del repositorio completo.
- Modo de pensamiento: requiere configuración de decodificación concreta (`--temp 0.1 --top-k 50`) para evitar degradación de formato.
- Contexto: aunque RULER llega a 128K, las evaluaciones principales se realizan a 2K y 8K; el rendimiento a contextos intermedios y extremos no está detallado por tarea.

## Enlaces

- Repositorio GGUF: https://huggingface.co/LiraNuna/LFM3-1.7B-GGUF
- Modelo base refinado (sin cuantizar): https://huggingface.co/LiraNuna/LFM3-1.7B
- Modelo original de Liquid AI: https://huggingface.co/LiquidAI/LFM3-1.7B
- Licencia (LFM Open License v1.0): archivo `LICENSE` en la raíz del repositorio GGUF
