# Carangueijo-Labs/Carangas-4B

## Resumen

Carangas-4B es un modelo de lenguaje denso de 4,2 mil millones de parámetros desarrollado por Carangueijo Labs, un laboratorio centrado en modelos abiertos para portugués de Brasil. Se trata de un ajuste fino del modelo base Qwen/Qwen3.5-4B, orientado a uso local diario, con especial énfasis en portugués brasileño (pt-BR) y capacidades de tool calling multi-turno.

El modelo se construye mediante destilación de logits Top-64 desde Qwen/Qwen3.8-27B, seguida de RPO on-policy, calibración de voz PT-BR y una fusión lineal de pesos con el modelo base (α = 0,65). Su propuesta diferencial es ofrecer un modelo pequeño (2,74 GB en cuantización Q4_K_M) con un rendimiento medio general del 68,86 % en la batería de evaluación del autor, superando ligeramente al Qwen/Qwen3.5-4B base (68,42 %).

Es relevante ahora porque demuestra que es posible obtener mejoras medibles en un modelo de 4B mediante destilación de un profesor abierto de 27B y fusión de pesos, manteniendo licencia Apache-2.0 y sin destilación de modelos cerrados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivado de Qwen/Qwen3.5-4B) |
| Parametros totales | 4.205.751.296 (4,2B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q4_K_M (con imatrix PT-BR), Q8_0, BF16, MLX 8-bit |
| Idiomas soportados | Portugues (pt-BR) e ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | Safetensors (repo de 16,8 GB); GGUF disponible segun la model card |

## Arquitectura y entrenamiento

El modelo parte de la arquitectura densa de Qwen/Qwen3.5-4B (4,2B parámetros). El entrenamiento combina varias etapas: destilación de logits Top-64 por buckets desde el modelo denso Qwen/Qwen3.8-27B (con 0,70 de KL en código y razonamiento, y 0,65 de entropía cruzada en PT-BR); RPO on-policy (DPO más 0,15 de NLL en MBPP, MATH y GSM8K); calibración de voz PT-BR con 50 % de replay; y una fusión lineal de pesos con Qwen/Qwen3.5-4B con α = 0,65. Según la model card, esta fusión recuperó 3,66 puntos porcentuales en HumanEval y elevó BLUEX y MMLU-Pro por encima de ambos modelos de origen.

El corpus de entrenamiento es el Super-Corpus v3, con 44.531 ejemplos curados y una composición de 41,5 % PT-BR y cultura brasileña, 34,1 % código, 16,1 % razonamiento y matemáticas, y 8,2 % tool calling. La model card declara que no se usó destilación de modelos cerrados, solo profesores y datos de peso abierto con licencia Apache-2.0. La cuantización GGUF Q4_K_M se calibró con una imatrix PT-BR de 80 chunks.

## Capacidades

- Generación de texto en portugués brasileño e inglés, con calibración específica de voz PT-BR.
- Razonamiento y matemáticas en modo directo (sin cadena de pensamiento larga), con resultados moderados en ENEM y BLUEX.
- Generación de código: 80,49 % de pass@1 en HumanEval (132/164).
- Tool calling y function calling multi-turno: 7/8 (87,5 %) en una suite de 8 pruebas en PT-BR, sin falsos disparos.
- Soporte de agentes multi-paso, con recuperación de errores y negativa a invocar herramientas desconocidas.
- Modo de pensamiento desactivado por defecto (`enable_thinking=False`); activar el modo de razonamiento largo puede producir bloques de etiquetas think vacíos.
- Estilo de salida sin muletillas: la model card reporta 0 guiones largos y 0 clichés de IA en su suite de pruebas en PT-BR.
- Capacidades multilingües limitadas a portugués e inglés.

## Casos de uso

- Atención al cliente automatizada en portugués de Brasil: el modelo gestiona conversaciones multi-turno con corrección de slots y preguntas aclaratorias sin alucinar herramientas, gracias a su entrenamiento específico en tool calling PT-BR (7/8 en la suite del autor).
- Asistentes locales en portugués: al ocupar 2,74 GB en Q4_K_M, puede ejecutarse en portátiles y estaciones de trabajo sin GPU dedicada, ofreciendo respuestas directas y rápidas con `enable_thinking=False`.
- Generación de código en pipelines de desarrollo: con 80,49 % en HumanEval y soporte de tool calling, es adecuado para autocompletado, generación de tests y asistencia en editores integrados.
- Automatización de flujos con herramientas: el soporte de function calling multi-turno permite construir agentes que consultan APIs, gestionan fechas y corrigen parámetros en conversaciones encadenadas.
- Procesamiento de texto en portugués brasileño: clasificación, resumen y reescritura de contenidos con voz PT-BR calibrada, evitando muletillas típicas de modelos generalistas.
- Evaluación educativa y tutoría: su rendimiento en ENEM (76,03 %) y BLUEX (68,73 %) lo hace útil para responder preguntas de exámenes brasileños, aunque con limitaciones en matemáticas.
- Prototipado de agentes en entornos con restricciones de licencia: al ser Apache-2.0, puede integrarse en productos comerciales sin restricciones de uso.

## Benchmarks y rendimiento

| Modelo | Parametros | ENEM (1.431) | BLUEX (809) | MMLU-Pro (500) | HumanEval pass@1 (164) | Media |
|---|---:|---:|---:|---:|---:|---:|
| Carangas-4B (v2) | 4,2B denso | 76,03 % | 68,73 % | 50,20 % | 80,49 % (132/164) | 68,86 % |
| Qwen/Qwen3.5-4B (base) | 4,2B denso | 74,21 % | 67,74 % | 48,20 % | 83,54 % (137/164) | 68,42 % |
| Carangas-26B | 26,4B MoE (5,4B act.) | 67,18 % | 65,64 % | 55,00 % | 78,05 % (128/164) | 66,47 % |
| maritaca-ai/S5-nano | 4,2B denso | 79,47 % | 69,46 % | 45,80 % | 65,85 % (108/164) | 65,15 % |
| Qwen/Qwen3-4B | 4,0B denso | 69,81 % | 58,10 % | 36,00 % | 79,27 % (130/164) | 60,79 % |
| Polygl0t/Tucano3-4B-Instruct | 4,0B denso | 74,49 % | 65,39 % | 29,60 % | 49,39 % (81/164) | 54,72 % |

Todas las evaluaciones se realizaron con el mismo arnés determinista (`mode=instruct`, `enable_thinking=False`, decodificación greedy en HumanEval). El HumanEval de Carangas-26B se midió sobre GGUF q8_0; el resto, en BF16.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 2,74 GB en Q4_K_M, alrededor de 4,5 GB en Q8_0 y unos 8,4 GB en BF16 (solo pesos).
- GPU recomendadas: cualquier GPU con 8 GB o más de VRAM para BF16; GPUs de 4 GB o integradas para Q4_K_M.
- Cabe en GPU de consumo: sí, en tarjetas como RTX 3060, RTX 4060, RTX 4070 o superiores con cuantización Q4_K_M; también en Apple Silicon mediante MLX 8-bit.
- Opciones de despliegue: llama.cpp, Ollama, vLLM y TGI para BF16; llama.cpp y Ollama para GGUF; MLX para Apple Silicon.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Media benchmarks | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Carangas-4B | 4,2B denso | No disponible | 68,86 % | Apache-2.0 | Hugging Face (56 descargas) |
| Qwen/Qwen3.5-4B | 4,2B denso | No disponible | 68,42 % | No disponible en la ficha | Hugging Face |
| maritaca-ai/S5-nano | 4,2B denso | No disponible | 65,15 % | No disponible en la ficha | Hugging Face |
| Qwen/Qwen3-4B | 4,0B denso | No disponible | 60,79 % | No disponible en la ficha | Hugging Face |

Carangas-4B supera al modelo base en ENEM, BLUEX y MMLU-Pro, aunque queda ligeramente por detrás en HumanEval (80,49 % frente a 83,54 %). Frente a S5-nano, gana en media general y en HumanEval, pero pierde en ENEM y BLUEX.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos específicos en la información disponible.
- Riesgo de alucinación: la model card reporta cero acciones de herramienta alucinadas en su suite de pruebas, pero no se han publicado evaluaciones independientes de alucinación.
- Limitaciones de contexto o idioma: solo portugués e inglés; la longitud de contexto no está documentada.
- Restricciones de licencia: Apache-2.0 permite uso comercial sin restricciones, siempre que se mantengan los avisos de licencia.
- Matemáticas: es el área más débil del modelo (aproximadamente 34 % en ENEM para la versión 4B v1), debido a la ausencia de cadena de pensamiento larga.
- Modo de razonamiento: activar `enable_thinking=True` puede producir bloques de etiquetas think vacíos, ya que el modelo se entrenó con `enable_thinking=False`.
- Cuantización: la model card recomienda Q8_0 o MLX 8-bit para tareas factuales o estructuradas en modelos sub-1B; para el 4B, Q4_K_M con imatrix PT-BR es la opción recomendada.
- Advertencia de producción: los benchmarks son autoinformados por el autor con su propio arnés de evaluación; no se han verificado de forma independiente.

## Enlaces

- Hugging Face: https://huggingface.co/Carangueijo-Labs/Carangas-4B
- Informe técnico: https://huggingface.co/Carangueijo-Labs/Carangas-4B/blob/main/TRAINING_REPORT.md
- Documentación de la familia: https://github.com/Carangueijo-Labs/carangas-docs
