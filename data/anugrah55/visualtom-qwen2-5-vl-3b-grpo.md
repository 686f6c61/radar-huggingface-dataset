# anugrah55/visualtom-qwen2.5-vl-3b-grpo

## Resumen

VisualToM-Gym GRPO es un adaptador LoRA de rango 64 sobre Qwen2.5-VL-3B-Instruct, entrenado con GRPO (Group Relative Policy Optimization) mediante TRL para resolver tareas de teoria de la mente visual. El autor, anugrah55, lo entrena dentro de VisualToM-Gym, un entorno OpenEnv construido sobre el generador de pruebas del articulo "Perception, Not Reasoning, Limits Visual Theory of Mind" (arXiv 2611.10694). El modelo recibe una imagen de cinco o seis paneles con dos personajes, un objeto y dos contenedores, y debe responder donde cree el personaje azul que esta el objeto amarillo.

La relevancia del modelo es acotada pero metodologicamente interesante: no es un modelo de proposito general, sino una demostracion de que el ajuste fino con RL sobre un modelo de vision-lenguaje de 3B parametros mejora de forma sustancial una capacidad concreta de razonamiento visual. En el conjunto de evaluacion, la precision pasa del 49,0% en el modelo base al 81,7% en el adaptador entrenado, con un intervalo de confianza del 95% de [+22,0, +44,8] puntos.

El repositorio pesa 4,1 GB y contiene unicamente los pesos del adaptador PEFT en formato safetensors, no el modelo completo. La licencia es "all rights reserved" con una excepcion limitada para los organizadores de NeurIPS 2026 ML Intern Reproductions, lo que restringe severamente su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (r=64, alpha=128) sobre transformer multimodal Qwen2.5-VL-3B-Instruct |
| Parametros totales | 3B en el modelo base; el adaptador LoRA no especifica recuento propio |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada del base Qwen2.5-VL-3B-Instruct) |
| Tipos de cuantizacion | no disponible (el adaptador se distribuye en safetensors sin cuantizar) |
| Idiomas soportados | no disponible (el entrenamiento es en ingles sobre preguntas de opcion binaria left/right) |
| Licencia | all rights reserved, con excepcion de evaluacion para organizadores de NeurIPS 2026 ML Intern Reproductions |
| Formato de pesos | safetensors (adaptador PEFT) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen2.5-VL-3B-Instruct, un transformer multimodal que procesa imagenes y texto. El entrenamiento utiliza TRL 1.19 con `GRPOTrainer`, vLLM en modo colocado, LoRA de rango 64 y alpha 128 sobre todas las capas lineales, learning rate constante de 1e-5, 8 prompts por paso con 8 muestras cada uno, 300 pasos, temperatura 1.0, beta 0 y un maximo de 48 tokens por completion. Todo el entrenamiento se ejecuto en una unica GPU A100-80GB.

La recompensa es binaria: 1 si la respuesta comprometida es correcta, 0 en caso contrario, y las respuestas ambiguas del tipo "left or right" puntuan 0. A diferencia del benchmark original del articulo, donde todas las historias son de falsa creencia con una respuesta fija por plantilla, cada episodio de VisualToM-Gym sortea aleatoriamente creencia falsa o verdadera y el espejado izquierda/derecha, de modo que una politica de respuesta fija solo acierta el 50%. La recompensa media de entrenamiento subio de 0,50 a 0,92 en los pasos 126-150 y luego se estabilizo alrededor de 0,88; a partir del paso 100 mas del 95% de los grupos de 8 muestras tenian recompensas identicas (entropia de 0,37 a 0,01), por lo que los pasos posteriores aportaron poco gradiente.

## Capacidades

- Razonamiento visual sobre teoria de la mente: responde preguntas de creencia falsa o verdadera a partir de una imagen de cinco o seis paneles.
- Comprension de escenas con multiples personajes, objetos y contenedores en una sola imagen.
- Generacion de respuestas cortas y comprometidas (media de 8,9 caracteres), sin respuestas ambiguas.
- Discriminacion de perspectiva: identifica donde cree un personaje que esta un objeto, no donde esta realmente.
- Manejo de simetria izquierda/derecha en escenas espejadas.
- Capacidad multimodal imagen-texto heredada del modelo base Qwen2.5-VL-3B-Instruct.
- No se documenta soporte de tool calling, function calling, agentes multi-paso, audio ni modo thinking explicito en la informacion proporcionada.

## Casos de uso

- Investigacion en teoria de la mente artificial: el adaptador sirve como punto de partida reproducible para estudiar si los modelos de vision-lenguaje razonan sobre creencias ajenas o solo perciben patrones, gracias a los conjuntos de evaluacion y logs publicados.
- Evaluacion de sesgos perceptuales: permite medir la persistencia del sesgo hacia "left" del modelo base y cuantificar cuanto se corrige con RL, util para auditorias de equidad en modelos multimodales.
- Reproduccion de experimentos de RL con GRPO: el script `train/grpo_visualtom.py` y los logs completos en `anugrah55/visual-tom-repro` permiten replicar el entrenamiento en una sola A100.
- Desarrollo de entornos OpenEnv: VisualToM-Gym ejemplifica como construir un entorno de recompensa verificable para tareas de razonamiento visual, reutilizable como plantilla para otros dominios.
- Pruebas de robustez ante espejado: el conjunto balanceado con escenas originales y espejadas permite evaluar la invariancia izquierda/derecha de modelos multimodales.
- Servicio de inferencia con vLLM y multiples adaptadores LoRA: el modelo se puede servir con `--enable-lora --lora-modules grpo=... --max-lora-rank 64`, util para comparar adaptadores sobre el mismo base en un unico despliegue.

