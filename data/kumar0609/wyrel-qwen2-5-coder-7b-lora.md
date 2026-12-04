# kumar0609/Wyrel-Qwen2.5-Coder-7B-LoRA

## Resumen

Wyrel-Qwen2.5-Coder-7B-LoRA es un adaptador LoRA sobre el modelo base Qwen2.5-Coder-7B-Instruct, desarrollado por el usuario kumar0609 en el contexto del proyecto Wyrel. Su proposito es especializar un modelo de codigo generico en una tarea muy concreta: localizar y corregir errores en disenos de hardware descritos en Verilog (RTL). El adaptador no modifica los pesos del modelo base; se carga por encima de el mediante PEFT y anade la capacidad de responder con el formato de correccion que espera el sistema Wyrel.

El modelo base Qwen2.5-Coder-7B-Instruct es un transformer denso de 7.000 millones de parametros con una ventana de contexto de 32.768 tokens, entrenado por el equipo Qwen de Alibaba Cloud. Sobre esa base, el adaptador se entrena con LoRA de rango 16 y alpha 32 durante 2 epocas, usando 207 correcciones verificadas del split publico del dataset kumar0609/wyrel. El resultado reportado por el autor es un incremento en la tasa de bugs completamente corregidos del 16,3 % al 64,7 % en 300 tareas privadas retenidas.

La relevancia de esta ficha es doble: por un lado, documenta un caso de especializacion vertical de un modelo de codigo open source en un dominio de nicho (depuracion de RTL); por otro, ilustra el patron de publicacion de adaptadores LoRA ligeros (0,2 GB) que reutilizan la licencia Apache-2.0 del modelo base. El modelo tiene un uso muy limitado fuera del ecosistema Wyrel y no debe confundirse con un modelo generalista.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre transformer denso Qwen2.5-Coder-7B-Instruct |
| Parametros totales | 7B en el modelo base; el adaptador LoRA ocupa 0,2 GB en el repositorio |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 32.768 tokens (heredada del modelo base Qwen2.5-Coder-7B-Instruct) |
| Tipos de cuantizacion | no disponible en la model card; el modelo base admite cuantizacion estandar (GGUF, AWQ, GPTQ) via herramientas externas |
| Idiomas soportados | no disponibles en la model card; el modelo base soporta principalmente ingles y chino, con capacidad multilingue limitada |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen2.5-Coder-7B-Instruct, un transformer decoder-only denso con atencion por ventanas deslizantes y RoPE, disenado para tareas de codigo. La especializacion se realiza mediante LoRA de rango 16 y alpha 32, entrenado durante 2 epocas con una tasa de aprendizaje de 1e-4 sobre 207 correcciones verificadas del split publico del dataset kumar0609/wyrel, restringidas a tareas de menos de 6.000 caracteres. El entrenamiento se ejecuto en 2 GPU NVIDIA T4 (nivel gratuito de Kaggle), lo que da una idea del bajo coste computacional del ajuste.

La innovacion principal no esta en la arquitectura sino en el pipeline de datos: Wyrel genera tareas de depuracion de chips donde cada bug esta validado por un testbench oculto, de modo que una correccion solo cuenta como valida si pasa la verificacion. El modelo recibe el diseno defectuoso con numeros de linea y responde con el formato `LINE <n>` seguido de la linea corregida. El autor advierte que parte de la mejora procede de aprender ese formato de respuesta; aun descontando ese efecto, el adaptador anade entre 18 y 30 puntos de mejora segun el analisis conservador citado en el paper de Wyrel.

## Capacidades

- Localizacion y correccion de bugs de una linea en disenos Verilog/RTL.
- Respuesta en formato estructurado `LINE <n>` + linea corregida, compatible con el pipeline de evaluacion de Wyrel.
- Razonamiento sobre codigo de hardware con contexto de hasta 32.768 tokens (heredado del modelo base).
- Capacidades generales de generacion de codigo y texto del modelo base Qwen2.5-Coder-7B-Instruct, aunque el adaptador no las refuerza.
- Soporte de tool calling y function calling: no documentado para el adaptador; disponible en el modelo base segun su model card original.
- Capacidades de agente y razonamiento multi-paso: no documentadas para el adaptador.
- Capacidades multilingues: no documentadas; el modelo base esta orientado a ingles y chino.
- Capacidades especiales (vision, audio, thinking mode): no disponibles.

## Casos de uso

- Depuracion automatizada de RTL en flujos de diseno de chips: el adaptador recibe un modulo Verilog con un bug de una linea y devuelve la correccion en el formato esperado por Wyrel, reduciendo el tiempo de triaje manual en revisiones de codigo de hardware.
- Integracion en pipelines de CI para HDL: dado que el formato de salida es determinista (`LINE <n>` + correccion), puede conectarse a un script que aplique el parche y ejecute el testbench, usando el adaptador como primer filtro antes de la verificacion formal.
- Generacion de casos de prueba de regresion: a partir de un bug corregido, el modelo puede ayudar a redactar el testbench que lo detecta, aunque esta capacidad no esta validada especificamente por el autor.
- Formacion y evaluacion de ingenieros de verificacion: el adaptador sirve como herramienta didactica para mostrar patrones tipicos de bugs en Verilog (asignaciones bloqueantes vs. no bloqueantes, sensibilidad de listas, anchos de bit).
- Investigacion en especializacion de modelos de codigo: el adaptador es un ejemplo reproducible de como un LoRA de bajo coste (2 GPU T4) mejora una tarea de nicho sobre un modelo base de 7B.
- Benchmarking de tecnicas de depuracion automatica: el dataset Wyrel y el adaptador permiten comparar estrategias de prompting, fine-tuning y verificacion formal en un dominio con ground truth objetivo.
- Prototipado rapido en entornos con recursos limitados: al ser un adaptador de 0,2 GB sobre un modelo de 7B, puede desplegarse en una unica GPU consumer con cuantizacion del modelo base.

