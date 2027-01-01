# HexaAiCompany/Hexa1-9B-Arabic-Instruct

## Resumen

Hexa1-9B-Arabic-Instruct es un ajuste fino mediante LoRA del modelo Qwen/Qwen3.5-9B, desarrollado por i0nlyaziz bajo el sello HexaAiCompany, orientado a la generación de texto instructivo en árabe. El objetivo principal es mejorar la calidad de las respuestas directas en árabe estándar moderno (MSA) y reducir la verbosidad del modelo base: mientras que Qwen3.5-9B tiende a producir respuestas largas y en ocasiones no solicitadas, este ajuste genera contestaciones más concisas, por ejemplo, respondiendo "بغداد" (Bagdad) a la pregunta por la capital de Irak, frente a un párrafo extenso del modelo base.

El ajuste se realizó exclusivamente sobre datos conversacionales e instructivos en árabe, combinando un conjunto mayoritariamente traducido automáticamente (AdaMLLab/smolkalam-arabic-conversational-sft) con ejemplos escritos o editados por personas (CohereLabs/aya_dataset), más algunos ejemplos cortos que enseñan al modelo su identidad. Los resultados publicados indican una mejora de 3 puntos en ArabicMMLU con 500 preguntas aleatorias sin modo pensamiento (66,8% a 69,8%) y una reducción significativamente mayor de la perdida en 320 ejemplos retenidos (1,329 a 0,958).

Es relevante ahora por dos razones: por un lado, arroja luz sobre cómo un ajuste LoRA de rango bajo sobre un modelo generalista de 9B puede mejorar sustancialmente el comportamiento instructivo en un idioma no inglés con presupuesto computacional reducido (una época, batch 8, lr 5e-05); por otro, evidencia las limitaciones de este enfoque, ya que el modelo sacrifica contenido explicativo (como nombres propios o desarrollo de razonamiento) por concisión, lo que puede ser deseable en algunos despliegues pero problemático en tareas que requieren detalle. El modelo es solo texto, con licencia Apache 2.0, y está integrado en el ecosistema transformers con pesos en safetensors.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen3.5 text, base Qwen/Qwen3.5-9B); detalle de parámetros activos no disponible |
| Parametros totales | 9B (según nombre del modelo y base asociado); no disponible desglose interno |
| Parametros activos | No disponible (no indicado que sea MoE) |
| Longitud de contexto | No disponible en la model card; el modelo base Qwen3.5-9B referencia 256K en una respuesta generada, no confirmado oficialmente |
| Tipos de cuantizacion | No disponible (modelo publicado en safetensors; compatible con cuantización estándar de transformers) |
| Idiomas soportados | Árabe (ar) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors |

## Arquitectura y entrenamiento

Hexa1-9B-Arabic-Instruct parte de Qwen/Qwen3.5-9B, un transformer de tipo text-only (etiqueta qwen3_5_text en Hugging Face). El ajuste se realizó mediante LoRA de rango 16, durante una época, con tamaño de lote 8 y tasa de aprendizaje 5e-05, y posteriormente se fusionó con los pesos base. No se especifica el número total de tokens de entrenamiento ni la composición exacta del dataset tras el filtrado, aunque se enumeran las fuentes: AdaMLLab/smolkalam-arabic-conversational-sft, construido a partir de subconjuntos de SmolTalk, Tulu 3, OpenThoughts3 y SmolLM3, en todos los casos con la variante no-think; y CohereLabs/aya_dataset, con ejemplos de árabe humano y licencia Apache 2.0. Se añadieron además ejemplos cortos para inculcar la identidad del modelo.

La innovación técnica destacable es el trabajo de concisión y la adaptación al árabe sin recurrir a destilación ni RLHF o DPO (no se mencionan estas técnicas). El modelo no emplea modo pensamiento: la model card indica explícitamente que debe usarse con `enable_thinking=False` porque se entrenó con respuestas directas sin trazas de razonamiento. La comparación cualitativa publicada muestra reducción de respuestas largas y autopromoción, pero también episodios de pérdida de información: por ejemplo, al analizar sintácticamente "قرأ الطالبُ الكتابَ", el ajuste introduce un error ("علامة جزمه السكون") que no está presente en la base, y en la pregunta por la capital de Irak omite detalles contextuales que el modelo base sí aportaba.

## Capacidades

- Generación de texto en árabe en formato instructivo y conversacional.
- Respuestas directas y concisas, entrenadas para no generar trazas de razonamiento (modo no-think).
- Comprensión de instrucciones simples y tareas de formato, como listas y resúmenes acotados (aunque con adherencia variable a restricciones de longitud, como se observa en el ejemplo de resumen en tres puntos).
- Aritmética básica y resolución de problemas matemáticos elementales en un solo paso o encadenados breves, como muestra el ejemplo de cálculo del importe restante.
- Análisis gramatical elemental en árabe, con resultados mixtos: reproduce etiquetas como fā'ila (فاعل) y maf'ūl (مفعول), pero introduce imprecisiones.
- Identidad propia: responde correctamente cuando se le pregunta quién es, identificándose como Hexa-1-9B-Arabic-Instruct.
- Capacidad multilingüe: limitada al árabe según los idiomas declarados y la documentación.
- No se menciona soporte de tool calling, function calling, agentes, visión, audio ni otras capacidades multimodales.

## Casos de uso

