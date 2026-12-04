# Gramscii-IT/SemanticRepair-0.8B

## Resumen

SemanticRepair-0.8B es un adaptador LoRA de rango 16 sobre el modelo base Qwen3.5-0.8B, desarrollado por Gramscii-IT. No es un modelo conversacional al uso: es una pieza especializada dentro de una cadena de enrutamiento (routing) que se sitúa detrás de un router basado en embeddings. Su función es reescribir semánticamente los mensajes de un chat que no encajan claramente en una única capacidad ofrecida por la aplicación, descomponiéndolos en peticiones independientes y asignando a cada una la capacidad que la resuelve, o `none` si ninguna lo hace.

El modelo resuelve un problema concreto en arquitecturas RAG y de agentes: la ambigüedad de intención en mensajes multi-turno. Cuando un usuario escribe "e per Milano?" tras una pregunta sobre Roma, o "trova di più a riguardo" tras generar unas diapositivas, el adaptador reconstruye la petición completa leyendo las últimas turnos de la conversación, de modo que el router pueda decidir con información suficiente. El adaptador no responde a la pregunta ni ejecuta operaciones: solo produce la reescritura, y la aplicación anfitriona decide qué se ejecuta.

Con 772.845.888 parámetros en el modelo base, una ventana de contexto de 32.768 tokens (según la configuración de despliegue recomendada) y licencia Apache-2.0, el modelo está pensado para entornos de producción con requisitos estrictos de latencia y reproducibilidad. Se distribuye en formato GGUF (base Q8_0 más adaptador LoRA F16) y soporta cinco idiomas: italiano, inglés, francés, alemán y español. Su relevancia actual radica en que ofrece una alternativa ligera y determinista a los grandes modelos generativos para una tarea de enrutamiento que, de otro modo, consumiría muchos más recursos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen3.5-0.8B) con adaptador LoRA de rango 16 |
| Parametros totales | 772.845.888 (modelo base); adaptador LoRA de ~21,7 MB en F16 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 32.768 tokens (configuración de llama-server con `-c 32768`) |
| Tipos de cuantizacion | Base en Q8_0 (GGUF); adaptador LoRA en F16 |
| Idiomas soportados | Italiano, inglés, francés, alemán, español |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (base Q8_0 y adaptador LoRA F16) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA de rango 16 sobre Qwen3.5-0.8B, un transformer denso de aproximadamente 773 millones de parámetros. El adaptador se distribuye como un fichero GGUF independiente de 21.671.008 bytes, lo que permite cargar y descargar el adaptador sobre el mismo modelo base sin duplicar los pesos completos. La arquitectura subyacente es la de Qwen3.5, sobre la que se aplica la modificación de bajo rango en las capas que el entrenamiento determinó relevantes para la tarea de reescritura semántica.

El entrenamiento se realizó mediante destilación sobre el dataset `Gramscii-IT/semantic-repair-routing`, con el objetivo de que el adaptador aprendiera a operar sobre una superficie de completación desnuda (bare completion surface), sin plantilla de chat, sin mensaje de sistema y sin ejemplos few-shot. La superficie de entrada tiene un formato estricto: una línea `Capabilities:` con los identificadores de capacidad ordenados y separados por comas, cero o más líneas `Earlier:` con el formato `capability | request`, una línea `{Language}:` con el mensaje literal, y el terminador `=>` seguido de salto de línea. La salida es una línea por petición en formato `capability | request`, o el token único `NO_REQUEST` si el mensaje no contiene ninguna petición. Esta innovación de superficie permite que el modelo opere con temperatura 0.0 y `repeat_penalty` 1.0, garantizando decisiones reproducibles.

## Capacidades

