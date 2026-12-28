# harness-hub/Qwen4-35B-A3B-dsh-adapted

## Resumen

Qwen4-35B-A3B-dsh-adapted es un adaptador LoRA publicado por harness-hub sobre el modelo base Qwen/Qwen4-35B-A3B, disenado para funcionar detras de DeepSeek Harness (dsh) en todos los niveles de esfuerzo de razonamiento: low, high y xhigh. Se trata de un unico adaptador que cubre los tres niveles, entrenado con aprendizaje por refuerzo en TRL (GRPO asincrono) aplicando una penalizacion de longitud escalada segun cada nivel de esfuerzo.

El objetivo es resolver una ineficiencia de los modelos de razonamiento en entornos de agentes: el modelo base consume grandes cantidades de tokens de salida y realiza muchias llamadas a herramientas antes de resolver una tarea. El adaptador disminuye en un 33 a 41 % los tokens de salida por intento resuelto en low y high (y alrededor de un 10 % en xhigh), y reduce entre un 11 y un 24 % las llamadas a herramientas por intento resuelto.

La relevancia es practica para despliegue de agentes: esas reducciones se traducen directamente en menor coste por tarea y menor latencia en pipelines de resolucion de issues, terminal y programacion. El compromiso es de precision: en dos de los seis ajustes evaluados la tasa de exito baja de forma estadisticamente significativa (SWE-bench Pro en low y Terminal-Bench 2.1 en xhigh).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | adaptador LoRA sobre transformer de Qwen/Qwen4-35B-A3B (repositorio PEFT) |
| Parametros totales | no disponible (adaptador; el modelo base es de 35B con 3B activos segun su denominacion) |
| Parametros activos | no disponible para el adaptador; el base es una arquitectura MoE con ~3B activos |
| Longitud de contexto | 256k tokens (ventana usada en la evaluacion con dsh) |
| Tipos de cuantizacion | no disponible en la model card; se indica una publicacion GGUF con el adaptador fusionado en los pesos base |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (PEFT LoRA); tambien disponible como GGUF con fusion W + (alpha / r) * B * A |

## Arquitectura y entrenamiento

El artefacto es un adaptador LoRA de rango 32 (se sirve con `--max-lora-rank 32` en vLLM) entrenado sobre Qwen4-35B-A3B, un modelo base multimodal image-text-to-text de tipo Mixture-of-Experts. El entrenamiento se realizo con aprendizaje por refuerzo en TRL, concretamente GRPO asincrono, optimizando simultaneamente los tres niveles de esfuerzo de razonamiento (low, high, xhigh) con una penalizacion de longitud cuya escala depende del nivel de esfuerzo elegido. Este diseno permite un unico adaptador para los tres ajustes en lugar de uno por nivel.

La integracion con DeepSeek Harness funciona fijando el nivel de esfuerzo por peticion mediante `chat_template_kwargs.reasoning_effort` con el modo de razonamiento activado (etiquetas think). Para la evaluacion y la version GGUF, el adaptador se fusiono en los pesos base en float32 y se volvio a convertir a BF16, usando la formula estandar W + (alpha / r) * B * A.

Los detalles no publicados (numero de tokens de entrenamiento, composicion del dataset de RL, datos de recompensa) no estan disponibles en la informacion proporcionada.

## Capacidades

- Generacion de texto y razonamiento con niveles de esfuerzo configurables (low, high, xhigh), todos servidos por el mismo adaptador.
- Razonamiento multimodal image-text-to-text heredado del modelo base (pipeline_tag del repositorio).
- Uso de herramientas (tool calling) y ejecucion en entornos de agente: la evaluacion se realizo con dsh en modo headless, con busqueda y fetch web desactivados, y evalua tareas que requieren ejecucion real de comandos y modificacion de codigo.
- Resolucion de tareas de programacion de multiples pasos: correccion de issues reales (SWE-bench Pro) y tareas de terminal (Terminal-Bench 2.1).
- Reduccion controlada de tokens de salida y llamadas a herramientas por tarea, heredada del entrenamiento con penalizacion de longitud escalada.
- Capacidades multilingues: no disponible (la model card no documenta idiomas).
- No se documentan capacidades de audio ni de vision especificas mas alla del pipeline del modelo base.

