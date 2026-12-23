# iclropen/evidence-audit-qwen7b-pc-a05-mixed-format-s0

## Resumen

`evidence-audit-qwen7b-pc-a05-mixed-format-s0` es un adaptador LoRA publicado por el usuario `iclropen` para el modelo multimodal Qwen2.5-VL-7B-Instruct. Acompana al articulo *Accuracy Is Not Evidence: Measuring and Training Evidence Dependence in Video Temporal Grounding*, aceptado en ICLR 2027, y forma parte de la copia anonima de revision del repositorio. El adaptador se entrena con un objetivo "placebo-controlled" que penaliza que el modelo acierte la respuesta sin depender realmente de la evidencia visual del video.

El problema que aborda es el de la dependencia de evidencia en localizacion temporal de video (video temporal grounding): un modelo puede predecir correctamente un intervalo temporal apoyandose en sesgos del dataset o del lenguaje en lugar de en el contenido del video. Este checkpoint ajusta Qwen2.5-VL-7B-Instruct con pares de videos limpios y videos con ediciones controladas (swap, mask, blur, tshift, shuffle) para forzar que la probabilidad de la respuesta anotada caiga cuando se edita el evento relevante.

Es relevante para investigadores en evaluacion de modelos multimodales y para desarrolladores interesados en grounding temporal sobre Charades-STA, ya que proporciona un adaptador ligero (0,2 GB) reproducible con transformers 4.51.3 y peft 0.20.0, junto con scripts de auditoria en un repositorio de codigo asociado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA sobre Qwen2.5-VL-7B-Instruct (transformer multimodal con torre de vision y modelo de lenguaje) |
| Parametros totales | no disponible (adaptador LoRA; el modelo base tiene aproximadamente 7B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponibles |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA (r=16, alpha=32, dropout 0,05) aplicado sobre las proyecciones q/k/v/o y gate/up/down de Qwen2.5-VL-7B-Instruct. Segun la model card, los pesos LoRA de la torre de vision quedaron a cero porque el entrenamiento uso gradient checkpointing, por lo que el adaptador modifica unicamente el modelo de lenguaje. La carga se realiza con transformers 4.51.3 y peft 0.20.0; la model card advierte que los adaptadores guardados con transformers 4.51 y 5 usan nombres de modulo distintos y que cargar uno bajo la otra version no lanza error pero deja los pesos LoRA sin usar.

El entrenamiento sigue el objetivo placebo-controlled descrito en la seccion 4 del articulo: conserva la verosimilitud de la respuesta ponderada por alpha y anade dos margenes por cada operador de edicion (la respuesta anotada debe ser mas probable en el video limpio y en un video con edicion placebo fuera del evento que en el video con el evento editado). Un termino hinge limita la caida bajo la edicion placebo a `1,25 x caida de referencia + 0,10`. Se usaron 2.400 pares de entrenamiento del split de entrenamiento de Charades-STA, 300 pasos de optimizador con acumulacion de gradiente 8, learning rate 5e-6, semilla 0, pesos de operador con Group-DRO, alpha = 0,5 y beta = 0,1. Los operadores de edicion son swap, mask, blur, tshift y shuffle (dos por ejemplo). La entrada de video se muestrea a 2 fps con un maximo de 768 fotogramas y se emplea la plantilla de prompt `timer1_default`. El trainer usado es una variante que mezcla formatos de respuesta y que no esta incluida en la release de codigo.

## Capacidades

- Localizacion temporal de eventos en video (video temporal grounding) sobre el dominio de Charades-STA.
- Razonamiento multimodal imagen/video y generacion de texto heredados del modelo base Qwen2.5-VL-7B-Instruct.
- Respuestas en dos formatos de respuesta mezclados durante el entrenamiento (mixed-format).
- Dependencia de evidencia visual: el adaptador esta entrenado para que la probabilidad de la respuesta caiga cuando se edita el evento en el video.
- Soporte de tool calling, agentes y razonamiento multi-paso: no disponible en la informacion proporcionada (depende del modelo base, no documentado en esta ficha).
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Modo thinking, vision o audio adicional: no disponible en la informacion proporcionada.

## Casos de uso

- Auditoria de modelos de grounding temporal: usar el adaptador junto con los scripts de `iclropen/evidence-audit-code` (`--model  --adapter <repo>`) para medir cuanto cae la probabilidad de la respuesta cuando se edita el evento, y detectar modelos que aciertan sin depender de la evidencia.
- Investigacion en robustez multimodal: comparar el comportamiento del modelo base frente al adaptador bajo los cinco operadores de edicion (swap, mask, blur, tshift, shuffle) para estudiar sesgos de atajo en datasets de video.
- Reproduccion de resultados del articulo: el checkpoint aparece en la Tabla 32 (Apendice F) de la version revisada del paper, por lo que sirve para replicar esas cifras con transformers 4.51.3 y peft 0.20.0.
- Localizacion de intervalos en Charades-STA: el adaptador esta ajustado especificamente sobre el split de entrenamiento de Charades-STA con la plantilla `timer1_default`, adecuado para experimentos controlados en ese benchmark.
- Analisis de formatos de respuesta: al mezclar dos formatos en el entrenamiento, permite estudiar como el formato de salida afecta a la dependencia de evidencia en tareas de grounding.
- Base para adaptadores derivados: al ser un LoRA ligero (0,2 GB) sobre Qwen2.5-VL-7B-Instruct, puede combinarse o compararse con otros adaptadores del mismo modelo base en pipelines de evaluacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. El adaptador pesa 0,2 GB, pero requiere cargar el modelo base Qwen2.5-VL-7B-Instruct en bfloat16, lo que en la practica implica del orden de 15-16 GB de VRAM solo para pesos, mas memoria para el procesamiento de video (hasta 768 fotogramas a 2 fps).
- GPU recomendadas: no disponible en la informacion proporcionada. Por el tamano del modelo base, cabria en GPUs de 24 GB o superiores (por ejemplo, RTX 4090, A100, H100) con `device_map="auto"`.
- Cabe en consumer GPU: no confirmado en la informacion proporcionada; el modelo base de 7B en bfloat16 no cabe en GPUs de 8-12 GB sin cuantizacion, y no se documentan opciones de cuantizacion para este adaptador.
- Opciones de despliegue: carga mediante `transformers` (4.51.3) + `peft` (0.20.0) + `qwen-vl-utils`, con `Qwen2_5_VLForConditionalGeneration` y `PeftModel`. No se documentan vLLM, llama.cpp, Ollama ni TGI para este adaptador.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de rendimiento de este adaptador ni de modelos comparables en la informacion proporcionada. Como referencia estructural, el modelo base es Qwen2.5-VL-7B-Instruct (licencia apache-2.0), y el adaptador se compara conceptualmente con otros adaptadores LoRA del mismo modelo base dentro del proyecto `Accuracy-Is-Not-Evidence`, pero no se aportan cifras.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| evidence-audit-qwen7b-pc-a05-mixed-format-s0 | LoRA sobre 7B | no disponible | no disponible | apache-2.0 | Hugging Face (iclropen) |
| Qwen2.5-VL-7B-Instruct (base) | ~7B | no disponible | no disponible | apache-2.0 | Hugging Face (Qwen) |
| Otros adaptadores del proyecto | no disponible | no disponible | no disponible | no disponible | huggingface.co/jinzijie-bupt |

## Limitaciones y advertencias

- El adaptador solo modifica el modelo de lenguaje: los pesos LoRA de la torre de vision son cero por el gradient checkpointing usado en el entrenamiento.
- Incompatibilidad silenciosa entre transformers 4.51 y 5: cargar el adaptador con la version equivocada no lanza error pero deja los pesos LoRA sin aplicar. Se recomienda usar `tools/check_lora_keys.py` del repositorio de codigo para verificar la carga.
- El trainer que mezcla formatos de respuesta no esta incluido en la release de codigo, lo que limita la reproduccion exacta del entrenamiento.
- Entrenado sobre 2.400 pares de Charades-STA con 300 pasos: el ajuste es acotado al dominio de Charades-STA y a la plantilla `timer1_default`.
- Riesgo de alucinacion y sesgos: no documentados en la informacion proporcionada; al ser un adaptador de investigacion, no hay garantias de robustez fuera del benchmark.
- Licencia apache-2.0 en el adaptador, pero el uso comercial debe verificar tambien la licencia y condiciones del modelo base Qwen2.5-VL-7B-Instruct.
- Checkpoint de revision anonima de ICLR 2027: puede no recibir mantenimiento ni actualizaciones.
- Idiomas soportados no documentados.

## Enlaces

- Hugging Face: https://huggingface.co/iclropen/evidence-audit-qwen7b-pc-a05-mixed-format-s0
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-VL-7B-Instruct
- Articulo: https://arxiv.org/abs/2611.30320
- Codigo: https://github.com/jinzijie-bupt/Accuracy-Is-Not-Evidence
- Modelos y datos: https://huggingface.co/jinzijie-bupt
- Pagina del proyecto: https://jinzijie-bupt.github.io/Accuracy-Is-Not-Evidence/
- Repositorio de codigo en Hugging Face: https://huggingface.co/iclropen/evidence-audit-code
