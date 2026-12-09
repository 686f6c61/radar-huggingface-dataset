# agurung/cobalt-seeded-rl-base-ramp25-stoppen-gen4k-ep2-ncp5-q4v2-groot16

## Resumen

Cobalt seeded RL base ramp25 stoppen gen4k ep2 ncp5 q4v2 groot16 es un ajuste fino por aprendizaje por refuerzo (GRPO) del modelo Qwen/Qwen3-4B-Instruct-2507, publicado por el usuario agurung en Hugging Face. El modelo parte de la familia Qwen3 de Alibaba, una arquitectura transformer densa de 4.411 millones de parametros (4,4 B) orientada a generacion de texto, y se especializa en una tarea muy concreta: la planificacion del siguiente capitulo en un contexto de escritura narrativa por capitulos ("next-chapter planning").

El entrenamiento se realizo sobre 7.075 ejemplos de planificacion de capitulo siguiente y la seleccion del checkpoint se hizo con 1.120 ejemplos de validacion reservados, con ocho muestras por ejemplo. La seleccion no usa una tasa de acierto binaria, sino la media del mejor de ocho de una recompensa contrastiva continua, lo que indica un esfuerzo por optimizar la calidad relativa de los planes generados frente a alternativas (foils) de otros libros y del mismo libro.

El modelo es relevante como ejemplo de pipeline de RL aplicado a un modelo pequeno (4 B) y desplegable en hardware de consumo, con un recetario documentado (GRPO, dos episodios, 4.096 tokens generados, penalizacion por longitud excesiva y atencion en anillo). No obstante, se trata de un checkpoint de investigacion con muy poca traccion (18 descargas, 0 likes) y sin documentacion publica sobre licencia, idiomas o evaluacion estandar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (familia Qwen3) |
| Parametros totales | 4.411.424.256 (4,4 B) |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible en la informacion proporcionada (el modelo base Qwen3-4B-Instruct-2507 soporta contexto largo, pero no se especifica la cifra) |
| Tipos de cuantizacion | no disponible (el nombre del checkpoint incluye "q4v2", pero no se documenta el esquema de cuantizacion) |
| Idiomas soportados | no disponibles |
| Licencia | no disponible |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del Qwen3-4B-Instruct-2507: un transformer denso de 4,4 B de parametros con atencion estandar y capacidad de generacion de texto conversacional. Sobre esta base se aplico un ajuste fino con GRPO (Group Relative Policy Optimization), una variante de RL sin modelo critico que estima la ventaja relativa dentro de un grupo de muestras generadas para la misma entrada.

Segun la model card, el entrenamiento consta de dos episodios con 4.096 tokens generados por muestra, atencion en anillo con factor 2, una penalizacion multiplicativa por longitud excesiva de hasta el 25 % y una anulacion de la recompensa (-1) para muestras truncadas. La recompensa es contrastiva y continua: mide la mejora propia en espacio de ratios por encima de 5, restando penalizaciones por foils de otros libros y del mismo libro por encima de 15 con pesos 0,5 y 0,25 respectivamente; la recompensa propia no tiene tope y un plan mal formado recibe -25. La seleccion del checkpoint (paso 80, semilla 42, brazo "groot16") se hizo sobre validacion con best-of-eight, sin que los ejemplos de test entren en la seleccion. El autor indica que las hojas v2 subyacentes se conservan y que los parametros de seleccion, linaje y recompensa estan en PROTOCOL_B.json.

## Capacidades

- Generacion de texto conversacional en el estilo del modelo base Qwen3-4B-Instruct-2507.
- Planificacion de capitulos siguientes en contextos narrativos por capitulos (tarea principal del ajuste).
- Razonamiento multi-paso orientado a producir planes estructurados y malformaciones penalizadas durante el entrenamiento.
- Soporte de tool calling y function calling heredado del modelo base (no validado especificamente en este checkpoint).
- Capacidades multilingues heredadas del modelo base, aunque no se documentan idiomas concretos.
- No se documentan capacidades de vision, audio ni modo de razonamiento explicito con etiquetas think en este checkpoint.

## Casos de uso

