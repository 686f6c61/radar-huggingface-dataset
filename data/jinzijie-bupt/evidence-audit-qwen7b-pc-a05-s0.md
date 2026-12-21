# jinzijie-bupt/evidence-audit-qwen7b-pc-a05-s0

## Resumen

`evidence-audit-qwen7b-pc-a05-s0` es un adaptador LoRA sobre el modelo multimodal Qwen2.5-VL-7B-Instruct, desarrollado por el investigador jinzijie-bupt y asociado al articulo *Accuracy Is Not Evidence: Measuring and Training Evidence Dependence in Video Temporal Grounding* (ICLR 2027). El adaptador no es un modelo autonomo: requiere cargar el modelo base Qwen2.5-VL-7B-Instruct (7.000 millones de parametros, vision-lenguaje) y aplicar los pesos LoRA encima.

El problema que aborda es el anclaje temporal de eventos en video (video temporal grounding), en concreto sobre el conjunto Charades-STA. La contribucion del trabajo es un objetivo de entrenamiento "placebo-controlled" que penaliza que el modelo dependa de pistas espurias: exige que la respuesta anotada sea mas probable en el video limpio y en un video con una edicion placebo fuera del evento que en el video con el evento editado. El adaptador se entrena con alpha = 0.5, beta = 0.1 y semilla 0, y es el modelo principal del articulo.

Es relevante porque propone una metodologia de auditoria de evidencia para modelos de video-lenguaje y publica los pesos y scripts de evaluacion de forma abierta bajo licencia Apache 2.0. El repositorio ocupa 0,6 GB e incluye tres carpetas: el adaptador raiz (transformers 4.51), una copia `transformers-v5/` con los mismos pesos y nombres de modulo para transformers 5.x, y `run-b/`, una segunda ejecucion de entrenamiento con los mismos ajustes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre Qwen2.5-VL-7B-Instruct (transformer multimodal vision-lenguaje) |
| Parametros totales | no disponible (adaptador LoRA r=16, alpha=32; repo de 0,6 GB) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada del modelo base) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponibles |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen2.5-VL-7B-Instruct, un modelo transformer multimodal de 7.000 millones de parametros que procesa video e imagen junto con texto. Los pesos LoRA tienen rango 16, alpha 32 y dropout 0,05, y se colocan en las proyecciones q/k/v/o y gate/up/down. Segun la model card, en las ejecuciones con transformers 4.51 se uso gradient checkpointing, lo que dejo los pesos LoRA de la torre de vision sin gradiente (son cero); por tanto, estos adaptadores solo modifican el modelo de lenguaje.

El entrenamiento emplea el objetivo placebo-controlled descrito en la seccion 4 del articulo: mantiene la verosimilitud de la respuesta ponderada por alpha y anade dos margenes por operador de edicion, de modo que la respuesta anotada debe ser mas probable en el video limpio y en un video con edicion placebo coincidente fuera del evento que en el video con el evento editado. Un termino hinge limita la caida bajo la edicion placebo a un umbral fijado por el modelo de referencia (caida placebo <= 1,25 x caida de referencia + 0,10). Los pesos de los operadores se asignan con Group-DRO. Se entrenan 2.400 pares del split de entrenamiento de Charades-STA durante 300 pasos de optimizador, con acumulacion de gradiente 8, learning rate 5e-6 y semilla 0. Los operadores de edicion son swap, mask, blur (pixelacion en el articulo), tshift y shuffle (dos por ejemplo). La entrada de video se muestrea a 2 fps con un maximo de 768 fotogramas y se usa la plantilla de prompt `timer1_default`.

## Capacidades

- Anclaje temporal de eventos en video (localizacion de intervalos temporales) sobre Charades-STA, con el modelo base Qwen2.5-VL-7B-Instruct.
- Comprension multimodal video-lenguaje heredada del modelo base (vision, video, texto).
- Generacion de texto y razonamiento multimodal a traves del modelo base.
- Evaluacion de dependencia de evidencia: el adaptador esta disenado para que la respuesta cambie cuando se edita el evento relevante y se mantenga cuando se edita una region placebo.
- Soporte de tool calling, agentes y multi-step reasoning: no disponible en la informacion proporcionada (depende del modelo base, no documentado en la model card).
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Modo de razonamiento explicito (etiquetas think): no disponible en la informacion proporcionada.

## Casos de uso

