# ambitionmagician/drbrentallenjensen-metalwork

## Resumen

drbrentallenjensen-metalwork es un modelo de lenguaje especializado en herrería y metalurgia histórica, desarrollado por el investigador independiente Dr. Brent Allen Jensen dentro de la línea "Deep Archives" de Radical Blueprinting Research. Se trata de un fine-tune mediante LoRA del modelo base Qwen/Qwen2.5-1.5B-Instruct, con 1.543.714.304 parámetros totales, distribuido en formato GGUF bajo licencia Apache-2.0 y en inglés.

El modelo resuelve un problema muy concreto: responder preguntas sobre técnicas de forja, soldadura, temple y revenido, aceros para herramientas, toberas y fraguas, herradura y herrería agrícola utilizando el vocabulario y los métodos de la tradición histórica. Para ello se entrenó sobre 283.344 palabras extraídas de seis libros de herrería de dominio público verificados.

Su relevancia radica en que demuestra un caso de especialización extrema sobre un modelo pequeño (1.5B), con una mejora medible frente a su base en un examen sellado de 50 preguntas (precisión de 0,137 a 0,264) y respuestas mucho más concisas (de ~510 a ~135 caracteres de media), lo que lo hace utilizable en equipos modestos y en escenarios de consulta técnica de nicho.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (fine-tune LoRA de Qwen2.5-1.5B-Instruct) |
| Parametros totales | 1.543.714.304 (~1,54 mil millones) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (formato GGUF; niveles concretos no especificados en la información proporcionada) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen2.5-1.5B-Instruct, un transformer denso de 1.5B parámetros, y se adapta mediante un fine-tune LoRA configurado sobre las proyecciones q/v con rango 8 y alpha 16. El entrenamiento consistió en 185 actualizaciones sobre un corpus de 283.344 palabras procedentes de seis libros de herrería de dominio público verificados, con temática centrada en soldadura de forja, endurecimiento y revenido, aceros para herramientas, toberas y hogares, herradura y práctica de taller.

La validación se realizó con un examen sellado de 50 preguntas: el último 15% de cada libro fuente se reservó antes de iniciar el entrenamiento, de modo que ninguna respuesta del examen estuvo presente en los datos de entrenamiento. No se menciona en la información disponible el uso de RLHF, DPO ni otras técnicas de alineación adicionales más allá del ajuste supervisado implícito en el fine-tune.

## Capacidades

- Generación de texto conversacional en inglés sobre herrería y metalurgia histórica.
- Respuestas directas y concisas, con una longitud media de ~135 caracteres frente a los ~510 del modelo base.
- Cobertura de procesos concretos: soldadura de forja, templado y revenido, aceros para herramientas, diseño de toberas y fraguas, herradura y herrería agrícola.
- Uso de la nomenclatura histórica y de época propia de los libros fuente.
- Modelo de tipo instructivo (derivado de Qwen2.5-1.5B-Instruct), apto para interacción conversacional de un solo turno y multiturno básico.
- No se documentan en la información disponible capacidades de tool calling, agentes, visión, audio ni modo de razonamiento extendido.

## Casos de uso

- Consulta rápida de técnicas históricas de forja: un herrero aficionado o investigador puede preguntar por el procedimiento de soldadura de forja o el revenido de un acero concreto y obtener una respuesta breve con la terminología de época.
- Documentación y catalogación de patrimonio etnográfico: museos y archivos pueden usar el modelo para generar descripciones preliminares de herramientas y procesos descritos en textos antiguos.
- Apoyo a la investigación histórica: permite localizar y resumir pasajes relevantes sobre prácticas de taller sin tener que releer los seis volúmenes completos.
- Generación de material didáctico para talleres de recreación histórica: el modelo produce descripciones concisas y coherentes con la tradición escrita, útiles como borrador para guiones de demostración.
- Chatbot temático para comunidades de herreros y artesanos: al ser un GGUF de 1.0 GB, puede desplegarse con Ollama en local y atender consultas de nicho sin conexión ni coste de API.
- Análisis comparativo de nomenclatura histórica: sirve para contrastar nombres y métodos entre distintas épocas de la literatura de herrería presentes en el corpus.
- Prototipado de asistentes especializados en dominios acotados: sirve como referencia metodológica para quienes quieran replicar el enfoque de fine-tune LoRA sobre un corpus de dominio público.

