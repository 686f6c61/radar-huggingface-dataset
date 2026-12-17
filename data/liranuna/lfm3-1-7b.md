# LiraNuna/LFM3-1.7B

## Resumen

LiraNuna/LFM3-1.7B es un refinamiento del modelo base LiquidAI/LFM3-1.7B, desarrollado por el usuario LiraNuna sobre la arquitectura LFM3 de Liquid AI. Se trata de un ajuste fino en precisión bf16 orientado a mejorar el razonamiento conciso, la eliminación de bucles repetitivos en la generación, el formato limpio de respuestas, la programación políglota (7 lenguajes compilados), las matemáticas, el seguimiento de instrucciones y el uso de herramientas (tool calling).

El modelo conserva el tamaño del original: 1.728.801.536 parámetros totales (aproximadamente 1,7 mil millones), con una ventana de contexto que el autor verifica hasta 128K tokens. Su relevancia radica en que, partiendo de un modelo pequeño, consigue mejoras sustanciales en benchmarks públicos sin pérdida de perplejidad en modelado de lenguaje (16,79 PPL en WikiText-2) y sin tocar las capas ShortConv del modelo base.

La ficha se basa exclusivamente en la información pública disponible en Hugging Face; los datos no confirmados se marcan como "no disponible".

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | LFM3 (Liquid AI), transformer con capas ShortConv; requiere `custom_code` y `trust_remote_code=True` |
| Parámetros totales | 1.728.801.536 |
| Parámetros activos | no disponible (no es MoE según la información disponible) |
| Longitud de contexto | hasta 128K tokens (verificado en RULER 8K–128K) |
| Tipos de cuantización | BF16 (repo principal); GGUF con BF16, Q8_0, Q6_K, Q5_K_M y Q4_K_M en el repo LiraNuna/LFM3-1.7B-GGUF |
| Idiomas soportados | inglés (etiqueta oficial); evaluación multilingüe en MGSM (es, de, ja) |
| Licencia | lfm1.0 (etiqueta `license: other`, `license_name: lfm1.0`) |
| Formato de pesos | safetensors (repo principal); GGUF (repo de cuantizaciones) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura LFM3 de Liquid AI, una familia de transformers con capas ShortConv (convoluciones de estado corto) que gestionan el caché de contexto durante la generación multi-token. El repositorio incluye código personalizado (`custom_code`) y el autor advierte que, al cargar con `transformers` y `trust_remote_code=True`, hay que fijar la versión `transformers==5.23.0`, ya que la 5.24.1 rompe el manejo de `past_key_values` y del caché ShortConv de `Lfm3ForCausalLM`. Los usuarios de llama.cpp/GGUF no se ven afectados.

El entrenamiento consiste en un ajuste fino en bf16 sobre LiquidAI/LFM3-1.7B. La model card indica que el 100 % de las capas ShortConv permanecen intactas y que no hay pérdida de perplejidad en modelado de lenguaje (16,79 PPL en WikiText-2). El autor reporta haber verificado el resultado sobre aproximadamente 16.000 ítems de benchmarks públicos más un conjunto de retención ciego de 10 suites (n = 2.813), sin contaminación de benchmarks. No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO.

## Capacidades

- Generación de texto conversacional en inglés con respuestas concisas y formato limpio.
- Razonamiento matemático y de competición: AIME 2024/2025, AMC23, GSM8K, GSM-Symbolic, MATH-500.
- Razonamiento lógico y de sentido común: BBH, ZebraLogic, MuSR, FOLIO.
- Programación políglota: JavaScript, C++, Go, Rust, Bash, TypeScript, Ruby, C11 y Python (HumanEval, HumanEval+, MBPP, MultiPL-E, Polyglot-48).
- Seguimiento de instrucciones estricto: IFEval, IFBench, JSONSchemaBench.
- Tool calling / function calling y salida JSON compatible con esquemas (JSONSchemaBench 96,00 %).
- Razonamiento multi-paso y agentes: etiquetas think para modo de razonamiento, con supresión de bucles repetitivos.
- Recuperación en contexto largo hasta 128K tokens (RULER 100 % en 8K, 32K, 64K y 128K).
- Capacidades multilingües parciales: MGSM con resultados en español (83,3 %), alemán (73,3 %) y japonés (73,3 %).
- Abstención honesta ante hechos desconocidos y calibración en conversaciones de dos turnos.
- Restricciones de código verificadas por AST (10/10 en la suite del autor).

