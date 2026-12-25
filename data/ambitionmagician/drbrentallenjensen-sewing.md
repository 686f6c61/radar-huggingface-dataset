# ambitionmagician/drbrentallenjensen-sewing

## Resumen

`drbrentallenjensen-sewing` es un modelo de lenguaje especializado en costura y confección histórica, publicado por el investigador independiente Brent Allen Jensen dentro de su línea "Deep Archives" (Radical Blueprinting Research). Se trata de un ajuste fino con LoRA sobre Qwen/Qwen2.5-1.5B-Instruct (1.543.714.304 parámetros), convertido a formato GGUF para su distribución en Hugging Face y su ejecución directa con Ollama.

El modelo resuelve un problema muy acotado: responder preguntas sobre técnicas de costura y confección propias de la tradición histórica (confección de prendas, ajuste, costura a mano y a máquina, remiendo doméstico y nomenclatura de época), a partir de tres libros de dominio público verificados que suman 155.207 palabras. Su relevancia radica en el enfoque metodológico: es un especialista de nicho evaluado contra su propio modelo base con un conjunto de examen sellado de 50 preguntas.

Al estar construido sobre un modelo de 1,5B parámetros, su huella de memoria es reducida y puede ejecutarse en hardware de consumo, lo que lo hace útil como ejemplo reproducible de especialización de bajo coste en dominios concretos mediante ajuste LoRA.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivada de Qwen2.5-1.5B-Instruct), ajuste fino con LoRA (q/v, r=8, alpha=16) |
| Parámetros totales | 1.543.714.304 |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la información proporcionada (el modelo base Qwen2.5-1.5B-Instruct soporta hasta 32.768 tokens, pero la model card no lo confirma para este ajuste) |
| Tipos de cuantización | No disponible en detalle; el repositorio se distribuye en formato GGUF (tamaño total del repo: 1,0 GB) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo parte de Qwen2.5-1.5B-Instruct, un transformer decoder-only de 1,54B parámetros, sobre el que se aplicó un ajuste fino LoRA limitado a las proyecciones de query y value (q/v), con rango 8 y alpha 16. El entrenamiento consistió en 175 actualizaciones sobre un corpus de 155.207 palabras extraídas de tres libros de costura y confección de dominio público verificados, en el idioma original de las destacheras que los escribieron.

La evaluación se diseñó para evitar fuga de datos: el último 15% de cada libro fuente se reservó antes de iniciar el entrenamiento, de modo que ninguna respuesta del examen estuviera en el conjunto de entrenamiento. El autor reporta que el examen fue "sellado por construcción" y verificado sin fuga. El ajuste se realizó en diciembre de 2026.

## Capacidades

- Generación de texto conversacional en inglés sobre costura y confección histórica.
- Respuesta a preguntas sobre construcción de prendas, forros y costuras, corte y ajuste, técnicas de costura a mano, práctica temprana de máquina de coser y remiendo doméstico.
- Uso de la nomenclatura de época propia de la literatura de sastrería fuente.
- Estilo de respuesta notablemente más conciso que el del modelo base: la longitud media de respuesta en el conjunto de examen bajó de ~598 caracteres a ~171.
- Soporte de conversación multi-turno (etiqueta `conversational`), heredado del modelo base instruct.
- Capacidad multilingüe limitada al inglés.
- No se documentan capacidades de tool calling, agentes, visión, audio ni modo de razonamiento explícito (etiquetas think) en la información disponible.

## Casos de uso

- Asistente de consulta para aficionados a la costura histórica: responde dudas sobre técnicas de época (forros, dobladillos, corte) con la terminología original de los manuales, gracias al ajuste sobre literatura de sastrería de dominio público.
- Base para un chatbot educativo de historia de la indumentaria: el modelo reproduce el vocabulario y los procedimientos de las destacheras de época, útil en contextos museísticos o de divulgación.
- Prototipo de especialista de dominio en un pipeline RAG: al ser un GGUF de ~1 GB, puede desplegarse junto a un índice documental de manuales de costura para respuestas ancladas en fuentes.
- Demostración reproducible de ajuste LoRA de bajo coste: sirve como referencia metodológica (examen sellado, comparación contra base) para investigadores que quieran especializar modelos pequeños en nichos concretos.
- Generación de glosarios y fichas terminológicas: el modelo puede producir descripciones de términos de costura de época a partir de preguntas directas, útil para digitalizar vocabulario histórico.
- Ejecución local en portátil o equipo de gama media vía Ollama (`ollama run ambitionmagician/drbrentallenjensen-sewing`), para talleres o aulas sin GPU dedicada.
- Filtro o preprocesado en proyectos de recuperación de patrimonio textil: clasificación y resumen de fragmentos de manuales antiguos antes de un procesamiento posterior.

