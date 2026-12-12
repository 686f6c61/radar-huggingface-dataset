# fastforks/marigold-v2-depth

## Resumen

Marigold V2 depth es un modelo de estimacion de profundidad monoculo (monocular depth estimation) derivado de la familia Marigold V2, desarrollada por el grupo de investigacion de Huawei Technologies (Bayer Lab) y presentada en el paper *Marigold V2: Revisiting Diffusion Transformers for Monocular Depth Estimation* (SIGGRAPH Asia 2026, arXiv:2609.08084). El modelo reutiliza el transformer de Qwen-Image-Edit-2509 (Alibaba Cloud / Qwen team) como backbone de difusion y le aplica un LoRA de profundidad especifico, siguiendo el paradigma de adaptar modelos generativos de imagen para tareas de vision densa.

Esta version concreta, publicada por el usuario `fastforks`, es una conversion empaquetada del checkpoint `depth/Log-stage2` de `huawei-bayerlab/marigold-v2` en un unico fichero safetensors de 9,0 GB. El transformer de 20 B de parametros se cuantiza a NF4 (4 bits) y el LoRA de profundidad de rango 128 se mantiene en bf16 como factores separados, de modo que el modelo pueda cargarse sin `diffusers`, `bitsandbytes` ni `peft` en tiempo de inferencia, solo a traves de la libreria `fastforks`.

La relevancia practica es doble: por un lado, permite ejecutar un modelo de profundidad basado en un diffusion transformer de 20 B en hardware mucho mas modesto que el checkpoint original en bf16; por otro, elimina la dependencia del codificador de texto (Qwen2.5-VL) al plegar los estados de texto del prompt fijo (338 tokens) en vectores almacenados, reduciendo el coste de carga y de inferencia. La salida es profundidad logaritmica afin-invariante en el rango [-1, 1], obtenida en un solo paso de rectified flow.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Diffusion transformer (backbone Qwen-Image-Edit-2509, 60 bloques) con LoRA de profundidad; VAE Qwen-Image afinado por Marigold V2, adaptado a 2-D |
| Parametros totales | 20 B (transformer) + LoRA de profundidad rango 128 (parametros exactos del LoRA: no disponible) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 338 tokens de texto plegados en vectores fijos (no hay codificador de texto en tiempo de inferencia) |
| Tipos de cuantizacion | NF4 (4 bits, bloques de 64, una escala bf16 por bloque, 16 valores de codigo estilo bitsandbytes); LoRA, normas, sesgos y VAE en bf16; vectores plegados en float32 |
| Idiomas soportados | no disponible (la tarea es vision; el prompt de texto es fijo y esta plegado) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (fichero unico, ~9,0 GB), no compatible con diffusers |

## Arquitectura y entrenamiento

El modelo es una adaptacion de Qwen-Image-Edit-2509, un diffusion transformer de 60 bloques y 20 B de parametros, al que Marigold V2 anade un LoRA de rango 128 entrenado especificamente para estimacion de profundidad monoculo. La innovacion central de Marigold V2, segun el paper, es revisitar el uso de diffusion transformers (en lugar de UNets) para profundidad, aprovechando el conocimiento visual de un modelo generativo de imagen de gran escala. El entrenamiento del LoRA se realiza sobre el checkpoint base y los datos de entrenamiento se describen en el paper de Marigold V2 (no se detallan en la model card de esta conversion).

