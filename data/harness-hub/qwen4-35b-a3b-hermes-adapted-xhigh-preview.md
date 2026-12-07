# harness-hub/Qwen4-35B-A3B-hermes-adapted-xhigh-preview

## Resumen

Qwen4-35B-A3B-hermes-adapted-xhigh-preview es un adaptador LoRA publicado por el usuario harness-hub sobre el modelo base Qwen/Qwen4-35B-A3B. No se trata de un modelo completo, sino de un ajuste fino mediante aprendizaje por refuerzo (GRPO asincrono con TRL) disenado especificamente para funcionar como el motor detras de Hermes Agent, el framework de agentes de NousResearch, operando a un nivel de esfuerzo de razonamiento `xhigh`. Es una version preview, publicada el 7 de diciembre de 2026.

El objetivo declarado del adaptador es reducir el coste computacional por tarea resuelta sin degradar la precision de forma estadisticamente significativa. Segun la model card, bajo Hermes Agent a esfuerzo `xhigh`, el adaptador genera entre un 19% y un 22% menos de tokens de salida y realiza entre un 7% y un 9% menos de llamadas a herramientas en las tareas que ambos modelos resuelven, con una diferencia de precision que los intervalos de confianza del 95% no permiten declarar significativa.

Es relevante ahora porque aborda un problema practico de los agentes de codificacion en produccion: el coste por token y por llamada a herramienta en bucles agenticos largos. Ahora bien, la propia model card advierte que el modelo base a esfuerzo `low` o `high` sin adaptador puede ser una alternativa mejor si el objetivo es simplemente reducir tokens, y que el adaptador solo tiene sentido si se va a ejecutar Hermes Agent a `xhigh` de todas formas. El repositorio pesa 0.0 GB y registra 0 descargas en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer MoE Qwen4-35B-A3B; rango maximo de LoRA 32 segun el comando de servicio |
| Parametros totales | no disponible (adaptador LoRA; el modelo base es 35B-A3B) |
| Parametros activos | 3B (heredado del modelo base Qwen4-35B-A3B) |
| Longitud de contexto | 262.144 tokens (256k, segun la configuracion de evaluacion y servicio) |
| Tipos de cuantizacion | no disponible (el adaptador se sirve como LoRA en tiempo de ejecucion sobre el checkpoint base; no se documentan cuantizaciones propias) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT) |

## Arquitectura y entrenamiento

El adaptador se entrena con aprendizaje por refuerzo sobre el modelo base Qwen4-35B-A3B, un transformer con arquitectura Mixture-of-Experts de 35B parametros totales y 3B activos. El entrenamiento usa TRL con GRPO asincrono (async-grpo), una variante de optimizacion de politica que genera trayectorias de agente y optimiza la recompensa sin necesidad de un modelo critico separado. El resultado es un adaptador LoRA de rango 32 que se carga como modulo PEFT sobre el checkpoint base con revision `849378c8`.

La innovacion tecnica principal no esta en la arquitectura sino en el objetivo de entrenamiento: el adaptador se optimiza para reducir el trabajo por tarea resuelta (tokens de salida y llamadas a herramienta) manteniendo la tasa de exito, especificamente en el contexto del harness Hermes Agent a esfuerzo `xhigh`. La evaluacion se realizo con vLLM 0.34.1rc1.dev212 (nightly), con el parser de tool-calls `qwen3_xml` y el parser de razonamiento `qwen3`, sobre sandboxes de Hugging Face con acceso a internet. No se detalla en la informacion disponible la composicion del dataset de entrenamiento, el numero de tokens ni si hubo fases de SFT previas al RL.

## Capacidades

