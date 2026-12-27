# ambitionmagician/drbrentallenjensen-champion-base-tool-use-360m

## Resumen

Champion Tool Use 360M es un modelo de lenguaje de 360 millones de parámetros especializado en el uso de herramientas (tool calling), publicado por el investigador independiente Dr. Brent Allen Jensen (Radical Blueprinting Research) bajo la cuenta ambitionmagician en Hugging Face. Está construido a partir de SmolLM2-360M de Hugging Face y se distribuye exclusivamente como archivo GGUF cuantizado en Q4_K_M (270,6 MB), pensado para ejecutarse completamente en local mediante Ollama o cualquier motor compatible con llama.cpp.

El modelo resuelve un problema concreto: emitir llamadas a herramientas en JSON dentro de etiquetas `<tool_call>` y responder después a partir del resultado devuelto por la herramienta, siguiendo un formato de prompt estructurado con roles de sistema, usuario y asistente. Su relevancia radica en que permite flujos de agentes básicos en entornos sin conexión y con requisitos mínimos de hardware, a un tamaño de 270,6 MB.

El autor reporta una mejora sustancial frente al modelo base en un examen de retención de 160 ejemplos: la tasa de acierto pasa de 0,1375 en el modelo base a 0,51875 en el modelo ajustado (delta de +0,38125, con tasa de JSON válido de 1,0). El modelo cuenta con 243 descargas y 0 likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decodificador (derivado de SmolLM2-360M; detalles internos no disponibles) |
| Parametros totales | 361.821.120 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF Q4_K_M (270,6 MB) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp / Ollama) |

## Arquitectura y entrenamiento

El modelo parte de HuggingFaceTB/SmolLM2-360M y ha sido ajustado para la tarea de tool use, con un formato de prompt específico que incluye un mensaje de sistema que instruye al modelo a emitir llamadas a herramientas como JSON exacto dentro de etiquetas `<tool_call>`, a no inventar resultados de herramientas ni ejecutar acciones destructivas, y a fundamentar la respuesta final en los datos devueltos. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset de ajuste ni el uso de técnicas como RLHF o DPO.

La model card cita como evaluación un examen de retención (held-out exam) de 160 casos, en el que el modelo base obtiene 0,1375 y el modelo ajustado 0,51875, con una tasa de JSON válido de 1,0 y veredicto PASS. No hay más detalle sobre el procedimiento de ajuste ni sobre innovaciones técnicas adicionales.

## Capacidades

- Generación de texto en inglés.
- Emisión de llamadas a herramientas (tool calling) en JSON dentro de etiquetas `<tool_call>`.
- Interpretación del resultado devuelto por la herramienta y respuesta fundamentada en esos datos.
- Funcionamiento completamente offline con runners compatibles con llama.cpp (Ollama, llama.cpp).
- Ejecución en contexto de agente de un solo paso: el modelo solo emite la llamada; el código anfitrión decide si ejecuta la herramienta.
- No se han documentado capacidades de razonamiento multi-paso, visión, audio, código o matemáticas avanzadas.

## Casos de uso

- Asistentes locales de consulta de datos estructurados: el modelo traduce una pregunta del usuario en una llamada JSON a una API interna (por ejemplo, consultar el clima o el estado de un pedido) y sintetiza la respuesta a partir del resultado, todo sin conexión y con 270,6 MB de almacenamiento.
- Automatización de tareas de consulta en borde o dispositivos con pocos recursos: al caber en el archivo Q4_K_M de 270,6 MB, puede desplegarse en Raspberry Pi o portátiles para enrutar peticiones a funciones locales.
- Prototipado rápido de agentes con Ollama: el comando `ollama run ambitionmagician/drbrentallenjensen-champion-base-tool-use-360m` permite experimentar con el bucle usuario-herramienta-respuesta sin infraestructura adicional.
- Clasificación y enrutado de peticiones a herramientas: usar la llamada JSON generada como señal para decidir qué función invocar en un pipeline de automatización, manteniendo el control de las acciones destructivas fuera del modelo mediante una allowlist.
- Extracción estructurada de parámetros: dado un texto libre, generar el JSON de argumentos para una función definida por el desarrollador, aprovechando la tasa de JSON válido de 1,0 reportada en el examen de retención.
- Educación y demostración de tool calling: su tamaño reducido y su formato de prompt explícito lo hacen adecuado para explicar el ciclo de llamada a herramienta en charlas, cursos o pruebas unitarias.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El único dato de evaluación es el examen de retención reportado por el autor:

| Evaluacion | Modelo base | Modelo ajustado | Delta | Tamano de muestra |
|---|---|---|---|---|
| Examen de retencion (held-out exam) | 0,1375 | 0,51875 | +0,38125 | n=160 |

La tasa de JSON válido reportada en esa misma evaluación es de 1,0. No se dispone de resultados en MMLU, HumanEval, GSM8K ni en otros benchmarks estándar.

## Requisitos de hardware

- VRAM estimada para inferencia: el archivo Q4_K_M ocupa 270,6 MB; con overhead de la ventana de contexto y buffers de ejecución, cabe holgadamente en 1 GB de VRAM o incluso en CPU.
- GPU recomendadas: cualquier GPU consumer (RTX 3060, RTX 4090, etc.); también funciona en CPU sin GPU dedicada.
- Cabe en GPU consumer: sí, en prácticamente cualquier GPU actual y en muchos dispositivos de borde.
- Opciones de despliegue: Ollama (repositorio oficial en ollama.com), llama.cpp, y cualquier runner compatible con GGUF y con el formato de prompt del Modelfile publicado.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Champion Tool Use 360M | 361.821.120 | No disponible | Examen de retención 0,51875 (n=160) | Apache-2.0 | GGUF Q4_K_M en Hugging Face y Ollama |
| SmolLM2-360M (base) | 360M aprox. | No disponible | Examen de retención 0,1375 (n=160) | Apache-2.0 según el modelo base | Hugging Face |
| SmolLM2-360M-Instruct | 360M aprox. | No disponible | No disponible | Apache-2.0 | Hugging Face |

Solo se puede comparar con el propio modelo base, para el que se dispone de datos del mismo examen; no se dispone de información sobre otros modelos de tool calling del mismo tamaño en la documentación consultada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la información proporcionada; al ser un modelo pequeño entrenado en inglés, es esperable un sesgo hacia datos mayoritariamente anglófonos.
- Riesgo de alucinación: el autor advierte explícitamente de que "es un modelo pequeño y puede equivocarse", y pide prompts y salidas de herramientas compactas.
- Limitaciones de idioma: solo está documentado el inglés.
- Limitaciones de contexto: la longitud de contexto no está publicada; el autor recomienda mantener prompts y salidas de herramientas compactos.
- Seguridad en ejecución: el modelo solo emite llamadas; el código anfitrión decide qué se ejecuta, y cualquier acción destructiva debe quedar detrás de un humano o de una allowlist estricta.
- Restricciones de licencia: Apache-2.0, con atribución al proyecto base SmolLM2-360M y al modelo original.
- Caveat para producción: el autor recomienda verificar cualquier resultado crítico y probar el modelo en el entorno propio antes de depender de él; la tasa de acierto de 0,51875 en el examen de retención indica que más de la mitad de los casos de prueba podrían fallar.

## Enlaces

- Hugging Face: https://huggingface.co/ambitionmagician/drbrentallenjensen-champion-base-tool-use-360m
- Ollama: https://ollama.com/ambitionmagician/drbrentallenjensen-champion-base-tool-use-360m
- Modelo base: https://huggingface.co/HuggingFaceTB/SmolLM2-360M
