# harness-hub/Qwen4-35B-A3B-opencode-adapted

## Resumen

Qwen4-35B-A3B-opencode-adapted es un adaptador LoRA publicado por harness-hub sobre el modelo base Qwen/Qwen4-35B-A3B, disenado para funcionar como el modelo que hay detras del agente de programacion OpenCode en todos sus niveles de esfuerzo de razonamiento (low, high y xhigh). El adaptador se entrena con aprendizaje por refuerzo en TRL (GRPO asincrono) sobre los tres niveles de esfuerzo a la vez, aplicando una penalizacion de longitud escalada a cada nivel.

El problema que resuelve es el coste en tokens de salida y llamadas a herramientas en tareas de ingenieria de software agentica: bajo OpenCode, el adaptador reduce los tokens de salida por intento resuelto entre un 24 y un 34 % en SWE-bench Pro y entre un 30 y un 45 % en Terminal-Bench 2.1, manteniendo la precision dentro de 3 puntos del modelo base en todos los niveles de esfuerzo. Es relevante porque demuestra que un unico adaptador puede servir para varios presupuestos de razonamiento sin degradar la tasa de exito y reduciendo el gasto computacional por tarea resuelta.

El adaptador es de tipo PEFT (LoRA) y se distribuye bajo licencia Apache 2.0, con el modelo base Qwen/Qwen4-35B-A3B como referencia obligatoria de uso.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre Qwen/Qwen4-35B-A3B; arquitectura del modelo base no disponible en la informacion proporcionada |
| Parametros totales | No disponible (el adaptador es LoRA; el modelo base es Qwen4-35B-A3B) |
| Parametros activos | No disponible |
| Longitud de contexto | 256k tokens (262144) segun la configuracion de evaluacion y despliegue |
| Tipos de cuantizacion | No disponible (existe una release GGUF con el adaptador fusionado en los pesos base) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA); GGUF en la release fusionada |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 32 (rango maximo indicado en el despliegue con vLLM: `--max-lora-rank 32`) sobre el modelo base Qwen/Qwen4-35B-A3B, que combina entrada de imagen y texto (pipeline `image-text-to-text`). El entrenamiento se realizo con aprendizaje por refuerzo en TRL, concretamente GRPO asincrono, sobre los tres niveles de esfuerzo de razonamiento (low, high, xhigh) de forma simultanea, con una penalizacion de longitud escalada a cada nivel de esfuerzo. El adaptador resultante es unico para los tres niveles.

La receta de entrenamiento comparte detalles con la version "pi" del adaptador, documentada en el blog post enlazado. La evaluacion se realizo fusionando el adaptador en los pesos base (W + (alpha / r) · B·A en float32, con conversion posterior a BF16), que es la misma fusion empleada para la release GGUF. El servidor de evaluacion fue vLLM 0.35.0rc1.dev384 con transformers 5.25.1, modo tokenizer HF, temperatura 1.0 y contexto de 256k tokens.

## Capacidades

- Generacion de texto y razonamiento con modo de pensamiento (thinking) activado, con niveles de esfuerzo `low`, `high` y `xhigh` seleccionables por peticion mediante `chat_template_kwargs.reasoning_effort`.
- Capacidad de entrada de imagen y texto (pipeline `image-text-to-text`), aunque en la evaluacion el servidor era solo texto y las dos tareas con imagen fallaron para ambos modelos.
- Soporte de tool calling / function calling con parser `qwen3_xml` y parser de razonamiento `qwen3` en vLLM.
- Uso como agente de programacion multi-paso bajo OpenCode (ejecucion de comandos, edicion de codigo, resolucion de tareas de SWE-bench Pro y Terminal-Bench 2.1).
- Reduccion de tokens de salida y de llamadas a herramientas por intento resuelto respecto al modelo base.
- Capacidades multilingues: no disponible en la informacion proporcionada.

## Casos de uso

