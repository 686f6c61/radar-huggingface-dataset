# ITLL/Llama-3.2-3B-Instruct

## Resumen

ITLL/Llama-3.2-3B-Instruct es una reproducción alojada en Hugging Face del modelo meta-llama/Llama-3.2-3B-Instruct, publicado por el usuario ITLL. No se trata de un modelo nuevo ni de un fine-tuning propio: la model card remite explícitamente a la model card original de Meta y conserva los tags de Unsloth, lo que indica que los pesos se distribuyen en el formato estándar de transformers (safetensors) tal y como los publica Meta. El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que su relevancia práctica es la de un espejo del modelo original.

El modelo subyacente es un transformer autorregresivo de 3.212.749.824 parámetros (3B), con atención de consultas agrupadas (GQA), entrenado por Meta y publicado el 25 de septiembre de 2024. Está optimizado para diálogo multilingüe y tareas de recuperación agéntica y resumen. Su interés actual reside en que es uno de los modelos abiertos más pequeños de la familia Llama 3.2 con licencia comunitaria que permite uso comercial, lo que lo hace atractivo para despliegues en hardware modesto.

La ficha que sigue describe el modelo base de Meta, ya que la información específica del repositorio de ITLL se limita a metadatos y a una copia de la model card de Unsloth. Cualquier dato no confirmado se marca como no disponible.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer autorregresivo con Grouped-Query Attention (GQA) |
| Parametros totales | 3.212.749.824 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (la familia Llama 3.2 usa 128.000 tokens segun la documentacion de Meta, pero no se confirma en esta ficha) |
| Tipos de cuantizacion | no disponible en el repositorio; la coleccion de Unsloth referenciada ofrece GGUF, 4-bit y 16-bit |
| Idiomas soportados | Ingles, aleman, frances, italiano, portugues, hindi, espanol y thai (soporte oficial de Meta); el tag del repo solo declara `en` |
| Licencia | Llama 3.2 Community License (licencia comercial personalizada) |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo es un transformer autorregresivo denso de 3B parámetros que emplea Grouped-Query Attention para reducir el coste de memoria de la caché KV durante la inferencia. Según la model card de Meta reproducida en el repositorio, las versiones instruction-tuned se alinean mediante supervised fine-tuning (SFT) y reinforcement learning with human feedback (RLHF) para ajustarse a las preferencias humanas en cuanto a utilidad y seguridad. No se detalla en la información disponible el número exacto de tokens de preentrenamiento, la composición del dataset ni la receta de RLHF.

El modelo se publicó como un checkpoint estático entrenado sobre un dataset offline, y Meta indica que podrían aparecer versiones futuras con mejoras de capacidades y seguridad. No se documentan en la información proporcionada innovaciones técnicas adicionales como decodificación especulativa o atención lineal; la model card de ITLL es en realidad la de Unsloth, centrada en el fine-tuning eficiente (2,4x más rápido y 58% menos memoria para Llama 3.2 3B), no en la arquitectura del modelo.

## Capacidades

- Generación de texto y diálogo multilingüe en ocho idiomas oficiales (inglés, alemán, francés, italiano, portugués, hindi, español y tailandés).
- Razonamiento y resumen de documentos, orientado a casos de uso conversacionales.
- Tareas de recuperación agéntica (agentic retrieval) según la descripción de Meta.
- Soporte de tool calling y function calling: no confirmado explícitamente en la información proporcionada.
- Razonamiento multi-paso y uso como agente: no confirmado explícitamente.
- Capacidades de código y matemáticas: no confirmadas en la información disponible.
- Capacidades de visión o audio: no disponibles (esta variante es solo texto).
- Modo thinking: no disponible.

## Casos de uso

