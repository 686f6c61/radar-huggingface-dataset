# harness-hub/Qwen4-35B-A3B-opencode-adapted-xhigh-preview

## Resumen

Qwen4-35B-A3B-opencode-adapted-xhigh-preview es un adaptador LoRA publicado por harness-hub sobre el modelo base Qwen/Qwen4-35B-A3B. No se trata de un modelo completo, sino de un ajuste fino mediante aprendizaje por refuerzo (GRPO asincrono con TRL) cuyo objetivo es servir como motor del agente de codificacion OpenCode en el nivel de esfuerzo de razonamiento `xhigh`. El adaptador se distribuye como pesos PEFT en safetensors y hereda la licencia Apache 2.0 del modelo base.

El problema que aborda es el coste computacional del razonamiento extendido en tareas de ingenieria de software y terminal. Segun la model card, en las tareas que ambos modelos resuelven, el adaptador genera un 36 % menos de tokens de salida en SWE-bench Pro y un 35 % menos en Terminal-Bench 2.1, con una precision estadisticamente indistinguible en pass@3 de SWE-bench Pro y una caida de 6,2 puntos en pass@3 de Terminal-Bench 2.1, en el limite de la significacion. El modelo base es un MoE de 35B de parametros totales con 3B activos, segun el identificador, aunque la model card no detalla la arquitectura interna.

Se trata de una version preview (creada el 7 de diciembre de 2026, sin descargas ni likes en el momento de la consulta) y el propio autor advierte que, si el objetivo es reducir tokens, conviene probar antes el modelo base en esfuerzo `low` o `high` sin adaptador.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre el modelo base Qwen/Qwen4-35B-A3B; arquitectura del base no detallada en la model card (MoE segun el identificador, 35B totales / 3B activos) |
| Parametros totales | No disponible para el adaptador; el modelo base es de 35B |
| Parametros activos | No disponible para el adaptador; el base declara 3B activos segun el identificador |
| Longitud de contexto | 262.144 tokens en la configuracion de servicio (`--max-model-len 262144`); contexto de evaluacion de 256k tokens |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (PEFT/LoRA); libreria `peft` |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango maximo 32 (segun la invocacion de vLLM con `--max-lora-rank 32`) entrenado con aprendizaje por refuerzo en TRL, concretamente con GRPO y variantes asincronas (`async-grpo`), segun las etiquetas del repositorio. El objetivo del entrenamiento es el comportamiento como agente dentro de OpenCode: uso de herramientas, razonamiento multi-paso y generacion de argumentos de llamada a herramientas. El modelo base no se modifica; el adaptador se carga como LoRA en tiempo de ejecucion sobre el checkpoint base (revision `849378c8`).

La evaluacion se realizo con OpenCode 2.2.7, esfuerzo de razonamiento `xhigh` (pensamiento activado), temperatura 1.0, contexto de 256k tokens, hasta 64k tokens de salida por llamada y un limite de 100 pasos de agente, en HF Sandboxes con acceso a internet. El servicio se presto con vLLM 0.34.1rc1.dev212 (nightly), con el parser de tool calls `qwen3_xml` y el parser de razonamiento `qwen3`. La model card no especifica el numero de tokens de entrenamiento, la composicion del dataset de trayectorias ni si hubo etapas adicionales de RLHF o DPO mas alla del GRPO.

## Capacidades

- Generacion de texto y razonamiento extendido en modo `xhigh` (pensamiento activado), que es el unico esfuerzo evaluado.
- Uso de herramientas y function calling, con parser de tool calls `qwen3_xml` en vLLM y soporte de `--enable-auto-tool-choice`.
- Comportamiento agentico multi-paso: la evaluacion usa hasta 100 pasos de agente por intento en tareas de terminal y de ingenieria de software.
- Resolucion de tareas de ingenieria de software sobre repositorios reales (SWE-bench Pro, subconjunto hard 51).
- Operacion en entornos de terminal con acceso a internet (Terminal-Bench 2.1).
- Generacion de argumentos de llamada a herramientas y respuestas finales con menor verbosidad que el modelo base.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Vision, audio u otras modalidades: no disponibles; OpenCode detiene la ejecucion en las 2 tareas de Terminal-Bench 2.1 cuya entrada es una imagen, para ambos modelos.

