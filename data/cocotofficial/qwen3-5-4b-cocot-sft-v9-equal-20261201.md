# cocotofficial/Qwen3.5-4B-CoCoT-SFT-v9-equal-20261201

## Resumen

Qwen3.5-4B-CoCoT-SFT-v9-equal-20261201 es un ajuste fino supervisado (SFT) del modelo base Qwen/Qwen3.5-4B, publicado por el usuario cocotofficial en Hugging Face. El modelo está especializado en una tarea muy concreta: a partir de una pregunta, una pista, una lista de nombres de objetos y una o más imágenes de referencia, genera razonamiento y código de escenas Three.js (la librería JavaScript de renderizado 3D). No se trata, por tanto, de un modelo de propósito general, sino de un checkpoint de investigación orientado a la generación de escenas 3D a partir de entradas multimodales.

El checkpoint corresponde a la época 4 (paso global 140) de un entrenamiento de ajuste fino supervisado sobre el dataset cocotofficial/mmsi-hss-qwen4max-threejs-sft-v9. Durante el entrenamiento, la pérdida se calculó únicamente sobre el razonamiento y el código Three.js generados por el asistente, enmascarando los tokens del prompt. El modelo conserva la arquitectura multimodal del Qwen3.5-4B original, con pipeline image-text-to-text, y un total de 5.174.964.736 parámetros según los pesos en safetensors.

La relevancia de esta ficha es doble: por un lado, documenta un caso de especialización vertical de un modelo multimodal de tamano medio (4B nominales, ~5,17B reales) hacia la síntesis de escenas 3D; por otro, advierte de que se trata de un artefacto con cero descargas y cero likes, licencia no declarada y sin datos de benchmarks publicados, lo que lo sitúa en la categoría de checkpoint experimental más que de modelo listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text) derivada de Qwen3.5-4B; tipo exacto no disponible |
| Parametros totales | 5.174.964.736 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; no se documentan variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-4B, un transformer multimodal con capacidad de procesar imagen y texto (pipeline image-text-to-text). Sobre esa base se aplicó un ajuste fino supervisado con el dataset cocotofficial/mmsi-hss-qwen4max-threejs-sft-v9, cuyo objetivo es mapear la tupla (pregunta, pista, nombres de objetos, imágenes de referencia) a una secuencia de razonamiento seguida de código Three.js que construya la escena descrita. El checkpoint publicado corresponde a la época 4, paso global 140.

Un detalle técnico relevante es la estrategia de enmascaramiento de pérdida: solo se calculó la pérdida sobre los tokens generados por el asistente (razonamiento y código Three.js), mientras que los tokens del prompt quedaron enmascarados. Esta práctica es habitual en SFT instructivo y evita que el modelo aprenda a reproducir las entradas. No se documentan en la información disponible el número de tokens de entrenamiento, la composición del dataset, ni si hubo etapas de RLHF o DPO posteriores. Tampoco se especifican innovaciones como decodificación especulativa o atención lineal.

## Capacidades

- Generación de razonamiento explícito previo a la respuesta (el modelo produce una cadena de razonamiento y después el código).
- Generación de código Three.js para construir escenas 3D a partir de descripciones.
- Procesamiento multimodal de entrada: acepta una o más imágenes de referencia junto con texto.
- Condicionamiento por pista y por lista de nombres de objetos, lo que permite guiar la generación hacia elementos concretos.
- Comprensión de instrucciones en formato conversacional (tag conversational).
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no documentado; el razonamiento es de un solo turno orientado a la generación de código.
- Capacidades multilingües: no disponibles.
- Capacidades especiales: no se documentan modos de pensamiento extendido, visión adicional ni audio más allá del pipeline image-text-to-text heredado.

## Casos de uso