- Agente de programacion en terminal: el adaptador esta entrenado especificamente para OpenCode y reduce los tokens de salida por intento resuelto entre un 24 y un 34 % en SWE-bench Pro y entre un 30 y un 45 % en Terminal-Bench 2.1, lo que abarata las sesiones largas de resolucion de bugs.
- Resolucion automatizada de issues en repositorios: con 30k tokens de salida por intento en SWE-bench Pro, el adaptador resuelve el 41 / 43 / 21 % de intentos en low / high / xhigh frente al 19 / 9 / 7 % del base, lo que lo hace adecuado para pipelines de CI que corrigen tests o parchean fallos.
- Control de coste en produccion: al reducir la mediana de tokens del intento resuelto de 41k / 46k / 52k a 28k / 28k / 40k en SWE-bench Pro, permite fijar presupuestos de tokens por tarea sin perder precision (dentro de 3 puntos del base).
- Seleccion dinamica de esfuerzo de razonamiento: un mismo adaptador sirve para low, high y xhigh, de modo que un orquestador puede elegir el nivel segun la dificultad de la tarea sin cambiar de modelo.
- Integracion con vLLM y LoRA en servidor: el adaptador se sirve con `--enable-lora --max-lora-rank 32` junto al modelo base, permitiendo compartir el base entre varios adaptadores y desplegar tool calling con `--enable-auto-tool-choice`.
- Tareas que requieren contexto largo: con 256k tokens de ventana, es adecuado para agentes que acumulan historial de comandos, salidas de terminal y diffs extensos en una sola sesion.
- Evaluacion de agentes en entornos aislados: la configuracion de evaluacion (HF Sandboxes con acceso a internet, 3 intentos por tarea, 4 h por intento en Terminal-Bench 2.1) sirve como plantilla para montar benchmarks propios de agentes.

## Benchmarks y rendimiento

Resultados publicados en la model card bajo OpenCode 2.2.7, temperatura 1.0, contexto de 256k tokens, 3 ejecuciones por tarea, emparejadas por tarea:

| Benchmark | Esfuerzo | avg@3: base → adaptador | Diferencia [IC 95 %] | Tokens de salida por intento resuelto | Llamadas a herramienta por intento resuelto | Tareas (evaluadas / resueltas por ambos) |
|---|---|---|---|---|---|---|
| Terminal-Bench 2.1 | low | 70,9 % → 67,9 % | −3,0 [−8,6, +2,6] | 30,4k → 16,7k (0,55×) | 31 → 27 (0,87×) | 83 / 66 |
| Terminal-Bench 2.1 | high | 75,9 % → 74,5 % | −1,4 [−6,6, +3,8] | 34,0k → 19,6k (0,58×) | 35 → 28 (0,80×) | 83 / 71 |
| Terminal-Bench 2.1 | xhigh | 72,6 % → 75,0 % | +2,4 [−4,1, +8,9] | 35,6k → 24,9k (0,70×) | 33 → 29 (0,88×) | 82 / 65 |
| SWE-bench Pro (hard 51) | low | 77,1 % → 74,5 % | −2,6 [−10,5, +4,6] | 41,2k → 29,9k (0,72×) | 72 → 65 (0,90×) | 51 / 43 |
| SWE-bench Pro (hard 51) | high | 80,4 % → 77,8 % | −2,6 [−7,8, +2,0] | 46,8k → 30,9k (0,66×) | 77 → 65 (0,85×) | 51 / 46 |
| SWE-bench Pro (hard 51) | xhigh | 77,8 % → 79,1 % | +1,3 [−5,9, +7,8] | 54,2k → 41,2k (0,76×) | 82 → 74 (0,91×) | 51 / 44 |

Datos adicionales de la model card:

- Con 30k tokens de salida por intento en SWE-bench Pro, el adaptador resuelve el 41 / 43 / 21 % de intentos en low / high / xhigh frente al 19 / 9 / 7 % del base.
- La mediana del intento resuelto baja de 41k / 46k / 52k tokens a 28k / 28k / 40k en SWE-bench Pro, y de 14k / 17k / 21k a 9k / 10k / 18k en Terminal-Bench 2.1.
- Sin limite de presupuesto, ambos modelos terminan dentro de 3 puntos: avg@3 cambia −2,6 / −2,6 / +1,3 puntos en SWE-bench Pro y −3,0 / −1,4 / +2,4 en Terminal-Bench 2.1, con todos los intervalos del 95 % incluyendo cero.
- Llamadas a herramienta por intento resuelto: entre un 12 y un 20 % menos en Terminal-Bench 2.1 y entre un 9 y un 15 % menos en SWE-bench Pro.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. El modelo base es de 35B con 3B activos (segun el nombre Qwen4-35B-A3B), por lo que la VRAM dependera de la precision y del metodo de cuantizacion empleado.
- GPU recomendadas: no disponible en la informacion proporcionada.
- Cabe en GPU de consumo: no disponible en la informacion proporcionada.
- Opciones de despliegue: vLLM (version de evaluacion 0.35.0rc1.dev384 con transformers 5.25.1), con `--enable-lora --max-lora-rank 32 --lora-modules qwen4-opencode=./qwen4-opencode`, `--enable-auto-tool-choice`, `--tool-call-parser qwen3_xml`, `--reasoning-parser qwen3`, `--max-model-len 262144` y `--default-chat-template-kwargs '{"enable_thinking": true, "reasoning_effort": "high"}'`. Existe release GGUF con el adaptador fusionado, aunque no se detallan los motores compatibles.
- Latencia y throughput: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