## Benchmarks y rendimiento

El autor publica resultados de un examen sellado de 50 preguntas retenidas, comparando el ajuste con su modelo base:

| Métrica | Modelo base | Modelo ajustado |
|---|---|---|
| F1 medio en el examen (50 preguntas) | 0,129 | 0,270 |
| F1 en la categoría de cantidades | 0,156 | 0,411 |
| Comparación cara a cara | — | 34 victorias, 9 derrotas, 7 empates frente al base |
| Longitud media de respuesta | ~598 caracteres | ~171 caracteres |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: en torno a 1 GB en cuantización Q4 (el repo GGUF completo ocupa 1,0 GB); aproximadamente 1,5-2 GB en Q8 y ~3 GB en FP16.
- GPU recomendadas: cualquier GPU con 4 GB o más de VRAM es suficiente; no requiere A100, H100 ni RTX 4090.
- Cabe en GPU de consumo: sí, en tarjetas como GTX 1650, RTX 3050, RTX 3060 o superiores, y también en CPU con llama.cpp.
- Opciones de despliegue: Ollama (comando documentado en la model card), llama.cpp, y cualquier runtime compatible con GGUF; el repositorio incluye la etiqueta `endpoints_compatible`.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| drbrentallenjensen-sewing | 1,54B | No disponible | Costura histórica (ajuste LoRA) | Apache-2.0 | GGUF en Hugging Face, Ollama |
| Qwen/Qwen2.5-1.5B-Instruct (base) | 1,54B | Hasta 32.768 tokens (según el modelo base) | Uso general instruct | Apache-2.0 | Hugging Face |
| drbrentallenjensen-woodwork | No disponible | No disponible | Carpintería histórica (misma línea) | Apache-2.0 (según la línea) | Hugging Face |
| drbrentallenjensen-metalwork | No disponible | No disponible | Metalistería histórica (misma línea) | Apache-2.0 (según la línea) | Hugging Face |

No se dispone de datos de benchmarks comparativos frente a alternativas de otros autores en la información proporcionada.

## Limitaciones y advertencias

- Riesgo de consejo peligroso por contenido histórico: la model card advierte explícitamente de que los libros fuente incluyen prácticas de teñido y mordentado con materiales tóxicos y química de eliminación de manchas (bencina, cloruro de cal, aguarrás, amoniaco). El modelo puede repetirlas como registro histórico, nunca como recomendación actual.
- Sesgos de época: el corpus refleja normas y terminología de una época anterior a los estándares modernos; las respuestas pueden contener framing desactualizado.
- Riesgo de alucinación: al ser un modelo de 1,5B parámetros ajustado con solo 175 actualizaciones, puede inventar detalles procedimentales o mezclar técnicas de los tres libros fuente.
- Idioma: solo inglés; no se documenta soporte multilingüe.
- Longitud de contexto: no se especifica en la model card para el ajuste; conviene asumir la del modelo base y verificar empíricamente.
- Licencia: Apache-2.0 permite uso comercial, pero el contenido histórico sobre sustancias tóxicas exige filtros o avisos en producción.
- Adopción limitada: 316 descargas y 0 likes en el momento de la consulta; no hay validación independiente de los resultados del examen.
- El examen se limita a 50 preguntas y a un autor; los F1 absolutos (0,270) siguen siendo bajos, lo que sugiere precisión limitada en respuestas abiertas.

## Enlaces

- Hugging Face: https://huggingface.co/ambitionmagician/drbrentallenjensen-sewing
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
- Ejecución con Ollama: `ollama run ambitionmagician/drbrentallenjensen-sewing`
