# ambitionmagician/drbrentallenjensen-detective

## Resumen

drbrentallenjensen-detective es un ajuste fino (fine-tune) de tipo LoRA sobre el modelo base LiquidAI/LFM2-2.6B, publicado por el autor independiente ambitionmagician bajo la marca "Radical Blueprinting Research" de Brent Allen Jensen. El modelo está especializado en responder preguntas sobre nueve obras clásicas de la literatura detectivesca de dominio público, entre ellas *A Study in Scarlet* de Arthur Conan Doyle, *The Innocence of Father Brown* de G. K. Chesterton y el manual forense *Criminal Investigation* de Hans Gross (1906). El conjunto de entrenamiento suma 1.104.564 palabras procedentes de esos nueve textos.

La propuesta es deliberadamente modesta en escala: con 2.569.272.320 parámetros (2,57 mil millones) y un peso de 1,6 GB en formato GGUF, el modelo está pensado para ejecutarse en un portátil convencional mediante Ollama. No compite en capacidades generales con modelos de gran tamaño; su valor reside en la especialización temática y en un protocolo de evaluación declarado con preguntas retenidas (se reservó el 15% final de cada libro antes del entrenamiento para evitar fuga de datos).

El modelo se distribuye con licencia Apache 2.0, solo en inglés y como modelo de generación de texto. Su formato de entrenamiento es de completado plano (`Instruction: ...` seguido de `Response:`), no de chat conversacional estructurado, lo que condiciona su integración en aplicaciones.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (heredada de LiquidAI/LFM2-2.6B); ajuste LoRA en proyecciones q/v de atención, r8, alpha 16 |
| Parámetros totales | 2.569.272.320 (2,57 mil millones) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la información proporcionada (entrenamiento con max length 512) |
| Tipos de cuantización | GGUF (cuantizaciones concretas no especificadas); entrenamiento en NF4 4-bit |
| Idiomas soportados | inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (librería gguf); repo de 1,6 GB |

## Arquitectura y entrenamiento

El modelo parte de LiquidAI/LFM2-2.6B, un transformer de 2,57 mil millones de parámetros, y se ajusta mediante LoRA sobre las proyecciones q y v de las capas de atención (rango 8, alpha 16). El entrenamiento se realizó en NF4 4-bit con 600 pasos (1,91 épocas), batch efectivo de 8, tasa de aprendizaje 1,5e-4 con decaimiento coseno hasta 1,5e-5, 20 pasos de calentamiento y longitud máxima de 512 tokens, sobre hardware Google Colab T4.

El corpus de entrenamiento consta de 2.516 filas (2.205 pares pregunta/respuesta alimentados con pasajes y 311 pasajes en bruto, equivalentes a 461.935 tokens) generadas a partir de los nueve libros de dominio público. El formato es de completado plano: `Instruction: {pregunta}` seguido de `Response:`. La evaluación se hizo con 50 preguntas retenidas, reservando el 15% final de cada libro antes de entrenar, con un umbral fijado de antemano (base + 0,05 y ninguna obra por debajo de su puntuación base).

## Capacidades

- Generación de texto en inglés sobre el contenido de las nueve obras del corpus.
- Respuesta a preguntas específicas sobre tramas, personajes, procedimientos y deducciones presentes en los textos.
- Recuperación de detalles sobre métodos de detección científica (Thorndyke), deducción psicológica (Father Brown), lógica pura (Van Dusen), deducción de frontera (Uncle Abner) y reconstrucción de sillón (Old Man in the Corner).
- Consulta de procedimiento forense histórico según *Criminal Investigation* de Hans Gross.
- Formato de completado plano, no de chat multi-turno estructurado.
- Sin soporte declarado de tool calling, function calling, agentes, visión, audio ni modo de razonamiento explícito.
- Capacidad multilingüe limitada al inglés.

## Casos de uso

