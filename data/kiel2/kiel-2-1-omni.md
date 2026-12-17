# kiel2/Kiel-2.1-Omni

## Resumen

Kiel-2.1-Omni es un modelo multimodal de tipo "omni" desarrollado por el usuario kiel2, obtenido mediante fine-tuning con LoRA fusionado (loRA-merged) sobre el modelo base deepseek-ai/Janus-Pro-1B. Combina dos capacidades en un único modelo: generación de texto e imagen a partir de prompts (text-to-image) y comprensión y conversación multimodal sobre imágenes (image understanding/chat). El autor lo presenta como un modelo de doble modalidad orientado a la generación de imágenes de alta fidelidad y al chat visual preciso.

Con 2.089.297.547 parámetros totales según los metadatos del Hub (aproximadamente 2,1 mil millones), se trata de un modelo de escala pequeña dentro de la familia multimodal, lo que lo hace desplegable en GPUs de consumo con cuantización. El repositorio ocupa 49,7 GB, lo que sugiere que incluye múltiples formatos de pesos (16 bits y 4 bits) además de los artefactos del procesador y del tokenizador. La arquitectura heredada de Janus-Pro-1B es un modelo causal multimodal con un codificador de visión y un decodificador de tokens de imagen separados del backbone de lenguaje.

Su relevancia actual radica en que permite experimentar con un pipeline multimodal completo (comprensión visual y generación de imágenes) en un solo checkpoint de tamaño reducido, aunque su escasa tracción en el Hub (23 descargas, 1 like) y la ausencia de licencia e idiomas declarados lo sitúan como un modelo experimental más que como una opción de producción consolidada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Multimodal causal (base Janus-Pro-1B de DeepSeek): backbone de lenguaje transformer causal con codificador de visión y decodificador de tokens de imagen |
| Parametros totales | 2.089.297.547 (según metadatos del Hub) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 16 bits (float16) y 4 bits (bitsandbytes NF4 con doble cuantización) |
| Idiomas soportados | No disponibles |
| Licencia | No disponible |
| Formato de pesos | safetensors (librería transformers) |
| Modelo base | deepseek-ai/Janus-Pro-1B |
| Tamaño del repositorio | 49,7 GB |
| Pipeline declarado | text-generation (con capacidades image-understanding e image-generation) |
| Etiquetas | multimodal, lora-merged, 4-bit, 16-bit, image-understanding, text-generation, image-generation |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de Janus-Pro-1B, un modelo multimodal causal que desacopla la codificación visual de la generación de imágenes: por un lado, un codificador de visión procesa las imágenes de entrada para la comprensión multimodal; por otro, un decodificador de tokens de imagen permite generar imágenes de forma autorregresiva a partir de tokens discretos. El backbone de lenguaje es un transformer causal que actúa como núcleo de generación de texto y de razonamiento multimodal. No se dispone de datos sobre el número de capas, dimensiones ocultas ni el tamaño de la ventana de contexto en la información proporcionada.

El entrenamiento descrito por el autor consiste en un fine-tuning con LoRA sobre Janus-Pro-1B siguiendo un "currículum personalizado", con posterior fusión de los adaptadores LoRA en los pesos base (loRA-merged). No se detalla el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de RLHF o DPO. Tampoco se documentan innovaciones técnicas adicionales como decodificación especulativa o atención lineal. La información sobre el proceso de entrenamiento es, por tanto, mínima y no verificable.

## Capacidades

- Generación de texto en formato conversacional multi-turno mediante el procesador VLChatProcessor y la plantilla SFT de Janus.
- Comprensión de imágenes (image understanding): descripción de escenas, estilos arquitectónicos, iluminación y otros atributos visuales a partir de una imagen de entrada.
- Chat multimodal: conversaciones con imágenes intercaladas mediante marcadores de posición de imagen.
- Generación de imágenes texto-a-imagen (text-to-image): generación autorregresiva de tokens de imagen a partir de un prompt textual, con control de temperatura, top-p y número máximo de tokens.
- Control de muestreo configurable (temperature, top_p, max_new_tokens) en ambos modos.
- Carga eficiente en 4 bits mediante bitsandbytes (NF4, doble cuantización) para reducir el consumo de memoria.
- Soporte de ejecución con `trust_remote_code=True` y clases personalizadas del paquete `janus`.
- No se documenta soporte explícito de tool calling, function calling, agentes multi-paso, modo de razonamiento extendido ni capacidades de audio.

## Casos de uso

- **Chat visual de asistencia técnica en imagen**: el modelo puede recibir una imagen (por ejemplo, una captura de pantalla o una fotografía de un producto) y responder preguntas en conversación multi-turno sobre su contenido, gracias al pipeline de comprensión multimodal con `prepare_multimodal_embeds`. Adecuado para prototipos de asistencia visual de bajo coste.
- **Generación de ilustraciones y conceptos artísticos**: mediante el modo text-to-image, se pueden generar imágenes a partir de prompts descriptivos (por ejemplo, escenas cinematográficas o ilustraciones de concepto) con control de temperatura y top-p. Útil para prototipado rápido de ideas visuales.
- **Enriquecimiento de catálogos con descripciones automáticas**: dado un conjunto de imágenes de producto, el modelo puede generar descripciones detalladas de estilo, iluminación y composición para metadatos o fichas de catálogo, aprovechando la comprensión visual.
- **Investigación en modelos multimodales pequeños**: con 2,1 mil millones de parámetros y soporte de cuantización en 4 bits, es un candidato para experimentos académicos sobre fusión de LoRA, currículums de fine-tuning multimodal y comparativas de eficiencia frente a modelos mayores.
- **Prototipos de interfaces creativas**: integración en herramientas de diseño o generación de contenido donde se alternen preguntas sobre una imagen y peticiones de nueva imagen generada en la misma sesión, usando el mismo checkpoint.
- **Evaluación de pipelines Janus en producción ligera**: al cargarse con las clases `janus.models.MultiModalityCausalLM` y `VLChatProcessor`, sirve para validar la integración de la familia Janus en entornos con GPUs de consumo antes de escalar a modelos mayores.
- **Generación de variaciones visuales a partir de descripciones**: a partir de una descripción textual obtenida por el propio modelo al analizar una imagen, se puede pedir una nueva imagen con atributos similares, encadenando comprensión y generación en un flujo único.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card no incluye métricas de MMLU, HumanEval, GSM8K, FID, CLIP score ni ninguna otra evaluación cuantitativa, ni comparativas con el modelo base Janus-Pro-1B.

