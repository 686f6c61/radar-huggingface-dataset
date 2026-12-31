# leeyam/ShaderArt-dynamic

## Resumen

ShaderArt-dynamic es un adaptador LoRA publicado por leeyam sobre el modelo base Qwen2.5-VL-7B-Instruct. Su tarea es la generacion de shaders GLSL de tipo ShaderToy con animacion: recibe ocho fotogramas de una animacion de un segundo (renderizados en `iTime = k/8` para `k = 0..7`, escalados a 512x512) y un shader previo estatico del primer fotograma, y produce una funcion `mainImage` que reproduce el movimiento mediante la variable `iTime`.

El modelo forma parte del trabajo ShaderArt (Gabay y Werman, arXiv:2612.47350), orientado a la generacion de codigo de shaders condicionada por imagen con modelos vision-lenguaje. Se entrenó sobre el subconjunto dinamico del dataset ShadeSet (81.000 animaciones), primero con SFT y despues con GRPO de seleccion de aristas guiado por similitud CLIP. Es relevante porque cubre una tarea de generacion de codigo muy especializada (graficos inversos en GLSL) donde los modelos generalistas fallan: segun la model card, el adaptador obtiene una distancia CLIP de 0,0120 frente a 0,1618 del Qwen2.5-VL-7B base y 0,0355 de GPT-5.5 en el subconjunto de evaluacion.

Al tratarse de un adaptador PEFT (0,3 GB en el repositorio) sobre un modelo de 7.000 millones de parametros, no es un modelo autonomo: requiere cargar el base Qwen2.5-VL-7B-Instruct y el adaptador con `peft`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre Qwen2.5-VL-7B-Instruct (transformer multimodal vision-lenguaje con LoRA en el LLM y en el codificador de vision) |
| Parametros totales | Modelo base de 7.000 millones de parametros; los parametros del adaptador LoRA no estan detallados en la informacion disponible (repositorio de 0,3 GB) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (heredada del modelo base Qwen2.5-VL-7B-Instruct; no especificada en la ficha) |
| Tipos de cuantizacion | No disponible (el adaptador se distribuye en safetensors; las cuantizaciones dependerian del modelo base) |
| Idiomas soportados | No disponibles (la tarea es generacion de codigo GLSL; los prompts de la model card estan en ingles) |
| Licencia | MIT |
| Formato de pesos | safetensors (adaptador PEFT/LoRA), distribucion en la libreria `peft` |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA sobre Qwen2.5-VL-7B-Instruct. El LoRA se aplica en dos zonas: en el modelo de lenguaje sobre `q/k/v/o_proj` con rango r = 64 y alpha = 32, y en el codificador de vision sobre `qkv`, `proj`, `gate/up/down_proj` y el patch embedding con rango r = 32 y alpha = 64. El optimizador empleado en SFT es AdamW con una tasa de aprendizaje de 1e-4 y tamano de lote efectivo 4; el entrenamiento se hizo primero solo con fotogramas y despues anadiendo el shader previo.

La segunda fase es GRPO de seleccion de aristas, de 500 pasos, con G = 15, tasa de aprendizaje 1e-6 y beta = 0,04. La recompensa es la similitud CLIP ViT-B/32 entre los fotogramas renderizados y los objetivo, promediada sobre los ocho fotogramas; las recompensas se normalizan con un softmax sobre el grupo con temperatura T = 0,005 y solo las 3 mejores y 3 peores completaciones conservan una ventaja distinta de cero. El LoRA de vision permanece congelado en esta fase. El dataset de partida (leeyam/ShadeSet) contiene 81.000 animaciones en su subconjunto dinamico y suministra tambien el campo `prior_static_shader` usado como shader previo.

## Capacidades

- Generacion de codigo GLSL de tipo ShaderToy: produce una funcion `mainImage` que utiliza `iTime` para reproducir la animacion dada.
- Entrada multimodal image-text-to-text: procesa ocho imagenes de 512x512 mas un texto de instrucciones y un shader previo.
- Inferencia condicionada por un priors estatico: integra un shader estatico del primer fotograma como contexto de partida.
- Generacion de codigo con validez sintactica alta: 98,4 % de shaders compilados en la evaluacion publicada.
- Razonamiento visual sobre secuencias temporales cortas (un segundo de animacion en ocho muestras).
- Decodificacion greedy en el uso recomendado por la model card; no hay indicacion de modo thinking ni de tool calling.
- Soporte multilingue de prompts: no disponible; el material publicado esta en ingles.

## Casos de uso