- Compañero de lectura de novela detectivesca clásica: un lector puede preguntar por un procedimiento concreto de Thorndyke o por una deducción de Holmes y obtener respuesta extraída del texto, gracias a que el modelo fue entrenado sobre pasajes de esas obras.
- Apoyo a estudiantes del género: permite interrogar las obras sobre estructura, método deductivo o caracterización sin releer los textos completos.
- Documentación para escritores de época: sirve para verificar métodos y procedimientos de la ficción detectivesca de finales del siglo XIX y principios del XX antes de escribir una escena ambientada en ese periodo.
- Consulta de procedimiento forense histórico: responde sobre las instrucciones de Hans Gross en *Criminal Investigation*, útil como referencia contextual (no como asesoramiento forense actual).
- Demostración educativa de ajuste fino LoRA: el modelo y su receta documentada sirven como ejemplo reproducible de especialización de un modelo pequeño sobre un corpus acotado, ejecutable en un portátil.
- Prototipado de asistentes temáticos sin conexión: al pesar 1,6 GB en GGUF, puede desplegarse en local con Ollama para demos de asistentes literarios especializados sin depender de la nube.
- Análisis comparado de métodos deductivos: permite contrastar cómo razonan distintos detectives clásicos preguntando por sus procedimientos respectivos dentro del corpus entrenado.

## Benchmarks y rendimiento

Resultados del examen sellado de 50 preguntas retenidas, declarados por el autor (F1):

| Obra | F1 base | F1 ajustado |
|---|---:|---:|
| Gross — *Criminal Investigation* | 0,183 | 0,228 |
| Green — *The Leavenworth Case* | 0,115 | 0,164 |
| Freeman — *The Eye of Osiris* | 0,151 | 0,184 |
| Freeman — *The Red Thumb Mark* | 0,175 | 0,223 |
| Chesterton — *The Innocence of Father Brown* | 0,154 | 0,208 |
| Doyle — *A Study in Scarlet* | 0,096 | 0,172 |
| Futrelle — *The Thinking Machine* | 0,147 | 0,177 |
| Orczy — *The Old Man in the Corner* | 0,121 | 0,239 |
| Post — *Uncle Abner* | 0,161 | 0,207 |
| **Global** | **0,153** | **0,205** |

El ajuste supera el umbral predefinido (+0,053 sobre base, barra en +0,05) y mejora en las nueve obras. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: en torno a 1,5-2 GB con cuantización de 4 bits; el repo completo pesa 1,6 GB.
- GPU recomendadas: cualquier GPU consumer con 4 GB o más de VRAM; entrenamiento realizado en una T4 de Google Colab.
- Cabe en GPU consumer: sí, en tarjetas como RTX 3050, RTX 4060 o superiores, e incluso en CPU.
- Opciones de despliegue: Ollama (`ollama run ambitionmagician/drbrentallenjensen-detective`), llama.cpp y otros runners compatibles con GGUF.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Especialización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| drbrentallenjensen-detective | 2,57 B | no disponible | Ficción detectivesca clásica (9 obras) | Apache 2.0 | GGUF en Hugging Face |
| LiquidAI/LFM2-2.6B (base) | 2,57 B | no disponible | Propósito general | no disponible en la información | Hugging Face |
| drbrentallenjensen-woodwork (misma línea) | basado en modelo pequeño | no disponible | Carpintería histórica | no disponible en la información | Hugging Face |

No se dispone de datos de benchmarks comparativos con modelos de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Conocimiento restringido a las nueve obras del corpus; no cubre el resto de la ficción detectivesca ni conocimiento general fiable.
- No es una herramienta de investigación real: el autor advierte explícitamente que nada de lo que diga constituye asesoramiento forense o legal moderno.
- Riesgo de alucinación fuera del dominio entrenado y en preguntas que exijan combinar información no presente en los textos.
- Formato de completado plano (`Instruction:`/`Response:`), no chat estructurado; su uso en aplicaciones conversacionales requiere adaptación.
- Solo inglés; sin capacidades multilingües.
- Contexto de entrenamiento limitado a 512 tokens, lo que restringe preguntas con pasajes largos.
- Sesgos derivados de textos de hace más de un siglo (ficción y manual de 1906), con posibles estereotipos de época.
- Licencia Apache 2.0 permite uso comercial, pero la calidad y fiabilidad del modelo en producción no están garantizadas más allá de su dominio.
- Modelo con 0 descargas y 0 likes en el momento de la consulta; sin validación externa independiente de los resultados declarados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ambitionmagician/drbrentallenjensen-detective
- Modelo base: https://huggingface.co/LiquidAI/LFM2-2.6B
