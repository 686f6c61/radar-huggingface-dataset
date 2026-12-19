# Carangueijo-Labs/Carangas-4B-GGUF

## Resumen

Carangas-4B-GGUF es la distribución cuantizada en formato GGUF del modelo Carangas-4B, un modelo de lenguaje denso de 4.205.751.296 parámetros (~4,2B) desarrollado por Carangueijo-Labs y orientado a portugués de Brasil y a tareas de programación, razonamiento y matemáticas. Deriva del modelo base Qwen/Qwen3.5-4B y se publica bajo licencia Apache-2.0, lo que permite uso comercial sin restricciones adicionales.

El modelo se entrenó mediante destilación de logits por buckets (Top-64) desde un profesor denso de 27B de Qwen, seguida de entrenamiento on-policy con RPO (DPO más un término NLL de 0,15) sobre MBPP, MATH de nivel de secundaria y GSM8K, además de una calibración de registro PT-BR con 50% de replay. El autor reporta 76,68% en ENEM, 67,00% en BLUEX, 48,60% en MMLU-Pro y 76,83% en HumanEval pass@1, con una media de 67,28%.

Su relevancia práctica está en que ofrece un modelo de 4,2B en GGUF con cuantización Q4_K_M de 2,74 GB que puede ejecutarse en portátiles de 8 GB de RAM, con soporte nativo de portugués de Brasil y resultados competitivos frente a referencias del mismo tamaño como S5-nano o Tucano3-4B-Instruct.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivado de Qwen/Qwen3.5-4B) |
| Parametros totales | 4.205.751.296 (~4,2B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q4_K_M (2,74 GB) y q8_0 (4,48 GB) |
| Idiomas soportados | Portugues (pt, pt-BR) e ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

La arquitectura es un transformer denso heredado de Qwen/Qwen3.5-4B, con 4,2B parámetros totales. El proceso de entrenamiento combina dos fases: primero, destilación de logits por buckets con Top-64 desde el profesor denso Qwen/Qwen3.8-27B, con una pérdida reportada de 0,70 KL en código y razonamiento y 0,65 CE en PT-BR; después, entrenamiento on-policy con RPO (DPO más 0,15 NLL) sobre MBPP, MATH de bachillerato y GSM8K, seguido de una calibración ligera de registro PT-BR con 50% de replay.

El corpus de entrenamiento, denominado Super-Corpus v3, contiene 44.531 ejemplos curados con la siguiente composición: 41,5% PT-BR y cultura brasileña, 34,1% código, 16,1% razonamiento y matemáticas, y 8,2% tool calling. El autor declara que no se empleó destilación de modelos cerrados y que todos los profesores son de pesos abiertos bajo Apache-2.0. También se menciona un ajuste anti-sobrerrechazo (4/4 en seguridad práctica sin sermones) y la ausencia de clichés artificiales y de guiones largos en las respuestas generadas.

## Capacidades

- Generación de texto conversacional en portugués de Brasil e inglés, con voz calibrada para PT-BR.
- Razonamiento y matemáticas de nivel de secundaria, entrenado explícitamente sobre MATH y GSM8K.
- Generación de código, con entrenamiento sobre MBPP y evaluación en HumanEval (76,83% pass@1).
- Tool calling y function calling, presente en el 8,2% del corpus de entrenamiento.
- Capacidad multilingüe limitada a portugués e inglés.
- Razonamiento multi-paso moderado, reforzado mediante el entrenamiento on-policy RPO.
- Respuestas con menor tendencia a rechazos innecesarios (ajuste anti-sobrerrechazo declarado por el autor).
- No se declaran capacidades de visión, audio ni modo de razonamiento extendido (thinking) en la información disponible.

## Casos de uso

- Atención al cliente en portugués de Brasil: el modelo está calibrado para PT-BR y puede gestionar conversaciones multi-turno con un registro natural y sin rechazos excesivos, adecuado para asistentes de soporte locales.
- Asistente de programación en local: con 76,83% en HumanEval y soporte de tool calling, puede integrarse en editores y asistentes de autocompletado que se ejecutan en portátiles sin GPU dedicada.
- Generación de código en pipelines de CI: su formato GGUF y licencia Apache-2.0 permiten desplegarlo en servidores internos con llama.cpp para tareas de revisión, generación de tests o resúmenes de diffs.
- Tutoría y refuerzo educativo en Brasil: los resultados en ENEM (76,68%) y BLUEX (67,00%) lo hacen adecuado para explicaciones de nivel preuniversitario en portugués.
- Resolución de problemas matemáticos de secundaria: entrenado sobre GSM8K y MATH, puede utilizarse en aplicaciones educativas de resolución paso a paso.
- Prototipado de agentes con tool calling: el 8,2% del corpus cubre llamadas a herramientas, suficiente para agentes ligeros que consulten APIs o bases de datos locales.
- Despliegue en entornos con recursos limitados: la cuantización Q4_K_M de 2,74 GB permite ejecutarlo en portátiles de 8 GB de RAM con llama.cpp, Ollama o LM Studio.
- Traducción y adaptación de contenido entre inglés y portugués de Brasil, gracias al soporte bilingüe del modelo base.

## Benchmarks y rendimiento

Datos reportados por el autor en la model card (modo instruct, splits completos):

| Modelo | Params (activos) | ENEM Full (1.432) | BLUEX Full (812) | MMLU-Pro (500) | HumanEval pass@1 (164) | Media |
|---|---|---:|---:|---:|---:|---:|
| Carangas-4B | 4,2B denso (2,74 GB Q4) | 76,68% | 67,00% | 48,60% | 76,83% (126/164) | 67,28% |
| Carangas-26B | 26,4B Looped MoE (5,4B act) | 67,18% | 65,64% | 55,00% | 78,05% (128/164) | 66,47% |
| maritaca-ai/S5-nano | 4,2B denso | 79,50% | 69,50% | 45,80% | 65,80% (108/164) | 65,15% |
| Polygl0t/Tucano3-4B-Instruct | 4B denso | 74,49% | 65,39% | 29,60% | 49,39% (81/164) | 54,72% |
| Carangas-0.8B | 0,75B denso (535 MB Q4) | 52,30% | 45,07% | 25,00% | 37,20% (61/164) | 39,89% |
| Qwen/Qwen3.5-0.8B | 0,75B denso | 40,71% | 36,33% | 26,60% | 32,93% (54/164) | 34,14% |
| Polygl0t/Tucano3-0.5B-Instruct | 0,5B denso | 52,34% | 40,91% | 15,80% | 14,02% (23/164) | 30,77% |

No se han publicado resultados de benchmarks adicionales (MMLU estándar, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: ~2,74 GB en Q4_K_M y ~4,48 GB en q8_0, más el espacio de contexto (KV cache) que depende de la longitud de secuencia.
- GPU recomendadas: cualquier GPU con 8 GB o más de VRAM para q8_0; para Q4_K_M basta con 4 GB de VRAM dedicada o ejecución en CPU.
- Cabe en GPU de consumo: sí, en RTX 3060 12 GB, RTX 4060 8 GB, RTX 4090 y similares; también en Apple Silicon de 16 GB en q8_0.
- Opciones de despliegue: llama.cpp (llama-server con API compatible con OpenAI), Ollama, LM Studio; el autor indica compatibilidad con endpoints.
- Latencia y throughput: no disponibles en la información proporcionada.
- En CPU: el autor recomienda Q4_K_M para portátiles con 8 GB de RAM.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Media benchmarks | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Carangas-4B-GGUF | 4,2B denso | No disponible | 67,28% (ENEM/BLUEX/MMLU-Pro/HumanEval) | Apache-2.0 | GGUF en Hugging Face |
| maritaca-ai/S5-nano | 4,2B denso | No disponible | 65,15% | No disponible en la información | Referencia 4B |
| Polygl0t/Tucano3-4B-Instruct | 4B denso | No disponible | 54,72% | No disponible en la información | Referencia 4B |
| Qwen/Qwen3.5-4B (base) | ~4B denso | No disponible | No disponible | No disponible en la información | Modelo base |

Carangas-4B supera a Tucano3-4B-Instruct en 12,56 puntos porcentuales de media y a S5-nano en 2,13 puntos, con ventaja especialmente marcada en HumanEval (76,83% frente a 49,39% y 65,80%). S5-nano obtiene mejores resultados en ENEM y BLUEX, mientras que Carangas-4B lidera en MMLU-Pro y HumanEval.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos específicos en la información disponible; el entrenamiento está fuertemente sesgado hacia PT-BR y cultura brasileña (41,5% del corpus), lo que puede reducir el rendimiento en otros idiomas o contextos culturales.
- Riesgo de alucinación: no se reportan tasas de alucinación; como modelo de 4,2B, es esperable una tasa superior a modelos de mayor tamaño en tareas de conocimiento factual.
- Limitaciones de contexto e idioma: solo se declaran portugués e inglés; la longitud de contexto no está disponible, lo que impide planificar usos con ventanas largas.
- Restricciones de licencia: Apache-2.0 permite uso comercial, modificación y redistribución con atribución; no se declaran restricciones adicionales.
- Caveats para producción: los benchmarks son autoinformados por el autor y no se han verificado de forma independiente; el modelo tiene 0 descargas y 0 likes en el momento de la consulta, sin evidencia de adopción externa; la model card menciona un profesor Qwen/Qwen3.8-27B y un modelo base Qwen/Qwen3.5-4B, referencias que conviene verificar antes de usar en producción.
- La cuantización Q4_K_M introduce pérdida de precisión frente a los pesos originales; para tareas sensibles se recomienda q8_0 o los pesos sin cuantizar del modelo base Carangas-4B.

## Enlaces

- Repositorio GGUF en Hugging Face: https://huggingface.co/Carangueijo-Labs/Carangas-4B-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Modelo sin cuantizar (referenciado en benchmarks): https://huggingface.co/Carangueijo-Labs/Carangas-4B
- Modelo hermano de 0,8B (referenciado): https://huggingface.co/Carangueijo-Labs/Carangas-0.8B
- Modelo hermano de 26B (referenciado): https://huggingface.co/Carangueijo-Labs/Carangas-26B
- Referencia comparativa S5-nano: https://huggingface.co/maritaca-ai/S5-nano
- Referencia comparativa Tucano3-4B-Instruct: https://huggingface.co/Polygl0t/Tucano3-4B-Instruct
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Ollama: https://ollama.com
