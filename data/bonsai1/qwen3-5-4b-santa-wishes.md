# Bonsai1/qwen3.5-4b-santa-wishes

## Resumen

Qwen3.5-4b-santa-wishes es un ajuste fino del modelo base Qwen/Qwen3.5-4B realizado por el usuario Bonsai1. El modelo está especializado en una tarea muy concreta: extraer los deseos (regalos) contenidos en cartas manuscritas dirigidas a Papá Noel y devolverlos como un objeto JSON estructurado, enrutando cada deseo a uno de nueve talleres temáticos. Se trata, por tanto, de un modelo de extracción de información (information extraction) y no de un modelo de propósito general.

Técnicamente, el ajuste se ha realizado mediante un adaptador LoRA de rango 16 aplicado únicamente al modelo de lenguaje (no al codificador visual) y posteriormente fusionado (lora-merged) en los pesos del modelo base. El resultado es un modelo de aproximadamente 4.540 millones de parámetros (4.539.265.536 según los safetensors) con licencia Apache 2.0, lo que permite uso comercial sin restricciones adicionales.

Su relevancia es acotada pero clara: demuestra cómo un modelo de ~4B puede resolver con alta precisión (recall de deseos de 0,957 y precisión de 0,954 sobre 300 cartas de validación) una tarea de extracción estructurada a partir de texto OCR ruidoso, incluyendo cartas en 18 idiomas. Es un caso de uso de nicho, orientado a pipelines de digitalización de cartas o aplicaciones educativas y de ocio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text), base Qwen3.5-4B con LoRA fusionado en el modelo de lenguaje |
| Parametros totales | 4.539.265.536 (~4,54 mil millones) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; no se documentan GGUF ni otras) |
| Idiomas soportados | 18 idiomas (entrada de cartas); lista concreta no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-4B, un transformer multimodal de tipo image-text-to-text. Sobre él se aplicó un adaptador LoRA de rango 16 restringido al modelo de lenguaje, que después se fusionó en los pesos base. La tarea de salida es puramente textual y estructurada: dado el texto de una carta (transcripción limpia o texto procedente de OCR), el modelo genera un objeto JSON con el nombre del remitente y una lista de deseos, cada uno asignado a uno de nueve talleres (toy_shop, games_puzzles, electronics, books_learning, arts_music, outdoor, animals, home_family, special).

El conjunto de entrenamiento consta de 2.713 cartas reales, cada una presentada dos veces con la misma respuesta: una como transcripción limpia y otra como el texto que produjo un modelo OCR ajustado a partir de la fotografía. De este modo el modelo aprende a tolerar el ruido del OCR. Se realizó una única pasada sobre este conjunto duplicado. No se documentan datos sobre número de tokens de entrenamiento, composición del dataset más allá de las cartas, ni si se aplicaron técnicas de RLHF o DPO. Las cartas de entrenamiento no se incluyen en el repositorio.

## Capacidades

- Extracción de información estructurada: convierte texto libre de cartas en JSON con campos `name` y `wishes`, cada deseo con `text` y `workshop`.
- Clasificación en nueve categorías de taller predefinidas.
- Robustez frente a texto OCR ruidoso, entrenada explícitamente con transcripciones imperfectas.
- Procesamiento multilingüe de entrada: cartas en 18 idiomas.
- Generación de texto conversacional según los tags del repositorio.
- Compatibilidad con endpoints (tag endpoints_compatible) y con la librería transformers.
- No se documenta soporte de tool calling, function calling, agentes, modo de razonamiento (thinking) ni otras capacidades especiales más allá de la extracción y la generación de texto.

## Casos de uso

