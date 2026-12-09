# CMSManhattan/JiRackDeltaNetTokenizer

## Resumen

JiRack Precision es un tokenizer publicado por CMSManhattan (Konstantin Vladimirovich Grabko) bajo el identificador `CMSManhattan/JiRackDeltaNetTokenizer`. No es un modelo de lenguaje completo, sino un vocabulario BPE de nivel de byte diseñado para ser compatible con la familia Qwen 3.8 y con variantes derivadas de DeepSeek R1. Su propósito declarado es ampliar el vocabulario estándar con tokens especiales para tool calling, etiquetas de razonamiento, marcadores FIM (fill-in-the-middle) para código, etiquetas de robótica y embodiment, y etiquetas de enrutamiento RAG para sistemas MoE.

El activo diferencial es el conjunto de tokens de routing (`__SCIENCE__`, `__CODING__`, `__ROBOTICS__`, entre otros) y el conjunto de tokens de control robótico (`<|joint_start|>`, `<|trajectory_end|>`, `<|gripper|>`, `<|emergency_stop|>`), que permiten señalar explícitamente dominio o acción física en la secuencia de entrada. La model card lo presenta como una pieza para construir modelos financieros soberanos y para pipelines de robótica humanoide, aunque el repositorio no incluye pesos ni código de entrenamiento.

El tamaño del repositorio es de 0,0 GB y las descargas registradas son 29, lo que sugiere un artefacto de vocabulario de pequeño tamaño y una adopción muy limitada. Es relevante ahora como ejemplo de tokenizer verticalizado por dominio, pero conviene tratarlo con cautela: la información técnica disponible es escasa y proviene casi exclusivamente de la model card del autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Tokenizer BPE de nivel de byte (byte-level BPE), con formato de chat ChatML |
| Parametros totales | no disponible (no es un modelo de pesos; es un vocabulario) |
| Parametros activos | no disponible (no aplica) |
| Longitud de contexto | no disponible (el autor recomienda inicializar con 4K y escalar a 8K en el modelo que lo use) |
| Tipos de cuantizacion | no disponible (no aplica a un tokenizer) |
| Idiomas soportados | multilingüe (declarado como `multilingual`, sin lista de idiomas) |
| Licencia | MIT |
| Formato de pesos | no disponible; el repositorio contiene artefactos de tokenizer (tamaño 0,0 GB) |
| Tamano de vocabulario | 248191 tokens |
| `pad_token_id` | 248044 |
| `eos_token_id` | 248046 |
| Compatibilidad declarada | Qwen 3.8, Qwen 2.5, DeepSeek R1 |
| Pipeline en Hugging Face | robotics |

## Arquitectura y entrenamiento

El artefacto es un tokenizer de nivel de byte con segmentación BPE, alineado con el esquema de chat ChatML. La model card indica que es compatible con Qwen 3.8 y con tokenizers basados en DeepSeek R1, y que incorpora marcadores FIM (`<|fim_prefix|>`, `<|fim_middle|>`, `<|fim_suffix|>`) procedentes de datasets de Microsoft, además de tokens de control para tool calling (`<|tool_call_start|>`, `<|tool_result_end|>`, etc.), etiquetas de razonamiento al estilo DeepSeek y tokens multimodales (`<|image|>`, `<|video|>`, `<|sound|>`, `<|voice|>`).

La innovación declarada es doble. Por un lado, el enrutamiento a nivel de tokenizer: los tokens `__CODING__`, `__MEDICINE__`, `__ROBOTICS__` o `__BANKING__` permitirían dirigir la consulta a un experto concreto de un sistema MoE sin inyectar esquemas en el contexto, lo que según el autor reduce latencia y consumo de tokens. Por otro lado, el conjunto de etiquetas de robótica y embodiment, pensado para representar articulaciones, trayectorias, sensores (IMU, lidar, cámara, profundidad) y comandos de actuador (servo, motor, gripper, parada de emergencia).

No se especifican datos de entrenamiento: no hay número de tokens, composición del corpus, ni mención a RLHF, DPO o ajuste por preferencias. La model card afirma que se necesitan 100k ejemplos para adaptar completamente las capacidades de routing a un modelo de enrutamiento RAG, pero no aporta detalles sobre cómo se construyó el vocabulario ni sobre el proceso de fusión de tokens.

## Capacidades

- Tokenización multilingüe con vocabulario de 248191 entradas.
- Soporte nativo de tool calling mediante tokens de control dedicados para inicio y fin de llamada y de resultado.
- Marcadores FIM para tareas de código (autocompletado y relleno intermedio), orientados a datasets tipo The Stack, StarCoder y NextCoder.
- Etiquetas de razonamiento compatibles con el estilo de DeepSeek R1 y con etiquetas think.
- Tokens de enrutamiento por dominio para arquitecturas MoE y pipelines RAG (ciencia, código por lenguaje, medicina, banca, robótica, etc.).
- Etiquetas de robótica y embodiment: articulaciones, trayectorias, pose, velocidad, fuerza, par, gripper, navegación, obstáculos, waypoints, colisión, calibración y parada de emergencia.
- Tokens multimodales para imagen, vídeo, sonido y voz.
- Etiquetas de estado emocional del usuario (`<|mood_happy|>`, `<|mood_sad|>`, etc.).
- Formato de conversación ChatML.

## Casos de uso