- Reescritura semántica de peticiones: descompone un mensaje ambiguo en una o varias peticiones independientes, cada una en su propia línea.
- Asignación de capacidades: para cada petición, nombra la capacidad que la resuelve entre las ofrecidas por el chat, o `none` si ninguna la cubre.
- Detección de ausencia de petición: devuelve `NO_REQUEST` cuando el mensaje no solicita ninguna acción.
- Resolución de referencias conversacionales: lee las últimas turnos del chat (`Earlier:`) para interpretar mensajes que continúan la conversación, como "e per Milano?" tras una pregunta sobre Roma.
- Resolución de referencias anafóricas a resultados previos: cuando un mensaje apunta a lo que el chat encontró ("trova di più a riguardo"), lo reescribe con el sujeto correspondiente.
- Soporte multilingüe: procesa mensajes en italiano, inglés, francés, alemán y español, identificando el idioma del mensaje en la superficie de entrada.
- Integración con adaptadores complementarios: funciona junto a ToolChooser-0.8B (desempate entre capacidades cercanas) y QueryTranslator-0.8B (traducción de la consulta de búsqueda al idioma de los pasajes).
- No ejecuta operaciones ni responde preguntas: su salida es una propuesta de enrutamiento que el router y la aplicación anfitriona validan y deciden.

## Casos de uso

- Enrutamiento de intención en asistentes conversacionales: el adaptador reescribe el mensaje del usuario en peticiones atómicas con capacidad asignada, de modo que el router basado en embeddings pueda comparar cada petición contra sus puntuaciones y decidir qué habilidad ejecutar. Es adecuado porque opera con temperatura 0.0 y produce salidas deterministas y reproducibles.
- Atención al cliente multi-turno: en conversaciones largas donde el usuario hace referencia a turnos anteriores ("y para Barcelona?", "muéstrame más de eso"), el adaptador lee las líneas `Earlier:` y reconstruye la petición completa, evitando que el router pierda el contexto y ejecute la capacidad equivocada.
- Pipelines RAG con recuperación condicionada: cuando el mensaje del usuario mezcla varias intenciones (buscar documentación, localizar un lugar y consultar estadísticas), el adaptador las separa en líneas independientes, permitiendo que el orquestador lance recuperaciones paralelas y combine los resultados.
- Sistemas de agentes con tool calling: el adaptador actúa como capa previa al selector de herramientas, reduciendo el conjunto de capacidades candidatas y evitando ejecuciones no solicitadas. Su tasa de ejecución incorrecta declarada del 3,8% en preguntas reales de chat lo hace adecuado para entornos donde una acción equivocada tiene coste.
- Moderación y validación de intenciones: antes de que un agente ejecute una operación, el adaptador verifica si el mensaje contiene realmente una petición y si alguna capacidad ofrecida la cubre; los mensajes sin petición devuelven `NO_REQUEST` y los que no encajan en ninguna capacidad se marcan como `none`.
- Despliegue en entornos con recursos limitados: al ser un adaptador de ~22 MB sobre un base de 0,8B en Q8_0, puede ejecutarse en una sola GPU de consumo o incluso en CPU con llama.cpp, manteniendo la latencia baja para llamadas de enrutamiento de alta frecuencia.
- Localización multilingüe de asistentes: con soporte para cinco idiomas, el adaptador puede desplegarse en productos que atienden a usuarios en italiano, inglés, francés, alemán y español sin necesidad de un modelo de enrutamiento por idioma.

## Benchmarks y rendimiento

Resultados declarados por el autor del modelo (no verificados de forma independiente):

| Tarea | Dataset | Métrica | Valor |
|---|---|---|---|
| Adaptador de reparación en la cadena de enrutamiento del chat, con ToolChooser-0.8B: preguntas reales de chat | 480 preguntas reales de chat en italiano, reservadas del entrenamiento (test) | Ejecutó solo las capacidades que la pregunta solicita (%) | 40,2 |
| Adaptador de reparación en la cadena de enrutamiento del chat, con ToolChooser-0.8B: preguntas reales de chat | 480 preguntas reales de chat en italiano, reservadas del entrenamiento (test) | Ejecutó una capacidad que la pregunta no solicita (%), menor es mejor | 3,8 |
| Adaptador de reparación en la cadena de enrutamiento del chat: mensajes de prueba escritos para sondearlo | 100 mensajes de prueba, 50 en italiano y 50 en inglés (test) | Enrutado correcto (%) | 86,0 |
| Adaptador de reparación en la cadena de enrutamiento del chat: mensajes de prueba escritos para sondearlo | 100 mensajes de prueba, 50 en italiano y 50 en inglés (test) | Enrutado incorrecto (%), menor es mejor | 10,0 |

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base en Q8_0 ocupa aproximadamente 833 MB (833.592.320 bytes); el adaptador LoRA F16 añade unos 22 MB. Con overhead de contexto y caché, se recomienda al menos 2 GB de VRAM para la configuración de 32.768 tokens.
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM es suficiente; se ha probado con `-ngl 99` (todas las capas en GPU) en llama-server. Funciona en RTX 3060, RTX 4060, RTX 4090, A100, H100 y GPUs integradas con suficiente memoria compartida.
- Cabe en GPU de consumo: sí, en cualquier GPU de consumo moderna con 4 GB o más de VRAM; también puede ejecutarse en CPU.
- Opciones de despliegue: llama.cpp / llama-server (configuración recomendada por el autor con `--lora`), y por extensión cualquier runtime compatible con GGUF y LoRA. No se mencionan vLLM, TGI ni Ollama en la información disponible.
- Latencia y throughput estimados: no disponibles en la información proporcionada. El autor recomienda `--cache-ram 0` para evitar que llama-server retenga hasta 8 GiB de prompts anteriores, lo que sugiere llamadas independientes de baja latencia.

