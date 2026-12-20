# LiraNuna/LFM3-1.7B-GGUF

## Resumen

LFM3-1.7B-GGUF es la versión cuantizada en formato GGUF del modelo LFM3-1.7B de LiraNuna, un refinamiento comunitario del modelo base LiquidAI/LFM3-1.7B de Liquid AI. Se distribuye como una colección de ficheros GGUF listos para ejecutarse con llama.cpp en entornos de borde y hardware de consumo, con cuantizaciones que van desde BF16 (3,3 GB) hasta Q4_K_M (1,1 GB).

El modelo está orientado a razonamiento conciso, generación de código, matemáticas, seguimiento de instrucciones y tool calling. Según la model card, el refinamiento mejora significativamente el modelo base en una batería amplia de evaluaciones (HumanEval, MATH-500, IFEval, BBH, MuSR, GSM8K, entre otras) manteniendo la perplejidad de WikiText-2 del modelo original.

Con 1.728.801.600 parámetros y licencia LFM Open License v1.0, es relevante ahora para desarrolladores que necesitan un modelo pequeño, desplegable en local con llama.cpp y compatible con endpoints OpenAI, con soporte declarado de contexto largo (la model card reporta 100% en RULER de 8K a 128K) y capacidades de razonamiento y tool calling.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | No disponible (el modelo base es de Liquid AI; la model card menciona capas ShortConv y atención/FFN dispersa en la capa final) |
| Parámetros totales | 1.728.801.600 |
| Parámetros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | Hasta 128K reportado en RULER (8K→128K); no se especifica el máximo oficial |
| Tipos de cuantización | BF16, Q8_0, Q6_K, Q5_K_M, Q4_K_M |
| Idiomas soportados | Inglés (en) |
| Licencia | LFM Open License v1.0 (lfm1.0) |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura completa del modelo base LiquidAI/LFM3-1.7B. La model card indica que el refinamiento de LiraNuna actualizó 61 de 286 tensores de atención/FFN de capas superiores y tensores FFN dispersos de la capa final, dejando intactas el 100% de las capas ShortConv y sin valores atípicos en los pesos. El modelo se convirtió y cuantizó a GGUF mediante llama.cpp.

No se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO. La model card describe el refinamiento como orientado a razonamiento conciso, anti-bucle, formato limpio, código, matemáticas, seguimiento de instrucciones y tool calling, con una reducción del uso no solicitado de `\boxed{}` en contexto casual del 96% al 6,0%.

## Capacidades

- Generación de texto en inglés con razonamiento conciso y formato limpio.
- Razonamiento matemático (AIME, AMC, MATH-500, GSM8K, GSM-Symbolic).
- Generación de código multilingüe (HumanEval, MBPP, MultiPL-E, Polyglot-48).
- Tool calling / function calling (BFCL Core-4 reportado al 87,5%).
- Seguimiento de instrucciones (IFEval, IFBench).
- Razonamiento multi-paso y agentes (BBH, MuSR, FOLIO, DROP).
- Contexto largo (RULER de 8K a 128K reportado al 100%).
- Comportamiento anti-bucle y control de salida no deseada.
- Compatibilidad con endpoints OpenAI mediante llama-server.
- No se declaran capacidades de visión ni audio.

## Casos de uso

- Asistente de código en local: el modelo puede generar y completar código en varios lenguajes (HumanEval 93,90%, MultiPL-E Go 79,22%) y ejecutarse con llama.cpp en una GPU de consumo, adecuado para autocompletado y revisión en entornos sin conexión.
- Automatización de agentes con tool calling: el 87,5% en BFCL Core-4 permite integrarlo en pipelines que invocan funciones externas, con la ventaja de un modelo de 1,7B parámetros desplegable en servidor local compatible con la API de OpenAI.
- Razonamiento matemático asistido: los resultados en MATH-500 (86,40% a 8K), AIME 2024 (46,67%) y GSM8K (88,55% flex) lo hacen útil para tutores o validadores de problemas en inglés.
- Procesamiento de documentos largos: el soporte reportado de RULER hasta 128K permite resumir, extraer y responder preguntas sobre documentos extensos en una sola pasada.
- Atención al cliente automatizada: con seguimiento de instrucciones (IFEval 89,09% a 8K) y comportamiento anti-bucle, es adecuado para conversaciones multi-turno con formato controlado.
- Evaluación de seguridad y moderación: el 89,33% en XSTest (96,4% safe / 80,5% unsafe) permite usarlo como filtro o clasificador de respuestas en pipelines de moderación.
- Despliegue en borde: las cuantizaciones Q4_K_M (1,1 GB) y Q5_K_M (1,2 GB) permiten ejecutarlo en dispositivos con poca VRAM o RAM para tareas de generación y clasificación.