La conversion de `fastforks` introduce varias transformaciones tecnicas relevantes. Primero, cuantiza el transformer a NF4 replicando exactamente la cuantizacion que el codigo de Marigold V2 aplica en cada carga (bytes y escalas identicos a la salida de bitsandbytes). Segundo, mantiene el LoRA de profundidad como factores `lora_A`/`lora_B` en bf16 junto a cada capa lineal cuantizada, ya que fusionarlo en pesos de 4 bits destruiria la actualizacion. Tercero, pliega todo lo constante en el timestep fijo (t = 499/1000) y en el prompt fijo: vectores de modulacion por bloque, modulacion de la norma de salida y estados de texto del prompt (338 tokens), eliminando la necesidad del codificador de texto. Cuarto, convierte el VAE causal 3-D de Qwen-Image en una red 2-D de un solo fotograma, conservando solo la ultima derivacion temporal de cada convolucion causal y descartando las capas `time_conv`. Finalmente, elimina la rama de texto del ultimo bloque, que nunca se lee en inferencia.

## Capacidades

- Estimacion de profundidad monoculo a partir de una imagen RGB, con salida de profundidad logaritmica afin-invariante en [-1, 1] (log metros = a * depth + b).
- Inferencia en un solo paso de rectified flow (no requiere muestreo iterativo multi-paso).
- Aprovecha el conocimiento visual de un diffusion transformer de 20 B preentrenado en imagenes, lo que aporta robustez en escenas complejas.
- No soporta tool calling ni function calling: es un modelo de vision puro, no un LLM conversacional.
- No soporta agentes ni razonamiento multi-paso en el sentido de un LLM; el "paso" unico es el de difusion.
- Capacidades multilingues no aplicables: el prompt de texto esta plegado y es fijo.
- No dispone de modo thinking, vision multimodal de entrada multiple, audio ni otras modalidades.
- Carga sin `diffusers`, `bitsandbytes` ni `peft` en tiempo de inferencia, solo mediante `fastforks.depth.load("marigold-v2-depth")`.

## Casos de uso

- Reconstruccion 3-D y fotogrametria: la profundidad afin-invariante en escala logaritmica permite alimentar pipelines de estructura-a-movimiento o de sintesis de vistas; el modelo es adecuado porque produce un mapa denso en un solo paso, sin muestreo iterativo costoso.
- Realidad aumentada y virtual: insercion de objetos virtuales con oclusion correcta en tiempo real; el modelo aporta profundidad densa por fotograma y su cuantizacion NF4 reduce el coste de inferencia frente al checkpoint bf16.
- Robotica y navegacion: percepcion de profundidad para planificacion de trayectorias o evitacion de obstaculos en plataformas con GPU de gama media, gracias a la reduccion de memoria del transformer cuantizado.
- Edicion de imagen y video con control de profundidad: generacion de mapas de profundidad como condicionamiento para modelos de difusion de edicion (por ejemplo, para desenfocar fondos o aplicar efectos de bokeh sintetico).
- Automocion y ADAS: estimacion de distancia relativa a peatones y vehiculos en imagenes monoculares, donde la invariancia afina de la salida simplifica la calibracion posterior.
- Postproduccion cinematografica: generacion de mates de profundidad para composicion y gradacion, aprovechando la capacidad del backbone de 20 B para manejar escenas con iluminacion y texturas complejas.
- Investigacion en vision por computador: punto de partida para fine-tuning con LoRA sobre dominios especificos (medico, satelital, industrial), ya que el LoRA de profundidad esta separado y es reemplazable.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card de esta conversion no incluye tablas de metricas (AbsRel, RMSE, delta1, etc.) ni comparaciones numericas con otros modelos de profundidad; el paper de Marigold V2 (arXiv:2609.08084) es la referencia para los resultados del modelo original, pero sus cifras no se reproducen aqui.

## Requisitos de hardware