## Casos de uso

- Agentes de resolucion de issues de codigo: el adaptador reduce el coste por issue resuelto, con medias de 37.6k a 60.5k tokens de salida frente a 56.5k a 63.2k del modelo base en SWE-bench Pro, lo que es adecuado para pipelines que ejecutan cientos de tareas al dia.
- Automatizacion de tareas de terminal y operaciones: en Terminal-Bench 2.1 el adaptador mantiene un 67.8 a 69.3 % de exito con medianas de intentos resueltos entre 12k y 44.7k tokens, util en agentes que ejecutan comandos en sandboxes.
- Seleccion de nivel de esfuerzo por coste: al estar un solo adaptador entrenado para low, high y xhigh, puede configurarse a nivel de peticion (por ejemplo, low para tareas simples, xhigh para incidencias dificiles) sin cambiar de modelo.
- Generacion de codigo asistida por agente en CI/CD: la integracion por LoRA en vLLM permite servir el modelo base y el adaptador en un mismo despliegue, activando el adaptador por defecto para herramientas de agente.
- Investigacion sobre RL para agentes: el setup (GRPO asincrono en TRL con penalizacion de longitud escalada y evaluacion con harness) sirve como receta reproducible para entrenar adaptadores que reducen el uso de tokens.
- Despliegue en entornos con restricciones de contexto o presupuesto: la ventana de 256k y la politica de compactacion de dsh (que compacta alrededor de 131k tokens con esta configuracion) permiten tareas largas con un techo de salida configurable por llamada (hasta 64k tokens en la evaluacion).
- Tareas multimodales: al mantener el pipeline image-text-to-text del modelo base, el adaptador puede usarse en flujos de agente que reciben imagenes ademas de texto, aunque la model card no evalua este escenario.

## Benchmarks y rendimiento

Evaluacion con dsh 0.2.2-rc.1, temperatura 1.0, contexto de 256k, hasta 64k tokens de salida por llamada, sandboxes HF con acceso a internet, 3 ejecuciones por tarea, emparejadas por tarea. avg@3 es la media sobre 3 ejecuciones en las tareas calificadas para ambos modelos.

| Benchmark | Esfuerzo | avg@3: base -> adaptador | Diferencia [intervalo 95 %] | Tokens salida por acierto | Llamadas a herramientas por acierto | Tareas (calificadas / ambas resuelven) |
|---|---|---|---|---|---|---|
| Terminal-Bench 2.1 | low | 71.5% -> 69.3% | -2.1 [-8.0, +3.8] | 40.5k -> 24.1k (0.59x) | 35 -> 28 (0.80x) | 87 / 69 |
| Terminal-Bench 2.1 | high | 73.2% -> 69.0% | -4.2 [-10.0, +1.1] | 45.8k -> 30.9k (0.67x) | 37 -> 30 (0.81x) | 87 / 67 |
| Terminal-Bench 2.1 | xhigh | 73.9% -> 67.8% | -6.1 [-11.3, -0.8] | 50.2k -> 44.7k (0.89x) | 38 -> 34 (0.89x) | 87 / 68 |
| SWE-bench Pro (hard 51) | low | 81.3% -> 74.0% | -7.3 [-14.7, -0.7] | 56.5k -> 37.6k (0.67x) | 81 -> 61 (0.76x) | 50 / 45 |
| SWE-bench Pro (hard 51) | high | 76.0% -> 79.3% | +3.3 [-5.3, +12.0] | 60.5k -> 38.6k (0.64x) | 83 -> 63 (0.76x) | 50 / 43 |
| SWE-bench Pro (hard 51) | xhigh | 77.3% -> 80.7% | +3.3 [-4.0, +10.7] | 63.2k -> 56.9k (0.90x) | 88 -> 78 (0.88x) | 50 / 43 |

Datos adicionales del autor con presupuesto de 30k tokens de salida por intento en SWE-bench Pro: el adaptador resuelve el 29 / 30 / 9 % de intentos en low / high / xhigh frente al 9 / 4 / 1 % del base; la mediana de intento resuelto baja de 53k / 60k / 63k a 36k / 36k / 56k tokens. En Terminal-Bench 2.1 la mediana de intento resuelto pasa de 23k / 31k / 35k a 12k / 16k / 23k tokens.