- Digitalización de cartas a Papá Noel en campañas navideñas: el modelo recibe el texto OCR de una carta manuscrita y devuelve un JSON con el nombre del niño y los regalos solicitados, listo para alimentar una base de datos o un sistema logístico.
- Enrutado automático de regalos por taller: cada deseo se clasifica en una de las nueve categorías, lo que permite agregar pedidos por tipo de producto y planificar la producción o la compra.
- Aplicaciones educativas de lectura y escritura: a partir de la transcripción de una carta, el modelo extrae la estructura y permite generar actividades o correcciones automáticas.
- Procesamiento por lotes de archivos históricos: con cartas escaneadas y pasadas por OCR, el modelo puede extraer y estructurar grandes volúmenes de correspondencia en varios idiomas sin intervención manual.
- Demostración de ajuste eficiente con LoRA: sirve como referencia técnica para equipos que quieran adaptar un modelo de ~4B a una tarea de extracción estructurada con pocos datos (2.713 ejemplos) y recursos moderados.
- Integración en pipelines con few-shot: la model card indica que, mostrando en el prompt los 8 deseos etiquetados más similares, la precisión de enrutado sube a 0,943, por lo que puede desplegarse con recuperación de ejemplos similares para mejorar resultados.
- Prototipado de asistentes de atención al cliente con salida JSON: aunque entrenado para cartas, el formato de salida estructurado puede adaptarse a otras tareas de extracción de entidades si se reajusta.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre 300 cartas de validación, con texto OCR como entrada y el scorer oficial del hackathon:

| Metrica | Resultado |
|---|---|
| Recall de deseos | 0,957 |
| Precision de deseos | 0,954 |
| Precision de enrutado a taller | 0,923 |
| Precision de enrutado con 8 ejemplos similares en el prompt | 0,943 |
| Pipeline completo (OCR, detector de falsos, este modelo con 8 ejemplos) | 90,3 / 100 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16: aproximadamente 9 GB solo para los pesos (4,54B parámetros × 2 bytes), más overhead de activaciones y contexto; en la práctica se recomienda al menos 12-16 GB.
- En cuantización de 8 bits: alrededor de 4,5-5 GB de pesos, viable en GPUs de 8 GB.
- En cuantización de 4 bits: alrededor de 2,5-3 GB de pesos, viable en GPUs de consumo como RTX 3060, RTX 4060 o superiores, aunque no se documentan pesos GGUF en el repositorio.
- GPUs recomendadas: A100 o H100 para despliegue de alto throughput; RTX 4090, RTX 3090 o RTX 4080 para inferencia en fp16; RTX 3060/4060 con cuantización para pruebas.
- Opciones de despliegue: transformers (soporte nativo), endpoints compatibles; no se documenta compatibilidad con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. Como referencia, el modelo base Qwen/Qwen3.5-4B comparte arquitectura y tamaño (~4,54B parámetros) y licencia Apache 2.0, pero no se han publicado comparativas de rendimiento entre ambos en la información disponible.

| Modelo | Parametros | Contexto | Licencia | Especializacion |
|---|---|---|---|---|
| Qwen3.5-4b-santa-wishes | ~4,54B | no disponible | Apache 2.0 | Extraccion de deseos de cartas |
| Qwen/Qwen3.5-4B (base) | ~4,54B | no disponible | Apache 2.0 | Proposito general multimodal |
| Alternativas de extraccion | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Modelo de nicho: entrenado exclusivamente para extraer deseos de cartas a Papá Noel; su rendimiento fuera de esa tarea no está evaluado y probablemente sea deficiente.
- Riesgo de alucinación: puede inventar nombres o deseos no presentes en la carta, especialmente con texto OCR muy degradado.
- Dependencia del OCR: el rendimiento está medido con un OCR concreto; con otro motor de OCR los resultados pueden variar.
- Idiomas: se mencionan 18 idiomas, pero no se detalla la lista ni el rendimiento por idioma; es posible que algunos estén infrarrepresentados en el entrenamiento.
- Contexto: no se documenta la longitud máxima de contexto, lo que impide garantizar el procesamiento de cartas muy largas.
- Datos de entrenamiento no publicados: las cartas no están en el repositorio, lo que limita la reproducibilidad y la auditoría de sesgos.
- Sesgos: no se documentan análisis de sesgos; al trabajar con nombres y regalos podría reflejar sesgos culturales o de género en el enrutado a talleres.
- Licencia Apache 2.0: permite uso comercial, pero el usuario debe verificar el cumplimiento de las licencias del modelo base y de los datos de entrenamiento no publicados.
- Sin métricas de producción: no hay datos de latencia, throughput ni estabilidad en despliegues a gran escala.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Bonsai1/qwen3.5-4b-santa-wishes
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
