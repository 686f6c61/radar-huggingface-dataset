# iclropen/evidence-audit-timezero7b-pc-a05-textfirst-s0

## Resumen

`iclropen/evidence-audit-timezero7b-pc-a05-textfirst-s0` es un adaptador LoRA (PEFT) publicado por el equipo del paper *Accuracy Is Not Evidence: Measuring and Training Evidence Dependence in Video Temporal Grounding* (ICLR 2027) sobre el modelo base `wwwyyy/TimeZero-Charades-7B`, un modelo de vision-lenguaje de 7.000 millones de parametros orientado a *video temporal grounding* en el conjunto de datos Charades-STA.

El adaptador se entrena con un objetivo "placebo-controlled" (alpha = 0,5) que penaliza las respuestas correctas que no dependen realmente de la evidencia visual: para cada operador de edicion del video (intercambio, mascara, desenfoque, desplazamiento temporal y permutacion) se exige que la respuesta anotada sea mas probable en el video limpio y en un video con una edicion placebo fuera del evento que en el video con el evento editado. Con ello se busca que el modelo no solo acierte los intervalos temporales, sino que lo haga basandose en la evidencia correcta.

Es relevante ahora porque el checkpoint forma parte de la version publica del material de revision del ICLR 2027 (publicado el 12 de noviembre de 2026 y actualizado el 21 de diciembre de 2026) y porque expone un metodo replicable para auditar la dependencia de evidencia en modelos de grounding temporal de video. El repositorio ocupa 0,2 GB y solo contiene los pesos LoRA, no el modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre un modelo base de vision-lenguaje de tipo transformer multimodal; el README carga el base con `Qwen2_5_VLForConditionalGeneration` |
| Parametros totales | No disponible para el adaptador; el modelo base se denomina TimeZero-Charades-7B (7B) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible; el entrenamiento usa video a 2 fps y como maximo 768 fotogramas |
| Tipos de cuantizacion | No disponible; el ejemplo de uso carga en `bfloat16` |
| Idiomas soportados | No disponible |
| Licencia | other (licencia no estandar; consultar terminos del repositorio y del modelo base) |
| Formato de pesos | safetensors (adaptador PEFT/LoRA; r=16, alpha=32, dropout 0,05 sobre proyecciones q/k/v/o y gate/up/down) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA de rango 16 y alpha 32 con dropout 0,05 aplicado a las proyecciones de atencion q/k/v/o y a las proyecciones MLP gate/up/down del modelo base `wwwyyy/TimeZero-Charades-7B`, que se instancia con la clase `Qwen2_5_VLForConditionalGeneration`, lo que indica una arquitectura multimodal de vision-lenguaje derivada de la familia Qwen2.5-VL. El adaptador se guardo con transformers 5.x (probado con 5.12.1 y PEFT 0.19.1 o superior). El README advierte de que los adaptadores guardados con transformers 4.51 y 5 usan nombres de modulo distintos: cargar uno con la version equivocada no lanza error pero deja los pesos LoRA sin usar, por lo que debe verificarse con `tools/check_lora_keys.py`.

El entrenamiento emplea el objetivo placebo-controlled descrito en la seccion 4 del paper: conserva la verosimilitud de la respuesta ponderada por alpha (0,5) y anade dos margenes por cada operador de edicion (intercambio, mascara, desenfoque, desplazamiento temporal y permutacion; dos por ejemplo) de modo que la respuesta anotada sea mas probable en el video limpio y en un video con edicion placebo fuera del evento que en el video con el evento editado; un hinge mantiene la caida bajo la edicion placebo dentro de un limite fijado por el modelo de referencia (caida placebo <= 1,25 x caida de referencia + 0,10). Se usaron 2.400 pares de entrenamiento del split de entrenamiento de Charades-STA, 300 pasos de optimizador con acumulacion de gradiente de 8, tasa de aprendizaje 5e-6, semilla 0, pesos de operador con Group-DRO, beta 0,1, plantilla de prompt `timer1_default` y orden de mensajes texto primero y video despues. El entrenamiento se realiza con el script `code/27_papo_train_qcdro_v3seln_r5.py`.

## Capacidades

- *Video temporal grounding*: localizacion de intervalos temporales en video a partir de una consulta textual, evaluada en Charades-STA.
- Dependencia de evidencia medida: el adaptador esta entrenado para que la respuesta dependa del contenido del evento y no de sesgos del dataset o de la mera presencia del video.
- Robustez frente a ediciones del video: se entrena explicitamente frente a intercambio, mascara, desenfoque, desplazamiento temporal y permutacion.
- Procesamiento multimodal texto-video: el prompt se construye con texto seguido de video (`timer1_default`) y el video se muestrea a 2 fps hasta 768 fotogramas.
- No se documentan en la informacion disponible capacidades de tool calling, agentes, generacion de codigo, matematicas, audio ni modo de razonamiento explicito.