- Localizacion de eventos en video para analisis de contenido: el adaptador permite identificar el intervalo temporal de una accion o evento descrito en texto, usando el muestreo a 2 fps y hasta 768 fotogramas documentado en el entrenamiento.
- Auditoria de robustez de modelos de video-lenguaje: los scripts del repositorio de codigo permiten aplicar operadores de edicion (swap, mask, blur, tshift, shuffle) y medir si la respuesta del modelo depende realmente de la evidencia visual o de pistas espurias.
- Investigacion academica en grounding temporal: reproduce las filas de las tablas del articulo (Tablas 1, 2, 4-10) y las figuras 1-8 con el adaptador principal, lo que facilita la comparacion con otros metodos.
- Generacion de conjuntos de datos de evaluacion con control placebo: el marco de edicion con placebo coincidente fuera del evento sirve para construir pruebas de estres que detecten modelos que aciertan por casualidad.
- Integracion en pipelines de analisis de video con transformers 4.51 o 5.x: el repositorio ofrece copias compatibles con ambas versiones y un script `tools/check_lora_keys.py` para verificar que el adaptador se ha cargado correctamente.
- Estudio de tecnicas PEFT en modelos multimodales: el adaptador documenta un caso concreto de LoRA r=16 sobre proyecciones q/k/v/o y de MLP, con hiperparametros y semilla publicados, util como referencia reproducible.
- Analisis de sesgo de evidencia en tareas de grounding: permite estudiar en que casos el modelo ignora la edicion del evento y mantiene la respuesta, lo que informa sobre fallos de atribucion causal.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion proporcionada. La model card remite a las Tablas 1, 2 y 4-10 y a las Figuras 1-8 del articulo para los numeros concretos, pero no incluye valores numericos en el texto disponible.

## Requisitos de hardware

- El adaptador es un LoRA sobre un modelo base de 7.000 millones de parametros; la VRAM necesaria la determina el modelo base, no el adaptador (0,6 GB el repositorio completo).
- En bfloat16, el modelo base Qwen2.5-VL-7B-Instruct requiere aproximadamente 14-16 GB de VRAM solo para pesos, mas memoria para el procesador de vision y los fotogramas de video (hasta 768 a 2 fps).
- GPU recomendadas: A100 40/80 GB, H100, L40S o RTX 4090 (24 GB) para inferencia en bfloat16 con margen limitado; GPUs de 16 GB requeririan cuantizacion, no documentada en la ficha.
- Cabe en GPU de consumo como la RTX 4090 en bfloat16 con `device_map="auto"` segun el ejemplo de la model card, aunque el margen de memoria es ajustado con videos largos.
- Opciones de despliegue: transformers 4.51.3 con peft 0.20.0 (carpeta raiz) o transformers 5.x con peft 0.19.1 o posterior (carpetas `transformers-v5/` y `run-b/`), mas `qwen-vl-utils`. No se documentan vLLM, llama.cpp ni Ollama para este adaptador.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| evidence-audit-qwen7b-pc-a05-s0 | LoRA sobre Qwen2.5-VL-7B | 7B (base) | no disponible | apache-2.0 | Hugging Face, 45 descargas |
| Qwen/Qwen2.5-VL-7B-Instruct | Modelo base multimodal | 7B | no disponible en la ficha | no disponible en la ficha | Hugging Face |
| Alternativas de video temporal grounding | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento comparativo en la informacion proporcionada; la comparacion con otros metodos de grounding temporal requiere consultar el articulo.

## Limitaciones y advertencias

- El adaptador no es autonomo: requiere Qwen2.5-VL-7B-Instruct y falla silenciosamente si se carga con la version equivocada de transformers (los pesos LoRA quedan sin usar sin lanzar error). Usar `tools/check_lora_keys.py` para verificarlo.
- Con transformers 4.51, los pesos LoRA de la torre de vision son cero por el gradient checkpointing; el adaptador solo modifica el modelo de lenguaje.
- Entrenado exclusivamente sobre 2.400 pares de Charades-STA; la generalizacion a otros dominios de video o a otros conjuntos de datos no esta documentada.
- Riesgo de alucinacion y sesgos: no evaluados en la informacion proporcionada; al tratarse de un modelo de investigacion, no hay garantias de robustez en produccion.
- Idiomas soportados: no disponibles; el entrenamiento se documenta en ingles (Charades-STA).
- Licencia Apache 2.0 en el adaptador; las condiciones del modelo base deben consultarse por separado.
- El articulo esta fechado en ICLR 2027 y el repositorio en 2026; verificar la vigencia de los scripts y versiones de dependencias antes de reutilizarlos.
- Uso en produccion no recomendado sin una evaluacion propia: es un artefacto de investigacion con 45 descargas y sin pipeline declarado.

## Enlaces

- Hugging Face: https://huggingface.co/jinzijie-bupt/evidence-audit-qwen7b-pc-a05-s0
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-VL-7B-Instruct
- Articulo (arXiv): https://arxiv.org/abs/2611.30320
- Repositorio de codigo: https://github.com/jinzijie-bupt/Accuracy-Is-Not-Evidence
