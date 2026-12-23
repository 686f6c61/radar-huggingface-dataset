# Carangueijo-Labs/Carangas-4B-MLX-8bit

## Resumen

Carangas-4B-MLX-8bit es una cuantización de 8 bits en formato MLX del modelo Carangas-4B, desarrollado por Carangueijo-Labs. Está optimizada específicamente para ejecutarse en hardware Apple Silicon (series M1, M2, M3 y M4) mediante la librería `mlx-lm`. El modelo base es un transformer denso de 4,2B parámetros derivado de la familia Qwen3.5, con soporte para portugués (especialmente portugués de Brasil) e inglés.

La relevancia de esta variante radica en que permite ejecutar un modelo de 4B parámetros en Macs con memoria unificada de forma eficiente: según la model card, alcanza aproximadamente 29 tokens por segundo y consume unos 4,7 GB de RAM en un M3 Pro. El modelo base obtiene una media general del 68,86% en el conjunto de benchmarks de la familia, superando ligeramente a Qwen3.5-4B (68,42%) y a otras alternativas de 4B como S5-nano (65,15%) o Qwen3-4B (60,79%).

La ficha se centra en la versión MLX 8-bit, aunque los benchmarks reportados corresponden al modelo base Carangas-4B v2 evaluado en BF16 con `enable_thinking=False`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (familia Qwen3.5) |
| Parametros totales | 4,2B (según model card del modelo base) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 8-bit (MLX) |
| Idiomas soportados | Portugués (pt, pt-BR), inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | MLX (safetensors) |

## Arquitectura y entrenamiento

El modelo base Carangas-4B es un transformer denso de 4,2B parámetros construido sobre la arquitectura Qwen3.5, según indican los tags del repositorio (`qwen3_5`) y la model card. La versión aquí descrita es una cuantización de 8 bits en formato MLX, pensada para inferencia en Apple Silicon mediante `mlx-lm`. El repositorio ocupa 9,0 GB.

La model card no detalla el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO. Sí menciona que el modelo base es Carangas-4B v2 y que existe una familia de documentación y apéndice de experimentos en el repositorio `Carangueijo-Labs/carangas-docs`. El modelo soporta un modo de razonamiento opcional (etiquetas think) que puede desactivarse mediante `enable_thinking=False` en la configuración de plantilla de chat; los benchmarks reportados se midieron con ese modo desactivado.

## Capacidades

- Generación de texto en portugués (con énfasis en pt-BR) e inglés.
- Razonamiento y resolución de problemas, con modo de pensamiento opcional (etiquetas think) desactivable.
- Generación de código: HumanEval pass@1 de 80,49% en el modelo base.
- Matemáticas y conocimiento general: evaluado en MMLU-Pro, ENEM y BLUEX.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multimodales (visión, audio): no disponible.
- Ejecución nativa en Apple Silicon vía MLX.

## Casos de uso

- Asistentes conversacionales en portugués de Brasil sobre Mac: el modelo puede gestionar conversaciones multi-turno en local con `mlx-lm.chat`, aprovechando su cuantización 8-bit para mantener ~4,7 GB de RAM en un M3 Pro y ~29 tok/s.
- Generación de código en entornos de desarrollo locales en macOS: con un 80,49% en HumanEval pass@1, es adecuado para autocompletado y generación de funciones en editores o scripts que invoquen `mlx_lm.generate` localmente.
- Evaluación educativa y preparación de exámenes brasileños: los resultados en ENEM (76,03%) y BLUEX (68,73%) lo hacen útil para simuladores de preguntas y explicaciones en portugués.
- Prototipado de aplicaciones de IA en Mac sin GPU dedicada: al ejecutarse sobre memoria unificada, permite desarrollar y probar pipelines de generación de texto en portátiles Apple.
- Generación de contenido en portugués para marketing o documentación: el modelo produce texto en pt-BR con calidad evaluada en benchmarks académicos brasileños.
- Investigación sobre cuantización MLX: sirve como referencia para estudiar la degradación de calidad entre BF16 y 8-bit en modelos de 4B sobre Apple Silicon.
- Procesamiento de texto bilingüe pt-en en flujos locales: útil para traducción asistida o resumen en entornos sin conexión.

## Benchmarks y rendimiento

Los datos corresponden al modelo base Carangas-4B v2 en BF16 (salvo indicación), con `mode=instruct` y `enable_thinking=False`. La versión MLX 8-bit no tiene benchmarks propios publicados.

