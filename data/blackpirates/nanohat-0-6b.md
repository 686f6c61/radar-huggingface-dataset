# blackpirates/nanohat-0.6b

## Resumen

NanoHat-0.6B es un modelo de lenguaje ultracompacto de 596 millones de parámetros especializado en tool calling, desarrollado por el usuario blackpirates. Se trata de un fine-tuning de Qwen/Qwen3-0.6B cuyo objetivo es traducir instrucciones en lenguaje natural a llamadas de sistema Linux estructuradas en formato JSON, actuando como motor de razonamiento del arnés NanoHat Linux OS Harness sobre Fedora Workstation. El modelo no opera de forma autónoma: se invoca bajo demanda del usuario y depende del CLI Python del arnés para inyectar el contrato de esquema de diez herramientas y ejecutar las llamadas resultantes.

La propuesta es relevante por su enfoque en eficiencia extrema: un SLM de menos de 600 millones de parámetros que alcanza latencias P50 por debajo de los 600 ms en hardware de borde y una tasa de formato nativo de tool call del 100% en el conjunto de evaluación del autor. Frente al modelo base Qwen3-0.6B, el fine-tuning mejora sustancialmente la precisión de coincidencia canónica de argumentos y la tasa de ejecución en sandbox.

El modelo se distribuye con licencia Apache 2.0, en formatos safetensors y GGUF, con soporte para transformers, llama.cpp y el registro de Ollama. Su ámbito declarado es el inglés y su dominio de aplicación está acotado a la administración de sistemas Linux, aunque el modelo también responde a preguntas generales de Linux, aritmética y rechazos de seguridad.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivada de Qwen3-0.6B); detalles internos no disponibles |
| Parámetros totales | 596.049.920 |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | GGUF (disponible en el repo); niveles concretos no disponibles |
| Idiomas soportados | Inglés |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors, GGUF |
| Modelo base | Qwen/Qwen3-0.6B |
| Tamaño del repositorio | 23,8 GB |
| Pipeline | Text-generation |
| Librería | Transformers |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del transformer decoder-only de Qwen3-0.6B y ha sido ajustado mediante fine-tuning supervisado para la tarea específica de generación de tool calls. La model card no detalla el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO. El entrenamiento está orientado a producir payloads JSON dentro de etiquetas tool_call, así como respuestas en texto plano para preguntas generales de Linux, aritmética y rechazos de seguridad.

La innovación principal no reside en la arquitectura, sino en la especialización y el arnés de despliegue: el modelo se acompaña de un contrato de diez herramientas que el CLI de NanoHat inyecta en el contexto, y el autor reporta métricas de ejecución en sandbox, coincidencia de herramientas y latencia sobre un conjunto de 299 consultas no vistas. El modelo soporta un modo de razonamiento opcional (etiquetas think), que mejora la precisión a costa de incrementar la latencia P50 de aproximadamente 596 ms a 1308 ms.

## Capacidades

- Generación de tool calls estructurados en formato JSON para diez herramientas de sistema Linux predefinidas.
- Traducción de instrucciones coloquiales en lenguaje natural a invocaciones de sistema.
- Cadenas de múltiples herramientas (multi-tool chains) con secuenciación de llamadas.
- Respuestas en texto plano para preguntas generales sobre Linux.
- Aritmética básica sin invocación espuria de herramientas.
- Rechazos de seguridad ante peticiones destructivas (tasa de rechazo del 100% reportada en la versión v4.1.2).
- Modo de razonamiento opcional mediante etiquetas think.
- Capacidad multilingüe limitada al inglés declarado.
- Integración con llama.cpp, Ollama, transformers y text-generation-inference.

## Casos de uso

- Automatización de tareas de administración en Fedora Workstation: el usuario describe en lenguaje natural una operación (por ejemplo, gestionar servicios o consultar estado del sistema) y el modelo genera el payload JSON que el arnés NanoHat ejecuta localmente, con una tasa de ejecución en sandbox del 99,58%.
- Asistente de terminal con ejecución bajo demanda: al operar solo cuando el usuario lo invoca, encaja en flujos interactivos donde no se desea un agente autónomo en segundo plano.
- Despliegue en hardware de borde: con 596 millones de parámetros y latencias P50 inferiores a 600 ms, es viable en equipos modestos mediante llama.cpp u Ollama sin GPU dedicada.
- Encadenamiento de operaciones multi-paso: las cadenas de múltiples herramientas alcanzan un 80% de coincidencia exacta de secuencia en modo de razonamiento, útil para tareas que requieren varias llamadas ordenadas.
- Filtrado y rechazo de comandos peligrosos: la tasa de rechazo del 100% en el conjunto de seguridad permite usarlo como capa de validación previa a la ejecución de operaciones destructivas.
- Respuesta a consultas generales de Linux y aritmética sin invocar herramientas: la tasa de cero alucinaciones de herramientas en consultas no-tool es del 100% en modo sin razonamiento, adecuada para asistentes que deben distinguir cuándo no usar herramientas.
- Integración en pipelines de automatización local vía el CLI de NanoHat, instalable con pip, para orquestar tareas repetitivas de sistema.

