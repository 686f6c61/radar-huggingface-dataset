# iclropen/evidence-audit-timezero7b-pc-a05-s1

## Resumen

`iclropen/evidence-audit-timezero7b-pc-a05-s1` es un adaptador LoRA (PEFT) para el modelo base `wwwyyy/TimeZero-Charades-7B`, desarrollado en el marco del articulo *Accuracy Is Not Evidence: Measuring and Training Evidence Dependence in Video Temporal Grounding*, aceptado en ICLR 2027. El objetivo es el anclaje temporal de eventos en video (video temporal grounding) sobre el conjunto Charades-STA: localizar el intervalo exacto en el que ocurre una accion descrita en texto.

La contribucion tecnica clave es el entrenamiento con un objetivo "placebo-controlado", disenado para que el modelo dependa de la evidencia visual real y no de atajos de contexto. Para ello se introducen ediciones controladas del video (permutar, enmascarar, desenfocar, desplazar en el tiempo o barajar fotogramas) y se exige que la respuesta anotada sea mas probable en el video limpio y en un video con edicion placebo fuera del evento que en el video con el evento editado.

El checkpoint corresponde al ajuste con alpha = 0.5 y semilla 1 (segunda semilla), y se conserva como copia anonima de la release de revision. Tiene utilidad para investigadores que quieran reproducir o auditar el metodo sin reentrenar, aplicando el adaptador sobre el modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA sobre el modelo base TimeZero-Charades-7B (clase `Qwen2_5_VLForConditionalGeneration` de transformers) |
| Parametros totales | No disponible (el adaptador ocupa aproximadamente 0,2 GB en disco; el modelo base no especifica) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (el proceso usa hasta 768 fotogramas de video a 2 fps) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | other |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre `wwwyyy/TimeZero-Charades-7B`, un modelo de la familia Qwen2.5-VL de 7.000 millones de parametros (clase `Qwen2_5_VLForConditionalGeneration`). El adaptador es un LoRA con rango r = 16, alpha = 32 y dropout de 0,05, aplicado sobre las proyecciones q/k/v/o y gate/up/down.

El entrenamiento emplea el objetivo placebo-controlado descrito en la seccion 4 del articulo: se mantiene la verosimilitud de la respuesta ponderada por alpha y se anaden dos margenes por cada operador de edicion. El margen exige que la respuesta anotada sea mas probable en el video limpio y en un video con edicion placebo coincidente fuera del evento que en el video con el evento editado. Un termino de tipo hinge limita la caida bajo la edicion placebo al limite fijado por el modelo de referencia: placebo drop <= 1,25 x reference drop + 0,10.

| Ajuste | Valor |
|---|---|
| Pesos de operadores | Group-DRO |
| alpha | 0,5 |
| beta | 0,1 |
| Limite de placebo | 1,25 x drop de referencia + 0,10 |
| Pares de entrenamiento | 2.400 del split de entrenamiento de Charades-STA |
| Pasos del optimizador | 300 |
| Acumulacion de gradiente | 8 |
| Tasa de aprendizaje | 5e-6 |
| Semilla | 1 |
| LoRA | r=16, alpha=32, dropout 0,05, en q/k/v/o y gate/up/down |
| Operadores de edicion | swap, mask, blur, tshift, shuffle (dos por ejemplo) |
| Entrada de video | 2 fps, como maximo 768 fotogramas |
| Plantilla de prompt | `timer1_default` |
| Entrenador | `code/27_papo_train_qcdro_v3seln_r5.py` |

## Capacidades

- Anclaje temporal de eventos en video (video temporal grounding) sobre Charades-STA: predice el intervalo temporal asociado a una descripcion textual.
- Razonamiento multimodal video-texto heredado del modelo base Qwen2.5-VL.
- Dependencia de evidencia visual: el adaptador esta disenado para reducir el uso de atajos de contexto mediante el objetivo placebo-controlado.
- Compatible con el ecosistema transformers 5.x y PEFT (probado con transformers 5.12.1 y peft 0.19.1 o superior).
- No se documentan capacidades de tool calling, agentes, vision general fuera del emparejamiento video-texto, audio ni modo de razonamiento explicito en la informacion disponible.

## Casos de uso

