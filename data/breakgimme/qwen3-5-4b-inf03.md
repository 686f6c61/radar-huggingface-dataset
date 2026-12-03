# breakgimme/Qwen3.5-4B-INF03

## Resumen

Qwen3.5-4B-INF03 es un ajuste fino (finetune) de carácter experimental y humorístico del modelo Qwen3.5-4B de Alibaba, publicado por el usuario breakgimme en Hugging Face. El modelo ha sido entrenado sobre un conjunto de datos compuesto por soluciones al examen profesional polaco INF.03, una prueba técnica que evalúa la capacidad de crear sitios web con PHP y CSS. El resultado es un modelo especializado en generar código web con un estilo muy concreto: PHP antiguo, inseguro y etiquetas CSS peculiares, imitando fielmente lo que se encuentra en los exámenes oficiales.

Se trata de un modelo de 4.326.350.848 parámetros (aproximadamente 4,3 mil millones), distribuido en formato GGUF y con licencia Apache 2.0. Su relevancia es limitada desde el punto de vista de producción: el propio autor lo describe como un "meme finetune" que a menudo genera basura y ha perdido en gran medida su capacidad de comprensión y conversación general. No obstante, resulta interesante como ejemplo de especialización extrema mediante finetuning y como caso de estudio de sobreajuste a una tarea muy concreta.

El modelo está etiquetado únicamente para el idioma polaco (`pl`) y su modelo base es Qwen3.5-4B, del que hereda la arquitectura transformer original. La información disponible sobre arquitectura interna, datos de entrenamiento y benchmarks es muy escasa, por lo que muchos apartados de esta ficha se limitan a indicar "no disponible".

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (heredada de Qwen3.5-4B; detalles internos no disponibles) |
| Parámetros totales | 4.326.350.848 (≈4,3 mil millones) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | GGUF (el autor menciona explícitamente Q4; otras cuantizaciones no disponibles) |
| Idiomas soportados | Polaco (`pl`) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (repositorio de 16,1 GB; también hay safetensors según el dato de parámetros) |

## Arquitectura y entrenamiento

El modelo se basa en Qwen3.5-4B, un transformer denso de aproximadamente 4,3 mil millones de parámetros. No se dispone de información detallada sobre la arquitectura interna (número de capas, dimensiones ocultas, mecanismo de atención, etc.) ni sobre el proceso de entrenamiento original del modelo base. El finetune realizado por breakgimme se llevó a cabo sobre un dataset de soluciones al examen INF.03, una prueba de cualificación profesional en Polonia orientada a la creación de sitios web con PHP y CSS.

El autor no especifica el número de tokens de entrenamiento, la composición exacta del dataset, ni si se emplearon técnicas de RLHF o DPO. La model card indica que el modelo "a menudo genera basura" y que ha perdido capacidades conversacionales generales, lo que sugiere un sobreajuste (overfitting) severo al dominio del examen. El autor recomienda usar temperatura 0 para obtener los mejores resultados, lo que apunta a un comportamiento de generación muy determinista y frágil ante variaciones estocásticas.

## Capacidades

- Generación de código web en PHP y CSS con un estilo concreto (PHP antiguo e inseguro, etiquetas CSS peculiares).
- Generación de sitios web similares a los utilizados en el examen INF.03.
- Capacidad conversacional muy limitada o prácticamente inexistente según el autor.
- Comprensión general del lenguaje muy degradada.
- No se dispone de información sobre soporte de tool calling, function calling, agentes o razonamiento multi-paso.
- Capacidades multilingües: únicamente polaco según la etiqueta del modelo; no se dispone de información sobre otros idiomas.
- No se dispone de información sobre modos especiales (thinking mode, visión, audio, etc.).

## Casos de uso

- Generación de plantillas de examen: el modelo puede producir soluciones completas a ejercicios del examen INF.03, lo que resulta útil para estudiantes que quieran comparar su propio código con una referencia generada automáticamente.
- Creación de ejemplos didácticos de PHP antiguo: permite generar código con un estilo concreto y reconocible, útil para materiales de formación sobre malas prácticas y seguridad en PHP.
- Pruebas de sistemas de evaluación automática: sirve para generar respuestas de referencia que un sistema de corrección pueda comparar con las respuestas de los estudiantes.
- Investigación sobre sobreajuste: como caso de estudio de un finetune extremo que pierde capacidades generales, útil para analizar los límites del finetuning especializado.
- Generación de código de relleno para pruebas de pipelines: puede emplearse para producir código PHP y CSS de forma masiva en entornos de test donde no se requiere calidad, sino volumen y estilo concreto.
- Demostraciones de finetuning de bajo coste: sirve como ejemplo práctico de cómo un modelo de 4B puede especializarse en una tarea muy concreta con un dataset reducido y específico.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; para un modelo de ~4,3 mil millones de parámetros en cuantización Q4 se puede estimar un consumo en torno a 2,5-3,5 GB, aunque no se confirma en la información proporcionada.
- GPU recomendadas: no disponible.
- ¿Cabe en GPU de consumo? No confirmado, pero por tamaño (4,3B) es probable que quepa en GPUs de consumo con suficiente VRAM; no obstante, no se dispone de datos oficiales.
- Opciones de despliegue: el formato GGUF es compatible con llama.cpp y, previsiblemente, con Ollama; no se dispone de información sobre vLLM o TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Qwen3.5-4B-INF03 | 4,3B | No disponible | Apache 2.0 | Hugging Face (GGUF) | Finetune especializado en examen INF.03; capacidades generales degradadas |
| Qwen3.5-4B (base) | 4,3B | No disponible | Apache 2.0 | Hugging Face | Modelo generalista original; capacidades conversacionales y de razonamiento completas |
| Qwen3.5-4B-GGUF (unsloth) | 4,3B | No disponible | Apache 2.0 | Hugging Face | Versión cuantizada del base, sin finetune especializado |

No se dispone de información sobre benchmarks comparativos entre estos modelos en la documentación proporcionada.

## Limitaciones y advertencias

- El propio autor advierte que el modelo "a menudo genera basura" y que ha perdido en gran medida su capacidad de comprensión y conversación.
- Riesgo elevado de alucinación y de generar código incorrecto o inseguro, especialmente fuera del dominio del examen INF.03.
- Capacidad conversacional prácticamente inexistente; no es adecuado para tareas de chat general.
- Limitación idiomática: solo se declara soporte para polaco; no se garantiza funcionamiento en otros idiomas.
- El código generado (PHP antiguo e inseguro) no debe usarse en producción sin revisión y corrección de seguridad.
- Licencia Apache 2.0 permite uso comercial, pero la calidad del modelo hace desaconsejable su uso en entornos productivos reales.
- No se dispone de información sobre sesgos específicos más allá de los heredados del modelo base.
- El modelo parece requerir temperatura 0 para funcionar de forma aceptable, lo que limita su versatilidad.

## Enlaces

- Hugging Face: https://huggingface.co/breakgimme/Qwen3.5-4B-INF03
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Modelo base cuantizado: https://huggingface.co/unsloth/Qwen3.5-4B-GGUF