- Generación automática de escenas 3D para prototipado: a partir de una imagen de referencia y una descripción textual, el modelo produce código Three.js que recrea la escena, lo que acelera la creación de maquetas en herramientas de diseño y videojuegos.
- Asistente de autoría en editores 3D basados en web: integrado en un editor Three.js, el modelo puede traducir instrucciones en lenguaje natural ("coloca una mesa junto a la ventana") en código que modifica la escena, gracias a su entrenamiento específico en esta librería.
- Educación en programación gráfica: el modelo genera razonamiento paso a paso junto al código, lo que lo hace útil como tutor que explica cómo construir geometrías, materiales e iluminación en Three.js.
- Reconstrucción de escenas a partir de fotografías: dado que acepta una o más imágenes de referencia, puede emplearse para generar una aproximación 3D de una habitación o un objeto fotografiado, útil en tareas de documentación o previsualización.
- Generación de contenido para demos web: equipos que necesitan escenas 3D ligeras para páginas web pueden usar el modelo para producir el código Three.js de forma rápida y revisarlo después.
- Investigación en SFT multimodal: el checkpoint sirve como referencia para estudiar el efecto del enmascaramiento de pérdida y del condicionamiento por imágenes en tareas de generación de código estructurado.
- Automatización de pruebas de renderizado: el código generado puede alimentar suites de pruebas que verifiquen la correcta construcción de escenas a partir de especificaciones textuales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con 5.174.964.736 parámetros, en precisión completa (fp32) se requieren aproximadamente 20,7 GB solo para pesos; en bf16/fp16, unos 10,3 GB; en cuantización de 8 bits, alrededor de 5,2 GB; en 4 bits, unos 2,6 GB (estimaciones teóricas, sin contar caché KV ni overhead).
- GPU recomendadas: para bf16, una GPU con 16-24 GB (RTX 4090, A10G, L4) es suficiente; para fp32, se necesita una A100 40 GB o superior. Para cuantización de 4-8 bits, una RTX 3060 de 12 GB o una RTX 4060 Ti de 16 GB pueden ser suficientes.
- Cabe en GPU de consumo: sí, en cuantización de 4 u 8 bits en tarjetas con 8-16 GB; en bf16 requiere al menos 12-16 GB.
- Opciones de despliegue: transformers (librería declarada), endpoints compatibles (tag endpoints_compatible); vLLM, llama.cpp, Ollama y TGI no están documentados para este checkpoint.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Entrada multimodal | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.5-4B-CoCoT-SFT-v9-equal | 5,17B | no disponible | Sí (image-text-to-text) | no disponible | Hugging Face (0 descargas) |
| Qwen/Qwen3.5-4B (base) | ~4B nominales | no disponible | Sí | no disponible en esta ficha | Hugging Face |
| Alternativas de generación de código 3D | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de información sobre modelos comparables especializados en generación de código Three.js, por lo que la comparativa se limita al modelo base y queda incompleta en el resto de dimensiones.

## Limitaciones y advertencias

- Licencia no declarada: no se especifica la licencia, por lo que el uso comercial queda sin garantías jurídicas hasta que el autor la defina.
- Idiomas no documentados: se desconoce si el ajuste fino conserva las capacidades multilingües del modelo base o las ha degradado hacia el inglés.
- Especialización estrecha: el entrenamiento se centra en la generación de código Three.js condicionada por imágenes; el rendimiento en tareas generales puede haberse deteriorado respecto al modelo base.
- Riesgo de alucinación: como todo modelo generativo, puede producir código Three.js sintácticamente plausible pero incorrecto o referencias a APIs inexistentes; requiere validación y ejecución de pruebas.
- Sesgos: no se documentan análisis de sesgos; al tratarse de un ajuste fino sobre un dataset específico, pueden persistir los sesgos del modelo base y los del dataset de entrenamiento.
- Sin benchmarks: no hay métricas publicadas que permitan evaluar su calidad objetiva frente a alternativas.
- Madurez: cero descargas y cero likes en el momento de la consulta, sin señales de validación por parte de la comunidad.
- Contexto desconocido: no se documenta la longitud de contexto, lo que impide planificar su uso en escenarios con entradas largas.
- Restricciones de producción: al ser un checkpoint de época 4 de un entrenamiento, no se garantiza que sea el mejor punto de control de la serie.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cocotofficial/Qwen3.5-4B-CoCoT-SFT-v9-equal-20261201
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Dataset de entrenamiento: https://huggingface.co/datasets/cocotofficial/mmsi-hss-qwen4max-threejs-sft-v9
- Three.js (librería objetivo): https://threejs.org