## Comparativa con modelos similares

No se dispone de datos de benchmarks de modelos comparables en la información proporcionada. La comparación se limita a aspectos estructurales:

| Modelo | Parámetros | Contexto | Licencia | Formato | Enfoque |
|---|---|---|---|---|---|
| SemanticRepair-0.8B | 772.845.888 (base) + LoRA ~22 MB | 32.768 tokens | Apache-2.0 | GGUF (Q8_0 + LoRA F16) | Adaptador de reescritura y enrutamiento semántico |
| ToolChooser-0.8B | ~0,8B (base Qwen3.5) | No disponible | Apache-2.0 (presumible, mismo autor) | GGUF | Adaptador de desempate entre capacidades |
| QueryTranslator-0.8B | ~0,8B (base Qwen3.5) | No disponible | Apache-2.0 (presumible, mismo autor) | GGUF | Adaptador de traducción de consultas de búsqueda |

Los tres adaptadores comparten el mismo modelo base Qwen3.5-0.8B y se cargan simultáneamente en llama-server con escalas independientes. No se han publicado comparativas con modelos de enrutamiento de otros fabricantes en la información disponible.

## Limitaciones y advertencias

- El adaptador no responde preguntas ni ejecuta operaciones: su salida es una propuesta de enrutamiento que debe ser validada por el router y la aplicación anfitriona. Un uso directo de su salida como autorización de ejecución es un riesgo de seguridad.
- La superficie de entrada es estricta: no ha visto plantillas de chat, mensajes de sistema ni ejemplos few-shot. Usar un endpoint de chat en lugar de `/v1/completions` o alterar el formato (incluido el salto de línea tras `=>`) degrada el rendimiento.
- El autor advierte de que debe pasarse la lista completa de capacidades del chat, no una lista reducida; una lista parcial puede provocar asignaciones incorrectas.
- Tasa de ejecución incorrecta declarada del 3,8% en preguntas reales de chat y del 10% en mensajes de prueba; la precisión de enrutado correcto en mensajes de prueba es del 86%, y en preguntas reales solo el 40,2% ejecutó exclusivamente las capacidades solicitadas. Estas cifras, no verificadas, indican un margen de error relevante para producción.
- Los benchmarks declarados son del autor y no han sido verificados de forma independiente (`verified: false`).
- El soporte lingüístico se limita a italiano, inglés, francés, alemán y español; otros idiomas no están cubiertos.
- La licencia Apache-2.0 del modelo base se aplica al conjunto; no se especifican restricciones adicionales para uso comercial, pero debe verificarse la licencia del modelo base Qwen3.5-0.8B en su repositorio original.
- El modelo está diseñado para funcionar junto a ToolChooser-0.8B y QueryTranslator-0.8B; su rendimiento en solitario puede diferir del reportado en la cadena completa.
- Riesgo de alucinación en la asignación de capacidades: puede proponer una capacidad que no corresponde a la petición, especialmente si la lista de capacidades es ambigua o solapada.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Gramscii-IT/SemanticRepair-0.8B
- Adaptador complementario ToolChooser-0.8B: https://huggingface.co/Gramscii-IT/ToolChooser-0.8B
- Adaptador complementario QueryTranslator-0.8B: https://huggingface.co/Gramscii-IT/QueryTranslator-0.8B
- Dataset de entrenamiento: https://huggingface.co/datasets/Gramscii-IT/semantic-repair-routing
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