- Generacion de texto y razonamiento en modo thinking (esfuerzo `xhigh`), con etiquetas think gestionadas por el parser `qwen3`.
- Ejecucion de tareas de ingenieria de software y terminal en entornos reales (SWE-bench Pro, Terminal-Bench 2.1) bajo un agente con acceso a herramientas.
- Tool calling / function calling mediante el parser `qwen3_xml` integrado en vLLM, con `--enable-auto-tool-choice`.
- Razonamiento agentico multi-paso: la evaluacion usa hasta 100 pasos de agente por intento.
- Contexto largo: ventana de 256k tokens con hasta 64k tokens de salida por llamada al modelo.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Capacidades de vision o audio: no disponibles.

## Casos de uso

- Agente de resolucion de issues en repositorios: el adaptador esta entrenado para SWE-bench Pro y puede integrarse en un pipeline que reciba un issue, navegue el codigo con herramientas y proponga un parche, reduciendo un 19% los tokens de salida por tarea resuelta frente al base.
- Automatizacion de tareas de terminal y DevOps: disenado y evaluado sobre Terminal-Bench 2.1, es adecuado para agentes que ejecutan comandos, inspeccionan sistemas y corrigen errores en sandboxes con red, con un 22% menos de tokens de salida por tarea.
- Reduccion de coste en despliegues de Hermes Agent existentes: si ya se opera Hermes Agent a esfuerzo `xhigh`, cargar este adaptador como LoRA en vLLM reduce llamadas a herramienta (0,91x-0,93x) y tokens (0,78x-0,81x) sin cambio de precision estadisticamente significativo.
- Servicio con vLLM como LoRA en tiempo de ejecucion: se puede servir junto al checkpoint base en el mismo proceso (`--enable-lora --max-lora-rank 32`), lo que permite comparar base y adaptador o enrutar por caso de uso sin duplicar memoria de pesos.
- Investigacion en RL para agentes: sirve como referencia reproducible de entrenamiento GRPO asincrono con TRL sobre un MoE de 35B, con protocolo de evaluacion pareado y bootstrap publicado.
- Evaluacion de compromiso precision-coste en agentes: util para equipos que quieran medir el trade-off entre tasa de exito (avg@3, pass@3) y trabajo por tarea en sus propios benchmarks antes de adoptar el adaptador.

## Benchmarks y rendimiento

Resultados publicados en la model card, bajo Hermes Agent a esfuerzo `xhigh`, temperatura 1.0, contexto de 256k, hasta 64k tokens de salida por llamada y limite de 100 pasos, 3 ejecuciones por tarea y comparacion pareada:

| Benchmark | Qwen4-35B-A3B | Adaptador | Diferencia (puntos) [IC 95%] |
|---|---|---|---|
| SWE-bench Pro (hard 51), avg@3 | 81,7% | 80,4% | −1,3 [−11,8; +9,2] |
| SWE-bench Pro (hard 51), pass@3 | 94,1% | 90,2% | −3,9 [−11,8; +3,9] |
| Terminal-Bench 2.1, avg@3 | 82,0% | 78,7% | −3,3 [−11,1; +4,4] |
| Terminal-Bench 2.1, pass@3 | 94,3% | 89,7% | −4,6 [−11,5; +1,1] |

Trabajo por tarea resuelta (tareas que ambos modelos resuelven; base → adaptador, ratio mediano entre parentesis):

| Metrica | SWE-bench Pro (45 tareas) | Terminal-Bench 2.1 (76 tareas) |
|---|---|---|
| Llamadas a herramienta | 72,0 → 64,4 (0,93x) | 28,6 → 26,2 (0,91x) |
| Tokens de salida | 60,5k → 50,4k (0,81x) | 39,7k → 32,1k (0,78x) |

Terminal-Bench 2.1 se evaluo sobre 87 de 89 tareas con intentos validos en ambos lados. Los intervalos provienen de un bootstrap pareado sobre tareas (y sobre intentos en avg@3). La propia model card senala que en Terminal-Bench 2.1 pass@3 la diferencia de −4,6 puntos tiene un intervalo que solo roza el cero, por lo que no es significativa pero tampoco descarta un deterioro.

## Requisitos de hardware

