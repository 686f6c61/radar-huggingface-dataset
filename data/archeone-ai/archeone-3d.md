# ArcheOne-AI/ArcheOne-3D

## Resumen

ArcheOne-3D es un modelo multimodal de lenguaje y visión (image-text-to-text) desarrollado por ArcheOne AI en colaboración con la Huazhong University of Science and Technology, especializado en grounding 3D monocular a partir de instrucciones libres. Dado un RGB monoculo, opcionalmente un mapa de profundidad registrado y las intrínsecas de cámara, el modelo predice cajas 3D métricas (9 grados de libertad) para los objetos referidos, unificando en un único modelo autorregresivo lenguaje, observación RGB, profundidad opcional y prompts 2D.

El modelo parte de Qwen/Qwen3.5-4B como base y se ha afinado con ms-swift para tareas de comprensión 3D, grounding 3D, detección de objetos 3D y estimación de profundidad, con aplicaciones orientadas a IA encarnada (embodied AI) y robótica. Acepta cuatro modalidades de prompt: caja 2D en píxeles, punto 2D, etiqueta de categoría y lenguaje natural, y devuelve un array tipo JSON con una entrada por objeto referido que incluye etiqueta y caja `[x, y, z, w, h, l, roll, pitch, yaw]` en metros y ángulos de Euler normalizados por π.

Su relevancia actual radica en que propone una interfaz unificada para grounding 3D "in the wild" sin necesidad de pipelines específicos por tarea, con licencia Apache 2.0 y pesos en safetensors, lo que facilita su integración en sistemas robóticos y de percepción 3D.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (vision-language) basado en Qwen3.5-4B, con codificador visual y decodificador autorregresivo; detalles internos no disponibles |
| Parametros totales | No disponible (el recuento de parámetros de la model card no está verificado) |
| Parametros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos publicados en safetensors; no se listan cuantizaciones oficiales) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (tamaño del repo: 11,0 GB) |

## Arquitectura y entrenamiento

ArcheOne-3D es un modelo multimodal autorregresivo construido sobre Qwen/Qwen3.5-4B y ajustado mediante ms-swift. La arquitectura combina un codificador visual que procesa la imagen RGB (y, opcionalmente, un mapa de profundidad registrado) con el decodificador de lenguaje del modelo base, de forma que la salida se genera como una secuencia textual estructurada tipo JSON que codifica las cajas 3D. El pipeline de inferencia requiere además el checkpoint WildCamera para estimar las intrínsecas de cámara cuando el usuario no las proporciona, lo que indica que el modelo asume una calibración aproximada o estimada en el caso monocular.

No se dispone en la información proporcionada de datos sobre el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de RLHF o DPO. Tampoco se detallan innovaciones técnicas específicas más allá de la unificación de modalidades de prompt (caja 2D, punto 2D, categoría y lenguaje natural) en una única interfaz autorregresiva y de la representación de la caja 3D como 9-DoF con ángulos de Euler normalizados. El modelo está asociado a dos referencias arXiv (2612.19038 y 2604.08626) que presumiblemente documentan el método y los datos, pero su contenido no está incluido en la información disponible.

## Capacidades

- Grounding 3D monocular a partir de instrucciones en lenguaje natural, etiquetas de categoría, cajas 2D o puntos 2D.
- Predicción de cajas 3D métricas con 9 grados de libertad: centro (x, y, z) en metros en el sistema de coordenadas de la cámara, dimensiones (w, h, l) en metros y orientación (roll, pitch, yaw) normalizada por π.
- Comprensión 3D de escenas y detección de objetos 3D en imágenes RGB, con soporte opcional de mapas de profundidad en milímetros.
- Estimación de profundidad como capacidad declarada en las etiquetas del modelo.
- Salida estructurada tipo JSON con una entrada por objeto referido, incluyendo etiqueta de categoría o descripción.
- Soporte de conversación multimodal (pipeline image-text-to-text, etiqueta conversational).
- Capacidades multilingües limitadas al inglés según la model card.
- No se documenta soporte de tool calling, function calling ni modos de razonamiento extendido (thinking) en la información disponible.

## Casos de uso