- Enrutamiento de consultas en un sistema MoE: los tokens `__CODING__`, `__MEDICINE__` o `__BANKING__` permiten etiquetar la consulta antes de pasarla al experto correspondiente, evitando inyectar descripciones de dominio en el prompt y ahorrando contexto.
- Tool calling de baja latencia: al reservar tokens dedicados para llamada y resultado, el parser del orquestador puede extraer la llamada de forma determinista sin expresiones regulares frágiles sobre texto libre.
- Autocompletado de código en IDE: los marcadores FIM permiten construir prompts de relleno intermedio sobre corpus tipo The Stack, adecuados para asistentes de código integrados en editores.
- Control de robots manipuladores: las etiquetas `<|joint_start|>`, `<|grasp|>`, `<|release|>` y `<|emergency_stop|>` permiten serializar comandos y estados en un formato que el modelo puede aprender a generar y a interpretar.
- Telemetría y registro estructurado en robótica: tokens como `<|imu|>`, `<|lidar|>`, `<|depth|>` o `<|control_loop|>` facilitan concatenar lecturas de sensores y bucles de control en una única secuencia tokenizada.
- Modelos financieros internos: la model card propone usar el tokenizer junto con datasets propios para entrenar modelos soberanos en banca y fintech, manteniendo los datos dentro de la institución.
- Clasificación de dominios en pipelines RAG: los tokens de routing pueden emplearse como etiquetas supervisadas para entrenar un clasificador de consultas o para condicionar la recuperación documental.
- Etiquetado de diálogo con estado emocional: los tokens de mood permiten anotar turnos de conversación para análisis de satisfacción o para ajustar la respuesta del asistente.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Al ser un tokenizer y no un modelo de pesos, no requiere VRAM ni GPU para su uso directo; el coste computacional es despreciable frente a la inferencia del modelo que lo emplee.
- El repositorio ocupa 0,0 GB, por lo que cabe en cualquier entorno, incluidos contenedores ligeros y dispositivos embebidos.
- GPU recomendadas: no aplica al tokenizer; para el modelo base compatible (Qwen 3.8 o DeepSeek R1) habría que consultar los requisitos de dicho modelo, no disponibles en esta información.
- Despliegue: puede cargarse con las librerías `tokenizers` o `transformers` de Hugging Face; la integración con vLLM, llama.cpp, Ollama o TGI dependerá de si el modelo base acepta el vocabulario redimensionado.
- Latencia y throughput: no disponibles; dependen enteramente del modelo base y del backend de inferencia.

## Comparativa con modelos similares

| Tokenizer | Tamano de vocabulario | Tokens de tool calling | Tokens de routing | Tokens de robotica | Licencia |
|---|---|---|---|---|---|
| JiRackDeltaNetTokenizer | 248191 | Si | Si | Si | MIT |
| Tokenizer de Qwen 2.5 | no disponible en esta informacion | no disponible | No | No | Apache 2.0 (segun modelo base) |
| Tokenizer de DeepSeek R1 | no disponible en esta informacion | no disponible | No | No | MIT (segun modelo base) |
| Tokenizer de Llama 3 | no disponible en esta informacion | No | No | No | Licencia comunitaria Llama |

La comparación se limita a rasgos estructurales porque no se dispone de métricas de compresión, fertilidad ni cobertura multilingüe para ninguno de los tokenizers citados en la información proporcionada.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto por sí mismo y requiere un modelo base compatible con el vocabulario redimensionado.
- La compatibilidad con Qwen 3.8 y DeepSeek R1 se declara en la model card, pero no se aportan scripts de verificación ni pruebas de que el vocabulario funcione sin reentrenamiento.
- El autor indica que se necesitan 100k ejemplos para adaptar las capacidades de routing, lo que implica que los tokens de dominio no aportan valor por sí solos.
- La model card mezcla propuestas comerciales (suscripción, precio fijo para fintech) con especificaciones técnicas, lo que dificulta distinguir qué está implementado y qué es una hoja de ruta.
- No hay información sobre sesgos, tasas de alucinación ni evaluación de calidad del vocabulario.
- El número de descargas (29) y de likes (0) es muy bajo, sin señales de adopción ni de mantenimiento por parte de terceros.
- La licencia MIT permite uso comercial, pero no cubre los datos de entrenamiento del modelo base con el que se combine el tokenizer.
- Los tokens de robótica y de estado emocional no tienen una especificación formal de formato ni de semántica más allá del nombre, lo que puede generar interpretaciones inconsistentes entre implementaciones.
- No se especifica qué idiomas cubre realmente el vocabulario multilingüe ni su cobertura por familia lingüística.

## Enlaces

- Hugging Face: https://huggingface.co/CMSManhattan/JiRackDeltaNetTokenizer
- Sitio oficial: http://www.cmsmanhattan.com
- Proyecto ROBOS: https://github.com/cmsmanhattan/ROBOS
- Tiangong (plataforma robótica citada): https://english.www.gov.cn/english.www.gov.cn/news/202411/13/content_WS673406e2c6d0868f4e8ece33.html
- Unitree G1: https://a.co/d/0e4A8YVc
- LimX Oli: https://www.limxdynamics.com/en/products/oli
- UBTech Robotics: https://www.ubtrobot.com/en/
- X-Humanoid: https://www.x-humanoid.com/detail/hskw.html
- Arrow Air Quiver (dron): https://arrowair.com/quiver/
