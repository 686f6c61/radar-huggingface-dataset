# Carangueijo-Labs/Carangas-0.8B-GGUF

## Resumen

Carangas-0.8B-GGUF es la distribución en formato GGUF del modelo Carangas-0.8B, desarrollado por Carangueijo Labs. Se trata de un modelo denso de 752 millones de parámetros (0,75B) obtenido por destilación de logits desde un modelo profesor de 27B (Qwen/Qwen3.8-27B) sobre el modelo base Qwen/Qwen3.5-0.8B. Su objetivo es ofrecer un modelo ultra-ligero para CPU, dispositivos edge y máquinas modestas, con especial énfasis en portugués de Brasil y en tareas de código, razonamiento y tool calling.

El modelo se distribuye bajo licencia Apache-2.0 y está pensado para ejecutarse localmente con llama.cpp, Ollama o LM Studio. Según la model card, alcanza 52,30% en ENEM, 45,07% en BLUEX y 37,20% en HumanEval, con una media de 39,89% frente al 34,14% del modelo base Qwen3.5-0.8B. El repositorio ocupa 1,3 GB e incluye dos cuantizaciones GGUF: q8_0 (812 MB, recomendada) y Q4_K_M (535 MB, ultracompacta).

Su relevancia actual radica en la combinación de tamaño sub-1B, licencia permisiva y soporte declarado para portugués de Brasil e inglés, lo que lo hace apto para despliegues en entornos sin GPU dedicada donde se prioriza la latencia y el consumo de memoria sobre el rendimiento máximo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivado de Qwen/Qwen3.5-0.8B) |
| Parametros totales | 752.393.024 (0,75B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | q8_0 (812 MB) y Q4_K_M (535 MB) |
| Idiomas soportados | Portugues (pt, pt-BR) e ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

Carangas-0.8B es un modelo transformer denso de 752 millones de parámetros construido sobre Qwen/Qwen3.5-0.8B. El entrenamiento se realizó mediante destilación de logits Per-Bucket Top-64 desde el modelo profesor Qwen/Qwen3.8-27B. La model card indica que se eligió el checkpoint solo-KD (sin DPO/RPO) tras comprobar mediante ablación que aplicar DPO/RPO en un modelo de 0,8B degrada el conocimiento general.

El corpus de entrenamiento declarado es el Super-Corpus v3, con 44.531 ejemplos curados y la siguiente composición: 41,5% portugués de Brasil y cultura brasileña, 34,1% código, 16,1% razonamiento y matemáticas, y 8,2% tool calling. La model card afirma que no se empleó destilación de modelos cerrados y que todos los datos y profesores son de pesos abiertos bajo Apache-2.0. El modelo se entrenó con `enable_thinking=False`, es decir, orientado a respuestas directas y rápidas para uso local.

## Capacidades

- Generación de texto conversacional en portugués de Brasil e inglés.
- Razonamiento y conocimiento general orientado a pruebas brasileñas (ENEM, BLUEX).
- Generación de código, con 37,20% de pass@1 en HumanEval.
- Soporte de tool calling y function calling, según la model card.
- Capacidad de agentes multi-turno (la model card reporta 7/8 en una suite de 8 sondas para la variante 4B de la familia; no se reporta resultado específico para 0.8B).
- Modo de razonamiento desactivado por defecto; activar el modo de razonamiento largo puede producir bloques de etiquetas think vacíos.
- Capacidad multilingüe limitada a portugués e inglés.
- Sin capacidades de visión, audio ni multimodalidad declaradas.

## Casos de uso

- Atención al cliente en portugués de Brasil: el modelo puede gestionar conversaciones multi-turno en pt-BR con un consumo de memoria de 535-812 MB, adecuado para despliegues en servidores sin GPU o en dispositivos edge.
- Generación de código asistida en entornos locales: con 37,20% en HumanEval y soporte de tool calling, puede integrarse en flujos de autocompletado o generación de fragmentos en IDE sobre CPU.
- Clasificación y extracción de información en portugués: tareas de etiquetado, resumen y extracción estructurada con baja latencia en máquinas modestas.
- Prototipado rápido de agentes: la familia Carangas declara soporte de tool calling multi-turno; la variante 0.8B permite validar flujos agénticos sin coste de GPU.
- Educación y práctica de portugués: generación de explicaciones y ejercicios en pt-BR, aprovechando el entrenamiento sobre datos de ENEM y BLUEX.
- Procesamiento en edge y dispositivos embebidos: con Q4_K_M (535 MB) puede ejecutarse en Raspberry Pi o portátiles sin GPU mediante llama.cpp.
- Evaluación comparativa de técnicas de destilación: como referencia reproducible de destilación de logits en modelos sub-1B con licencia Apache-2.0.

## Benchmarks y rendimiento

Datos tomados de la model card (evaluación en modo instruct, `enable_thinking=False`, splits completos, decodificación greedy en HumanEval):

| Modelo | Params | ENEM Full (1.431) | BLUEX Full (809) | MMLU-Pro (500) | HumanEval pass@1 (164) | Media |
|---|---:|---:|---:|---:|---:|---:|
| Carangas-0.8B | 0,75B dense | 52,30% | 45,07% | 25,00% | 37,20% (61/164) | 39,89% |
| Qwen/Qwen3.5-0.8B (base) | 0,75B dense | 40,71% | 36,33% | 26,60% | 32,93% (54/164) | 34,14% |
| Polygl0t/Tucano3-0.5B-Instruct | 0,5B dense | 52,34% | 40,91% | 15,80% | 14,02% (23/164) | 30,77% |

La model card también incluye resultados de modelos de mayor tamaño de la misma familia (Carangas-4B, Carangas-26B) y de referencia (Qwen3.5-4B, Qwen3-4B, S5-nano, Tucano3-4B) para contextualizar la familia, pero no son comparables directamente por tamaño.

## Requisitos de hardware

- VRAM/RAM para inferencia: aproximadamente 535 MB con Q4_K_M y 812 MB con q8_0, más overhead del runtime (llama.cpp/Ollama).
- GPU recomendadas: no requiere GPU; puede ejecutarse íntegramente en CPU. En GPU, cualquier tarjeta con más de 1 GB de VRAM es suficiente.
- Cabe en GPU de consumo: sí, en cualquier GPU consumer (RTX 3060, RTX 4090, etc.) e incluso en iGPU.
- Opciones de despliegue: llama.cpp (llama-server, llama-cli), Ollama, LM Studio; la model card muestra ejemplos con `llama-server -hf` y `llama-cli -hf`.
- Latencia y throughput: no disponibles en la información proporcionada.
- Nota de la model card: para tareas factuales o estructuradas en el 0.8B se recomienda q8_0 o MLX 8-bit; Q4_K_M puede degradar hechos en modelos sub-1B.

## Comparativa con modelos similares

| Modelo | Params | Contexto | ENEM | BLUEX | MMLU-Pro | HumanEval | Licencia |
|---|---:|---|---:|---:|---:|---:|---|
| Carangas-0.8B | 0,75B dense | No disponible | 52,30% | 45,07% | 25,00% | 37,20% | Apache-2.0 |
| Qwen/Qwen3.5-0.8B | 0,75B dense | No disponible | 40,71% | 36,33% | 26,60% | 32,93% | No disponible |
| Polygl0t/Tucano3-0.5B-Instruct | 0,5B dense | No disponible | 52,34% | 40,91% | 15,80% | 14,02% | No disponible |

Carangas-0.8B supera al modelo base Qwen3.5-0.8B en ENEM (+11,59 pp), BLUEX (+8,74 pp) y HumanEval (+4,27 pp), aunque queda ligeramente por debajo en MMLU-Pro (-1,60 pp). Frente a Tucano3-0.5B, mejora en BLUEX, MMLU-Pro y HumanEval, y empata en ENEM.

## Limitaciones y advertencias

- Modo de razonamiento: el modelo se entrenó con `enable_thinking=False`; activar el razonamiento largo puede generar bloques de etiquetas think vacíos.
- Matemáticas: la model card señala que es el área más débil de la familia (aproximadamente 24% en el 0.8B en ENEM), al no disponer de cadena de pensamiento larga.
- Cuantización 4-bit: Q4_K_M puede degradar precisión factual en modelos sub-1B; se recomienda q8_0 para tareas factuales o estructuradas.
- Idiomas: cobertura limitada a portugués de Brasil e inglés; no se declara soporte para otros idiomas.
- Contexto: la longitud de contexto no está especificada en la información disponible.
- Alucinación: como todo modelo sub-1B, el riesgo de alucinación en tareas factuales es elevado, especialmente en cuantización 4-bit.
- Licencia: Apache-2.0 permite uso comercial, pero se recomienda revisar las condiciones del modelo base Qwen/Qwen3.5-0.8B.
- Tool calling: el resultado reportado de 7/8 en la suite agéntica corresponde a la variante 4B de la familia; no se reporta resultado específico para 0.8B.

## Enlaces

- Hugging Face: https://huggingface.co/Carangueijo-Labs/Carangas-0.8B-GGUF
- Documentación de la familia y apéndice de experimentos: https://github.com/Carangueijo-Labs/carangas-docs
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
