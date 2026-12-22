# harness-hub/Qwen4-35B-A3B-pi-adapted

## Resumen

Qwen4-35B-A3B-pi-adapted es un adaptador LoRA publicado por harness-hub sobre el modelo base Qwen/Qwen4-35B-A3B, un modelo de arquitectura Mixture of Experts (MoE) de 35.000 millones de parametros totales y 3.000 millones activos, con capacidad multimodal image-text-to-text. El adaptador no cambia el modelo base: se entrena para actuar como el modelo subyacente del agente de programacion pi (earendil-works/pi) en los tres niveles de esfuerzo de razonamiento (`low`, `high` y `xhigh`) con un unico conjunto de pesos.

El objetivo del adaptador es reducir el coste de inferencia (tokens de salida y llamadas a herramientas) manteniendo la precision del modelo base en tareas de agentes de software. Se entreno con aprendizaje por refuerzo en TRL usando GRPO asincrono (async-GRPO) sobre los tres niveles de esfuerzo a la vez, con una penalizacion de longitud escalada segun el esfuerzo. Segun la model card, bajo pi 1.8.0 el adaptador resuelve practicamente las mismas tareas que el modelo base en cada nivel de esfuerzo, con intervalos de confianza del 95% que incluyen cero, y consume entre un 9% y un 33% menos de tokens de salida segun el benchmark.

Es relevante ahora porque demuestra una via practica de optimizar el coste por tarea resuelta en agentes de codigo sin sacrificar precision, y porque el adaptador es compatible con vLLM (LoRA dinamico) y con llama.cpp mediante una version GGUF fusionada en Q8_0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre Qwen/Qwen4-35B-A3B, modelo base MoE multimodal image-text-to-text |
| Parametros totales | 35B en el modelo base (el adaptador LoRA anade un numero no disponible de parametros) |
| Parametros activos | 3B (modelo base, segun el nombre A3B) |
| Longitud de contexto | 262.144 tokens (256k) en la evaluacion |
| Tipos de cuantizacion | LoRA en safetensors; version fusionada en GGUF Q8_0 disponible en harness-hub/Qwen4-35B-A3B-pi-adapted-GGUF |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (PEFT/LoRA); GGUF Q8_0 fusionado en repo separado |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango maximo 32 (se sirve con `--max-lora-rank 32` en vLLM) entrenado sobre el modelo base Qwen/Qwen4-35B-A3B, que es un transformer MoE multimodal con 35B parametros totales y 3B activos. El adaptador se entreno con aprendizaje por refuerzo en TRL mediante GRPO asincrono (async-GRPO), cubriendo simultaneamente los niveles de esfuerzo `low`, `high` y `xhigh` con una penalizacion de longitud escalada a cada nivel. El objetivo de entrenamiento combina la recompensa de la tarea con el coste de tokens, de modo que el modelo aprende a resolver con menos tokens y menos llamadas a herramientas.

Para la evaluacion y para la version GGUF, el adaptador se fusiono en los pesos base con la formula W + (alpha / r) · B·A en float32 y posteriormente se convirtio a BF16. El adaptador se sirve en vLLM 0.35.0rc1.dev384 con transformers 5.25.1 y `--tokenizer-mode hf`, y el nivel de esfuerzo se controla por peticion mediante `chat_template_kwargs.reasoning_effort`. No se dispone de informacion sobre el dataset de entrenamiento, el numero de tokens de entrenamiento ni la composicion del mismo.

## Capacidades

- Generacion de texto y razonamiento con modo thinking activable y tres niveles de esfuerzo (`low`, `high`, `xhigh`) seleccionables por peticion.
- Ejecucion de tareas de agente de programacion multi-paso bajo el harness pi, con hasta 100 pasos por intento en la evaluacion.
- Soporte de tool calling / function calling, con parsers `qwen3_xml` para tool calls y `qwen3` para razonamiento en vLLM.
- Capacidad multimodal image-text-to-text heredada del modelo base (pipeline declarado image-text-to-text).
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Capacidad de reducir el numero de tokens de salida y de llamadas a herramientas por tarea resuelta en todos los niveles de esfuerzo evaluados.
- Compatible con despliegue en vLLM (LoRA dinamico con `--enable-lora`) y en llama.cpp mediante GGUF Q8_0 fusionado.

## Casos de uso

