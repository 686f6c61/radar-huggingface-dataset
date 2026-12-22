# Carangueijo-Labs/Carangas-4B-GGUF

## Resumen

Carangas-4B-GGUF es la distribución en formato GGUF de Carangas-4B (v2), un modelo denso de 4.205.751.296 parámetros (~4,2B) desarrollado por Carangueijo Labs y derivado del modelo base Qwen/Qwen3.5-4B. Está orientado al portugués de Brasil y al inglés, con licencia Apache-2.0 y pesos abiertos, y se publica en dos cuantizaciones (Q4_K_M con imatrix calibrada en PT-BR y q8_0) para ejecución local en portátiles y GPU de consumo.

El modelo se construye mediante destilación de logits Top-64 desde un profesor denso Qwen/Qwen3.8-27B, RPO on-policy, calibración de voz en portugués de Brasil y una fusión lineal de pesos (α = 0,65) con el Qwen/Qwen3.5-4B base. Según la model card, alcanza un 68,86 % de media en su batería de evaluación (76,03 % en ENEM, 68,73 % en BLUEX, 50,20 % en MMLU-Pro y 80,49 % en HumanEval), por delante del Qwen/Qwen3.5-4B base (68,42 %) y de alternativas de 4B como S5-nano (65,15 %) o Qwen3-4B (60,79 %).

