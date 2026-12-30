# mangaba-ai/Mangaba-Reforma-Tributaria-1.7B

## Resumen
Mangaba-Reforma-Tributaria-1.7B es un adaptador LoRA de Mangaba AI que especializa el modelo Qwen3-1.7B (cuantizado a 4 bits en formato MLX) en la reforma tributaria brasileña del consumo: EC 132/2023, LC 214/2025, IBS, CBS e Impuesto Selectivo. Su objetivo es responder en portugués citando la norma y el artículo concretos que fundamentan cada respuesta. Sustituye al anterior mangaba-reforma-tributaria-2b (basado en Gemma 2).

El adaptador se entrenó con LoRA (rank 16, 16 capas, learning rate 1e-4, 600 iteraciones) usando MLX en un Mac mini M4, sobre el conjunto de datos mangaba-ai/reforma-tributaria-instruct, construido a partir de los textos oficiales publicados por la Planalto y los datos abiertos de Cámara y Senado. El modelo base es Qwen3-1.7B en versión de 4 bits de mlx-community y la licencia declarada es Apache-2.0.

Es relevante porque demuestra el flujo de adaptación especializada en portugués de Brasil con recursos mínimos (un Mac mini M4), y porque ofrece mejor precisión que su antecesor de 2B en la tarea de citar artículo y norma correctos, lo que lo hace utilizable en asesoría tributaria interna o en pipelines de atención a empresas que necesitan consultar la reforma.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA sobre Qwen3-1.7B (transformer), base en formato MLX 4-bit |
| Parametros totales | 1.7B (modelo base); el adaptador LoRA sumado no se detalla |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no se publica en la ficha) |
| Tipos de cuantizacion | 4-bit (base mlx-community/Qwen3-1.7B-4bit) |
| Idiomas soportados | portugués (pt / pt-BR) |
| Licencia | Apache-2.0 |
| Formato de pesos | MLX (adaptador LoRA), librería mlx |

## Arquitectura y entrenamiento
El modelo es un adaptador LoRA de rango 16 aplicado sobre 16 capas del Qwen3-1.7B en versión cuantizada a 4 bits para MLX. El entrenamiento se realizó con MLX en un Mac mini M4, con learning rate 1e-4 y 600 iteraciones, sobre el dataset mangaba-ai/reforma-tributaria-instruct, compuesto por datos elaborados por Mangaba AI a partir de los textos oficiales de la Enmienda Constitucional 132/2023 y la Ley Complementaria 214/2025, extraídos de la Planalto y de los datos abiertos de la Cámara y el Senado. No se informa del número de tokens de entrenamiento ni de si hubo RLHF o DPO adicionales.

La innovación principal del proyecto no es arquitectónica, sino de especialización de dominio y de proceso: el ajuste se haría viable en un equipo de consumo (Mac mini M4) y se evalúa con un conjunto de 69 preguntas fuera del entrenamiento, comparando directamente contra la versión anterior basada en Gemma 2 2B.

## Capacidades
- Generación de texto en portugués de Brasil orientada a la reforma tributaria del consumo (EC 132/2023, LC 214/2025, IBS, CBS, Imposto Seletivo).
- Cita explícita de la norma y del artículo que sustentan la respuesta.
- Consulta y explicación de la legislación tributaria brasileña.
- Ajuste especializado para preguntas de dominio (alícuota de referencia del IBS, reglas de transición, etc.).
- No se declaran capacidades de tool calling, agentes, visión, audio ni modo de razonamiento explícito.
- Capacidad multilingüe no disponible más allá del portugués declarado.

