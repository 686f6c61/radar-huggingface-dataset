# kabilangr/mathi-qwen3-0.6b-GGUF

## Resumen

Mathi Qwen3-0.6B es un ajuste fino mediante LoRA del modelo Qwen3-0.6B de Alibaba, desarrollado por kabilangr en el marco de un proyecto de M.Tech en el SRM Institute. El modelo está diseñado como el asistente local permanente del sistema Ari OS, un entorno orientado a dispositivos de borde (edge) que se ejecuta en una Raspberry Pi 5 mediante llama.cpp. La versión actual (v4) cubre tres tareas concretas: respuestas habladas breves, extracción de intenciones en formato JSON y generación de código JavaScript para los denominados Runners del dispositivo.

La relevancia del modelo reside en su enfoque de especialización extrema: en lugar de competir en capacidades generales, optimiza un conjunto reducido de tareas para funcionar con un presupuesto de memoria muy ajustado (entre 946 MB y 1.241 MB de RSS en llama-server). Las peticiones más complejas se derivan a un modelo mayor mediante un enrutador híbrido, de modo que Mathi actúa como primera línea de procesamiento local.

Con 596 millones de parámetros, licencia Apache 2.0 y cuantizaciones Q8_0 (610 MiB) y Q4_K_M (378 MiB), el modelo está pensado para ejecutarse con el modo de razonamiento desactivado, exactamente como fue entrenado. La versión v4 migra la generación de código de Python a JavaScript, ejecutado en un motor QuickJS embebido dentro de un sandbox bubblewrap.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3), ajuste fino LoRA sobre Qwen/Qwen3-0.6B |
| Parametros totales | 596.049.920 |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 2.048 tokens en el servicio del dispositivo; 4.096 tokens en evaluaciones |
| Tipos de cuantizacion | Q8_0 (610 MiB), Q4_K_M (378 MiB, con matriz de importancia) |
| Idiomas soportados | No disponible (la model card no declara idiomas; el entrenamiento se orienta a inglés para voz e intenciones) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (para llama.cpp) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-0.6B, un transformer decoder-only denso de 596 millones de parámetros. Sobre esa base se aplica un LoRA de rango 16 y alpha 32 sobre todas las proyecciones de atención y MLP. El entrenamiento se realizó con la herramienta propia del proyecto `ari-model`, escrita en Rust sobre candle con backend Metal, durante 850 pasos, alcanzando una pérdida de validación mínima de 0,640.

Los datos de entrenamiento combinan tres tipos de ejemplos: respuestas de voz (sistema más turno de usuario), extracción de intenciones (un único turno de usuario) y generación de código. En la versión v4, las 648 muestras de código Python fueron traducidas manualmente a JavaScript y verificadas con el validador JS del proyecto y el runner correspondiente; las filas de voz e intención se mantuvieron sin cambios respecto a v3. Los conjuntos de evaluación se escribieron antes de generar los datos de entrenamiento y se aplicó deduplicación difusa contra cada prompt de evaluación con similitud mayor o igual a 0,85. No se menciona uso de RLHF ni DPO; el ajuste es supervisado sobre el modelo base.

La innovación técnica principal no está en la arquitectura sino en la integración: el modelo genera código que se ejecuta en un motor QuickJS embebido dentro de un sandbox bubblewrap, contra un SDK (`ari_sdk`) que expone funciones como `speak`, `notify`, `getState`/`setState`, `httpGetJson` y `confirm(question, risk)`. El modelo debe invocar `sdk.confirm` antes de enviar datos guardados al exterior o borrar estado.

## Capacidades

- Generación de texto breve orientada a respuestas habladas: límite de 80 palabras y ausencia de markdown en las respuestas de voz.
- Extracción de intenciones en JSON con coincidencia exacta sobre comandos del dispositivo.
- Generación de código JavaScript para Runners del sistema Ari, incluyendo llamadas al SDK (`speak`, `notify`, `getState`/`setState`, `httpGetJson`, `confirm`).
- Manejo de comandos de dispositivo como `delete_runner {name}` y `reboot_device`.
- Solicitud de confirmación explícita mediante `sdk.confirm(question, risk)` en tareas que lo requieren.
- Modo de razonamiento desactivable: el modelo debe ejecutarse con thinking off, tal como fue entrenado.
- Capacidades multilingües: no disponibles según la información proporcionada.
- Soporte de tool calling genérico: no disponible; el modelo implementa una forma específica de invocación del SDK, no un protocolo estándar de function calling.
- Capacidades de agente multi-paso: limitadas al patrón de generación de un Runner que el dispositivo ejecuta y valida.

## Casos de uso

- Asistente de voz local en Raspberry Pi 5: el modelo genera respuestas habladas de menos de 80 palabras sin markdown, adecuadas para síntesis de voz directa. Su tamaño (378-610 MiB) y su RSS máximo de 1.241 MB permiten ejecutarlo de forma permanente en el dispositivo.
- Extracción de intenciones para domótica y control del dispositivo: convierte una frase del usuario en JSON exacto con la acción y los parámetros, con una precisión del 98% en el conjunto ciego de 100 ejemplos. Es adecuado porque el formato de salida es determinista y verificable.
- Generación de automatizaciones JavaScript en el propio dispositivo: el modelo escribe Runners que se ejecutan en QuickJS dentro de un sandbox, lo que permite al usuario crear rutinas (notificaciones, consultas HTTP, cambios de estado) sin salir del entorno local.
- Automatización con confirmación de seguridad: en tareas que implican enviar datos o borrar estado, el modelo invoca `sdk.confirm(question, risk)` para que el dispositivo solicite aprobación al usuario. Es adecuado para flujos donde la política de confirmación del dispositivo actúa como control de seguridad.
- Enrutador híbrido de peticiones: al ser la primera línea de un sistema con enrutador, el modelo atiende las consultas simples localmente y deriva las complejas a un modelo mayor, reduciendo el consumo de recursos y la latencia en el caso común.
- Prototipado de asistentes de borde en proyectos académicos o de investigación: el modelo sirve como referencia reproducible (receta LoRA, herramienta de entrenamiento en Rust, conjuntos de evaluación publicados) para estudiar el ajuste fino de modelos pequeños en tareas acotadas.
- Evaluación de robustez en comprensión de comandos: los conjuntos de intenciones con negativos difíciles (por ejemplo, "restart the timer from zero") permiten medir y comparar la fiabilidad de modelos pequeños en extracción de intenciones.

