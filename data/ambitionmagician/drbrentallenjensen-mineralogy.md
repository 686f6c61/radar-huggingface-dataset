# ambitionmagician/drbrentallenjensen-mineralogy

## Resumen
Modelo especializado en mineralogía y geología, publicado por el usuario ambitionmagician (atribuido en la model card a Dr. Brent Allen Jensen, investigador independiente de Radical Blueprinting Research). Se trata de un ajuste fino del modelo base HuggingFaceTB/SmolLM3-3B, con el adaptador de especialista fusionado y cuantizado a GGUF Q4_K_M, distribuido como demo gratuita orientada a ejecución local sin conexión.

El modelo resuelve consultas de identificación y clasificación de minerales: fórmulas químicas, sistemas cristalinos, dureza y pruebas de raya, exfoliación, peso específico y propiedades diagnósticas para distinguir minerales parecidos. Su relevancia práctica está en que cabe en hardware convencional (aproximadamente 1,9 GB en Q4_K_M) y funciona en CPU, lo que permite usarlo como compañero de estudio y de campo en dispositivos sin GPU.

El autor declara explícitamente que es un modelo pequeño de demostración y que puede ser fluido pero incorrecto, especialmente con minerales de aspecto similar; recomienda confirmar cualquier resultado con pruebas físicas sobre la muestra real y con referencias fiables.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de SmolLM3-3B; detalles internos no disponibles) |
| Parametros totales | 3.075.098.624 (aproximadamente 3,08 mil millones) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF Q4_K_M (única publicada) |
| Idiomas soportados | No disponibles (la model card está en inglés) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento
El modelo parte de HuggingFaceTB/SmolLM3-3B, un transformer decoder-only de 3.075 millones de parámetros, sobre el que se ha fusionado un adaptador de especialista en mineralogía. El resultado se ha cuantizado a GGUF Q4_K_M, lo que reduce el repositorio a unos 1,9 GB y permite inferencia en CPU sin conexión.

No se dispone de datos sobre el número de tokens de entrenamiento del ajuste, la composición del dataset ni si se emplearon técnicas de RLHF o DPO. El autor aporta una "sealed exam receipt" con 150 preguntas retenidas: token-F1 de 0,1660 para el modelo base frente a 0,7661 para el especialista, una mejora de +0,6002. El propio autor advierte que el examen es in-distribution (preguntas estructuradas de mineralogía del mismo tipo que las usadas para construir el especialista), por lo que la puntuación evidencia mejora en la materia pero no constituye una garantía de campo.

## Capacidades
- Identificación y clasificación de minerales a partir de descripciones de propiedades observables.
- Formulación de fórmulas químicas y adscripción a grupos minerales.
- Determinación de sistemas cristalinos.
- Razonamiento sobre dureza y pruebas de raya (scratch tests).
- Interpretación de raya (streak) y exfoliación (cleavage).
- Cálculo de peso específico, incluida la explicación del procedimiento de cálculo.
- Distinción de propiedades diagnósticas entre minerales de aspecto similar.
- Información sobre ocurrencia (yacimientos) y usos de minerales.
- Generación de texto conversacional en inglés, orientada a preguntas y respuestas técnicas.
- No se documenta soporte de tool calling, function calling, agentes, razonamiento multi-paso, visión, audio ni modo de razonamiento explícito.

## Casos de uso
- Identificación de muestras de mano en campo: el modelo recibe una descripción de propiedades (dureza, raya, exfoliación, brillo) y propone minerales candidatos y pruebas adicionales para discriminar entre ellos; es adecuado porque funciona sin conexión en un portátil o incluso en CPU.
- Apoyo docente en asignaturas de mineralogía: estudiantes pueden plantear preguntas sobre sistemas cristalinos, fórmulas y grupos minerales y obtener respuestas estructuradas como complemento al laboratorio.
- Cálculo guiado de peso específico: el modelo explica el procedimiento y ayuda a interpretar los valores obtenidos en muestras reales.
- Guía de pruebas diagnósticas: ante una muestra desconocida, sugiere la secuencia de pruebas físicas (dureza, raya, ácido, exfoliación) más informativa para acotar el diagnóstico.
- Aficionados a la mineralogía y coleccionistas: consulta rápida sobre propiedades, ocurrencia y usos de minerales durante la catalogación de colecciones.
- Asistente de estudio para exámenes: generación de preguntas y respuestas de práctica sobre propiedades diagnósticas y clasificación, aprovechando el ajuste específico del dominio.
- Primer filtro en flujos de catalogación: como ayuda preliminar para etiquetar muestras descritas textualmente antes de la revisión por un especialista o de un ensayo de laboratorio.

