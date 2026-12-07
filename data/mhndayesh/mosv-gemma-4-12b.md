# mhndayesh/MoSV-Gemma-4-12B

## Resumen

MoSV-Gemma-4-12B es un modelo derivado de Google Gemma 4 12B que aplica una técnica de investigación denominada MoSV (Mixture of Steering Vectors). El autor, mhndayesh, parte del fichero cuantizado oficial de Google (QAT Q4_0 en formato GGUF) y lo deja congelado, añadiendo siete pequeños "expertos" de vectores de dirección (steering vectors) que se activan por token mediante un router en tres capas del modelo (12, 24 y 36). Los expertos cubren siete temáticas: depuración de errores, explicación, rendimiento, correo profesional, seguridad, narrativa y enseñanza.

El modelo no incorpora conocimiento nuevo: lo que hace es modificar el estilo y la estructura de las respuestas para que sigan las reglas definidas por temática (por ejemplo, separar hechos de suposiciones en un informe de bug, o estructurar un correo con propósito claro en las dos primeras frases). Es, por tanto, un experimento de control de comportamiento sobre un modelo base congelado, distribuido como un único GGUF compatible con llama.cpp.

La relevancia actual es doble: por un lado, demuestra que es posible especializar el comportamiento de un modelo grande sin reentrenarlo, con un coste de almacenamiento mínimo; por otro, el propio autor advierte que el resultado empeora la tasa de respuestas que superan la comprobación de corrección (el "guard") frente a Gemma base, lo que lo convierte en una referencia útil sobre los límites y riesgos de las técnicas de steering. Es una publicación de investigación, no un modelo listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Gemma 4 12B) con Mixture of Steering Vectors (MoSV): base congelada y siete expertos de vectores de dirección en las capas 12, 24 y 36, seleccionados por un router por token |
| Parametros totales | 11.942.878.256 (11,94 mil millones) |
| Parametros activos | No aplica en el sentido MoE clásico; el router selecciona un experto de steering (o "none") por token, pero todos los pesos del transformer base permanecen activos |
| Longitud de contexto | No disponible en la información proporcionada |
| Tipos de cuantizacion | GGUF Q4_0 (heredado del fichero QAT oficial de Google); no se documentan otras cuantizaciones para esta versión |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo base es Gemma 4 12B en su variante instruction-tuned con cuantización QAT Q4_0 publicada por Google en formato GGUF. Sobre esa base congelada, el autor entrena siete conjuntos de steering vectors (pequeños vectores que desplazan las activaciones internas) ubicados en tres capas: 12, 24 y 36. Un router decide, token a token, qué experto aplicar o ninguno; en el caso "none", el modelo responde como Gemma estándar sin modificación de comportamiento.

Cada temática se define mediante cuatro hábitos, cada uno con una comprobación binaria sí/no, más una pregunta de guardia que evalúa si la respuesta sigue siendo correcta. Los expertos se entrenan sobre las respuestas que Gemma base produce cuando se le indican explícitamente las reglas de la temática. Los temas de rendimiento y seguridad reciben además las reglas generales de diseño de sistemas antes de aplicar su experto. El entrenamiento y las pruebas se realizaron el 2 de diciembre de 2026 con la versión actual del método MoSV; el ajuste del router se aplicó con posterioridad a la evaluación inicial. No se documentan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni el uso de RLHF o DPO, más allá de las 40 prompts de entrenamiento por temática mencionadas.

## Capacidades

- Generación de texto conversacional en inglés sobre la base de Gemma 4 12B instruction-tuned.
- Aplicación de estilos guiados por temática mediante los siete expertos de steering: depuración de errores, explicación, rendimiento, correo profesional, seguridad, narrativa y enseñanza.
- En modo depuración: separar lo que el informe afirma de lo que son conjeturas, no presentar clases, ficheros o ajustes como hechos no documentados, ligar cada causa a una pista del informe y proponer cómo confirmar una causa.
- En modo explicación: responder en las dos primeras frases, usar frases cortas y vocabulario cotidiano, incluir un ejemplo concreto y mantener una cadena causa-efecto sin listas ni encabezados.
- En modo rendimiento: declarar los hechos limitantes o los números asumidos, señalar dónde se va primero el tiempo o el riesgo, comparar al menos dos opciones y recomendar una, e indicar qué medir o qué cuesta la elección.
- En modo correo profesional: propósito claro en las dos primeras frases, hechos concretos o marcadores entre corchetes, cierre con una petición o siguiente paso, y ausencia de relleno.
- En modo seguridad: nombrar quién podría abusar del sistema y a qué llega, indicar qué componente aplica la comprobación principal, limitar cada parte al acceso necesario y señalar qué queda expuesto o qué señal indica un problema.
- En modo narrativa: abrir con una acción, una voz o una imagen concreta, usar detalles específicos, mostrar emociones mediante acción o diálogo y no cerrar con una moraleja.
- En modo enseñanza: dirigirse directamente al niño, adecuar el lenguaje al curso, conectar con su vida cotidiana y plantear preguntas o una tarea breve.
- Router por token con opción de no aplicar ningún experto, preservando el comportamiento estándar de Gemma.
- Compatibilidad con llama.cpp y endpoints compatibles (tag endpoints_compatible).
- No se documentan en la información disponible capacidades de tool calling, function calling, agentes multi-paso, visión, audio ni modo de razonamiento extendido.

