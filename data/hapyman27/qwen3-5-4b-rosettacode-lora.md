# hapyman27/Qwen3.5-4B-RosettaCode-LoRA

## Resumen

Qwen3.5-4B-RosettaCode-LoRA es un adaptador LoRA entrenado por el usuario hapyman27 sobre el modelo base Qwen/Qwen3.5-4B, orientado a la generacion de programas correctos a partir de enunciados de Rosetta Code en 11 lenguajes: Python, C, Java, C++, C#, JavaScript, R, SQL (SQLite), Rust, PHP y Bash. El problema que aborda es concreto: el modelo base agota el limite de tokens razonando en el 63% de los prompts de tipo thinking y falla pruebas de ejecucion; el adaptador reduce ese corte al 4% y eleva la tasa de aprobacion de pruebas en sandbox del 20,8% al 30,8% en 400 prompts retenidos.

El entrenamiento se hizo en dos fases, SFT y despues un GRPO corto, con Unsloth sobre una unica RTX 4070 de 12 GB, lo que lo convierte en un ejemplo reproducible de ajuste eficiente de un modelo de 4B con LoRA de rango 16. El repositorio contiene solo el adaptador (0,2 GB), no los pesos fusionados, y soporta los modos thinking y non-thinking del modelo base. La relevancia practica esta en que mejora la tasa de exito en tareas de traduccion entre lenguajes de programacion sin sacrificar el modelo base, y ademas acorta la generacion media de 2.944 a 1.229 tokens nuevos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre Qwen/Qwen3.5-4B; rango 16, alpha 16, sin dropout, aplicado a capas de atencion, linear-attention (`in_proj_qkv`, `out_proj`) y MLP del modelo de lenguaje |
| Parametros totales | No disponible (adaptador de 0,2 GB; el modelo base es de 4B) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Base congelado en bfloat16 sin cuantizar durante el entrenamiento; cuantizaciones para inferencia no disponibles |
| Idiomas soportados | No disponible (la model card no declara idiomas naturales; el entrenamiento cubre 11 lenguajes de programacion) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen3.5-4B, que expone capas de atencion, capas de linear-attention (`in_proj_qkv`, `out_proj`) y capas MLP en su modelo de lenguaje, ademas de un vision tower que no se entreno. La LoRA tiene rango 16 y alpha 16, sin dropout, y el modelo base congelado se mantuvo en bfloat16 sin cuantizacion. El entrenamiento se ejecuto con Unsloth en una RTX 4070 de 12 GB.

La fase 1 (SFT, unas 11 horas) uso una epoca sobre 46.635 de las 49.282 filas del dataset `hapyman27/1-rosetta-code-sft-qwen3.5-4b`; las filas de mas de 4.096 tokens se descartaron, no se truncaron. El optimizador fue AdamW de 8 bits con tasa de aprendizaje 1e-4, decaimiento coseno, 30 pasos de warm-up, lotes de 16 secuencias y 2.915 pasos, con perdida solo en los tokens de respuesta. La perdida en tareas retenidas fue de 0,501 tras 300 pasos y de 0,459 al final. La fase 2 (GRPO, unas 4 horas) uso 480 prompts del dataset `hapyman27/2-rosetta-code-grpo-qwen3.5-4b` (aproximadamente el 3% del total), seleccionados al azar entre prompts de hasta 768 tokens; 240 pasos con 2 prompts por paso, 4 muestras por prompt, maximo de 2.048 tokens nuevos, temperatura 0,8 y tasa de aprendizaje 2e-5. La recompensa combinaba el `correctness_reward` del dataset (ejecucion contra pruebas) con `format_reward`.

## Capacidades