- VRAM estimada para inferencia: el fichero pesa 9,0 GB; se necesita ademas memoria para activaciones y para el VAE en bf16, por lo que un presupuesto realista de 12-16 GB de VRAM es el minimo practico.
- GPU recomendadas: A100 (40/80 GB) o H100 para maxima comodidad y throughput; RTX 4090 (24 GB) como opcion consumer de gama alta; RTX 3090 (24 GB) tambien viable.
- Cabe en GPU consumer: si, en tarjetas con 16 GB o mas (RTX 4080, 4090, 3090, 4060 Ti de 16 GB con margen ajustado).
- Opciones de despliegue: la unica via documentada es la libreria `fastforks` (`fastforks.depth.load("marigold-v2-depth")`); no es un checkpoint diffusers y no se indica soporte para vLLM, llama.cpp, Ollama ni TGI (estas herramientas no estan orientadas a diffusion transformers de profundidad).
- Latencia y throughput estimados: no disponible; al ser un unico paso de rectified flow sobre un transformer de 20 B cuantizado a NF4, se espera una latencia por imagen del orden de decenas o cientos de milisegundos en A100/H100, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Tipo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| fastforks/marigold-v2-depth (este) | 20 B (NF4) + LoRA | Imagen RGB, prompt fijo plegado | Diffusion transformer cuantizado | Apache 2.0 | Hugging Face, via `fastforks` |
| huawei-bayerlab/marigold-v2 | 20 B (bf16) | Imagen RGB + texto | Diffusion transformer original | Apache 2.0 | Hugging Face, via diffusers |
| Depth Anything V2 | no disponible en la informacion | Imagen RGB | Modelo discriminativo de profundidad | no disponible en la informacion | Hugging Face |
| MiDaS / DPT | no disponible en la informacion | Imagen RGB | Modelo discriminativo de profundidad | no disponible en la informacion | Hugging Face |

La comparacion cuantitativa de rendimiento entre estos modelos no esta disponible en la informacion proporcionada. La diferencia principal de esta conversion frente al Marigold V2 original es el empaquetado en un unico safetensors, la cuantizacion NF4 y la eliminacion del codificador de texto, lo que reduce requisitos de memoria y dependencias a costa de fijar el prompt y el timestep.

## Limitaciones y advertencias

- La salida es profundidad afin-invariante: no es profundidad metrica absoluta; para obtener metros reales hay que estimar los coeficientes a y b con datos de calibracion.
- El prompt de texto y el timestep estan plegados y fijos (t = 499/1000, 338 tokens); no se puede cambiar el texto de condicionamiento ni el numero de pasos sin volver al checkpoint original.
- El fichero no es un checkpoint diffusers: no se puede cargar con `from_pretrained` de diffusers ni con herramientas estandar de difusion.
- Riesgo de alucinacion geometrica: al ser un modelo generativo adaptado, puede producir profundidades plausibles pero incorrectas en regiones ambiguas (superficies reflectantes, cielos, texturas repetitivas).
- Sesgos heredados del backbone Qwen-Image-Edit-2509 y de los datos de entrenamiento de Marigold V2, cuyo terminos no se verifican en esta conversion segun la propia model card.
- Idiomas soportados no disponibles; al no haber codificador de texto en inferencia, la cuestion linguistica no aplica pero tampoco hay adaptacion cultural o regional alguna.
- Licencia Apache 2.0 permite uso comercial, pero se debe consultar el fichero `NOTICE` para las atribuciones a Huawei Technologies y a Alibaba Cloud / Qwen team.
- Solo 15 descargas y 0 likes en el momento de la consulta: ecosistema pequeno, poca validacion comunitaria y riesgo de bugs no detectados en la conversion.
- La libreria `fastforks` es el unico camino de carga documentado; su madurez y mantenimiento no se detallan en la informacion disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/fastforks/marigold-v2-depth
- Modelo base Marigold V2: https://huggingface.co/huawei-bayerlab/marigold-v2
- Modelo base Qwen-Image-Edit-2509: https://huggingface.co/Qwen/Qwen-Image-Edit-2509
- Repositorio fastforks: https://github.com/fastforks/fastforks
- Paper Marigold V2 (arXiv): https://arxiv.org/abs/2609.08084
- Script de conversion: `tools/convert_marigold_v2.py` en el repositorio fastforks (y `convert_marigold_v2.py` en el propio repo del modelo)
