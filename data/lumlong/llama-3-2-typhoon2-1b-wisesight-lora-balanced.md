# lumlong/Llama-3.2-Typhoon2-1B-wisesight-lora-balanced

## Resumen

Llama-3.2-Typhoon2-1B-wisesight-lora-balanced es un ajuste fino (SFT) del modelo typhoon-ai/llama3.2-typhoon2-1b-instruct, un modelo de 1 B de parámetros derivado de Llama 3.2 y adaptado al tailandés por Typhoon AI. El ajuste lo ha realizado el usuario lumlong mediante TRL y la librería transformers, orientado al conjunto de datos Wisesight, habitual en tareas de clasificación de mensajes de redes sociales en tailandés (sentimiento y categorización de texto corto).

El interés técnico del repositorio es reducido pero claro: demuestra un flujo de SFT con LoRA sobre un modelo de 1 B y vocabulario extendido para tailandés, publicado como pesos safetensors compatibles con la fiber de transformers. La ficha describe el paquete tal como existe hoy en Hugging Face: el repositorio tiene 0,0 GB declarados, 0 descargas y 0 likes, y la model card no documenta hiperparámetros, dataset exacto ni métricas.

Al tratarse de un ajuste de clasificación publicado con el pipeline estándar de generación de texto y sin licencia explícita, debe tratarse como un artefacto experimental o reproducer de investigación, no como un modelo listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2, base de typhoon-ai/llama3.2-typhoon2-1b-instruct) |
| Parametros totales | 1 B (heredados del modelo base) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponibles (repositorio en safetensors; cuantizaciones GGUF/AWQ no publicadas) |
| Idiomas soportados | No disponibles (el modelo base está adaptado al tailandés e inglés) |
| Licencia | No disponible (la model card muestra "licence: license", sin texto de licencia) |
| Formato de pesos | safetensors (library_name: transformers) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura Llama 3.2 decoder-only del checkpoint typhoon-ai/llama3.2-typhoon2-1b-instruct, con 1 B de parámetros y tokenizador ampliado para tailandés por Typhoon AI. El ajuste se ejecutó como SFT (supervised fine-tuning) con TRL 1.20.0 y fine-tuning tipo LoRA (el nombre del repositorio lo indica como "lora-balanced"), aunque la model card no detalla rango, alpha, tasa de aprendizaje, número de épocas ni longitud de secuencia.

No se documentan datos de entrenamiento: no se especifica número de tokens, composición del dataset Wisesight usado, balanceo de clases ni si hubo etapas de RLHF o DPO. Las versiones de framework declaradas son TRL 1.20.0, Transformers 5.20.2, PyTorch 2.11.0+cu130, Datasets 4.8.5 y Tokenizers 0.23.3. No se describe ninguna innovación técnica adicional (decodificación especulativa, atención lineal, etc.).

## Capacidades

- Generación de texto autoregresiva en formato conversacional, tal como muestra el ejemplo con `pipeline("text-generation")` de la model card.
- Tarea objetivo inferida del nombre y del dataset: clasificación/categorización de mensajes de redes sociales en tailandés (Wisesight), habitualmente sentimiento o tema.
- Capacidades heredadas del modelo base Typhoon 2 (1 B): generación de texto, respuestas a instrucciones y razonamiento básico, con soporte de tailandés e inglés.
- No se declara soporte de tool calling, function calling ni uso como agente.
- No se declara soporte de visión, audio ni modo de razonamiento explícito.
- Capacidades multilingües: no disponibles en la ficha del repositorio; el modelo base está orientado a tailandés e inglés.

## Casos de uso

- Clasificación de sentimiento en redes sociales tailandesas: el ajuste se entrenó sobre Wisesight, por lo que se aplica a mensajes cortos de X/Twitter en tailandés; requiere reformular la salida generativa como etiqueta controlada por prompt.
- Análisis de opinión para marcas en Tailandia: extracción de polaridad de menciones y comentarios en lotes, con un modelo de 1 B desplegable en una sola GPU de consumo.
- Filtrado de moderación de contenido: usar la etiqueta de categoría para priorizar revisiones humanas de mensajes potencialmente ofensivos o sensibles.
- Prototipado rápido de pipelines NLP en tailandés: al ser un checkpoint de 1 B con safetensors, sirve como línea base experimental antes de escalar a modelos Typhoon mayores.
- Reproducción de experimentos de SFT con TRL: el repositorio documenta versiones exactas de librerías, lo que facilita replicar el entrenamiento en entornos académicos.
- Investigación sobre balanceo de clases en datasets desbalanceados: el sufijo "balanced" sugiere un experimento de reequilibrado de Wisesight; útil como referencia metodológica.
- Despliegue en entornos con restricciones de VRAM: por tamaño (1 B) es viable en GPU de 8-12 GB para inferencia y clasificación por lotes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye métricas de precisión, F1, exact match ni comparación con el modelo base o con otros checkpoints de Wisesight.

