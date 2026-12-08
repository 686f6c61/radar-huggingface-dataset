# ikppramesh/irx-2

## Resumen

IRx-2 es un modelo de lenguaje de tipo chat, ajustado mediante LoRA sobre una base de la familia Qwen 3.5 y empaquetado en formato MLX para ejecución local en dispositivos Apple. Lo desarrolla el usuario independiente ikppramesh dentro de la familia IRx, una colección de cuatro asistentes conversacionales offline (IRx-mini, IRx-1, IRx-2 e IRx-2 Pro) cuyo objetivo es ofrecer respuestas de calidad razonable sin conexión a internet, sin cuentas de usuario y sin enviar datos fuera del dispositivo. IRx-2 se posiciona como la opción intermedia recomendada de la familia, con aproximadamente 2,7 GB de descarga y pensada para equipos con 8 GB de RAM o más.

El modelo cuenta con 4.205.751.296 parámetros totales según los pesos en safetensors, aunque el repositorio ocupa 7,1 GB, lo que sugiere pesos almacenados en precisión superior a la cuantización de 4 bits indicada en las etiquetas. La arquitectura subyacente es la de Qwen 3.5, un transformer denso, sobre el que se aplica un ajuste LoRA orientado a conversación, razonamiento paso a paso y resolución de problemas matemáticos y de la vida cotidiana. La licencia es Apache 2.0, lo que permite uso comercial sin restricciones adicionales.

Su relevancia actual radica en el nicho de asistentes privados en dispositivo: frente a servicios alojados en la nube, IRx-2 prioriza la confidencialidad y la disponibilidad sin red, a costa de renunciar a la capacidad de razonamiento de modelos de escala frontera. El autor publica reconstrucciones semanales con verificación de comportamiento y una plantilla de chat integrada que desactiva el modo de razonamiento extendido por defecto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso basado en Qwen 3.5, con ajuste LoRA |
| Parametros totales | 4.205.751.296 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4 bits (etiqueta del repositorio); build GGUF disponible en repositorio separado |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX); GGUF en irx-2-GGUF |

## Arquitectura y entrenamiento

IRx-2 parte de una base Qwen 3.5, un transformer denso de aproximadamente 4.200 millones de parámetros, y se ajusta mediante LoRA para especializarlo en conversación asistencial. El autor no detalla el número de tokens de entrenamiento ni la composición completa del dataset. La información publicada indica que la versión del 4 de noviembre de 2026 incorpora aproximadamente 450 soluciones nuevas de problemas matemáticos y de enunciado verbal, verificadas contra la respuesta correcta antes de incluirlas y descartando las incorrectas, y alrededor de 525 ejemplos nuevos de asistencia cotidiana (exámenes, entrevistas, mensajes familiares, presupuestos, agricultura y salud). No se menciona el uso de RLHF o DPO.

Una innovación destacable es la plantilla de chat integrada: cuando no se proporciona un system prompt, el modelo inyecta automáticamente el suyo propio y mantiene siempre desactivado el modo de razonamiento extendido (etiquetas think). Además, el prompt incorpora un resumen de noticias con 15 titulares del día, actualizado en cada reconstrucción semanal, lo que funciona como mecanismo de conocimiento temporal sin acceso a red. Las respuestas de razonamiento se emiten en texto plano con pasos numerados en lugar de LaTeX, para que se muestren correctamente en cualquier aplicación de chat.

## Capacidades

- Generación de texto conversacional multi-turno con tono cercano y orientado a la ayuda práctica.
- Razonamiento paso a paso en matemáticas y problemas verbales, con pasos numerados y respuesta final explícita.
- Asistencia en programación: explicación de errores, escritura de funciones con pruebas y análisis de consultas SQL lentas.
- Redacción y reescritura de textos (mensajes, cartas, guiones, mejora de tono profesional).
- Planificación práctica: planes de estudio, presupuestos, planes de negocio sencillos y planificación de viajes o fines de semana.
- Conocimiento temporal limitado mediante el resumen de noticias integrado en el prompt (hasta el 4 de noviembre de 2026).
- Ejecución completamente offline en dispositivo, sin cuenta ni conexión.
- Soporte de tool calling / function calling: no entrenado; el autor recomienda no activarlo en aplicaciones de chat.
- Capacidades multimodales (visión, audio): no disponibles.

## Casos de uso

- Asistencia a desarrolladores en local: el modelo explica trazas de error, propone funciones con pruebas unitarias y razona sobre planes de consulta SQL, todo sin enviar código propietario a un servicio externo, lo que encaja en entornos con requisitos de confidencialidad.
- Atención al cliente en quioscos o terminales sin red: al ejecutarse en el propio dispositivo, puede gestionar conversaciones multi-turno en mostradores, ferias o zonas con conectividad intermitente sin depender de una API.
- Apoyo educativo para estudiantes: generación de planes de estudio semanales y explicaciones de conceptos científicos con ejemplos cotidianos, útil en tablets de bajo coste con 8 GB de RAM.
- Herramienta para docentes: creación de planes de lección cronometrados con cuestionarios breves, aprovechando la capacidad de estructurar respuestas y el tono conversacional.
- Redacción para pequeños negocios y creadores: borradores de planes de negocio, respuestas educadas a quejas de clientes y guiones para vídeos, con reescritura de tono profesional.
- Búsqueda de empleo: mejora de viñetas de currículum y generación de preguntas probables de entrevista para un puesto concreto, en un contexto donde la privacidad de los datos personales es relevante.
- Uso agrícola y rural: planificación de presupuestos mensuales para explotaciones pequeñas, comparación de métodos de riego y redacción de solicitudes de préstamo, en escenarios con conectividad limitada.
- Asistente personal de escritorio en Mac: integración vía mlx-lm en scripts locales para tareas de redacción y planificación, con latencia medida de unos 26 tokens/s en CPU de Mac.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