- Planificacion narrativa asistida: dado el resumen de los capitulos previos de una novela, el modelo genera un plan para el capitulo siguiente con arcos, conflictos y giros; es el escenario para el que fue entrenado con 7.075 ejemplos.
- Herramienta de escritura por capitulos en editoriales: integrado en un editor, propone esquemas de capitulo que el autor revisa antes de redactar, reduciendo el tiempo de estructuración.
- Generacion de sinopsis y escaletas para series o sagas: el modelo puede producir planes encadenados manteniendo coherencia con libros anteriores si se le pasa el contexto acumulado.
- Investigacion en RL para generacion de texto: sirve como referencia reproducible de un pipeline GRPO con recompensa contrastiva y seleccion best-of-eight sobre un modelo de 4 B.
- Prototipado de agentes de escritura multi-paso: combinado con tool calling del modelo base, puede consultar fichas de personajes o bases de datos de tramas antes de proponer un plan.
- Despliegue local en estaciones de trabajo: al ser un modelo de 4,4 B, cabe en GPUs de consumo y permite iterar sobre planes sin enviar manuscritos a servicios externos.
- Evaluacion de tecnicas de penalizacion por longitud y truncamiento: el recetario documentado permite reproducir experimentos sobre control de longitud en RL.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta metricas internas de seleccion (recompensa contrastiva continua best-of-eight sobre 1.120 ejemplos de validacion), sin valores numericos concretos ni comparacion con MMLU, HumanEval, GSM8K u otros.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16/BF16: aproximadamente 9 GB solo para pesos (4,4 B x 2 bytes), mas cache KV y overhead, en torno a 11-14 GB segun longitud de contexto.
- VRAM estimada en cuantizacion de 8 bits: unos 5-6 GB de pesos, total aproximado de 7-9 GB.
- VRAM estimada en cuantizacion de 4 bits: unos 3 GB de pesos, total aproximado de 4-6 GB.
- GPU recomendadas: A100 40 GB u H100 para servicio de alta concurrencia; RTX 4090 (24 GB) o RTX 3090 para FP16 con contexto moderado; RTX 4060 Ti 16 GB o similar para cuantizacion de 8 bits.
- Cabe en GPU de consumo: si, en tarjetas con 8 GB o mas usando cuantizacion de 4-8 bits.
- Opciones de despliegue: transformers, text-generation-inference (etiqueta endpoints_compatible), vLLM; llama.cpp y Ollama requeririan conversion a GGUF no documentada por el autor.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especializacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Cobalt seeded RL (este modelo) | 4,4 B | no disponible | Planificacion de capitulos (RL/GRPO) | no disponible | Hugging Face, 18 descargas |
| Qwen/Qwen3-4B-Instruct-2507 (base) | 4,4 B | no disponible en esta ficha | Instruccion general, conversacional | segun Qwen (no verificada aqui) | Hugging Face, ampliamente usado |
| Qwen3-4B (version original) | 4,1-4,4 B | no disponible en esta ficha | Instruccion y razonamiento | segun Qwen (no verificada aqui) | Hugging Face |

No se dispone de datos de rendimiento comparables entre estos modelos en la informacion proporcionada; la comparativa se limita a parametros, especializacion y disponibilidad.

## Limitaciones y advertencias

- Licencia no declarada: no se puede asumir uso comercial permitido; hay que contactar con el autor o consultar la licencia del modelo base Qwen3-4B-Instruct-2507.
- Idiomas no documentados: aunque herede capacidades del modelo base, no hay garantia de calidad fuera del ingles usado en el entrenamiento.
- Riesgo de alucinacion: al ser un modelo de 4 B ajustado con RL sobre una tarea estrecha, puede generar planes plausibles pero incoherentes con el contexto narrativo si este es largo o atipico.
- Sobreajuste a la tarea: el ajuste esta orientado a planificacion de capitulos; su rendimiento en tareas generales puede degradarse respecto al modelo base.
- Seleccion optimizada con recompensa interna: la metrica de seleccion (recompensa contrastiva) no equivale a calidad humana; no hay evaluacion ciega por anotadores.
- Traccion minima: 18 descargas y 0 likes, sin issues ni discusion publica, lo que reduce la confianza en produccion.
- Sin datos de benchmarks publicos ni de latencia: dificil justificar su eleccion frente al modelo base sin evaluacion propia.
- El nombre del checkpoint sugiere cuantizacion (q4v2) pero no se documenta el esquema; verificar los pesos antes de desplegar.

## Enlaces

- Hugging Face: https://huggingface.co/agurung/cobalt-seeded-rl-base-ramp25-stoppen-gen4k-ep2-ncp5-q4v2-groot16
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la informacion disponible.
