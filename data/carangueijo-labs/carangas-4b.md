# Carangueijo-Labs/Carangas-4B

## Resumen

Carangas-4B es un modelo de lenguaje denso de 4.205.751.296 parámetros (~4,2B) desarrollado por Carangueijo-Labs, un laboratorio centrado en modelos abiertos para portugués de Brasil. Se trata de un ajuste fino (fine-tune) del modelo base Qwen/Qwen3.5-4B, orientado a uso diario en local con un tamaño reducido (2,74 GB en cuantización Q4_K_M) y una ventana de contexto no especificada en la documentación disponible.

El modelo se entrena mediante destilación de logits Per-Bucket Top-64 desde un profesor denso Qwen/Qwen3.8-27B, seguida de On-Policy RPO (DPO más término NLL de 0,15) sobre MBPP, MATH y GSM8K, y una calibración de voz en portugués de Brasil. La model card declara cero destilación de modelos cerrados, uso exclusivo de datos y profesores open-weight, y una política explícita anti-sobre-rechazo (anti-over-refusal) con cero guiones largos y cero clichés en el corpus de entrenamiento.

Su relevancia actual radica en que compite en la categoría de 4B densos con modelos portugueses como S5-nano y Tucano3-4B-Instruct, con resultados publicados en ENEM, BLUEX, MMLU-Pro y HumanEval, y con licencia Apache-2.0 que permite uso comercial sin restricciones adicionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (familia Qwen3.5, tag `qwen3_5_text`) |
| Parametros totales | 4.205.751.296 (~4,2B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q4_K_M documentada (2,74 GB); formatos adicionales no disponibles |
| Idiomas soportados | Portugues (pt, pt-BR) e ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (repo de 8,4 GB); GGUF implicito por la referencia a Q4_K_M |

## Arquitectura y entrenamiento

Carangas-4B es un transformer denso de 4,2B parámetros derivado de Qwen/Qwen3.5-4B. El entrenamiento se estructura en tres fases según la model card: primero, destilación de logits Per-Bucket Top-64 desde el profesor denso Qwen/Qwen3.8-27B, con objetivos de 0,70 KL en código y razonamiento y 0,65 CE en portugués de Brasil; segundo, On-Policy RPO que combina DPO con un término NLL de 0,15 sobre los conjuntos MBPP, MATH de secundaria y GSM8K; y tercero, una calibración ligera de voz en portugués de Brasil con 50% de replay para evitar olvido catastrófico.

El corpus de entrenamiento, denominado Super-Corpus v3, contiene 44.531 ejemplos curados con la siguiente composición: 41,5% portugués de Brasil y cultura brasileña, 34,1% código, 16,1% razonamiento y matemáticas, y 8,2% tool calling. La model card declara que no se empleó destilación de modelos cerrados y que todos los profesores y datos son open-weight bajo Apache-2.0. No se especifica el número total de tokens de entrenamiento ni detalles de la arquitectura interna (número de capas, dimensiones de atención, mecanismo de atención) más allá de la pertenencia a la familia Qwen3.5.

## Capacidades

- Generación de texto en portugués de Brasil e inglés, con calibración específica de voz PT-BR.
- Razonamiento y matemáticas de nivel de secundaria, reforzado mediante RPO sobre MATH y GSM8K.
- Generación de código, con 76,83% pass@1 en HumanEval (126/164) según la model card.
- Tool calling y function calling, presente en el 8,2% del corpus de entrenamiento.
- Razonamiento multi-paso y uso en agentes, implícito en la combinación de tool calling y RPO on-policy.
- Capacidad anti-sobre-rechazo: la model card reporta 4/4 en seguridad práctica sin sermones, es decir, respuestas directas sin negativas innecesarias.
- Estilo controlado: cero guiones largos y cero clichés artificiales en el corpus, orientado a evitar el estilo denominado LLM-slop.
- No se documentan capacidades de visión, audio ni modo thinking explícito.

## Casos de uso

- Atención al cliente en portugués de Brasil: el modelo está calibrado en voz PT-BR y entrenado con un 41,5% de su corpus en cultura brasileña, lo que lo hace adecuado para conversaciones multi-turno en registro local; la ventana de contexto no está documentada, por lo que habría que validarla antes de desplegar conversaciones largas.
- Asistente de código en local: con 76,83% pass@1 en HumanEval y 2,74 GB en Q4_K_M, puede ejecutarse en portátiles o estaciones de trabajo sin GPU dedicada para autocompletado, explicación de código y generación de tests en pipelines de desarrollo.
- Tutor educativo para ENEM y exámenes brasileños: el modelo obtiene 76,68% en ENEM y 67,00% en BLUEX, por lo que es adecuado para resolución guiada de preguntas de examen y generación de explicaciones paso a paso en portugués.
- Agentes con tool calling: el 8,2% del corpus cubre tool calling y el entrenamiento incluye RPO on-policy, lo que permite integrarlo en flujos de automatización que invocan APIs, bases de datos o funciones locales mediante function calling.
- Procesamiento de documentación técnica bilingüe pt-BR/en: al soportar portugués e inglés, puede usarse para resumir, traducir y extraer información de documentación técnica y contratos en entornos brasileños.
- Despliegue en dispositivos con recursos limitados: el tamaño Q4_K_M de 2,74 GB permite ejecutar el modelo en equipos con 8 GB de RAM o GPUs de gama de entrada, útil para prototipos, demos offline y aplicaciones de privacidad donde los datos no pueden salir del dispositivo.
- Generación de contenido en portugués con estilo controlado: la calibración anti-cliché y anti-guiones largos lo hace útil para redacción de marketing, blogs o documentación donde se quiere evitar el estilo repetitivo típico de modelos generalistas.

## Benchmarks y rendimiento

Datos publicados en la model card (modo instruct, splits completos):

| Modelo | Params (activos) | ENEM (1.432) | BLUEX (812) | MMLU-Pro (500) | HumanEval pass@1 (164) | Media |
|---|---|---:|---:|---:|---:|---:|
| Carangas-4B | 4,2B denso (2,74 GB Q4) | 76,68% | 67,00% | 48,60% | 76,83% (126/164) | 67,28% |
| Carangas-26B | 26,4B MoE (5,4B activos) | 67,18% | 65,64% | 55,00% | 78,05% (128/164) | 66,47% |
| maritaca-ai/S5-nano | 4,2B denso | 79,50% | 69,50% | 45,80% | 65,80% (108/164) | 65,15% |
| Polygl0t/Tucano3-4B-Instruct | 4B denso | 74,49% | 65,39% | 29,60% | 49,39% (81/164) | 54,72% |
| Carangas-0.8B | 0,75B denso (535 MB Q4) | 52,30% | 45,07% | 25,00% | 37,20% (61/164) | 39,89% |
| Qwen/Qwen3.5-0.8B | 0,75B denso | 40,71% | 36,33% | 26,60% | 32,93% (54/164) | 34,14% |
| Polygl0t/Tucano3-0.5B-Instruct | 0,5B denso | 52,34% | 40,91% | 15,80% | 14,02% (23/164) | 30,77% |

No se han publicado resultados de benchmarks adicionales (por ejemplo MMLU completo, GSM8K, MATH o evaluaciones de tool calling) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 2,74 GB en Q4_K_M; en FP16/BF16 serían unos 8,4 GB (coherente con el tamaño del repo de safetensors).
- GPU recomendadas: para FP16, una GPU con 12 GB o más (RTX 3060 12 GB, RTX 4070, RTX 4090, A10, L4). Para Q4_K_M, cualquier GPU con 4 GB o más es suficiente.
- Cabe en GPU de consumo: sí, en Q4_K_M cabe en GPUs de gama de entrada (GTX 1650 4 GB, RTX 3050 8 GB) y en equipos con 8 GB de RAM mediante CPU.
- Opciones de despliegue: llama.cpp y Ollama por el formato GGUF Q4_K_M; vLLM y TGI para los pesos safetensors en FP16/BF16; también transformers con el tag `qwen3_5_text`.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Params | Contexto | Media benchmarks | Licencia | Disponibilidad |
|---|---|---:|---:|---|---|
| Carangas-4B | 4,2B denso | No disponible | 67,28% | Apache-2.0 | Hugging Face (Carangueijo-Labs) |
| maritaca-ai/S5-nano | 4,2B denso | No disponible | 65,15% | No disponible en la información | Hugging Face (maritaca-ai) |
| Polygl0t/Tucano3-4B-Instruct | 4B denso | No disponible | 54,72% | No disponible en la información | Hugging Face (Polygl0t) |
| Carangas-26B | 26,4B MoE (5,4B activos) | No disponible | 66,47% | Apache-2.0 | Hugging Face (Carangueijo-Labs) |

Carangas-4B supera a S5-nano en media (67,28% frente a 65,15%) y en HumanEval (76,83% frente a 65,80%), aunque S5-nano es mejor en ENEM (79,50% frente a 76,68%) y BLUEX (69,50% frente a 67,00%). Frente a Tucano3-4B-Instruct, la ventaja es amplia en todos los benchmarks publicados (+12,56 puntos de media según la model card).

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos específicos en la model card; el modelo está orientado a portugués de Brasil, por lo que puede tener un sesgo cultural hacia ese contexto.
- Riesgo de alucinación: no se han publicado evaluaciones de fidelidad factual ni de tasas de alucinación; el modelo es de tamaño 4B, por lo que el riesgo es inherente y debe mitigarse con verificación externa.
- Limitaciones de contexto e idioma: la longitud de contexto no está documentada, lo que impide garantizar usos con ventanas largas; los idiomas soportados son únicamente portugués e inglés, sin cobertura de otras lenguas.
- Restricciones de licencia: Apache-2.0 permite uso comercial, modificación y redistribución, siempre que se incluya el aviso de licencia y la atribución correspondiente.
- Caveats para producción: el modelo tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validación comunitaria; los benchmarks publicados son autoinformados por el autor y no se han verificado de forma independiente; la model card menciona el uso de un profesor Qwen/Qwen3.8-27B que no se corresponde con la nomenclatura oficial conocida de Qwen, por lo que conviene verificar la procedencia de los pesos y del proceso de entrenamiento antes de desplegarlo en entornos críticos.
- El modelo base declarado (Qwen/Qwen3.5-4B) y el profesor declarado (Qwen/Qwen3.8-27B) deben verificarse en el Hub antes de asumir su disponibilidad y licencia.

## Enlaces

- Hugging Face: https://huggingface.co/Carangueijo-Labs/Carangas-4B
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Profesor declarado: https://huggingface.co/Qwen/Qwen3.8-27B
- Modelo de la misma familia: https://huggingface.co/Carangueijo-Labs/Carangas-26B
- Modelo de la misma familia: https://huggingface.co/Carangueijo-Labs/Carangas-0.8B
- Referencia comparativa: https://huggingface.co/maritaca-ai/S5-nano
- Referencia comparativa: https://huggingface.co/Polygl0t/Tucano3-4B-Instruct