- Recreacion de animaciones procedimentales a partir de video corto: dado un segundo de animacion extraido en ocho fotogramas, el modelo genera un shader ShaderToy equivalente, util para prototipado rapido en sitios de demostracion o pipelines de contenido generativo.
- Asistencia en diseno de efectos en tiempo real para motores WebGL: el shader generado puede pegarse en shadertoy.com o renderizarse con `shaderart.rendering.ShaderRenderer` para iterar sobre transiciones y efectos animados antes de portarlos a un motor.
- Compresion de secuencias a codigo reproducibile: convertir una animacion de referencia en un shader compacto en lugar de almacenar fotogramas, adecuado para recursos ligeros en aplicaciones web.
- Investigacion en graficos inversos: el adaptador sirve como linea base reproducible (con dataset ShadeSet y script de evaluacion) para trabajos comparativos de generacion de codigo a partir de imagenes animadas.
- Prototipado de filtros de artistas tecnicos: partiendo de un shader estatico como prior y ocho fotogramas de un efecto deseado, el modelo propone la version animada, que luego refine el artista manualmente.
- Automatizacion de benchmarks de compilacion GLSL: el pipeline permite generar shaders candidatos y medir tasa de compilacion y similitud CLIP cada vez que se cambia el modelo base o los parametros de inferencia.
- Generacion educativa de ejemplos de `iTime`: producir ejemplos animados para ensenar a escribir shaders que dependan del tiempo, siempre con revision humana del codigo.

## Benchmarks y rendimiento

Evaluacion sobre un subconjunto estratificado de 900 muestras del split de test dinamico de ShadeSet (300 por numero de formas), decodificacion greedy; metricas promediadas sobre los ocho fotogramas y sobre shaders que compilaron.

| Modelo | CLIP dist ↓ | L1 ↓ | Compilado % ↑ |
|---|---|---|---|
| Qwen2.5-VL-7B (base) | 0,1618 | 0,4147 | 64,8 |
| GPT-5.5 | 0,0355 | 0,0984 | 99,3 |
| Gemini 3.1 Pro | 0,0875 | 0,2319 | 85,9 |
| ShaderArt-dynamic | 0,0120 | 0,0521 | 98,4 |

## Requisitos de hardware

- VRAM estimada: el adaptador es inferior a 0,3 GB, pero hay que cargar el base Qwen2.5-VL-7B-Instruct. En bfloat16, el base suele requerir en torno a 14-16 GB de VRAM incluyendo cache para ocho imagenes de 512x512 (estimacion orientativa, no publicada por el autor).
- GPU recomendadas: A100/H100 o similares para lote alto y contexto largo; una RTX 4090 de 24 GB es suficiente para inferencia en bfloat16 con un batch pequeno.
- Cabe en GPU de consumo: si, en GPUs de 24 GB (RTX 3090, 4090) con bfloat16; en 16 GB requeriria cuantizacion del modelo base, dato no publicado.
- Opciones de despliegue: la model card muestra `transformers` + `peft` como ruta de referencia. Opciones como vLLM, llama.cpp, Ollama o TGI con soporte de adaptadores LoRA en modelos Qwen2.5-VL no se han confirmado en la informacion disponible.
- Latencia y throughput: no disponibles. La generacion indicada es greedy con `max_new_tokens = 2048`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | CLIP dist ↓ | Compilado % ↑ | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| ShaderArt-dynamic | 7.000 millones (base) + LoRA | No disponible | 0,0120 | 98,4 | MIT | Hugging Face |
| Qwen2.5-VL-7B-Instruct (base sin adaptador) | 7.000 millones | No disponible en esta ficha | 0,1618 | 64,8 | No disponible en esta ficha | Hugging Face |
| ShaderArt-static | 7.000 millones (base) + LoRA | No disponible | No disponible para animacion (modelo estatico) | No disponible | MIT (repositorio hermano) | Hugging Face |
| GPT-5.5 | No disponible | No disponible | 0,0355 | 99,3 | Propietaria | API |
| Gemini 3.1 Pro | No disponible | No disponible | 0,0875 | 85,9 | Propietaria | API |

## Limitaciones y advertencias

- El campo de idiomas no esta informado: no hay evidencia publicada de comportamiento en castellano u otros idiomas.
- La evaluacion se limita a 900 muestras del split de test de ShadeSet (300 por numero de formas); el rendimiento fuera de esa distribucion (escenas reales, animaciones con camara, efectos complejos) no esta medido.
- Aunque el 98,4 % de los shaders compila, un 1,6 % restante y posiblemente casos compilados pero visualmente incorrectos requieren validacion en produccion.
- La tarea es de nicho: el adaptador no es un asistente general y su fine-tuning puede degradar capacidades genericas del modelo base.
- Riesgo de alucinacion en nombres de uniformes, constantes o sintaxis de GLSL no vista en ShadeSet.
- La licencia MIT cubre el adaptador, pero debe verificarse la licencia del modelo base Qwen2.5-VL-7B-Instruct para el uso comercial conjunto.
- La metadata es incompleta: no se publican numero exacto de parametros del LoRA, contexto ni cuantizaciones soportadas.
- Los resultados se obtienen con decodificacion greedy y un prompt de instrucciones fijo (`prompt.txt`); cambios en el prompt pueden variar la tasa de compilacion.
- El modelo se distribuye como adaptador PEFT: no es autocontenido y depende de la libreria `peft` y de `transformers`.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/leeyam/ShaderArt-dynamic
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-VL-7B-Instruct
- Modelo estatico hermano: https://huggingface.co/leeyam/ShaderArt-static
- Dataset: https://huggingface.co/datasets/leeyam/ShadeSet
- Codigo: https://github.com/leeyamoon/ShaderArt
- Paper: https://arxiv.org/abs/2612.47350
- ShaderToy (entorno de prueba de shaders): https://www.shadertoy.com/new
