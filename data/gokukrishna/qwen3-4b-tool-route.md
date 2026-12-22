# GokuKrishna/qwen3-4b-tool-route

## Resumen

Qwen3-4B Tool Router es un ajuste fino (fine-tune) del modelo Qwen3-4B-Instruct-2507 especializado en una única tarea: convertir instrucciones en lenguaje natural en llamadas a herramientas estructuradas y conscientes del esquema (schema-aware). Lo desarrolla el usuario GokuKrishna y se publica en Hugging Face bajo licencia Apache-2.0. El modelo no mantiene conversación generalista, sino que actúa como componente de enrutamiento dentro de una aplicación mayor: recibe la instrucción del usuario junto con las definiciones JSON de las herramientas disponibles y devuelve llamadas estructuradas en formato Hermes (etiquetas tool_call).

El ajuste se realizó mediante QLoRA con enmascaramiento de pérdida solo en la respuesta sobre el conjunto de datos NousResearch/hermes-function-calling-v1, partiendo del checkpoint base de 4.000 millones de parámetros. El objetivo es que modelos pequeños mantengan un formato de salida consistente y una extracción de argumentos fiable, algo que con prompting puro suele fallar en modelos de este tamaño. Se distribuye en tres artefactos: un GGUF cuantizado Q4_K_M (unos 2,5 GB) para Ollama y llama.cpp, un Modelfile de Ollama y el adaptador LoRA independiente (unos 66 MB).

Su relevancia actual radica en la demanda de automatización agéntica local y de bajo coste: permite desplegar enrutamiento de herramientas en hardware modesto sin depender de APIs externas, integrándose en flujos MCP, pipelines de function calling y orquestación de APIs.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (base Qwen3-4B-Instruct-2507); ajuste QLoRA |
| Parámetros totales | 4B (modelo base); 33.030.144 parámetros entrenables en el adaptador (0,81 %) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | Q4_K_M (GGUF); adaptador LoRA en FP16 |
| Idiomas soportados | inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (adaptador LoRA), GGUF (modelo fusionado cuantizado) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-4B-Instruct-2507, un transformer de 4.000 millones de parámetros ya ajustado por instrucciones. Sobre él se aplicó QLoRA con rango 16 y alpha 32, manteniendo el modelo base congelado y entrenando únicamente el adaptador (33.030.144 parámetros, 0,81 % del total). El entrenamiento usó enmascaramiento de pérdida solo en la respuesta (response-only loss masking), de modo que el modelo aprende la generación de la llamada a herramienta y no la reproducción del prompt.

El conjunto de datos es NousResearch/hermes-function-calling-v1, orientado a function calling en formato Hermes. El adaptador resultante ocupa aproximadamente 66 MB en FP16 y se publica por separado, lo que permite versionarlo y servirlo con infraestructura compatible con adaptadores LoRA. El modelo fusionado se distribuye además en GGUF Q4_K_M (unos 2,5 GB) para inferencia local. No se han publicado detalles sobre número de tokens de entrenamiento ni sobre el uso de RLHF o DPO.

## Capacidades

- Selección de herramientas: elige la herramienta adecuada según la intención del usuario y las descripciones disponibles.
- Extracción de parámetros: mapea instrucciones en lenguaje natural a los argumentos definidos en el esquema JSON.
- Conciencia de esquema: construye llamadas estructuradas a partir de definiciones JSON proporcionadas en tiempo de ejecución.
- Planificación de ejecución paralela: puede emitir varias llamadas a herramientas independientes en una sola respuesta.
- Formato Hermes: genera salidas estructuradas con etiquetas tool_call.
- Inferencia local: ejecutable mediante Ollama o llama.cpp con la cuantización GGUF.
- Integración con MCP y automatización agéntica (según las etiquetas del repositorio).
- No ejecuta herramientas ni gestiona credenciales: solo produce la llamada estructurada que la aplicación debe validar y ejecutar.
- Capacidad conversacional generalista: no es su objetivo; el modelo está especializado en enrutamiento de herramientas.

## Casos de uso

