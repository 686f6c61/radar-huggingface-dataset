# cetusian/qwen3.5-2b-mcp-sqlite-grpo

## Resumen

octorig-2b es un adaptador LoRA entrenado mediante GRPO (Group Relative Policy Optimization) sobre el modelo base Qwen/Qwen3.5-2B, desarrollado por el usuario cetusian dentro de su colección "action fleet" (unidad ct-20). El modelo resuelve un problema muy concreto: responder preguntas en lenguaje natural sobre una base de datos SQLite conduciendo un servidor MCP (Model Context Protocol) real, sin ver el esquema por adelantado. El agente debe listar tablas, describir columnas, escribir SQL y dar la respuesta final, todo ello a través de llamadas a herramientas de solo lectura.

La relevancia del modelo está en su tamaño (2B parámetros) y en su enfoque: demuestra que un modelo pequeño puede aprender a dejar de explorar y comprometerse con una respuesta correcta mediante RL, pasando de un 48,4% a un 81,5% de acierto en 184 preguntas retenidas, con un entrenamiento de solo 30 pasos GRPO en una única GPU L40S durante 55 minutos. El adaptador es de tipo LoRA con rango 16 y se distribuye bajo licencia Apache 2.0.

El modelo base Qwen3.5-2B emplea una arquitectura híbrida con 24 capas en un ritmo 3:1 (18 capas gated DeltaNet de memoria rápida y 6 capas de atención completa), con anchura de 2048. El adaptador está pensado para despliegue en dispositivo (on-device) y para servir como plantilla reproducible de RL para agentes.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA sobre Qwen3.5-2B (híbrida: 18 capas gated DeltaNet + 6 capas de atención completa, 24 capas, anchura 2048) |
| Parámetros totales | 2B (modelo base); el adaptador LoRA r16 añade parámetros adicionales no cuantificados en la información disponible |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible |
| Idiomas soportados | inglés (según la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se entrena sobre Qwen3.5-2B, un transformer híbrido que combina 18 capas gated DeltaNet (mecanismo de memoria recurrente rápida) con 6 capas de atención completa en un patrón 3:1. El entrenamiento utiliza GRPO con LoRA de rango 16, learning rate 5e-5 con decaimiento coseno hasta una décima parte, 16 preguntas por paso con 8 rollouts cada una, y hasta 8 turnos de 512 tokens por episodio. Se ejecutaron 30 pasos GRPO en una sola GPU L40S en 55 minutos, con el motor surogate (Apache 2.0) compartiendo tarjeta entre entrenador e inferencia.

Los datos de entrenamiento provienen de la base de datos Chinook (MIT) servida a través de la implementación de referencia mcp-server-sqlite, con herramientas de solo lectura (list_tables, describe_table, read_query). La recompensa es binaria: 1 si la respuesta es correcta en cualquier formulación, 0 en caso contrario; los números deben coincidir al céntimo y los nombres deben aparecer completos y aislados, de modo que las respuestas con listas de conjeturas no puntúan. El autor documenta varios ajustes: una versión inicial solo premiaba etiquetas answer, lo que producía un 0% engañoso en el modelo base; un revisor detectó que listas cortas de conjeturas aún puntuaban; y un learning rate constante de 1e-4 provocó un aumento progresivo de llamadas a herramientas hasta agotar los turnos, problema resuelto con la mitad de tasa y decaimiento coseno.

## Capacidades

- Generación de texto y razonamiento multi-turno orientado a la resolución de preguntas sobre bases de datos.
- Uso de herramientas (tool calling) a través del protocolo MCP: list_tables, describe_table y read_query.
- Razonamiento agéntico de varios pasos: explorar el esquema, formular SQL, ejecutar consultas y sintetizar la respuesta final.
- Respuesta a preguntas factuales con requisitos de precisión numérica (redondeo a la baja, coincidencia al céntimo) y de nombres completos.
- Capacidad de operar sin conocer el esquema de antemano, descubriéndolo mediante llamadas a herramientas.
- Modo de pensamiento desactivable (enable_thinking=False) para inferencia directa.
- Capacidades multilingües: limitadas al inglés según la model card.

## Casos de uso

- Consultas en lenguaje natural sobre bases de datos SQLite: el adaptador permite apuntar un servidor MCP a una base de datos propia y responder preguntas de negocio sin escribir SQL manualmente, gracias a que el bucle de herramientas descubre el esquema en tiempo de ejecución.
- Asistente analítico auditable: cada respuesta se deriva de llamadas a herramientas registrables y reproducibles, lo que permite auditar el razonamiento y reconstruir la consulta SQL que produjo el resultado.
- Plantilla de RL para agentes: el kit completo (configuraciones, entorno, recompensa y tutorial) es abierto, por lo que sirve para reproducir el entrenamiento GRPO o adaptarlo a una tarea propia con un nuevo conjunto de preguntas.
- Automatización de informes sobre datos de ventas: preguntas como duraciones de álbumes, recuentos de pistas o listas de reproducción se resuelven con precisión numérica y nombres exactos, adecuado para validaciones automatizadas.
- Despliegue en dispositivo: al ser un adaptador sobre un modelo de 2B, puede servirse en hardware modesto con el motor surogate o con transformers más PEFT, útil para entornos con requisitos de privacidad donde los datos no salen del dispositivo.
- Evaluación de pipelines MCP: sirve como banco de pruebas para medir la calidad de servidores MCP y de esquemas de herramientas, ya que el modelo depende de la interfaz de herramientas para responder.
- Generación de consultas SQL asistida: el modelo puede integrarse en flujos donde un humano revisa la consulta generada antes de ejecutarla, aprovechando su capacidad de describir tablas y columnas.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados de forma independiente):

