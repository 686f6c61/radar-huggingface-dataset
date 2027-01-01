# Acronous/Acronous-LLM-Profile

## Resumen

Acronous LLM Runtime Profile v0.1 es un perfil de ejecución para Ollama publicado por Acronous, no un conjunto de pesos entrenados. Sobre los pesos base de Qwen/Qwen3.5-2B (Apache 2.0), el repositorio aporta el Modelfile con system prompt, parámetros fijados seguros para CPU, un registro de modelos con selección automática basada en benchmarks locales, RAG con grafo de conocimiento, memoria episódica y un runtime agéntico con soporte JSON-RPC 2.0 de MCP.

El objetivo es ofrecer un stack autoalojado que descubra las etiquetas de Ollama instaladas, evalúe como máximo un candidato por ciclo horario con 6 sondas locales y promueva únicamente ganadores medidos, aplicando puertas de RAM, disco, velocidad, rechazo y licencia. El auto-pull está desactivado por defecto. Está orientado a despliegues en dispositivo con recursos limitados y a usuarios que trabajan con inglés e hindi en escenarios agénticos.

Su relevancia actual es acotada: se publica como alternativa reproducible y auditable para ejecutar un modelo de 2B con herramientas de agente en local, sin depender de APIs externas. El autor declara explícitamente que en v0.1 no hay ajuste fino de los pesos base.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | No disponible (perfil de ejecución sobre Qwen/Qwen3.5-2B; arquitectura del modelo base no detallada en la información proporcionada) |
| Parámetros totales | 2B (según el modelo base Qwen/Qwen3.5-2B) |
| Parámetros activos | No aplica (no se indica que el modelo base sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible (se ejecuta mediante etiquetas de Ollama; no se detallan cuantizaciones concretas) |
| Idiomas soportados | Inglés (en) e hindi (hi) |
| Licencia | Apache 2.0 |
| Formato de pesos | Configuración de Ollama (Modelfile); pesos base de Qwen/Qwen3.5-2B gestionados por Ollama |

## Arquitectura y entrenamiento

El repositorio no contiene pesos entrenados propios en v0.1. Los pesos base son Qwen/Qwen3.5-2B, con licencia Apache 2.0, y la contribución de Acronous se limita a la capa de ejecución: system prompt, parámetros fijados para ejecución segura en CPU, selector de modelos basado en benchmarks, RAG con grafo de conocimiento, memoria episódica y runtime agéntico con MCP (JSON-RPC 2.0).

El proceso de selección de modelos (`model_registry.py`) descubre las etiquetas de Ollama instaladas, ejecuta como máximo una evaluación por ciclo horario sobre 6 sondas locales y aplica puertas de RAM, disco, velocidad, rechazo y licencia antes de promover un candidato. El autor advierte que estas sondas son puertas de seguridad específicas del hardware, no benchmarks generales de capacidad. No se han publicado detalles sobre datos de entrenamiento, número de tokens, composición del dataset ni métodos de alineación como RLHF o DPO para el modelo base en la información disponible.

## Capacidades

- Generación de texto en inglés e hindi mediante el modelo base Qwen/Qwen3.5-2B.
- Ejecución local autoalojada con Ollama (`ollama run acronous`).
- Selección automática de modelo respaldada por benchmarks locales con puertas de recursos.
- Recuperación aumentada (RAG) con grafo de conocimiento.
- Memoria episódica para conversaciones y agentes.
- Runtime agéntico con soporte de MCP sobre JSON-RPC 2.0.
- Lectura y creación de carpetas en el dispositivo, gratuita en todos los planes; el análisis de carpetas en línea es de solo lectura y en memoria, sin almacenamiento en servidor.
- Compatibilidad declarada con la ruta OpenAI-compatible de Ollama para Qwen3.5, con la advertencia de fijar `think:false` en el punto de llamada (etiquetas think desactivadas).
- Interfaz distribuida como paquete de Python (`pip install acronous`) y de npm (`npm i acronous`).

## Casos de uso

- Asistente de desarrollo autoalojado: el runtime se integra en un flujo local con Ollama y herramientas MCP para consultar documentación y ejecutar tareas de agente sin salida de datos a servidores externos.
- Atención al cliente en inglés e hindi: el modelo base y el runtime permiten gestionar conversaciones multilingües en local con memoria episódica, útil para pymes con requisitos de privacidad.
- Análisis de carpetas en el dispositivo: la lectura y creación de carpetas es gratuita en todos los planes y el análisis en línea es de solo lectura, adecuado para clasificar documentación local sin copiar ficheros a la nube.
- Sistemas RAG sobre documentación interna: el grafo de conocimiento y el pipeline de recuperación permiten responder preguntas sobre corpus privados ejecutando todo el stack en la máquina del usuario.
- Agentes con herramientas mediante MCP: la implementación de JSON-RPC 2.0 permite conectar servidores de herramientas locales y encadenar pasos en un flujo agéntico.
- Selección dinámica de modelo en estaciones de trabajo con hardware heterogéneo: el registro de modelos evalúa candidatos de Ollama y aplica puertas de RAM y disco, apropiado para equipos donde no todos los modelos caben en todos los nodos.
- Evaluación reproducible de candidatos: las 6 sondas locales sirven como puertas de seguridad por hardware para descartar modelos que no cumplen requisitos de latencia o rechazo antes de desplegarlos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; depende de la cuantización elegida para Qwen/Qwen3.5-2B en Ollama.
- GPU recomendadas: no disponible.
- Cabe en GPU de consumo: no confirmado en la información disponible; el perfil está orientado a ejecución segura en CPU.
- Limitación declarada: el alojamiento solo en CPU bloquea modelos de más de 4,5B, por lo que el perfil está pensado para modelos de 2B como el base.
- Opciones de despliegue: Ollama con el Modelfile publicado (`ollama pull qwen3.5:2b`, `ollama create acronous -f Modelfile`, `ollama run acronous`); paquetes `acronous` en PyPI y npm.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Acronous LLM Runtime Profile v0.1 | 2B (base Qwen/Qwen3.5-2B) | No disponible | Apache 2.0 | Hugging Face, Ollama, PyPI, npm, Space | Perfil de ejecución; sin ajuste fino en v0.1 |
| Qwen/Qwen3.5-2B | 2B | No disponible | Apache 2.0 | Hugging Face, Ollama | Modelo base de Acronous; sin runtime agéntico propio |
| Otros modelos comparables | No disponible | No disponible | No disponible | No disponible | No se conocen alternativas equivalentes en la información proporcionada |

## Limitaciones y advertencias

- En v0.1 no hay ajuste fino de los pesos base: las capacidades idiomáticas y de razonamiento dependen íntegramente de Qwen/Qwen3.5-2B.
- El hospedaje solo con CPU impide ejecutar modelos de más de 4,5B.
- Con la ruta OpenAI-compatible de Ollama, Qwen3.5 requiere fijar `think:false` en el punto de llamada para evitar problemas de compatibilidad (etiquetas think desactivadas).
- Las sondas de benchmark son puertas de seguridad específicas del hardware y no miden capacidad general.
- Riesgo de alucinación inherente al modelo base de 2B; no se documenta en la información disponible ningún mecanismo de verificación de respuestas.
- Idiomas soportados limitados a inglés e hindi; no se declara cobertura de castellano.
- El auto-pull de modelos está desactivado por defecto, por lo que el usuario debe instalar manualmente los candidatos.
- Repositorio con 0 descargas y 1 me gusta en el momento de la consulta: madurez y soporte comunitario muy limitados.
- Se recomienda revisar el fichero `NOTICE` del repositorio de GitHub para las condiciones de atribución de los pesos base.

## Enlaces

- Hugging Face: https://huggingface.co/Acronous/Acronous-LLM-Profile
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- GitHub: https://github.com/hriteshkumarpatro-design/Acronous-LLM
- Dataset: https://huggingface.co/datasets/Acronous/indic-folder-instruct
- Space de demostración: https://huggingface.co/spaces/Acronous/acronous-runtime-demo
- Ollama: `ollama run hriteshkumarpatro/acronous`
- PyPI: `pip install acronous`
- npm: `npm i acronous`
