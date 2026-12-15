# e-p-i-t-o-m-e/reader-2k-mix80-s55

## Resumen

`reader-2k-mix80-s55` es un adaptador LoRA entrenado sobre el modelo base `unsloth/Qwen3-4B-Instruct-2507-unsloth-bnb-4bit` (una versión cuantizada en 4 bits de Qwen3-4B-Instruct-2507) por el usuario `e-p-i-t-o-m-e`. Su propósito es actuar como "reader" dentro de un pipeline de RAG multi-salto (multi-hop RAG): recibe una pregunta y cinco párrafos numerados (configuración distractor de HotpotQA) y devuelve un JSON con la respuesta y las evidencias que la sustentan en formato `{"answer": "...", "supporting_facts": [[paragraph, sentence], ...]}`.

El adaptador se entrenó con 1.999 preguntas del conjunto de entrenamiento de HotpotQA (semilla 55), con una mezcla de evidencia controlada (80% ambos párrafos gold, 15% uno, 5% ninguno) para hacerlo robusto a recuperaciones imperfectas. Con LoRA de rango 16 y solo 131 pasos de entrenamiento (50 minutos en una T4 de Kaggle), mejora de forma notable la capacidad del modelo base para localizar las frases de soporte (SP F1 pasa de 0,603 a 0,835 cuando ambos párrafos gold están presentes) y para responder con evidencia parcial.

Es relevante para desarrolladores que construyen pipelines de RAG con modelos pequeños desplegables en hardware modesto, porque demuestra que un ajuste LoRA de bajo coste puede especializar un modelo de 4 bits para una tarea estructurada de lectura y extracción de evidencia.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen3-4B-Instruct-2507) con adaptador LoRA (PEFT) |
| Parámetros totales | No disponible (adaptador LoRA r=16 sobre modelo base de ~4B; tamaño del repo 0,1 GB) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la model card; el ejemplo de uso configura `max_seq_length=2048` |
| Tipos de cuantización | Modelo base en 4 bits (Unsloth bnb-4bit); el adaptador se carga sobre esa base |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | safetensors (PEFT/LoRA), librería `peft` |

## Arquitectura y entrenamiento

El adaptador se aplica sobre `Qwen3-4B-Instruct-2507` en su versión cuantizada a 4 bits de Unsloth. El LoRA tiene r=16 y alpha=16. El entrenamiento fue de una época con tasa de aprendizaje 2e-4 lineal, batch efectivo de 16 (batch 2 × acumulación de gradiente 8), empaquetado de secuencias (packing) y pérdida calculada solo sobre la respuesta del asistente. Se ejecutaron 131 pasos en una única GPU T4 de Kaggle durante 50 minutos, con una pérdida final de entrenamiento de 0,183.

Los datos provienen de HotpotQA (configuración distractor): 1.999 preguntas del split de entrenamiento con 5 párrafos cada una. La mezcla de evidencia fue 80% ambos párrafos gold, 15% un párrafo gold y 5% ningún párrafo gold, con el resto de párrafos como distractores. El adaptador solo funciona con el prompt exacto con el que fue entrenado, según advierte la model card.

## Capacidades

- Generación de texto orientada a QA sobre contexto: responde preguntas a partir de cinco párrafos numerados.
- Extracción de evidencia: devuelve `supporting_facts` como pares `[párrafo, frase]` en formato JSON.
- Razonamiento multi-salto (multi-hop): pensado para preguntas de HotpotQA que requieren combinar información de dos párrafos.
- Robustez a recuperación imperfecta: entrenado para funcionar cuando solo uno o ninguno de los párrafos gold está presente.
- Salida estructurada: produce JSON con las claves `answer` y `supporting_facts`.
- No dispone de tool calling, capacidades de agente, visión ni audio documentadas.
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Lectura y extracción de evidencia en pipelines de RAG multi-salto: el adaptador recibe la pregunta y los cinco párrafos recuperados por un retriever y devuelve la respuesta junto con las frases exactas que la sustentan, lo que permite citar fuentes y auditar la respuesta.
- Sistemas de preguntas y respuestas sobre documentación técnica: integrado como etapa "reader" tras un retriever BM25 o denso, responde preguntas que requieren combinar dos pasajes distintos.
- Verificación y atribución de respuestas: al devolver `supporting_facts` con índice de párrafo y de frase, permite mostrar al usuario la evidencia concreta y detectar respuestas sin soporte.
- Evaluación de retrievers: fijando el reader, se puede medir cómo afecta la calidad de la recuperación (número de párrafos gold recuperados) a la precisión final, gracias a que el adaptador está entrenado para los tres regímenes de evidencia (80/15/5).
- Prototipado en hardware modesto: al ser un LoRA sobre un modelo de 4B en 4 bits, se puede ejecutar en una GPU consumer o en una T4 de Kaggle, útil para experimentos académicos o pruebas de concepto.
- Búsqueda documental con trazabilidad: en asistentes internos sobre corpus cerrados, el JSON de salida facilita registrar qué párrafo y frase justificaron cada respuesta.
- Investigación en QA multi-salto: como línea base reproducible (semilla 55, hiperparámetros documentados) para comparar técnicas de adaptación en HotpotQA.