- Generacion de programas completos a partir de enunciados en 11 lenguajes: Python, C, Java, C++, C#, JavaScript, R, SQL (SQLite), Rust, PHP y Bash.
- Traduccion de soluciones entre lenguajes de programacion, en linea con el catalogo de tareas de Rosetta Code.
- Dos modos de generacion: thinking (con etiquetas think) y non-thinking, activados mediante `enable_thinking`.
- Formato conversacional con plantilla de chat de Qwen.
- Integracion como adaptador PEFT en `transformers` y en vLLM (probado con 0.36.0, `enable_lora=True`).
- Soporte de la rama `sft` (`revision="sft"`) para recuperar el adaptador de la fase previa al GRPO.
- No se declara soporte especifico de tool calling, agentes multistep, vision (el vision tower no se entreno), audio ni busqueda web.

## Casos de uso

- Generacion de utilidades pequenas en Python o JavaScript: el adaptador resuelve el 51,1% (Python) y el 42,9% (JavaScript) de prompts retenidos en sus pruebas, y su tarea principal coincide con la generacion de scripts cortos.
- Traduccion de codigo entre lenguajes: dado un algoritmo en Python, el modelo puede reescribirlo en C, Rust, Java o PHP, que es exactamente la tarea sobre la que se entreno con pares de Rosetta Code.
- Automatizacion de scripts de administracion en Bash: con un 25,0% de aprobacion en pruebas, es util como primer borrador en tareas acotadas de shell, revisadas por un humano antes de ejecutarse.
- Generacion de consultas SQL Sqlite para pruebas y prototipos: aunque SQL es el lenguaje mas debil (6,8%), sirve para consultas sencillas que el usuario valida en un entorno de pruebas.
- Prototipado en lenguajes de sistemas (C, Rust, C++): la tasa ronda el 28,6-35,2%, lo que lo hace util para esqueletos de funciones con pruebas unitarias visibles.
- Aprendizaje y formacion: al estar basado en Rosetta Code, el modelo puede producir ejemplos comparativos de un mismo algoritmo en varios lenguajes, utiles en documentacion tecnica y cursos.
- Evaluacion de pipelines de codigo: el adaptador sirve como referencia reproducible de SFT + GRPO sobre un modelo de 4B, con dos datasets publicos y scripts de evaluacion en sandbox.

## Benchmarks y rendimiento

Resultados en prompts retenidos de Rosetta Code, con aprobacion solo si el programa supera todas las pruebas en sandbox. Configuracion comun: temperatura 0,6, top-p 0,95, una muestra y maximo de 6.144 tokens nuevos.

| Metrica | Prompts | Base | SFT | SFT + GRPO |
|---|---|---|---|---|
| Todos | 400 | 20,8% | 28,2% | 30,8% |
| Thinking | 206 | 14,6% | 28,6% | 32,5% |
| Non-thinking | 194 | 27,3% | 27,8% | 28,9% |
| Corte por limite de tokens | 400 | 35,2% | 14,8% | 4,0% |
| Tokens nuevos medios | 400 | 2.944 | 1.803 | 1.229 |

Comparativa GRPO frente a SFT sobre prompts nuevos:

| Conjunto | Prompts | SFT | SFT + GRPO | p |
|---|---|---|---|---|
| Prompts nuevos | 547 | 31,1% | 37,3% | 0,0014 |
| Todos los retenidos | 947 | 29,9% | 34,5% | 0,0011 |
| Thinking | 479 | 30,1% | 33,4% | 0,11 |
| Non-thinking | 468 | 29,7% | 35,7% | 0,003 |

Por lenguaje (947 prompts retenidos):

| Lenguaje | Prompts | SFT | SFT + GRPO |
|---|---|---|---|
| Python | 92 | 44,6% | 51,1% |
| PHP | 90 | 35,6% | 48,9% |
| JavaScript | 91 | 40,7% | 42,9% |
| Java | 91 | 37,4% | 40,7% |
| C# | 91 | 33,0% | 36,3% |
| C++ | 91 | 34,1% | 35,2% |
| Rust | 92 | 26,1% | 30,4% |
| C | 91 | 19,8% | 28,6% |
| Bash | 88 | 21,6% | 25,0% |
| R | 86 | 17,4% | 18,6% |
| SQL | 44 | 4,5% | 6,8% |