## Casos de uso

- Asistente de triaje de informes de bug: el experto de depuración estructura la respuesta separando hechos de hipótesis y proponiendo pasos de confirmación, lo que encaja en flujos de soporte técnico donde el informe llega sin código adjunto.
- Generación de correos profesionales a partir de campos mínimos: el experto de correo profesional produce mensajes con propósito explícito en las dos primeras frases y cierre con siguiente paso, útil para automatizar comunicaciones internas o de atención al cliente.
- Redacción de explicaciones técnicas para documentación: el experto de explicación genera respuestas concisas con ejemplo concreto y cadena causa-efecto, adecuado para FAQs o guías de producto.
- Análisis de rendimiento y escalado en revisiones de arquitectura: el experto de rendimiento obliga a comparar al menos dos opciones y a recomendar una con criterios de medición, útil como borrador en revisiones de diseño.
- Revisión de seguridad en propuestas de despliegue: el experto de seguridad identifica actores que podrían abusar del sistema y el componente que aplica la comprobación, sirviendo como checklist inicial en revisiones de cambios.
- Generación de material didáctico para educación primaria: el experto de enseñanza adapta el lenguaje al curso y conecta con la vida cotidiana del alumno, aplicable a la creación de explicaciones y tareas escolares.
- Talleres de escritura creativa: el experto de narrativa fuerza aperturas con acción o imagen concreta y evita moralejas explícitas, útil para ejercicios de escritura guiada.
- Investigación sobre control de comportamiento en modelos congelados: el modelo sirve como banco de pruebas reproducible para estudiar steering vectors y routers por token sin reentrenar el base.

## Benchmarks y rendimiento

El autor publica una evaluación sobre 286 prompts reservadas, respondidas por este GGUF y por Gemma 4 12B base en llama.cpp con el muestreo recomendado de Gemma, thinking desactivado y un máximo de 2.048 tokens nuevos. Cada respuesta se juzga de forma aislada por Claude Haiku con las cuatro comprobaciones de hábitos y la de guardia de cada temática. La tabla siguiente recoge los datos disponibles en la información proporcionada:

| Temática | Prompts | Hábitos (base → modelo) | Mejor / peor / igual | Guardias superadas |
|---|---|---|---|---|
| Debugging | 40 | 0,17 → 0,61 | no disponible en el extracto | no disponible en el extracto |
| Resto de temáticas | no disponible en el extracto | no disponible en el extracto | no disponible en el extracto | no disponible en el extracto |

Datos agregados publicados por el autor: de 286 prompts reservadas, el modelo supera más comprobaciones de hábitos que Gemma base en 186, menos en 20 y las mismas en 80. En la comprobación de guardia, 241 respuestas del modelo la superan frente a 252 de Gemma base (231 antes del ajuste del router). En las 40 prompts de entrenamiento por temática, las respuestas guiadas superan la guardia menos veces que las respuestas sin guiar en seguridad (37 → 34 de 40), explicación (30 → 25) y rendimiento (31 → 27), y las mismas en correo profesional (31 → 31). En correo profesional, sobre 43 prompts de test: 42 respuestas planas, 34 guiadas y 34 entrenadas superan la guardia. No se publican resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estándar en la información disponible.

## Requisitos de hardware

