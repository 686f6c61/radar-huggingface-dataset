# kerasformers/qwen3.5-2b

## Resumen

`kerasformers/qwen3.5-2b` es una conversión a Keras 3 del modelo `Qwen/Qwen3.5-2B` de Alibaba, publicada por el usuario kerasformers dentro del proyecto ZeroModels. No se trata de un modelo entrenado desde cero, sino de una reimplementación de los pesos originales en una única base de código Keras que se ejecuta sin modificaciones sobre TensorFlow, PyTorch o JAX. El objetivo es ofrecer una vía de inferencia portable y agnóstica de framework para un VLM de 2.000 millones de parámetros.

El modelo subyacente es nativo multimodal: combina una torre de visión heredada de Qwen3-VL con un decodificador de texto denso que mezcla capas Gated-DeltaNet (atención lineal) y capas de atención completa con compuertas. Los pesos se almacenan en bfloat16 y el repositorio ocupa 4,4 GB. La licencia es Apache 2.0.

Su relevancia es acotada pero concreta: para equipos que trabajan en el ecosistema Keras o que necesitan alternar entre backends sin reescribir código, esta conversión evita depender de `transformers` y permite cargar el modelo completo (visión + texto) o solo el decodificador de lenguaje mediante dos clases distintas. El número de descargas (14) y de likes (0) indica una adopción muy temprana y escasa validación comunitaria.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VLM: torre de visión Qwen3-VL + decodificador de texto híbrido Gated-DeltaNet / atención completa con compuertas |
| Parametros totales | 2.000 millones (2B, según el nombre del modelo base) |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en bfloat16) |
| Idiomas soportados | inglés (declarado en la model card); el resto, no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | pesos Keras 3 en bfloat16, cargados vía `zeromodels` (no safetensors ni GGUF) |

## Arquitectura y entrenamiento

La arquitectura del modelo base combina dos componentes. Por un lado, una torre de visión tomada de Qwen3-VL que proyecta las imágenes a tokens compatibles con el decodificador. Por otro, un decodificador de lenguaje denso que alterna capas Gated-DeltaNet, un mecanismo de atención lineal con estado recurrente, y capas de atención completa con compuertas. Esta hibridación busca reducir el coste computacional en secuencias largas manteniendo la capacidad de atención global donde aporta valor. El modelo es denso, no MoE, por lo que todos los parámetros se activan en cada token.

No se dispone de información sobre el volumen de tokens de entrenamiento, la composición del dataset, ni si hubo fases de RLHF o DPO; la model card de esta conversión remite a la del modelo original sin detallarlo. La contribución técnica de este repositorio no es el entrenamiento, sino la conversión: una implementación única en Keras 3 que expone dos clases, `Qwen3_5ConditionalGenerate` (VLM completo, imagen y texto) y `Qwen3_5TextGenerate` (solo el decodificador, descartando la torre de visión, equivalente a `Qwen3_5ForCausalLM` en transformers).

## Capacidades

- Generación de texto autoregresiva en inglés.
- Comprensión de imágenes y respuesta en lenguaje natural (image-text-to-text): descripción, respuesta a preguntas sobre la imagen.
- Conversación multimodal con estructura de roles (`user`, contenido mixto imagen + texto).
- Carga selectiva como modelo de lenguaje puro mediante `Qwen3_5TextGenerate`, sin coste de memoria de la torre de visión.
- Ejecución intercambiable en tres backends (TensorFlow, PyTorch, JAX) cambiando la variable `KERAS_BACKEND`.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: solo inglés declarado.
- Capacidades especiales (thinking mode, audio): no disponible.

## Casos de uso