## Casos de uso

- Auditoria de modelos de grounding temporal: el adaptador permite medir si las predicciones de un modelo base dependen de la evidencia visual real evaluando la caida de rendimiento ante ediciones del video, lo que sirve para validar modelos antes de desplegarlos.
- Investigacion reproducible en ICLR 2027: los scripts de evaluacion del repositorio `iclropen/evidence-audit-code` aceptan `--model  --adapter <este repo>` para reproducir las tablas 6, 7, 10 y 13 del paper.
- Benchmarking interno de *video understanding*: sirve como referencia de comportamiento robusto frente a ediciones de video para comparar nuevos checkpoints de grounding temporal.
- Generacion de datasets de auditoria: el objetivo placebo-controlled puede reutilizarse para construir pares limpio/placebo/editado a partir de Charades-STA y entrenar o evaluar otros modelos.
- Deteccion de atajos en modelos de vision-lenguaje: al comparar el adaptador con el base se cuantifica cuanto del rendimiento viene de la evidencia y cuanto de sesgos del split.
- Desarrollo de sistemas de recuperacion de momentos en video bajo ruido: el entrenamiento frente a desenfoque, mascara y permutacion hace al modelo mas adecuado para video de baja calidad o con cortes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El README indica que el adaptador aparece en las tablas 6, 7, 10 y 13 del paper, pero no se proporcionan los valores numericos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada; el modelo base es de 7.000 millones de parametros y el ejemplo de uso lo carga en `bfloat16` con `device_map="auto"`, lo que en la practica requiere del orden de 14-16 GB de VRAM para el base sin cuantizar (estimacion orientativa, no confirmada en la model card).
- El adaptador LoRA ocupa 0,2 GB y se suma a la memoria del modelo base.
- GPU recomendadas: no disponibles en la informacion; por tamano del base, encajan GPU de 24 GB o mas (por ejemplo, A10G, L4 de 24 GB, RTX 4090) y, con cuantizacion, GPU de consumo.
- Cabe en GPU de consumo: no confirmado en la informacion; depende de la cuantizacion del base y de los hasta 768 fotogramas de video a 2 fps, que dominan el consumo de memoria de activaciones.
- Opciones de despliegue: el README documenta carga con `transformers` 5.x, `peft` 0.19.1 o superior y `qwen-vl-utils` sobre `Qwen2_5_VLForConditionalGeneration`; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible: la informacion proporcionada no incluye resultados de otros modelos de grounding temporal de video ni datos comparativos con alternativas.

## Limitaciones y advertencias

- Compatibilidad de versiones critica: los adaptadores guardados con transformers 4.51 y 5 tienen nombres de modulo distintos; cargar el adaptador con la version incorrecta no produce error pero deja los pesos LoRA sin aplicar. Verificar con `tools/check_lora_keys.py`.
- Licencia "other": no es una licencia estandar; es necesario revisar los terminos del repositorio y del modelo base antes de cualquier uso comercial.
- El adaptador solo se ha entrenado con 2.400 pares del split de entrenamiento de Charades-STA y 300 pasos de optimizador, por lo que su dominio es acotado a ese conjunto y tarea.
- Entrenado y pensado para video a 2 fps y hasta 768 fotogramas; el comportamiento fuera de ese regimen no se documenta.
- No se han publicado datos de sesgos, alucinacion ni rendimiento multilingue; la ficha no puede confirmarlos.
- Es un checkpoint de revision anonima publicado para ICLR 2027; el README original lo identifica como copia anonima de la version publica, aunque el aviso indica que el paper ya se publico con los nombres de los autores.
- No se documentan capacidades de tool calling, agentes ni datos de benchmarks que permitan estimar fiabilidad en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/iclropen/evidence-audit-timezero7b-pc-a05-textfirst-s0
- Modelo base: https://huggingface.co/wwwyyy/TimeZero-Charades-7B
- Paper: https://arxiv.org/abs/2611.30320
- Codigo: https://github.com/jinzijie-bupt/Accuracy-Is-Not-Evidence
- Modelos y datos: https://huggingface.co/jinzijie-bupt
- Pagina del proyecto: https://jinzijie-bupt.github.io/Accuracy-Is-Not-Evidence/
- Codigo del adaptador en Hugging Face: https://huggingface.co/iclropen/evidence-audit-code