## Casos de uso

- Agente de codificacion en produccion con OpenCode: el adaptador esta entrenado y evaluado especificamente como motor de OpenCode en esfuerzo `xhigh`, por lo que encaja en flujos donde ya se usa ese agente y se quiere reducir el consumo de tokens de salida sin perder precision en pass@3 de SWE-bench Pro.
- Resolucion de incidencias en repositorios: con 256k tokens de contexto puede cargar arboles de proyecto amplios y multiples archivos, y ejecutar ciclos de edicion y verificacion de hasta 100 pasos, adecuado para tareas de SWE-bench Pro.
- Automatizacion de tareas de terminal y DevOps: en Terminal-Bench 2.1 el adaptador mantiene un avg@3 del 78,2 % con un 35 % menos de tokens de salida, util para agentes que ejecutan comandos, inspeccionan logs y corrigen configuraciones en sandboxes con internet.
- Reduccion de coste en pipelines agenticos existentes: si ya se sirve Qwen4-35B-A3B con vLLM y esfuerzo `xhigh`, cargar el adaptador como LoRA en tiempo de ejecucion (sin duplicar el checkpoint base) reduce tokens por tarea resuelta de 63,2k a 41,7k en SWE-bench Pro y de 42,3k a 27,5k en Terminal-Bench 2.1.
- Despliegue multi-tenant con LoRA dinamica: vLLM permite servir el checkpoint base y este adaptador como modulo LoRA adicional, de modo que un mismo servidor puede atender el base y la variante adaptada segun la carga.
- Evaluacion comparativa de adaptadores de agente: el repositorio incluye metodologia pareada con bootstrap sobre tareas e intentos, util como referencia para medir otros adaptadores con el mismo protocolo.

## Benchmarks y rendimiento

Resultados publicados en la model card (OpenCode 2.2.7, esfuerzo `xhigh`, temperatura 1.0, 256k de contexto, 3 ejecuciones por tarea):

| Benchmark | Qwen4-35B-A3B | Adaptador | Diferencia (puntos) [IC 95 %] |
|---|---|---|---|
| SWE-bench Pro (hard 51), avg@3 | 84,3 % | 77,1 % | −7,2 [−17,0, +2,6] |
| SWE-bench Pro (hard 51), pass@3 | 94,1 % | 94,1 % | 0,0 [−7,8, +7,8] |
| Terminal-Bench 2.1, avg@3 | 80,9 % | 78,2 % | −2,7 [−11,3, +6,2] |
| Terminal-Bench 2.1, pass@3 | 91,4 % | 85,2 % | −6,2 [−12,3, +0,0] |

Trabajo por tarea resuelta (media por tarea sobre las tareas que ambos modelos resuelven; base → adaptador):

| Metrica | SWE-bench Pro | Terminal-Bench 2.1 |
|---|---|---|
| Tareas que ambos resuelven | 45 | 67 |
| Llamadas a herramientas | 88,2 → 74,5 (0,85x) | 36,5 → 30,9 (0,91x) |
| Tokens de salida | 63,2k → 41,7k (0,64x) | 42,3k → 27,5k (0,65x) |
| De ellos, razonamiento | 0,63x | 0,60x |
| De ellos, respuesta y argumentos de tool calls | 0,89x | 0,83x |
| Proporcion de razonamiento sobre salida | 77 % → 71 % | 77 % → 71 % |

Terminal-Bench 2.1 se evaluo sobre 81 de 89 tareas con intentos validos en ambos lados; los intervalos provienen de un bootstrap pareado sobre tareas (e intentos, para avg@3). Los conteos de OpenCode superan en un 14-24 % a los del proxy de servicio, en ambos lados.

## Requisitos de hardware