| Modelo / paso | Respuesta correcta (184 retenidas) | Sin respuesta |
|---|---|---|
| Qwen3.5-2B base | 48,4% | 0,0% |
| Paso 10 | 69,0% | 0,0% |
| Paso 20 | 78,8% | 1,1% |
| Paso 30 (este adaptador) | 81,5% | 0,5% |
| Paso 40 | 77,7% | 4,9% |

Comprobación externa (servido de forma independiente, mismas 184 preguntas): base 52,7% → adaptador 89,1%; 67 respuestas corregidas, 0 rotas; 4,7 llamadas a herramientas por pregunta frente a 5,8; 14 preguntas sin respuesta por agotar turnos frente a 68. Decodificación greedy, mismo prompt y presupuesto que en entrenamiento, una sola ejecución.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el modelo base es de 2B parámetros, por lo que en bfloat16 requiere aproximadamente 4 GB solo para pesos, más overhead de contexto y del adaptador.
- GPU recomendadas: el entrenamiento se realizó en una NVIDIA L40S; para inferencia cabe en GPUs de consumo con suficiente VRAM.
- Cabe en GPU de consumo: sí, previsiblemente en tarjetas con 8 GB o más en precisión bfloat16; en cuantizaciones de 4 bits podría caber en 4-6 GB, aunque no se documentan cuantizaciones oficiales.
- Opciones de despliegue: transformers + PEFT (cargando el adaptador sobre Qwen/Qwen3.5-2B), o el motor surogate con `surogate serve Qwen/Qwen3.5-2B --enable-auto-tool-choice` y el adaptador cargado en tiempo de ejecución. No se documentan opciones para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles; el autor reporta 4,7 llamadas a herramientas por pregunta en la comprobación externa, pero sin medidas de tiempo.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| octorig-2b (este) | 2B (base) + LoRA r16 | no disponible | 81,5% en Chinook MCP (184 retenidas) | Apache 2.0 | Hugging Face |
| Qwen3.5-2B base | 2B | no disponible | 48,4% en la misma prueba | Apache 2.0 | Hugging Face |
| mantix-0.8b (misma familia) | 0,8B | no disponible | 85,3% en peticiones telefónicas → function calls | Apache 2.0 | Hugging Face |
| corvex-0.8b (misma familia) | 0,8B | no disponible | 69,5% en aritmética de cuenta atrás | Apache 2.0 | Hugging Face |

No se dispone de datos de benchmarks de modelos externos a la familia en la información proporcionada.

## Limitaciones y advertencias

- Entrenado sobre una única base de datos (Chinook) y 15 tipos de pregunta; un nuevo dominio requiere reentrenamiento o ajuste con nuevas preguntas.
- Los nombres deben coincidir exactamente con los almacenados; una ortografía distinta se considera incorrecta.
- Los resultados provienen de una sola ejecución y una sola semilla; el autor advierte de una variabilidad esperada de varios puntos porcentuales.
- El idioma soportado es el inglés; no se documenta soporte multilingüe.
- Riesgo de alucinación: aunque la recompensa penaliza las conjeturas, el modelo puede agotar turnos sin responder (0,5% en el paso 30, 4,9% en el paso 40), y el autor documenta que versiones intermedias mostraban más llamadas a herramientas de las necesarias.
- La licencia Apache 2.0 permite uso comercial, pero el adaptador depende del modelo base Qwen3.5-2B, cuyos términos deben respetarse por separado.
- El adaptador no incluye cuantizaciones oficiales ni formatos GGUF; el despliegue requiere transformers + PEFT o el motor surogate.
- Los benchmarks son declarados por el autor y no han sido verificados de forma independiente (verified: false).

## Enlaces

- Hugging Face del modelo: https://huggingface.co/cetusian/qwen3.5-2b-mcp-sqlite-grpo
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Protocolo MCP: https://modelcontextprotocol.io
- Base de datos Chinook: https://github.com/lerocha/chinook-database
- mcp-server-sqlite: https://pypi.org/project/mcp-server-sqlite/
- Motor surogate: https://github.com/invergent-ai/surogate
- Documentación del kit MCP de surogate: https://docs.surogate.ai/engine/examples/kits/mcp/
- Modelo relacionado pocket-atlas-0.8b: https://huggingface.co/cetusian/pocket-atlas-0.8b
- Modelo relacionado corvex-0.8b: https://huggingface.co/cetusian/corvex-0.8b
- Modelo relacionado mantix-0.8b: https://huggingface.co/cetusian/mantix-0.8b
- Modelo relacionado sentrikat-0.8b: https://huggingface.co/cetusian/sentrikat-0.8b
- Modelo relacionado spinnex-0.8b: https://huggingface.co/cetusian/spinnex-0.8b
