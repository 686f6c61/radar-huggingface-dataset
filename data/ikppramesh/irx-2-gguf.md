# ikppramesh/irx-2-GGUF

## Resumen

IRx-2 es un modelo de lenguaje conversacional de aproximadamente 4.200 millones de parámetros, distribuido en formato GGUF por el autor ikppramesh bajo licencia Apache 2.0. Forma parte de la familia IRx, una colección de cuatro modelos (IRx-mini, IRx-1, IRx-2 e IRx-2 Pro) diseñados específicamente para inferencia totalmente offline en dispositivos de consumo: teléfonos, tabletas y ordenadores personales. El objetivo declarado es ofrecer un asistente de chat privado que no requiere conexión a internet ni cuenta de usuario, de modo que ninguna entrada del usuario abandona el dispositivo.

El modelo se presenta como la opción recomendada de la familia por su equilibrio entre calidad de respuesta y velocidad. Con un archivo cuantizado Q4_K_M de aproximadamente 2,7 GB, requiere alrededor de 3,5 GB de RAM en ejecución, lo que lo sitúa en el rango de dispositivos con 8 GB de RAM o más. El autor reporta una velocidad de generación de unos 26 tokens por segundo en CPU de Mac, aproximadamente la mitad que IRx-1, a cambio de respuestas notablemente mejores en razonamiento, estructuración y ayuda a la programación.

La información disponible no detalla la arquitectura interna, el número de tokens de entrenamiento ni la composición del dataset. La model card menciona únicamente ajustes incrementales, como la incorporación de unas 450 soluciones matemáticas y de problemas verbales verificadas, y una fecha de corte de noticias fijada el 4 de noviembre de 2026. El modelo está orientado a conversación general y no soporta de forma nativa el uso de herramientas o function calling.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (modelo transformer de tipo decoder, inferido del formato GGUF y del pipeline conversacional; no confirmado en la información) |
| Parámetros totales | 4.205.751.296 (~4,2 mil millones) |
| Parámetros activos | no aplica (no se indica que sea MoE) |
| Longitud de contexto | 8192 tokens (configuración recomendada en la model card) |
| Tipos de cuantización | GGUF, con build principal Q4_K_M (~2,7 GB); otras cuantizaciones no detalladas |
| Idiomas soportados | no disponible (la model card está en inglés y no especifica cobertura multilingüe) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (compatible con llama.cpp); existe variante MLX para Mac en el repositorio irx-2 |
| Tamaño del repositorio | 8,1 GB |
| Fecha de corte de conocimiento | 4 de noviembre de 2026 (según el autor) |

## Arquitectura y entrenamiento

La información proporcionada no describe la arquitectura interna del modelo más allá de su formato de distribución GGUF y su uso con llama.cpp. Por el tamaño (4,2 mil millones de parámetros) y el pipeline conversacional, se trata presumiblemente de un transformer decoder-only, pero este dato no se confirma en la documentación disponible. Tampoco se especifican el número de tokens de entrenamiento, la composición del corpus ni si se aplicaron técnicas de RLHF, DPO o ajuste supervisado.

El autor sí documenta un ajuste incremental en la versión del 4 de noviembre de 2026: la incorporación de aproximadamente 450 soluciones paso a paso de problemas matemáticos y verbales, cada una verificada contra la respuesta correcta antes del entrenamiento. La model card indica que el modelo se reconstruye y revisa semanalmente, y que su conocimiento de noticias llega hasta esa misma fecha. El archivo GGUF incluye una plantilla de chat integrada que desactiva de forma permanente el modo de razonamiento oculto de las aplicaciones basadas en llama.cpp y proporciona un system prompt propio cuando la aplicación no envía ninguno. También incorpora por defecto un repeat penalty de 1,1.

## Capacidades

- Generación de texto conversacional multi-turno en inglés, orientada a preguntas y respuestas de uso cotidiano.
- Razonamiento paso a paso en problemas matemáticos y verbales, reforzado con el ajuste de ~450 soluciones verificadas.
- Ayuda a la programación: explicación de errores, escritura de funciones con tests y análisis de consultas SQL lentas, según los ejemplos de la model card.
- Redacción y reescritura: mejora de bullets de currículum, tono profesional, cartas y mensajes personales.
- Planificación práctica: planes de estudio, presupuestos agrícolas, planes de negocio y planes de fin de semana.
- Creación de contenido estructurado: guiones de vídeo, planes de lección con cuestionarios y respuestas a reclamaciones de clientes.
- Ejecución totalmente offline y privada: sin conexión, sin cuenta y sin envío de datos fuera del dispositivo.
- No soporta tool calling ni function calling nativo; el autor advierte explícitamente de que no se active en las aplicaciones de chat.
- Capacidades multilingües: no disponibles según la información proporcionada.
- No se documentan capacidades de visión, audio ni modo de razonamiento explícito activable.

## Casos de uso