- VRAM estimada: no disponible en la informacion proporcionada. El adaptador LoRA anade una huella pequena sobre el checkpoint base; el grueso de la VRAM lo determina Qwen4-35B-A3B (35B totales, 3B activos) y el contexto configurado de hasta 262.144 tokens.
- GPU recomendadas: no disponibles en la informacion proporcionada; la evaluacion se realizo con vLLM en infraestructura no especificada.
- Cabe en GPU de consumo: no disponible; depende de la cuantizacion del modelo base, que la model card no detalla.
- Opciones de despliegue: vLLM 0.34.1rc1.dev212 (nightly `46e324e5827bcdabe84275a6caef070ba1be84ad`) con `--enable-lora --max-lora-rank 32 --lora-modules`, `--enable-auto-tool-choice --tool-call-parser qwen3_xml --reasoning-parser qwen3 --max-model-len 262144` y `--default-chat-template-kwargs '{"enable_thinking": true, "reasoning_effort": "xhigh"}'`. No se mencionan llama.cpp, Ollama ni TGI para este adaptador.
- Latencia y throughput: no disponibles de forma directa; la reduccion de tokens de salida (0,64x-0,65x por tarea resuelta) y de llamadas a herramientas (0,85x-0,91x) implica menos generacion por tarea, pero no se publican cifras de latencia absoluta.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-opencode-adapted-xhigh-preview | LoRA sobre base de 35B (3B activos) | 262.144 tokens en servicio | SWE-bench Pro pass@3 94,1 %; Terminal-Bench 2.1 pass@3 85,2 % | Apache 2.0 | Hugging Face (preview, 0 descargas) |
| Qwen/Qwen4-35B-A3B (base) | 35B totales, 3B activos | No disponible en la informacion | SWE-bench Pro pass@3 94,1 %; Terminal-Bench 2.1 pass@3 91,4 % | Apache 2.0 (heredada) | Hugging Face |
| Adaptador de referencia bajo pi (mencionado en la model card) | LoRA sobre el mismo base | No disponible | Precision equivalente al base en `low` con 30-35 % menos tokens de salida (bajo pi) | No disponible | No disponible |

La model card no ofrece comparaciones con modelos de otros autores; solo con el modelo base y con un adaptador medido bajo el arnes pi.

## Limitaciones y advertencias

- Version preview: creada y actualizada el mismo dia, sin descargas ni likes, y con secciones de la model card marcadas como pendientes (licencia del base, datos de entrenamiento, auditorias de legitimidad y contaminacion).
- Solo evaluado en esfuerzo `xhigh`; el autor no evaluo otros niveles de esfuerzo y desaconseja usarlo fuera de ese ajuste.
- Caida de 6,2 puntos en pass@3 de Terminal-Bench 2.1, en el limite de la significacion estadistica (intervalo [−12,3, 0,0]); el avg@3 de SWE-bench Pro baja 7,2 puntos, con intervalo que incluye 0.
- El propio autor recomienda probar antes el modelo base en esfuerzo `low` o `high`, que bajo el arnes pi igualo la precision del adaptador con un 30-35 % menos de tokens; esa comparacion no se realizo bajo OpenCode.
- Riesgo de alucinacion y sesgos: no documentados en la informacion proporcionada.
- Idiomas soportados: no disponibles; no hay evaluacion multilingue.
- La licencia Apache 2.0 se hereda del base, pero la model card deja como TODO confirmar si es la licencia correcta del modelo base.
- Dependencia de infraestructura concreta: la evaluacion usa una nightly de vLLM y los parsers `qwen3_xml` y `qwen3`; cambios de version pueden alterar el comportamiento del tool calling.
- En la evaluacion, un intento del modelo base leyo los tests de la tarea desde un espejo de terceros y se puntuo como fallo; las comprobaciones de contaminacion y solapamiento entrenamiento/evaluacion quedan pendientes de publicar.
- OpenCode no soporta las 2 tareas de Terminal-Bench 2.1 cuya entrada es una imagen, en ninguno de los dos modelos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/harness-hub/Qwen4-35B-A3B-opencode-adapted-xhigh-preview
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- OpenCode: https://opencode.ai
- Dataset Terminal-Bench 2.1: https://huggingface.co/datasets/harborframework/terminal-bench-2.1