- Descripción automática de imágenes en pipelines de catalogación: el modelo recibe una imagen y un prompt de texto y devuelve una descripción en una frase, adecuado para etiquetar lotes de imágenes en un CMS o archivo digital.
- Respuesta a preguntas visuales en herramientas internas: integración en un asistente que recibe capturas de pantalla o documentos escaneados y responde preguntas concretas sobre su contenido.
- Prototipado rápido en Keras: equipos que ya trabajan con Keras 3 pueden validar un flujo multimodal sin introducir `transformers` en su stack, cambiando de backend según el hardware disponible.
- Evaluación comparativa entre backends: al ejecutar el mismo código en JAX, PyTorch y TensorFlow, sirve para medir latencia y consumo de memoria de cada backend sobre el mismo modelo y los mismos pesos.
- Generación de texto ligera en entornos con recursos limitados: con 2B parámetros en bfloat16, el decodificador solo (`Qwen3_5TextGenerate`) es viable en una GPU de consumo para tareas de completado y resumen en inglés.
- Base para ajuste fino experimental: al ser una conversión Keras con licencia Apache 2.0, puede servir como punto de partida para experimentos de fine-tuning en el ecosistema Keras, aunque no se documenta soporte de entrenamiento en esta ficha.
- Filtrado y moderación de contenido visual: clasificación y descripción de imágenes entrantes antes de publicarlas, usando la salida textual del modelo como señal para reglas posteriores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con pesos en bfloat16 y 2B parámetros, el modelo completo requiere del orden de 4-5 GB solo para pesos, más memoria para activaciones y caché KV; el repositorio ocupa 4,4 GB. Para el decodificador solo, la cifra baja al eliminar la torre de visión, aunque no se especifica cuánto.
- GPU recomendadas: no disponible en la información proporcionada; por tamaño, una GPU con 8 GB o más de VRAM debería alojar el modelo completo en bfloat16, y 16 GB o más deja margen para lotes mayores.
- GPU de consumo: previsiblemente sí en tarjetas con 8 GB o más (RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070 en adelante), aunque no hay confirmación del autor.
- Opciones de despliegue: la vía documentada es la librería `zeromodels` sobre Keras 3 con backend TensorFlow, PyTorch o JAX. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI, y al no publicarse pesos en GGUF ni safetensors, esas rutas no están disponibles directamente.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Modalidad | Licencia | Formato de pesos |
|---|---|---|---|---|---|
| kerasformers/qwen3.5-2b | 2B | no disponible | imagen + texto | Apache 2.0 | Keras 3 (bfloat16) |
| Qwen/Qwen3.5-2B (original) | 2B | no disponible | imagen + texto | Apache 2.0 | safetensors (formato transformers) |
| Qwen2.5-VL-3B (referencia de la familia) | 3B | no disponible en esta ficha | imagen + texto | Apache 2.0 | safetensors |

La diferencia principal frente al modelo original no está en capacidades ni en rendimiento, sino en el runtime: esta conversión prioriza portabilidad entre backends Keras a costa de perder compatibilidad con el ecosistema `transformers`, vLLM y las herramientas de cuantización estándar. Frente a alternativas de tamaño similar de la familia Qwen, la comparación cuantitativa no puede establecerse sin benchmarks publicados.

## Limitaciones y advertencias

- No es un modelo entrenado por el autor del repositorio: cualquier sesgo, alucinación o limitación proviene del `Qwen/Qwen3.5-2B` original y debe consultarse en su model card.
- Solo se declara inglés como idioma soportado; el rendimiento en castellano no está documentado y previsiblemente será inferior.
- Riesgo de alucinación inherente a un modelo de 2B parámetros, especialmente en tareas de razonamiento o en descripciones de imágenes con detalles finos.
- Adopción prácticamente nula (14 descargas, 0 likes) y última actualización en septiembre de 2026: no hay validación comunitaria de la fidelidad de la conversión respecto a los pesos originales.
- Almacenamiento en bfloat16 sin cuantizaciones publicadas: no hay pesos GGUF ni versiones de 4 u 8 bits, lo que limita el despliegue en hardware modesto.
- Dependencia de la librería `zeromodels` y de Keras 3: no funciona con el stack estándar de `transformers`, vLLM, llama.cpp u Ollama, lo que reduce las opciones de integración en producción.
- La longitud de contexto no está especificada en la información disponible, un dato crítico para planificar cargas de trabajo.
- Licencia Apache 2.0 permite uso comercial, pero conviene verificar los términos del modelo base y de la torre de visión Qwen3-VL en sus repositorios originales.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/kerasformers/qwen3.5-2b
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Repositorio GitHub de ZeroModels: https://github.com/IMvision12/ZeroModels
- Documentación de Qwen3.5 en ZeroModels: https://imvision12.github.io/ZeroModels/qwen3_5/
- Colección de modelos Qwen3.5 en Hugging Face: https://huggingface.co/collections/zeromodels/qwen35-6a8eae1cbe71158a012768e2