- Atención al cliente en árabe: el modelo puede gestionar respuestas directas y concisas a preguntas frecuentes, útil cuando se prioriza brevedad y bajo coste computacional frente a explicaciones extensivas. Es adecuado porque reduce la verbosidad del modelo base y responde en el mismo idioma.
- Clasificación y extracción simple en árabe: p. ej., responder "بغداد" a "¿Cuál es la capital de Irak?" puede integrarse como primitiva de respuesta para preguntas factuales de una palabra, aunque debe validarse contra una base de conocimiento.
- Análisis sintáctico básico para fines educativos: con revisión humana, los etiquetados parciales de funciones gramaticales pueden usarse en herramientas de aprendizaje de árabe, pero los errores documentados exigen verificación.
- Generación de disculpas o mensajes breves en contextos de oficina: el ajuste produce mensajes muy escuetos (por ejemplo, "أعتذر عن تأخري عن الموعد"), adecuados para plantillas automatizadas, aunque con menor contenido que el modelo base.
- Cálculo de operaciones aritméticas básicas explicadas en una línea: el modelo puede devolver expresiones intermedias y resultados finales (como en el ejemplo de 1250 + 3*500), útil para pedagogía o validación de cálculos simples.
- Resumen acotado en listas breves: se puede emplear para tareas como resumir en tres puntos clave sin superar cinco palabras por punto, si bien el modelo puede rebasar o incumplir la restricción de formato.
- Base para ajustes LoRA adicionales en nichos concretos: su licencia Apache 2.0 y su formato safetensors permiten tomarlo como punto de partida para un nuevo fine-tune en dominios especializados (médico, legal, etc.), aunque su capacidad de generalización no ha sido evaluada.

## Benchmarks y rendimiento

| Metrica | Qwen3.5-9B (base) | Hexa1-9B-Arabic-Instruct |
|---|---|---|
| ArabicMMLU, 500 preguntas aleatorias (mayor es mejor) | 66,8% | 69,8% |
| Loss en 320 ejemplos retenidos (menor es mejor) | 1,329 | 0,958 |

Notas: la model card advierte que, con este número de preguntas, una diferencia de unos 4 puntos o menos puede deberse al azar, y que los ejemplos retenidos provienen de las mismas fuentes que los datos de entrenamiento, por lo que la menor loss es esperable. No se han publicado resultados adicionales en benchmarks como MMLU, HumanEval o GSM8K en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita. Como referencia, un modelo de 9B con pesos en bfloat16 requiere aproximadamente 18-20 GB solo para el modelo. El tamaño del repositorio es de 17,9 GB, consistente con safetensors en precisión completa; no obstante, la model card no confirma el tamaño exacto de los pesos.
- GPU recomendadas: no disponible en la documentación. Por tamaño, una GPU con 24 GB (RTX 4090, A10G) sería límite; A100, H100, L40S y similares son candidatas estándar para 9B en bf16.
- Cabe en consumer GPU: sí, con cuantización de 4 u 8 bits, aunque el autor no publica comprobaciones al respecto.
- Opciones de despliegue: el modelo se publica con library_name=transformers y pipeline_tag=text-generation. Es compatible con vLLM, TGI y llama.cpp/LM Studio mediante conversión a GGUF, no obstante no se aportan artefactos de conversión en la model card.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento relevante | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Hexa1-9B-Arabic-Instruct | 9B (no disponible desglose) | No disponible | ArabicMMLU 69,8% (500 preguntas); loss 0,958 en 320 ejemplos retenidos | Apache 2.0 | Hugging Face (HexaAiCompany/Hexa1-9B-Arabic-Instruct) |
| Qwen/Qwen3.5-9B | 9B (no disponible desglose) | Referencia de 256K en salida no confirmada | ArabicMMLU 66,8% (500 preguntas); loss 1,329 en 320 ejemplos retenidos | Apache 2.0 | Hugging Face (base) |
| Modelos específicamente árabes comparables | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos de benchmarks comparativos con otros ajustes en árabe en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: la mayor parte de los datos de entrenamiento es traducción automática, con los sesgos propios de esa técnica y de los datasets de origen (SmolTalk, Tulu 3, OpenThoughts3, SmolLM3, Aya).
- Riesgo de alucinación: la model card indica que puede afirmar hechos incorrectos; en el ejemplo de análisis sintáctico introduce una imprecisión ("علامة جزمه السكون") ausente en el modelo base.
- Cobertura de dialectos: el árabe iraquí no es un foco del entrenamiento, por lo que el rendimiento en ese dialecto puede ser reducido; igualmente, no hay evaluación de otros dialectos.
- Modo pensamiento: debe usarse con `enable_thinking=False`; no está entrenado para trazas de razonamiento y su comportamiento si se habilita no está documentado.
- Restricciones de licencia: los propios pesos son Apache 2.0, pero el dataset SmolKalam combina varios datasets aguas arriba con sus propias licencias, por lo que su uso comercial requiere revisar dichas licencias.
- Riesgos en producción: no ha sido evaluado en seguridad, y la model card desaconseja explícitamente su uso para decisiones médicas, legales o financieras.
- Rendimiento de instrucciones: los ejemplos muestran respuestas excesivamente breves (por ejemplo, una sola palabra para la capital de Irak) y adherencia parcial a restricciones de formato (resumen en tres puntos de cinco palabras); no se recomienda para tareas que requieran explicación detallada o razonamiento profundo.
- Los benchmarks publicados son sobre un conjunto pequeño (500 preguntas), de modo que las conclusiones deben considerarse preliminares y no sustituyen una evaluación en el caso de uso concreto.

## Enlaces

- Hugging Face: https://huggingface.co/HexaAiCompany/Hexa1-9B-Arabic-Instruct
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Dataset de entrenamiento (conversacional SFT): https://huggingface.co/datasets/AdaMLLab/smolkalam-arabic-conversational-sft
- Dataset de entrenamiento (Aya): https://huggingface.co/datasets/CohereLabs/aya_dataset
- Perfil del desarrollador: https://huggingface.co/i0nlyaziz
- Organización: https://huggingface.co/HexaAiCompany