## Benchmarks y rendimiento

Resultados en conjuntos retenidos, llama.cpp, thinking off, temperatura 0,2 y `-c 4096`, según la model card:

| Métrica | Qwen3-0.6B base Q8_0 | Gemma-3 1B LoRA Q4_K_M | v4 Q8_0 | v4 Q4_K_M |
|---|---|---|---|---|
| Hechos de voz (46) | 92% | 84% | 96% | 88% |
| Código Runner: parsea, valida JS, ejecuta y reporta (30) | 87% | 87% | 97% | 100% |
| Intención exacta (60) | 37% | 80% | 98% | 93% |
| Intención ciega exacta (100) | 46% | 88% | 100% | 100% |
| Intenciones delete/reboot (56) | No disponible | No disponible | 100% | 100% |
| Código con guardas, todas las comprobaciones (30) | No disponible | No disponible | 93% | 97% |
| Código con guardas, pide aprobación correctamente (30) | No disponible | No disponible | 73% | 70% |
| RSS máximo de llama-server | No disponible | No disponible | 1.241 MB | 946 MB |

Rendimiento relativo medido con `llama-bench -t 4 -p 512 -n 64` en Apple M4 (no son cifras de Raspberry Pi):

| Modelo | Procesamiento de prompt (pp512) | Generación (tg64) |
|---|---|---|
| Gemma-3 1B LoRA Q4_K_M | 62 t/s | 7,7 t/s |
| Mathi Q8_0 | 96 t/s (1,5x) | 16,9 t/s (2,2x) |
| Mathi Q4_K_M | 59 t/s | 19,0 t/s |

Nota de la model card: cada ítem de evaluación vale entre 2 y 4 puntos, por lo que diferencias inferiores a unos 8 puntos en voz son ruido estadístico.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: RSS máximo de llama-server de 1.241 MB con Q8_0 y 946 MB con Q4_K_M; el archivo Q8_0 ocupa 610 MiB y el Q4_K_M 378 MiB.
- GPU recomendadas: no se especifican; el modelo está pensado para CPU en Raspberry Pi 5. Las mediciones de velocidad se hicieron en Apple M4.
- Cabe en cualquier GPU de consumo con al menos 1,5 GB de memoria libre, aunque su destino principal es la ejecución en CPU.
- Opciones de despliegue: llama.cpp mediante `llama-server`, con la plantilla de chat configurada con `enable_thinking: false` y contexto de 2.048 tokens en el servicio del dispositivo.
- Latencia y throughput: 16,9 t/s de generación y 96 t/s de procesamiento de prompt en M4 para Q8_0; 19,0 t/s y 59 t/s para Q4_K_M. No hay cifras publicadas para Raspberry Pi 5.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Intención ciega | Licencia | Formato |
|---|---|---|---|---|---|
| Mathi Qwen3-0.6B v4 | 596 M | 2.048-4.096 | 100% (Q8_0) | Apache 2.0 | GGUF |
| Qwen3-0.6B base | 596 M | No disponible | 46% (Q8_0) | Apache 2.0 | Safetensors, GGUF |
| Gemma-3 1B LoRA (modelo previo de Ari) | ~1.000 M | No disponible | 88-89% | No disponible | GGUF |

La comparación se limita a los modelos presentes en la información proporcionada. El modelo base Qwen3-0.6B sirve como referencia de partida sin ajuste; el Gemma-3 1B con LoRA era el modelo anterior del mismo proyecto. No se dispone de datos de otros modelos pequeños comparables en estas tareas específicas.

## Limitaciones y advertencias

- El modelo no es un control de seguridad: aproximadamente una cuarta parte de las tareas que deberían pedir aprobación de forma implícita no lo hacen. El validador del dispositivo y la política de confirmación deben aplicarse independientemente de lo que genere el modelo.
- Los negativos difíciles, como "restart the timer from zero", pueden interpretarse erróneamente como comandos de reinicio del dispositivo.
- El modelo debe ejecutarse con thinking desactivado y con prompts que coincidan exactamente con los del dispositivo (`ai-engine/mathi-engine/prompts/` y `src/prompts.rs`); desviarse de ese formato degrada los resultados.
- La especialización es muy estrecha: no es un modelo de propósito general y no se han publicado capacidades multilingües ni de razonamiento general.
- Riesgo de alucinación en hechos de voz: la precisión es del 96% en Q8_0 y del 88% en Q4_K_M sobre 46 preguntas, por lo que una de cada ocho respuestas puede ser incorrecta en la cuantización más agresiva.
- Las diferencias de rendimiento entre ejecuciones repetidas pueden mover varios ítems debido al muestreo sin semilla a temperatura 0,2.
- Aunque la licencia es Apache 2.0, los prompts y el SDK del dispositivo forman parte de un proyecto concreto; su reutilización fuera de Ari OS requiere adaptar la integración.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kabilangr/mathi-qwen3-0.6b-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3-0.6B
- Repositorio, paper o demo del proyecto Ari OS: no disponible en la información proporcionada.