## Casos de uso
- Consulta interna de asesoría fiscal brasileña: un equipo legal podría preguntar qué artículo de la LC 214/2025 regula una alícuota concreta y obtener la respuesta con la referencia normativa, gracias al ajuste sobre textos oficiales.
- Asistente de atención a empresas: un chatbot de un despacho contable podría resolver dudas frecuentes sobre IBS y CBS citando la norma, reduciendo la carga de consultas manuales.
- Formación de personal contable: el modelo puede usarse para generar material explicativo de la reforma con base en los artículos citados.
- Sistemas de búsqueda documental con justificación: al devolver artículo y norma, encaja en pipelines de retrieval que muestran la fuente al usuario.
- Análisis preliminar de casos: apoyo en la identificación de qué disposición de la reforma afecta a una operación concreta.
- Prototipado en local en Mac con MLX: el despliegue sobre mlx-lm permite ejecutar consultas on-premises sin salida de datos a terceros.

## Benchmarks y rendimiento
Los datos publicados en la ficha son la precisión de citación sobre 69 preguntas fuera del entrenamiento, comparando esta versión con la anterior (base Gemma 2 2B):

| Metrica | Versión anterior (Gemma 2 2B) | Esta versión (Qwen3 1.7B) |
|---|---|---|
| Artículo correcto | 52,2% | 56,5% |
| Norma correcta | 55,1% | 60,9% |

No se han publicado resultados de benchmarks generales (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: al ser base de 1.7B en 4 bits, la inferencia cabe en pocos GB; no se publica cifra exacta.
- GPU recomendadas: el modelo fue entrenado y probado en un Mac mini M4 con MLX; no se indican GPUs NVIDIA.
- Cabe en GPU de consumo: sí, siempre que el entorno sea compatible con MLX (Apple Silicon); para NVIDIA habría que convertir los pesos.
- Opciones de despliegue: mlx-lm (documentado en la ficha). No se documenta vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Precisión citación | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Mangaba-Reforma-Tributaria-1.7B | 1.7B (base 4-bit) | no disponible | Artículo 56,5% / Norma 60,9% | Apache-2.0 | Hugging Face, MLX |
| mangaba-reforma-tributaria-2b (versión anterior, Gemma 2 2B) | 2B | no disponible | Artículo 52,2% / Norma 55,1% | no disponible | Hugging Face |
| Qwen3-1.7B (base) | 1.7B | no disponible en la ficha | no disponible (no entrenado en la reforma) | Apache-2.0 | Hugging Face |

No se dispone de otros modelos especializados en la reforma tributaria brasileña comparables en la información proporcionada.

## Limitaciones y advertencias
- Dominio muy acotado: el ajuste es específico de la reforma tributaria del consumo y no debe usarse como asesor fiscal general.
- Riesgo de alucinación en normas o artículos no cubiertos por el dataset de entrenamiento; la citación correcta se mide sobre 69 preguntas, con tasas del 56,5% y 60,9%, lo que implica errores frecuentes.
- El contexto máximo no se documenta, lo que dificulta planificar usos con documentos extensos.
- Un solo idioma declarado (portugués); el soporte de otros idiomas no está garantizado.
- Dependencia de MLX: el despliegue fuera de Apple Silicon requiere conversión del adaptador y del modelo base.
- Propiedad intelectual: la ficha declara que el ajuste, los pesos resultantes y el card son propiedad de Mangaba AI; el modelo base sigue la licencia Apache-2.0 de Qwen.
- No se publican datos de entrenamiento (tokens, composición exacta) ni procesos de alineación adicional.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/mangaba-ai/Mangaba-Reforma-Tributaria-1.7B
- Colección "Mangaba AI · Ajustes finos em português": https://huggingface.co/collections/mangaba-ai/mangaba-ai-ajustes-finos-em-portugues-6b0c19c6fb054100327464ed
- Dataset: https://huggingface.co/datasets/mangaba-ai/reforma-tributaria-instruct
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B
- Modelo base cuantizado 4-bit: https://huggingface.co/mlx-community/Qwen3-1.7B-4bit
- Organización Mangaba AI: https://huggingface.co/mangaba-ai
- Web de Mangaba AI: https://www.mangaba.ia.br