## Requisitos de hardware

- **VRAM estimada en 16 bits**: con 2,089 mil millones de parámetros en float16, los pesos ocupan aproximadamente 4,2 GB; sumando activaciones, caché KV y el codificador de visión, se estima un consumo de entre 6 y 10 GB según la longitud de la secuencia y la resolución de imagen.
- **VRAM estimada en 4 bits**: los pesos en NF4 con doble cuantización ocupan aproximadamente 1,1-1,3 GB; el consumo total estimado se sitúa entre 3 y 6 GB, dependiendo de las activaciones y del modo (comprensión o generación de imagen).
- **GPU recomendadas**: para 16 bits, GPU con 12-16 GB o más (RTX 4080, RTX 4090, A10, L4); para 4 bits, GPU de consumo con 6-8 GB (RTX 3060, RTX 4060, RTX 4070) pueden ser suficientes en la mayoría de configuraciones.
- **Cabe en GPU de consumo**: sí, especialmente en cuantización de 4 bits; en 16 bits requiere al menos una GPU de gama alta de consumo o profesional de gama media.
- **Opciones de despliegue**: carga nativa con `transformers` y el paquete `janus` (clases `MultiModalityCausalLM` y `VLChatProcessor`), con `device_map="auto"` y `trust_remote_code=True`; cuantización mediante `BitsAndBytesConfig` (NF4). No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI en la información proporcionada.
- **Latencia y throughput**: no disponibles. La generación de imágenes es autorregresiva sobre tokens de imagen, por lo que se espera una latencia notablemente mayor que la generación de texto, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Capacidades | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Kiel-2.1-Omni | 2,09 mil millones | No disponible | Texto, comprensión de imagen, generación de imagen | No disponible | Hugging Face (kiel2/Kiel-2.1-Omni) |
| Janus-Pro-1B (modelo base) | ~2 mil millones (familia Janus-Pro) | No disponible en la información | Texto, comprensión de imagen, generación de imagen | No disponible en la información | Hugging Face (deepseek-ai/Janus-Pro-1B) |
| Janus-Pro-7B (misma familia) | ~7 mil millones | No disponible en la información | Texto, comprensión de imagen, generación de imagen | No disponible en la información | Hugging Face (deepseek-ai/Janus-Pro-7B) |

La comparativa se limita a la familia Janus-Pro porque no se dispone de datos de benchmarks ni de especificaciones detalladas de alternativas en la información proporcionada. Kiel-2.1-Omni se diferencia del base por el fine-tuning con LoRA fusionado y el currículum personalizado, pero no hay métricas que permitan cuantificar la mejora. Frente a Janus-Pro-7B, Kiel-2.1-Omni ofrece un tamaño tres veces menor, lo que reduce los requisitos de hardware a costa, previsiblemente, de capacidad de modelado, aunque esto no está medido.

## Limitaciones y advertencias

- **Licencia no disponible**: no se declara licencia en el repositorio, lo que impide determinar si el uso comercial está permitido. Es un riesgo legal relevante para cualquier despliegue en producción.
- **Idiomas no declarados**: no se especifican los idiomas soportados; el comportamiento multilingüe es desconocido y no debe asumirse.
- **Contexto no documentado**: se desconoce la longitud máxima de contexto, lo que dificulta planificar conversaciones largas o documentos extensos.
- **Riesgo de alucinación**: como modelo generativo de 2,1 mil millones de parámetros, es esperable una tasa de alucinación elevada en descripciones visuales y en texto libre; no hay evaluaciones publicadas que lo cuantifiquen.
- **Sesgos**: no se documentan análisis de sesgos; el modelo hereda los sesgos del dataset de entrenamiento de Janus-Pro-1B y del currículum personalizado del autor, que no se detalla.
- **Modelo experimental**: con 23 descargas y 1 like, no hay evidencia comunitaria de robustez ni de mantenimiento continuado.
- **Dependencia de código remoto**: requiere `trust_remote_code=True` y el paquete `janus`, lo que implica ejecutar código del autor y añade superficie de riesgo en entornos de producción.
- **Generación de imágenes autorregresiva**: la generación de imágenes token a token es lenta y puede producir artefactos; no se documenta calidad (FID, CLIP score) ni límites de resolución.
- **Tamaño del repositorio**: 49,7 GB para un modelo de 2,1 mil millones de parámetros indica que el repositorio incluye múltiples artefactos; conviene revisar qué ficheros se descargan antes de desplegar.
- **Sin benchmarks**: la ausencia total de métricas impide comparar objetivamente con el modelo base o con alternativas.

## Enlaces

- Hugging Face: https://huggingface.co/kiel2/Kiel-2.1-Omni
- Modelo base: https://huggingface.co/deepseek-ai/Janus-Pro-1B
- Repositorio Janus (DeepSeek): no se proporciona enlace en la información disponible
- Paper de Janus-Pro: no se proporciona enlace en la información disponible
- Blog o demo: no disponible
