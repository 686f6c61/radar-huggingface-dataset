# Acronous/Acronous-LLM-Profile

## Resumen

Acronous LLM es un perfil de ejecución (runtime profile) autocontenido y orientado a agentes, publicado por el usuario Acronous. En su versión v0.1 no contiene pesos entrenados propios: el repositorio distribuye el `Modelfile` para Ollama, un catálogo de modelos con autodescubrimiento y documentación, y se apoya en los pesos base de `Qwen/Qwen3.5-2B` bajo licencia Apache 2.0. Lo que aporta Acronous es la capa de sistema: system prompt, parámetros fijados seguros para CPU, un selector de modelos basado en benchmarks locales, RAG con grafo de conocimiento y un runtime agentic compatible con MCP.

El interés ahora es práctico: propone un patrón de despliegue self-hosted en el que la selección de modelo se decide por mediciones reales en el propio hardware (RAM, disco, velocidad, tasa de rechazo y licencia) en lugar de por tablas publicadas. Está pensado para entornos con recursos limitados, donde modelos de más de 4,5B parámetros no caben en CPU, y con soporte declarado de inglés e hindi (indic). Su relevancia es de infraestructura más que de modelado: permite reproducir un stack agentico completo con `ollama run` en máquinas modestas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (pesos base Qwen/Qwen3.5-2B; Acronous no publica arquitectura propia) |
| Parametros totales | no disponible en detalle; modelo base de 2B (Qwen3.5-2B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (depende de las etiquetas disponibles en Ollama para `qwen3.5:2b`) |
| Idiomas soportados | en, hi |
| Licencia | apache-2.0 |
| Formato de pesos | Modelfile de Ollama + `model_catalog.json`; pesos base servidos vía Ollama (`qwen3.5:2b`) |

## Arquitectura y entrenamiento

Acronous v0.1 no entrena ni ajusta los pesos: hereda los de `Qwen/Qwen3.5-2B` y añade una capa de runtime. Esa capa se compone de un `Modelfile` para Ollama con parámetros fijados seguros para CPU, un system prompt propio, un registro de modelos (`model_catalog.json`) con autodescubrimiento de etiquetas instaladas y un script `model_registry.py` que ejecuta benchmarks sobre seis sondas locales por ciclo horario, con compuertas de RAM, disco, velocidad, rechazo y licencia, promocionando únicamente los ganadores medidos. La autodescarga de modelos está desactivada por defecto.

El runtime incluye además RAG con grafo de conocimiento y soporte de agentes y MCP. No se declara ningún proceso de RLHF, DPO o ajuste supervisado sobre los pesos base en esta versión; la atribución de los pesos permanece en los autores de Qwen y el código del runtime es Apache 2.0 (ver `NOTICE` en el repositorio de GitHub).

## Capacidades

- Generación de texto en inglés e hindi mediante los pesos base Qwen3.5-2B.
- Ejecución de agentes y razonamiento multi-paso sobre un runtime agentic propio.
- Integración con MCP para exponer y consumir herramientas.
- RAG con grafo de conocimiento como componente del runtime.
- Selección automática de modelo según mediciones locales de hardware (RAM, disco, velocidad).
- Perfil de ejecución autocontenido y self-hosted con Ollama, con parámetros seguros para CPU.
- Compatibilidad con la ruta compatible con OpenAI de Ollama, con la salvedad de que `think:false` debe fijarse en el punto de llamada para Qwen3.5.

## Casos de uso

- Asistente local en máquinas sin GPU: con un modelo de 2B en CPU y el `Modelfile` preconfigurado, permite desplegar un asistente conversacional en portátiles o servidores pequeños sin depender de API externas.
- Automatización con herramientas vía MCP: el runtime expone integración MCP, de modo que un agente puede invocar herramientas locales (ficheros, consultas, scripts) desde un único proceso en el propio host.
- Búsqueda y respuesta sobre documentación interna: la capa de RAG con grafo de conocimiento permite indexar documentos corporativos y responder consultas con recuperación contextual sin salir del perímetro local.
- Atención al usuario en inglés e hindi: el soporte declarado de ambos idiomas cubre casos de soporte bilingüe en mercados indios con un despliegue único.
- Selección de modelo para entornos con restricciones de hardware: el registro y las compuertas de RAM/disco/velocidad permiten decidir qué variante cuantizada ejecutar en cada máquina sin pruebas manuales.
- Demostración reproducible de stack agentico: el Space `Acronous/acronous-runtime-demo` y el repositorio de GitHub permiten a un equipo validar su flujo de agente con MCP antes de integrarlo en producción.
- Evaluación de licencias en entornos regulados: la compuerta de licencia del registro filtra candidatos y facilita desplegar solo modelos compatibles con la política interna (Apache 2.0 en este caso).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica explícitamente que las sondas de benchmark son compuertas de seguridad específicas del hardware, no benchmarks generales de capacidad.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible explícitamente; el modelo base es de 2B parámetros, por lo que la ejecución declarada es en CPU con RAM suficiente para la variante cuantizada elegida en Ollama.
- GPU recomendadas: no disponibles en la información proporcionada.
- Cabe en consumer GPU: el perfil está diseñado para CPU; no se especifican GPUs concretas.
- El autor señala que el alojamiento solo en CPU bloquea modelos de más de 4,5B parámetros.
- Opciones de despliegue: Ollama (`ollama create acronous -f Modelfile` tras `ollama pull qwen3.5:2b`), con ruta compatible con OpenAI de Ollama. No se mencionan vLLM, llama.cpp, TGI ni otras alternativas.
- Latencia y throughput estimados: no disponible. El selector de modelos mide velocidad local, pero no publica cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Acronous LLM Profile v0.1 | base 2B | no disponible | apache-2.0 | Hugging Face, Ollama (`hriteshkumarpatro/acronous`), GitHub | Perfil de runtime, no pesos propios |
| Qwen/Qwen3.5-2B | 2B | no disponible | apache-2.0 | Hugging Face, Ollama | Pesos base sobre los que opera Acronous |
| Otros perfiles/agentes sobre Ollama de tamano 2-3B | variable | no disponible | variable | variable | No disponible en la información proporcionada |

La comparativa detallada frente a modelos entrenados equivalentes no está disponible: Acronous no compite como modelo base, sino como capa de ejecución y orquestación sobre Qwen3.5-2B.

## Limitaciones y advertencias

- No hay ajuste fino de los pesos base en v0.1; las capacidades dependen del modelo Qwen3.5-2B elegido.
- El alojamiento solo en CPU excluye modelos de más de 4,5B parámetros.
- Es obligatorio fijar `think:false` en el punto de llamada cuando se usa la ruta compatible con OpenAI de Ollama para Qwen3.5; de lo contrario puede haber incompatibilidades con etiquetas think.
- Las sondas de benchmark son compuertas de seguridad dependientes del hardware y no miden capacidad general; no deben usarse como comparativa de calidad frente a otros modelos.
- No se documentan sesgos, tasas de alucinación ni longitud de contexto máxima en la información disponible.
- Restricción de licencia: el código del runtime es Apache 2.0 y los pesos heredan la licencia Apache 2.0 de Qwen; debe revisarse el `NOTICE` del repositorio de GitHub para los términos de atribución.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: nivel de validación comunitaria bajo.
- El conjunto `Acronous/indic-folder-instruct` se anuncia como pendiente de publicación pública; su disponibilidad no está garantizada.

## Enlaces

- Hugging Face: https://huggingface.co/Acronous/Acronous-LLM-Profile
- GitHub: https://github.com/hriteshkumarpatro-design/Acronous-LLM
- Ollama: `ollama run hriteshkumarpatro/acronous`
- Space de demostración: `Acronous/acronous-runtime-demo`
- Dataset (pendiente de publicación): `Acronous/indic-folder-instruct`
- Modelo base: `Qwen/Qwen3.5-2B`