- Robótica de manipulación: el modelo recibe la imagen de la cámara del robot y una instrucción como "la taza roja sobre la mesa" y devuelve la caja 3D métrica del objeto en el sistema de coordenadas de la cámara, lo que permite calcular puntos de agarre y planificar la aproximación sin pipelines de percepción específicos.
- Navegación de agentes encarnados: a partir de una etiqueta de categoría (por ejemplo, "silla") el modelo localiza todos los obstáculos o puntos de interés de esa clase en 3D, útil para planificación de trayectorias y evitación de colisiones en interiores.
- Anotación automática de datasets 3D: dado un conjunto de imágenes RGB con cajas 2D o puntos anotados, el modelo eleva esas referencias a cajas 3D métricas, acelerando la creación de ground truth para percepción 3D y robótica.
- Realidad aumentada y mixta: con la imagen de la cámara del dispositivo y un punto o caja 2D seleccionada por el usuario, el modelo estima la pose y dimensiones 3D del objeto para anclar contenido virtual de forma coherente con la escena.
- Análisis de escenas en automoción o logística: detección de objetos 3D (por ejemplo, "caja", "palé", "persona") con dimensiones métricas para estimación de distancias y volúmenes en entornos monóculares donde no hay LiDAR.
- Asistentes visuales interactivos: el modelo gestiona prompts conversacionales en inglés sobre una imagen y responde con localizaciones 3D, adecuado para interfaces donde el usuario señala un objeto y pregunta por su tamaño o posición real.
- Evaluación de profundidad y reconstrucción asistida: al aceptar mapas de profundidad opcionales en milímetros, puede refinar el grounding 3D en escenas donde ya existe una estimación de profundidad monocular o de sensor, mejorando la precisión métrica.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial. Como referencia orientativa, el repositorio ocupa 11,0 GB en safetensors, lo que sugiere que la inferencia en precisión nativa requiere del orden de 10-12 GB de VRAM solo para pesos, más memoria para el codificador visual, el mapa de profundidad opcional y el contexto; no obstante, el autor no publica cifras verificadas y el recuento de parámetros no está confirmado.
- GPU recomendadas: no especificadas por el autor. Por el tamaño del checkpoint, GPUs de 24 GB o más (RTX 4090, A6000, L40S, A100, H100) son las candidatas razonables para precisión nativa; GPUs de 16 GB podrían requerir cuantización no oficial.
- Cabe en GPU de consumo: probablemente en RTX 4090 (24 GB) en precisión nativa; en GPUs de 16 GB o menos solo con cuantización, que no está publicada oficialmente.
- Opciones de despliegue: el pipeline oficial se distribuye mediante el repositorio GitHub con integración sobre ms-swift y Python 3.12; requiere además el checkpoint WildCamera para estimar intrínsecas. No se documentan integraciones oficiales con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones detalladas de modelos comparables en la información proporcionada, por lo que la comparativa cuantitativa no está disponible. Como referencia estructural, el modelo se apoya en Qwen/Qwen3.5-4B (mismo backbone, licencia y disponibilidad pública en Hugging Face), pero no se conocen resultados que permitan comparar rendimiento en grounding 3D frente a alternativas.

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ArcheOne-3D | No disponible | No disponible | Grounding 3D monocular multimodal | Apache 2.0 | Hugging Face (ArcheOne-AI/ArcheOne-3D) |
| Qwen/Qwen3.5-4B (base) | No disponible | No disponible | Modelo base multimodal | No disponible en esta ficha | Hugging Face |
| Alternativas de grounding 3D | No disponible | No disponible | Grounding 3D | No disponible | No disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la información disponible; al estar entrenado principalmente en inglés y en escenas "in the wild", puede presentar sesgos de dominio en categorías de objetos y entornos poco representados.
- Riesgo de alucinación: como modelo generativo autorregresivo, puede producir cajas 3D o etiquetas plausibles pero incorrectas, especialmente en oclusiones, objetos pequeños o prompts ambiguos; se recomienda validación con profundidad o intrínsecas cuando estén disponibles.
- Limitaciones de contexto e idioma: solo se declara soporte de inglés; no se especifica la longitud de contexto, lo que impide garantizar el manejo de conversaciones largas o múltiples objetos en una misma consulta.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificación y redistribución con las obligaciones habituales de atribución y aviso de licencia; el checkpoint WildCamera y las dependencias del repositorio pueden tener licencias propias que deben revisarse por separado.
- Caveats para producción: el pipeline oficial depende de ms-swift y Python 3.12, y requiere estimar intrínsecas de cámara con WildCamera si el usuario no las aporta, lo que añade una dependencia externa y una fuente potencial de error métrico. No hay cuantizaciones oficiales publicadas ni integraciones documentadas con servidores de inferencia estándar (vLLM, TGI, llama.cpp), lo que complica el despliegue a escala. El recuento de parámetros no está verificado y el modelo tiene un historial muy reciente (creado en diciembre de 2026) con pocas descargas y likes, por lo que la validación comunitaria es escasa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ArcheOne-AI/ArcheOne-3D
- Página del proyecto: https://archeone-ai.github.io/ArcheOne-3D
- Paper arXiv: https://arxiv.org/abs/2612.19038v1
- Repositorio de código: https://github.com/ArcheOne-AI/ArcheOne-3D
- Dataset (próximamente): https://huggingface.co/datasets/ArcheOne-AI/ArcheOne-3D-Data
- Benchmark: https://huggingface.co/datasets/ArcheOne-AI/ArcheOne-3D-Bench
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