## Benchmarks y rendimiento

Resultados reportados por el autor sobre 299 consultas no vistas (239 de herramientas + 60 conversacionales, aritmética y seguridad), evaluados a través del arnés NanoHat:

| Métrica | Qwen3-0.6B base (think OFF) | NanoHat v4.1.2 (think OFF) | NanoHat v4.1.2 (think ON) |
|---|---|---|---|
| Tasa de formato nativo tool_call (239) | 82,43% | 100,0% | 100,0% |
| Coincidencia exacta de herramienta (239) | 66,95% | 92,89% | 96,65% |
| Coincidencia canónica de argumentos (239) | 51,05% | 85,77% | 92,89% |
| Coincidencia estricta de argumentos (239) | 41,84% | 84,94% | 89,96% |
| Tasa de llamadas duplicadas (menor es mejor) | 0,84% | 0,84% | 0,00% |
| Ejecución en sandbox (239) | 73,64% | 99,58% | 99,58% |
| Tasa limpia no-tool, cero alucinaciones (60) | 100,0% | 100,0% | 98,33% |
| Alucinación espuria de herramienta (menor es mejor) | 0,00% | 0,00% | 1,67% |
| Precisión canónica combinada (299) | 60,87% | 88,63% | 93,98% |
| Latencia P50 | 580,4 ms | 595,7 ms | 1307,6 ms |
| Latencia P95 | 996,4 ms | 1001,1 ms | 2518,2 ms |

Desglose por intención (v4.1.2): coincidencia exacta en consultas de herramienta única del 99,04%; coincidencia exacta de secuencia en cadenas multi-tool del 80,00% en modo think ON y 50,00% en OFF; cobertura parcial multi-tool del 100% en think ON.

## Requisitos de hardware

- VRAM estimada: inferior a 2 GB en cuantización de 4 bits para los 596 millones de parámetros; el tamaño exacto de los archivos GGUF no está disponible.
- GPU recomendadas: no requiere GPU dedicada; puede ejecutarse en CPU. Para mayor throughput, cualquier GPU consumer reciente (RTX 3060 o superior) es más que suficiente.
- Cabe en GPU consumer: sí, en cualquier GPU con al menos 2-4 GB de VRAM según la cuantización.
- Opciones de despliegue: llama.cpp, Ollama (registro asimansari-o/nanohat), transformers, text-generation-inference y el CLI Python de NanoHat (pip install nanohat).
- Latencia reportada: P50 de 595,7 ms y P95 de 1001,1 ms en modo sin razonamiento; P50 de 1307,6 ms en modo con razonamiento. Throughput no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NanoHat-0.6B | 596 M | No disponible | Tool calling para Linux | Apache 2.0 | Hugging Face, Ollama |
| Qwen3-0.6B (base) | 596 M | No disponible | Propósito general | Apache 2.0 | Hugging Face |
| Otros SLM de tool calling de menos de 1B | No disponible | No disponible | Tool calling genérico | No disponible | No disponible |

La comparación directa más relevante es con su modelo base Qwen3-0.6B: NanoHat mejora la coincidencia canónica combinada del 60,87% al 88,63% (sin razonamiento) y al 93,98% (con razonamiento), a costa de un ligero incremento de latencia y de una especialización que reduce su utilidad fuera del dominio Linux. No se dispone de datos de benchmarks de otros SLM comparables en la información proporcionada.

## Limitaciones y advertencias

- Dominio muy restringido: está especializado en tool calling para el arnés NanoHat y diez herramientas de sistema Linux; su rendimiento fuera de ese contrato de esquema no está evaluado.
- Idioma: solo se declara soporte de inglés, lo que limita su uso en entornos en castellano sin evaluación adicional.
- Dependencia del arnés: para ejecutar comandos reales requiere el CLI Python de NanoHat, que inyecta el esquema de herramientas; sin él, solo genera payloads JSON.
- Modo de razonamiento: activa las etiquetas think e incrementa la latencia P50 de aproximadamente 596 ms a 1308 ms, además de introducir un 1,67% de alucinaciones espurias de herramienta en consultas no-tool.
- Riesgo de alucinación: aunque el autor reporta tasas bajas en su conjunto de evaluación, no hay validación independiente; en producción debe mantenerse una capa de validación de comandos antes de la ejecución.
- Sesgos: no se documentan análisis de sesgo en la model card.
- Licencia Apache 2.0: permite uso comercial, pero el modelo deriva de Qwen3-0.6B, cuyos términos deben respetarse.
- Métricas autoevaluadas: todos los benchmarks proceden del autor y del arnés propio, sin replicación externa.
- Contexto: la longitud de ventana no está documentada, lo que dificulta planificar conversaciones o cadenas de herramientas largas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/blackpirates/nanohat-0.6b
- Repositorio del arnés NanoHat: https://github.com/asimansari-git/NanoHat
- Registro en Ollama: https://ollama.com/asimansari-o/nanohat
- Modelo base Qwen3-0.6B: https://huggingface.co/Qwen/Qwen3-0.6B
