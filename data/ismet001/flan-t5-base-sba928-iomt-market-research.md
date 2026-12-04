# ismet001/flan-t5-base-sba928-iomt-market-research

## Resumen

`flan-t5-base-sba928-iomt-market-research` es un ajuste fino completo de `google/flan-t5-base` desarrollado por ismet001 (Khandoker Nasrin Ismet Ara) como trabajo de curso (SBA 928). El modelo está especializado en responder preguntas de investigación de mercado sobre redes de IoT médico y registros de sensores de pacientes, tomando como referencia el dataset WUSTL-EHMS-2020. Su salida sigue una estructura fija de tres campos (hallazgo clave, evidencia y recomendación) que comienza indicando el tipo de tráfico.

Se trata de un modelo encoder-decoder de tipo T5 con 247,6 millones de parámetros, derivado de la familia FLAN-T5, que incorpora instrucciones en su preentrenamiento original. El ajuste se realizó sobre un conjunto muy reducido de 112 prompts (80 de entrenamiento, 16 de validación y 16 de prueba) con objetivos redactados por un profesor automático (`openai/gpt-oss-20b`), lo que lo convierte en una pieza de demostración metodológica más que en un sistema listo para producción.

Su relevancia es limitada y acotada: ilustra cómo un modelo base pequeño puede adquirir un formato de respuesta muy específico mediante ajuste supervisado, pero sus propios números de evaluación (ROUGE-L de 0,397, exactitud del 37,5 % y tasa de falsos positivos del 100 %) evidencian que no debe confundirse con un sistema de detección de intrusiones ni con una herramienta de análisis de mercado fiable.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (T5), preentrenado con instrucciones (FLAN-T5) |
| Parametros totales | 247.577.856 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el modelo base FLAN-T5 admite entradas de hasta 512 tokens, dato no confirmado en la ficha) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (el modelo base esta entrenado principalmente en ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de `google/flan-t5-base`, un transformer encoder-decoder denso de la familia T5 con 247,6 millones de parámetros, preentrenado con una mezcla de tareas de instrucción (FLAN). Sobre esa base se realizó un ajuste fino completo (todos los pesos, no LoRA ni adaptadores) para una tarea de generación texto-a-texto: dada una pregunta de investigación de mercado sobre tráfico de red o registros de sensores de pacientes, producir una respuesta con el formato "hallazgo clave / evidencia / recomendación" que empiece por el tipo de tráfico.

Los datos de entrenamiento son extremadamente reducidos: 80 prompts de entrenamiento, 16 de validación y 16 de prueba, con objetivos (targets) escritos por un modelo profesor (`openai/gpt-oss-20b`). El entrenamiento usó AdamW con tasa de aprendizaje 0,0003, weight decay 0,01, tamaño de lote 8 y 10 épocas, seleccionando el checkpoint con menor pérdida de validación (época 6, 0,9110), sobre una GPU Tesla T4. No se documentan fases de RLHF ni DPO, ni innovaciones arquitectónicas adicionales más allá del ajuste supervisado estándar.

## Capacidades

- Generación de texto texto-a-texto con formato estructurado fijo (hallazgo clave, evidencia y recomendación).
- Respuesta a preguntas de investigación de mercado sobre tráfico de red de IoT médico y registros de sensores de pacientes, en el dominio acotado del dataset WUSTL-EHMS-2020.
- Clasificación implícita del tipo de tráfico al inicio de la respuesta, según el formato aprendido.
- Capacidad multilingüe: no disponible; el ajuste se realizó presumiblemente en inglés y no se documentan otros idiomas.
- Soporte de tool calling o function calling: no disponible.
- Soporte de agentes o razonamiento multi-paso: no disponible.
- Modo de razonamiento explícito (thinking), visión o audio: no disponible.

## Casos de uso

- Demostración académica de ajuste fino supervisado: sirve para ilustrar en un curso o artículo cómo un modelo T5 base puede adoptar un formato de respuesta concreto con muy pocos ejemplos, y para discutir sus límites (16 prompts de prueba, objetivos generados por un profesor).
- Generación de plantillas de respuesta en investigación de mercado: puede usarse como generador de borradores con estructura fija (hallazgo, evidencia, recomendación) que un analista humano revise y complete, nunca como fuente de cifras.
- Prototipado de interfaces de consulta sobre registros de sensores: útil para experimentar con pipelines texto-a-texto en dominios de salud conectada antes de invertir en un modelo mayor o en datos reales anotados.
- Estudio de evaluación de formato frente a exactitud: el contraste entre `format_%` (100 %) y `accuracy_%` (37,5 %) lo convierte en un caso práctico para enseñar por qué una métrica de formato no equivale a corrección factual.
- Base para comparaciones de eficiencia: con 247,6 millones de parámetros cabe en GPUs de consumo y permite medir latencia y throughput de un T5 base ajustado frente a alternativas mayores en tareas de generación corta.
- Reproducción de experimentos docentes: el autor publica código, datos y resultados en un repositorio de GitHub, lo que facilita replicar el entrenamiento en una T4 y analizar el efecto del tamaño de datos y del modelo profesor.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre 16 prompts de prueba, comparando el modelo original con el ajustado:

| Metrica | Original | Fine-tuned |
|---|---|---|
| ROUGE-L | 0,155 | 0,397 |
| format_% | 0,000 | 100,000 |
| accuracy_% | 0,000 | 37,500 |
| macro_F1 | 0,000 | 0,336 |
| balanced_accuracy_% | 0,000 | 50,000 |
| false_positive_rate_% | 0,000 | 100,000 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: en fp32, aproximadamente 1 GB de pesos (247,6 M de parámetros); en fp16, alrededor de 0,5 GB; en cuantización de 8 bits, en torno a 0,25 GB. Estas cifras son estimaciones por tamaño de parámetros, no datos publicados por el autor.
- GPU recomendadas: el autor entrenó en una Tesla T4; para inferencia basta cualquier GPU con al menos 2-4 GB de VRAM libre. A100 o H100 no aportan ventaja relevante para este tamaño.
- Cabe en GPU de consumo: sí, en tarjetas como GTX 1650, RTX 3050, RTX 4060 o superiores, e incluso en CPU para volúmenes bajos.
- Opciones de despliegue: `transformers` con pipeline de `text2text-generation`, TGI (Text Generation Inference), vLLM (soporte de encoder-decoder limitado según versión) y conversión a GGUF para llama.cpp u Ollama.
- Latencia y throughput estimados: no disponibles en la información proporcionada; por el tamaño del modelo se espera una latencia de decenas de milisegundos por respuesta corta en GPU moderna, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| flan-t5-base-sba928-iomt-market-research | 247,6 M | no disponible | Ajuste de dominio (IoT médico, formato fijo) | Apache 2.0 | Hugging Face (0 descargas) |
| google/flan-t5-base | 247,6 M | 512 tokens (modelo base) | Instrucciones generales | Apache 2.0 | Hugging Face, ampliamente usado |
| google/flan-t5-large | 783 M | 512 tokens (modelo base) | Instrucciones generales | Apache 2.0 | Hugging Face |
| t5-base | 220 M | 512 tokens (modelo base) | Preentrenamiento texto-a-texto sin instrucciones | Apache 2.0 | Hugging Face |

No se dispone de comparaciones de rendimiento frente a estos modelos en la tarea específica del ajuste, más allá de los resultados frente al modelo original recogidos en la tabla de benchmarks.

## Limitaciones y advertencias

- No es un sistema de detección de intrusiones: el propio autor lo advierte explícitamente en la model card.
- Los datos de evaluación son mínimos (16 prompts de prueba) y provienen de un único testbed (WUSTL-EHMS-2020), por lo que la generalización es muy limitada.
- Los objetivos de entrenamiento fueron generados por un modelo profesor (`openai/gpt-oss-20b`); las cifras y afirmaciones de las respuestas deben verificarse siempre contra la fuente original.
- Tasa de falsos positivos del 100 % y exactitud del 37,5 % en la evaluación publicada: inadecuado para cualquier decisión automatizada en producción.
- Riesgo elevado de alucinación en cifras, evidencias y recomendaciones, dado el tamaño del conjunto de entrenamiento y la naturaleza generativa del modelo.
- Idiomas soportados no documentados; el ajuste se realizó presumiblemente solo en inglés.
- Licencia Apache 2.0 permite uso comercial, pero la calidad y la falta de validación desaconsejan cualquier despliegue productivo sin un ajuste y una evaluación adicionales con datos reales.
- Modelo de trabajo de curso con 0 descargas y 0 likes en el momento de la consulta; sin mantenimiento ni soporte documentado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ismet001/flan-t5-base-sba928-iomt-market-research
- Modelo base: https://huggingface.co/google/flan-t5-base
- Repositorio del autor en GitHub: `Khandoker_Nasrin_Ismet_Ara_SBA_928` (referenciado en la model card; URL completa no disponible en la información proporcionada)
- Dataset de referencia WUSTL-EHMS-2020: no disponible enlace directo en la información proporcionada
- Paper de FLAN-T5 (Scalable Instruction-Following Language Models): no disponible enlace directo en la información proporcionada