## Casos de uso

- Asistente de programación en producción: el modelo genera código en siete lenguajes compilados con resultados verificados (JavaScript 86,96 %, C++ 78,88 %, Go 74,68 %, Rust 59,62 %, Bash 32,91 % en MultiPL-E) y puede integrarse en pipelines de CI/CD para sugerencias de código o generación de tests con tool calling.
- Atención al cliente automatizada: con ventana de hasta 128K tokens y RULER al 100 % en todos los niveles evaluados, puede gestionar conversaciones multi-turno con historial extenso y recuperación fiable de información.
- Generación de JSON y llamadas a herramientas: JSONSchemaBench al 96,00 % con 98,5 % de sintaxis válida lo hace adecuado para orquestación de agentes que requieren salida estructurada y function calling fiable.
- Tutoría matemática y resolución de problemas: MATH-500 al 85,20 % en 8K y GSM8K al 82,79 % estricto permiten usarlo en asistentes educativos que explican paso a paso, con formato limpio sin `\boxed{}` no solicitado (7,5 % frente al 96 % del base).
- Extracción y análisis de documentos largos: DROP con 82,26 % F1 y 78,0 % EM, junto con el contexto de 128K, lo hacen útil para preguntas y respuestas sobre contratos, informes o artículos extensos.
- Evaluación de modelos y benchmarking interno: al ser un refinamiento verificado sobre 16.000 ítems con conjunto de retención ciego, sirve como referencia para comparar técnicas de ajuste fino en modelos pequeños.
- Despliegue en entornos con recursos limitados: con 1,7B parámetros y cuantizaciones GGUF hasta Q4_K_M, puede ejecutarse en GPU de consumo para prototipos, clasificación de texto o generación asistida en local.

## Benchmarks y rendimiento

Resultados reportados por el autor (modelo frente a LiquidAI/LFM3-1.7B base):

| Benchmark | Base | LiraNuna/LFM3-1.7B | Diferencia |
|---|---|---|---|
| Macro media (holdout 10 suites, n=2.813) | 59,39 % | 68,07 % estricto / 68,73 % laxo | +8,68 / +8,64 |
| JSONSchemaBench | 74,50 % | 96,00 % | +21,50 |
| FOLIO | 37,40 % | 50,25 % | +12,85 |
| IFBench (prompt-strict / loose) | 25,30 % / 31,96 % | 36,67 % / 43,33 % | +11,37 / +11,37 |
| BBH-14 Unseen | 57,00 % | 68,04 % | +11,04 |
| AIME25 + AMC23 | 57,10 % | 64,29 % (AIME25 43,3 %, AMC23 80,0 %) | +7,19 |
| MMLU-Pro Non-STEM | 49,20 % | 54,44 % | +5,24 |
| DROP (F1 / EM) | 77,40 % / 73,14 % | 82,26 % / 78,0 % | +4,86 |
| GSM-Symbolic | 77,20 % | 81,60 % | +4,40 |
| MGSM | 69,70 % | 74,00 % | +4,30 |
| MultiPL-E (ts+rb) | 69,10 % | 73,12 % | +4,02 |
| MultiPL-E 5 lenguajes | 62,91 % | 66,71 % (527/790) | +3,80 |
| IFEval @ 8K (prompt-strict / loose) | 88,91 % / 91,49 % | 90,76 % / 93,53 % | +1,85 / +2,04 |
| MATH-500 @ 8K | 85,20 % (referencia del autor) | 85,20 % (426/500) | no disponible |
| GSM8K 5-shot FULL (estricto) | 27,29 % | 82,79 % (1.092/1.319) | +55,50 |
| MMLU-Pro STEM CoT | 66,00 % | 72,50 % (290/400) | +6,50 |
| HumanEval / HumanEval+ | no disponible | 90,85 % / 77,44 % | no disponible |
| MBPP FULL / MBPP+ | no disponible | 69,80 % / 73,81 % | no disponible |
| BBH-13 FULL | no disponible | 88,30 % (2.778/3.146) | no disponible |
| RULER 8K–128K | no disponible | 100,00 % (36/36) | no disponible |

