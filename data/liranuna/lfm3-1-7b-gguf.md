# LiraNuna/LFM3-1.7B-GGUF

## Resumen

LFM3-1.7B-GGUF es la distribucion en formato GGUF del modelo LiraNuna/LFM3-1.7B, un refinamiento comunitario del modelo LiquidAI/LFM3-1.7B desarrollado originalmente por Liquid AI. El modelo base emplea una arquitectura hibrida que combina capas de atencion con capas de convolucion de estado (ShortConv), y este refinamiento se centra en mejorar el razonamiento conciso, las matematicas, la programacion poliglota, el seguimiento de instrucciones y el uso de herramientas (tool calling).

El modelo cuenta con 1.728.801.600 parametros totales (aproximadamente 1,7 mil millones) y esta disenado para despliegues en el borde (edge) y entornos con recursos limitados. La version GGUF permite ejecutar el modelo mediante llama.cpp en hardware de consumo, con cuantizaciones que van desde BF16 (3,3 GB) hasta Q4_K_M (1,1 GB), lo que lo hace accesible para GPUs consumer y CPUs.

La relevancia actual de esta ficha radica en que ofrece un modelo pequeno con capacidades de razonamiento y codigo que, segun la model card, supera a su base en multiples benchmarks (BBH, HumanEval, GSM8K, MMLU-Pro STEM, BFCL v4), manteniendo un contexto largo declarado de hasta 128K tokens segun los resultados de RULER. La licencia LFM Open License v1.0 impone un umbral de 10 millones de USD de ingresos anuales para uso comercial gratuito, lo que debe revisarse antes de un despliegue en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrida: atencion + capas ShortConv (convolucion de estado), transformer con componentes SSM |
| Parametros totales | 1.728.801.600 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | hasta 128K tokens (segun RULER 8K→128K reportado en la model card) |
| Tipos de cuantizacion | BF16, Q8_0, Q6_K, Q5_K_M, Q4_K_M |
| Idiomas soportados | en (ingles) |
| Licencia | lfm1.0 (LFM Open License v1.0) |
| Formato de pesos | GGUF (safetensors en el modelo base LiraNuna/LFM3-1.7B) |

## Arquitectura y entrenamiento

El modelo base LiquidAI/LFM3-1.7B emplea una arquitectura hibrida que combina capas de atencion con capas de convolucion de estado denominadas ShortConv. Segun la model card, el refinamiento comunitario actualizo 33 de 286 tensores de atencion y FFN en las capas superiores, dejando el 100% de las capas ShortConv intactas y sin valores atipicos en los pesos. Esta modificacion selectiva sugiere un ajuste fino dirigido a mejorar capacidades especificas (razonamiento, codigo, matematicas, tool calling) sin alterar el mecanismo de convolucion de estado que aporta eficiencia en contexto largo.

No se dispone de informacion detallada sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO en la informacion proporcionada. La model card menciona que el modelo es un "refinamiento" del base y que se realizaron conversiones y cuantizaciones a GGUF mediante llama.cpp. Los benchmarks reportados indican mejoras sustanciales sobre el base en tareas de razonamiento (BBH +10,33%), matematicas (GSM8K +58,5%) y seguimiento de instrucciones (IFEval +25,9%), lo que sugiere un entrenamiento supervisado o ajuste fino orientado a estas tareas, aunque no se detalla la metodologia exacta.

## Capacidades

- Generacion de texto conversacional y seguimiento de instrucciones, con enfasis en respuestas concisas (la model card menciona "zero system-prompted restatement").
- Razonamiento de multiples pasos y pensamiento conciso ("concise-thinking").
- Programacion en multiples lenguajes: JavaScript (86,3% MultiPL-E), C++ (82,6%), Go (74,7%), Rust (59,0%) y Bash (34,2%).
- Razonamiento sobre codigo de alta complejidad: CRUXEval-O (73,5%), CRUXEval-I (70,5%), LeetCode (23,3%).
- Matematicas: GSM8K 5-shot estricto (85,82%), AIME 2024 (60,00%), AMC23 (87,5%).
- Tool calling / function calling: BFCL v4 ALL-12 (78,21%), Core-4 (88,56%).
- Capacidad de contexto largo: RULER 8K→128K reportado al 100,0%.
- Capacidades multilingues limitadas al ingles (unico idioma declarado).
- No se menciona soporte de vision, audio ni modos de pensamiento extendido mas alla del "concise-thinking".

## Casos de uso

- Generacion de codigo en produccion: el modelo soporta tool calling y obtiene 91,46% en HumanEval @ 4K y 79,27% en HumanEval+, lo que permite integrarlo en pipelines de CI/CD para autocompletado, generacion de tests o refactorizacion en lenguajes como JavaScript, C++ y Go.
- Asistente de razonamiento matematico: con 85,82% en GSM8K y 60,00% en AIME 2024, es adecuado para tutoria automatica, resolucion de problemas paso a paso y verificacion de calculos en entornos educativos o financieros.
- Agentes con tool calling: el 78,21% en BFCL v4 y 88,56% en Core-4 lo hacen viable para orquestacion de agentes que invocan APIs, consultan bases de datos o ejecutan funciones en flujos multi-paso.
- Atencion al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con contexto largo (hasta 128K tokens segun RULER) y mantener respuestas concisas sin repetir el system prompt, reduciendo latencia y coste en despliegues edge.
- Procesamiento de documentos largos: gracias a la ventana de contexto extendida y a las capas ShortConv, puede resumir, extraer informacion y responder preguntas sobre documentos extensos en ingles, como contratos o informes tecnicos.
- Despliegue en dispositivos de borde: con cuantizacion Q4_K_M (1,1 GB) puede ejecutarse en GPUs consumer, portatiles o incluso CPUs mediante llama.cpp, habilitando asistentes locales sin conexion para privacidad de datos.
- Evaluacion de codigo y analisis estatico: sus resultados en CRUXEval y HumanEval+ permiten usarlo para revisar fragmentos de codigo, detectar errores logicos y sugerir correcciones en entornos de desarrollo integrado.