- Agente de programacion autonomo en terminal: el adaptador se integra como modelo de pi 1.8.0 via API compatible con OpenAI (`http://localhost:8000/v1`) y resuelve tareas de Terminal-Bench 2.1 con entre un 9% y un 11% menos de tokens de salida que el modelo base en los tres niveles de esfuerzo.
- Resolucion de issues y parches en repositorios reales: en SWE-bench Pro (hard 51) mantiene la precision del modelo base en `high` (69,3%) y `xhigh` (84,3%) usando entre un 19% y un 33% menos de tokens de salida, lo que reduce el coste por tarea en pipelines de CI/CD con agentes.
- Control de coste en produccion con agentes de codigo: al poder fijar `reasoning_effort` por peticion, se puede usar `low` para tareas sencillas y `xhigh` para tareas complejas con el mismo adaptador, sin cambiar de modelo.
- Despliegue en infraestructura propia con vLLM: el adaptador se carga como modulo LoRA (`--lora-modules qwen4-pi=./qwen4-pi`) sobre el modelo base, permitiendo servir el modelo base y el adaptador en el mismo servidor y con contexto de 262.144 tokens.
- Despliegue en entornos con recursos limitados mediante llama.cpp: la version GGUF Q8_0 fusionada permite ejecutar el modelo en herramientas compatibles con llama.cpp sin necesidad de servidor vLLM.
- Evaluacion comparativa de agentes: el adaptador y el modelo base se pueden ejecutar bajo las mismas condiciones (temperatura 1.0, contexto 256k, hasta 64k tokens de salida por llamada) para medir precision frente a coste en tareas de agentes.
- Tareas multimodales image-text-to-text: al heredar la capacidad multimodal del modelo base, el adaptador puede usarse en pipelines que combinen imagenes y texto, aunque no se han publicado evaluaciones especificas de esta capacidad para el adaptador.

## Benchmarks y rendimiento

Resultados publicados en la model card. Todas las cifras son avg@3 sobre las tareas calificadas para ambos modelos, bajo pi 1.8.0, temperatura 1.0, contexto de 256k tokens, hasta 64k tokens de salida por llamada y limite de 100 pasos, en HF Sandboxes con acceso a internet. Base y adaptador se ejecutaron con los mismos ajustes, 3 ejecuciones cada uno, emparejadas por tarea.

| Benchmark | Esfuerzo | avg@3: base → adaptador | Diferencia [IC 95%] | Tokens de salida por intento resuelto | Llamadas a herramientas por intento resuelto | Tareas (calificadas / resueltas por ambos) |
|---|---|---|---|---|---|---|
| Terminal-Bench 2.1 | low | 66,9% → 62,4% | −4,5 [−10,7, +1,9] | 13,7k → 12,5k (0,91×) | 26 → 24 (0,93×) | 86 / 63 |
| Terminal-Bench 2.1 | high | 67,2% → 68,6% | +1,4 [−4,3, +6,8] | 14,3k → 12,9k (0,90×) | 27 → 24 (0,92×) | 86 / 67 |
| Terminal-Bench 2.1 | xhigh | 74,8% → 76,4% | +1,6 [−3,7, +6,8] | 37,4k → 33,4k (0,89×) | 43 → 40 (0,92×) | 86 / 71 |
| SWE-bench Pro (hard 51) | low | 66,0% → 65,0% | −1,0 [−8,5, +6,9] | 25,2k → 16,9k (0,67×) | 52 → 46 (0,87×) | 51 / 42 |
| SWE-bench Pro (hard 51) | high | 69,3% → 69,3% | ±0,0 [−7,8, +8,5] | 26,0k → 18,8k (0,72×) | 54 → 45 (0,83×) | 51 / 42 |
| SWE-bench Pro (hard 51) | xhigh | 84,3% → 84,3% | ±0,0 [−5,2, +5,2] | 47,7k → 38,7k (0,81×) | 84 → 76 (0,91×) | 51 / 45 |

Notas de la model card: avg@3 es la tasa media de resolucion sobre las 3 ejecuciones; el intervalo es un bootstrap sobre tareas; los tokens de salida y las llamadas a herramientas son medias sobre intentos resueltos en las tareas que ambos modelos resuelven en ese esfuerzo; los tokens de salida incluyen el razonamiento. El adaptador en esfuerzo `high` usa un 21% menos de tokens de salida que el modelo base en `low` en SWE-bench Pro (hard 51) y empata en precision con el base en `high` (69,3%). Los fallos de infraestructura se repitieron y los que no se completaron se excluyeron en ambos lados; los timeouts del agente cuentan como fallos.

## Requisitos de hardware