## Requisitos de hardware

- VRAM estimada para inferencia: en FP16/BF16, aproximadamente 2-3 GB de pesos más overhead de activaciones y caché KV (estimación sujeta a la longitud de contexto, que no está documentada).
- En cuantización de 8 bits: aproximadamente 1-1,5 GB de pesos; en 4 bits: aproximadamente 0,7-1 GB (las cuantizaciones no están publicadas y habría que generarlas, p. ej. con bitsandbytes o llama.cpp).
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060 12 GB, RTX 4070, RTX 4090) es sobrada; también cabe en GPUs de 8 GB (RTX 3060 Ti, RTX 4060). Para servidor, A100 40/80 GB y H100 son innecesarias salvo alto throughput por lotes.
- Opciones de despliegue: transformers (declarado), vLLM y TGI son compatibles con arquitectura Llama; llama.cpp/Ollama requerirían conversión a GGUF no publicada; el repo está marcado como endpoints_compatible.
- Latencia y throughput: no disponibles; con 1 B y una RTX 4090 es razonable esperar decenas de tokens/s en generación, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| lumlong/Llama-3.2-Typhoon2-1B-wisesight-lora-balanced | 1 B | No disponible | No disponible | No disponible | Repo con 0 descargas, 0 likes |
| typhoon-ai/llama3.2-typhoon2-1b-instruct | 1 B | No disponible en esta ficha | No disponible aquí | No disponible en esta ficha | Modelo base público en Hugging Face |
| Meta Llama 3.2 1B Instruct | 1 B | 128 K (según documentación pública de Meta) | No comparable aquí | Llama 3.2 Community License | Ampliamente disponible |
| Typhoon 2 modelos mayores (p. ej. 8B) | 8 B (referencia) | No disponible en esta ficha | No disponible aquí | No disponible en esta ficha | Públicos en Hugging Face |

No hay datos de benchmarks en la información proporcionada que permitan comparar rendimiento entre estos checkpoints.

## Limitaciones y advertencias

- Licencia no definida: la model card declara un campo "licence: license" sin texto; no hay autorización explícita de uso comercial y debe asumirse restricción hasta que el autor la aclare. Además, hereda las condiciones de la licencia Llama 3.2 del modelo base.
- Riesgo de alucinación: es un modelo de 1 B ajustado con SFT generativo; la salida no está restringida a etiquetas válidas, por lo que la clasificación puede requerir post-procesado o prompt engineering.
- Tamaño: con 1 B de parámetros, la capacidad de razonamiento y seguimiento de instrucciones es limitada en comparación con modelos de 7 B o mayores.
- Contexto e idiomas no documentados: no se especifica la longitud máxima de secuencia empleada en el entrenamiento ni el comportamiento fuera del tailandés.
- Datos de entrenamiento no reproducibles: la composición y el método de balanceo del dataset Wisesight no están descritos.
- Sesgos: los datasets de redes sociales en tailandés pueden arrastrar sesgos de género, política o regionales; no se ha documentado ninguna mitigación.
- Repositorio sin validación de la comunidad: 0 descargas y 0 likes, tamaño declarado de 0,0 GB; conviene verificar que los archivos de pesos estén completos antes de usarlo.
- Producción: no usar sin evaluar F1/precisión en un conjunto de validación propio; el estado del repositorio indica un experimento, no un modelo validado.

## Enlaces

- Hugging Face: https://huggingface.co/lumlong/Llama-3.2-Typhoon2-1B-wisesight-lora-balanced
- Modelo base: https://huggingface.co/typhoon-ai/llama3.2-typhoon2-1b-instruct
- TRL (framework de entrenamiento): https://github.com/huggingface/trl
- Documentación de transformers: https://huggingface.co/docs/transformers
