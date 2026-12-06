# flintglass/PrismCode-8B-GGUF

## Resumen

PrismCode-8B es un modelo especializado en generación de código Python, desarrollado por flintglass y construido sobre Qwen/Qwen3-8B mediante entrenamiento con RLVR (Reinforcement Learning with Verifiable Rewards) en régimen on-policy. El modelo base cuenta con 8.190.735.360 parámetros y la versión aquí descrita es la cuantización GGUF publicada en el repositorio flintglass/PrismCode-8B-GGUF, pensada para su ejecución en llama.cpp y Ollama.

La relevancia de esta ficha radica en que el autor declara un barrido completo en tres benchmarks de código (HumanEval+, MBPP+ y un conjunto propio fuera de distribución llamado PrismCode-Hard), con mejoras medibles respecto al modelo de partida. El modelo se distribuye bajo licencia Apache 2.0, lo que facilita su integración en productos comerciales sin las restricciones habituales de otras licencias de pesos abiertos.

El repositorio GGUF ofrece cuatro niveles de cuantización (Q4_K_M, Q5_K_M, Q6_K y Q8_0) con tamaños que van de aproximadamente 5,0 GB a 8,7 GB, lo que lo hace desplegable en portátiles con 8 GB de VRAM en el nivel más bajo. La información disponible sobre arquitectura interna, datos de entrenamiento y benchmarks comparativos es limitada; los datos que no constan se indican explícitamente como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer derivado de Qwen3-8B (detalles internos no disponibles) |
| Parametros totales | 8.190.735.360 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la model card; el ejemplo de despliegue usa `--ctx-size 16384` |
| Tipos de cuantizacion | Q4_K_M, Q5_K_M, Q6_K, Q8_0 |
| Idiomas soportados | Ingles (segun metadatos de la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (repositorio de cuantizaciones); pesos originales del modelo base no disponibles en esta ficha |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3-8B, un transformer de 8.190 millones de parámetros. Sobre esa base, flintglass aplica un entrenamiento de refuerzo con recompensas verificables (RLVR) en régimen on-policy, es decir, con datos generados por el propio modelo durante el proceso de entrenamiento y validados automáticamente mediante tests. El dominio de especialización declarado es la programación en Python. La model card no detalla el número de tokens de entrenamiento, la composición exacta del dataset, ni si se aplicaron fases adicionales de SFT, DPO o RLHF; estos datos figuran como no disponibles.

La innovación técnica destacable es el uso de RLVR puro sobre una base ya competente, lo que según el autor se traduce en un barrido completo en tres benchmarks de código, incluido un conjunto fuera de distribución propio (PrismCode-Hard) con una mejora de 2,45 puntos. No se documentan innovaciones de atención, decodificación especulativa ni arquitecturas híbridas en la información proporcionada.

## Capacidades

- Generación de código Python, con especialización declarada en tareas de programación verificables.
- Razonamiento aplicado a resolución de problemas de código y depuración.
- Conversación multi-turno (etiqueta `conversational` en los metadatos del repositorio).
- Compatibilidad con endpoints (etiqueta `endpoints_compatible`), lo que sugiere integración con infraestructuras de inferencia estándar.
- Ejecución local mediante llama.cpp y Ollama, con soporte de plantilla de chat vía `--jinja`.
- Capacidades multilingües limitadas al inglés según los metadatos; no se declaran otros idiomas.
- No se documentan capacidades de visión, audio, tool calling explícito ni modo de razonamiento extendido (thinking mode) en la información disponible.

## Casos de uso

- Asistente de programación en local para desarrolladores Python: con la cuantización Q4_K_M (~5,0 GB) el modelo cabe en portátiles con 8 GB de VRAM y permite autocompletado y generación de funciones sin conexión a servicios externos.
- Generación de tests unitarios: dado que el entrenamiento se basa en recompensas verificables, el modelo es adecuado para producir casos de prueba que se validan automáticamente en un pipeline de CI.
- Revisión de código en pre-commit: integrado mediante llama-server en el puerto 8080, puede analizar diffs y sugerir correcciones antes de aceptar un commit.
- Enseñanza de programación: su ventana de contexto configurable (el ejemplo usa 16.384 tokens) permite mantener conversaciones multi-turno con fragmentos de código extensos y explicaciones paso a paso.
- Prototipado rápido de scripts de automatización: para tareas de scripting en Python donde se requiere ejecución local y licencia permisiva, sin depender de APIs de terceros.
- Despliegue en entornos con requisitos de privacidad: al ejecutarse íntegramente en local con llama.cpp u Ollama, el código del usuario no sale de la máquina, lo que encaja en sectores regulados.
- Migración y refactorización de código legacy: la cuantización Q8_0 (~8,7 GB) ofrece precisión casi sin pérdida para tareas donde pequeños errores de sintaxis son costosos.

## Benchmarks y rendimiento

Los únicos datos publicados en la model card son los del autor del modelo:

| Benchmark | Resultado declarado |
|---|---|
| HumanEval+ | 76,83 % |
| MBPP+ | 74,87 % |
| PrismCode-Hard (OOD) | 54,08 % (+2,45 pts respecto a la base) |

No se han publicado resultados comparativos con otros modelos, ni datos de MMLU, GSM8K u otros benchmarks generales en la información disponible. Tampoco se ofrecen mediciones de latencia o throughput.

## Requisitos de hardware

- VRAM estimada para inferencia: ~5,0 GB (Q4_K_M), ~5,8 GB (Q5_K_M), ~6,7 GB (Q6_K), ~8,7 GB (Q8_0).
- GPU recomendadas: no especificadas por el autor; por tamaño, cualquier GPU consumer con 8 GB o más (RTX 3060 Ti, RTX 4060, RTX 4070) puede ejecutar Q4_K_M; para Q8_0 se recomienda 12 GB o más (RTX 4070 Ti, RTX 4080) o GPU de datacenter (A100, H100) si se busca mayor throughput.
- Cabe en GPU consumer: sí, en todos los niveles de cuantización con VRAM suficiente; Q4_K_M está pensado explícitamente para portátiles con 8 GB.
- Opciones de despliegue: llama.cpp (`llama-server`, `llama-cli`), Ollama; el autor verifica la ejecución con `llama-cli`.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especializacion | Licencia | Formato |
|---|---|---|---|---|---|
| PrismCode-8B (este) | 8,19 B | No disponible (ejemplo: 16.384) | Python, RLVR | Apache 2.0 | GGUF |
| Qwen3-8B (base) | 8,19 B | No disponible | Generalista | Apache 2.0 | Safetensors, GGUF |
| Alternativas de código de 7-8 B | No disponible | No disponible | Codigo | Variable | Variable |

No se dispone de datos de benchmarks de modelos comparables en la información proporcionada, por lo que la comparación cuantitativa con alternativas queda como no disponible. La comparación más directa es con su propio modelo base Qwen3-8B, sobre el que el autor declara una mejora de 2,45 puntos en PrismCode-Hard.

## Limitaciones y advertencias

- Especialización estrecha: el entrenamiento se centra en Python; el rendimiento en otros lenguajes no está documentado y probablemente sea inferior al de un modelo generalista.
- Idioma: los metadatos declaran únicamente inglés; el soporte de castellano no está garantizado.
- Riesgo de alucinación: como todo modelo generativo, puede producir APIs inexistentes o código sintácticamente válido pero semánticamente incorrecto; se recomienda validación con tests.
- Contexto: la longitud máxima de contexto no se documenta en la model card; el valor de 16.384 tokens del ejemplo de despliegue es una configuración sugerida, no una especificación confirmada.
- Datos de entrenamiento opacos: no se detalla la composición del dataset ni posibles sesgos heredados de Qwen3-8B.
- Licencia Apache 2.0: permite uso comercial sin restricciones adicionales conocidas, pero conviene verificar las condiciones del modelo base Qwen3-8B.
- Madurez: el repositorio registra 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validación comunitaria independiente.

## Enlaces

- Repositorio GGUF: https://huggingface.co/flintglass/PrismCode-8B-GGUF
- Modelo base: https://huggingface.co/flintglass/PrismCode-8B
- Modelo original de partida: https://huggingface.co/Qwen/Qwen3-8B
- Documentación de llama.cpp: https://github.com/ggml-org/llama.cpp
- Ollama: https://ollama.com