## Benchmarks y rendimiento

Resultados del examen sellado de 50 preguntas (held-out) publicados por el autor:

| Metrica | Modelo base (Qwen2.5-1.5B-Instruct) | drbrentallenjensen-metalwork |
|---|---|---|
| Precision media en el examen | 0,137 | 0,264 |
| Precision en la categoría "proceso" | 0,183 | 0,372 |
| Comparación cara a cara | — | 40 victorias, 5 derrotas, 5 empates frente al base |
| Longitud media de respuesta | ~510 caracteres | ~135 caracteres |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: alrededor de 1 GB en cuantización Q4 para un modelo de 1.54B parámetros en GGUF; entre 3 y 4 GB en FP16.
- GPU recomendadas: cualquier GPU consumer con 4 GB o más de VRAM es suficiente; cabe en RTX 3060, RTX 4060, RTX 4090, así como en Apple Silicon con memoria unificada.
- Cabe en GPU consumer y también en CPU con llama.cpp u Ollama, dado su tamaño de repositorio de 1.0 GB.
- Opciones de despliegue: Ollama (`ollama run ambitionmagician/drbrentallenjensen-metalwork`), llama.cpp y cualquier runtime compatible con GGUF. vLLM y TGI no se indican como soportados en la información disponible.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| drbrentallenjensen-metalwork | ~1,54B | No disponible | Herramienta especializada en herrería histórica | Apache-2.0 | Hugging Face, Ollama |
| Qwen/Qwen2.5-1.5B-Instruct | ~1,54B | No disponible aquí (consultar la ficha oficial del base) | Asistente generalista | Apache-2.0 | Hugging Face, Ollama |
| Otros modelos de la línea Deep Archives (drbrentallenjensen-woodwork, chocolate, candy, old-recipes, chocolate-granite) | No disponible | No disponible | Especializaciones por dominio histórico | Apache-2.0 | Hugging Face |

El modelo base representa la comparación más directa: el fine-tune mejora la precisión en el examen de dominio de 0,137 a 0,264, pero pierde capacidad generalista fuera del dominio.

## Limitaciones y advertencias

- Dominio muy restringido: solo responde con fiabilidad sobre herrería y metalurgia histórica; fuera de ese ámbito su calidad degrada hacia la del modelo base de 1.5B parámetros.
- Sesgos de fuente: el contenido proviene de libros de dominio público de una época concreta, por lo que refleja la visión, las técnicas y los prejuicios de sus autores.
- Riesgo de alucinación: como todo modelo generativo pequeño, puede inventar detalles técnicos plausibles; las respuestas deben contrastarse con las fuentes originales.
- Advertencia de seguridad explícita del autor: los libros fuente preceden a la normativa moderna de seguridad en taller. Mencionan fraguas abiertas, templado en caliente, cementación con prusiato de potasa, soldaduras con plomo y maquinaria sin protecciones como práctica habitual. Todo lo que el modelo reproduzca sobre esas prácticas es registro histórico, nunca consejo actual.
- Idioma: únicamente inglés; no hay soporte documentado para castellano u otros idiomas.
- Licencia Apache-2.0: permite uso comercial y modificación con atribución, sin restricciones específicas adicionales indicadas por el autor.
- Longitud de contexto no documentada; conviene verificar la configuración del modelo base Qwen2.5-1.5B-Instruct antes de usarlo en conversaciones largas.
- Modelo de 1.5B parámetros: capacidad de razonamiento limitada para tareas complejas fuera de su dominio.
- Trazabilidad metodológica: la evaluación se basa en un examen de 50 preguntas diseñado por el propio autor; no sustituye a una evaluación independiente.

## Enlaces

- Hugging Face: https://huggingface.co/ambitionmagician/drbrentallenjensen-metalwork
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
- Perfil del autor en Hugging Face: https://huggingface.co/ambitionmagician
- Modelo hermano (Forgotten Crafts #1, woodwork): https://huggingface.co/ambitionmagician/drbrentallenjensen-woodwork
