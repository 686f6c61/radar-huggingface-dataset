# Fally00/Aurora-4B-Defender-GGUF

## Resumen

Aurora-4B-Defender (GGUF — Q4_K_M) es un ajuste fino cuantizado en 4 bits del modelo Qwen/Qwen3-4B, publicado por el usuario Fally00. Está orientado a ciberseguridad y defensa de endpoints en Windows, y forma parte de Aurora-ML, una plataforma de defensa local-first con reconocimiento de carga de trabajo. El modelo se distribuye en formato GGUF Q4_K_M (~2,33 GB en disco) para su ejecución con llama.cpp / llama-server.

Se entrenó mediante QLoRA de 4 bits NF4 con enmascaramiento de pérdida solo en el asistente y con el modo de razonamiento desactivado (enable_thinking=False), sobre 1.582 conversaciones verificadas de defensa de endpoints, grounding de telemetría, defensa frente a inyección de prompts y preguntas y respuestas generales. Su relevancia ahora radica en que ofrece capacidades de análisis de seguridad y propuesta de contención de forma completamente local, con cero acceso a shell o sistema de archivos y con aprobación explícita del operador.

Con 4.022.468.096 parámetros totales y licencia Apache 2.0, está pensado para entornos en los que la privacidad y la latencia baja importan, como estaciones de trabajo de operadores de seguridad, y no requiere servicios en la nube.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | transformer decoder-only (heredada de Qwen/Qwen3-4B) con etiquetas think desactivadas en el ajuste |
| Parametros totales | 4.022.468.096 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (GGUF); KV cache recomendada en q8_0 |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF |
| Modelo base | Qwen/Qwen3-4B |
| Fecha de creacion | 2026-12-23 |
| Tamano del repositorio | 2.5 GB |
| Tamano del archivo | ~2.33 GB en disco |
| SHA-256 | 40407f1f8334f55018120056639d91edc38fd5468c32c65fe9bcb0d34510bce3 |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura transformer decoder-only densa de Qwen/Qwen3-4B con 4.022 millones de parámetros. El ajuste se realizó con QLoRA de 4 bits NF4, aplicando enmascaramiento de pérdida únicamente en los tokens del asistente. Durante el entrenamiento se mantuvo desactivado el modo de razonamiento explícito (enable_thinking=False), de modo que el modelo responde de forma directa sin emplear etiquetas think.

El conjunto de entrenamiento comprendió 1.582 conversaciones verificadas orientadas a defensa de endpoints, grounding de telemetría, defensa frente a inyección de prompts y preguntas y respuestas de uso general. No se especifican detalles sobre número de tokens de entrenamiento, composición exacta del dataset, ni si hubo RLHF o DPO.

## Capacidades

- Generación de texto orientada a tareas de defensa de endpoints y análisis de telemetría de seguridad.
- Grounding de telemetría: análisis de eventos y señales del entorno con las que se le proporciona contexto.
- Defensa frente a inyección de prompts, entrenado específicamente para robustecer respuestas ante intentos de manipulación.
- Propuesta de acciones de contención en modo propose-only, sin acceso a shell ni al sistema de archivos.
- Conversación multi-turno (pipeline conversational).
- Preguntas y respuestas generales en inglés.
- Compatibilidad con endpoints de API compatibles con OpenAI (tag endpoints_compatible).
- Operación local sobre GPU mediante llama-server.exe con descarga a 0 MB de VRAM al cerrarse, quedar inactivo o durante juegos.

## Casos de uso

- Análisis de telemetría de seguridad en el endpoint: el modelo recibe eventos las señales del sistema y propone hipótesis de incidente con grounding, adecuado por su entrenamiento específico en telemetría y su modo propose-only.
- Asistente de un operador SOC en escritorio Windows: permite conversaciones multi-turno para investigar alertas localmente, sin enviar datos a la nube y con descarga de VRAM cuando no se usa.
- Defensa frente a inyección de prompts en pipelines locales: útil cuando el endpoint procesa texto de terceros y se necesita un modelo entrenado para resistir intentos de manipulación.
- Propuesta de contención con aprobación humana: integrado en Aurora-ML, genera propuestas de contención que pasan por listas de permitidos del OS (SafetyPolicy) y requieren aprobación explícita del operador.
- Aplicaciones de privacidad alta en estaciones de trabajo: al ejecutarse localmente en GGUF, permite mantener los datos de seguridad dentro del equipo.
- Evaluación de políticas de seguridad: su naturaleza propose-only y sus restricciones de cero acceso lo hacen útil como componente analítico de referencia en flujos de decisión con intervención humana.
- Integración en herramientas CLI de seguridad: la instalación de un solo comando (aurora-cli llm install) y el servidor llama.cpp facilitan su integración en utilidades para desarrolladores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: ~2,6–2,7 GB activos con KV cache en q8_0 y Flash Attention.
- Tamaño en disco: ~2,33 GB para el archivo Q4_K_M; repositorio de 2,5 GB.
- Compatibilidad con GPU de consumo: sí; al ocupar menos de 3 GB de VRAM cabe en cualquier GPU con al menos 4 GB (por ejemplo, RTX 3050 o superiores).
- GPU recomendadas: cualquiera con 4 GB o más; el autor no recomienda modelos concretos.
- Despliegue: llama.cpp mediante llama-server.exe con --n-gpu-layers 999; instalación integrada con aurora-cli.
- Descarga de memoria: 0 MB de VRAM cuando el servidor se cierra, queda inactivo o durante juegos.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Aurora-4B-Defender-GGUF | 4.022 M | no disponible | Q4_K_M (GGUF) | Apache 2.0 | Hugging Face |
| Qwen/Qwen3-4B (base) | ~4.000 M | no disponible | multiples (safetensors, GGUF) | no disponible | Hugging Face |
| Alternativas de seguridad locales | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El modelo se entrenó solo en inglés; no hay soporte multilingüe documentado.
- No se dispone de datos sobre la longitud de contexto máxima; no conviene asumir ventanas largas.
- Riesgo de alucinación presente como en cualquier modelo de lenguaje; en contexto de seguridad, las propuestas deben validarse mediante las listas de permitidos y la aprobación del operador.
- El modelo es propose-only y no tiene acceso a shell ni al sistema de archivos; no ejecuta acciones por sí mismo.
- Licencia Apache 2.0: permite uso comercial siempre que se respeten sus condiciones (incluida la atribución).
- No se han publicado benchmarks, por lo que su rendimiento comparado no está cuantificado.
- El repositorio pertenece a un autor individual con pocas descargas y likes; conviene evaluar el modelo en el entorno concreto antes de usarlo en producción.
- El modelo está diseñado específicamente para Aurora-ML y defensa de endpoints; fuera de ese dominio su comportamiento no está validado.

## Enlaces

- [Repositorio en Hugging Face: Fally00/Aurora-4B-Defender-GGUF](https://huggingface.co/Fally00/Aurora-4B-Defender-GGUF)
- [Modelo base: Qwen/Qwen3-4B](https://huggingface.co/Qwen/Qwen3-4B)
- [Proyecto Aurora-ML en GitHub](https://github.com/Fally00/Aurora-ML)
- [Binarios de llama.cpp (enlace de instalación del model card)](https://github.com/ggml-org/llama.cpp/releases/download/b13661/llama-b13661-bin-win-vulkan-x64.zip)