El único dato de rendimiento publicado por el autor es la velocidad de generación medida en la misma CPU de Mac: aproximadamente 26 tokens/s para IRx-2 frente a 54 tokens/s para IRx-1, es decir, cerca de la mitad de velocidad a cambio de respuestas notablemente mejores.

## Requisitos de hardware

- Descarga del repositorio MLX: aproximadamente 2,7 GB según la model card; el repositorio en safetensors ocupa 7,1 GB.
- VRAM/RAM estimada para inferencia: alrededor de 3-4 GB en cuantización de 4 bits, con margen adicional para el contexto; la model card indica que funciona con comodidad en dispositivos de 8 GB de RAM o más.
- Cabe en GPU de consumo: sí, en tarjetas con 8 GB o más de VRAM (RTX 3060 Ti, RTX 4060, RTX 4070 y superiores); en Apple Silicon, en Mac con 8 GB de memoria unificada o más.
- GPU de centro de datos (A100, H100): compatibles pero sobredimensionadas para este tamaño; el formato nativo es MLX, orientado a Apple Silicon.
- Opciones de despliegue: mlx-lm en Mac; llama.cpp, Ollama u otros runners GGUF mediante el repositorio irx-2-GGUF para iPhone, Android y otros equipos; PocketPal como aplicación de chat móvil según la guía del autor.
- Latencia y throughput: aproximadamente 26 tokens/s en CPU de Mac según medición del autor; no hay datos para GPU ni para móviles.
- Muestreo recomendado: temperatura 0,7 y top_p 0,95; el autor advierte de usar temperatura distinta de cero.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| IRx-2 | 4.205.751.296 | no disponible | Chat offline en dispositivo, MLX y GGUF | Apache 2.0 | Hugging Face (MLX y GGUF) |
| IRx-1 | no disponible (~1,2 GB de descarga) | no disponible | Chat offline rápido para móviles | Apache 2.0 | Hugging Face (MLX y GGUF) |
| IRx-2 Pro | no disponible (~5,3 GB de descarga) | no disponible | Respuestas largas y conversaciones extensas | Apache 2.0 | Hugging Face (MLX y GGUF) |
| IRx-mini | no disponible (~1,1 GB de descarga) | no disponible | Respuestas simples en móviles de 4 GB de RAM | Apache 2.0 | Hugging Face (MLX y GGUF) |

No se dispone de datos de benchmarks que permitan comparar el rendimiento de IRx-2 con modelos de otros autores de tamaño similar; la comparativa se limita a la propia familia IRx según la información publicada.

## Limitaciones y advertencias

- No es un modelo de escala frontera: no iguala a los servicios alojados en la nube en razonamiento multi-paso muy difícil, problemas profundos de programación ni amplitud de conocimiento del mundo.
- Riesgo de alucinación: puede afirmar con seguridad datos falsos; el autor recomienda verificar precios, medicamentos y dosis, leyes y consejos agrícolas locales (variedades de semillas, cantidades de productos químicos, meteorología).
- No sustituye a profesionales: las respuestas médicas, legales y financieras son información general.
- Conocimiento temporal limitado al 4 de noviembre de 2026, sin capacidad de consultar información en línea; los detalles de actualidad pueden ser imprecisos.
- Tool calling / function calling no entrenado: el autor desaconseja activarlo en aplicaciones de chat; solo el chat plano es fiable.
- Idiomas soportados no declarados en la información disponible; no se puede garantizar un rendimiento multilingüe equivalente al inglés.
- Longitud de contexto no publicada, lo que dificulta planificar cargas con documentos largos.
- Licencia Apache 2.0: permite uso comercial, pero el autor no ofrece garantías sobre el comportamiento en producción; las reconstrucciones semanales pueden introducir cambios de comportamiento entre versiones, por lo que conviene fijar una revisión concreta.
- El modelo se distribuye principalmente en formato MLX; para otros entornos es necesario recurrir al build GGUF, con posible pérdida de calidad por cuantización.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ikppramesh/irx-2
- Build GGUF: https://huggingface.co/ikppramesh/irx-2-GGUF
- Modelo IRx-1: https://huggingface.co/ikppramesh/irx-1
- Build GGUF de IRx-1: https://huggingface.co/ikppramesh/irx-1-GGUF
- Modelo IRx-mini: https://huggingface.co/ikppramesh/irx-mini
- Build GGUF de IRx-mini: https://huggingface.co/ikppramesh/irx-mini-GGUF
- Modelo IRx-2 Pro: https://huggingface.co/ikppramesh/irx-2-pro
- Build GGUF de IRx-2 Pro: https://huggingface.co/ikppramesh/irx-2-pro-GGUF
- Tablero comparativo de la familia IRx: https://claude.ai/artifact/1ha4zVccAwrKSm3mjKBLFU
- Miniatura del modelo: https://huggingface.co/ikppramesh/irx-1/resolve/main/irx-1.png