El adaptador resolvio 73 prompts que el modelo base no resolvio y perdio 33 que el base si resolvio (prueba exacta de McNemar, p = 0,0001). No se ejecutaron otros benchmarks, de modo que no hay datos sobre efectos en capacidades generales.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El entrenamiento se hizo con el base congelado en bfloat16 sobre 12 GB (RTX 4070), lo que sugiere que la inferencia en bfloat16 necesita aproximadamente 8-10 GB mas el coste del adaptador.
- GPU recomendadas: no disponible como recomendacion del autor; el unico equipo documentado es una RTX 4070 de 12 GB para entrenamiento.
- Cabe en GPU de consumo: el entrenamiento completo cabe en una RTX 4070 de 12 GB con Unsloth; no hay datos de inferencia en gamas inferiores.
- Opciones de despliegue: `transformers` con `PeftModel` (ejemplo oficial en la model card) y vLLM 0.36.0 con `enable_lora=True`. No se documenta llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles. Si se conoce la longitud media de generacion: 1.229 tokens nuevos en prompts de evaluacion frente a 2.944 del modelo base.

## Comparativa con modelos similares

| Modelo | Categoria | Parametros | Aproba en sandbox (Rosetta Code) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Base Qwen/Qwen3.5-4B | Base | 4B | 20,8% (400 prompts) | Apache 2.0 | Hugging Face |
| Qwen3.5-4B + SFT (rama `sft`) | Adaptador | 4B base + LoRA | 29,9% (947 prompts) | Apache 2.0 | Hugging Face |
| Qwen3.5-4B-RosettaCode-LoRA (este) | Adaptador | 4B base + LoRA | 34,5% (947 prompts) | Apache 2.0 | Hugging Face |
| Otros adaptadores de codigo sobre Qwen | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de comparaciones frente a otros adaptadores de codigo ni frente a modelos de traduccion de lenguajes; las cifras por lenguaje solo son comparables directamente con el SFT previo.

## Limitaciones y advertencias

- La mayoria de programas generados para tareas no triviales falla al menos una prueba; el codigo debe revisarse antes de usarlo en produccion.
- SQL es el lenguaje mas debil (6,8% de aprobacion), seguido de R (18,6%) y Bash (25,0%).
- Gran parte de la mejora sobre el modelo base viene de razonar menos y terminar dentro del limite de tokens; con un limite mayor el base probablemente subiria y la brecha podria reducirse, algo que no se probo.
- La evaluacion usa pruebas generadas por el mismo pipeline que los datos de entrenamiento; no se midio el efecto en capacidades generales ni hay benchmarks estandar (MMLU, HumanEval, GSM8K).
- El modelo base se evaluo solo en los primeros 400 prompts, no en los 947.
- No hay informacion sobre sesgos; el riesgo de alucinacion en APIs de lenguaje y librerias es relevante dado el defecto de las pruebas.
- La licencia del adaptador es Apache 2.0 (la del modelo base), pero los datos de entrenamiento derivan de Rosetta Code (GFDL 1.3) y de salidas de un modelo DeepSeek servido con Ollama, lo que conviene revisar antes de un uso comercial.
- El repositorio contiene solo el adaptador: es obligatorio descargar Qwen/Qwen3.5-4B y cargarlo con PEFT o vLLM.
- No se declaran idiomas naturales soportados ni longitud de contexto en la model card.
- No hay informacion sobre requisitos de hardware para inferencia ni sobre otras opciones de despliegue distintas de `transformers` y vLLM.

## Enlaces

- Adaptador en Hugging Face: https://huggingface.co/hapyman27/Qwen3.5-4B-RosettaCode-LoRA
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Dataset de SFT: https://huggingface.co/datasets/hapyman27/1-rosetta-code-sft-qwen3.5-4b
- Dataset de GRPO: https://huggingface.co/datasets/hapyman27/2-rosetta-code-grpo-qwen3.5-4b
- Rama con el adaptador solo SFT: https://huggingface.co/hapyman27/Qwen3.5-4B-RosettaCode-LoRA/tree/sft
- Rosetta Code: https://rosettacode.org