Nota: algunos valores base no se detallan en la información disponible; donde el autor no indica comparación, se marca como "no disponible". No se han inventado cifras.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita en la información proporcionada. Con 1,7B parámetros, las cuantizaciones GGUF Q4_K_M y Q5_K_M del repo asociado permiten estimar un uso de memoria reducido, pero el dato exacto no está publicado.
- GPU recomendadas: no disponible. Por tamaño (1,7B), el modelo es compatible con GPU de consumo, aunque el autor no publica recomendaciones concretas.
- Cabe en GPU de consumo: sí previsiblemente en tarjetas con 8 GB o más en cuantizaciones Q4_K_M/Q5_K_M; sin confirmación oficial en la información disponible.
- Opciones de despliegue: `transformers` con `trust_remote_code=True` y versión fijada `transformers==5.23.0`; llama.cpp / GGUF a través de LiraNuna/LFM3-1.7B-GGUF; compatibilidad con endpoints (`endpoints_compatible` en los tags). No se mencionan vLLM, Ollama ni TGI en la información disponible.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| LiraNuna/LFM3-1.7B | 1,73B | hasta 128K | lfm1.0 | Hugging Face (2.735 descargas) | Refinamiento bf16 del LFM3 base; GGUF disponible |
| LiquidAI/LFM3-1.7B | 1,73B | no disponible | lfm1.0 | Hugging Face | Modelo base; el refinamiento mejora +8,68 % en macro holdout |
| Otros modelos de ~1,7B | no disponible | no disponible | no disponible | no disponible | No se han identificado alternativas concretas en la información proporcionada |

No se dispone de datos comparativos de otros modelos de la misma categoría en la información proporcionada; la única comparación documentada es frente al modelo base.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos específicos en la información disponible.
- Riesgo de alucinación: el autor reporta mejoras en abstención honesta (25/30 en la suite de UX) y 0 % de alucinación de etiquetas tool_call en MMLU-Pro STEM, pero no se ofrecen garantías generales.
- Limitaciones de idioma: la etiqueta oficial es solo inglés; aunque MGSM muestra resultados en español, alemán y japonés, el soporte multilingüe no está declarado oficialmente.
- Restricciones de licencia: licencia lfm1.0 (etiqueta `license: other`); deben revisarse los términos de uso comercial en el archivo LICENSE del repositorio antes de desplegar en producción.
- Compatibilidad de versiones: con `transformers` hay que fijar la versión 5.23.0; la 5.24.1 rompe el caché de `Lfm3ForCausalLM` durante la generación multi-token.
- Tamaño del repositorio: 51,9 GB, considerable para un modelo de 1,7B, lo que puede afectar al almacenamiento y a la descarga.
- Rendimiento desigual por tarea: Bash en MultiPL-E queda en 32,91 % y la suite de UX reporta 20 timeouts; conviene validar en el dominio concreto antes de producción.
- Fecha de creación del repositorio (2026-11-24) y actualización (2026-12-14): verificar que la información siga vigente.
- No se han publicado resultados de benchmarks independientes fuera de los del propio autor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/LiraNuna/LFM3-1.7B
- Cuantizaciones GGUF: https://huggingface.co/LiraNuna/LFM3-1.7B-GGUF
- Modelo base: https://huggingface.co/LiquidAI/LFM3-1.7B
- Licencia: archivo LICENSE en el repositorio del modelo (https://huggingface.co/LiraNuna/LFM3-1.7B/blob/main/LICENSE)
- No se han encontrado papers, blogs, repositorios adicionales ni demos en la información proporcionada.