## Benchmarks y rendimiento

| Conjunto de evaluacion | n | Base | Entrenado | Diferencia (IC 95% agrupado por plantilla) |
|---|---|---|---|---|
| Split de evaluacion VisualToM-Gym (semillas 900.000+) | 600 | 49,0 | 81,7 | +32,7 [+22,0, +44,8] |
| ... plantillas de entrenamiento | 379 | 47,0 | 83,9 | +36,9 |
| ... plantillas reservadas (`sally_anne_search`, `perspectives_differ`) | 221 | 52,5 | 77,8 | +25,3 [+15,8, +32,5] |
| Conjunto balanceado sobre semillas 0-49 del articulo | 1.100 | 44,6 | 78,5 | +33,8 [+22,3, +50,0] |
| 500 pruebas Stage 3 del articulo (falsa creencia, respuesta fija) | 500 | 59,0 | 65,8 | +6,8 [-8,8, +29,6] |

Desglose por celda en el split de evaluacion (base -> entrenado): falsa creencia/original 82,5 -> 95,4; falsa creencia/espejada 4,4 -> 52,5; creencia verdadera/original 29,4 -> 80,7; creencia verdadera/espejada 72,4 -> 98,4. El modelo base con el andamiaje perceptual del articulo (descripcion textual de cada panel) alcanza 62,3 en el conjunto balanceado, frente a 78,5 del adaptador usando solo la imagen.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base Qwen2.5-VL-3B-Instruct en bf16 requiere aproximadamente 6-7 GB de pesos, mas overhead de activaciones y cache KV; en cuantizacion de 4 bits cabria en torno a 2-3 GB, aunque el adaptador se distribuye sin cuantizar.
- GPU recomendadas: A100-80GB para entrenamiento (configuracion usada por el autor); para inferencia bastan GPUs consumer de gama alta como RTX 4090 (24 GB) o RTX 3090 (24 GB) en bf16.
- Cabe en GPU consumer: si, en tarjetas con 8 GB o mas en bf16 para el base de 3B, siempre que se gestione la carga de imagen y cache KV.
- Opciones de despliegue: vLLM con soporte LoRA (`--enable-lora --lora-modules grpo=... --max-lora-rank 64`), transformers con PEFT (`PeftModel.from_pretrained`), y potencialmente llama.cpp u Ollama si se fusiona el adaptador con el base y se convierte a GGUF (no documentado por el autor).
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en VisualToM | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| VisualToM-Gym GRPO (este) | 3B (base) + LoRA r=64 | no disponible | 81,7 en eval split; 78,5 en balanceado | all rights reserved | Hugging Face, adaptador PEFT |
| Qwen2.5-VL-3B-Instruct (base) | 3B | no disponible | 49,0 en eval split; 44,6 en balanceado | licencia propia de Qwen | Hugging Face |
| Qwen2.5-VL-3B-Instruct con andamiaje perceptual | 3B | no disponible | 62,3 en balanceado | licencia propia de Qwen | Hugging Face |

No se dispone de datos de otros adaptadores o modelos comparables especificamente entrenados para teoria de la mente visual en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgo residual hacia "left": la precision es del 96,1% cuando la respuesta correcta es "left" y del 60,6% cuando es "right" (base: 75,6 / 26,3). La celda mas debil es falsa creencia espejada, con 52,5%.
- El modelo no ha eliminado por completo el sesgo del base; las respuestas en el split de evaluacion son 266 left / 114 right frente a un conjunto cuya respuesta correcta es 205 left / 175 right.
- Rendimiento limitado en el benchmark original del articulo: solo +6,8 puntos con un intervalo de confianza que cruza cero ([-8,8, +29,6]), lo que sugiere que el adaptador no generaliza bien a la formulacion de respuesta fija del paper.
- Entrenamiento corto y con poca senal de gradiente tras el paso 100 (entropia de 0,37 a 0,01), lo que limita la magnitud de la mejora.
- Ambito de aplicacion muy estrecho: preguntas binarias left/right sobre escenas sinteticas de cinco o seis paneles; no es un modelo de proposito general.
- Licencia "all rights reserved" con excepcion solo para evaluacion por parte de los organizadores de NeurIPS 2026 ML Intern Reproductions; el uso comercial no esta permitido.
- El modelo base conserva su propia licencia, que debe respetarse por separado.
- Riesgo de alucinacion no evaluado en la informacion proporcionada; el entorno mitiga el hedging y las respuestas ambiguas mediante el grader estricto.
- Solo 2 descargas y 0 likes en el momento de la consulta, lo que indica escasa validacion externa.
- Idioma de entrenamiento en ingles; no se documenta soporte multilingue.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/anugrah55/visualtom-qwen2.5-vl-3b-grpo
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-VL-3B-Instruct
- Dataset VisualToM-Gym: https://huggingface.co/datasets/anugrah55/visualtom-gym
- Dataset de reproducibilidad (logs y completions): https://huggingface.co/datasets/anugrah55/visual-tom-repro
- Repositorio GitHub: https://github.com/anugrah55/visual-tom
- Script de entrenamiento: https://github.com/anugrah55/visual-tom/blob/main/train/grpo_visualtom.py
- Licencia: https://github.com/anugrah55/visual-tom/blob/main/LICENSE
- Articulo de referencia: arXiv 2611.10694, "Perception, Not Reasoning, Limits Visual Theory of Mind"