- Orquestación de APIs en backend: el modelo recibe la petición del usuario y el catálogo de endpoints en JSON y devuelve la llamada con argumentos extraídos; la aplicación valida y ejecuta. Es adecuado porque su entrenamiento se centra en el formato de llamada y no en la conversación.
- Agentes MCP locales: se integra como componente de enrutamiento en un servidor o cliente MCP, decidiendo qué herramienta invocar en cada paso del flujo agéntico.
- Automatización de tareas empresariales multi-herramienta: ante instrucciones como "busca actualizaciones del proyecto y envía un resumen a Slack", emite llamadas paralelas a las herramientas correspondientes, aprovechando su soporte de ejecución paralela.
- Asistentes de escritorio o CLI sin conexión: al caber en un GGUF de unos 2,5 GB, puede ejecutarse en portátiles con Ollama para enrutar comandos a herramientas locales sin enviar datos a la nube.
- Extracción estructurada de parámetros: convierte texto libre en argumentos JSON validables para formularios, sistemas de tickets o bases de datos, usando el esquema como contrato.
- Enrutamiento en pipelines de automatización (CI/CD, RPA): el modelo decide qué acción ejecutar a partir de una instrucción y un conjunto de acciones disponibles, y el orquestador aplica la lógica de ejecución y reintentos.
- Prototipado rápido de function calling: sirve como base para experimentar con esquemas propios sin reentrenar, ya que aprende comportamiento reutilizable en lugar de memorizar APIs concretas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: el GGUF Q4_K_M ocupa aproximadamente 2,5 GB; la model card advierte que una GPU de 4 GB de VRAM puede requerir reducir la longitud de contexto, descarga parcial a CPU u otras optimizaciones de memoria. Los requisitos reales dependen del motor de inferencia y de la configuración.
- GPU recomendadas: no se especifican modelos concretos; por tamaño, el modelo está pensado para GPUs de gama de entrada y consumo, no para A100/H100.
- GPU de consumo: viable en GPUs con 4 GB o más de VRAM aplicando las optimizaciones indicadas; con más VRAM se puede ampliar el contexto.
- Opciones de despliegue: Ollama (incluye Modelfile en el repositorio) y llama.cpp mediante GGUF; el adaptador LoRA permite servir con infraestructura compatible con adaptadores.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Especialización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-4B Tool Router | 4B | no disponible | Enrutamiento de herramientas (Hermes) | Apache-2.0 | Hugging Face (GGUF + LoRA) |
| Qwen3-4B-Instruct-2507 (base) | 4B | no disponible | Instrucciones generales | Apache-2.0 | Hugging Face |
| Hermes-2-Pro (variantes) | no disponible | no disponible | Function calling | no disponible | no disponible |

La comparación con alternativas concretas de la misma categoría no está disponible en la información proporcionada. Frente a su modelo base, la diferencia es la especialización en salidas tool_call consistentes mediante SFT con QLoRA.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan; al entrenarse con un único dataset (hermes-function-calling-v1) puede heredar los sesgos de dicho conjunto.
- Riesgo de alucinación: puede seleccionar herramientas inexistentes o inventar argumentos si el esquema es ambiguo; la aplicación debe validar la salida antes de ejecutarla.
- Limitaciones de idioma: solo se declara inglés; el rendimiento en castellano u otros idiomas no está garantizado.
- Contexto: la longitud de contexto no está documentada; en GPUs de 4 GB puede ser necesario reducirla.
- Restricciones de licencia: Apache-2.0 permite uso comercial con atribución y sin garantías; conviene revisar las condiciones del dataset de entrenamiento y del modelo base.
- El modelo no ejecuta herramientas ni gestiona credenciales: la seguridad y el control de acceso recaen íntegramente en la aplicación que lo integra.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay evidencia pública de uso en producción.
- No hay benchmarks publicados que permitan estimar su precisión frente a alternativas.

## Enlaces

- Hugging Face: https://huggingface.co/GokuKrishna/qwen3-4b-tool-route
- Modelo base: https://huggingface.co/unsloth/Qwen3-4B-Instruct-2507-bnb-4bit
- Dataset de entrenamiento: https://huggingface.co/datasets/NousResearch/hermes-function-calling-v1
