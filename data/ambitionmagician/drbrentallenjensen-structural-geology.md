# ambitionmagician/drbrentallenjensen-structural-geology

## Resumen

Structural Geology Specialist (Demo) es un modelo de generación de texto en inglés especializado en geología estructural, publicado por el investigador independiente Dr. Brent Allen Jensen (Radical Blueprinting Research) bajo el identificador `ambitionmagician/drbrentallenjensen-structural-geology`. Se construye a partir de SmolLM3-3B de Hugging Face TB, al que se le ha fusionado un adaptador especializado en geología estructural y posteriormente se ha cuantizado a GGUF Q4_K_M.

El modelo está orientado a consultas sobre mecanismos de deformación, cartografía estructural, análisis de deformación (strain) y conceptos relacionados, con la particularidad de ejecutarse de forma completamente local y sin conexión a la nube. Con 3.075.098.624 parámetros y un repositorio de 1,9 GB, está pensado para equipos de consumo y despliegue mediante Ollama o cualquier runtime compatible con llama.cpp.

Su relevancia actual radica en el patrón de especialización mediante adaptadores sobre modelos pequeños: demuestra que es posible construir asistentes de dominio acotado y offline con requisitos de hardware mínimos, aunque con las limitaciones propias de un modelo de 3B parámetros.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de HuggingFaceTB/SmolLM3-3B; detalles internos no disponibles) |
| Parametros totales | 3.075.098.624 |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF Q4_K_M (unica publicada) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo parte de SmolLM3-3B, un transformer de 3B parámetros de Hugging Face TB, sobre el que el autor ha fusionado un adaptador especializado en geología estructural. El resultado se ha convertido a GGUF con cuantización Q4_K_M, lo que reduce el tamaño del repositorio a aproximadamente 1,9 GB y permite su ejecución en hardware de consumo.

No se dispone de información sobre el número de tokens de entrenamiento del adaptador, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO. El autor reporta una "sealed exam receipt" con una mejora de +0,6720 de F1 medio sobre conjuntos de tokens (mean token-set F1) respecto al modelo base en un examen de geología estructural retenido, compuesto por ejercicios con plantilla en distribución. El propio autor advierte que esta métrica de ejercicios no constituye una garantía de rendimiento en campo.

## Capacidades

- Generación de texto conversacional en inglés sobre geología estructural.
- Explicación de conceptos: mecanismos de deformación, pliegues, fallas, análisis de deformación.
- Interpretación y discusión de mapas geológicos y secciones transversales.
- Resolución de ejemplos trabajados y comparación de opciones técnicas.
- Generación de preguntas de estudio y simulacros de examen.
- Ejecución completamente offline, sin acceso a la nube ni registro.
- No se ha documentado soporte de tool calling, function calling, agentes, visión, audio ni modo de razonamiento extendido.

## Casos de uso

- Estudio autónomo en campo: el modelo se ejecuta en local mediante Ollama o llama.cpp, por lo que puede consultarse en zonas sin cobertura para repasar conceptos de deformación o repasar la interpretación de una sección transversal.
- Apoyo docente y preparación de exámenes: permite generar preguntas tipo test o de desarrollo sobre pliegues, fallas y análisis de strain, útil para estudiantes que preparan asignaturas de geología estructural.
- Revisión preliminar de mapas y secciones: sirve como primera comprobación de coherencia de una interpretación estructural antes de contrastarla con fuentes primarias o con un especialista.
- Asistente de consulta rápida en oficina técnica: con 1,9 GB de pesos en Q4_K_M cabe en portátiles con GPU integrada o CPU, lo que facilita tener una referencia de dominio siempre disponible sin depender de servicios externos.
- Generación de borradores de material didáctico: el modelo puede redactar explicaciones introductorias o comparativas de mecanismos de deformación que después se revisan y editan.
- Formulación de preguntas para expertos: ayuda a estructurar dudas técnicas concretas antes de consultar a un geólogo colegiado o a un profesor.
- Prototipado de asistentes de nicho: como ejemplo reproducible de especialización mediante adaptadores sobre un modelo de 3B, útil para equipos que quieran replicar el flujo con otros dominios.

## Benchmarks y rendimiento

| Metrica | Resultado | Contexto |
|---|---|---|
| Mean token-set F1 (delta sobre modelo base) | +0,6720 | Examen de geología estructural retenido del autor, ejercicios con plantilla en distribución |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible. La única métrica reportada es interna, no comparable con evaluaciones públicas y declarada por el propio autor como no representativa del rendimiento en campo.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 2-3 GB con cuantización Q4_K_M (pesos de 1,9 GB más overhead de contexto y KV cache).
- GPU recomendadas: cualquier GPU con 4 GB o más de VRAM; no requiere A100 ni H100.
- Cabe en GPU de consumo: sí, en tarjetas como RTX 3050, RTX 4060, RTX 4090 o incluso GPUs integradas con memoria unificada suficiente.
- También ejecutable en CPU mediante llama.cpp u Ollama, con latencia mayor.
- Opciones de despliegue: Ollama (`ollama run ambitionmagician/drbrentallenjensen-structural-geology`), llama.cpp y cualquier runner compatible con GGUF. No se documenta soporte para vLLM ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Especializacion |
|---|---|---|---|---|---|
| Structural Geology Specialist (Demo) | 3,075B | No disponible | Apache-2.0 | GGUF | Geologia estructural (adaptador fusionado) |
| HuggingFaceTB/SmolLM3-3B (base) | 3B | No disponible en esta ficha | Apache-2.0 | Safetensors / GGUF | Generalista |
| Otros modelos de 3B cuantizados en GGUF | ~3B | Variable | Variable | GGUF | Generalista |

La comparación directa con alternativas especializadas en geología estructural no está disponible: no se han identificado en la información proporcionada otros modelos de dominio con los que contrastar. Frente a su modelo base, la diferencia principal es la fusión del adaptador especializado y la cuantización Q4_K_M, con la mejora declarada de +0,6720 de F1 en el examen interno del autor.

## Limitaciones y advertencias

- Modelo pequeño (3B parámetros): el propio autor advierte que "puede ser fluido y estar equivocado"; el riesgo de alucinación en datos técnicos concretos es significativo.
- La métrica de mejora (+0,6720 F1) proviene de ejercicios con plantilla en distribución, no de evaluación en campo ni de benchmarks públicos.
- Solo soporta inglés; no hay capacidades multilingües documentadas.
- La longitud de contexto no está especificada, lo que dificulta planificar tareas con documentos largos.
- No es un sustituto del juicio profesional de un geólogo colegiado, de la normativa vigente ni de los procedimientos de sitio; el autor lo indica explícitamente.
- Licencia Apache-2.0: permite uso comercial, pero conviene verificar las obligaciones de atribución y las condiciones del modelo base SmolLM3-3B.
- Es una demo gratuita; el autor comercializa un "Pro kit" con biblioteca de referencia offline y ejemplos trabajados, lo que implica que la versión pública puede tener capacidades reducidas respecto a la de pago.
- No se documenta soporte de tool calling, agentes ni modo de razonamiento, lo que limita su integración en pipelines automatizados complejos.

## Enlaces

- Hugging Face: https://huggingface.co/ambitionmagician/drbrentallenjensen-structural-geology
- Ollama: https://ollama.com/ambitionmagician/drbrentallenjensen-structural-geology
- Pro kit del autor: https://drbrentallenjensen.gumroad.com/l/ripgu
- Modelo base: https://huggingface.co/HuggingFaceTB/SmolLM3-3B