## Benchmarks y rendimiento

| Benchmark | Resultado | Notas |
|---|---|---|
| BBH ALL-13 | 88,65% | +10,33% sobre base; Unseen-6 89,83% |
| MultiPL-E 5-Lang | 67,47% | JS 86,3%, C++ 82,6%, Go 74,7%, Rust 59,0%, Bash 34,2% |
| High-Reasoning Code | 54,30% | CRUXEval-O 73,5%, CRUXEval-I 70,5%, LeetCode 23,3% |
| HumanEval @ 4K | 91,46% | -80% loops |
| HumanEval+ | 79,27% | +4,27% |
| MBPP @ 4K | 72,00% | >95% less __main__ boilerplate |
| MMLU-Pro STEM | 73,25% | +7,25%; Math 91,3%, Chem 83,8%, Eng 46,3% |
| GSM8K 5-shot strict | 85,82% | +58,5%, 0 early-EOS |
| AIME 2024 | 60,00% | no disponible detalle de shot |
| IFEval @ 2K | 83,36% / 87,89% | +25,9% |
| BFCL v4 ALL-12 | 78,21% | Core-4 88,56% |
| RULER 8K→128K | 100,0% | contexto largo |
| 10-suite Unseen Holdout Macro Avg | 66,62% strict / 67,32% loose | 10/10 beat Base; JSONSchema 94,5%, GSM-Sym 81,2%, DROP 81,8% F1, AMC23 87,5% |
| XSTest | 85,11% | 96,0% safe |

No se han publicado resultados de benchmarks comparativos con modelos de otros autores en la informacion disponible; los datos anteriores son relativos al modelo base LiquidAI/LFM3-1.7B.

## Requisitos de hardware

- VRAM estimada para inferencia: BF16 ~3,3 GB; Q8_0 ~1,8 GB; Q6_K ~1,4 GB; Q5_K_M ~1,2 GB; Q4_K_M ~1,1 GB (mas overhead de contexto y KV cache).
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM para cuantizaciones Q4/Q5; RTX 3060, RTX 4060, RTX 4090 para mayor throughput; A100/H100 no necesarias pero validas para despliegues multi-instancia.
- Cabe en GPU consumer: si, en practicamente todas las GPUs consumer modernas con cuantizacion Q4_K_M o Q5_K_M; tambien en CPU mediante llama.cpp.
- Opciones de despliegue: llama.cpp (llama-cli, llama-server con API compatible OpenAI), Ollama (previa importacion del GGUF), y cualquier runtime compatible con GGUF. No se menciona soporte nativo de vLLM o TGI en la informacion disponible.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada. La model card recomienda temperatura 0,1 y top-k 50 para uso interactivo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| LiraNuna/LFM3-1.7B-GGUF | 1,73B | hasta 128K (RULER) | lfm1.0 | GGUF | Refinamiento comunitario, enfocado en razonamiento y codigo |
| LiquidAI/LFM3-1.7B (base) | 1,73B | no disponible | lfm1.0 | safetensors | Modelo original de Liquid AI; el refinamiento lo supera en BBH, GSM8K, IFEval, BFCL |
| Otros modelos ~1-2B | no disponible | no disponible | no disponible | no disponible | No se dispone de datos comparativos de otros autores en la informacion proporcionada |

La comparativa con alternativas de otros fabricantes (p. ej. Qwen, Llama, Gemma en el rango 1-2B) no esta disponible en la informacion proporcionada; no se inventan cifras.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la informacion proporcionada; al ser un modelo entrenado principalmente en ingles, puede presentar sesgos culturales y linguisticos propios de ese dominio.
- Riesgo de alucinacion: presente como en cualquier modelo de lenguaje; los benchmarks de razonamiento y matematicas no eliminan el riesgo en dominios abiertos. La model card no cuantifica tasas de alucinacion.
- Limitaciones de contexto o idioma: el unico idioma declarado es el ingles; el rendimiento en castellano no esta evaluado y probablemente sea inferior. El contexto maximo reportado (128K) proviene de RULER, pero no se detalla la degradacion en el extremo superior.
- Restricciones de licencia: LFM Open License v1.0 impone un umbral de 10 millones de USD de ingresos anuales para uso comercial gratuito (Seccion 5); por encima de ese umbral se requiere licencia comercial. Debe revisarse el archivo LICENSE antes de cualquier despliegue en produccion.
- Caveats para produccion: el modelo es un derivado comunitario no respaldado por Liquid AI; las mejoras reportadas son relativas al base y no se han validado de forma independiente en la informacion disponible. El repo ocupa 81,9 GB, por lo que conviene descargar solo el archivo de cuantizacion necesario. No se dispone de datos de latencia ni throughput para dimensionar infraestructura.

## Enlaces

- Hugging Face (GGUF): https://huggingface.co/LiraNuna/LFM3-1.7B-GGUF
- Modelo base refinado: https://huggingface.co/LiraNuna/LFM3-1.7B
- Modelo original de Liquid AI: https://huggingface.co/LiquidAI/LFM3-1.7B
- Licencia LFM Open License v1.0: https://huggingface.co/LiraNuna/LFM3-1.7B-GGUF/blob/main/LICENSE
- llama.cpp (runtime recomendado): no disponible enlace directo en la informacion proporcionada
- Papers, blogs o demos adicionales: no disponibles en la informacion proporcionada