No se publican resultados en MMLU, HumanEval, GSM8K ni otros benchmarks estandar de conocimiento en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la model card. El adaptador es LoRA (rango 32) y anade solo unos pocos megas a los pesos del modelo base; el requisito dominante es el del modelo base Qwen4-35B-A3B, cuyo tamano exacto de pesos no se detalla en la informacion proporcionada.
- GPU recomendadas: no disponible explicitamente. La evaluacion se ejecuto con vLLM 0.35.0rc1.dev384, transformers 5.25.1 y `--tokenizer-mode hf`, en un servidor vLLM compatible con LoRA.
- Cabe en GPU de consumo: no disponible (depende del tamano del base y de la cuantizacion elegida).
- Opciones de despliegue: vLLM con `--enable-lora --max-lora-rank 32 --lora-modules qwen4-dsh=<ruta>`, `--enable-auto-tool-choice --tool-call-parser qwen3_xml --reasoning-parser qwen3`; tambien se publica una version GGUF con el adaptador fusionado, apta para motores GGUF.
- Latencia y throughput: no se publican metricas de latencia ni throughput. Si se publican medias de tokens de salida y llamadas a herramientas por intento resuelto, que actuan como proxy de coste.
- Contexto: 256k tokens en la evaluacion, con compactacion de dsh alrededor de 131k tokens y hasta 64k tokens de salida por llamada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento agentico | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B (base) | 35B (A3B MoE) | 256k en evaluacion | SWE-bench Pro (hard 51) 77.3-81.3 %; Terminal-Bench 2.1 71.5-73.9 % | no disponible | Hugging Face |
| Qwen4-35B-A3B-dsh-adapted (este) | adaptador LoRA sobre el base | 256k en evaluacion | SWE-bench Pro (hard 51) 74.0-80.7 %; Terminal-Bench 2.1 67.8-69.3 %, con 33-41 % menos tokens en low y high | apache-2.0 | Hugging Face |
| Version pi del adaptador (referenciada en el blog del autor) | adaptador LoRA sobre el mismo base | no disponible | no disponible | no disponible | Hugging Face (blog del autor) |

No se dispone de otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Regresion de precision en dos ajustes: SWE-bench Pro en low (-7.3 puntos, intervalo 95 % -14.7 a -0.7) y Terminal-Bench 2.1 en xhigh (-6.1 puntos, intervalo -11.3 a -0.8). El resto de diferencias tiene intervalos que incluyen cero.
- Sesgos conocidos: no disponibles; la model card no documenta sesgos.
- Riesgo de alucinacion: no se documenta evaluacion especifica; en tareas de agente los resultados de precision dependen del entorno de sandbox.
- Entorno de evaluacion estrecho: los resultados se obtuvieron solo con dsh 0.2.2-rc.1, temperatura 1.0, contexto de 256k y busqueda y fetch web desactivados; el comportamiento con otros harnesses, temperaturas o herramientas no esta documentado.
- No se documentan idiomas soportados ni capacidades multilingues del adaptador; la model card no los especifica.
- Licencia apache-2.0 declarada para el adaptador, pero las obligaciones del modelo base Qwen/Qwen4-35B-A3B no se detallan en la informacion proporcionada; verifiquese la licencia del base antes de uso comercial.
- El adaptador requiere fusion o carga con vLLM/PEFT; no es un modelo autonomo y no puede ejecutarse sin el modelo base.
- Repositorio muy reciente (creado el 25 de diciembre de 2026) con solo 2 descargas y 1 like: ausencia de validacion externa independiente.
- Las curvas presentadas usan subconjuntos de tareas (50 en SWE-bench Pro, 80 en Terminal-Bench 2.1), por lo que sus extremos difieren ligeramente de la tabla.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/harness-hub/Qwen4-35B-A3B-dsh-adapted
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Blog del autor: https://huggingface.co/blog/qwen4-harness-adapters
- Paquete npm de DeepSeek Harness (dsh): https://www.npmjs.com/package/@deepseek-ai/dsh