Su relevancia práctica reside en que ofrece un modelo de 4B ajustado al portugués de Brasil, con soporte declarado de tool calling multi-turno (7/8 en una suite de 8 pruebas) y una huella de memoria de 2,74 GB en Q4_K_M, lo que permite desplegarlo en equipos con 8 GB de RAM o GPU de 8 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivado de Qwen/Qwen3.5-4B) |
| Parametros totales | 4.205.751.296 (~4,2B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q4_K_M (2,74 GB, imatrix PT-BR) y q8_0 (4,48 GB) |
| Idiomas soportados | Portugues (pt-BR) e ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (safetensors no disponible en este repo) |

## Arquitectura y entrenamiento

Carangas-4B es un transformer denso de 4,2B de parámetros construido sobre Qwen/Qwen3.5-4B. La receta de entrenamiento descrita en la model card combina cuatro etapas: destilación de logits Top-64 por bucket desde el profesor denso Qwen/Qwen3.8-27B (0,70 KL en código y razonamiento, 0,65 CE en PT-BR), RPO on-policy (DPO más 0,15 NLL en MBPP, MATH y GSM8K), calibración de voz en portugués de Brasil con un 50 % de replay y, finalmente, una fusión lineal de pesos con α = 0,65 respecto al Qwen/Qwen3.5-4B base, que según el autor recupera 3,66 puntos porcentuales.

El corpus de entrenamiento, denominado Super-Corpus v3, consta de 44.531 ejemplos curados y está balanceado en cuatro bloques: portugués de Brasil y cultura brasileña (41,5 %), código (34,1 %), razonamiento y matemáticas (16,1 %) y tool calling (8,2 %). El autor declara que no se emplea destilación de modelos cerrados: todos los profesores y datos son de pesos abiertos con licencia Apache-2.0. No se especifica en la información disponible el número total de tokens de entrenamiento ni detalles de la arquitectura interna (número de capas, dimensión de atención o tipo de atención).

## Capacidades

- Generación de texto conversacional en portugués de Brasil e inglés.
- Razonamiento y resolución de problemas, con resultados declarados de 50,20 % en MMLU-Pro y 76,03 % en ENEM.
- Generación de código: 80,49 % de pass@1 en HumanEval (132/164).
- Tool calling y function calling multi-turno: 7/8 (87,5 %) en la suite de 8 pruebas de agentes en PT-BR, con 0 disparos falsos declarados.
- Razonamiento multi-paso y uso en flujos de agente, incluyendo corrección de slots en conversaciones multi-turno, petición de slots ausentes sin alucinar, rechazo de herramientas desconocidas y recuperación de errores.
- Modo de razonamiento desactivable: el modelo se entrenó con `enable_thinking=False` (respuestas directas); activar el modo de razonamiento largo puede producir bloques de etiquetas think vacíos.
- Capacidad multilingüe limitada a portugués e inglés.
- No se declaran capacidades de visión, audio ni modalidades adicionales.

## Casos de uso

- Atención al cliente en portugués de Brasil: el modelo gestiona conversaciones multi-turno con corrección de slots y petición de datos ausentes sin inventarlos, según la suite de agentes declarada (7/8). Su formato GGUF Q4_K_M de 2,74 GB permite ejecutarlo en el portátil del agente o en un servidor modesto.
- Asistentes locales de escritorio con llama.cpp, Ollama o LM Studio: el repositorio incluye un Q4_K_M calibrado con imatrix PT-BR pensado para equipos con 8 GB de RAM o una RTX 4060, lo que facilita asistentes offline sin conexión a la nube.
- Generación y revisión de código en pipelines de desarrollo: con 80,49 % en HumanEval y soporte de tool calling, puede integrarse como asistente de código en entornos de CI/CD o en editores que consuman una API compatible con OpenAI mediante `llama-server`.
- Educación y preparación de exámenes en Brasil: los resultados declarados de 76,03 % en ENEM y 68,73 % en BLUEX lo hacen adecuado para tutores de preguntas de examen y explicaciones en portugués, siempre con revisión humana.
- Procesamiento de texto en portugués con estilo controlado: la model card declara cero guiones largos y cero clichés de IA en su batería de pruebas en PT-BR, lo que resulta útil en generación de contenido editorial donde se quiere evitar ese registro.
- Prototipado de agentes con herramientas en entornos con recursos limitados: el soporte de function calling multi-turno y el tamaño reducido permiten validar flujos de agente (fechas ambiguas, corrección de parámetros, rechazo de herramientas no disponibles) antes de escalar a modelos mayores.
- Clasificación y extracción estructurada en inglés y portugués: el modelo puede usarse para tareas de extracción de campos y resúmenes en aplicaciones con requisitos de privacidad, al ejecutarse íntegramente en local.

## Benchmarks y rendimiento

Datos declarados por el autor en la model card, evaluados con `mode=instruct`, `enable_thinking=False`, splits completos y decodificación greedy en HumanEval:

| Modelo | Parametros | ENEM (1.431) | BLUEX (809) | MMLU-Pro (500) | HumanEval pass@1 (164) | Media |
|---|---|---:|---:|---:|---:|---:|
| Carangas-4B (v2) | 4,2B denso | 76,03 % | 68,73 % | 50,20 % | 80,49 % (132/164) | 68,86 % |
| Qwen/Qwen3.5-4B (base) | 4,2B denso | 74,21 % | 67,74 % | 48,20 % | 83,54 % (137/164) | 68,42 % |
| Carangas-26B | 26,4B Looped MoE (5,4B activos) | 67,18 % | 65,64 % | 55,00 % | 78,05 % (128/164) | 66,47 % |
| maritaca-ai/S5-nano | 4,2B denso | 79,47 % | 69,46 % | 45,80 % | 65,85 % (108/164) | 65,15 % |
| Qwen/Qwen3-4B | 4,0B denso | 69,81 % | 58,10 % | 36,00 % | 79,27 % (130/164) | 60,79 % |
| Polygl0t/Tucano3-4B-Instruct | 4,0B denso | 74,49 % | 65,39 % | 29,60 % | 49,39 % (81/164) | 54,72 % |

Nota del autor: todas las evaluaciones se realizaron en el mismo arnés determinista; el HumanEval de Carangas-26B se midió sobre GGUF q8_0 y el resto en BF16. Además, se declara 7/8 (87,5 %) en una suite de 8 pruebas de agentes multi-turno en PT-BR, igual que Qwen/Qwen3.5-4B y Qwen/Qwen3-4B.

## Requisitos de hardware

- VRAM/RAM para inferencia: Q4_K_M ocupa 2,74 GB y q8_0 ocupa 4,48 GB de pesos; hay que sumar la caché KV, cuyo tamaño depende de la longitud de contexto (no disponible en la información proporcionada).
- GPU recomendadas: el autor indica Q4_K_M para portátiles con 8 GB de RAM o una RTX 4060; q8_0 para Mac con 16 GB o GPU con 8 GB o más.
- Cabe en GPU de consumo: sí, en tarjetas con 8 GB o más de VRAM (RTX 4060 en adelante) usando Q4_K_M; q8_0 requiere más margen.
- Opciones de despliegue: llama.cpp (`llama-server` con API compatible con OpenAI y `llama-cli`), Ollama y LM Studio, según la model card. No se mencionan vLLM ni TGI.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Media en benchmarks del autor | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Carangas-4B (v2) GGUF | 4,2B denso | No disponible | 68,86 % | Apache-2.0 | Hugging Face (GGUF) |
| Qwen/Qwen3.5-4B | 4,2B denso | No disponible | 68,42 % | No disponible en la informacion | Hugging Face |
| maritaca-ai/S5-nano | 4,2B denso | No disponible | 65,15 % | No disponible en la informacion | Hugging Face |
| Qwen/Qwen3-4B | 4,0B denso | No disponible | 60,79 % | No disponible en la informacion | Hugging Face |
| Polygl0t/Tucano3-4B-Instruct | 4,0B denso | No disponible | 54,72 % | No disponible en la informacion | Hugging Face |

La comparativa se limita a los datos de la model card; no se dispone de contexto ni de licencias de los modelos de referencia en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos específicos en la información disponible; el entrenamiento está fuertemente sesgado hacia portugués de Brasil y cultura brasileña (41,5 % del corpus), lo que puede reducir el rendimiento en otros idiomas o contextos culturales.
- Riesgo de alucinación: no se publican tasas de alucinación; el autor destaca rechazos limpios y cero acciones de herramienta alucinadas en su suite de agentes, pero es una evaluación propia y de solo 8 pruebas.
- Limitaciones de contexto e idioma: la longitud de contexto no está disponible; los idiomas soportados son únicamente portugués e inglés.
- Modo de razonamiento: el modelo se entrenó con `enable_thinking=False`; activar el razonamiento largo puede generar bloques de etiquetas think vacíos.
- Matemáticas: el autor la señala como el área más débil de la familia (aproximadamente 34 % en el 4B v1), al no usar cadena de pensamiento larga.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero conviene verificar las obligaciones de atribución y las licencias de los modelos base y profesores citados (Qwen/Qwen3.5-4B y Qwen/Qwen3.8-27B), cuyos términos no se detallan en la información disponible.
- Caveat para producción: los benchmarks son autoinformados por el autor con su propio arnés y conjunto de pruebas; no hay verificación independiente. El repositorio GGUF no incluye pesos safetensors.
- Cuantización: para el modelo hermano de 0,8B el autor recomienda q8_0 en tareas factuales; para el 4B no se indica una advertencia equivalente, pero Q4_K_M introduce pérdida frente a q8_0.

## Enlaces

- Hugging Face (GGUF): https://huggingface.co/Carangueijo-Labs/Carangas-4B-GGUF
- Modelo base en pesos completos: https://huggingface.co/Carangueijo-Labs/Carangas-4B
- Informe técnico: https://huggingface.co/Carangueijo-Labs/Carangas-4B/blob/main/TRAINING_REPORT.md
- Documentación de la familia y apéndice de experimentos: https://github.com/Carangueijo-Labs/carangas-docs
- Modelo base de partida: https://huggingface.co/Qwen/Qwen3.5-4B
