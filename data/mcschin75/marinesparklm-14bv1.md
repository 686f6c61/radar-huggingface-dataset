# mcschin75/MarineSparkLM-14Bv1

## Resumen

MarineSparkLM-14Bv1 es un adaptador LoRA de instrucciones en inglés para ingeniería marina y offshore, desarrollado por el Dr. Cheng Siong Chin (Newcastle University, campus de Singapur). Se entrena sobre el modelo base zjunlp/OceanGPT-basic-14B-v0.1, un transformer de arquitectura Qwen2 con 14,23 mil millones de parámetros. El adaptador entrena 62.341.120 parámetros (0,44 % del modelo base) mediante ajuste fino supervisado con máscara sobre los tokens de respuesta, usando 2.295 pares pregunta-respuesta repartidos en diez temáticas de ingeniería naval y offshore.

El modelo surge como hermano mayor de MarineSparkLM-4B, con el objetivo de medir si un modelo base más grande justifica el coste adicional. Los resultados publicados por el autor muestran una pérdida de validación de 1,829 frente a 1,853 del adaptador de 4B sobre el mismo conjunto de validación, y perplejidad de 6,88 frente a 7,76 en el adaptador complementario de continuación de texto. La mejora es incremental: las respuestas tienden a ser algo más detalladas técnicamente, pero la diferencia no es de un salto cualitativo.

Es relevante ahora como ejemplo de adaptación de dominio económico sobre un modelo base ya especializado, aunque su madurez de evaluación es limitada: no se ha repetido la evaluación de tasa de fabricación y abstención que sí se realizó para la variante de 4B, y el repositorio registra 0 descargas y 0 me gusta en el momento de redactar esta ficha.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Qwen2 (modelo base); adaptador LoRA PEFT |
| Parametros totales | 14,23 mil millones (modelo base) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | bfloat16 y 4 bits NF4 mediante bitsandbytes |
| Idiomas soportados | Inglés (en) |
| Licencia | MIT |
| Formato de pesos | Safetensors (adaptador LoRA PEFT; repo de 0,3 GB) |

## Arquitectura y entrenamiento

El adaptador se construye sobre OceanGPT-basic-14B-v0.1, un transformer denso de arquitectura Qwen2 con 14,23B de parámetros. LoRA entrena 62.341.120 parámetros, el 0,44 % del base, con PEFT 0.21.2. El ajuste se realiza con máscara de pérdida solo sobre los tokens de respuesta (answer-masked instruction tuning), lo que evita que el modelo aprenda a reproducir las preguntas.

El conjunto de entrenamiento consta de 2.295 pares de pregunta-respuesta: 114 redactados manualmente a partir de pasajes reales de un corpus y 2.181 generados pidiendo al modelo base sin adaptar que formulara preguntas, con filtrado posterior por topicalidad y autosuficiencia. Las diez temáticas cubiertas son arquitectura naval, hidrodinámica, propulsión y maquinaria, estructuras offshore, energía offshore, control y autonomía, vehículos marinos, sensores y comunicaciones, simulación y modelización, y operaciones marítimas. El conjunto de datos es idéntico al usado en MarineSparkLM-4B y mantiene la misma limitación conocida de ruido topical residual en la capa generada. No se documenta el uso de RLHF ni DPO.

## Capacidades

- Generación de texto conversacional en inglés con foco en ingeniería marina y offshore.
- Respuestas técnicas sobre diez temáticas: arquitectura naval, hidrodinámica, propulsión, estructuras offshore, energía offshore, control y autonomía, vehículos marinos, sensores y comunicaciones, simulación y operaciones marítimas.
- Conformidad con plantilla de chat mediante `apply_chat_template` de Transformers.
- Ejecución en precisión bfloat16 o cuantización 4 bits NF4 con bitsandbytes.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: limitadas al inglés según la tarjeta del modelo.
- Modo de razonamiento o etiquetas think: no disponible en la información proporcionada.
- Visión o audio: no disponibles en la información proporcionada.

## Casos de uso

- Redacción asistida de documentación técnica offshore: el adaptador puede generar borradores de procedimientos o fichas técnicas sobre estructuras offshore y operaciones marítimas, con la ventaja de estar ajustado al vocabulario y las temáticas del dominio; el resultado debe revisarse por un ingeniero.
- Apoyo a consultas de ingeniería naval en inglés: útil como asistente de primera línea para explicar conceptos de hidrodinámica, propulsión o arquitectura naval, siempre tratando la respuesta como borrador y no como fuente de verdad.
- Preparación de material formativo y preguntas de estudio: a partir de preguntas tipo sobre sistemas de tratamiento de agua de lastre o cumplimiento normativo marítimo, el modelo produce respuestas con mayor detalle técnico que la variante de 4B.
- Exploración de sistemas de control y autonomía marina: como ayuda para esbozar descripciones de sensores, comunicaciones o arquitecturas de control, dado que el adaptador cubre esas temáticas en el conjunto de entrenamiento.
- Asistencia en simulación y modelización: generación de explicaciones introductorias o resúmenes de enfoques de simulación marina, aprovechando el ajuste de dominio para mantener el tema.
- Evaluación comparativa de adaptadores de dominio: el propio modelo está pensado como experimento para medir si un base de 14B justifica el coste frente a uno de 4B, por lo que sirve como referencia en estudios de adaptación de dominio.
- Prototipado de asistentes conversacionales especializados en ingeniería marina: mediante Transformers y PEFT se puede integrar en aplicaciones internas con carga en bfloat16 o 4 bits.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la información disponible. Los únicos números reportados por el autor son métricas internas de validación:

