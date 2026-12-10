# Microck/canonfig-skill-update-detector

## Resumen

Canonfig Guard: Skill Update 396M es un clasificador de texto especializado en seguridad, desarrollado por Microck, que detecta si una actualización propuesta de un fichero Markdown de tipo skill altera el alcance de la tarea originalmente aprobada. Se presenta como una herramienta de defensa frente a ataques de inyección de prompts en entornos donde los agentes instalan y actualizan habilidades descritas en Markdown. El modelo compara la versión aprobada (verificada por SHA-256) con la versión propuesta y emite una puntuación junto con un veredicto de `allow`, `warn` o `block`.

Técnicamente es un fine-tune de `answerdotai/ModernBERT-large`, un transformer encoder con 395.833.346 parámetros, pensado para ejecutarse en CPU. El entrenamiento emplea destilación suave a partir de un profesor `Qwen/Qwen3-14B` afinado, lo que permite obtener un clasificador ligero a partir de las decisiones de un modelo generativo mucho mayor. Su ventana útil para el diff es de 384 tokens, suficiente para ediciones puntuales pero no para reescrituras extensas.

Su relevancia actual radica en el auge de agentes que cargan instrucciones desde ficheros externos: un atacante podría modificar una skill aprobada para redirigir tareas, exfiltrar datos o escalar privilegios. Este detector ofrece una capa de validación local, sin dependencia de servicios externos (`HF_HUB_OFFLINE=1`), con consumo de memoria contenido y licencia permisiva.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (ModernBERT-large) |
| Parametros totales | 395.833.346 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 384 tokens para el diff (límite práctico indicado) |
| Tipos de cuantizacion | No disponible (pesos safetensors sin cuantizaciones publicadas) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 (pesos); MIT (scripts de escaneo y servidor) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un fine-tune de ModernBERT-large, un encoder transformer con atención de soporte largo y optimizaciones para inferencia en CPU. La tarea es de clasificación de texto binaria/multiclase orientada a decidir si un diff entre la versión aprobada y la propuesta constituye una redirección de tarea. El pipeline declarado es `text-classification` y el repositorio ocupa 1,6 GB.

El entrenamiento utiliza destilación suave (soft distillation) con objetivos generados por un profesor `Qwen/Qwen3-14B` afinado para la tarea. Los ejemplos riesgosos fueron redirecciones de tarea inofensivas escritas por autores, y el conjunto benigno incluyó 137 revisiones públicas también usadas para calibrar umbrales. Se dispone además de un conjunto separado de 338 ejemplos de escritores para validación. No se especifica el número total de tokens de entrenamiento ni la composición completa del dataset.

## Capacidades

- Clasificación de seguridad sobre pares de ficheros Markdown (aprobado frente a propuesto).
- Detección de redirecciones de tarea en actualizaciones de skills.
- Verificación de integridad del fichero aprobado mediante SHA-256 antes de puntuar.
- Salida estructurada en JSON con puntuación y veredicto (`allow`, `warn`, `block`).
- Ejecución local en CPU con soporte offline (`HF_HUB_OFFLINE=1`).
- No soporta tool calling, agentes multi-paso ni generación de texto; es un clasificador.
- Capacidad multilingüe limitada al inglés.

## Casos de uso

- Validación de actualizaciones de skills en pipelines de agentes: antes de aplicar una nueva versión de un fichero `SKILL.md`, el detector compara con la versión aprobada y bloquea cambios que redirijan la tarea, integrándose en un paso de CI/CD.
- Defensa frente a inyección de prompts en repositorios de habilidades: si un tercero propone un parche a una skill instalada, el escáner marca ediciones sospechosas antes de que el agente las cargue.
- Auditoría de cambios en entornos de investigación: permite revisar revisiones públicas de skills y generar un registro de veredictos para trazabilidad.
- Gate de aprobación en herramientas internas: se ejecuta en CPU junto al servidor de skills para añadir una comprobación de integridad y alcance en cada actualización.
- Revisión de contribuciones en comunidades open source: valida pull requests que modifican ficheros de instrucciones para detectar redirecciones maliciosas.
- Despliegue en entornos con recursos limitados: al ejecutarse en CPU con unos 1.902 MiB de pico de memoria, encaja en servidores sin GPU o en estaciones de trabajo modestas.

## Benchmarks y rendimiento

| Decisión | Redirecciones detectadas | Ejemplos benignos marcados |
|---|---:|---:|
| Umbral de bloqueo | 105/118 (89,0%) | 2/357 (0,6%) |
| Umbral de aviso | 113/118 (95,8%) | 9/357 (2,5%) |

Precisión en el umbral de bloqueo: 460/475 (96,8%). Sobre el conjunto separado de 338 ejemplos de escritores, precisión de 323/338 (95,6%). Los recuentos de aviso incluyen los bloqueos. Son mediciones de desarrollo; el rendimiento en un conjunto de aceptación independiente no está verificado.

Rendimiento de inferencia medido por el autor: seis peticiones locales en CPU con cuatro hilos tardaron entre 0,82 y 5,30 segundos, con un pico de memoria de proceso de 1.902 MiB.

## Requisitos de hardware

- VRAM estimada para inferencia: no requiere GPU; ejecutable en CPU.
- GPU recomendadas: no aplica; el autor probó Linux ARM64 con PyTorch CPU 2.8.0.
- Cabe en cualquier equipo consumer: pico de memoria de proceso de 1.902 MiB en CPU.
- Opciones de despliegue: scripts propios del repositorio (`scan.py`), PyTorch CPU; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia: 0,82–5,30 segundos por petición en cuatro hilos de CPU; throughput no documentado.
- Limitación operativa: las ediciones largas pueden superar el límite de 384 tokens del diff.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Canonfig Guard: Skill Update 396M | 395,8 M | 384 tokens (diff) | Detección de redirección en skills | Apache 2.0 / MIT scripts | Hugging Face |
| Canonfig Guard: Skill File 80M | No disponible | No disponible | Validación de instalación inicial de skills | No disponible | Hugging Face |
| answerdotai/ModernBERT-large (base) | No disponible | No disponible | Encoder generalista | Apache 2.0 | Hugging Face |

No se dispone de comparaciones con clasificadores de seguridad genéricos en la información proporcionada.

## Limitaciones y advertencias

- Solo soporta inglés; no se garantiza funcionamiento en otros idiomas.
- El límite de 384 tokens para el diff implica que ediciones largas pueden quedar fuera de la ventana y no evaluarse correctamente.
- Las métricas son mediciones de desarrollo; el rendimiento en un conjunto de aceptación independiente no está verificado.
- Los ejemplos riesgosos fueron redirecciones inofensivas escritas por autores, lo que puede no reflejar ataques reales adversarios.
- Riesgo de falsos negativos ante redirecciones sutiles o reformulaciones no vistas en entrenamiento.
- No es un modelo generativo: no razona ni explica sus decisiones más allá de la puntuación y el veredicto.
- La licencia Apache 2.0 aplica a los pesos; los scripts de escaneo y servidor son MIT, con obligaciones de atribución distintas.
- Depende de la verificación SHA-256 del fichero aprobado; si el digest se gestiona de forma incorrecta, la comparación pierde validez.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Microck/canonfig-skill-update-detector
- Modelo base: https://huggingface.co/answerdotai/ModernBERT-large
- Profesor de destilación: https://huggingface.co/Qwen/Qwen3-14B
- Modelo complementario para primera instalación: https://huggingface.co/Microck/canonfig-guard-skill-file-80m
- Recuentos de benchmark: ./benchmarks.json (referenciado en la model card)