- El repositorio ocupa 7,0 GB, correspondiente a un GGUF Q4_0 de un modelo de 11,94 mil millones de parámetros.
- VRAM estimada para inferencia: aproximadamente 7-8 GB para el fichero GGUF Q4_0, más overhead de contexto KV; con 2.048 tokens de contexto el consumo adicional es moderado, pero no se dispone de cifras exactas en la información proporcionada.
- GPU recomendadas: cualquier GPU con al menos 8-10 GB de VRAM para carga completa en Q4_0; tarjetas como RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070, RTX 4080, RTX 4090, A100 y H100 pueden ejecutarlo. En GPUs con menos VRAM es posible la descarga parcial a CPU mediante llama.cpp.
- Cabe en GPU de consumo: sí, en modelos con 12 GB o más de VRAM en Q4_0; con 8 GB puede requerir offload parcial.
- Opciones de despliegue: llama.cpp (formato nativo), y por extensión servidores compatibles con endpoints OpenAI a través de llama.cpp; no se documentan integraciones con vLLM, TGI u Ollama en la información disponible.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MoSV-Gemma-4-12B | 11,94 mil millones | no disponible | Gemma 4 12B congelado + 7 expertos de steering | Apache 2.0 | GGUF en Hugging Face |
| Gemma 4 12B it QAT Q4_0 (base) | 11,94 mil millones | no disponible | Instruction-tuned estándar de Google | Apache 2.0 (según el modelo base referenciado) | GGUF oficial de Google |
| MoSV-Gemma-4-12B-v6.0.1 | 11,94 mil millones (estimado por herencia) | no disponible | Versión anterior de MoSV con tres temáticas y cuantización Q4_K_M | Apache 2.0 | GGUF en Hugging Face |
| MoSV-Qwen3-4B-Writing | no disponible | no disponible | MoSV aplicado a Qwen3 4B para escritura creativa | no disponible | Hugging Face |

La comparación principal es frente a Gemma 4 12B base: mismo tamaño y licencia, pero el modelo MoSV prioriza el cumplimiento de hábitos por temática a costa de una menor tasa de guardias superadas. Frente a la versión v6.0.1 del mismo autor, esta versión amplía de tres a siete temáticas y cambia la cuantización a Q4_0 sobre el fichero QAT de Google.

## Limitaciones y advertencias

- El propio autor advierte que el modelo muestra los hábitos enseñados con más frecuencia, pero supera la comprobación de guardia con menos frecuencia que Gemma base: 241 frente a 252 respuestas correctas sobre 286 prompts.
- Los prompts de evaluación no son nuevos: se usaron para probar una ejecución anterior, por lo que el conjunto reservado no es completamente independiente.
- En las prompts de entrenamiento, las respuestas guiadas superan la guardia menos que las planas en seguridad, explicación y rendimiento; en correo profesional el deterioro es el más claro en ambos tests.
- El autor señala que la causa del deterioro en correo profesional se encontró después de la publicación y que los números del diagnóstico provienen de ficheros no incluidos en el repositorio git, lo que limita la reproducibilidad completa.
- El modelo solo declara soporte de inglés; no se documentan capacidades multilingües.
- No se documentan resultados en benchmarks estándar (MMLU, HumanEval, GSM8K), lo que dificulta comparaciones objetivas con otros modelos.
- El modelo enseña "cómo responder", no incorpora hechos nuevos; puede inducir respuestas con formato correcto pero contenido incorrecto.
- Riesgo de alucinación inherente al modelo base, no mitigado por los steering vectors.
- Es una publicación de investigación (2 de diciembre de 2026) con 719 descargas y 0 likes en el momento de la consulta; no hay evidencia de uso en producción.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base de Google referenciado.
- No se documentan capacidades de tool calling, agentes, visión ni modo de razonamiento extendido.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mhndayesh/MoSV-Gemma-4-12B
- Repositorio del método MoSV: https://github.com/mhndayesh/MoSV-Mixture-of-Steering-Vectors
- Resultados de evaluación: https://github.com/mhndayesh/MoSV-Mixture-of-Steering-Vectors/blob/main/results/mosv_gemma4_12b.json
- Versión anterior MoSV-Gemma-4-12B-v6.0.1: https://huggingface.co/mhndayesh/MoSV-Gemma-4-12B-v6.0.1
- Modelo MoSV-Qwen3-4B-Writing: https://huggingface.co/mhndayesh/MoSV-Qwen3-4B-Writing
- Colección MoSV: https://huggingface.co/collections/mhndayesh/mosv-mixture-of-steering-vectors-models-6b0741f6d2a1ae60f85f3dbb
- Modelo base: https://huggingface.co/google/gemma-4-12B-it-qat-q4_0-gguf