## Benchmarks y rendimiento

| Test set | Modelo base | Con este adaptador |
|---|---|---|
| 300 tareas privadas retenidas | 16,3 % | 64,7 % |
| 6 disenos nunca vistos en entrenamiento | 14,1 % | 51,0 % |

Los datos proceden de la model card del autor. La metrica es el porcentaje de bugs completamente corregidos (la correccion debe pasar el testbench oculto de Wyrel), con decodificacion greedy y una sola ejecucion. La fila de "disenos nunca vistos" proviene de un adaptador entrenado excluyendo esos seis disenos, por lo que mide transferencia a hardware nuevo y no memorizacion. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el adaptador anade un overhead minimo (0,2 GB) sobre el modelo base. En fp16, Qwen2.5-Coder-7B-Instruct requiere aproximadamente 14-16 GB de VRAM; en cuantizacion de 8 bits, unos 8 GB; en 4 bits, unos 4-5 GB.
- GPU recomendadas: NVIDIA A100 (40/80 GB) o H100 para despliegue en fp16 con contexto largo; RTX 4090 (24 GB) para fp16 con contexto moderado; RTX 3090/4080 para cuantizacion 8 bits.
- Cabe en GPU consumer: si, en RTX 4090 en fp16 y en GPUs de 8-12 GB con cuantizacion 4 u 8 bits del modelo base.
- Opciones de despliegue: transformers + PEFT (patron documentado por el autor), vLLM con soporte de adaptadores LoRA, TGI con adaptadores, llama.cpp/Ollama tras fusionar el adaptador con el modelo base y convertir a GGUF.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Wyrel-Qwen2.5-Coder-7B-LoRA | 7B (base) + LoRA | 32.768 | Depuracion Verilog/RTL | Apache-2.0 | Hugging Face (4 descargas) |
| Qwen2.5-Coder-7B-Instruct | 7B | 32.768 | Codigo generalista | Apache-2.0 | Hugging Face (ampliamente usado) |
| DeepSeek-Coder-6.7B-Instruct | 6,7B | 16.384 | Codigo generalista | DeepSeek License | Hugging Face |
| CodeLlama-7B-Instruct | 7B | 16.384 | Codigo generalista | Llama 2 License | Hugging Face |

La comparativa directa es limitada: no existen en la informacion proporcionada adaptadores publicos equivalentes especializados en depuracion de Verilog con validacion por testbench. Frente a los modelos generalistas de la tabla, Wyrel-Qwen2.5-Coder-7B-LoRA no compite en capacidades generales sino en una tarea vertical concreta, y su rendimiento en esa tarea (64,7 % de bugs corregidos) no es comparable con las metricas estandar de los otros modelos.

## Limitaciones y advertencias

- Los bugs del dataset son de una sola linea y generados por reglas de mutacion; los bugs reales pueden abarcar varias lineas o varios ficheros, lo que reduce la aplicabilidad directa.
- Parte de la mejora reportada procede de que el adaptador aprende el formato de respuesta; el autor estima que, descontando ese efecto, la mejora neta es de 18 a 30 puntos.
- No sustituye la verificacion formal ni la firma de sign-off de un ingeniero de verificacion; es una herramienta de asistencia, no de certificacion.
- El adaptador solo se ha evaluado en el dominio Wyrel; no hay evidencia de que mejore el rendimiento en otras tareas de codigo o en Verilog fuera de ese dataset.
- Idiomas soportados no documentados; el modelo base esta orientado a ingles y chino, por lo que el soporte de castellano es limitado.
- Numero de descargas muy bajo (4) y ausencia de likes, lo que indica escasa validacion por parte de la comunidad.
- Licencia Apache-2.0 permite uso comercial, pero el modelo base Qwen2.5-Coder-7B-Instruct tambien es Apache-2.0, por lo que no hay restricciones adicionales conocidas; aun asi, conviene revisar los terminos del modelo base.
- Riesgo de alucinacion inherente a los modelos de lenguaje: puede proponer correcciones sintacticamente plausibles pero funcionalmente incorrectas.
- Sesgos conocidos: no documentados en la model card; se heredan los del modelo base.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kumar0609/Wyrel-Qwen2.5-Coder-7B-LoRA
- Dataset: https://huggingface.co/datasets/kumar0609/wyrel
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-Coder-7B-Instruct
- Proyecto Wyrel: https://wyrel.tech
- Contacto del autor: hello@wyrel.tech
- Paper de Wyrel: no disponible como enlace directo en la informacion proporcionada (citado en la model card)