- El adaptador en si ocupa muy poco (repositorio de 0,0 GB), pero requiere cargar el modelo base Qwen4-35B-A3B completo para inferencia.
- VRAM estimada: no disponible de forma explicita; con 35B parametros totales y 3B activos, el checkpoint base en BF16 requiere del orden de 70 GB de pesos, por lo que se necesitan GPUs de 80 GB (A100, H100) o configuraciones multi-GPU. Las cuantizaciones del base no se documentan en esta ficha.
- GPU recomendadas: A100 80 GB, H100 80 GB o superiores para servir el base en BF16; no se confirma que quepa en GPUs de consumo (RTX 4090 de 24 GB) sin cuantizacion del base.
- Despliegue: vLLM 0.34.1rc1.dev212 (nightly) con `--enable-lora --max-lora-rank 32 --lora-modules`, `--enable-auto-tool-choice`, `--tool-call-parser qwen3_xml`, `--reasoning-parser qwen3`, `--max-model-len 262144` y `--default-chat-template-kwargs '{"enable_thinking": true, "reasoning_effort": "xhigh"}'`. No se documentan opciones para llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles como cifras absolutas; la model card solo publica reducciones relativas de tokens de salida y llamadas a herramienta por tarea resuelta.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | SWE-bench Pro pass@3 | Terminal-Bench 2.1 pass@3 | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Qwen4-35B-A3B (base) | 35B totales / 3B activos | 256k | 94,1% | 94,3% | apache-2.0 | Hugging Face |
| Qwen4-35B-A3B-hermes-adapted-xhigh-preview | 35B totales / 3B activos (LoRA) | 256k | 90,2% | 89,7% | apache-2.0 | Hugging Face (preview, 0 descargas) |
| Otros adaptadores o modelos comparables de la misma categoria | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

La model card menciona ademas un "pi adapter" evaluado bajo el harness pi, pero no se aportan sus especificaciones ni resultados en la informacion disponible, por lo que no se incluye como fila cuantitativa.

## Limitaciones y advertencias

- Es una version preview: la model card contiene varios TODO sin resolver (licencia del base, version exacta de Hermes Agent, enlace al conjunto hard-51, auditorias de legitimidad y contaminacion sin rellenar).
- Solo se ha evaluado a esfuerzo `xhigh`; no hay resultados para `low`, `high` ni otros niveles, y la propia card recomienda probar el base a esfuerzo menor antes de adoptar el adaptador.
- En Terminal-Bench 2.1 pass@3 el adaptador queda 4,6 puntos por debajo del base con un intervalo [−11,5; +1,1] que solo roza el cero: no se puede descartar un deterioro real.
- La reduccion de tokens (19%-22%) y de llamadas a herramienta (7%-9%) se mide solo sobre tareas que ambos modelos resuelven, lo que puede favorecer al adaptador en la comparacion de coste.
- Riesgo de alucinacion y sesgos: no documentados en la informacion disponible.
- Idiomas soportados: no disponibles; no se puede garantizar un comportamiento multilingue.
- Restricciones de licencia: apache-2.0 segun los metadatos, pero la propia card deja abierto si aplica la licencia del modelo base; conviene verificar antes de uso comercial.
- Dependencia de una nightly concreta de vLLM (0.34.1rc1.dev212) y de parsers especificos (`qwen3_xml`, `qwen3`); la reproducibilidad en otras versiones no esta garantizada.
- El adaptador esta disenado para Hermes Agent; su comportamiento fuera de ese harness no se ha evaluado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/harness-hub/Qwen4-35B-A3B-hermes-adapted-xhigh-preview
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Hermes Agent (NousResearch): https://github.com/NousResearch/hermes-agent
- Dataset Terminal-Bench 2.1: https://huggingface.co/datasets/harborframework/terminal-bench-2.1
- TRL (libreria de entrenamiento): no disponible como enlace en la informacion proporcionada
- Paper o blog del adaptador: no disponible