- VRAM estimada: el modelo base tiene 35B parametros totales y 3B activos; en BF16 se situa en torno a 70 GB de pesos, aunque no se han publicado cifras oficiales de VRAM en la informacion disponible. La version GGUF Q8_0 fusionada reduce el requisito respecto a BF16, pero no se indica el tamano exacto del archivo.
- GPU recomendadas: no disponible en la informacion proporcionada. Por tamano, el modelo base en BF16 no cabe en GPUs de consumo de 24 GB; la version GGUF Q8_0 fusionada podria requerir varias GPUs o memoria unificada, pero no se especifica.
- Compatibilidad con GPU de consumo: no disponible. La model card no publica requisitos de VRAM ni GPU concretas.
- Opciones de despliegue: vLLM 0.35.0rc1.dev384 (commit 486a9b171) con transformers 5.25.1, `--tokenizer-mode hf`, `--enable-lora --max-lora-rank 32 --lora-modules qwen4-pi=./qwen4-pi`, `--enable-auto-tool-choice --tool-call-parser qwen3_xml --reasoning-parser qwen3`, `--max-model-len 262144` y `--default-chat-template-kwargs '{"enable_thinking": true, "reasoning_effort": "high"}'`; tambien llama.cpp mediante el GGUF Q8_0 de harness-hub/Qwen4-35B-A3B-pi-adapted-GGUF.
- Latencia y throughput: no se publican cifras de latencia ni throughput; la model card solo reporta tokens de salida y llamadas a herramientas por intento resuelto (ver tabla de benchmarks).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en agentes de codigo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-pi-adapted (este adaptador) | 35B totales / 3B activos (base) + LoRA | 262.144 tokens | Terminal-Bench 2.1: 62,4%–76,4% segun esfuerzo; SWE-bench Pro (hard 51): 65,0%–84,3% | Apache 2.0 | Hugging Face (LoRA safetensors y GGUF Q8_0) |
| Qwen/Qwen4-35B-A3B (modelo base) | 35B totales / 3B activos | 262.144 tokens en la evaluacion | Terminal-Bench 2.1: 66,9%–74,8%; SWE-bench Pro (hard 51): 66,0%–84,3% | Apache 2.0 | Hugging Face |
| Otras alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible | no disponible |

La unica comparacion publicada en la informacion disponible es frente al modelo base Qwen/Qwen4-35B-A3B: el adaptador mantiene la precision dentro del ruido (todos los intervalos del 95% incluyen cero) y reduce tokens de salida y llamadas a herramientas en los seis ajustes evaluados. No se han proporcionado datos de otros modelos comparables.

## Limitaciones y advertencias

- En Terminal-Bench 2.1 con esfuerzo `low`, el adaptador obtiene 4,5 puntos menos de precision que el modelo base (62,4% frente a 66,9%), aunque el intervalo de confianza incluye cero; conviene tenerlo en cuenta si se usa `low` en produccion.
- Las evaluaciones se realizaron exclusivamente bajo pi 1.8.0 con vLLM 0.35.0rc1.dev384 y `--tokenizer-mode hf`; sin ese flag, vLLM reciente usa su propio renderer de Qwen4, con el que el adaptador no fue evaluado.
- El adaptador se entreno para el harness pi; su comportamiento fuera de ese harness o con otras plantillas de chat no esta documentado.
- No se dispone de informacion sobre sesgos, riesgo de alucinacion, idiomas soportados ni evaluaciones de seguridad del adaptador.
- El adaptador hereda las limitaciones del modelo base Qwen/Qwen4-35B-A3B, que no se detallan en la informacion proporcionada.
- La licencia Apache 2.0 permite uso comercial, pero no se especifican restricciones adicionales del modelo base ni del harness pi.
- Los resultados de benchmarks provienen de 3 ejecuciones por tarea en sandboxes con acceso a internet; los intervalos de confianza son amplios en algunos ajustes (por ejemplo, −10,7 a +1,9 en Terminal-Bench 2.1 `low`).
- El repositorio del adaptador ocupa 0.0 GB segun los metadatos de Hugging Face; el tamano real de los pesos LoRA no se detalla.

## Enlaces

- Hugging Face del adaptador: https://huggingface.co/harness-hub/Qwen4-35B-A3B-pi-adapted
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Version GGUF Q8_0 fusionada: https://huggingface.co/harness-hub/Qwen4-35B-A3B-pi-adapted-GGUF
- Repositorio del agente pi: https://github.com/earendil-works/pi
- Blog post del autor: https://huggingface.co/blog/qwen4-harness-adapters
- Figuras interactivas de los adaptadores: https://harness-hub-harness-adapters-figures.static.hf.space/pareto-anim.html