- Reproduccion de resultados del articulo: cargando el adaptador sobre `wwwyyy/TimeZero-Charades-7B` con transformers 5.x se obtiene la configuracion exacta de la Tabla 31 (Apendice F) para auditar las cifras publicadas.
- Audicion de robustez frente a ediciones visuales: los scripts del repositorio aplican ediciones (swap, mask, blur, tshift, shuffle) para medir si el modelo pierde acierto cuando se altera el evento, detectando dependencia de atajos en lugar de evidencia visual.
- Investigacion sobre atajos contextuales en grounding: el adaptador sirve como linea base entrenada con objetivo placebo-controlado para comparar con entrenamientos estandar de LoRA sobre Charades-STA.
- Busqueda de segmentos en archivos de video: integrado en un pipeline de recuperacion, el modelo devuelve el intervalo temporal de una accion descrita, util en catalogacion y analisis de video.
- Analisis de video en investigacion social o deportiva: localizacion automatica de eventos descritos en texto en videos largos procesados a 2 fps y hasta 768 fotogramas.
- Validacion metodologica en revisiones academicas: el checkpoint se conserva como copia anonima de la release de revision para reproducir la evaluacion del articulo.
- Linea base para desarrollos propios: el adaptador proporciona un punto de partida para afinar sobre Charades-STA u otros conjuntos de grounding temporal.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El checkpoint aparece citado en la Tabla 31 (Apendice F) del articulo asociado, pero en la informacion proporcionada no se incluyen las cifras.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; el adaptador ocupa aproximadamente 0,2 GB y el modelo base de 7.000 millones de parametros en bfloat16 requiere del orden de 14-16 GB de VRAM, mas el coste de procesar hasta 768 fotogramas de video.
- GPU recomendadas: no disponibles en la informacion proporcionada; el codigo de ejemplo usa `device_map="auto"` y bfloat16, lo que requiere hardware compatible con bfloat16 (Ampere o posterior).
- GPU de consumo: no confirmado en la documentacion; un modelo de 7.000 millones de parametros en bfloat16 suele requerir GPUs de 16 GB o mas, por lo que encaja en tarjetas de gama alta como RTX 4090/RTX 4080/RTX 3090, sin confirmacion del autor.
- Despliegue: transformers 5.12.1 o superior y peft 0.19.1 o superior, con `qwen-vl-utils`; no hay instrucciones para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible: en la informacion proporcionada no se describen modelos comparables de la misma categoria (grounding temporal en Charades-STA) ni sus cifras.

## Limitaciones y advertencias

- Restriccion de version: los adaptadores guardados con transformers 4.51 y 5.x usan nombres de modulo distintos; cargar uno con la version equivocada no lanza error pero deja los pesos LoRA sin usar. El autor recomienda transformers 5.12.1 o superior y usar `tools/check_lora_keys.py` del repositorio de codigo para verificar la carga correcta.
- Licencia "other": las condiciones exactas no aparecen en la informacion proporcionada; debe revisarse el texto de licencia antes de cualquier uso comercial.
- El modelo esta especializado en grounding temporal sobre Charades-STA; su rendimiento fuera de ese dominio no esta confirmado.
- Existe riesgo de alucinacion en la localizacion temporal, que es precisamente el fenomeno que el articulo pretende medir y mitigar; el objetivo placebo-controlado no elimina necesariamente la dependencia de atajos.
- No se documentan sesgos conocidos, cobertura de idiomas ni longitudes de contexto maximas.
- El checkpoint corresponde a una copia anonima de revision y a una semilla concreta (semilla 1); no se confirma que sea el modelo final recomendado para produccion.
- No se proporcionan datos de cuantizacion, por lo que no se puede confirmar el despliegue en hardware de menor capacidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/iclropen/evidence-audit-timezero7b-pc-a05-s1
- Modelo base: https://huggingface.co/wwwyyy/TimeZero-Charades-7B
- Paper (arXiv:2611.30320): https://arxiv.org/abs/2611.30320
- Codigo: https://github.com/jinzijie-bupt/Accuracy-Is-Not-Evidence
- Repositorio de codigo de la release: https://huggingface.co/iclropen/evidence-audit-code
- Modelos y datos del autor: https://huggingface.co/jinzijie-bupt
- Pagina del proyecto: https://jinzijie-bupt.github.io/Accuracy-Is-Not-Evidence/