- Asistente conversacional ligero en producción: el modelo de 3B parámetros puede gestionar diálogos multi-turno en inglés y otros siete idiomas, con un coste de inferencia bajo que permite desplegarlo en una sola GPU consumer.
- Resumen de documentos y correos: adecuado para tareas de summarization gracias a su entrenamiento orientado a diálogo y resumen, con la ventaja de que el contexto puede ampliarse según la implementación.
- Clasificación y extracción de información: se puede usar como motor de etiquetado o extracción de entidades en pipelines de procesamiento de texto, con latencia baja por su tamaño reducido.
- Generación asistida en aplicaciones de escritorio: al caber en GPUs de gama media, permite integraciones locales sin depender de la nube, útil para herramientas de redacción o autocompletado.
- Base para fine-tuning específico de dominio: al ser un modelo pequeño y con licencia comunitaria, es un punto de partida habitual para ajustar sobre datos propios con técnicas como LoRA o QLoRA (la model card de Unsloth documenta recetas para ello).
- Prototipado rápido y evaluación de pipelines: su tamaño permite iterar con rapidez en entornos de investigación y comparar comportamientos antes de escalar a modelos mayores.
- Despliegue en entornos con requisitos de privacidad: al poder ejecutarse en local, encaja en escenarios donde los datos no pueden salir de la infraestructura propia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial en la información proporcionada. Como referencia orientativa para un modelo de 3B parámetros, en FP16 se requieren aproximadamente 6,4 GB solo para los pesos, más la caché KV; en cuantización de 4 bits el peso baja a unos 2 GB, aunque estos cálculos no están confirmados en la documentación del repositorio.
- GPU recomendadas: no disponibles en la información proporcionada. Por tamaño, el modelo es apto para GPUs consumer con suficiente VRAM, pero no se confirma una lista concreta.
- ¿Cabe en GPU consumer? Sí, por el tamaño del modelo (3B), aunque no se especifican modelos concretos en la información disponible.
- Opciones de despliegue: transformers (librería declarada), text-generation-inference (tag `text-generation-inference`), y la colección de Unsloth referenciada menciona exportación a GGUF y vLLM.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| ITLL/Llama-3.2-3B-Instruct | 3.212.749.824 | no disponible | Llama 3.2 Community License | Hugging Face (repo espejo) |
| meta-llama/Llama-3.2-3B-Instruct | 3.212.749.824 | no disponible | Llama 3.2 Community License | Hugging Face (original de Meta) |
| meta-llama/Llama-3.2-1B-Instruct | no disponible | no disponible | Llama 3.2 Community License | Hugging Face |
| Otros modelos de ~3B | no disponible | no disponible | no disponible | no disponible |

La comparación más directa es con el modelo original de Meta, del que este repositorio es una copia. No se dispone de datos de rendimiento comparativo en la información proporcionada.

## Limitaciones y advertencias

- Este repositorio es un espejo del modelo de Meta publicado por un tercero (ITLL); no hay evidencia de fine-tuning propio ni de modificaciones, por lo que conviene usar el repositorio oficial de Meta como fuente de referencia.
- Riesgo de alucinación inherente a los modelos de lenguaje de 3B parámetros, especialmente en tareas de razonamiento complejo o conocimiento factual.
- El tag del repositorio declara únicamente inglés (`en`), aunque Meta indica soporte oficial de ocho idiomas; el rendimiento en idiomas distintos del inglés puede ser inferior.
- Sesgos conocidos: no se documentan sesgos específicos en la información proporcionada, pero los modelos entrenados con datos web heredan sesgos de esos datos.
- Restricciones de licencia: la Llama 3.2 Community License es una licencia comercial personalizada con condiciones de uso aceptable; es necesario revisar sus términos antes de un despliegue comercial.
- El modelo es estático y fue entrenado sobre un dataset offline; puede no reflejar eventos posteriores a su fecha de corte.
- No se confirman capacidades de tool calling, agentes o código en la información disponible, por lo que no deben asumirse para producción sin validación previa.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/ITLL/Llama-3.2-3B-Instruct
- Modelo original de Meta: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Colección de Unsloth para Llama 3.2: https://huggingface.co/collections/unsloth/llama-32-66f46afde4ca573864321a22
- Repositorio de Unsloth en GitHub: https://github.com/unslothai/unsloth
- Discord de Unsloth: https://discord.gg/unsloth
- Cuaderno de Colab para Llama 3.2 (3B): https://colab.research.google.com/drive/1T5-zKWM_5OD21QHwXHiV9ixTRR7k3iB9?usp=sharing
- Cuaderno conversacional (ShareGPT/ChatML): https://colab.research.google.com/drive/1Aau3lgPzeZKQ-98h69CCu1UJcvIBLmy2?usp=sharing
- Cuaderno de completado de texto: https://colab.research.google.com/drive/1ef-tab5bhkvWmBOObepl1WgJvfvSzn5Q?usp=sharing
- Cuaderno de DPO (réplica de Zephyr): https://colab.research.google.com/drive/15vttTpzzVXv_tJwEk-hIcQ0S9FcEWvwP?usp=sharing
- Licencia Llama 3.2 Community License: https://github.com/meta-llama/llama-models/blob/main/models/llama3_2/LICENSE
- Repositorio de recetas de Llama: https://github.com/meta-llama/llama-recipes
- Repositorio de Llama 3: https://github.com/meta-llama/llama3