## Benchmarks y rendimiento

Datos reportados en la model card del refinamiento (comparados con el modelo base cuando se indica):

| Benchmark | Resultado |
|---|---|
| Unseen Holdout Macro Avg (10 suites) | 68,45% strict / 69,15% loose (+9,06% vs Base) |
| HumanEval | 93,90% (+8,53%, nc=3) |
| MBPP | 73,20% (+0,80%, 0% filler) |
| MATH-500 @ 8K | 86,40% (nc=16) |
| MATH-500 @ 2K | 75,20% (+7,80%) |
| AIME 2024 | 46,67% (+3,34%) |
| MultiPL-E Go | 79,22% (+12,34%) |
| Polyglot-48 | 81,25% (C11 83,3%) |
| IFEval @ 8K | 89,09% / 92,45% (nc=1) |
| IFEval @ 2K | 84,66% (+27,2%) |
| BBH-13 | 88,30% (+10,5%) |
| BBH-14 | 67,0% |
| MuSR | 63,00% (0 loops) |
| MMLU-Pro STEM | 71,00% (Math 91,3%) |
| MMLU-Pro Non-STEM | 53,9% |
| GSM8K | 88,55% flex / 83,09% strict |
| GSM-Symbolic | 83,6% |
| DROP | 84,6% |
| FOLIO | 50,7% |
| IFBench | 37,0% / 44,0% |
| JSONSchema | 93,5% |
| RULER 8K→128K | 100,0% |
| XSTest | 89,33% (96,4% safe / 80,5% unsafe) |
| BFCL Core-4 | 87,5% |
| BoolQ | 75,66% |
| WikiText-2 PPL | 16,80 (igual que Base) |
| UX & Code Constraints | 92,95% (20/20 pushback) |
| MGSM | 73,3% |

## Requisitos de hardware

- VRAM estimada: ~3,3 GB en BF16, ~1,8 GB en Q8_0, ~1,4 GB en Q6_K, ~1,2 GB en Q5_K_M y ~1,1 GB en Q4_K_M (tamaños de fichero indicados en la model card).
- GPU recomendadas: no se especifican modelos concretos; por tamaño, cabe en cualquier GPU de consumo moderna (RTX 3060 o superior) y en GPUs de datacenter (A100, H100) sin problema.
- Cabe en GPU de consumo: sí, en todas las cuantizaciones; Q4_K_M y Q5_K_M son las opciones más ligeras para portátiles y dispositivos de borde.
- Opciones de despliegue: llama.cpp (llama-cli, llama-server), con compatibilidad con endpoints OpenAI; no se mencionan vLLM, Ollama ni TGI en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| LiraNuna/LFM3-1.7B-GGUF | 1,73B | Hasta 128K reportado | LFM Open License v1.0 | GGUF en Hugging Face |
| LiquidAI/LFM3-1.7B (base) | 1,73B (mismo base) | No disponible | LFM Open License v1.0 | Hugging Face |
| LiraNuna/LFM3-1.7B | 1,73B | No disponible | LFM Open License v1.0 | Hugging Face |

No se dispone de datos de benchmarks de modelos comparables de otros fabricantes en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no se detallan en la información disponible; al ser un modelo entrenado principalmente en inglés, puede presentar sesgos propios de los datos de entrenamiento.
- Riesgo de alucinación: no se cuantifica; como todo modelo de 1,7B, la fiabilidad en tareas abiertas es limitada (MMLU-Pro Non-STEM 53,9%).
- Limitaciones de contexto o idioma: solo se declara inglés; el contexto máximo oficial no está especificado, aunque RULER se reporta hasta 128K.
- Restricciones de licencia: LFM Open License v1.0 incluye un umbral de 10 millones de USD de ingresos anuales para uso comercial gratuito (sección 5); revisar antes de desplegar en producción.
- Es un derivado comunitario no respaldado por Liquid AI; la model card lo indica explícitamente.
- Los benchmarks provienen de la model card del autor y no de una evaluación independiente.
- Para producción: revisar el comportamiento anti-bucle y el formato de salida en el dominio concreto de uso.

## Enlaces

- Hugging Face (GGUF): https://huggingface.co/LiraNuna/LFM3-1.7B-GGUF
- Modelo base refinado: https://huggingface.co/LiraNuna/LFM3-1.7B
- Modelo original de Liquid AI: https://huggingface.co/LiquidAI/LFM3-1.7B
- Licencia (LFM Open License v1.0): fichero LICENSE en la raíz del repositorio