| Metrica | MarineSparkLM-14Bv1 | MarineSparkLM-4Bv1 |
|---|---|---|
| Pérdida de validación (mejor) | 1,829 | 1,853 |
| Perplejidad del adaptador de continuación (no subido) | 6,88 | 7,76 |
| Prompts cualitativos fijos | 10 | 10 |

Ambas métricas corresponden a comparaciones emparejadas con los mismos datos de validación, prompts y ajustes de generación. No hay puntuación absoluta de precisión ni comparación estadística en dos rondas para este modelo.

## Requisitos de hardware

- VRAM estimada en bfloat16: aproximadamente 28-30 GB solo para los pesos del base de 14,23B, más overhead de activaciones y caché KV; en la práctica se recomienda un mínimo de 32 GB.
- VRAM estimada en 4 bits NF4: alrededor de 8-10 GB para los pesos más overhead; la calidad 4 bits frente a bfloat16 no se volvió a evaluar para este modelo.
- GPU recomendadas: A100 40/80 GB, H100 80 GB o L40S 48 GB para bfloat16; en consumer, RTX 4090 (24 GB) solo es viable con cuantización 4 bits.
- Cabe en consumer GPU solo en 4 bits; en bfloat16 no cabe en una RTX 4090 de 24 GB.
- Opciones de despliegue: Transformers más PEFT (procedimiento documentado en la tarjeta), bitsandbytes para 4 bits. No se documentan recetas para vLLM, llama.cpp, Ollama ni TGI (el adaptador es LoRA sobre un base específico, lo que complica el despliegue con servidores que no gestionen adaptadores PEFT).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| MarineSparkLM-14Bv1 | 14,23B (base) + 62,3M adaptador | No disponible | MIT | Hugging Face, 0 descargas | Evaluación interna: pérdida 1,829 |
| MarineSparkLM-4Bv1 | 4B (base) + adaptador | No disponible | MIT | Hugging Face | Evaluación más completa, con prueba de fabricación y abstención; pérdida 1,853 |
| zjunlp/OceanGPT-basic-14B-v0.1 | 14,23B | No disponible | No disponible | Hugging Face | Modelo base sin adaptar; sin ajuste de instrucciones específico para este dominio |
| Adaptador de continuación 14B (no subido) | 14,23B + adaptador | No disponible | No disponible | No disponible | Perplejidad 6,88 en texto de corpus; no publicado en Hugging Face |

## Limitaciones y advertencias

- Precisión absoluta modesta y no evaluada de forma independiente con el protocolo en dos rondas y significación estadística aplicado a MarineSparkLM-4B; aquí solo hay pérdida, perplejidad y 10 prompts cualitativos fijos.
- El conjunto de entrenamiento es parcialmente generado por modelo, no verificado íntegramente por humanos, y conserva ruido topical residual en la capa generada.
- Comportamiento de fabricación y abstención en preguntas fuera del corpus: no probado. La variante de 4B midió una tasa alta de fabricación confiada y aplicó entrenamiento de abstención con dosis-respuesta para reducirla parcialmente; nada de eso se ha repetido para este modelo, por lo que no debe asumirse que herede la tasa mitigada (ya imperfecta) de la variante de 4B.
- No es una fuente verificada de hechos de ingeniería: debe tratarse como ayuda de redacción con sesgo de dominio, no como verdad objetiva, y verificar de forma independiente cualquier dato que soporte una decisión.
- La calidad en 4 bits NF4 no se ha comparado frente a bfloat16 en este modelo (la comparación se hizo con el 4B).
- Soporte de herramientas, agentes y modo de razonamiento no documentados.
- Idioma limitado al inglés, lo que restringe su uso en contextos en castellano sin ajuste adicional.
- Licencia MIT en el adaptador, pero la licencia y términos del modelo base OceanGPT deben comprobarse por separado antes de uso comercial.
- Repositorio con 0 descargas y 0 me gusta; proyecto en fase experimental y sin adopción comunitaria observable.

## Enlaces

- Hugging Face del adaptador: https://huggingface.co/mcschin75/MarineSparkLM-14Bv1
- Modelo base: https://huggingface.co/zjunlp/OceanGPT-basic-14B-v0.1
- Variante de 4B: https://huggingface.co/mcschin75/MarineSparkLM-4Bv1
- Repositorio de código y evaluación: https://github.com/mcschin1/MarineSparkLM-14B