| Modelo | Params | ENEM Full (1.431) | BLUEX Full (809) | MMLU-Pro (500) | HumanEval pass@1 (164) | Avg |
|---|---:|---:|---:|---:|---:|---:|
| Carangas-4B (v2) | 4,2B dense | 76,03% | 68,73% | 50,20% | 80,49% (132/164) | 68,86% |
| Qwen3.5-4B | 4,2B dense | 74,21% | 67,74% | 48,20% | 83,54% (137/164) | 68,42% |
| Carangas-26B | 26,4B Looped MoE (5,4B act) | 67,18% | 65,64% | 55,00% | 78,05% (128/164) | 66,47% |
| S5-nano | 4,2B dense | 79,47% | 69,46% | 45,80% | 65,85% (108/164) | 65,15% |
| Qwen3-4B | 4,0B dense | 69,81% | 58,10% | 36,00% | 79,27% (130/164) | 60,79% |
| Tucano3-4B-Instruct | 4,0B dense | 74,49% | 65,39% | 29,60% | 49,39% (81/164) | 54,72% |

Nota de la model card: Carangas-26B se midió en HumanEval sobre GGUF `q8_0`; el resto en BF16. Todos los modelos se evaluaron con el mismo arnés determinista.

## Requisitos de hardware

- VRAM/RAM estimada: ~4,7 GB de memoria unificada en un M3 Pro según la model card (cuantización 8-bit MLX).
- GPU recomendadas: Apple Silicon M1, M2, M3 y M4 (la model card indica optimización para estas series).
- Compatibilidad con GPU consumer NVIDIA: no disponible; el formato MLX está orientado a Apple Silicon. Para GPUs NVIDIA habría que usar el modelo base en otro formato (por ejemplo, GGUF Q4 imatrix de 2,74 GB mencionado en la tabla).
- Opciones de despliegue: `mlx-lm` (comando `mlx_lm.chat` o `mlx_lm.generate`). No se mencionan vLLM, llama.cpp, Ollama ni TGI para esta variante.
- Latencia y throughput: ~29 tok/s en M3 Pro según la model card.

## Comparativa con modelos similares

| Modelo | Params | Contexto | Avg benchmarks | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Carangas-4B-MLX-8bit (base v2) | 4,2B dense | No disponible | 68,86% | Apache-2.0 | Hugging Face (MLX 8-bit) |
| Qwen3.5-4B | 4,2B dense | No disponible | 68,42% | No disponible en la info | Hugging Face |
| S5-nano (maritaca-ai) | 4,2B dense | No disponible | 65,15% | No disponible en la info | Hugging Face |
| Qwen3-4B | 4,0B dense | No disponible | 60,79% | No disponible en la info | Hugging Face |
| Tucano3-4B-Instruct | 4,0B dense | No disponible | 54,72% | No disponible en la info | Hugging Face |

Carangas-4B destaca en HumanEval (80,49%) y MMLU-Pro (50,20%) frente a las alternativas de 4B, mientras que S5-nano obtiene mejores resultados en ENEM y BLUEX. La ventaja específica de esta variante es la disponibilidad en formato MLX 8-bit para Apple Silicon.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos específicos en la información disponible; al estar entrenado principalmente en portugués de Brasil, puede tener un sesgo cultural hacia ese contexto.
- Riesgo de alucinación: no cuantificado en la información proporcionada; como todo modelo de 4B, es esperable en tareas de conocimiento factual.
- Limitaciones de idioma: solo portugués e inglés; no se garantiza rendimiento en otras lenguas.
- Longitud de contexto: no disponible; no se debe asumir una ventana concreta sin consultar la documentación del modelo base.
- Restricciones de licencia: Apache-2.0 permite uso comercial con atribución y sin garantías; revisar los términos completos.
- Cuantización 8-bit: los benchmarks publicados corresponden al modelo base en BF16, no a esta versión MLX 8-bit; puede haber degradación de calidad no medida.
- El recuento de parámetros del repositorio no está verificado; el tamaño de 4,2B proviene de la model card del modelo base.
- Modo thinking: los benchmarks se midieron con `enable_thinking=False`; el rendimiento con razonamiento activado no está documentado.
- Despliegue: el formato MLX limita su uso a Apple Silicon; para otros entornos hay que recurrir al modelo base en otro formato.

## Enlaces

- Hugging Face: https://huggingface.co/Carangueijo-Labs/Carangas-4B-MLX-8bit
- Modelo base: https://huggingface.co/Carangueijo-Labs/Carangas-4B
- Documentación de la familia: https://github.com/Carangueijo-Labs/carangas-docs
- Librería MLX-LM: no disponible como enlace en la información proporcionada.