## Benchmarks y rendimiento

| Evaluacion | Modelo base (SmolLM3-3B) | Especialista | Diferencia |
|---|---|---|---|
| Examen retenido de mineralogía (150 preguntas, token-F1) | 0,1660 | 0,7661 | +0,6002 |

El autor indica que el examen es in-distribution, por lo que la mejora refleja el ajuste al dominio y no un rendimiento garantizado en condiciones de campo. No se han publicado otros resultados de benchmarks (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: aproximadamente 1,9 GB en Q4_K_M; el modelo puede ejecutarse íntegramente en CPU una vez descargado.
- GPU recomendadas: no se especifican; por tamaño, cualquier GPU con 2-3 GB de VRAM disponible es suficiente, incluidas GPUs de consumo como GTX 1650, RTX 3050 o superiores.
- Cabe en GPU de consumo: sí, en cualquier GPU con al menos 2-3 GB de VRAM; también en CPU.
- Opciones de despliegue: Ollama (`ollama run ambitionmagician/drbrentallenjensen-mineralogy`), llama.cpp y cualquier runtime compatible con GGUF; el tag `endpoints_compatible` sugiere compatibilidad con endpoints de inferencia estándar.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especializacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ambitionmagician/drbrentallenjensen-mineralogy | 3,08 mil millones | No disponible | Mineralogía y geología | Apache-2.0 | GGUF en Hugging Face y Ollama |
| HuggingFaceTB/SmolLM3-3B (base) | 3,08 mil millones | No disponible en la informacion proporcionada | Propósito general | Apache-2.0 | Hugging Face |
| Otros modelos especializados en mineralogía | No disponible | No disponible | No disponible | No disponible | No disponible |

La comparación relevante es con el modelo base: el especialista obtiene token-F1 de 0,7661 frente a 0,1660 en el examen de dominio del autor, a costa de heredar las limitaciones de un modelo de 3B y de estar ajustado a un dominio muy concreto. No se han identificado en la información disponible otros modelos comparables de mineralogía.

## Limitaciones y advertencias
- El autor advierte que es un modelo pequeño de demostración y que puede ser fluido pero incorrecto, especialmente al distinguir minerales de aspecto similar.
- Riesgo de alucinación en fórmulas químicas, propiedades diagnósticas y datos de ocurrencia; toda respuesta debe verificarse con pruebas físicas sobre la muestra real (dureza, raya, exfoliación, ácido, peso específico) y con referencias fiables.
- No es sustituto del juicio profesional, de un ensayo de laboratorio ni de procedimientos de seguridad en obra o campo.
- La evaluación reportada es in-distribution; no hay evidencia publicada de generalización fuera de ese tipo de preguntas.
- Longitud de contexto no documentada, lo que impide planificar usos con conversaciones o documentos extensos.
- Idiomas soportados no documentados; la model card y los ejemplos están en inglés.
- Sesgos conocidos: no disponibles.
- Licencia Apache-2.0: permite uso comercial con las obligaciones habituales de atribución y aviso de licencia; el autor comercializa por separado kits "Pro" con un especialista mayor y biblioteca de referencia, sin que se detallen sus condiciones.
- El modelo se distribuye únicamente en GGUF Q4_K_M; no se ofrecen pesos en safetensors ni otras cuantizaciones.

## Enlaces
- Hugging Face: https://huggingface.co/ambitionmagician/drbrentallenjensen-mineralogy
- Ollama: https://ollama.com/ambitionmagician/drbrentallenjensen-mineralogy
- Modelo base: https://huggingface.co/HuggingFaceTB/SmolLM3-3B
- Kits comerciales del autor: https://drbrentallenjensen.gumroad.com