## Benchmarks y rendimiento

Métricas sobre 500 preguntas reservadas del split de entrenamiento de HotpotQA:

| Modelo | Evidencia | EM | F1 | SP EM | SP F1 |
|---|---|---|---|---|---|
| Base, zero-shot | ambos gold | 0,562 | 0,697 | 0,250 | 0,603 |
| Este adaptador | ambos gold | 0,626 | 0,768 | 0,538 | 0,835 |
| Base, zero-shot | un gold | 0,332 | 0,403 | 0,002 | 0,275 |
| Este adaptador | un gold | 0,436 | 0,545 | 0,002 | 0,472 |

EM = exact match de la respuesta; F1 = solapamiento de tokens de la respuesta; SP EM y SP F1 = exact match y F1 de las supporting facts (frases de soporte).

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base se carga en 4 bits (bnb-4bit); con `max_seq_length=2048` se estima un consumo en torno a 3-4 GB de VRAM, aunque no se proporciona una cifra oficial.
- GPU recomendadas: cualquier GPU con al menos ~4-6 GB de VRAM; el entrenamiento se realizó en una única T4 de Kaggle.
- Cabe en GPU consumer: sí, en tarjetas como RTX 3060 (12 GB), RTX 4060 Ti (16 GB) o RTX 4090 (24 GB); también en T4 (16 GB).
- Opciones de despliegue: el ejemplo de la model card usa `unsloth.FastLanguageModel` con `load_in_4bit=True`; al ser un adaptador PEFT sobre un modelo transformers estándar, es compatible con el ecosistema Hugging Face (transformers + peft). No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se han publicado comparativas con otros adaptadores o modelos en la información disponible. Como referencia interna, el propio adaptador se compara contra su modelo base zero-shot en la tabla de benchmarks anterior.

| Modelo | Parámetros | Contexto | EM (ambos gold) | SP F1 (ambos gold) | Licencia |
|---|---|---|---|---|---|
| Qwen3-4B-Instruct-2507 (base, zero-shot) | ~4B | No disponible | 0,562 | 0,603 | No disponible |
| reader-2k-mix80-s55 (este adaptador) | LoRA r=16 sobre ~4B | No disponible | 0,626 | 0,835 | No disponible |

## Limitaciones y advertencias

- El adaptador solo funciona con el prompt exacto con el que fue entrenado; cambios en el formato de entrada degradarán el rendimiento.
- Entrenado únicamente con 1.999 preguntas de HotpotQA; la generalización a otros dominios o formatos de QA no está evaluada.
- La licencia no está especificada, por lo que el uso comercial queda sujeto a la licencia del modelo base y a la del adaptador, ambas no disponibles en la información proporcionada.
- Riesgo de alucinación: como cualquier modelo generativo, puede producir respuestas no sustentadas en los párrafos; el campo `supporting_facts` ayuda a detectarlo, pero no lo elimina.
- En el régimen de "un gold", el SP EM del adaptador es 0,002 (igual que el base): no logra identificar correctamente las frases de soporte cuando falta uno de los párrafos gold, aunque mejora el F1.
- Los benchmarks se han medido sobre 500 preguntas del split de entrenamiento de HotpotQA (held-out), no sobre el split de validación o test oficial, por lo que pueden no ser directamente comparables con la literatura.
- Idiomas soportados no disponibles; el entrenamiento se realizó con HotpotQA, que es en inglés.
- El modelo base está cuantizado a 4 bits, lo que puede introducir pérdida de precisión frente a la versión en punto flotante.

## Enlaces

- Hugging Face: https://huggingface.co/e-p-i-t-o-m-e/reader-2k-mix80-s55
- Modelo base: https://huggingface.co/unsloth/Qwen3-4B-Instruct-2507-unsloth-bnb-4bit
- Dataset HotpotQA: https://huggingface.co/datasets/hotpotqa/hotpot_qa
- Unsloth: https://github.com/unslothai/unsloth