- Asistente de chat privado en el móvil: el modelo se ejecuta en local con PocketPal, LM Studio o llama.rn sobre un archivo Q4_K_M de 2,7 GB, de modo que consultas personales, médicas o financieras no salen del dispositivo. Es adecuado por su requisito de ~3,5 GB de RAM, compatible con terminales de 8 GB o más.
- Apoyo a desarrolladores en entornos sin conectividad: explicación de trazas de error, generación de funciones con tests y diagnóstico de consultas SQL lentas directamente en el portátil, sin depender de servicios en la nube ni exponer código propietario.
- Herramienta de estudio para estudiantes: generación de planes de estudio semanales y explicaciones de conceptos como las leyes de Newton con ejemplos cotidianos, gracias al razonamiento paso a paso incorporado en la última versión.
- Planificación docente: creación de planes de lección de 40 minutos con cuestionario incluido, aprovechando la ventana de 8192 tokens para mantener el contexto de la asignatura y el nivel del alumnado.
- Gestión de pequeños negocios y atención al cliente: redacción de respuestas educadas a reclamaciones y esquemas de planes de negocio, ejecutándose en la tableta o el móvil del propio comercio sin coste de API.
- Redacción y creación de contenido: guiones de YouTube, reescritura de párrafos con tono profesional y mensajes personales, con la ventaja de que el texto no se envía a ningún servidor externo.
- Búsqueda de empleo: mejora de bullets de currículum y generación de preguntas probables de entrevista para un puesto concreto, en sesiones multi-turno dentro de la ventana de contexto configurada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El único dato de rendimiento medido que aporta el autor es la velocidad de generación en CPU de Mac: aproximadamente 26 tokens por segundo para IRx-2, frente a los 54 tokens por segundo de IRx-1 en el mismo hardware.

## Requisitos de hardware

- VRAM/RAM estimada: unos 3,5 GB en ejecución con la cuantización Q4_K_M (~2,7 GB de archivo).
- Dispositivos objetivo: teléfonos y tabletas con 8 GB de RAM o más; en equipos con 6 GB o menos el autor recomienda usar IRx-1.
- GPU de consumo: no se especifican modelos concretos; el enfoque principal es CPU y aceleración en móvil, no GPU de escritorio. Para Mac existe una variante MLX en el repositorio irx-2.
- Despliegue: llama.cpp (llama-cli con `--jinja` y contexto de 8192), PocketPal, LM Studio, llama.rn, Ollama y aplicaciones compatibles con endpoints.
- Latencia y throughput: ~26 tokens/s en CPU de Mac según medición del autor; no hay datos para otras plataformas.
- Configuración recomendada: contexto 8192, máximo 1024 tokens nuevos, temperatura 0,7, top-p 0,95, min-p 0,05 y repeat penalty 1,1.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Enfoque |
|---|---|---|---|---|---|
| IRx-2 | ~4,2 mil millones | 8192 | GGUF / MLX | Apache 2.0 | Offline en dispositivo, equilibrio calidad/velocidad |
| IRx-1 | no disponible | no disponible | GGUF / MLX | Apache 2.0 | Respuestas rápidas en casi cualquier móvil (~1,2 GB) |
| IRx-mini | no disponible | no disponible | GGUF / MLX | Apache 2.0 | El más pequeño, móviles con 4 GB de RAM (~1,1 GB) |
| IRx-2 Pro | no disponible | no disponible | GGUF / MLX | Apache 2.0 | Respuestas largas y conversaciones extensas (~5,3 GB) |

La información proporcionada no incluye comparaciones con modelos de otros autores de la misma categoría (por ejemplo, otras familias de modelos pequeños en GGUF), por lo que no es posible establecer una comparativa de rendimiento frente a alternativas externas.

## Limitaciones y advertencias

- No es un modelo de escala frontera: no iguala a los grandes servicios alojados en razonamiento multi-paso complejo, problemas de programación profundos ni amplitud de conocimiento del mundo.
- Riesgo de alucinación: puede afirmar con seguridad datos falsos; el autor recomienda verificar precios, medicamentos y dosis, leyes y consejos agrícolas locales (variedades de semilla, cantidades de químicos, meteorología).
- No sustituye a profesionales: las respuestas médicas, legales y financieras son información general.
- Conocimiento limitado al 4 de noviembre de 2026 y sin capacidad de consultar información en línea; los detalles de noticias pueden ser imprecisos.
- No soporta tool calling ni function calling nativo; activarlo en aplicaciones de chat produce resultados no fiables.
- Cobertura de idiomas no documentada; la model card está redactada en inglés y no se confirma soporte de castellano.
- Licencia Apache 2.0: permite uso comercial y modificación, pero no se documentan sesgos conocidos ni evaluaciones de seguridad.
- En dispositivos con 6 GB de RAM o menos el rendimiento puede ser insuficiente; el autor recomienda IRx-1 en ese caso.
- Las actualizaciones semanales implican que las versiones descargadas quedan obsoletas; las aplicaciones no reemplazan automáticamente el archivo, hay que borrarlo y volver a descargarlo.

## Enlaces

- Repositorio GGUF: https://huggingface.co/ikppramesh/irx-2-GGUF
- Repositorio MLX para Mac: https://huggingface.co/ikppramesh/irx-2
- IRx-1 (GGUF): https://huggingface.co/ikppramesh/irx-1-GGUF
- IRx-1 (MLX): https://huggingface.co/ikppramesh/irx-1
- IRx-mini (GGUF): https://huggingface.co/ikppramesh/irx-mini-GGUF
- IRx-mini (MLX): https://huggingface.co/ikppramesh/irx-mini
- IRx-2 Pro (GGUF): https://huggingface.co/ikppramesh/irx-2-pro-GGUF
- IRx-2 Pro (MLX): https://huggingface.co/ikppramesh/irx-2-pro
- Tablero comparativo de la familia IRx: https://claude.ai/artifact/1ha4zVccAwrKSm3mjKBLFU