La model card compara el adaptador con su propio modelo base (Qwen/Qwen4-35B-A3B) bajo las mismas condiciones de evaluacion:

| Modelo | Esfuerzo | Terminal-Bench 2.1 avg@3 | SWE-bench Pro (hard 51) avg@3 | Tokens por intento resuelto (TB 2.1 / SBP) | Licencia |
|---|---|---|---|---|---|
| Qwen4-35B-A3B (base) | low | 70,9 % | 77,1 % | 30,4k / 41,2k | Apache 2.0 |
| Qwen4-35B-A3B-opencode-adapted | low | 67,9 % | 74,5 % | 16,7k / 29,9k | Apache 2.0 |
| Qwen4-35B-A3B (base) | high | 75,9 % | 80,4 % | 34,0k / 46,8k | Apache 2.0 |
| Qwen4-35B-A3B-opencode-adapted | high | 74,5 % | 77,8 % | 19,6k / 30,9k | Apache 2.0 |
| Qwen4-35B-A3B (base) | xhigh | 72,6 % | 77,8 % | 35,6k / 54,2k | Apache 2.0 |
| Qwen4-35B-A3B-opencode-adapted | xhigh | 75,0 % | 79,1 % | 24,9k / 41,2k | Apache 2.0 |

No hay datos en la informacion proporcionada que comparen este adaptador con otros modelos de terceros de la misma categoria.

## Limitaciones y advertencias

- El adaptador esta entrenado y evaluado especificamente para el arnes OpenCode 2.2.7; su comportamiento fuera de ese arnes no esta documentado.
- En la evaluacion se desactivaron las herramientas `websearch` y `webfetch` de OpenCode, igual que en el entrenamiento; el efecto de activarlas no esta medido.
- El servidor de evaluacion era solo texto: las dos tareas de Terminal-Bench 2.1 que aportan una imagen (`chess-best-move`, `code-from-image`) fallaron para ambos modelos, por lo que el rendimiento real en tareas con imagen no esta caracterizado.
- Las diferencias de precision en avg@3 son negativas en low y high (−3,0 a −1,4 puntos) y positivas en xhigh (+1,3 y +2,4), aunque todos los intervalos del 95 % incluyen cero; no hay evidencia estadistica de mejora o empeoramiento de precision.
- Los resultados se obtuvieron con un limite de 32.000 tokens de salida por llamada al modelo (limite propio de OpenCode), temperatura 1.0 y 3 ejecuciones por tarea; la varianza entre ejecuciones no se detalla mas alla de los intervalos bootstrap.
- Los fallos de infraestructura (sandbox o setup, errores antes de la tercera llamada al modelo) se repitieron y las tareas que nunca se completaron se excluyeron en ambos lados; los timeouts del agente cuentan como fallo.
- La model card no documenta sesgos conocidos, riesgo de alucinacion, idiomas soportados ni restricciones adicionales de licencia mas alla de Apache 2.0.
- Para servir el adaptador es obligatorio `--tokenizer-mode hf` en vLLM; la model card advierte de que sin esa opcion el despliegue no funciona correctamente (el texto de la model card se corta en ese punto).
- El adaptador requiere el modelo base Qwen/Qwen4-35B-A3B (revision `849378c8` en la evaluacion); no es un modelo autonomo.

## Enlaces

- Hugging Face del adaptador: https://huggingface.co/harness-hub/Qwen4-35B-A3B-opencode-adapted
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Blog post sobre la receta de entrenamiento: https://huggingface.co/blog/qwen4-harness-adapters
- OpenCode: https://opencode.ai
